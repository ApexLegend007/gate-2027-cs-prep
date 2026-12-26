"""Check that the question numbers in text/questions.json match the official numbering printed in each PDF.
For each question label "Q.n" the text printed next to it is compared with the stored text of question n+shift."""
import fitz, json, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = {'2022': '2022_cs_2022', '2023': '2023_cs_2023', '2024-CS1': '2024_CS124S5', '2024-CS2': '2024_CS224S6',
         '2025-CS1': '2025_CS12025', '2025-CS2': '2025_CS22025', '2026-CS1': '2026_QPs_CS1', '2026-CS2': '2026_QPs_CS2'}
Q = json.load(open(os.path.join(ROOT, 'text', 'questions.json')))
key = lambda s: re.sub(r'[^a-z0-9]', '', re.sub(r'^(gate \d{4} )+', '', s.lower()))[:28]
def labels(doc):
    out = {}
    for page in doc:
        blocks = page.get_text('blocks')
        for b in blocks:
            m = re.match(r'\s*Q\.(\d+)\s*$', b[4])
            if m and int(m.group(1)) not in out:
                y0, y1 = b[1] - 2, b[3] + 2
                body = ' '.join(bb[4] for bb in blocks if bb is not b and bb[0] > b[2] - 1 and y0 <= bb[1] <= y1 + 6)
                out[int(m.group(1))] = key(body)
    return out
bad_total = 0
for p, f in FILES.items():
    doc = fitz.open(os.path.join(ROOT, 'papers_raw', 'official', f + '.pdf'))
    lab = labels(doc); meta = {x['q']: key(x['text']) for x in Q[p]}
    res = {}
    for shift in (-1, 0, 1):
        ok = sum(1 for n, k in lab.items() if 11 <= n <= 65 and k and meta.get(n + shift, '')[:20] == k[:20])
        res[shift] = ok
    print(p, 'labels found:', len([n for n in lab if 11 <= n <= 65]), 'match by shift (json q = label + shift):', res)
