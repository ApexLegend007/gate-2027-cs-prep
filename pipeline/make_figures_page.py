"""Generate site_src/practice_figures.md from analysis/figure_questions_confirmed.json (questions I confirmed by looking at the
official papers) joined with the official answer keys (type and marks)."""
import json, os
from collections import Counter, defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = json.load(open(os.path.join(ROOT, 'analysis', 'figure_questions_confirmed.json')))
SUB = {'Digital Logic': 'Digital Logic', 'TOC': 'Theory of Computation', 'DBMS': 'Databases', 'CN': 'Computer Networks', 'PDS': 'Programming & Data Structures',
       'Compiler': 'Compiler Design', 'COA': 'Computer Organization', 'Algorithms': 'Algorithms', 'Maths': 'Maths'}
kind = lambda r: r['figure'].split(' (')[0]
by_kind = defaultdict(list)
for r in rows: by_kind[kind(r)].append(r)
papers = []
for r in rows:
    if r['paper'] not in papers: papers.append(r['paper'])
tot_marks = sum(r['marks'] for r in rows)
L = ['# Figure and table questions: what the diagrams are and how to read them\n']
L.append(f'Some GATE questions cannot be answered without reading a **diagram or a table**: a circuit, an automaton, a graph, a control-flow graph, a routing table. I went through the eight official papers from 2022 to 2026 and looked at the question pages. I confirmed **{len(rows)} figure or table questions worth {tot_marks} marks** (out of 800 marks in eight papers). This site does not reproduce the figures; open the [official papers](papers.html) to see them.\n')
L.append('> **How complete is this?** The list was built by looking at question pages that automatic checks flagged (pictures, vector drawings, words like "shown" or "figure"). I know the automatic detector missed some figures, so the true number is a little higher. Plain data tables (database tables, routing tables, state tables) are included because they are read the same way as a figure.\n')
L.append('## What the figures are\n')
L.append('| Kind | Questions | Marks | Where (paper and question) |\n|---|---|---|---|')
for k, lst in sorted(by_kind.items(), key=lambda kv: -len(kv[1])):
    where = ', '.join(f"{r['paper']} Q{r['q']}" for r in lst)
    L.append(f"| {k} | {len(lst)} | {sum(r['marks'] for r in lst)} | {where} |")
L.append('\n## By subject\n')
bs = defaultdict(lambda: [0, 0])
for r in rows: bs[r['subject']][0] += 1; bs[r['subject']][1] += r['marks']
L.append('| Subject | Figure or table questions | Marks |\n|---|---|---|')
for s, v in sorted(bs.items(), key=lambda kv: -kv[1][0]): L.append(f'| {SUB[s]} | {v[0]} | {v[1]} |')
tc = Counter(r['type'] for r in rows)
L.append(f"\nBy question type: {tc['MCQ']} MCQ, {tc['MSQ']} MSQ and {tc['NAT']} NAT. So figure questions are **not** only multiple-choice: {round(100 * (tc['MSQ'] + tc['NAT']) / len(rows))}% of them are MSQ or NAT, which have no negative marking.\n")
L.append('## Per paper\n')
L.append('| Paper | Count | Questions |\n|---|---|---|')
for p in papers:
    lst = [r for r in rows if r['paper'] == p]
    L.append(f"| {p} | {len(lst)} | " + ', '.join(f"Q{r['q']} {r['figure']}" for r in lst) + ' |')
L.append('\nThe 2026 papers had the fewest confirmed figure questions (2 and 3), the 2023 and 2025 CS1 papers the most (11 each). Do not read a trend into eight papers.\n')
L.append('## How to read each kind of figure\n')
tips = [
 ('Logic circuits', 'Give every gate output a name and write its expression, working from the inputs to the output. Mark each NOT bubble. For multiplexers, write which input is passed for each select value. For a **sequential** circuit write the next-state equations first, then trace the sequence of states from the stated start state. If the question mentions propagation delays or glitches, draw the waveform for the input change.', '[Number representation and K-maps](../learn/09-number-representation.html)'),
 ('Automaton diagrams (DFA/NFA)', 'Turn the picture into a table: one row per state, one column per symbol. Mark the start state (arrow) and accepting states (double circle). Then do what the question asks: test sample strings, build the language description, or find equivalent states.', '[DFAs, regular expressions and the pumping lemma](../learn/26-dfa-regex.html)'),
 ('Data tables (database, routing, state tables)', 'Copy the table to your rough sheet in your own order. For a routing or forwarding table, convert each prefix to its address range and apply **longest prefix match**. For SQL, evaluate the query row by row (join first, then WHERE, then GROUP BY). For an FSM table, list the output for each state and look for states with identical rows.', '[IPv4 and CIDR](../learn/23-ipv4-cidr.html), [SQL and normal forms](../learn/21-sql-normal-forms.html)'),
 ('Block diagrams (memory, data path, systems)', 'Follow the address and data paths. Write down the widths in bits on each line, and compute sizes from them. For a decoder driving chip selects, list which address pattern enables which block.', '[Cache memory](../learn/12-cache-memory.html)'),
 ('Graph drawings', 'Write the adjacency list and the degree of every vertex. For colouring, matching, spanning-tree or shortest-path questions, work on the list instead of the picture. Check for odd cycles (colouring) and for edges with equal weights (several minimum spanning trees).', '[Graph theory](../learn/07-graph-theory.html), [Algorithms](../learn/14-algorithms.html)'),
 ('Control-flow graphs', 'For each basic block write the variables it **uses** before defining and the variables it **defines**. Liveness runs **backwards** (live-out of a block is the union of live-in of its successors). Common subexpressions run **forwards**.', '[Parsing and compilers](../learn/30-parsing-first-follow.html)'),
 ('Tree drawings', 'For B+ trees write the maximum keys per node and apply the split rule, then redraw. For binary trees write the traversal orders. For BFS or DFS write the distance or discovery order of each vertex.', '[Algorithms](../learn/14-algorithms.html)'),
 ('Network, state, ER and list drawings', 'Count first (subnets, states, entities), then compute. For linked lists and stacks, redraw the structure after each operation.', ''),
]
for name, how, lesson in tips:
    L.append(f'- **{name}.** {how}' + (f' Lesson: {lesson}.' if lesson else ''))
L.append('\n## Practice\n')
L.append('1. For every figure question in the table above, redo it once, **writing the table or list first**.\n2. In an exam, copy the figure into your own notation on the scribble pad before solving. It is slower for 30 seconds and faster overall.\n3. Figures are where careless reading costs marks: re-read the labels (which input is which, which state is final, which edge weight) before submitting.\n')
open(os.path.join(ROOT, 'site_src', 'practice_figures.md'), 'w').write('\n'.join(L))
print('written', len(rows), 'questions')
