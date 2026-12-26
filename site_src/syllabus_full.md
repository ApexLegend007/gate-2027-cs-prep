# GATE 2027 CS/IT syllabus, topic by topic

Source: the [official GATE 2027 CS syllabus PDF](https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/CS_GATE2027_Syllabus.pdf) (IIT Madras), compared line by line with the [official GATE 2026 CS syllabus PDF](https://gate2026.iitg.ac.in/doc/GATE2026_Syllabus/CS_2026_Syllabus.pdf) (IIT Guwahati).
Paper: 65 questions / 100 marks = General Aptitude 15 + Engineering Mathematics 13 (nominal) + core CS 72. (Exam mechanics are on the [home page](index.html).)

How to read each section:
- **Official text** = verbatim from the 2027 PDF.
- **Study checklist** = MY expansion of the terse official wording into concrete topics. It is not official; use it as a checklist, not as the definition of scope.
- **PYQ avg** = average marks per paper over 2022–2026 (8 papers: 2022, 2023, 2024 CS1/CS2, 2025 CS1/CS2, 2026 CS1/CS2). Tagging is approximate (see the accuracy check on the patterns page; figure-based questions were tagged from words only).
- **In n/8** = number of those 8 papers that had at least one question on the topic.

---

## General Aptitude (15 marks; unchanged from 2026)
Official: Verbal (grammar: tenses, articles, adjectives, prepositions, conjunctions, verb-noun agreement; vocabulary: words, idioms, phrases in context; reading comprehension, narrative sequencing). Quantitative (data interpretation: graphs, charts, 2-D/3-D plots, maps, tables; ratios, percentages, powers, exponents, logarithms, permutations and combinations, series; mensuration and geometry; elementary statistics and probability). Analytical (logic: deduction and induction, analogy, numerical relations and reasoning). Spatial (transformation of shapes: translation, rotation, scaling, mirroring, assembling, grouping, paper folding, cutting, patterns in 2-D and 3-D).

---

## Section 1 — Engineering Mathematics (PYQ avg ≈ 15.0 marks incl. discrete maths; unchanged from 2026)

**Official text**
- Discrete Mathematics: Propositional and first order logic. Sets, relations, functions, partial orders and lattices. Monoids, Groups. Graphs: connectivity, matching, colouring. Combinatorics: counting, recurrence relations, generating functions.
- Linear Algebra: Matrices, determinants, system of linear equations, eigenvalues and eigenvectors, LU decomposition.
- Calculus: Limits, continuity and differentiability, Maxima and minima, Mean value theorem, Integration.
- Probability and Statistics: Random variables, Uniform, normal, exponential, Poisson and binomial distributions. Mean, median, mode and standard deviation. Conditional probability and Bayes theorem.

**Study checklist and PYQ frequency**
| Topic | Checklist | PYQ avg | In n/8 |
|---|---|---|---|
| Graph theory | connectivity, degrees, planar/bipartite, matching, vertex cover, colouring/chromatic number, spanning trees count, Euler/Hamilton, adjacency-matrix properties | 3.5 | 7 |
| Linear algebra | rank, determinant properties, systems Ax=b (unique/none/infinite), eigenvalues/eigenvectors and powers of a matrix, LU decomposition | 2.9 | 8 |
| Probability & statistics | conditional probability, Bayes, expectation, variance, standard distributions, density functions, coin/dice/urn problems | 2.8 | 7 |
| Sets, relations, functions, groups, lattices | equivalence/partial order, Hasse diagrams, lattices, one-to-one/onto, counting functions, monoids and groups | 2.4 | 7 |
| Calculus | limits, continuity, differentiability, maxima/minima, mean value theorem, definite integrals | 1.6 | 8 |
| Combinatorics & recurrences | counting, pigeonhole, recurrence relations, generating functions | 1.0 | 4 |
| Propositional & first-order logic | translating English to predicates, validity, equivalence | 0.8 | 5 |

---

## Section 2 — Digital Logic (PYQ avg ≈ 7.1 marks) — reworded for 2027

**Official text (2027)**: Boolean algebra and minimization – algebraic technique, Karnaugh map, tabular method. Design of combinational and sequential circuits. Number representation and arithmetic (fixed and floating point).

**Study checklist and PYQ frequency**
| Topic | Checklist | PYQ avg | In n/8 |
|---|---|---|---|
| Number representation & arithmetic | binary/radix conversion, sign-magnitude, 1's/2's complement, overflow, fixed point, IEEE 754 single precision, floating-point addition/comparison | 2.4 | 8 |
| Boolean algebra / K-map | identities, SOP/POS, minterms/maxterms, K-map minimisation, don't-cares, **tabular (Quine–McCluskey) method** | 2.2 | 6 |
| Sequential circuits | latches and flip-flops (SR, JK, D, T), counters (ripple, synchronous), shift registers, state tables, FSM design | 1.8 | 5 |
| Combinational circuits | multiplexers, decoders/encoders, adders, subtractors, comparators, gate-level analysis, hazards | 0.8 | 3 |

---

## Section 3 — Computer Organization and Architecture (PYQ avg ≈ 8.5 marks) — changed for 2027

**Official text (2027)**: Instruction set and addressing modes. Design of arithmetic and logic unit (ALU). Design of control unit – hardwired and microprogrammed. Memory interfacing and hierarchy: performance, cache memory mapping. I/O interface (interrupt and DMA). Instruction pipelining, pipeline hazards.

**Study checklist and PYQ frequency**
| Topic | Checklist | PYQ avg | In n/8 |
|---|---|---|---|
| Cache & memory hierarchy | direct/set-associative/fully associative mapping, tag/index/offset bits, hit ratio, AMAT, write policies, memory interfacing, TLB, byte-addressable layout | 4.0 | 7 |
| Pipelining, hazards, CPU performance | stage delays, speedup, structural/data/control hazards, forwarding, stalls, CPI, execution time | 2.0 | 7 |
| Instructions & addressing modes | instruction formats, opcode/register field sizing, addressing modes, ISA | 1.8 | 6 |
| I/O | interrupts, DMA (burst, cycle stealing), disk timing | 0.6 | 5 |
| ALU / control unit | ALU design, **hardwired vs microprogrammed control** | 0.1 | 1 |

---

## Section 4 — Programming and Data Structures (PYQ avg ≈ 10.6 marks; unchanged)

**Official text**: Programming in C. Recursion. Arrays, stacks, queues, linked lists, trees, binary search trees, binary heaps, graphs.

| Topic | Checklist | PYQ avg | In n/8 |
|---|---|---|---|
| C programming (pointers, recursion, output) | pointers and pointer arithmetic, arrays/strings, static/global variables, scope, parameter passing, recursion tracing, "what is the output" questions | 5.0 | 8 |
| Trees, BST, heaps | BST insert/delete/traversals, height/leaves properties, binary heap (array indexing, heapify, insert/delete), tree properties | 3.2 | 8 |
| Stacks & queues | push/pop/enqueue sequences, implementing a queue with stacks, capacity puzzles | 1.0 | 4 |
| Arrays & hashing | array manipulation, hash tables and collisions | 0.9 | 4 |
| Linked lists | singly/doubly lists, reversal, deletion given a pointer | 0.5 | 3 |
| Graphs (representation) | adjacency matrix/list (usually appears under Algorithms and Maths) | — | — |

---

## Section 5 — Algorithms (PYQ avg ≈ 7.1 marks; rising: 9–11 marks in 2025-CS2 and 2026)

**Official text**: Searching, sorting, hashing. Asymptotic worst case time and space complexity. Algorithm design techniques: greedy, dynamic programming and divide-and-conquer. Graph traversals, minimum spanning trees, shortest paths.

| Topic | Checklist | PYQ avg | In n/8 |
|---|---|---|---|
| Graph traversal & shortest paths | BFS, DFS, DFS trees and edge types, Dijkstra, Bellman–Ford, DAG shortest paths, topological order, all-pairs | 1.9 | 4 |
| Asymptotics & recurrences | big-O/Θ/Ω, ordering functions, solving recurrences (master theorem etc.), time and space analysis | 1.6 | 7 |
| Greedy & MST | Kruskal, Prim, MST properties (cut/cycle), Huffman, scheduling | 1.6 | 5 |
| Sorting, searching & data-structure ops | merge/quick/heap sort, binary search, comparisons lower bounds, array problems | 1.2 | 3 |
| Hashing | open addressing, double hashing, chaining analysis | 0.5 | 3 |
| Dynamic programming | tables, optimal substructure, LCS/knapsack/matrix-chain style problems | 0.2 | 1 |
| Divide-and-conquer | (appears via recurrences and sorting) | — | — |

---

## Section 6 — Theory of Computation (PYQ avg ≈ 7.4 marks; unchanged)

**Official text**: Regular expressions and finite automata. Context-free grammars and push-down automata. Regular and context-free languages, pumping lemma. Turing machines and undecidability.

| Topic | Checklist | PYQ avg | In n/8 |
|---|---|---|---|
| Regular languages, DFA/NFA, regex | DFA/NFA construction and minimisation, regex equivalence, counting states, epsilon-NFA | 2.9 | 8 |
| CFG & PDA | CFG design, ambiguity, Chomsky normal form, PDA/DPDA | 2.0 | 7 |
| Pumping lemma & closure properties | closure of regular/CFL/decidable classes, non-regular and non-CFL proofs | 1.8 | 6 |
| Turing machines & undecidability | decidable vs RE, reductions, Rice's theorem, halting problem | 0.8 | 3 |

---

## Section 7 — Compiler Design (PYQ avg ≈ 5.9 marks; unchanged)

**Official text**: Lexical analysis, parsing, syntax-directed translation. Runtime environments. Intermediate code generation. Local optimisation, Data flow analyses: constant propagation, liveness analysis, common sub expression elimination.

| Topic | Checklist | PYQ avg | In n/8 |
|---|---|---|---|
| Parsing | FIRST/FOLLOW, LL(1) tables, LR(0)/SLR/LALR/LR(1), conflicts, shift-reduce, bottom-up vs top-down | 2.2 | 7 |
| Intermediate code, optimisation, data flow | three-address code, basic blocks, control-flow graphs, liveness, constant propagation, common subexpression elimination, backpatching | 1.9 | 7 |
| Syntax-directed translation | S/L-attributed SDDs, translation schemes, evaluating attributes | 1.2 | 6 |
| Lexical analysis | tokens, regex for lexemes, scanner behaviour | 0.4 | 3 |
| Runtime environments | activation records, symbol table, scope, parameter passing | 0.1 | 1 |

---

## Section 8 — Operating System (PYQ avg ≈ 7.9 marks; unchanged)

**Official text**: System calls, processes, threads, inter-process communication, concurrency and synchronization. Deadlock. CPU and I/O scheduling. Memory management and virtual memory. File systems.

| Topic | Checklist | PYQ avg | In n/8 |
|---|---|---|---|
| Memory management / virtual memory | paging, multi-level page tables, TLB, page replacement (FIFO/LRU/optimal), segmentation, fragmentation | 2.2 | 7 |
| CPU / I/O scheduling | FCFS, SJF/SRTF, round robin, priority, starvation, disk scheduling, rotational/seek time | 1.9 | 7 |
| System calls, processes, threads, IPC | process states, fork/wait, context switch, threads, kernel/user mode | 1.2 | 5 |
| Synchronization / concurrency | semaphores, mutex, critical section, race conditions, classic problems | 1.1 | 5 |
| File systems | allocation methods (contiguous, linked, indexed), free-space management, inodes | 0.8 | 3 |
| Deadlock | four conditions, resource-allocation graph, Banker's algorithm | 0.6 | 3 |

---

## Section 9 — Databases (PYQ avg ≈ 7.1 marks; unchanged)

**Official text**: ER-model. Relational model: relational algebra, tuple calculus, SQL. Integrity constraints, normal forms. File organization, indexing (e.g., B and B+ trees). Transactions and concurrency control.

| Topic | Checklist | PYQ avg | In n/8 |
|---|---|---|---|
| Relational algebra / tuple calculus / SQL | queries and results, joins, aggregation, GROUP BY, nested queries | 2.0 | 7 |
| Normal forms & dependencies | functional dependencies, closure, candidate keys, 1NF–BCNF, lossless decomposition, dependency preservation | 2.0 | 7 |
| Transactions & concurrency control | conflict/view serializability, 2PL, recoverability, ACID, timestamps | 1.4 | 6 |
| Indexing / file organization | B and B+ trees (order, height, key counts), dense vs sparse, file organisation | 1.1 | 6 |
| ER model / relational model | entities, weak entities, mapping to tables, integrity constraints, degree/arity | 0.6 | 5 |

---

## Section 10 — Computer Networks (PYQ avg ≈ 7.5 marks) — changed for 2027

**Official text (2027)**: Principles of Layering; Basics of switching (circuit, packet and virtual circuit) and performance metrics; Data link layer: error detection, Medium Access Control, Ethernet; Distance vector and link state routing; IPv4 - Fragmentation, CIDR Notation, Network Address Translation; TCP- flow control and congestion control, socket API; DNS and HTTP.

| Topic | Checklist | PYQ avg | In n/8 |
|---|---|---|---|
| IP (fragmentation, CIDR, NAT) | IPv4 addressing, subnetting, CIDR aggregation, forwarding-table lookup, fragmentation arithmetic, NAT header changes | 2.6 | 8 |
| Transport (TCP) | handshake, sequence numbers, flow control, slow start/congestion avoidance, throughput, socket API | 1.8 | 7 |
| Data link | CRC/checksum/parity, Hamming distance, MAC (CSMA/CD), Ethernet minimum frame size | 1.8 | 6 |
| Application (DNS, HTTP) | DNS resolution, HTTP request/response, persistent connections | 0.5 | 3 |
| Routing | distance vector and link state | 0.5 | 3 |
| Layering / switching / metrics | delays (transmission, propagation), throughput, packet vs circuit switching | 0.4 | 2 |

---

# 2026 → 2027 syllabus differences (verified by diffing the two official PDFs)

| Section | Result |
|---|---|
| General Aptitude | Unchanged |
| 1 Engineering Mathematics | Identical text |
| 2 Digital Logic | Reworded and more explicit: now names the algebraic technique, Karnaugh map and tabular method for minimisation, and says "Design of" combinational and sequential circuits. Nothing removed. |
| 3 COA | **Changed.** Added: design of ALU; control unit design "hardwired and microprogrammed"; memory interfacing and performance; cache memory mapping. Removed or no longer named: data-path, "main memory and secondary storage" in the memory hierarchy. |
| 4 PDS | Identical |
| 5 Algorithms | Identical |
| 6 TOC | Identical |
| 7 Compiler Design | Identical |
| 8 Operating System | Identical |
| 9 Databases | Identical |
| 10 Computer Networks | **Changed.** Removed: OSI and TCP/IP protocol stacks (now "Principles of Layering"), framing, Ethernet bridging, shortest-path routing and flooding, IP support protocols (ARP, DHCP, ICMP), UDP, application protocols SMTP, FTP and email. Added: "performance metrics". Kept: switching, error detection, MAC, Ethernet, distance vector and link state routing, IPv4 fragmentation, CIDR, NAT, TCP flow and congestion control, sockets, DNS, HTTP. |

Third-party websites disagreed about what changed. The official PDFs settle it: the changes are only in Digital Logic (wording), Computer Organization and Computer Networks. Claims of new AI or machine-learning content in the CS paper are **not** supported by the official CS syllabus.
