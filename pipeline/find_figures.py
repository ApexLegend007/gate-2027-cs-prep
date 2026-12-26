"""Find which questions contain a figure (image or vector drawing) in the official 2022-2026 CS papers.
For each paper: locate the start of every question ("Q.n" text block), then assign pictures that lie
between one question start and the next. Writes analysis/figure_questions.json and crops to work/figures/.
Small pictures (inline symbols, logos) are ignored."""
import fitz, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'papers_raw', 'official') + '/'
FILES = {'2022': '2022_cs_2022', '2023': '2023_cs_2023', '2024-CS1': '2024_CS124S5', '2024-CS2': '2024_CS224S6',
         '2025-CS1': '2025_CS12025', '2025-CS2': '2025_CS22025', '2026-CS1': '2026_QPs_CS1', '2026-CS2': '2026_QPs_CS2'}
OUT = os.path.join(ROOT, 'work', 'figures')
os.makedirs(OUT, exist_ok=True)
MIN_W, MIN_H = 45, 28           # points; below this a picture is treated as a symbol, not a figure
result = {}
for paper, f in FILES.items():
    doc = fitz.open(SRC + f + '.pdf')
    starts = []   # (page, y, qnum)
    for pno, page in enumerate(doc):
        for b in page.get_text('blocks'):
            m = re.match(r'\s*Q\.(\d+)(?!\s*[–-]\s*Q)', b[4])
            if m and 1 <= int(m.group(1)) <= 65:
                starts.append((pno, b[1], int(m.group(1))))
    starts.sort()
    # question order is sequential; drop duplicates (keep first occurrence)
    seen, order = set(), []
    for s in starts:
        if s[2] not in seen: seen.add(s[2]); order.append(s)
    figs = {}
    def owner(pno, y):
        cur = None
        for (p, yy, q) in order:
            if (p, yy) <= (pno, y): cur = q
            else: break
        return cur
    from collections import Counter
    sig = Counter()
    for page in doc:
        for info in page.get_image_info():
            r_ = fitz.Rect(info['bbox']); sig[(round(r_.width / 6), round(r_.height / 6))] += 1
    repeated = {k for k, n in sig.items() if n >= max(3, 0.3 * len(doc))}      # watermark and header logo (same size on many pages)
    csig = Counter()
    for page in doc:
        dr = [d['rect'] for d in page.get_drawings() if (d['rect'].width > 3 or d['rect'].height > 3) and d['rect'].y0 > 100]
        dr = [r for r in dr if r.width < page.rect.width * 0.95 or r.height > 6]
        cl = []
        for r in sorted(dr, key=lambda r: (r.y0, r.x0)):
            for c in cl:
                if r.intersects(c + (-12, -12, 12, 12)): c |= r; break
            else: cl.append(fitz.Rect(r))
        for c in cl: csig[(round(c.width / 8), round(c.height / 8))] += 1
    repeated_clusters = {k for k, n in csig.items() if n >= max(3, 0.3 * len(doc))}
    for pno, page in enumerate(doc):
        rects = []
        for info in page.get_image_info():
            r = fitz.Rect(info['bbox'])
            if (round(r.width / 6), round(r.height / 6)) in repeated: continue
            if r.width >= MIN_W and r.height >= MIN_H: rects.append(r)
        # vector drawings: merge nearby paths into clusters
        draw = [d['rect'] for d in page.get_drawings() if (d['rect'].width > 3 or d['rect'].height > 3) and d['rect'].y0 > 100]
        draw = [r for r in draw if r.width < page.rect.width * 0.95 or r.height > 6]   # ignore full-width rules
        clusters = []
        for r in sorted(draw, key=lambda r: (r.y0, r.x0)):
            for c in clusters:
                if r.intersects(c + (-12, -12, 12, 12)): c |= r; break
            else: clusters.append(fitz.Rect(r))
        for c in clusters:
            if (round(c.width / 8), round(c.height / 8)) in repeated_clusters: continue          # watermark drawn as vector paths
            if c.width >= MIN_W and c.height >= MIN_H and c.width < page.rect.width * 0.9: rects.append(c)
        for r in rects:
            q = owner(pno, r.y0)
            if q and q > 10:           # GA figures (Q1-10) are skipped: they are not CS topics
                figs.setdefault(q, []).append((pno, [round(v) for v in r]))
    result[paper] = {str(q): v for q, v in sorted(figs.items())}
    print(paper, len(figs), 'figure questions:', sorted(figs))
    # crops for my own review (kept out of the repo)
    for q, lst in figs.items():
        p0 = lst[0][0]; page = doc[p0]
        r = fitz.Rect(0, max(0, min(l[1][1] for l in lst if l[0] == p0) - 120), page.rect.width, min(page.rect.height, max(l[1][3] for l in lst if l[0] == p0) + 20))
        page.get_pixmap(clip=r, dpi=110).save(os.path.join(OUT, f'{paper}_Q{q}.png'))
json.dump(result, open(os.path.join(ROOT, 'analysis', 'figure_questions.json'), 'w'), indent=1)
