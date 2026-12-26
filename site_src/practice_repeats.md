# How GATE repeats itself: repeated questions, templates and variations

**Short answer:** an exact question almost never comes back, but **the same idea comes back again and again in a new costume**: new numbers, a new figure, a different question type (MCQ, MSQ or NAT), or a flipped ask. Learning the *template* is worth more than memorising answers.

## What I did (and what I could not do)
- I compared **every question with every other question** using text similarity, across **26 papers and sessions** (every year from 2007 to 2021 that I could read, including the three sessions of 2015 and the two of 2017, plus 2022 to 2026 with the two sessions of 2024, 2025 and 2026 counted separately): about 1,590 questions.
- For every strong match I **read both questions** before calling it a repeat. The match list (paper and question numbers only) is in the [GitHub repo](https://github.com/ApexLegend007/gate-2027-cs-prep/blob/main/analysis/similar_question_pairs.csv).
- **Partly covered:** the 2017 scans yielded only about 48 of 65 questions per session and 2020 yielded 61 of 65, because of poor OCR. OCR errors also lower similarity scores, so everything below is a **lower bound**. Questions that depend on a figure can be missed.

## The numbers
- Only **31 pairs** out of about 1,590 questions reach a text similarity of 0.5, and only **8** reach 0.6, so near-identical questions are rare.
- The one **fully identical** pair I found: the same two transaction schedules appear in **2007 Q64 and 2021 Q32**, 14 years apart (both ask which are conflict serializable). The same family (a few schedules, which are conflict serializable) also appears in **2009 Q43**.
- Everything else is a variation. The next sections show the kinds.

## Do different sessions of one year share questions?
No, almost never. For every pair of sessions of the same year that I could read, I counted how many questions of one session have a counterpart in the other:

| Year and sessions | Questions compared | Counterpart at similarity ≥ 0.6 (same template) | At ≥ 0.5 |
|---|---|---|---|
| 2015 (three sessions) | 63 to 64 each | 0 for every pair | 1 for every pair |
| 2017 CS1 and CS2 | 48 each (poor scans) | 0 | 0 |
| 2024 CS1 and CS2 | 65 each | 0 | 1 |
| 2025 CS1 and CS2 | 65 each | 0 | 0 |
| 2026 CS1 and CS2 | 65 each | 1 (a General Aptitude dice question) | 2 |

So the sessions are **independent papers on the same syllabus**. What they share is topics, not questions, which matches the "same idea in both sessions" examples below. The 2015 and 2017 rows rest on noisy scans and are lower bounds; the 2024 to 2026 rows come from clean text. (2015 and 2017 were fully measured by `pipeline/session_overlap.py`.)

## Type 1: same template, new numbers
| What is asked | Where it appeared |
|---|---|
| Number of child processes after `fork()` calls | 2008 Q66 (fork in a loop run n times) and 2012 Q8 (three fork() calls in a row) |
| DMA cycle-stealing data rate | 2021 Q20 (2 MHz, 0.5% of cycles) and 2024 CS2 Q11 (4 MHz, 1% of cycles, 8 bytes per cycle) |
| Non-pipelined unit redesigned as a pipeline with stalls, compare speed | 2024 CS2 Q58 (2 GHz, 6 cycles) and 2026 CS2 Q57 (1.6 GHz, 5 cycles, pipeline at 1.2 GHz) |
| Direct-mapped cache, four words P, Q, R, S accessed in a loop 10 times (40 accesses): count hits or misses | 2022 Q54 and 2026 CS2 Q52 |
| Eigenvalues of a 2×2 matrix and its power | 2025 CS1 Q41 (A¹³) and 2025 CS2 Q11 (A⁸) |
| Tag-bit length in a direct-mapped or K-way set-associative cache | 2018 Q34 (symbolic) and 2026 CS1 Q38 (numeric) |
| Number of distinct minimum spanning trees of a weighted graph | 2021 Q17 and 2024 CS2 Q59 |
| Two-level cache average access time | 2025 CS1 Q53 and 2025 CS2 Q55 |
| Page-replacement trace on a reference string | 2022 Q64 (4 frames, LRU, page-fault rate) and 2025 CS2 Q47 (3 frames, read the given trace) |

## Type 2: same concept, different question type
- **Chromatic number:** 2018 Q18 (number from a figure), 2024 CS1 Q51 (which statements are always true, MSQ) and 2024 CS2 Q60 (number from a figure again). The two 2024 sessions even share the same opening definition.
- **Stop-and-Wait protocol:** 2016 Q55 (numeric efficiency), 2023 Q17 (which scenario gives the lowest utilisation, conceptual) and 2025 CS2 Q36 (numeric again).
- **Write-back versus write-through caches:** 2022 Q24 and 2024 CS1 Q53 (compare two set-associative designs, multiple select).
- **Closure properties of regular languages:** 2023 Q24, 2024 CS1 Q23 and 2026 CS1 Q51 (all "which statements are correct", MSQ).
- **Conflict serializability:** 2007, 2009 and 2021 (find the serializable schedules), later seen as 2024–2025 transaction questions.
- **IEEE 754 single precision:** 2021 Q4 (smallest normalised number) and 2024 CS2 Q14 (largest number among the options).

## Type 3: same figure style, different ask
- **Control-flow graph questions:** 2023 Q37 asks for live variables at the exit of each block; 2026 CS2 Q45 asks the same; **2026 CS1 Q42 flips it** to redundant (common) subexpressions in the same kind of figure.
- **Boolean functions given as sums of minterms:** 2019 Q30 (a circuit with an AND and XOR gate combines three functions) and 2024 CS2 Q50 (a circuit combines four functions; pick the correct form of the output). 2026 CS1 Q48 (minimal SOP, pick all that are minimal) and 2026 CS2 Q40 (minimal SOP, pick one) are the same skill.
- **FIRST and FOLLOW sets:** 2012 Q52 (choose the correct sets) and 2024 CS1 Q38 (a grammar with missing productions, given the sets).

## Type 4: the same idea in both sessions of one year
The CS1 and CS2 papers of one year are different papers, but they share ideas. Pairs I confirmed:
- **2024:** chromatic number (CS1 Q51, CS2 Q60); a General Aptitude question on logarithms with different numbers (CS1 Q5, CS2 Q4).
- **2025:** powers of a 2×2 matrix (CS1 Q41, CS2 Q11); two-level cache access time (CS1 Q53, CS2 Q55).
- **2026:** control-flow-graph data-flow (CS1 Q42, CS2 Q45); minimal SOP of a Boolean function (CS1 Q48, CS2 Q40); the General Aptitude question about rolling a die twice, with the same set-up but a different event (CS1 Q10 asks about a multiple, CS2 Q10 about a prime sum).
- Overall topic overlap between the two sessions (my tagging) was about 70/100 marks in 2024 and 63/100 in both 2025 and 2026, so expect roughly two thirds of a session's marks to be on topics that also appear in the other session.

## Type 5: evergreen topics that come back every few years
- **Eigenvalues and matrices:** 2007 Q25, 2010 Q29, 2011 Q40 (which values are the eigenvalues), 2014 Q47, 2024 CS1 Q12, 2025 CS1 Q41, 2025 CS2 Q11 (a 4×4 matrix with given eigenvalues, a 2×2 matrix with an unknown entry, the product of non-zero eigenvalues, powers of a matrix).
- **Transactions and schedules, fork(), DMA, pipelining stalls, cache bits, MST/shortest paths, FIRST/FOLLOW:** each appears in papers many years apart.

## The many ways one topic gets asked (2022–2026)
These lists come from reading the questions in the 8 recent papers.

**C programs (appear in every paper)**
- "What is printed?" with pointers, arrays and `char` arithmetic (2022 Q21, Q44); a 3-D array index (2022 Q43); a `static` counter (2023 Q35); order of function calls (2023 Q36; 2024 CS2 Q13 states parameters are evaluated right to left); a 2-D array in row-major order (2023 Q57).
- Loops with integer division (2024 CS1 Q18); operator precedence from a table (2024 CS1 Q33); "what does this function compute" as multiple select (2024 CS1 Q48; 2024 CS2 Q33 on string length with pointers); pointer arithmetic on doubles (2024 CS2 Q36).
- Bubble-sort pseudocode (2025 CS1 Q33); passing a pointer to a function (2025 CS1 Q34); recursion over an array (2025 CS1 Q61); string copy (2025 CS2 Q19); a subtraction loop on 126 and 105, which computes their gcd (2025 CS2 Q33).
- Variable scope and shadowing (2026 CS1 Q34; 2026 CS2 Q19 with a global and a local both named `a`); what lives on the heap (2026 CS2 Q17).

**Trees and heaps (every paper)**
- Is this array a max-heap (2023 Q12); priority-queue operation costs (2023 Q46); the array after heapify (2024 CS1 Q41); the index of the maximum in a min-heap (2024 CS1 Q43, and a variant with odd n in 2026 CS1 Q23); BSTs built from insertion orders (2024 CS2 Q39; 2026 CS1 Q40, which asks which element can never be inserted third if the tree must be complete); a BST from its preorder sequence (2026 CS1 Q62); a complete BST stored in an array (2022 Q28); height of full binary trees (2025 CS1 Q35; 2026 CS1 Q33); matching traversals (2026 CS2 Q12).

**IP networking (every paper)**
- Forwarding-table lookup: 2022 Q55, 2023 Q65, 2024 CS1 Q58, 2025 CS1 Q40.
- Fragmentation arithmetic: 2024 CS1 Q65, 2025 CS1 Q57, 2025 CS2 Q23 (a UDP payload over Ethernet frames of 1500 bytes: count the fragments and the size of the last one); statements about fragmentation: 2024 CS2 Q28.
- CIDR: a prefix for an address range (2024 CS2 Q38), an ISP block assigned to a client (2026 CS1 Q56), hosts from a subnet mask (2026 CS2 Q33).
- Header fields: which change at a NAT box (2024 CS1 Q31), which change at every router (2024 CS2 Q32).

**Regular languages and automata (every paper)**
- DFA to regular expression (2022 Q12; 2024 CS2 Q22); NFA with epsilon moves to a regular expression (2024 CS2 Q41); properties of a DFA (2024 CS1 Q50; 2025 CS1 Q50); counting strings or states (2024 CS1 Q61; 2024 CS2 Q62; 2025 CS1 Q30; 2025 CS2 Q60); NFA-to-DFA state bounds (2025 CS1 Q28; 2026 CS1 Q26); a language by constraint such as "no three consecutive" (2023 Q63); a lexical token as a regular expression (2023 Q19); equivalence of two DFAs (2026 CS2 Q47).

**Cache and memory (7 of 8 papers)**
- Address-bit questions: tag bits of an 8-way cache (2023 Q64), total tag-storage bits for a direct-mapped cache (2025 CS1 Q36), cache size from tag and index bits (2025 CS2 Q39), tag length for direct versus K-way (2026 CS1 Q38), a direct-mapped cache over 1 MB of memory (2026 CS2 Q56); the P, Q, R, S hit/miss pattern (2022 Q54; 2026 CS2 Q52); average access time (2022 Q33; 2025 CS1 Q53; 2025 CS2 Q55); with CPI and memory stalls (2024 CS1 Q56); write policies (2022 Q24; 2024 CS1 Q53); TLB (2022 Q38 statements; 2026 CS2 Q54 TLB reach; 2026 CS1 Q54 cache with MMU).

**Pipelining and CPU performance (7 of 8 papers)**
- Stage delays and clock (2023 Q33; 2025 CS2 Q56); hazard statements (2024 CS1 Q30; 2026 CS1 Q16, Q60); non-pipelined versus pipelined with stalls (2024 CS2 Q58; 2026 CS2 Q57); instruction mixes and CPI (2025 CS2 Q61).

**Context-free grammars and closure (7 of 8 papers)**
- Ambiguity (2026 CS1 Q25; 2026 CS2 Q29); Chomsky normal form counting (2024 CS1 Q59); properties of derivations (2024 CS2 Q52); which languages a deterministic PDA accepts (2025 CS2 Q24); tracing a PDA (2023 Q40); showing a language is not regular or not context-free (2022 Q47, Q48; 2025 CS1 Q44, Q45); which constraint makes a language regular (2026 CS2 Q48).

## How to use this
1. Study each **template** until you can solve it with any numbers, then practise with the variants listed above (the question numbers point into the [official papers](papers.html)).
2. For each topic, solve **the same idea asked as MCQ, MSQ and NAT**. MSQ and NAT are where careless slips cost marks, since MSQ has no partial credit.
3. When you see a figure-based question, ask which of the **two or three asks** it is: for control-flow graphs, live variables or redundant expressions; for Boolean circuits, output function or minimal form.
4. Do not skip a topic because it was "asked last year": the data shows the same topic often appears again in the other session or two to four years later.
5. Remember the 2027 syllabus change: old questions on UDP, ARP, DHCP, ICMP, SMTP and FTP are no longer in scope, even when they fit a famous template.
