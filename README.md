# GATE 2027 CS/IT prep site

A free, non-commercial, open-source study site for GATE 2027 (Computer Science & IT). It has:

- **Notes** for every syllabus topic and sub-topic: a beginner "Start here" block, Foundation and Advancing notes, 260 chapter notes that explain the sub-topics with worked examples, how often each topic was asked in 2022–2026, and the official questions listed by number and answer key (not copied).
- **Learn**: 33 worked lessons from scratch.
- **Works offline** once visited (a small service worker keeps pages and the question bank), and the question bank has keyword search.
- **Practice**: a question bank of 3,200+ original MCQ, MSQ and NAT questions (506 with figures) at three difficulty levels, each with a worked solution, a shortcut and the common mistake; and a GATE-pattern mock test with the exam's on-screen calculator and virtual keypad.
- **Plans**: a 14-day crash course, a six-week plan and longer plans.
- The official 2027 syllabus with the 2026→2027 changes, exam rules and facts checked against the official brochure.

## Layout
- `site/` – the built website (plain HTML, CSS and a little JavaScript; nothing to build to host it)
- `site_src/` – Markdown source: pages, `notes/` (one file per subject) and `lessons/`
- `pipeline/build_site.py` – turns `site_src/` into `site/` (`pip install markdown`, then `python3 pipeline/build_site.py`)
- `pipeline/gen/` – the question generator: `t_*.py` are the templates, `tips.py` holds the shortcuts and common mistakes. `python3 pipeline/gen/build_bank.py` writes `site/data/bank.json` (needs `gcc`)
- `pipeline/beginner.txt`, `pipeline/ideas/` – my beginner blocks and my one-line summaries of past questions
- `pipeline/make_stats.py` – recomputes the past-paper statistics and topic question index
- `analysis/` – answer keys, figure list, similar-question pairs, the list of questions excluded because their topic was removed in 2027, and the question summaries
- `tests/` – eight test suites, described in `tests/README.md` (browser tests with accessibility checks, a responsive layout audit at five screen sizes, facts against the official PDFs, lesson and numerical recomputation, citations, notes, and the question bank). CI runs them on every push.

## Rules this project follows
- **Official question papers are not included or copied.** Download them from the [official GATE 2027 site](https://gate2027.iitm.ac.in/download); the site links to them.
- Questions on topics removed from the 2027 syllabus are excluded everywhere, and a test fails if one appears in the practice bank.
- No names or personal data in commits.

Deploy: import this repo in Vercel. `vercel.json` points the output directory at `site/`, so no build command is needed.

Unofficial; not affiliated with IIT Madras or the GATE committee. Check dates and rules in the [official brochure](https://gate2027ib.iitm.ac.in/GATE2027-IB.pdf).
