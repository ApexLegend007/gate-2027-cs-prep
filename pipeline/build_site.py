"""Build the static site from Markdown. No Node needed.

    pip install markdown
    python3 pipeline/build_site.py

Information architecture (see site_src/ for the content):
  Start            index
  The exam         overview, exam day, score & qualifying marks, after GATE, FAQ
  Syllabus         overview + one page per subject (split from site_src/syllabus_full.md)
  Learn            learning path + lessons (site_src/lessons/NN-name.md), prev/next navigation
  Practice         official papers, how to use past papers, patterns
  Plan             6-week plan, longer plan
  Resources        free resources, sources and fact check
"""
import glob
import html
import json
import os
import re
import shutil

import markdown
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numericals  # noqa: E402  (original NAT practice problems with machine-checked answers)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'site_src')
OUT = os.path.join(ROOT, 'site')
CHECKED = '26 December 2026'

# (section key, label, landing page, [(page file, label), ...])
SECTIONS = [
    ('start', 'Start', 'index.html', []),
    ('exam', 'The exam', 'exam/overview.html', [
        ('exam/overview.html', 'Overview and pattern'),
        ('exam/exam-day.html', 'Exam day'),
        ('exam/scoring.html', 'Score and qualifying marks'),
        ('exam/after-gate.html', 'After GATE'),
        ('exam/faq.html', 'FAQ')]),
    ('syllabus', 'Syllabus', 'syllabus/index.html', []),   # subject pages are added automatically
    ('notes', 'Notes', 'notes/index.html', []),            # one page per subject, added automatically
    ('learn', 'Learn', 'learn/index.html', []),            # lessons are added automatically
    ('practice', 'Practice', 'practice/index.html', [
        ('practice/index.html', 'Practice home'),
        ('practice/question-bank.html', 'Question bank'),
        ('practice/mock-test.html', 'Mock test (GATE pattern)'),
        ('practice/review.html', 'My review'),
        ('practice/papers.html', 'Official papers'),
        ('practice/how-to.html', 'How to use past papers'),
        ('practice/repeats.html', 'Repeated questions'),
        ('practice/types.html', 'MCQ, MSQ, NAT'),
        ('practice/numericals.html', 'Numerical practice'),
        ('practice/figures.html', 'Figure questions'),
        ('practice/timer.html', 'Mock timer'),
        ('practice/patterns.html', 'Patterns in 2022–2026')]),
    ('plan', 'Plan', 'plan/six-weeks.html', [
        ('plan/six-weeks.html', 'Six-week plan'),
        ('plan/crash-course.html', '14-day crash course'),
        ('plan/longer.html', 'Longer plans')]),
    ('more', 'Resources', 'more/resources.html', [
        ('more/resources.html', 'Free resources'),
        ('more/sources.html', 'Sources and fact check'),
        ('more/about.html', 'About this site')]),
]

# subject slug -> (heading text in syllabus_full.md starts with, short label)
SUBJECTS = [
    ('aptitude', '## General Aptitude', 'General Aptitude'),
    ('maths', '## Section 1', 'Engineering Mathematics'),
    ('digital-logic', '## Section 2', 'Digital Logic'),
    ('coa', '## Section 3', 'Computer Organization and Architecture'),
    ('pds', '## Section 4', 'Programming and Data Structures'),
    ('algorithms', '## Section 5', 'Algorithms'),
    ('toc', '## Section 6', 'Theory of Computation'),
    ('compiler', '## Section 7', 'Compiler Design'),
    ('os', '## Section 8', 'Operating System'),
    ('databases', '## Section 9', 'Databases'),
    ('networks', '## Section 10', 'Computer Networks'),
]

SHORT = {'aptitude': 'Aptitude', 'maths': 'Maths', 'digital-logic': 'Digital Logic', 'coa': 'Computer Org.', 'pds': 'Prog. & DS', 'algorithms': 'Algorithms',
         'toc': 'Theory of Comp.', 'compiler': 'Compilers', 'os': 'OS', 'databases': 'Databases', 'networks': 'Networks'}

# slug -> (average marks per paper 2022-26, status chip class, status label)
_AV = json.load(open(os.path.join(ROOT, 'analysis', 'subject_avgs.json')))
SUBJECT_META = {
    'aptitude': (_AV['aptitude'], 'same', 'Unchanged'),
    'maths': (_AV['maths'], 'same', 'Unchanged'),
    'digital-logic': (_AV['digital-logic'], 'reword', 'Reworded'),
    'coa': (_AV['coa'], 'changed', 'Changed for 2027'),
    'pds': (_AV['pds'], 'same', 'Unchanged'),
    'algorithms': (_AV['algorithms'], 'same', 'Unchanged'),
    'toc': (_AV['toc'], 'same', 'Unchanged'),
    'compiler': (_AV['compiler'], 'same', 'Unchanged'),
    'os': (_AV['os'], 'same', 'Unchanged'),
    'databases': (_AV['databases'], 'same', 'Unchanged'),
    'networks': (_AV['networks'], 'changed', 'Changed for 2027'),
}

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · GATE 2027 CS/IT prep</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#3347d9">
<meta property="og:title" content="{title} · GATE 2027 CS/IT prep">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%233347d9'/%3E%3Ctext x='16' y='22' font-size='15' font-family='sans-serif' font-weight='800' text-anchor='middle' fill='white'%3EG27%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="{base}assets/style.css">
<script>try{{var t=localStorage.getItem('gate27-theme');if(t)document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script>
</head>
<body data-base="{base}">
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <a class="brand" href="{base}index.html"><span class="mark" aria-hidden="true">G27</span><span>GATE 2027<span class="brand-sub"> · CS/IT</span></span></a>
  <button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav id="nav" aria-label="Main">{nav}</nav>
  <div class="tools">
    <button class="iconbtn" id="theme" type="button" aria-label="Switch between light and dark theme">Theme</button>
  </div>
  <div class="search" role="search">
    <label class="sr-only" for="q">Search this site</label>
    <input id="q" type="search" role="combobox" aria-autocomplete="list" aria-haspopup="listbox" placeholder="Search (press /)" autocomplete="off" aria-controls="results" aria-expanded="false">
    <div id="results" role="listbox" hidden></div>
  </div>
</header>
{subnav}
<main id="main">
{crumbs}
<article class="prose{cls}">
{body}
</article>
{pager}
</main>
<footer>
  <p>Unofficial, free, non-commercial study site, not affiliated with IIT Madras or the GATE committee.
  Confirm dates and rules in the <a href="https://gate2027ib.iitm.ac.in/GATE2027-IB.pdf" rel="noopener">official GATE 2027 brochure</a>.
  Facts last checked {checked}. See <a href="{base}more/sources.html">sources and fact check</a>.
  Source code: <a href="https://github.com/ApexLegend007/gate-2027-cs-prep" rel="noopener">GitHub</a>.</p>
</footer>
<script src="{base}assets/site.js" defer></script>
</body>
</html>
"""

md = markdown.Markdown(extensions=['tables', 'fenced_code', 'sane_lists', 'attr_list', 'md_in_html'])


ITEM = re.compile(r'^\s*([-*+]|\d+\.)\s+\S')


def fix_tables(text):
    """Python-Markdown needs a blank line before a table or a list that follows a paragraph line.
    Insert one where it is missing, outside code fences."""
    out, prev, fenced = [], '', False
    for line in text.split('\n'):
        if line.lstrip().startswith('```'):
            fenced = not fenced
        elif not fenced and prev.strip():
            is_table = line.lstrip().startswith('|') and not prev.lstrip().startswith('|')
            is_list = bool(ITEM.match(line)) and not ITEM.match(prev) and not prev.startswith((' ', '\t'))
            if is_table or is_list:
                out.append('')
        out.append(line)
        prev = line
    return '\n'.join(out)


def render(text):
    md.reset()
    out = md.convert(fix_tables(text))
    return re.sub(r'<table>(.*?)</table>', r'<div class="tablewrap"><table>\1</table></div>', out, flags=re.S)


def base_of(rel):
    return '../' * rel.count('/')


def section_of(rel, extra):
    for key, label, landing, pages in SECTIONS:
        if rel == landing or rel in [p for p, _ in pages]:
            return key
    for key, pages in extra.items():
        if rel in [p for p, _ in pages]:
            return key
    return 'start'


def _slugid(h):
    return re.sub(r'[^a-z0-9]+', '-', h.lower()).strip('-')


def topics_menu(base):
    """Header menu; the three-level tree (subject > topic > sub-topic) is loaded from data/topics.json when it is opened."""
    return ('<details class="mega"><summary>Topics</summary><div class="mega-panel" role="region" aria-label="All subjects, topics and sub-topics">'
            '<div class="mega-top"><p class="mega-help">Pick a subject, open a topic, jump to a sub-topic. <b>F</b> = Foundation notes, <b>A</b> = Advancing notes.</p>'
            '<input type="search" class="mega-filter" placeholder="Filter topics…" aria-label="Filter topics"></div>'
            f'<div class="mega-cols" data-src="{base}data/topics.json" data-base="{base}">Loading topics… <noscript>Open the <a href="{base}notes/index.html">notes index</a> instead.</noscript></div></div></details>')


def nav_html(active_key, base):
    out = []
    for key, label, landing, _ in SECTIONS:
        cur = ' aria-current="page"' if key == active_key else ''
        out.append(f'<a href="{base}{landing}"{cur}>{label}</a>')
        if key == 'syllabus':
            out.append(topics_menu(base))
    return ''.join(out)


def subnav_html(key, rel, base, extra):
    pages = []
    for k, label, landing, pgs in SECTIONS:
        if k == key:
            pages = pgs or extra.get(k, [])
    if not pages:
        return ''
    items = []
    for p, label in pages:
        cur = ' aria-current="page"' if p == rel else ''
        items.append(f'<a href="{base}{p}"{cur}>{html.escape(label)}</a>')
    if len(pages) > 14:   # many pages (the 31 lessons): keep the bar short and put the full list in a menu
        cur_label = next((l for p, l in pages if p == rel), None)
        first = f'<a href="{base}{pages[0][0]}"' + (' aria-current="page"' if pages[0][0] == rel else '') + f'>{html.escape(pages[0][1])}</a>'
        idx = next((i for i, (p, _) in enumerate(pages) if p == rel), -1)
        prev_l = f'<a href="{base}{pages[idx - 1][0]}" rel="prev">← Previous</a>' if idx > 1 else ''
        next_l = f'<a href="{base}{pages[idx + 1][0]}" rel="next">Next →</a>' if 0 <= idx < len(pages) - 1 else ''
        menu = ''.join(f'<li>{items[i]}</li>' for i in range(1, len(items)))
        return (f'<nav class="subnav subnav-compact" aria-label="In this section">{first}<details class="lessonmenu"><summary>{html.escape("All lessons (" + str(len(pages) - 1) + ")")}'
                f'</summary><ol>{menu}</ol></details>{prev_l}{next_l}' + (f'<span class="here">{html.escape(cur_label)}</span>' if cur_label and idx > 0 else '') + '</nav>')
    return f'<nav class="subnav" aria-label="In this section">{"".join(items)}</nav>'


def crumbs_html(rel, title, key, base):
    if rel == 'index.html':
        return ''
    label = next(l for k, l, _, _ in SECTIONS if k == key)
    landing = next(lp for k, _, lp, _ in SECTIONS if k == key)
    parts = [f'<a href="{base}index.html">Home</a>']
    if rel != landing:
        parts.append(f'<a href="{base}{landing}">{html.escape(label)}</a>')
    parts.append(f'<span>{html.escape(title)}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' › '.join(parts) + '</nav>'


SEARCH = []


def write_page(rel, title, body_md, extra, desc='', pager='', body_html_after='', wide=False):
    base = base_of(rel)
    key = section_of(rel, extra)
    body = render(body_md) + body_html_after
    doc = TEMPLATE.format(
        title=html.escape(title), desc=html.escape(desc or title), base=base,
        nav=nav_html(key, base), subnav=subnav_html(key, rel, base, extra),
        crumbs=crumbs_html(rel, title, key, base), body=body, pager=pager, checked=CHECKED, cls=' wide' if wide else '')
    plain = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', '', body))))
    section = next((l for k, l, _, _ in SECTIONS if k == key), '')
    SEARCH.append({'t': title, 'u': rel, 's': section, 'x': plain[:6000]})
    out = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(doc)


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def title_of(text, default='GATE 2027'):
    m = re.search(r'^# (.+)$', text, re.M)
    return m.group(1).strip() if m else default


def meta_of(text):
    meta = {}
    for m in re.finditer(r'<!--\s*(\w+):\s*(.+?)\s*-->', text):
        meta[m.group(1)] = m.group(2)
    return meta


def split_syllabus(text):
    """Return (intro, {slug: markdown}) from syllabus_full.md."""
    heads = []
    for slug, prefix, label in SUBJECTS:
        i = text.find('\n' + prefix)
        heads.append((i, slug, label))
    heads = sorted(h for h in heads if h[0] >= 0)
    # the diff section starts at '# 2026'
    diff_i = text.find('\n# 2026')
    intro = text[:heads[0][0]]
    pages = {}
    for n, (i, slug, label) in enumerate(heads):
        j = heads[n + 1][0] if n + 1 < len(heads) else (diff_i if diff_i > 0 else len(text))
        chunk = text[i:j].strip('\n').strip().rstrip('-').strip()
        pages[slug] = chunk
    diff = re.sub(r'^# ', '## ', text[diff_i:].strip(), count=1) if diff_i > 0 else ''
    return intro, pages, diff


TOPIC_STATS = json.load(open(os.path.join(ROOT, 'topic_stats.json')))
STAT_KEYS = {'Maths': 'Maths', 'Digital Logic': 'Digital Logic', 'COA': 'COA', 'PDS': 'PDS', 'Algorithms': 'Algorithms', 'TOC': 'TOC', 'Compiler': 'Compiler', 'OS': 'OS', 'DBMS': 'DBMS', 'CN': 'CN'}
LESSON_TITLES = {}


BEGINNER = {}
def load_chapters(slug):
    """site_src/chapters/<slug>.md: '## Topic heading' then '### Sub-topic title' + body. Returns {topic: [(title, body)]}."""
    fp = os.path.join(SRC, 'chapters', slug + '.md')
    out = {}
    if not os.path.exists(fp):
        return out
    topic = None; cur = None
    for ln in open(fp, encoding='utf-8').read().split('\n'):
        if ln.startswith('## '):
            topic = ln[3:].strip(); out.setdefault(topic, []); cur = None
        elif ln.startswith('### ') and topic:
            cur = [ln[4:].strip(), []]; out[topic].append(cur)
        elif cur is not None:
            cur[1].append(ln)
    return {k: [(t, '\n'.join(b).strip()) for t, b in v] for k, v in out.items()}


def chapters_md(topic_id, chaps):
    if not chaps:
        return []
    L = ['', f'### Chapter notes: sub-topics in depth {{.lvl-c #{topic_id}-chapters}}', '',
         f'*{len(chaps)} sub-topics explained in full. Open one at a time.*', '']
    for n, (t, body) in enumerate(chaps, 1):
        L += [f'<details class="chap" id="{topic_id}--ch{n}" markdown="1">', f'<summary>{t}</summary>', '', body, '', '</details>', '']
    return L

for _l in open(os.path.join(ROOT, 'pipeline', 'beginner.txt'), encoding='utf-8').read().strip().split('\n'):
    _p = _l.split('|'); BEGINNER[(_p[0], _p[1])] = tuple(_p[2:6])
TOPIC_Q = json.load(open(os.path.join(ROOT, 'analysis', 'topic_questions.json')))
IDEAS = json.load(open(os.path.join(ROOT, 'analysis', 'question_ideas.json')))


def pyq_block(subj, tag):
    rows = sorted(TOPIC_Q.get(subj, {}).get(tag, []), key=lambda r: (r[0], r[1]), reverse=True)
    if not rows:
        return ''
    body = ''.join(f'<tr><td>{r[0]}</td><td>Q{r[1]}</td><td>{html.escape(IDEAS[f"{r[0]}|{r[1]}"])}</td><td>{r[2]}</td><td>{r[3]}</td><td>{html.escape(str(r[4]))}</td></tr>' for r in rows)
    return (f'<details class="pyq"><summary>Official past questions on this topic ({len(rows)}, with the official answer key)</summary>'
            f'<p>The summaries are my own short descriptions of each question\'s idea, not its wording. Open the question paper from the <a href="../practice/papers.html">papers page</a>, solve the question yourself, then compare with the key. '
            f'Papers are linked, not copied. For NAT questions the key shows the accepted range.</p>'
            f'<div class="tablewrap"><table><thead><tr><th>Paper</th><th>Question</th><th>What it tests (my summary)</th><th>Marks</th><th>Type</th><th>Official answer</th></tr></thead><tbody>{body}</tbody></table></div></details>')


TYPES = json.load(open(os.path.join(ROOT, 'site', 'data', 'types.json')))
BANK = json.load(open(os.path.join(ROOT, 'site', 'data', 'bank.json')))
_WSEEN = set()


def _qhtml(text):
    parts = text.split('```'); out = ''
    for i, ptxt in enumerate(parts):
        if i % 2:
            out += '<pre><code>' + html.escape(re.sub(r'^[a-z]*\n', '', ptxt).rstrip('\n')) + '</code></pre>'
        else:
            out += ''.join(f'<p>{html.escape(x).replace(chr(10), "<br>")}</p>' for x in ptxt.split('\n\n') if x.strip())
    return out


def _example(q, label):
    body = _qhtml(q['text'])
    if q.get('svg'):
        body += '<figure class="qfig">' + q['svg'].replace('role="img"', 'role="img" aria-label="Figure for this example"') + '</figure>'
    if q['kind'] == 'NAT':
        ans = f'<b>{q["answer"]}</b>'
    elif q['kind'] == 'MCQ':
        body += '<ol type="A">' + ''.join(f'<li>{html.escape(o)}</li>' for o in q['options']) + '</ol>'; ans = f'<b>{chr(65 + q["answer"])}.</b> {html.escape(q["options"][q["answer"]])}'
    else:
        body += '<ol type="A">' + ''.join(f'<li>{html.escape(o)}</li>' for o in q['options']) + '</ol>'; ans = ', '.join(f'<b>{chr(65 + i)}</b>' for i in q['answer'])
    st = re.split(r'(?=Step \d+: )', q['explain']); st = [s for s in st if s.strip()]
    work = '<ol class="steps">' + ''.join(f'<li>{html.escape(re.sub("^Step \\d+: ", "", s).strip())}</li>' for s in st) + '</ol>' if len(st) > 1 else f'<p>{html.escape(q["explain"])}</p>'
    return (f'<details class="worked"><summary>{label}: {html.escape(TYPES.get(q["tpl"], {}).get("label", ""))} <span class="pill lvt{q["tier"]}">{["", "Beginner", "Intermediate", "Advanced"][q["tier"]]}</span></summary>'
            f'<div class="qtext">{body}</div><p class="ans"><b>Answer:</b> {ans}</p><h4>Worked solution</h4>{work}'
            + (f'<p class="tip"><b>Shortcut.</b> {html.escape(q["tip"])}</p>' if q.get('tip') else '') + '</details>')


def worked_block(subj, tag):
    if (subj, tag) in _WSEEN:
        return ''
    qs = [q for q in BANK if q['subj'] == subj and q['topic'] == tag]
    if not qs:
        return ''
    _WSEEN.add((subj, tag)); good = lambda q: re.match(r'Step 1: ', q['explain'])
    srt = sorted((q for q in qs if good(q)), key=lambda q: (q['tpl'], int(q['id'].rsplit('-', 1)[1])))
    ex = []
    first = next((q for q in srt if q['tier'] == 1), None) or (srt[0] if srt else None)
    if first: ex.append(first)
    second = next((q for q in srt if q['tier'] == 3 and q['tpl'] != (first or {}).get('tpl')), None) or next((q for q in srt if q['tier'] >= 2 and q['tpl'] != (first or {}).get('tpl')), None) or next((q for q in srt if q['tpl'] != (first or {}).get('tpl')), None)
    if second: ex.append(second)
    tips = {}
    for q in qs:
        tips.setdefault(q['tpl'], (TYPES.get(q['tpl'], {}).get('label', q['tpl']), q.get('tip', ''), q.get('mistake', '')))
    items = ''.join(f'<li><b>{html.escape(l)}.</b> {html.escape(t)}' + (f' <span class="trap"><b>Trap:</b> {html.escape(m)}</span>' if m else '') + '</li>' for l, t, m in sorted(tips.values()) if t)
    h = '<h3 class="lvl-w">Worked examples</h3>' + ''.join(_example(q, f'Example {i + 1}') for i, q in enumerate(ex))
    if items:
        h += f'<h3 class="lvl-w">Shortcuts and traps</h3><ul class="traps">{items}</ul>'
    return h


_PSEEN = set()


def practice_box(subj, tag):
    from urllib.parse import quote
    ts = sorted(((k, v) for k, v in TYPES.items() if v['subj'] == subj and v['topic'] == tag), key=lambda kv: kv[1]['label'])
    if not ts or (subj, tag) in _PSEEN:
        return ''
    _PSEEN.add((subj, tag)); total = sum(v['n'] for _, v in ts); q = f'../practice/question-bank.html?subj={quote(subj)}&topic={quote(tag)}'
    items = ''.join(f'<li><a href="{q}&tpl={k}">{html.escape(v["label"])}</a> <span class="muted">({v["n"]})</span></li>' for k, v in ts)
    return (f'<div class="practice-box"><p><b>Practise this topic</b>: <a class="btn small" href="{q}">All {total} questions</a></p>'
            f'<p class="muted">Or pick a question type (each opens the question bank on just that type, with fresh numbers every time):</p><ul>{items}</ul></div>')


_SEEN = set()


def expand_directives(text):
    """{{stat Subject|Topic tag}} -> past-paper frequency line (+ the question list the first time a tag appears); {{lesson slug}} -> link to the worked lesson."""
    def stat(m):
        subj, tag = m.group(1).strip(), m.group(2).strip()
        v = TOPIC_STATS.get(subj, {}).get(tag)
        if not v:
            raise SystemExit(f'notes: unknown stat tag {subj}|{tag}')
        tail = m.group(3)
        line = f'*Past papers 2022–2026: average {v["avg_marks"]:.1f} marks per paper, asked in {v["papers_present"]} of 8 papers (questions on removed 2027 topics not counted).*'
        line = '<div class="stat" markdown="1">\n' + line + tail + '\n</div>'
        if (subj, tag) not in _SEEN:
            _SEEN.add((subj, tag))
            line += '\n\n' + pyq_block(subj, tag) + '\n\n' + practice_box(subj, tag) + '\n'
        return line
    def lesson(m):
        slug = m.group(1).strip()
        hit = next((n for n in LESSON_TITLES if slug in n[3:]), None)
        return f'Worked lesson: [{LESSON_TITLES[hit]}](../learn/{hit}.html).' if hit else ''
    text = re.sub(r'\{\{worked ([^|}]+)\|([^}]+)\}\}', lambda m: worked_block(m.group(1).strip(), m.group(2).strip()), text)
    text = re.sub(r'\{\{practice ([^|}]+)\|([^}]+)\}\}', lambda m: practice_box(m.group(1).strip(), m.group(2).strip()), text)
    text = re.sub(r'\{\{lesson ([^}]+)\}\}', lesson, text)
    return re.sub(r'\{\{stat ([^|}]+)\|([^}]+)\}\}([^\n]*)', stat, text)


def fmt_answer(a):
    return str(int(a)) if isinstance(a, float) and a == int(a) else str(a)


def numericals_md():
    groups = {}
    for p in numericals.PROBLEMS:
        groups.setdefault(p['subject'], []).append(p)
    out = ['# Numerical-answer (NAT) practice\n',
           f'{len(numericals.PROBLEMS)} original problems in the style of GATE numerical-answer questions, grouped by subject. '
           'Try each one on paper first, then open the answer. **Every answer on this page was recomputed by a program** (the C programs were compiled and run, the SQL was run in SQLite, '
           'the rest was calculated in Python), and the test suite checks it on every change. The problems are mine, not copied from any paper.\n',
           'Remember the rules from the [exam overview](../exam/overview.html): type the number on the on-screen keypad, give exactly the number of decimal places the question asks for, '
           'and round only at the very end. There is no negative marking for NAT, so always type an answer. '
           'The [question types page](types.html) shows which topics produce the most NAT marks.\n']
    n = 0
    for subj, lst in groups.items():
        out.append(f'## {subj}\n')
        for p in lst:
            n += 1
            out.append(f'### Problem {n}: {p["topic"]}\n\n{p["text"]}\n\n<details markdown="1"><summary>Answer and solution</summary>\n\n'
                       f'**Answer: {fmt_answer(p["answer"])}**\n\n{p["solution"]}\n\n</details>\n')
    return '\n'.join(out)


def main():
    # remove previously generated pages (keep assets and data)
    for d in os.listdir(OUT) if os.path.isdir(OUT) else []:
        pth = os.path.join(OUT, d)
        if os.path.isdir(pth) and d not in ('assets', 'data'):
            shutil.rmtree(pth)
        elif d.endswith('.html'):
            os.remove(pth)
    # ---------- lessons ----------
    lessons = []
    for p in sorted(glob.glob(os.path.join(SRC, 'lessons', '*.md'))):
        text = read(p)
        name = os.path.basename(p)[:-3]
        lessons.append({'name': name, 'rel': f'learn/{name}.html', 'text': text,
                        'title': title_of(text), 'meta': meta_of(text)})
    for l in lessons: LESSON_TITLES[l['name']] = l['title']
    lesson_pages = [(l['rel'], f"{n + 1:02d} {l['meta'].get('short', l['title'])}") for n, l in enumerate(lessons)]

    # ---------- syllabus ----------
    full = read(os.path.join(SRC, 'syllabus_full.md'))
    intro, subj_md, diff_md = split_syllabus(full)
    subj_pages = [(f'syllabus/{slug}.html', SHORT.get(slug, label)) for slug, _, label in SUBJECTS]
    notes_pages = [(f'notes/{slug}.html', SHORT.get(slug, label)) for slug, _, label in SUBJECTS]
    extra = {'syllabus': [('syllabus/index.html', 'Overview')] + subj_pages,
             'notes': [('notes/index.html', 'How to use')] + notes_pages,
             'learn': [('learn/index.html', 'Learning path')] + lesson_pages}

    # syllabus overview
    ov = read(os.path.join(SRC, 'syllabus_index.md'))
    n_les = {slug: sum(1 for l in lessons if l['meta'].get('subjectslug') == slug) for slug, _, _ in SUBJECTS}
    rows = ''.join(
        f'<a class="card" href="{slug}.html"><span class="chip {SUBJECT_META[slug][1]}">{SUBJECT_META[slug][2]}</span>'
        f'<h3>{html.escape(label)}</h3><p class="marks">{SUBJECT_META[slug][0]} <span class="muted" style="font-size:.85rem;font-weight:500">marks per paper</span></p>'
        f'<p class="muted">{n_les[slug]} lesson{"s" if n_les[slug] != 1 else ""} written</p></a>' for slug, _, label in SUBJECTS)
    write_page('syllabus/index.html', title_of(ov), ov, extra, wide=True,
               desc='Official GATE 2027 CS/IT syllabus by subject with 2026 to 2027 changes',
               body_html_after=f'<h2>Subjects</h2><div class="grid">{rows}</div>' + render(diff_md))

    # subject pages
    for slug, prefix, label in SUBJECTS:
        chunk = subj_md[slug]
        first, _, rest = chunk.partition('\n')
        status = re.sub(r'^## (Section \d+ — )?', '', first)
        status = status.replace(label, '', 1).strip()
        status = status.strip('()').strip()
        status = re.sub(r'^\((.*)\)$', r'\1', status)
        status = status.replace('(PYQ avg', 'PYQ avg').replace('marks)', 'marks').strip(' —')
        chunk = f'# {label}\n\n<p class="muted">{status}</p>\n{rest}'
        rel = f'syllabus/{slug}.html'
        related = [l for l in lessons if l['meta'].get('subjectslug') == slug]
        after = ''
        if related:
            lis = ''.join(f'<li><a href="../{l["rel"]}">{html.escape(l["title"])}</a></li>' for l in related)
            after = f'<h2>Lessons for this subject</h2><ul>{lis}</ul>'
        else:
            after = '<h2>Lessons for this subject</h2><p>No lesson written yet. Practise with this subject\'s questions in the <a href="../practice/papers.html">official past papers</a>.</p>'
        i = [s for s, _, _ in SUBJECTS].index(slug)
        prev_l = f'<a rel="prev" href="{SUBJECTS[i-1][0]}.html">← {SUBJECTS[i-1][2]}</a>' if i > 0 else '<span></span>'
        next_l = f'<a rel="next" href="{SUBJECTS[i+1][0]}.html">{SUBJECTS[i+1][2]} →</a>' if i + 1 < len(SUBJECTS) else '<span></span>'
        pager = f'<nav class="pager" aria-label="Subjects">{prev_l}{next_l}</nav>'
        write_page(rel, title_of(chunk), chunk, extra, desc=f'GATE 2027 CS/IT syllabus: {label}', pager=pager, body_html_after=after)

    # ---------- lessons ----------
    for n, l in enumerate(lessons):
        prev_l = f'<a rel="prev" href="{lessons[n-1]["name"]}.html">← {html.escape(lessons[n-1]["title"])}</a>' if n > 0 else '<span></span>'
        next_l = f'<a rel="next" href="{lessons[n+1]["name"]}.html">{html.escape(lessons[n+1]["title"])} →</a>' if n + 1 < len(lessons) else '<span></span>'
        pager = f'<nav class="pager" aria-label="Lessons">{prev_l}{next_l}</nav>'
        slug = l['meta'].get('subjectslug')
        back = f'<p class="muted">Subject page: <a href="../syllabus/{slug}.html">{html.escape(l["meta"].get("subject", ""))}</a></p>' if slug else ''
        write_page(l['rel'], l['title'], l['text'], extra, pager=pager, body_html_after=back)

    # notes
    ni = read(os.path.join(SRC, 'notes_index.md'))
    cards = ''.join(f'<a class="card" href="{slug}.html"><h3>{html.escape(label)}</h3><p class="muted">Topic notes at two levels: foundation and advancing.</p></a>' for slug, _, label in SUBJECTS)
    write_page('notes/index.html', title_of(ni), ni, extra, wide=True, body_html_after=f'<h2>Subjects</h2><div class="grid">{cards}</div>')
    for slug, _, label in SUBJECTS:
        np_ = os.path.join(SRC, 'notes', slug + '.md')
        if not os.path.exists(np_):
            continue
        raw_md = read(np_); raw_tags = {}; _h = None
        for _ln in raw_md.split('\n'):
            _m = re.match(r'^## (.+)$', _ln)
            if _m: _h = _m.group(1)
            _t = re.search(r'\{\{(?:stat|practice) ([^|}]+)\|([^}]+)\}\}', _ln)
            if _t and _h and _h not in raw_tags: raw_tags[_h] = (_t.group(1).strip(), _t.group(2).strip())
        txt = expand_directives(raw_md)
        cur_id = ''; cur_h = ''; lines = []; sec_tag = None
        CH = load_chapters(slug)
        def flush_worked():
            nonlocal sec_tag
            if cur_h in CH: lines.extend(chapters_md(cur_id, CH.pop(cur_h)))
            if sec_tag: lines.extend(['', '{{worked ' + sec_tag[0] + '|' + sec_tag[1] + '}}', ''])
            sec_tag = None
        for ln in txt.split('\n'):
            m2 = re.match(r'^## (.+)$', ln)
            if m2: flush_worked()
            if m2: sec_tag = raw_tags.get(m2.group(1))
            if m2: cur_id = _slugid(m2.group(1))
            if m2: cur_h = m2.group(1)
            if ln == '### Foundation':
                b = BEGINNER.get((slug, cur_h))
                if b:
                    what, why, pic, first = b
                    items = ''.join(f'- {x.strip()}\n' for x in first.split(';'))
                    lines += [f'### Start here: for beginners {{.lvl-s #{cur_id}-start}}', '', f'**What it is.** {what}', '', f'**Why it matters.** {why}', '', f'**Picture it.** {pic}', '', '**Learn these first:**', ''] + items.rstrip('\n').split('\n') + ['']
                ln = f'### Foundation {{.lvl-f #{cur_id}-foundation}}'
            elif False: pass
            elif ln == '### Advancing': ln = f'### Advancing {{.lvl-a #{cur_id}-advancing}}'
            lines.append(ln)
        flush_worked()
        if CH: raise SystemExit(f'chapters for unknown topic in {slug}: {list(CH)}')
        txt = '\n'.join(lines)
        txt = re.sub(r'\{\{worked ([^|}]+)\|([^}]+)\}\}', lambda m: worked_block(m.group(1).strip(), m.group(2).strip()), txt)
        heads = re.findall(r'^## (.+)$', txt, flags=re.M)
        ids = {h: _slugid(h) for h in heads}
        txt = re.sub(r'^## (.+)$', lambda m: f'## {m.group(1)} {{#{ids[m.group(1)]}}}', txt, flags=re.M)
        toc = '<details class="toc" open><summary>Jump to a topic (' + str(len(heads)) + ')</summary><ol>' + ''.join(f'<li><a href="#{ids[h]}">{html.escape(h)}</a></li>' for h in heads) + '</ol></details>\n\n'
        first = txt.index('\n## ')
        txt = txt[:first] + '\n\n' + toc + txt[first:]
        i = [x for x, _, _ in SUBJECTS].index(slug)
        pv = f'<a rel="prev" href="{SUBJECTS[i-1][0]}.html">← {SUBJECTS[i-1][2]}</a>' if i > 0 else '<span></span>'
        nx = f'<a rel="next" href="{SUBJECTS[i+1][0]}.html">{SUBJECTS[i+1][2]} →</a>' if i + 1 < len(SUBJECTS) else '<span></span>'
        write_page(f'notes/{slug}.html', title_of(txt), txt, extra, pager=f'<nav class="pager" aria-label="Subjects">{pv}{nx}</nav>')
        # one search entry per chapter, so searching finds a sub-topic and jumps straight to it
        _html = render(txt)
        for _m in re.finditer(r'(?s)<details class="chap" id="([^"]+)"[^>]*>\s*<summary>(.*?)</summary>(.*?)</details>', _html):
            _body = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', _m.group(3)))).strip()
            SEARCH.append({'t': html.unescape(re.sub(r'<[^>]+>', '', _m.group(2))), 'u': f'notes/{slug}.html#{_m.group(1)}', 's': 'Notes · ' + label, 'x': _body[:1800]})

    # sub-topic anchors + topics.json for the header menu
    tree = []
    for slug, _, label in SUBJECTS:
        fp = os.path.join(OUT, 'notes', slug + '.html')
        if not os.path.exists(fp):
            continue
        page = open(fp, encoding='utf-8').read(); topics = []; cur = None; used = {}
        def add_id(m):
            nonlocal cur
            lead = re.sub(r'<[^>]+>', '', m.group(1)).strip().rstrip(':').strip()
            sid = f'{cur["id"]}--{_slugid(lead)[:40]}' if cur else _slugid(lead)
            used[sid] = used.get(sid, 0) + 1
            if used[sid] > 1:
                sid += f'-{used[sid]}'
            if cur and 1 < len(lead) < 60:
                cur['subs'].append({'t': lead, 'id': sid})
            return f'<li id="{sid}"><strong>{m.group(1)}</strong>'
        out = []
        for chunk in re.split(r'(?=<h2 )', page):
            m2 = re.match(r'<h2 id="([^"]+)">(.*?)</h2>', chunk)
            if m2:
                cur = {'t': re.sub(r'<[^>]+>', '', m2.group(2)), 'id': m2.group(1), 'subs': []}
                if not cur['t'].startswith('Practice questions'):
                    topics.append(cur)
                else:
                    cur = None
            chunk = re.sub(r'<li><strong>(.*?)</strong>', add_id, chunk) if cur else chunk
            out.append(chunk)
        open(fp, 'w', encoding='utf-8').write(''.join(out))
        tree.append({'slug': slug, 'label': SHORT.get(slug, label), 'full': label, 'topics': topics})
    json.dump(tree, open(os.path.join(OUT, 'data', 'topics.json'), 'w'), ensure_ascii=False, separators=(',', ':'))

    # learn index
    learn = read(os.path.join(SRC, 'learn_index.md'))
    items = ''.join(
        f'<a class="card" href="{l["name"]}.html"><span class="chip">{n + 1:02d}</span><span class="chip">{html.escape(l["meta"].get("subject", ""))}</span>'
        f'<h3>{html.escape(l["title"])}</h3><p class="muted">{html.escape(l["meta"].get("weight", ""))}</p></a>' for n, l in enumerate(lessons))
    write_page('learn/index.html', title_of(learn), learn, extra, wide=True, body_html_after=f'<h2>Lessons, in learning order</h2><div class="grid">{items}</div>')

    # ---------- plain pages ----------
    plain = {
        'index.md': 'index.html',
        'exam_overview.md': 'exam/overview.html', 'exam_day.md': 'exam/exam-day.html',
        'exam_scoring.md': 'exam/scoring.html', 'exam_after.md': 'exam/after-gate.html', 'exam_faq.md': 'exam/faq.html',
        'practice_index.md': 'practice/index.html', 'practice_bank.md': 'practice/question-bank.html', 'practice_mock.md': 'practice/mock-test.html', 'practice_review.md': 'practice/review.html', 'practice_papers.md': 'practice/papers.html', 'practice_howto.md': 'practice/how-to.html', 'practice_timer.md': 'practice/timer.html', 'practice_repeats.md': 'practice/repeats.html', 'practice_types.md': 'practice/types.html', 'practice_figures.md': 'practice/figures.html',
        'practice_patterns.md': 'practice/patterns.html',
        'plan_six_weeks.md': 'plan/six-weeks.html', 'plan_longer.md': 'plan/longer.html', 'plan_crash_course.md': 'plan/crash-course.html',
        'more_resources.md': 'more/resources.html', 'more_sources.md': 'more/sources.html', 'more_about.md': 'more/about.html',
    }
    for src, rel in plain.items():
        p = os.path.join(SRC, src)
        if not os.path.exists(p):
            print('missing', src)
            continue
        t = read(p)
        first = next((l for l in t.split('\n') if l.strip() and not l.startswith(('#', '<', '|', '-', '*', '`', '!'))), '')
        dsc = re.sub(r'[*_`]|\[([^\]]*)\]\([^)]*\)', lambda m: m.group(1) or '', first).strip()
        dsc = (dsc[:157].rsplit(' ', 1)[0] + '…') if len(dsc) > 160 else dsc
        write_page(rel, title_of(t), t, extra, desc=dsc, wide=(rel in ('index.html', 'practice/index.html', 'practice/question-bank.html', 'practice/mock-test.html', 'practice/review.html', 'plan/crash-course.html')))

    os.makedirs(os.path.join(OUT, 'data'), exist_ok=True)
    with open(os.path.join(OUT, 'data', 'search.json'), 'w', encoding='utf-8') as f:
        json.dump(SEARCH, f, ensure_ascii=False, separators=(',', ':'))
    nm = numericals_md()
    write_page('practice/numericals.html', 'Numerical-answer (NAT) practice', nm, extra, desc='Original NAT-style practice problems with verified answers')
    print(f'built {len(plain)} pages, {len(subj_pages)} subject pages, {len(lessons)} lessons')


if __name__ == '__main__':
    main()
