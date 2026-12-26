"""How much do two sessions (sets) of the same GATE exam share?
For every pair of sessions of one year, count the questions of session A that have a question in session B whose text
similarity is >= 0.8 (near-identical), >= 0.6 (same template) or >= 0.5 (very similar). Prints a table."""
import itertools
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import find_repeats as fr   # noqa: E402

qs = fr.load_corpus()
keys, s = fr.similarity(qs)
idx = {}
for i, (p, q) in enumerate(keys):
    idx.setdefault(p, []).append(i)
year = lambda p: re.match(r'\d{4}', p).group(0)
byyear = {}
for p in idx: byyear.setdefault(year(p), []).append(p)
print('%-10s %-10s %5s %5s | %s' % ('session A', 'session B', 'Qs A', 'Qs B', 'A-questions with a counterpart in B at similarity >= 0.8 / 0.6 / 0.5'))
for y, ps in sorted(byyear.items()):
    for a, b in itertools.combinations(sorted(ps), 2):
        ia, ib = idx[a], idx[b]
        best = [max(s[i, j] for j in ib) for i in ia]
        print('%-10s %-10s %5d %5d | %3d / %3d / %3d' % (a, b, len(ia), len(ib), sum(x >= .8 for x in best), sum(x >= .6 for x in best), sum(x >= .5 for x in best)))
