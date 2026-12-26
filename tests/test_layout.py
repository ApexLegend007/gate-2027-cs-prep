"""Responsive layout audit. Opens EVERY page (and the interactive practice screens) at phone, tablet, laptop and wide-desktop sizes and checks for the
things that make a page feel cramped or broken: sideways scrolling, text clipped by its container, fixed panels covering content, tap targets that are too small,
and body text that is too small. Optional first argument: a live URL instead of the local site."""
import glob, http.server, functools, os, sys, threading
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = []
def check(ok, name, detail=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else f'   {detail}'))
VIEWS = [('phone-360', 360, 740, True), ('phone-390', 390, 844, True), ('tablet-768', 768, 1024, True), ('laptop-1024', 1024, 768, False), ('desktop-1440', 1440, 900, False)]
AUDIT = """() => {
  const out = {}; const vw = innerWidth;
  out.hscroll = document.documentElement.scrollWidth - vw;
  const body = parseFloat(getComputedStyle(document.querySelector('.prose, main') || document.body).fontSize); out.font = body;
  // clipped / overflowing blocks (ignore scrollable wrappers and the header menu)
  out.over = [...document.querySelectorAll('main *')].filter(e => { const r = e.getBoundingClientRect(); if (!r.width || e.closest('.tablewrap,pre,svg,.mega-cols,.calc,.palgrid,.qfig')) return false; return r.right > vw + 1 || r.left < -1; }).slice(0, 3).map(e => e.tagName + '.' + e.className);
  // tap targets
  out.small = [...document.querySelectorAll('main a:not(.crumbs a), main button, main input:not([type=checkbox]):not([type=radio]), main select, header button, .subnav a')].filter(e => { const r = e.getBoundingClientRect(); if (!r.width || e.closest('p,li,td,th,summary,.crumbs')) return false; return r.height < 30 && getComputedStyle(e).display !== 'inline'; }).length;
  // fixed/sticky panels covering the reading column
  const toc = document.querySelector('details.toc'); out.tocOverlap = false;
  if (toc && getComputedStyle(toc).position === 'fixed') { const t = toc.getBoundingClientRect(), p = (document.querySelector('.prose') || document.body).getBoundingClientRect(); out.tocOverlap = t.left < p.left + Math.min(p.width, 736) - 4 && t.right > p.left && t.bottom > 0; }
  const h = document.querySelector('header.top'); out.header = h ? h.getBoundingClientRect().height : 0; out.vh = innerHeight;
  const par = [...document.querySelectorAll('.prose p')].slice(0, 20); out.measure = par.length ? Math.max(...par.map(p => p.getBoundingClientRect().width / parseFloat(getComputedStyle(p).fontSize))) : 0;
  return out; }"""
def run(base):
    pages = sorted(os.path.relpath(p, os.path.join(ROOT, 'site')) for p in glob.glob(os.path.join(ROOT, 'site', '**', '*.html'), recursive=True))
    with sync_playwright() as p:
        b = p.chromium.launch(); bad = {k: [] for k in ('hscroll', 'over', 'font', 'tap', 'toc', 'header', 'measure')}
        for name, w, h, mob in VIEWS:
            ctx = b.new_context(viewport={'width': w, 'height': h}, is_mobile=mob, has_touch=mob, device_scale_factor=1); pg = ctx.new_page()
            for rel in pages:
                pg.goto(base + rel, wait_until='load'); pg.wait_for_timeout(120); a = pg.evaluate(AUDIT); tag = f'{name} {rel}'
                if a['hscroll'] > 1: bad['hscroll'].append((tag, a['hscroll']))
                if a['over']: bad['over'].append((tag, a['over']))
                if a['font'] < 15: bad['font'].append((tag, a['font']))
                if mob and a['small'] > 6: bad['tap'].append((tag, a['small']))
                if a['tocOverlap']: bad['toc'].append(tag)
                if a['header'] > a['vh'] * 0.3: bad['header'].append((tag, a['header']))
                if w >= 768 and a['measure'] > 95: bad['measure'].append((tag, round(a['measure'])))
            # interactive screens at this size
            pg.goto(base + 'practice/question-bank.html', wait_until='load'); pg.wait_for_selector('.qcard'); pg.locator('#q-reveal').click(); a = pg.evaluate(AUDIT); tag = f'{name} bank+solution'
            if a['hscroll'] > 1: bad['hscroll'].append((tag, a['hscroll']))
            pg.locator('.calc-open').click(); box = pg.locator('#calcbox').bounding_box()
            check(box and box['x'] >= 0 and box['x'] + box['width'] <= w + 1 and box['y'] >= 0 and box['y'] + box['height'] <= h + 1, f'[{name}] calculator fits inside the screen', str(box))
            pg.locator('#calcbox .calc-x').click()
            pg.goto(base + 'practice/mock-test.html', wait_until='load'); pg.locator('#m-start').click(); pg.wait_for_selector('.mocklayout'); a = pg.evaluate(AUDIT); tag = f'{name} mock'
            if a['hscroll'] > 1: bad['hscroll'].append((tag, a['hscroll']))
            kp = pg.locator('.keypad')
            pal = pg.locator('.palette').bounding_box(); main = pg.locator('.qcard').bounding_box()
            check(pal['x'] + pal['width'] <= w + 1 and (pal['x'] >= main['x'] + main['width'] - 1 or pal['y'] >= main['y'] + main['height'] - 1), f'[{name}] mock palette sits beside or below the question, not over it', f'{pal} {main}')
            for _ in range(10):
                if pg.locator('.keypad').count(): break
                pg.locator('#m-sn').click()
            if pg.locator('.keypad').count():
                kb = pg.locator('.keypad button').first.bounding_box(); check(kb['height'] >= 34 and kb['width'] >= 34, f'[{name}] keypad buttons are large enough to tap', str(kb))
            ctx.close()
        for k, v in bad.items(): check(not v, f'no {k} problems across {len(pages)} pages × {len(VIEWS)} screen sizes', v[:6])
        b.close()
def main():
    if len(sys.argv) > 1: run(sys.argv[1].rstrip('/') + '/')
    else:
        class H(http.server.SimpleHTTPRequestHandler):
            def log_message(self, *a): pass
        srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=os.path.join(ROOT, 'site'))); threading.Thread(target=srv.serve_forever, daemon=True).start()
        run(f'http://127.0.0.1:{srv.server_address[1]}/')
    print(f'\n{sum(res)} passed, {len(res) - sum(res)} failed, {len(res)} checks'); sys.exit(0 if all(res) else 1)
main()
