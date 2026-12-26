"""Builds PRIVATE/paper_questions_by_topic.md: official question text + official key, grouped by subject and topic.
For your own study only. The PRIVATE/ folder is gitignored, so this text is never committed, pushed or deployed
(the GATE organisers' terms do not allow republishing the papers)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda *p: os.path.join(ROOT, *p)
Q = json.load(open(J('text', 'questions.json'))); K = json.load(open(J('analysis', 'answer_keys.json'))); OUT = {(r['paper'], r['q']) for r in json.load(open(J('analysis', 'out_of_scope_2027.json')))}
G = {'Eng.Math': 'Maths', 'Disc.Math': 'Maths'}; groups = {}
for p, o in Q.items():
    for x in o:
        s = G.get(x['subj'], x['subj'])
        if (p, int(x['q'])) in OUT: continue
        groups.setdefault(s, {}).setdefault(x.get('topic') or 'Untagged', []).append((p, x))
os.makedirs(J('PRIVATE'), exist_ok=True)
with open(J('PRIVATE', 'paper_questions_by_topic.md'), 'w') as f:
    f.write('# Official GATE CS questions 2022-2026 by topic (private study copy)\n\nText comes from OCR/extraction, so check wording against the official PDF. Questions on topics removed in 2027 are left out.\n\n')
    for s, tp in groups.items():
        f.write(f'\n# {s}\n')
        for t, items in tp.items():
            f.write(f'\n## {t} ({len(items)} questions)\n')
            for p, x in sorted(items, key=lambda i: (i[0], int(i[1]['q'])), reverse=True):
                k = K[p].get(str(x['q']), {})
                f.write(f"\n**{p} Q{x['q']}** ({x['marks']} mark{'s' if str(x['marks']) != '1' else ''}, {k.get('type', '?')})\n\n{x['text'].strip()}\n\n*Official answer: {k.get('key', '?')}*\n")
print('wrote', J('PRIVATE', 'paper_questions_by_topic.md'))
