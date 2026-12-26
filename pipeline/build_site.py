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
import os
import re
import shutil

import markdown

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
    ('learn', 'Learn', 'learn/index.html', []),            # lessons are added automatically
    ('practice', 'Practice', 'practice/papers.html', [
        ('practice/papers.html', 'Official papers'),
        ('practice/how-to.html', 'How to use past papers'),
        ('practice/repeats.html', 'Repeated questions'),
        ('practice/timer.html', 'Mock timer'),
        ('practice/patterns.html', 'Patterns in 2022–2026')]),
    ('plan', 'Plan', 'plan/six-weeks.html', [
        ('plan/six-weeks.html', 'Six-week plan'),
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
{subnav}
<main id="main">
{crumbs}
<article class="prose">
{body}
</article>
{pager}
</main>
<footer>
  <p>Unofficial, free, non-commercial study site, not affiliated with IIT Madras or the GATE committee.
  Confirm dates and rules in the <a href="https://gate2027ib.iitm.ac.in/GATE2027-IB.pdf" rel="noopener">official GATE 2027 brochure</a>.
  Facts last checked {checked}. See <a href="{base}more/sources.html">sources and fact check</a>.</p>
</footer>
<script src="{base}assets/site.js" defer></script>
</body>
</html>
"""

md = markdown.Markdown(extensions=['tables', 'fenced_code', 'sane_lists', 'attr_list', 'md_in_html'])


def render(text):
    md.reset()
    return md.convert(text)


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


def nav_html(active_key, base):
    out = []
    for key, label, landing, _ in SECTIONS:
        cur = ' aria-current="page"' if key == active_key else ''
        out.append(f'<a href="{base}{landing}"{cur}>{label}</a>')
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


def write_page(rel, title, body_md, extra, desc='', pager='', body_html_after=''):
    base = base_of(rel)
    key = section_of(rel, extra)
    body = render(body_md) + body_html_after
    doc = TEMPLATE.format(
        title=html.escape(title), desc=html.escape(desc or title), base=base,
        nav=nav_html(key, base), subnav=subnav_html(key, rel, base, extra),
        crumbs=crumbs_html(rel, title, key, base), body=body, pager=pager, checked=CHECKED)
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
    diff = text[diff_i:].strip() if diff_i > 0 else ''
    return intro, pages, diff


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
    lesson_pages = [(l['rel'], l['title']) for l in lessons]

    # ---------- syllabus ----------
    full = read(os.path.join(SRC, 'syllabus_full.md'))
    intro, subj_md, diff_md = split_syllabus(full)
    subj_pages = [(f'syllabus/{slug}.html', label) for slug, _, label in SUBJECTS]
    extra = {'syllabus': [('syllabus/index.html', 'Overview')] + subj_pages,
             'learn': [('learn/index.html', 'Learning path')] + lesson_pages}

    # syllabus overview
    ov = read(os.path.join(SRC, 'syllabus_index.md'))
    rows = ''.join(f'<li><a href="{slug}.html">{html.escape(label)}</a></li>' for slug, _, label in SUBJECTS)
    write_page('syllabus/index.html', title_of(ov), ov, extra,
               desc='Official GATE 2027 CS/IT syllabus by subject with 2026 to 2027 changes',
               body_html_after=f'<h2>Subjects</h2><ul class="grid-list">{rows}</ul>' + render(diff_md))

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
            after = '<h2>Lessons for this subject</h2><p>No lesson written yet. Use the topic checklist above with the official past papers.</p>'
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

    # learn index
    learn = read(os.path.join(SRC, 'learn_index.md'))
    items = ''.join(
        f'<li><a href="{l["name"]}.html">{html.escape(l["title"])}</a> <span class="muted">· {html.escape(l["meta"].get("subject", ""))}'
        f'{" · " + html.escape(l["meta"]["weight"]) if "weight" in l["meta"] else ""}</span></li>' for l in lessons)
    write_page('learn/index.html', title_of(learn), learn, extra, body_html_after=f'<h2>Lessons written so far</h2><ol class="lessons">{items}</ol>')

    # ---------- plain pages ----------
    plain = {
        'index.md': 'index.html',
        'exam_overview.md': 'exam/overview.html', 'exam_day.md': 'exam/exam-day.html',
        'exam_scoring.md': 'exam/scoring.html', 'exam_after.md': 'exam/after-gate.html', 'exam_faq.md': 'exam/faq.html',
        'practice_papers.md': 'practice/papers.html', 'practice_howto.md': 'practice/how-to.html', 'practice_timer.md': 'practice/timer.html', 'practice_repeats.md': 'practice/repeats.html',
        'practice_patterns.md': 'practice/patterns.html',
        'plan_six_weeks.md': 'plan/six-weeks.html', 'plan_longer.md': 'plan/longer.html',
        'more_resources.md': 'more/resources.html', 'more_sources.md': 'more/sources.html', 'more_about.md': 'more/about.html',
    }
    for src, rel in plain.items():
        p = os.path.join(SRC, src)
        if not os.path.exists(p):
            print('missing', src)
            continue
        t = read(p)
        write_page(rel, title_of(t), t, extra)

    print(f'built {len(plain)} pages, {len(subj_pages)} subject pages, {len(lessons)} lessons')


if __name__ == '__main__':
    main()
