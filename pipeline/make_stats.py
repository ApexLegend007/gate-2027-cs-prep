"""Recompute every statistic that depends on my tagged questions, counting only questions that are within the 2027 syllabus.

Inputs : text/questions.json (local; subject/topic tags), analysis/answer_keys.json, analysis/out_of_scope_2027.json
Outputs: analysis/subject_avgs.json, topic_stats.json, subject_marks_2022_2026.csv, site/data/subjects.json,
         and it rewrites the marked regions / table rows in site_src/practice_patterns.md, practice_papers.md and syllabus_full.md.
Questions listed in analysis/out_of_scope_2027.json rely on topics the 2027 syllabus removed and are excluded everywhere."""
import csv, json, os, re
from collections import defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda *p: os.path.join(ROOT, *p)
Q = json.load(open(J('text', 'questions.json'))); OUT = json.load(open(J('analysis', 'out_of_scope_2027.json')))
OUTSET = {(r['paper'], r['q']) for r in OUT}
G = {'Eng.Math': 'Maths', 'Disc.Math': 'Maths'}
ORDER = ['Aptitude', 'Maths', 'Digital Logic', 'COA', 'PDS', 'Algorithms', 'TOC', 'Compiler', 'OS', 'DBMS', 'CN']
SLUG = {'Aptitude': 'aptitude', 'Maths': 'maths', 'Digital Logic': 'digital-logic', 'COA': 'coa', 'PDS': 'pds', 'Algorithms': 'algorithms', 'TOC': 'toc', 'Compiler': 'compiler', 'OS': 'os', 'DBMS': 'databases', 'CN': 'networks'}
CHART = {'Aptitude': 'General Aptitude', 'Maths': 'Maths (Eng+Discrete)', 'Digital Logic': 'Digital Logic', 'COA': 'COA', 'PDS': 'PDS', 'Algorithms': 'Algorithms', 'TOC': 'TOC', 'Compiler': 'Compiler', 'OS': 'OS', 'DBMS': 'Databases', 'CN': 'Networks'}
papers = list(Q)
pm = defaultdict(lambda: defaultdict(int)); removed = defaultdict(int); agg = defaultdict(lambda: defaultdict(lambda: {'m': 0, 'p': set()}))
for p, o in Q.items():
    for x in o:
        s = G.get(x['subj'], x['subj'])
        if (p, x['q']) in OUTSET: removed[p] += x['marks']; continue
        pm[p][s] += x['marks']
        if s != 'Aptitude':
            a = agg[s][x.get('topic') or 'UNTAGGED']; a['m'] += x['marks']; a['p'].add(p)
tot = {s: sum(pm[p][s] for p in papers) for s in ORDER}
avg = {s: tot[s] / len(papers) for s in ORDER}
# ---- files
avgs = {SLUG[s]: ('15' if s == 'Aptitude' else (f'≈{avg[s]:.0f}' if s == 'Maths' else f'{avg[s]:.1f}')) for s in ORDER}
json.dump(avgs, open(J('analysis', 'subject_avgs.json'), 'w'), indent=1, ensure_ascii=False)
json.dump([{'label': CHART[s], 'value': round(avg[s], 1)} for s in sorted(ORDER, key=lambda s: -avg[s])], open(J('site', 'data', 'subjects.json'), 'w'))
json.dump({s: {t: {'avg_marks': a['m'] / len(papers), 'papers_present': len(a['p'])} for t, a in v.items()} for s, v in agg.items()}, open(J('topic_stats.json'), 'w'), indent=1)

# ---- per-topic question index (numbers only, no question text) for the Notes pages
KEYS = json.load(open(J('analysis', 'answer_keys.json'))); tq = defaultdict(lambda: defaultdict(list)); missing = []
for p_, o in Q.items():
    for x in o:
        sj = G.get(x['subj'], x['subj'])
        if sj == 'Aptitude' or (p_, x['q']) in OUTSET or int(x['q']) in {y for y in ()}: continue
        k_ = KEYS[p_].get(str(x['q']))
        if not k_: missing.append((p_, x['q'])); continue
        tq[sj][x.get('topic') or 'UNTAGGED'].append([p_, int(x['q']), int(x['marks']), k_['type'], k_['key']])
if missing: print('questions without a key:', missing)
json.dump({s_: dict(v) for s_, v in tq.items()}, open(J('analysis', 'topic_questions.json'), 'w'), ensure_ascii=False)
w = csv.writer(open(J('subject_marks_2022_2026.csv'), 'w', newline='')); w.writerow(['paper'] + ORDER + ['removed_in_2027'])
for p in papers: w.writerow([p] + [pm[p][s] for s in ORDER] + [removed[p]])
# ---- patterns page
hdr = ['Paper', 'Apt', 'Maths', 'DL', 'COA', 'PDS', 'Algo', 'TOC', 'Comp', 'OS', 'DBMS', 'CN', 'Total']
rows = ['| ' + ' | '.join(hdr) + ' |', '|' + '---|' * len(hdr)]
for p in papers: rows.append(f'| {p} | ' + ' | '.join(str(pm[p][s]) for s in ORDER) + f' | {sum(pm[p].values())} |')
rows.append('| **Avg** | ' + ' | '.join(('15' if s == 'Aptitude' else f'{avg[s]:.1f}') for s in ORDER) + f' | {sum(avg.values()):.1f} |')
table = '\n'.join(rows) + '\n\nEach row totals 100 marks minus the marks of questions on topics the 2027 syllabus removed (see the next section), so a row can be a little under 100.'
big = max((s for s in ORDER if s != 'Aptitude'), key=lambda s: avg[s]); small = min((s for s in ORDER if s != 'Aptitude'), key=lambda s: avg[s])
subj = (f'1. **Subjects:** {CHART[big]} ({avg[big]:.1f}) and Aptitude (15) are the biggest; PDS averages {avg["PDS"]:.1f}. Every subject averages at least {avg[small]:.1f} marks ({CHART[small]}), so none is skippable.')
def region(path, tag, body):
    s = open(path).read(); a = f'<!-- {tag} -->'; b = f'<!-- /{tag} -->'
    i, j = s.index(a) + len(a), s.index(b); open(path, 'w').write(s[:i] + '\n' + body + '\n' + s[j:])
region(J('site_src', 'practice_patterns.md'), 'STATS-TABLE', table); region(J('site_src', 'practice_patterns.md'), 'STATS-SUBJ', subj)
# ---- the list of questions to skip
sk = [f'## Questions to skip in old papers\n\nThese {len(OUT)} questions ({sum(r["marks"] for r in OUT)} marks) from 2022–2026 depend on topics that the 2027 syllabus **removed**, so they are left out of every count and list on this site. You can ignore them when practising.\n',
      '| Paper | Question | Marks | Why |\n|---|---|---|---|'] + [f'| {r["paper"]} | Q{r["q"]} | {r["marks"]} | {r["reason"]} |' for r in sorted(OUT, key=lambda r: (r['paper'], r['q']))]
region(J('site_src', 'practice_papers.md'), 'SKIP', '\n'.join(sk))
# ---- syllabus page: topic rows and headings
TAG = {  # (subject, row label in syllabus_full.md) -> topic tag
 ('Maths', 'Graph theory'): 'Graph theory', ('Maths', 'Linear algebra'): 'Linear algebra', ('Maths', 'Probability & statistics'): 'Probability & statistics',
 ('Maths', 'Sets, relations, functions, groups, lattices'): 'Sets, relations, functions, groups, lattices', ('Maths', 'Calculus'): 'Calculus',
 ('Maths', 'Combinatorics & recurrences'): 'Combinatorics & recurrences', ('Maths', 'Propositional & first-order logic'): 'Logic',
 ('Digital Logic', 'Number representation & arithmetic'): 'Number representation & arithmetic', ('Digital Logic', 'Boolean algebra / K-map'): 'Boolean algebra / K-map',
 ('Digital Logic', 'Sequential circuits'): 'Sequential circuits', ('Digital Logic', 'Combinational circuits'): 'Combinational circuits',
 ('COA', 'Cache & memory hierarchy'): 'Cache & memory hierarchy', ('COA', 'Pipelining, hazards, CPU performance'): 'Pipelining, hazards, CPU performance',
 ('COA', 'Instructions & addressing modes'): 'Instructions & addressing modes', ('COA', 'I/O'): 'I/O (interrupt, DMA, disk)', ('COA', 'ALU / control unit'): 'ALU / data path / control unit',
 ('PDS', 'C programming (pointers, recursion, output)'): 'C programming (pointers, recursion, output)', ('PDS', 'Trees, BST, heaps'): 'Trees, BST, heaps',
 ('PDS', 'Stacks & queues'): 'Stacks & queues', ('PDS', 'Arrays & hashing'): 'Arrays & hashing', ('PDS', 'Linked lists'): 'Linked lists',
 ('Algorithms', 'Graph traversal & shortest paths'): 'Graph traversal & shortest paths', ('Algorithms', 'Asymptotics & recurrences'): 'Asymptotics & recurrences',
 ('Algorithms', 'Greedy & MST'): 'Greedy & MST', ('Algorithms', 'Sorting, searching & data-structure ops'): 'Sorting, searching & data-structure ops',
 ('Algorithms', 'Hashing'): 'Hashing', ('Algorithms', 'Dynamic programming'): 'Dynamic programming',
 ('TOC', 'Regular languages, DFA/NFA, regex'): 'Regular languages, DFA/NFA, regex', ('TOC', 'CFG & PDA'): 'CFG & PDA',
 ('TOC', 'Pumping lemma & closure properties'): 'Pumping lemma & closure properties', ('TOC', 'Turing machines & undecidability'): 'Turing machines & undecidability',
 ('Compiler', 'Parsing'): 'Parsing (LL/LR/FIRST/FOLLOW)', ('Compiler', 'Intermediate code, optimisation, data flow'): 'Intermediate code, optimisation, data flow',
 ('Compiler', 'Syntax-directed translation'): 'Syntax-directed translation', ('Compiler', 'Lexical analysis'): 'Lexical analysis', ('Compiler', 'Runtime environments'): 'Runtime environments / symbol table',
 ('OS', 'Memory management / virtual memory'): 'Memory management/virtual memory', ('OS', 'CPU / I/O scheduling'): 'CPU/IO scheduling',
 ('OS', 'System calls, processes, threads, IPC'): 'System calls/processes/threads/IPC', ('OS', 'Synchronization / concurrency'): 'Synchronization/concurrency',
 ('OS', 'File systems'): 'File systems', ('OS', 'Deadlock'): 'Deadlock',
 ('DBMS', 'Relational algebra / tuple calculus / SQL'): 'Relational algebra/calculus/SQL', ('DBMS', 'Normal forms & dependencies'): 'Normal forms/dependencies',
 ('DBMS', 'Transactions & concurrency control'): 'Transactions/concurrency control', ('DBMS', 'Indexing / file organization'): 'Indexing/file organization (B/B+)',
 ('DBMS', 'ER model / relational model'): 'ER/relational model',
 ('CN', 'IP (fragmentation, CIDR, NAT)'): 'IP (fragmentation, CIDR, NAT)', ('CN', 'Transport (TCP)'): 'Transport (TCP flow/congestion, sockets)', ('CN', 'Data link'): 'Data link (errors, MAC, Ethernet)',
 ('CN', 'Application (DNS, HTTP)'): 'Application (DNS, HTTP)', ('CN', 'Routing'): 'Routing (DV/LS)', ('CN', 'Layering / switching / metrics'): 'Layering/switching/metrics'}
path = J('site_src', 'syllabus_full.md'); s = open(path).read(); cur = None; lines = []; miss = []
HEAD = {'Engineering Mathematics': 'Maths', 'Digital Logic': 'Digital Logic', 'Computer Organization and Architecture': 'COA', 'Programming and Data Structures': 'PDS', 'Algorithms': 'Algorithms',
        'Theory of Computation': 'TOC', 'Compiler Design': 'Compiler', 'Operating System': 'OS', 'Databases': 'DBMS', 'Computer Networks': 'CN'}
for line in s.split('\n'):
    m = re.match(r'^## (?:Section \d+ — )?(.*?) \(PYQ avg ≈ [\d.]+ marks', line)
    if m:
        cur = HEAD[m.group(1)]
        line = re.sub(r'PYQ avg ≈ [\d.]+ marks', f'PYQ avg ≈ {avg[cur]:.1f} marks', line, count=1)
    elif line.startswith('## '): cur = None
    r = re.match(r'^\| ([^|]+?) \| (.+) \| ([\d.—]+) \| ([\d—]+) \|$', line)
    if r and cur and (cur, r.group(1)) in TAG:
        a = agg[cur].get(TAG[(cur, r.group(1))])
        line = f'| {r.group(1)} | {r.group(2)} | {a["m"] / len(papers):.1f} | {len(a["p"])} |' if a else line
    elif r and cur and r.group(3) != '—' and r.group(1) != 'Topic': miss.append((cur, r.group(1)))
    lines.append(line)
open(path, 'w').write('\n'.join(lines))
print('avg', {CHART[s]: round(avg[s], 1) for s in ORDER}); print('removed marks per paper', dict(removed)); print('unmapped rows', miss)
