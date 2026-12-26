# GATE 2027 CS/IT prep site

A free, non-commercial, static study site for GATE 2027 (Computer Science & IT): official 2027 syllabus with the 2026→2027 changes, patterns from the 2022–2026 papers, a six-week plan, and from-scratch lessons.

- `site/` – the built website (plain HTML, CSS and a little JavaScript; no build tools needed to host it)
- `site_src/` – Markdown source for the pages and lessons
- `pipeline/build_site.py` – turns `site_src/` into `site/` (`pip install markdown`, then `python3 pipeline/build_site.py`)
- `pipeline/ocr_all.py` – extracts text and page images from papers using PyMuPDF and RapidOCR
- `ANALYSIS.md`, `SYLLABUS_2027_CS.md`, `subject_marks_2022_2026.csv`, `topic_stats.json` – analysis outputs

Official question papers are **not** included. Download them from the [official GATE 2027 site](https://gate2027.iitm.ac.in/download); the site links to them.

Deploy: import this repo in Vercel. `vercel.json` already points the output directory at `site/`, so no build command is needed.

Unofficial; not affiliated with IIT Madras or the GATE committee. Check dates and rules in the [official brochure](https://gate2027ib.iitm.ac.in/GATE2027-IB.pdf).
