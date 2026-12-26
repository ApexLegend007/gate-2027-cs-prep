"""Build the static site: site_src/*.md  ->  site/*.html  (no Node needed).
Run:  python3 pipeline/build_site.py
"""
import markdown, os, re, json, html, datetime, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'site_src')
OUT = os.path.join(ROOT, 'site')
CHECKED = '2026-12-26'   # date the facts were last checked against official pages

NAV = [
    ('index.html', 'Home'),
    ('syllabus.html', 'Syllabus 2027'),
    ('learn.html', 'Learn'),
    ('plan.html', 'Study plan'),
    ('patterns.html', 'Past-paper patterns'),
    ('papers.html', 'Papers'),
    ('resources.html', 'Resources'),
    ('sources.html', 'Sources & facts'),
]

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · GATE 2027 CS/IT prep</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="{base}assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <a class="brand" href="{base}index.html">GATE 2027 · CS/IT</a>
  <button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav id="nav" aria-label="Main">{nav}</nav>
</header>
<main id="main">
{body}
</main>
<footer>
  <p>Unofficial study site. Always confirm dates and rules in the <a href="https://gate2027ib.iitm.ac.in/GATE2027-IB.pdf" rel="noopener">official GATE 2027 brochure</a>.
  Facts last checked {checked}. Not affiliated with IIT Madras or the GATE committee. Free, non-commercial.</p>
</footer>
<script src="{base}assets/site.js" defer></script>
</body>
</html>
"""


def nav_html(active, base):
    items = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == active else ''
        items.append(f'<a href="{base}{href}"{cur}>{label}</a>')
    return ''.join(items)


def render(md_text):
    return markdown.markdown(md_text, extensions=['tables', 'fenced_code', 'toc', 'sane_lists'],
                             extension_configs={'toc': {'permalink': False}})


def page(path_md, out_rel, title=None, desc='', extra_after=''):
    text = open(path_md, encoding='utf-8').read()
    m = re.match(r'^# (.+)$', text, re.M)
    title = title or (m.group(1) if m else 'GATE 2027')
    body = render(text) + extra_after
    base = '../' * out_rel.count('/')
    doc = TEMPLATE.format(title=html.escape(title), desc=html.escape(desc or title), base=base,
                          nav=nav_html(out_rel, base), body=f'<article class="prose">{body}</article>', checked=CHECKED)
    out = os.path.join(OUT, out_rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(doc)
    return title


def main():
    os.makedirs(OUT, exist_ok=True)
    # static pages from markdown
    pages = {
        'index.md': 'index.html', 'syllabus.md': 'syllabus.html', 'plan.md': 'plan.html',
        'patterns.md': 'patterns.html', 'papers.md': 'papers.html', 'resources.md': 'resources.html',
        'sources.md': 'sources.html',
    }
    for src, out in pages.items():
        p = os.path.join(SRC, src)
        if os.path.exists(p):
            page(p, out)
    # lessons
    lessons = []
    for p in sorted(glob.glob(os.path.join(SRC, 'lessons', '*.md'))):
        name = os.path.basename(p)[:-3]
        t = page(p, f'lessons/{name}.html')
        first = open(p, encoding='utf-8').read().split('\n')
        meta = {}
        for line in first[:6]:
            mm = re.match(r'<!--\s*(\w+):\s*(.+?)\s*-->', line)
            if mm:
                meta[mm.group(1)] = mm.group(2)
        lessons.append((name, t, meta))
    # learn index
    rows = ''.join(f'<li><a href="lessons/{n}.html">{html.escape(t)}</a>'
                   f'{" — " + html.escape(m["subject"]) if "subject" in m else ""}'
                   f'{" · " + html.escape(m["weight"]) if "weight" in m else ""}</li>' for n, t, m in lessons)
    learn_md = open(os.path.join(SRC, 'learn.md'), encoding='utf-8').read() if os.path.exists(os.path.join(SRC, 'learn.md')) else '# Learn\n'
    tmp = os.path.join(SRC, '_learn_tmp.md')
    open(tmp, 'w', encoding='utf-8').write(learn_md)
    page(tmp, 'learn.html', extra_after=f'<h2>Lessons available</h2><ul class="lessons">{rows}</ul>')
    os.remove(tmp)
    print('built', len(pages), 'pages +', len(lessons), 'lessons')


if __name__ == '__main__':
    main()
