# Tests

Five independent suites. All must pass before a change is published.

| Suite | What it checks | Needs |
|---|---|---|
| `test_site.py` | **Black-box tests in a real browser** (headless Chromium): every page loads with no console errors, one `h1`, unique titles, no leftover Markdown, valid internal links and anchors, no horizontal scroll at 360/768/1280/1920 px, accessibility with axe-core (light and dark theme), and the interactive features (menu, theme, search, countdown, charts, saved checklists, home progress, answer toggles, timer, keyboard skip link). `--external` also checks every outside link. | `playwright`, Chromium |
| `test_facts.py` | **Fact check against the official documents**: reads the GATE 2027 brochure and the 2027/2026 syllabus PDFs and asserts every key fact on the site (dates, pattern, marks, rules, formulas) has evidence there, that each subject page reproduces the official 2027 syllabus text, and that the "unchanged" and "changed" claims are true. | `pypdf`, internet |
| `test_numericals.py` | **Recomputes every numerical practice problem** (C compiled and run, SQL run, the rest calculated) and checks the page states the same answer. | `numpy`, a C compiler |
| `test_bank.py` | **Checks the 3,200+ generated practice questions**: structure, difficulty tiers, notes links, no topic removed from the 2027 syllabus, every tagged topic covered, and about 600 answers recomputed from the question text by independent code (compiling the C shown, running the SQL, brute force, IEEE-754 decoding and more). | `gcc`, `numpy` |
| `test_layout.py` | **Opens every page at five screen sizes** (360 and 390 px phones, a tablet, a laptop, a wide desktop) and checks for sideways scrolling, clipped content, fixed panels covering the text, tiny tap targets, small body text and over-tall headers; it also tries the calculator, mock palette and keypad at each size. | `playwright` |
| `test_bank_independent.py` | **A second, independent recomputation of about 2,200 generated answers** (97 question types; with `test_bank.py`, 132 of the 148 types are covered; the remaining true/false and word-usage banks are reviewed by hand) using different algorithms from the generator: Bellman–Ford for Dijkstra, Prim for Kruskal, brute force for colourings, K-maps and relation counts, tick-by-tick schedulers, permutation search for the banker's algorithm, numpy for linear algebra. True/false fact banks are reviewed by hand instead. | `numpy` |
| `test_notes.py` | **Recomputes every numeric practice answer on the Notes pages**, checks that each tagged syllabus topic has a note, and that the generated past-question lists match the answer keys and omit removed-topic questions. | `numpy` |
| `test_chapters.py` | **Recomputes the numbers in the chapter notes** (CRC, fragmentation, page faults, disk scheduling, Huffman, LCS, IEEE-754, K-maps and more with independent code), checks every syllabus topic has chapters, and scans them for removed-topic words. | `numpy` |
| `test_references.py` | **Checks every question cited on the repeated-questions page** by opening the official PDF and looking for the expected wording next to the question number (this is the guard against numbering slips). | `pymupdf`, internet |
| `test_lessons.py` | **Recomputes every worked example and practice answer** (C code is compiled and run, SQL is run in SQLite, cache, paging, networking, probability, automata and parsing results are calculated) and checks the lesson text states the same answer. | `numpy`, a C compiler |

Run everything:

    pip install markdown numpy pypdf playwright pymupdf && python3 -m playwright install chromium
    python3 pipeline/build_site.py
    python3 tests/test_site.py            # add --external for outside links; pass a URL to test a live site
    python3 tests/test_facts.py
    python3 tests/test_lessons.py
    python3 tests/test_numericals.py
    python3 pipeline/gen/build_bank.py
    python3 tests/test_bank.py
    python3 tests/test_layout.py
    python3 tests/test_notes.py
    python3 tests/test_chapters.py
    python3 tests/test_references.py

A test that cannot fail is useless, so the suites were checked by breaking things on purpose (for example, changing "40 minutes" to "45 minutes" makes `test_facts.py` fail).

Not covered: judging whether an explanation is a *good* explanation, or whether the pattern counts (tagging of old papers) are right. The patterns page reports a measured sample accuracy instead.
