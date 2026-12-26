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

## Verified on other official pages
- Pattern and marks: [question paper pattern](https://gate2027.iitm.ac.in/question_paper_pattern).
- Session codes for CS (CS1, CS2, CS3): [examination schedule](https://gate2027.iitm.ac.in/examination_schedule), marked tentative. How candidates are mapped to these codes is not explained there.

## Verified by comparing two official syllabus PDFs
[GATE 2027 CS syllabus](https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/CS_GATE2027_Syllabus.pdf) against [GATE 2026 CS syllabus](https://gate2026.iitg.ac.in/doc/GATE2026_Syllabus/CS_2026_Syllabus.pdf), and the [2027 General Aptitude syllabus](https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/GA_GATE2027_Syllabus.pdf) against the 2026 one. Changes are in Digital Logic (wording), Computer Organization and Computer Networks. General Aptitude and all other sections are word-for-word identical.

## My own analysis (not official)
- Marks per subject and topic for the 2022–2026 papers (8 papers, 520 questions). Keyword rules plus about 150 manual corrections. On a random sample of 40 questions, 40 had the right subject tag and 38 the right topic tag (judged from text only). Between 7 and 19 questions per paper depend on figures that text extraction cannot see, so those were tagged from words only. One question (2023 Q65, 2 marks) could not be read.
- Repeated-question study: text similarity over about 1,240 questions from 20 papers (2007–2014, 2016, 2018, 2019, 2021, 2022–2026), then I read both questions of every pair I describe. Papers from 2015, 2017 and 2020 could not be split into questions (poor scans), so they are not covered. OCR errors make the counts lower bounds. Method: `pipeline/find_repeats.py`; pair list: `analysis/similar_question_pairs.csv`.
- Study checklists on subject pages are my expansion of the official wording.
- Lesson examples: arithmetic checked with scripts, C code compiled and run.

## Reported but not verified
- 2026 CS qualifying marks (General 30, OBC-NCL/EWS 27, SC/ST/PwD 20), from third-party sites. They fit the official ratios (27 = 0.9 × 30 and 20 = (2/3) × 30) but I did not see them on an official page.
- Difficulty ratings of past years (coaching-site opinions).
- Claims that the CS paper gained new AI/ML content: **not** supported by the official CS syllabus.
- Which of CS1, CS2 and CS3 you will get, and how many CS sessions there will be: not stated in the brochure.

## Not yet done
- Papers before 2022 are used only for the repeated-question study; their subject and topic tagging and answer-key checking are not done. 2015, 2017 and 2020 are not covered at all.
- 13 lessons are written; many syllabus topics (for example OS scheduling and synchronization, TCP, transactions, compiler optimisation, syntax-directed translation) still have none.
- Figure-based questions have not been reviewed one by one.

## Reuse note
GATE papers are published by the organising institutes. The GATE 2023 site's terms say not to republish its material, so this site links to the official files. The site is free and non-commercial (Vercel's free plan is for personal, non-commercial use).
