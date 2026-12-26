# Figure and table questions: what the diagrams are and how to read them

Some GATE questions cannot be answered without reading a **diagram or a table**: a circuit, an automaton, a graph, a control-flow graph, a routing table. I went through the eight official papers from 2022 to 2026 and looked at the question pages. I confirmed **49 figure or table questions worth 87 marks** (out of 800 marks in eight papers). This site does not reproduce the figures; open the [official papers](papers.html) to see them.

> **How complete is this?** The list was built by looking at question pages that automatic checks flagged (pictures, vector drawings, words like "shown" or "figure"). I know the automatic detector missed some figures, so the true number is a little higher. Plain data tables (database tables, routing tables, state tables) are included because they are read the same way as a figure.

## What the figures are

| Kind | Questions | Marks | Where (paper and question) |
|---|---|---|---|
| data table | 10 | 20 | 2022 Q55, 2022 Q56, 2023 Q61, 2023 Q65, 2024-CS1 Q58, 2025-CS1 Q40, 2025-CS1 Q55, 2025-CS1 Q59, 2025-CS2 Q53, 2026-CS1 Q37 |
| logic circuit | 9 | 15 | 2023 Q21, 2023 Q43, 2023 Q44, 2024-CS1 Q28, 2024-CS1 Q64, 2024-CS2 Q50, 2025-CS1 Q60, 2025-CS2 Q31, 2026-CS2 Q59 |
| automaton diagram | 8 | 12 | 2022 Q12, 2023 Q14, 2023 Q19, 2024-CS1 Q50, 2024-CS2 Q22, 2024-CS2 Q41, 2025-CS1 Q50, 2026-CS2 Q47 |
| block diagram | 5 | 9 | 2022 Q40, 2023 Q42, 2023 Q62, 2025-CS1 Q27, 2025-CS1 Q53 |
| graph drawing | 4 | 8 | 2022 Q50, 2024-CS2 Q59, 2024-CS2 Q60, 2025-CS1 Q64 |
| control-flow graph | 3 | 6 | 2023 Q37, 2026-CS1 Q42, 2026-CS2 Q45 |
| tree drawing | 3 | 5 | 2023 Q47, 2025-CS1 Q21, 2025-CS2 Q59 |
| network diagram | 2 | 3 | 2022 Q22, 2025-CS1 Q57 |
| state diagram | 2 | 4 | 2022 Q62, 2024-CS2 Q48 |
| ER diagram | 1 | 1 | 2024-CS1 Q20 |
| linked-list drawing | 1 | 2 | 2025-CS1 Q62 |
| Karnaugh map | 1 | 2 | 2025-CS2 Q43 |

## By subject

| Subject | Figure or table questions | Marks |
|---|---|---|
| Digital Logic | 13 | 23 |
| Theory of Computation | 7 | 11 |
| Databases | 7 | 12 |
| Computer Networks | 6 | 11 |
| Programming & Data Structures | 4 | 8 |
| Compiler Design | 4 | 7 |
| Computer Organization | 3 | 5 |
| Algorithms | 3 | 6 |
| Maths | 2 | 4 |

By question type: 18 MCQ, 13 MSQ and 18 NAT. So figure questions are **not** only multiple-choice: 63% of them are MSQ or NAT, which have no negative marking.

## Per paper

| Paper | Count | Questions |
|---|---|---|
| 2022 | 7 | Q12 automaton diagram, Q22 network diagram, Q40 block diagram, Q50 graph drawing, Q55 data table, Q56 data table, Q62 state diagram (queues) |
| 2023 | 11 | Q14 automaton diagram, Q19 automaton diagram, Q21 logic circuit, Q37 control-flow graph, Q42 block diagram, Q43 logic circuit, Q44 logic circuit, Q47 tree drawing, Q61 data table, Q62 block diagram, Q65 data table |
| 2024-CS1 | 5 | Q20 ER diagram, Q28 logic circuit, Q50 automaton diagram, Q58 data table, Q64 logic circuit |
| 2024-CS2 | 6 | Q22 automaton diagram, Q41 automaton diagram, Q48 state diagram (stacks), Q50 logic circuit, Q59 graph drawing, Q60 graph drawing |
| 2025-CS1 | 11 | Q21 tree drawing (B+ tree), Q27 block diagram, Q40 data table, Q50 automaton diagram, Q53 block diagram, Q55 data table, Q57 network diagram, Q59 data table, Q60 logic circuit, Q62 linked-list drawing, Q64 graph drawing |
| 2025-CS2 | 4 | Q31 logic circuit, Q43 Karnaugh map, Q53 data table, Q59 tree drawing |
| 2026-CS1 | 2 | Q37 data table, Q42 control-flow graph |
| 2026-CS2 | 3 | Q45 control-flow graph, Q47 automaton diagram, Q59 logic circuit |

The 2026 papers had the fewest confirmed figure questions (2 and 3), the 2023 and 2025 CS1 papers the most (11 each). Do not read a trend into eight papers.

## How to read each kind of figure

- **Logic circuits.** Give every gate output a name and write its expression, working from the inputs to the output. Mark each NOT bubble. For multiplexers, write which input is passed for each select value. For a **sequential** circuit write the next-state equations first, then trace the sequence of states from the stated start state. If the question mentions propagation delays or glitches, draw the waveform for the input change. Lesson: [Number representation and K-maps](../learn/05-number-representation.html).
- **Automaton diagrams (DFA/NFA).** Turn the picture into a table: one row per state, one column per symbol. Mark the start state (arrow) and accepting states (double circle). Then do what the question asks: test sample strings, build the language description, or find equivalent states. Lesson: [DFAs, regular expressions and the pumping lemma](../learn/17-dfa-regex.html).
- **Data tables (database, routing, state tables).** Copy the table to your rough sheet in your own order. For a routing or forwarding table, convert each prefix to its address range and apply **longest prefix match**. For SQL, evaluate the query row by row (join first, then WHERE, then GROUP BY). For an FSM table, list the output for each state and look for states with identical rows. Lesson: [IPv4 and CIDR](../learn/15-ipv4-cidr.html), [SQL and normal forms](../learn/13-sql-normal-forms.html).
- **Block diagrams (memory, data path, systems).** Follow the address and data paths. Write down the widths in bits on each line, and compute sizes from them. For a decoder driving chip selects, list which address pattern enables which block. Lesson: [Cache memory](../learn/07-cache-memory.html).
- **Graph drawings.** Write the adjacency list and the degree of every vertex. For colouring, matching, spanning-tree or shortest-path questions, work on the list instead of the picture. Check for odd cycles (colouring) and for edges with equal weights (several minimum spanning trees). Lesson: [Graph theory](../learn/04-graph-theory.html), [Algorithms](../learn/09-algorithms.html).
- **Control-flow graphs.** For each basic block write the variables it **uses** before defining and the variables it **defines**. Liveness runs **backwards** (live-out of a block is the union of live-in of its successors). Common subexpressions run **forwards**. Lesson: [Parsing and compilers](../learn/19-parsing-first-follow.html).
- **Tree drawings.** For B+ trees write the maximum keys per node and apply the split rule, then redraw. For binary trees write the traversal orders. For BFS or DFS write the distance or discovery order of each vertex. Lesson: [Algorithms](../learn/09-algorithms.html).
- **Network, state, ER and list drawings.** Count first (subnets, states, entities), then compute. For linked lists and stacks, redraw the structure after each operation.

## Practice

1. For every figure question in the table above, redo it once, **writing the table or list first**.
2. In an exam, copy the figure into your own notation on the scribble pad before solving. It is slower for 30 seconds and faster overall.
3. Figures are where careless reading costs marks: re-read the labels (which input is which, which state is final, which edge weight) before submitting.
