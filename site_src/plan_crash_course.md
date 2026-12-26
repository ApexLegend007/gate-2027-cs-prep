# 14-day beginner crash course

For someone starting late or from zero. It covers the topics that carry the most marks first and leaves the rest for the last pass. Use it in the final two weeks before the exam, or any time you want a fast first lap before the [six-week plan](six-weeks.html).

## How to use it
- Study **4 to 6 hours a day**: about two hours of reading, two of practice, one of review.
- For each topic, open the **Start here** block first (a plain-language picture), then the worked lesson, then the practice questions at the bottom of the subject's notes page.
- Do **15 aptitude questions every day**. They are 15 sure marks and need no CS background.
- Never skip the two mock days. Marks are lost to timing and carelessness at least as often as to missing knowledge.

## What to aim for
- **First target: 35 marks.** The general-category qualifying mark for CS was 30 out of 100 in 2026 and changes every year (see the [scoring page](../exam/scoring.html)), so 35 gives a safety margin. Aptitude (about 10 of 15), C programs, cache, graphs and probability can get most of it.
- Questions on topics removed from the 2027 syllabus (for example UDP, ARP, DHCP, OSI layers) are **not** in this plan.
- MSQ and NAT questions have no negative marking, so attempt every one.

## The 14 days

### Day 1: Start with the biggest marks: C programs

- **Topics (start with the beginner block):** [Programming in C](../notes/pds.html#programming-in-c-start); [Recursion](../notes/pds.html#recursion-start); [Quantitative aptitude](../notes/aptitude.html#quantitative-aptitude-start)
- **Worked lessons:** [C pointers lesson](../learn/02-c-pointers.html); [Aptitude lesson](../learn/01-general-aptitude.html)
- **Do this:** Trace 10 short C programs by hand. Do 15 aptitude questions.
- [ ] Day 1 done

### Day 2: Data structures

- **Topics (start with the beginner block):** [Trees, binary search trees and heaps](../notes/pds.html#trees-binary-search-trees-and-heaps-start); [Arrays, stacks and queues](../notes/pds.html#arrays-stacks-and-queues-start); [Linked lists](../notes/pds.html#linked-lists-start)
- **Worked lessons:** [Data structures lesson](../learn/03-data-structures.html)
- **Do this:** Insert keys into a BST and a heap on paper, write all four traversals.
- [ ] Day 2 done

### Day 3: Cache and the pipeline

- **Topics (start with the beginner block):** [Memory hierarchy and cache](../notes/coa.html#memory-hierarchy-and-cache-start); [Pipelining and hazards](../notes/coa.html#pipelining-and-hazards-start)
- **Worked lessons:** [Cache lesson](../learn/12-cache-memory.html); [Pipelining lesson](../learn/13-pipelining.html)
- **Do this:** Split five addresses into tag, index and offset. Compute two speedups.
- [ ] Day 3 done

### Day 4: Graphs and sets

- **Topics (start with the beginner block):** [Graphs: connectivity, matching, colouring](../notes/maths.html#graphs-connectivity-matching-colouring-start); [Sets, relations, functions, partial orders and lattices](../notes/maths.html#sets-relations-functions-partial-orders-and-lattices-start); [Combinatorics: counting, recurrences, generating functions](../notes/maths.html#combinatorics-counting-recurrences-generating-functions-start)
- **Worked lessons:** [Graph theory lesson](../learn/07-graph-theory.html); [Discrete maths lesson](../learn/06-discrete-math.html)
- **Do this:** Count relations and functions on small sets.
- [ ] Day 4 done

### Day 5: Matrices, probability and calculus

- **Topics (start with the beginner block):** [Linear algebra](../notes/maths.html#linear-algebra-start); [Probability and statistics](../notes/maths.html#probability-and-statistics-start); [Calculus](../notes/maths.html#calculus-start)
- **Worked lessons:** [Linear algebra lesson](../learn/05-linear-algebra.html); [Probability lesson](../learn/04-probability.html); [Calculus lesson](../learn/08-calculus.html)
- **Do this:** Eigenvalue, determinant, Bayes and one definite integral each.
- [ ] Day 5 done

### Day 6: Digital logic

- **Topics (start with the beginner block):** [Number representation and arithmetic](../notes/digital-logic.html#number-representation-and-arithmetic-start); [Boolean algebra and minimisation](../notes/digital-logic.html#boolean-algebra-and-minimisation-start); [Sequential circuits](../notes/digital-logic.html#sequential-circuits-start)
- **Worked lessons:** [Number representation lesson](../learn/09-number-representation.html); [Sequential circuits lesson](../learn/10-sequential-circuits.html); [Combinational circuits lesson](../learn/32-combinational-circuits.html)
- **Do this:** Decode three IEEE-754 numbers and minimise two K-maps.
- [ ] Day 6 done

### Day 7: Finite automata and grammars

- **Topics (start with the beginner block):** [Regular languages: finite automata and regular expressions](../notes/toc.html#regular-languages-finite-automata-and-regular-expressions-start); [Context-free grammars and pushdown automata](../notes/toc.html#context-free-grammars-and-pushdown-automata-start); [The Chomsky hierarchy and language classes](../notes/toc.html#the-chomsky-hierarchy-and-language-classes-start)
- **Worked lessons:** [DFA and regex lesson](../learn/26-dfa-regex.html); [Grammars and PDA lesson](../learn/27-grammars-pda.html)
- **Do this:** Draw five small DFAs. Learn the closure table by heart.
- [ ] Day 7 done

### Day 8: Networks

- **Topics (start with the beginner block):** [IP addressing and forwarding](../notes/networks.html#ip-addressing-and-forwarding-start); [Transport layer: TCP](../notes/networks.html#transport-layer-tcp-start); [Error detection](../notes/networks.html#error-detection-start)
- **Worked lessons:** [IPv4 and CIDR lesson](../learn/23-ipv4-cidr.html); [Data link and TCP lesson](../learn/25-data-link-tcp.html); [Switching and delay lesson](../learn/33-switching-delay.html)
- **Do this:** Subnetting, fragmentation, one TCP window trace, one CRC.
- [ ] Day 8 done

### Day 9: Operating systems

- **Topics (start with the beginner block):** [Memory management and virtual memory](../notes/os.html#memory-management-and-virtual-memory-start); [CPU scheduling](../notes/os.html#cpu-scheduling-start); [Concurrency and synchronization](../notes/os.html#concurrency-and-synchronization-start); [Deadlock](../notes/os.html#deadlock-start)
- **Worked lessons:** [Virtual memory lesson](../learn/18-virtual-memory.html); [Scheduling and deadlock lesson](../learn/19-cpu-scheduling-deadlock.html)
- **Do this:** Page-fault counts for FIFO and LRU, three Gantt charts.
- [ ] Day 9 done

### Day 10: Databases

- **Topics (start with the beginner block):** [Functional dependencies and normal forms](../notes/databases.html#functional-dependencies-and-normal-forms-start); [Relational algebra and tuple calculus](../notes/databases.html#relational-algebra-and-tuple-calculus-start); [SQL](../notes/databases.html#sql-start); [Transactions and concurrency control](../notes/databases.html#transactions-and-concurrency-control-start); [Indexing and file organisation](../notes/databases.html#indexing-and-file-organisation-start)
- **Worked lessons:** [SQL and normal forms lesson](../learn/21-sql-normal-forms.html); [Transactions and B+ trees lesson](../learn/22-transactions-b-plus-trees.html)
- **Do this:** Find keys from FDs, check serializability, insert into a B+ tree.
- [ ] Day 10 done

### Day 11: Compilers and core algorithms

- **Topics (start with the beginner block):** [Parsing (top-down)](../notes/compiler.html#parsing-top-down-start); [Parsing (bottom-up)](../notes/compiler.html#parsing-bottom-up-start); [Local optimisation and data-flow analysis](../notes/compiler.html#local-optimisation-and-data-flow-analysis-start); [Asymptotic complexity and recurrences](../notes/algorithms.html#asymptotic-complexity-and-recurrences-start); [Graph traversal and shortest paths](../notes/algorithms.html#graph-traversal-and-shortest-paths-start); [Greedy algorithms and minimum spanning trees](../notes/algorithms.html#greedy-algorithms-and-minimum-spanning-trees-start)
- **Worked lessons:** [Parsing lesson](../learn/30-parsing-first-follow.html); [Compiler lesson](../learn/31-compiler-dataflow-sdt.html); [Algorithms lesson](../learn/14-algorithms.html)
- **Do this:** Compute FIRST and FOLLOW twice, run Dijkstra and Kruskal once each.
- [ ] Day 11 done

### Day 12: Fill the gaps

- **Topics (start with the beginner block):** [Searching and sorting](../notes/algorithms.html#searching-and-sorting-start); [Hashing](../notes/algorithms.html#hashing-start); [Dynamic programming](../notes/algorithms.html#dynamic-programming-start); [Instruction set and addressing modes](../notes/coa.html#instruction-set-and-addressing-modes-start); [Syntax-directed translation](../notes/compiler.html#syntax-directed-translation-start)
- **Worked lessons:** [Sorting lesson](../learn/15-sorting-searching.html); [Hashing and DP lesson](../learn/16-hashing-dynamic-programming.html); [Instructions lesson](../learn/11-instructions-io.html)
- **Do this:** One quick pass of each; skip anything you already score on.
- [ ] Day 12 done

### Day 13: Full mock test 1

- **Do this:** Take a 3-hour [timed mock](../practice/timer.html) on one past paper. Then spend two hours on every mistake.
- [ ] Day 13 done

### Day 14: Full mock test 2 and rest

- **Do this:** Second timed mock on a different year, then read the formula notes and the [exam-day page](../exam/exam-day.html). Sleep early.
- [ ] Day 14 done

## If you have more time
Switch to the [six-week plan](six-weeks.html) or the [longer plans](longer.html), which repeat these topics with more practice.

## If you have less time
Keep Days 1, 3, 4, 5, 8 and the two mock days. These cover the highest-weight topics: C programs, cache and pipelines, graphs, linear algebra, probability and IP.
