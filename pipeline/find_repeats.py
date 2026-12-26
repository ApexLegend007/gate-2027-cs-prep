"""Find questions that look alike across GATE CS papers (text similarity, TF-IDF cosine).

Input : work/ocr/<paper>.json   (made by pipeline/ocr_all.py; one entry per page with the page text)
Output: analysis/similar_question_pairs.csv   (paper, question numbers and similarity only; no question text)

Method and limits
- Each paper is split into questions at "Q.n" markers. Papers where fewer than 40 questions are found
  (scans that OCR read badly) are skipped and listed on screen.
- Digits are replaced by '#', so "same template, different numbers" scores high.
- A high score only means the wording is close. Read both questions before calling it a repeat.
- OCR errors lower scores, so counts are lower bounds.

Run:  pip install numpy ; python3 pipeline/find_repeats.py [threshold]
"""
import csv
import glob
import json
import math
import os
import re
import sys
from collections import Counter

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THRESH = float(sys.argv[1]) if len(sys.argv) > 1 else 0.38
STOP = set('the a an of to in is are be for and or on that this which following with as by at it from if then let consider given what any all one two three'.split())


def segment(text):
    parts = re.split(r'(?m)^\s*Q\.?\s*(\d{1,2})\b(?!\s*[–-]\s*Q)', text)
    best = {}
    for i in range(1, len(parts), 2):
        q, body = int(parts[i]), parts[i + 1]
        if 1 <= q <= 70 and (q not in best or len(body) > len(best[q])):
            best[q] = body
    return {q: re.sub(r'\s+', ' ', b).strip() for q, b in best.items() if len(re.sub(r'\s+', ' ', b).strip()) > 40}


def segment_labelled(text, pattern, offset_on_restart=0):
    """Layouts such as 'Question Number : 9' (2015, 2017) and 'Q.No. 9' (2020). Returns a list of sessions
    (one dict question -> text each): the numbering restarting means a new session (2015 has three) or, when
    offset_on_restart is set, a new section whose numbers continue after the previous one (2020: GA then CS)."""
    ms = list(re.finditer(pattern, text))
    sessions, cur, last = [], {}, 0
    for i, m in enumerate(ms):
        q = int(m.group(1))
        body = re.sub(r'\s+', ' ', text[m.end(): ms[i + 1].start() if i + 1 < len(ms) else len(text)]).strip()
        if q < last - 20 and last > 0 and offset_on_restart == 0:      # a big drop means a new session (small swaps are OCR/layout noise)
            sessions.append(cur); cur = {}
        if q <= last and offset_on_restart:
            q += offset_on_restart
        last = q
        if len(body) > 40 and q not in cur: cur[q] = body
    sessions.append(cur)
    return [x for x in sessions if len(x) >= 40]


def toks(s):
    s = re.sub(r'\d+', '#', s.lower())
    w = [x for x in re.findall(r'[a-z#]+', s) if x not in STOP and len(x) > 1]
    return w + [a + '_' + b for a, b in zip(w, w[1:])]


def load_corpus():
    qs = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'work', 'ocr', '*.json'))):
        name = re.sub(r'_CS(\d?)$', lambda m: '-CS' + m.group(1) if m.group(1) else '', os.path.basename(f)[:-5])
        text = '\n'.join(p['text'] for p in json.load(open(f, encoding='utf-8')))
        stem = os.path.basename(f)[:-5]
        if stem in ('2015_CS', '2017_CS1', '2017_CS2'):
            sess = segment_labelled(text, r'Question Number\s*:\s*(\d+)')
            names = [f'{name}-S{k + 1}' for k in range(len(sess))] if len(sess) > 1 else [name]
            for nm, seg in zip(names, sess):
                for q, t in seg.items(): qs[(nm, q)] = t
            print('read', stem, 'as', len(sess), 'session(s):', [len(x) for x in sess])
            continue
        if stem == '2020_CS':
            sess = segment_labelled(text, r'Q\.No\.\s*(\d+)', offset_on_restart=10)
            for seg in sess:
                for q, t in seg.items(): qs[(name, q)] = t
            print('read 2020 as', [len(x) for x in sess])
            continue
        seg = segment(text)
        if name == '2023':
            # In the 2023 PDF the "Q.n" label of each CS question is printed after its text, so the split above is one too low
            # (and official Q11 is attached to Q10). Renumber CS questions 11..64 -> 12..65; official Q11 is dropped here.
            seg = {(q + 1 if q >= 11 else q): t for q, t in seg.items() if q <= 64}
        if len(seg) < 40:
            print('skipped', name, '(only', len(seg), 'questions found)')
            continue
        for q, t in seg.items():
            qs[(name, q)] = t
    return qs


def similarity(qs):
    keys = sorted(qs)
    docs = [Counter(toks(qs[k])) for k in keys]
    df = Counter(t for d in docs for t in d)
    vocab = {t: i for i, t in enumerate(df)}
    n = len(docs)
    m = np.zeros((n, len(vocab)), dtype=np.float32)
    for i, d in enumerate(docs):
        for t, c in d.items():
            m[i, vocab[t]] = (1 + math.log(c)) * math.log(n / df[t])
    m /= np.linalg.norm(m, axis=1, keepdims=True) + 1e-9
    return keys, m @ m.T


def main():
    qs = load_corpus()
    keys, s = similarity(qs)
    n = len(keys)
    rows = [(keys[i][0], keys[i][1], keys[j][0], keys[j][1], round(float(s[i, j]), 3))
            for i in range(n) for j in range(i + 1, n) if keys[i][0] != keys[j][0] and s[i, j] >= THRESH]
    rows.sort(key=lambda r: -r[4])
    out = os.path.join(ROOT, 'analysis', 'similar_question_pairs.csv')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['paper_a', 'question_a', 'paper_b', 'question_b', 'text_similarity'])
        w.writerows(rows)
    print(n, 'questions from', len({k[0] for k in keys}), 'papers;', len(rows), 'pairs >=', THRESH,
          '|', sum(1 for r in rows if r[4] >= 0.5), '>= 0.5', '|', sum(1 for r in rows if r[4] >= 0.6), '>= 0.6')


if __name__ == '__main__':
    main()
