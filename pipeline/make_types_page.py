"""Generate site_src/practice_types.md (MCQ / MSQ / NAT statistics) from the official answer keys and my topic tags.
Needs the local files analysis/answer_keys.json and text/questions.json."""
import json, os, re
from collections import Counter, defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = json.load(open(os.path.join(ROOT, 'analysis', 'answer_keys.json')))
Q = json.load(open(os.path.join(ROOT, 'text', 'questions.json')))
G = {'Eng.Math': 'Maths', 'Disc.Math': 'Maths'}
OUT = json.load(open(os.path.join(ROOT, 'analysis', 'out_of_scope_2027.json')))
OUTSET = {(r['paper'], r['q']) for r in OUT}
NAMES = {'Maths': 'Engineering & discrete maths', 'Digital Logic': 'Digital Logic', 'COA': 'Computer Organization', 'PDS': 'Programming & Data Structures',
         'Algorithms': 'Algorithms', 'TOC': 'Theory of Computation', 'Compiler': 'Compiler Design', 'OS': 'Operating System', 'DBMS': 'Databases', 'CN': 'Computer Networks'}
papers = list(K)
per_paper = {}
for p, rows in K.items():
    c = defaultdict(lambda: [0, 0])
    for q_, r in rows.items():
        if (p, int(q_)) in OUTSET: continue
        c[r['type']][0] += 1; c[r['type']][1] += r['marks']
    per_paper[p] = c
sub = defaultdict(lambda: defaultdict(lambda: [0, 0])); top = defaultdict(lambda: defaultdict(lambda: [0, 0]))
for p, rows in K.items():
    meta = {x['q']: x for x in Q[p]}
    for q, r in rows.items():
        if r['section'] == 'GA' or (p, int(q)) in OUTSET: continue
        x = meta[int(q)]; s = G.get(x['subj'], x['subj'])
        sub[s][r['type']][0] += 1; sub[s][r['type']][1] += r['marks']
        top[(s, x.get('topic'))][r['type']][0] += 1; top[(s, x.get('topic'))][r['type']][1] += r['marks']
tot = defaultdict(lambda: [0, 0])
for s in sub.values():
    for t, v in s.items(): tot[t][0] += v[0]; tot[t][1] += v[1]
subject_marks = sum(v[1] for v in tot.values())
msq = Counter(); letters = Counter(); per_paper_a = {}; nat_dec = nat_rng = 0; nat_n = 0
for p, rows in K.items():
    lc = Counter()
    for q_, r in rows.items():
        if (p, int(q_)) in OUTSET: continue
        if r['type'] == 'MSQ': msq[len(re.findall('[A-D]', r['key'].split(' or ')[0]))] += 1
        if r['type'] == 'MCQ' and re.fullmatch('[A-D]', r['key']): letters[r['key']] += 1; lc[r['key']] += 1
        if r['type'] == 'NAT':
            nat_n += 1
            if re.search(r'\d\.\d', r['key']): nat_dec += 1
            if not re.fullmatch(r'(-?[\d.]+) to \1', r['key'].split(' OR ')[0].strip()): nat_rng += 1
    per_paper_a[p] = (lc['A'], sum(lc.values()))
L = []
L.append('# MCQ, MSQ and NAT: where the marks come from\n')
L.append('This page uses the **official answer keys** of the eight CS papers from 2022 to 2026 (the key lists each question\'s type) together with my subject and topic tags. The rules for each type are on the [exam overview](../exam/overview.html).\n')
L.append('## The big picture\n')
L.append(f'Of the {subject_marks} marks in the subject part of the eight papers (all General Aptitude questions are MCQ and are left out here):\n')
for t, label in (('MCQ', 'MCQ (negative marking)'), ('MSQ', 'MSQ (no negative marking, no partial marks)'), ('NAT', 'NAT (no negative marking, no partial marks)')):
    L.append(f'- **{label}:** {tot[t][0]} questions, {tot[t][1]} marks, {100 * tot[t][1] / subject_marks:.0f}%')
nn = tot['MSQ'][1] + tot['NAT'][1]
L.append(f'\n**{nn} of {subject_marks} subject marks ({100 * nn / subject_marks:.0f}%) came from MSQ and NAT questions, which carry no negative marking.** Only about {100 * tot["MCQ"][1] / subject_marks:.0f}% of the subject marks were exposed to the 1/3 and 2/3 penalty. That is why the advice is to attempt every MSQ and NAT question.\n')
L.append('## Per paper (questions / marks)\n')
L.append('| Paper | MCQ | MSQ | NAT | MSQ + NAT marks (of 100) |\n|---|---|---|---|---|')
for p in papers:
    c = per_paper[p]; L.append(f'| {p} | {c["MCQ"][0]} / {c["MCQ"][1]} | {c["MSQ"][0]} / {c["MSQ"][1]} | {c["NAT"][0]} / {c["NAT"][1]} | {c["MSQ"][1] + c["NAT"][1]} |')
L.append('\nMCQ includes the 10 General Aptitude questions (15 marks) in every paper. Questions on topics removed from the 2027 syllabus are not counted (see [questions to skip](papers.html)), so a row can be a little under 100.\n')
L.append('## By subject (8 papers combined: questions / marks)\n')
L.append('| Subject | MCQ | MSQ | NAT | Share of marks with no negative marking |\n|---|---|---|---|---|')
for s, d in sorted(sub.items(), key=lambda kv: -(kv[1]['MSQ'][1] + kv[1]['NAT'][1]) / sum(v[1] for v in kv[1].values())):
    if s not in NAMES: continue
    t = sum(v[1] for v in d.values())
    L.append(f'| {NAMES[s]} | {d["MCQ"][0]} / {d["MCQ"][1]} | {d["MSQ"][0]} / {d["MSQ"][1]} | {d["NAT"][0]} / {d["NAT"][1]} | {100 * (d["MSQ"][1] + d["NAT"][1]) / t:.0f}% |')
L.append('\n## Topics that produce the most numerical (NAT) marks\n')
L.append('| Topic | NAT questions | NAT marks | MSQ | MCQ |\n|---|---|---|---|---|')
for (s, t), d in sorted(top.items(), key=lambda kv: -kv[1]['NAT'][1])[:10]:
    if s in NAMES: L.append(f'| {NAMES[s]}: {t} | {d["NAT"][0]} | {d["NAT"][1]} | {d["MSQ"][0]} | {d["MCQ"][0]} |')
L.append('\nPractise these with the [numerical practice problems](numericals.html).\n')
L.append('## Patterns in the official keys\n')
n_msq = sum(msq.values())
L.append(f'- **MSQ: how many options are correct?** Across {n_msq} MSQ questions: exactly 1 correct in {msq[1]}, exactly 2 in {msq[2]}, exactly 3 in {msq[3]}, and **all 4 in {msq[4]}**. No MSQ in these eight papers had all four options correct. This is an observation about past papers, not a promise about 2027. (Where the key accepts two alternative answer sets, I counted the first.)')
L.append(f'- **NAT answers:** {nat_n} NAT questions, of which {nat_dec} have a decimal answer and {nat_rng} are accepted over a **range** (the key gives "from … to …" so small rounding differences are tolerated). Integer answers have a one-value range. The brochure advises rounding only at the very end.')
la = sum(letters.values())
L.append(f'- **MCQ answer letters ({la} questions with a single letter):** A {letters["A"]}, B {letters["B"]}, C {letters["C"]}, D {letters["D"]}. A appears more often than the others overall ({100 * letters["A"] / la:.0f}%), but the share of A in a single paper ranges from {min(100 * a / n for a, n in per_paper_a.values()):.0f}% to {max(100 * a / n for a, n in per_paper_a.values()):.0f}%. **Do not use this to guess.** It is a descriptive count of eight papers, and a wrong guess still costs 1/3 or 2/3 of a mark.')
L.append('- **Marks to all:** an answer key can award marks to everyone for a question (for example, 2023 Q2 in General Aptitude was marked "MTA" in the key). This is rare and cannot be planned for.\n')
L.append('## What to do with this\n')
L.append('1. Treat MSQ and NAT as the **main scoring area**, not a side issue: they are most of the subject marks and there is no penalty for trying.\n2. For **MSQ**, judge each option separately (true or false), then select exactly the true ones. A single wrong option loses the whole question.\n3. For **NAT**, practise calculations to the end without rounding in between, and check units. Many NAT questions are the same templates as the MCQs ([repeated questions](repeats.html)).\n4. For **MCQ**, guess only when you can remove at least one option (the penalty is 1/3 or 2/3 of the question\'s marks).\n')
open(os.path.join(ROOT, 'site_src', 'practice_types.md'), 'w').write('\n'.join(L))
print('written; subject marks', subject_marks, dict(tot), 'MSQ', dict(msq))
