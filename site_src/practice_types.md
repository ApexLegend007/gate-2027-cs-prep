# MCQ, MSQ and NAT: where the marks come from

This page uses the **official answer keys** of the eight CS papers from 2022 to 2026 (the key lists each question's type) together with my subject and topic tags. The rules for each type are on the [exam overview](../exam/overview.html).

## The big picture

Of the 673 marks in the subject part of the eight papers (all General Aptitude questions are MCQ and are left out here):

- **MCQ (negative marking):** 168 questions, 246 marks, 37%
- **MSQ (no negative marking, no partial marks):** 133 questions, 202 marks, 30%
- **NAT (no negative marking, no partial marks):** 133 questions, 225 marks, 33%

**427 of 673 subject marks (63%) came from MSQ and NAT questions, which carry no negative marking.** Only about 37% of the subject marks were exposed to the 1/3 and 2/3 penalty. That is why the advice is to attempt every MSQ and NAT question.

## Per paper (questions / marks)

| Paper | MCQ | MSQ | NAT | MSQ + NAT marks (of 100) |
|---|---|---|---|---|
| 2022 | 32 / 47 | 15 / 25 | 18 / 28 | 53 |
| 2023 | 34 / 52 | 15 / 22 | 16 / 26 | 48 |
| 2024-CS1 | 29 / 42 | 20 / 30 | 15 / 26 | 56 |
| 2024-CS2 | 32 / 47 | 17 / 24 | 15 / 28 | 52 |
| 2025-CS1 | 29 / 44 | 13 / 18 | 22 / 37 | 55 |
| 2025-CS2 | 30 / 41 | 18 / 31 | 15 / 26 | 57 |
| 2026-CS1 | 28 / 43 | 24 / 35 | 13 / 22 | 57 |
| 2026-CS2 | 34 / 50 | 11 / 17 | 19 / 32 | 49 |

MCQ includes the 10 General Aptitude questions (15 marks) in every paper. Questions on topics removed from the 2027 syllabus are not counted (see [questions to skip](papers.html)), so a row can be a little under 100.

## By subject (8 papers combined: questions / marks)

| Subject | MCQ | MSQ | NAT | Share of marks with no negative marking |
|---|---|---|---|---|
| Operating System | 9 / 14 | 13 / 17 | 17 / 32 | 78% |
| Engineering & discrete maths | 28 / 36 | 27 / 44 | 26 / 40 | 70% |
| Theory of Computation | 13 / 18 | 19 / 30 | 6 / 11 | 69% |
| Computer Networks | 14 / 21 | 11 / 15 | 13 / 24 | 65% |
| Computer Organization | 16 / 24 | 9 / 13 | 17 / 31 | 65% |
| Databases | 15 / 21 | 14 / 20 | 9 / 16 | 63% |
| Digital Logic | 14 / 23 | 13 / 20 | 9 / 14 | 60% |
| Programming & Data Structures | 24 / 36 | 9 / 14 | 23 / 35 | 58% |
| Algorithms | 18 / 26 | 11 / 19 | 7 / 12 | 54% |
| Compiler Design | 17 / 27 | 7 / 10 | 6 / 10 | 43% |

## Topics that produce the most numerical (NAT) marks

| Topic | NAT questions | NAT marks | MSQ | MCQ |
|---|---|---|---|---|
| Programming & Data Structures: C programming (pointers, recursion, output) | 14 | 22 | 2 | 11 |
| Operating System: Memory management/virtual memory | 7 | 14 | 2 | 1 |
| Computer Organization: Cache & memory hierarchy | 7 | 13 | 5 | 5 |
| Computer Organization: Pipelining, hazards, CPU performance | 7 | 13 | 1 | 2 |
| Engineering & discrete maths: Probability & statistics | 7 | 13 | 2 | 5 |
| Engineering & discrete maths: Graph theory | 7 | 11 | 5 | 4 |
| Theory of Computation: Regular languages, DFA/NFA, regex | 5 | 9 | 5 | 5 |
| Computer Networks: IP (fragmentation, CIDR, NAT) | 5 | 9 | 5 | 3 |
| Databases: Relational algebra/calculus/SQL | 4 | 7 | 2 | 3 |
| Digital Logic: Sequential circuits | 4 | 7 | 0 | 4 |

Practise these with the [numerical practice problems](numericals.html).

## Patterns in the official keys

- **MSQ: how many options are correct?** Across 133 MSQ questions: exactly 1 correct in 18, exactly 2 in 75, exactly 3 in 40, and **all 4 in 0**. No MSQ in these eight papers had all four options correct. This is an observation about past papers, not a promise about 2027. (Where the key accepts two alternative answer sets, I counted the first.)
- **NAT answers:** 133 NAT questions, of which 28 have a decimal answer and 17 are accepted over a **range** (the key gives "from … to …" so small rounding differences are tolerated). Integer answers have a one-value range. The brochure advises rounding only at the very end.
- **MCQ answer letters (247 questions with a single letter):** A 93, B 57, C 56, D 41. A appears more often than the others overall (38%), but the share of A in a single paper ranges from 24% to 48%. **Do not use this to guess.** It is a descriptive count of eight papers, and a wrong guess still costs 1/3 or 2/3 of a mark.
- **Marks to all:** an answer key can award marks to everyone for a question (for example, 2023 Q2 in General Aptitude was marked "MTA" in the key). This is rare and cannot be planned for.

## What to do with this

1. Treat MSQ and NAT as the **main scoring area**, not a side issue: they are most of the subject marks and there is no penalty for trying.
2. For **MSQ**, judge each option separately (true or false), then select exactly the true ones. A single wrong option loses the whole question.
3. For **NAT**, practise calculations to the end without rounding in between, and check units. Many NAT questions are the same templates as the MCQs ([repeated questions](repeats.html)).
4. For **MCQ**, guess only when you can remove at least one option (the penalty is 1/3 or 2/3 of the question's marks).
