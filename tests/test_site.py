"""Black-box tests for the GATE 2027 prep site, run in a real headless browser (Playwright, Chromium).

Usage:
    python3 tests/test_site.py                              # serves ./site locally and tests it
    python3 tests/test_site.py https://example.vercel.app   # tests a live URL
    python3 tests/test_site.py --external                   # also check every external link

Install once:  pip install playwright && python3 -m playwright install chromium
Exit code 0 only if every check passes.
"""
import glob
import html as htmlmod
import http.server
import os
import re
import socketserver
import sys
import threading
import urllib.request

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
AXE_URL = 'https://cdn.jsdelivr.net/npm/axe-core@4.10.2/axe.min.js'
AXE_CACHE = os.path.join(os.path.expanduser('~'), '.cache', 'axe.min.js')

results = []   # (ok, name, detail)


def check(ok, name, detail=''):
    results.append((bool(ok), name, detail))
    if not ok:
        print('FAIL', name, detail)


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
        def __init__(self, *a, **k): super().__init__(*a, directory=SITE, **k)
    srv = socketserver.TCPServer(('127.0.0.1', 0), Quiet)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, 'http://127.0.0.1:%d/' % srv.server_address[1]


def get_axe():
    if not os.path.exists(AXE_CACHE):
        os.makedirs(os.path.dirname(AXE_CACHE), exist_ok=True)
        urllib.request.urlretrieve(AXE_URL, AXE_CACHE)
    return open(AXE_CACHE, encoding='utf-8').read()


def page_list():
    files = sorted(glob.glob(os.path.join(SITE, '**', '*.html'), recursive=True))
    return [os.path.relpath(f, SITE).replace(os.sep, '/') for f in files]


MD_PATTERNS = [(r'\|\s*:?-{3,}', 'table separator'), (r'\*\*[^*\s][^*]*\*\*', 'bold markers'), (r'\]\(https?://|\]\([a-z./-]+\.html', 'link syntax'),
               (r'<!--', 'html comment'), (r'(?m)^\s{0,3}#{1,6}\s\S', 'heading marker'), (r'\{:\s*\.', 'attr_list marker')]


def test_every_page(pg, base, pages):
    titles = {}
    for rel in pages:
        msgs, failed = [], []
        handlers = (lambda m: msgs.append(m.text) if m.type in ('error', 'warning') else None,
                    lambda e: msgs.append('pageerror: ' + str(e)),
                    lambda r: failed.append(r.url))
        pg.on('console', handlers[0]); pg.on('pageerror', handlers[1]); pg.on('requestfailed', handlers[2])
        resp = pg.goto(base + rel, wait_until='networkidle')
        check(resp and resp.status == 200, f'[{rel}] HTTP 200', str(resp.status if resp else None))
        check(not msgs, f'[{rel}] no console errors or warnings', '; '.join(msgs)[:200])
        check(not failed, f'[{rel}] no failed requests', ', '.join(failed)[:200])
        info = pg.evaluate("""() => {
            const hs=[...document.querySelectorAll('main h1,main h2,main h3,main h4')].map(h=>+h.tagName[1]);
            const body=document.querySelector('article');
            const clone=body.cloneNode(true); clone.querySelectorAll('pre,code,script,style').forEach(e=>e.remove());
            return {title:document.title, lang:document.documentElement.lang,
              desc:(document.querySelector('meta[name=description]')||{}).content||'',
              h1:document.querySelectorAll('main h1').length, hs, text:clone.innerText,
              main:document.querySelectorAll('main').length, nav:document.querySelectorAll('nav[aria-label=Main]').length,
              imgsNoAlt:[...document.images].filter(i=>!i.hasAttribute('alt')).length}
        }""")
        check(info['h1'] == 1, f'[{rel}] exactly one h1', str(info['h1']))
        skips = [(a, b) for a, b in zip(info['hs'], info['hs'][1:]) if b - a > 1]
        check(not skips, f'[{rel}] no skipped heading levels', str(skips))
        check(info['lang'] == 'en', f'[{rel}] html lang=en')
        check(len(info['desc']) > 10, f'[{rel}] meta description')
        check(info['title'] and info['title'] not in titles, f'[{rel}] unique non-empty title', info['title'])
        titles[info['title']] = rel
        check(info['main'] == 1 and info['nav'] == 1, f'[{rel}] landmarks main and nav')
        check(info['imgsNoAlt'] == 0, f'[{rel}] images have alt text')
        flat = pg.evaluate("""() => [...document.querySelectorAll('article p, article li')]
            .map(e => e.innerText).filter(t => (t.match(/(?:^|\\s)-\\s(?=[A-Za-z(*`])/g) || []).length >= 2 || /(?:^|\\s)1\\.\\s[A-Z(`].*\\s2\\.\\s[A-Z(`]/.test(t)).map(t => t.slice(0, 70))""")
        check(not flat, f'[{rel}] no bullet or numbered lists flattened into paragraphs', '; '.join(flat[:2]))
        for rx, label in MD_PATTERNS:
            m = re.search(rx, info['text'])
            check(not m, f'[{rel}] no leftover Markdown ({label})', (m.group(0)[:60] if m else ''))
        pg.remove_listener('console', handlers[0]); pg.remove_listener('pageerror', handlers[1]); pg.remove_listener('requestfailed', handlers[2])


def test_internal_links(pg, base, pages):
    seen = {}
    for rel in pages:
        pg.goto(base + rel, wait_until='domcontentloaded')
        hrefs = pg.evaluate("[...document.querySelectorAll('a[href]')].map(a=>a.href)")
        for h in hrefs:
            if not h.startswith(base) or h in seen:
                continue
            u = h.split('#')[0]
            if u in seen:
                continue
            r = pg.request.get(u)
            seen[h] = seen[u] = r.status
            check(r.status == 200, f'internal link works: {u.replace(base, "/")} (from {rel})', str(r.status))
        # in-page anchors
        anchors = pg.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].map(a=>a.getAttribute('href').slice(1)).filter(Boolean)")
        for a in anchors:
            check(pg.evaluate("id=>!!document.getElementById(id)", a), f'[{rel}] anchor #{a} exists')


def test_responsive(b, base, pages):
    for w, h in [(360, 740), (768, 1024), (1280, 800), (1920, 1080)]:
        ctx = b.new_context(viewport={'width': w, 'height': h}); pg = ctx.new_page()
        for rel in pages:
            pg.goto(base + rel, wait_until='domcontentloaded')
            over = pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
            check(over <= 1, f'[{rel}] no horizontal scroll at {w}px', f'{over}px overflow')
        ctx.close()


def test_interactions(b, base):
    # theme
    ctx = b.new_context(viewport={'width': 1280, 'height': 800}, color_scheme='light'); pg = ctx.new_page()
    pg.goto(base, wait_until='networkidle')
    before = pg.evaluate("getComputedStyle(document.body).backgroundColor")
    pg.click('#theme'); after = pg.evaluate("getComputedStyle(document.body).backgroundColor")
    check(before != after, 'theme toggle changes colours', f'{before} -> {after}')
    pg.reload(wait_until='networkidle')
    check(pg.evaluate("document.documentElement.getAttribute('data-theme')") == 'dark', 'theme choice persists after reload')
    # countdown
    pg.evaluate("localStorage.clear()"); pg.reload(wait_until='networkidle')
    d = pg.inner_text('#cd-d')
    check(d.isdigit() and 0 <= int(d) <= 60, 'home countdown shows a plausible number of days', d)
    # charts
    pg.wait_for_selector('.bar', timeout=5000)
    check(pg.locator('.bar').count() == 11, 'home bar chart has 11 subjects', str(pg.locator('.bar').count()))
    # search
    pg.click('#q'); pg.fill('#q', 'pipelining')
    pg.wait_for_selector('#results a', timeout=5000)
    top = pg.inner_text('#results a >> nth=0')
    check('ipelin' in top, 'search for "pipelining" returns the pipelining lesson first', top[:80])
    with pg.expect_navigation():
        pg.keyboard.press('Enter')
    pg.wait_for_load_state('networkidle')
    check('/learn/13-pipelining.html' in pg.url, 'search Enter opens the top result', pg.url)
    pg.goto(base, wait_until='networkidle'); pg.keyboard.press('/')
    check(pg.evaluate("document.activeElement.id") == 'q', 'pressing "/" focuses search')
    pg.fill('#q', 'zzzzqqq'); pg.wait_for_selector('#results .empty', timeout=5000)
    check(True, 'search with no match shows an empty-state message')
    pg.keyboard.press('Escape')
    # plan checklist persistence and home progress
    pg.goto(base + 'plan/six-weeks.html', wait_until='networkidle')
    n = pg.locator('li.task input').count()
    check(n >= 25, 'plan page has checkboxes', str(n))
    pg.locator('li.task input').nth(0).check(); pg.locator('li.task input').nth(1).check()
    pg.reload(wait_until='networkidle')
    check(pg.locator('li.task input:checked').count() == 2, 'plan checkboxes persist after reload')
    pg.goto(base, wait_until='networkidle')
    check(not pg.evaluate("document.getElementById('progress-card').hidden"), 'home shows plan progress after ticking items')
    txt = pg.inner_text('#progress-text')
    check(txt.startswith('2 of %d' % n), 'home progress text is correct', txt)
    # topics menu: three levels, loads data, filter works, sub-topic link lands on its anchor
    pg.goto(base, wait_until='networkidle')
    pg.locator('details.mega > summary').click()
    pg.wait_for_selector('.mega-cols section')
    check(pg.locator('.mega-cols section').count() == 11 and pg.locator('.mega-cols details.mt').count() >= 60, 'topics menu lists 11 subjects and 60+ topics')
    pg.locator('.mega-filter').fill('dma')
    check(pg.locator('.mega-cols details.mt[open]').count() >= 1 and pg.locator('.mega-cols a', has_text='DMA modes').count() >= 1, 'topics menu filter finds sub-topics')
    pg.keyboard.press('Escape')
    check(pg.evaluate("!document.querySelector('details.mega').open"), 'Escape closes the topics menu')
    pg.locator('details.mega > summary').click(); pg.locator('.mega-filter').fill('dma modes')
    with pg.expect_navigation():
        pg.locator('.mega-cols a', has_text='DMA modes').first.click()
    check('#' in pg.url and pg.evaluate("!!document.querySelector(':target')"), 'sub-topic link jumps to its anchor', pg.url)
    # notes -> practice: each topic links to its own questions, and the bank opens already filtered
    pg.goto(base + 'notes/coa.html', wait_until='networkidle')
    check(pg.locator('.practice-box').count() >= 4, 'COA notes: each topic has a "Practise this topic" box')
    with pg.expect_navigation():
        pg.locator('.practice-box a', has_text='Cache address split').first.click()
    pg.wait_for_selector('.qcard')
    check('subj=COA' in pg.url and 'tpl=c_cachebits' in pg.url and pg.input_value('#f-s') == 'COA' and pg.input_value('#f-p') == 'c_cachebits', 'a question-type link opens the bank filtered to that subject and type', pg.url)
    check('tag' in pg.inner_text('.qtext').lower() or 'cache' in pg.inner_text('.qtext').lower(), 'the question shown belongs to the chosen type')
    check(pg.locator('#f-t').input_value() == 'Cache & memory hierarchy', 'the topic filter is preselected from the link')
    pg.goto(base + 'notes/os.html', wait_until='networkidle')
    nw = pg.locator('details.worked').count(); check(nw >= 8, f'OS notes show worked examples ({nw})')
    d0 = pg.locator('details.worked').first; d0.locator('summary').click()
    check(d0.evaluate('d=>d.open') and 'worked solution' in d0.inner_text().lower() and d0.locator('ol.steps li').count() >= 2, 'a worked example opens and shows numbered steps')
    # chapter notes, keyword search in the bank, chapter search and deep links, offline worker
    nc = pg.locator('details.chap').count(); check(nc >= 15, f'OS notes carry chapter sections ({nc})')
    pg.goto(base + 'notes/os.html#deadlock--ch3', wait_until='networkidle')
    check(pg.evaluate("document.getElementById('deadlock--ch3').open") and 'banker' in pg.inner_text('#deadlock--ch3').lower(), 'a link to a chapter opens it')
    pg.goto(base + 'practice/question-bank.html', wait_until='networkidle')
    pg.fill('#f-q', 'cache'); pg.wait_for_timeout(500)
    n1 = int(pg.inner_text('#qcount').split()[0]); check(0 < n1 < 3227, f'bank keyword search narrows the questions ({n1})')
    pg.fill('#f-q', 'zzzzqq'); pg.wait_for_timeout(500)
    check(pg.inner_text('#qcount').startswith('0 questions') and 'No question' in pg.inner_text('#qarea'), 'bank search with no match says so')
    pg.goto(base, wait_until='networkidle'); pg.fill('#q', "Banker's algorithm"); pg.wait_for_timeout(700)
    hrefs = [a.get_attribute('href') for a in pg.query_selector_all('#results a')]
    check(any('#deadlock--ch' in (h or '') for h in hrefs), 'site search finds a chapter and links straight to it', str(hrefs))
    pg.wait_for_timeout(1500)
    check(pg.evaluate("'serviceWorker' in navigator && navigator.serviceWorker.getRegistration().then(r => !!r)"), 'the offline service worker registers')
    # review loop: a wrong answer is saved, the type becomes due, and a right answer pushes it out
    pg.goto(base + 'practice/review.html', wait_until='networkidle')
    check('Nothing to review yet' in pg.inner_text('#review'), 'review page starts empty')
    pg.goto(base + 'practice/question-bank.html?subj=COA&topic=Cache%20%26%20memory%20hierarchy&tpl=c_amat', wait_until='networkidle'); pg.wait_for_selector('.qcard')
    pg.fill('.natin', '-98765.4321'); pg.locator('#q-check').click()
    check('Not quite' in pg.inner_text('#qres'), 'a wrong numerical answer is marked wrong')
    pg.goto(base + 'practice/review.html', wait_until='networkidle'); txt = pg.inner_text('#review')
    check('Average memory access time' in txt and '0/1 correct' in txt and pg.locator('details.rev').count() == 1, 'review page lists the type as due and keeps the mistake', txt[:200])
    check(pg.locator('#review a.btn', has_text='Practise').count() >= 1, 'review page links straight to practice for the due type')
    pg.goto(base, wait_until='networkidle'); check(not pg.evaluate("document.getElementById('review-card').hidden"), 'home shows the review card once there is progress')
    # practice: question bank, calculator, mock test with keypad and palette
    pg.goto(base + 'practice/question-bank.html', wait_until='networkidle')
    pg.wait_for_selector('.qcard')
    check(pg.locator('#f-s option').count() == 12 and pg.locator('.qcard').count() == 1, 'question bank shows a question with 11 subject filters')
    pg.locator('#q-reveal').click()
    sol = pg.inner_text('#qres')
    sl = sol.lower(); check('worked solution' in sl and 'method and shortcut' in sl and 'revise' in sl, 'solution shows idea, method, worked solution and a revise link')
    check(pg.locator('#qres a[href*="notes/"]').count() == 1, 'solution links to the matching notes section')
    pg.locator('.calc-open').click()
    pg.locator('#calcbox button[data-k="7"]').click(); pg.locator('#calcbox button[data-k="*"]').click(); pg.locator('#calcbox button[data-k="6"]').click(); pg.locator('#calcbox button[data-k="="]').click()
    check(pg.input_value('.calc-d') == '42', 'on-screen calculator computes 7 × 6', pg.input_value('.calc-d'))
    for k in ['c', 'sqrt(', '1', '6', ')', '+', '2', '^', '3', '=']: pg.locator(f'#calcbox button[data-k="{k}"]').click()
    check(pg.input_value('.calc-d') == '12', 'calculator handles √16 + 2³ = 12', pg.input_value('.calc-d'))
    pg.locator('#calcbox .calc-x').click()
    pg.locator('#f-lad').check(); check('Beginner' in pg.inner_text('#qcount'), 'practice ladder starts at the Beginner level')
    pg.goto(base + 'practice/mock-test.html', wait_until='networkidle'); pg.locator('#m-start').click(); pg.wait_for_selector('.mocklayout')
    check(pg.locator('.sectabs button').count() == 2 and pg.locator('.pal[data-i]').count() == 10, 'mock opens on General Aptitude with 10 palette buttons and two section tabs')
    check(pg.locator('.palgrid .pal.st-na').count() == 1 and pg.locator('.palgrid .pal.st-nv').count() == 9, 'palette shows the current question as not answered and the rest not visited')
    for _ in range(10):
        if pg.locator('.keypad').count():
            for kk in ['1', '2', '.', '5']: pg.locator(f'.keypad button[data-k="{kk}"]').click()
            check(pg.input_value('.natin') == '12.5', 'virtual keypad types 12.5 into a NAT answer')
        elif pg.locator('input[type=radio]').count(): pg.locator('input[type=radio]').first.click()
        elif pg.locator('input[type=checkbox]').count(): pg.locator('input[type=checkbox]').first.click()
        pg.locator('#m-sn').click()
    pg.locator('.sectabs button[data-s="CS"]').click()
    check(pg.locator('.pal[data-i]').count() == 55, 'Computer Science section has 55 questions')
    pg.locator('#m-submit').click if False else None
    pg.once('dialog', lambda d: d.accept()); pg.locator('#m-submit').click(); pg.wait_for_selector('text=Your score')
    check(pg.locator('.rev').count() == 65 and '/ 100' in pg.inner_text('.card h2'), 'submitting scores out of 100 and lists all 65 questions for review')
    # lesson details + pager
    pg.goto(base + 'learn/04-probability.html', wait_until='networkidle')
    det = pg.locator('article details').first
    check(det.evaluate('d=>!d.open'), 'answers start collapsed')
    det.locator('summary').click()
    check(det.evaluate('d=>d.open'), 'answers open on click')
    check('3/10' in det.inner_text(), 'opened answer shows the expected result')
    check(pg.locator('.pager a[rel=next]').count() == 1 and pg.locator('.pager a[rel=prev]').count() == 1, 'lesson has prev and next links')
    # timer
    pg.goto(base + 'practice/timer.html', wait_until='networkidle')
    check(pg.inner_text('#timer-out') == '03:00:00', 'timer starts at 3 hours')
    pg.click('#t-start'); pg.wait_for_timeout(2300); pg.click('#t-pause')
    v = pg.inner_text('#timer-out')
    check(v in ('02:59:57', '02:59:58'), 'timer counts down while running', v)
    pg.wait_for_timeout(1500); check(pg.inner_text('#timer-out') == v, 'timer stops when paused')
    pg.click('#t-reset'); check(pg.inner_text('#timer-out') == '03:00:00', 'timer resets')
    # patterns chart (path depends on base)
    pg.goto(base + 'practice/patterns.html', wait_until='networkidle'); pg.wait_for_selector('.bar', timeout=5000)
    check(pg.locator('.bar').count() == 11, 'patterns page chart loads from a sub-folder')
    ctx.close()
    # mobile menu
    ctx = b.new_context(viewport={'width': 390, 'height': 844}); pg = ctx.new_page()
    pg.goto(base, wait_until='networkidle')
    check(not pg.locator('#nav').is_visible(), 'mobile: main nav hidden at first')
    pg.click('button.menu')
    check(pg.locator('#nav').is_visible() and pg.get_attribute('button.menu', 'aria-expanded') == 'true', 'mobile: Menu button opens nav and sets aria-expanded')
    with pg.expect_navigation():
        pg.locator('#nav a', has_text='Syllabus').click()
    pg.wait_for_load_state('networkidle')
    check('/syllabus/' in pg.url, 'mobile: nav link navigates', pg.url)
    ctx.close()
    # keyboard-only: skip link and focus visible
    ctx = b.new_context(); pg = ctx.new_page(); pg.goto(base, wait_until='networkidle')
    pg.keyboard.press('Tab')
    check(pg.evaluate("document.activeElement.className") == 'skip', 'first Tab stop is the skip link')
    ctx.close()


def test_axe(b, base, pages, axe_src):
    for scheme in ('light', 'dark'):
        ctx = b.new_context(viewport={'width': 1280, 'height': 900}, color_scheme=scheme); pg = ctx.new_page()
        for rel in pages:
            pg.goto(base + rel, wait_until='networkidle'); pg.add_script_tag(content=axe_src)
            res = pg.evaluate("axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}}).then(r=>r.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,t:v.nodes[0].target.join(' ')})))")
            bad = [v for v in res if v['impact'] in ('serious', 'critical', 'moderate')]
            check(not bad, f'[{rel}] axe accessibility ({scheme} theme)', '; '.join(f"{v['id']}({v['impact']}) x{v['n']} e.g. {v['t']}" for v in bad)[:300])
        ctx.close()


def test_external(pg, pages):
    urls = {}
    for rel in pages:
        t = open(os.path.join(SITE, rel), encoding='utf-8').read()
        for u in re.findall(r'href="(https?://[^"]+)"', t):
            urls.setdefault(htmlmod.unescape(u).split('#')[0], rel)
    for u, rel in sorted(urls.items()):
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (link check)'})
            with urllib.request.urlopen(req, timeout=40) as r:
                code = r.status
        except urllib.error.HTTPError as e:
            code = e.code
        except Exception as e:
            code = str(e)[:60]
        check(code == 200, f'external link OK: {u}', f'{code} (on {rel})')


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    srv = None
    if args:
        base = args[0].rstrip('/') + '/'
    else:
        srv, base = serve()
    pages = page_list()
    axe_src = get_axe()
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={'width': 1280, 'height': 800}); pg = ctx.new_page()
        test_every_page(pg, base, pages)
        test_internal_links(pg, base, pages)
        ctx.close()
        test_responsive(b, base, pages)
        test_interactions(b, base)
        test_axe(b, base, pages, axe_src)
        if '--external' in sys.argv:
            ctx = b.new_context(); pg = ctx.new_page(); test_external(pg, pages); ctx.close()
        b.close()
    if srv:
        srv.shutdown()
    failed = [r for r in results if not r[0]]
    print(f'\n{len(results) - len(failed)} passed, {len(failed)} failed, {len(results)} checks on {len(pages)} pages')
    for _, n, d in failed:
        print(' -', n, d)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
