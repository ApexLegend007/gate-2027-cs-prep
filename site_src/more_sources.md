# Sources and fact check

Facts last checked **26 December 2026**. **Verified** means I read it in an official document myself. **Reported** means a third-party site said it and I could not confirm it in an official document.

## Verified in the official brochure (IIT Madras, GATE 2027)
Document: [GATE 2027 information brochure](https://gate2027ib.iitm.ac.in/GATE2027-IB.pdf).
- Organising institute, 30 test papers, new RA paper, revised syllabi (section 5.2).
- Pattern: CBT, English, 3 hours, 65 questions (10 + 55), MCQ/MSQ/NAT, 1 or 2 marks, negative marking for MCQ only, no partial marking, CS marks 15/13/72 (section 4 and 7.3).
- Question type rules, NAT keypad and decimal-place rule, categories of questions (section 7.2).
- Dates: exams 6, 7, 13, 14, 20, 21 Feb 2027, sessions 9:30–12:30 and 2:30–5:30; results 19 Mar 2027; exam cities notified 4 Jan 2027; admit card and scorecard dates TBA; all liable to change (section 3).
- Registration windows ended 16 October 2026 (special window) (section 3).
- Exam-day timing and rules: seat 40 minutes before, login 20 minutes before, no login after 15 minutes, no leaving early, virtual calculator, prohibited items, scribble pad, 3-year ban for malpractice (section 7). Admit card and photo ID (sections 6.4 and 6.10).
- One session per candidate; normalisation formula; GATE score formula with Sq = 350 and St = 900; qualifying marks rule max(25, min(40, μ+σ)); OBC-NCL/EWS 9/10 and SC/ST/PwD 2/3 of the General figure; scorecard fee ₹500 and three-year validity (section 8).
- Eligibility, no age limit, no international centres (sections 6.1 and 6.4).
- Allowed two-paper combinations for CS (Table 4, tentative).
- MoE 70% weightage guideline, PSU list, disclaimers (sections 5.3 and 9).

## Verified on other official pages (read directly on 26 December 2026)
- Pattern and marks: [question paper pattern](https://gate2027.iitm.ac.in/question_paper_pattern).
- Registration closed on 16 October 2026; city allotment notification 4 January 2027; admit card date TBA; results 19 March 2027: [notifications](https://gate2027.iitm.ac.in/notifications) and [important dates](https://gate2027.iitm.ac.in/important_dates).
- CS sessions in the tentative schedule released 14 December 2026: CS1 on 6 Feb forenoon, CS2 on 6 Feb afternoon, CS3 on 7 Feb forenoon: [examination schedule](https://gate2027.iitm.ac.in/examination_schedule) (marked tentative).
- Allowed second papers with CS as primary (DA, EC, GE, MA, ME, PH, RA, ST): [two-paper combinations](https://gate2027.iitm.ac.in/two_paper_combinations).
- Admit card must be a printed copy; the assigned session is on the admit card; accepted original photo IDs for Indian candidates: [FAQs](https://gate2027.iitm.ac.in/faqs).
- GATE 2026 CS: 259,922 registered, 211,020 appeared, qualifying marks 30 / 27 / 20: [GATE 2026 cut-off page](https://gate2026.iitg.ac.in/cut-off.html).

**One place where official documents differ:** the brochure's application section lists a longer set of accepted photo IDs than the current FAQ. The site tells you to use the shorter FAQ list and the ID you declared.

## Verified by comparing two official syllabus PDFs
[GATE 2027 CS syllabus](https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/CS_GATE2027_Syllabus.pdf) against [GATE 2026 CS syllabus](https://gate2026.iitg.ac.in/doc/GATE2026_Syllabus/CS_2026_Syllabus.pdf), and the [2027 General Aptitude syllabus](https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/GA_GATE2027_Syllabus.pdf) against the 2026 one. Changes are in Digital Logic (wording), Computer Organization and Computer Networks. General Aptitude and all other sections are word-for-word identical.

## My own analysis (not official)
- Marks per subject and topic for the 2022–2026 papers (8 papers, 520 questions, of which 6 on topics removed in 2027 are excluded from all counts). Keyword rules plus about 150 manual corrections. On a random sample of 40 questions, 40 had the right subject tag and 38 the right topic tag (judged from text only). About 49 questions depend on a figure or table; I looked at those question pages myself, but the text extraction cannot see figures, so topic tags for them came from their wording.
- Repeated-question study: text similarity over about 1,590 questions from 26 papers and sessions (2007 to 2026), then I read both questions of every pair I describe. The scans of 2015, 2017 and 2020 are only partly readable (2017: about 48 of 65 questions per session; 2020: 61 of 65). OCR errors make the counts lower bounds. Method: `pipeline/find_repeats.py`; pair list: `analysis/similar_question_pairs.csv`.
- Question types (MCQ, MSQ, NAT) and mark shares: parsed from the official answer keys of the eight papers (each parses to 65 questions and 100 marks, which is a built-in consistency check).
- Figure and table questions: found by looking at the question pages. The list is not guaranteed complete.
- Numerical practice problems: written by me; every answer is recomputed by a program on every test run.
- A correction I made: the 2023 paper prints each question's number label after its text, so my first extraction numbered 2023 questions one too low. This is fixed, and `tests/test_references.py` now checks every cited question number against the official PDFs.
- Questions on removed topics: six questions from 2022–2026 (7 marks) depend on topics the 2027 syllabus removed (OSI layers, ARP, DHCP/SMTP/FTP, ICMP, MAC addressing across a switch, hard-disk geometry in Computer Organization). They are listed with reasons in `analysis/out_of_scope_2027.json` and excluded from every count. I did not exclude data-link flow-control questions (Stop-and-Wait, sliding window): the 2026 syllabus did not name them either, yet 2026 papers asked them, and the window arithmetic reappears in TCP flow control.
- Study checklists on subject pages are my expansion of the official wording.
- Lesson examples: arithmetic checked with scripts, C code compiled and run.

## Original practice material (written for this site)
- **Question bank and mock test:** 2,749 questions from 127 templates, all original. Each answer is computed by code when the question is generated (compiling and running the C shown, running the SQL in SQLite, brute force). `tests/test_bank.py` then recomputes about 626 of them from the question text alone, by separate code, and checks structure, difficulty tiers, notes links and topic coverage. The other answers rely on the generator's own computation and internal assertions, not on a second implementation. Solutions are my own writing and can contain slips: please report any.
- **Scope:** nothing from topics removed in 2027 (OSI and TCP/IP stacks, framing, bridging, flooding, ARP, DHCP, ICMP, UDP, SMTP, FTP, email, data path) appears in the bank, and a test fails if it does. Data-link flow control (sliding window) is not named in the 2027 syllabus, so the bank has none. TCP flow control is included.
- **Exam screen:** the on-screen virtual calculator, the NAT virtual keypad and the scribble pad are in the official brochure (checked by `tests/test_facts.py`). The palette states and button names in the mock follow the usual computer-based test layout; the real screen may differ in small ways, and the official mock tests are the final reference.
- **Notes:** the beginner "Start here" blocks, Foundation and Advancing notes and the one-line summaries of past questions are my own writing. The summaries describe each question's idea in my words; a test fails if one shares 7 consecutive words with the paper.

## Reported but not verified
- Difficulty ratings of past years (coaching-site opinions).
- Claims that the CS paper gained new AI/ML content: **not** supported by the official CS syllabus.
- How you are assigned to CS1, CS2 or CS3: not stated anywhere I could find. The admit card shows your session.

## Not yet done
- Papers before 2022 are used only for the repeated-question study; their subject and topic tagging and answer-key checking are not done.
- 33 lessons are written and every section of the syllabus has at least one. Sub-topics with no lesson of their own: combinatorics with generating functions, LU decomposition in depth, the normal, exponential and Poisson distributions, tuple-calculus details, relational-schema decomposition proofs, and several syllabus phrases in Computer Networks such as Ethernet frame formats.
- Figure and table questions were reviewed by eye, but the list may be missing a few.

## Reuse note
GATE papers are published by the organising institutes. The GATE 2023 site's terms say not to republish its material, so this site links to the official files and never copies the question text. All practice questions on this site are original. If the rights-holder ever gives written permission to reproduce papers, the site will say so here. The site is free and non-commercial (Vercel's free plan is for personal, non-commercial use).
