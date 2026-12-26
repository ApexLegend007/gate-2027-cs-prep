# What 2022–2026 papers tell us


## Method and honest limits
- Papers: official IIT question papers from the GATE 2027 download page — 2022, 2023, 2024 CS1/CS2, 2025 CS1/CS2, 2026 CS1/CS2 (8 papers, 520 questions; the 6 that rely on topics removed in 2027 are left out of every count, see [questions to skip](papers.html)). Papers from 2007 to 2021 are in the official archive and have been text-extracted (with OCR for scanned ones), but they are **not analysed here yet**, because their questions still need to be checked and tagged by hand.
- Text was extracted with `pypdf`, split into 65 questions per paper, and tagged by subject and topic with keyword rules, then about 150 questions were corrected by hand from their text.
- **Accuracy, measured on a random sample of 40 questions: 40 of 40 subject tags and 38 of 40 topic tags were correct when judged from the question text (small sample, so the true rates could be lower, roughly 91–100% for subjects and 84–99% for topics at 95% confidence).** About 49 questions in the eight papers depend on a figure or table (see the [figure questions page](figures.html)); the text extraction cannot see figures, so those were tagged from their words alone.
- Answer keys were downloaded but not used in this analysis.

## Fixed structure of every paper (2022–2026)
- 65 questions: **30 one-mark, 35 two-mark** in every one of the 8 papers.
- Q1–5 one-mark and Q6–10 two-mark are General Aptitude (15 marks); Q11–35 one-mark and Q36–65 two-mark are subject questions.
- MCQ, MSQ and NAT are mixed throughout. Negative marking applies to MCQ only (1/3 and 2/3).

## Marks per subject

<div data-chart="data/subjects.json" aria-label="Average marks per subject"></div>

<!-- STATS-TABLE -->
| Paper | Apt | Maths | DL | COA | PDS | Algo | TOC | Comp | OS | DBMS | CN | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2022 | 15 | 19 | 7 | 7 | 9 | 6 | 8 | 4 | 8 | 7 | 10 | 100 |
| 2023 | 15 | 18 | 8 | 8 | 13 | 4 | 9 | 5 | 7 | 5 | 8 | 100 |
| 2024-CS1 | 15 | 15 | 5 | 8 | 9 | 7 | 7 | 7 | 8 | 8 | 9 | 98 |
| 2024-CS2 | 15 | 13 | 6 | 8 | 11 | 5 | 7 | 8 | 10 | 8 | 8 | 99 |
| 2025-CS1 | 15 | 16 | 8 | 8 | 10 | 6 | 9 | 6 | 8 | 8 | 5 | 99 |
| 2025-CS2 | 15 | 13 | 8 | 9 | 9 | 11 | 7 | 6 | 7 | 9 | 4 | 98 |
| 2026-CS1 | 15 | 13 | 8 | 9 | 12 | 9 | 6 | 6 | 8 | 6 | 8 | 100 |
| 2026-CS2 | 15 | 13 | 7 | 11 | 12 | 9 | 6 | 5 | 7 | 6 | 8 | 99 |
| **Avg** | 15 | 15.0 | 7.1 | 8.5 | 10.6 | 7.1 | 7.4 | 5.9 | 7.9 | 7.1 | 7.5 | 99.1 |

Each row totals 100 marks minus the marks of questions on topics the 2027 syllabus removed (see the next section), so a row can be a little under 100.
<!-- /STATS-TABLE -->

Maths = Engineering Mathematics + Discrete Mathematics (the official syllabus puts both under Section 1). The official nominal split is Engineering Mathematics 13; my tagging gives Maths about 15 on average, including some years at 18–19 (2022–2023) and a steadier 13 since 2024.

## Patterns that held across the papers
<!-- STATS-SUBJ -->
1. **Subjects:** Maths (Eng+Discrete) (15.0) and Aptitude (15) are the biggest; PDS averages 10.6. Every subject averages at least 5.9 marks (Compiler), so none is skippable.
<!-- /STATS-SUBJ -->
2. **Topics present in all 8 papers:** linear algebra, calculus, C programming/output tracing, trees/BST/heaps, regular languages/DFA/NFA, number representation (Digital Logic), IP addressing/CIDR/NAT.
3. **Topics in 7 of 8 papers:** graph theory, probability, cache/memory hierarchy, pipelining, asymptotics/recurrences, CFG/PDA, parsing, intermediate code/optimisation, virtual memory, CPU scheduling, SQL/relational algebra, normal forms, TCP.
4. **Rarely tested (3 or fewer of 8 papers):** deadlock, file systems, lexical analysis, runtime environments, dynamic programming, hashing, Turing machines/undecidability, linked lists, ALU/control-unit design, DNS/HTTP, routing protocols.
5. **Algorithms is the one subject that has trended up:** 4–7 marks until 2025-CS1, then 11 (2025-CS2) and 9, 9 (2026). Graph traversals, MST and shortest paths drove the rise.
6. **Question templates repeat; exact questions do not.** Typical recurring templates: "what is the output of this C program", cache bit-field/tag-index sizing, IP forwarding-table lookup and fragmentation arithmetic, DFA/regex equivalence, LR/SLR table construction, conflict-serializability of a schedule, page-replacement traces, eigenvalue/rank properties.
7. **CS1 vs CS2 in the same year:** same syllabus, different questions. Subject marks differ by 6–14 marks in total across all subjects, and only about 63–70 of 100 marks match at topic level. Biggest single swing: Algorithms 6 vs 11 in 2025. Expect similar variation between CS1, CS2 and CS3 in 2027 and rely on normalisation.
8. **Difficulty varies year to year** (coaching-site ratings: 2021 moderate, 2022 moderate-difficult, 2023 moderate, 2024 moderate-difficult, 2025 easy-moderate, 2026 tricky/moderate-tough). MSQ questions were reported as tricky in 2026.

## What the 2027 syllabus change means for old-paper practice
- **Computer Networks lost** UDP, ARP/DHCP/ICMP, SMTP/FTP/email, framing, bridging, flooding and the OSI/TCP-IP stack comparisons. Old CN questions on those topics are no longer relevant (the [six affected questions](papers.html) are excluded from all statistics here); IP/CIDR/NAT, TCP, error detection, MAC/Ethernet, DV/LS routing, DNS and HTTP remain, and these made up the bulk of past CN marks.
- **COA gained** hardwired/microprogrammed control, ALU design, memory interfacing and cache mapping, and **dropped** the explicit mention of data-path and secondary storage. Past COA marks were dominated by cache and pipelining, which remain.
- **Digital Logic** now names the tabular (Quine–McCluskey) method explicitly.
- All other sections are word-for-word identical to 2026, so the 2022–2026 papers stay valid practice material for them.

## 2007 to 2021
These papers are in the official bulk archive (question papers only; I found no official answer keys for 2007 to 2020 there). Several are scanned images, which I read with OCR. OCR makes mistakes in maths and figures, so I have not published any numbers from them. Treat the 2022–2026 numbers above as the evidence base for now.
