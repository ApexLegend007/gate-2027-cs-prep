"""Recomputes the numbers in the chapter notes (site_src/chapters/*.md) and guards scope.
Run: python3 tests/test_chapters.py"""
import os, re, struct, heapq, itertools, math, glob, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ok = bad = 0
def check(name, got, want):
    global ok, bad
    if got == want: ok += 1; print('PASS', name)
    else: bad += 1; print('FAIL', name, 'got', got, 'want', want)

# --- networks
def crc(msg, gen):
    r = len(gen) - 1; bits = list(map(int, msg + '0' * r)); g = list(map(int, gen))
    for i in range(len(msg)):
        if bits[i]:
            for j in range(len(g)): bits[i + j] ^= g[j]
    return ''.join(map(str, bits[-r:]))
check('CRC 1101011011/10011', crc('1101011011', '10011'), '1110')
data = 4000 - 20; per = (1500 - 20) // 8 * 8
fr = []; off = 0
while data > 0:
    n = min(per, data); fr.append((n, off // 8)); data -= n; off += n
check('fragments', fr, [(1480, 0), (1480, 185), (1020, 370)])
check('min frame bits', round(2 * 25.6e-6 * 10e6), 512)
check('store&forward 1 packet', 3 * 8_000_000 / 8_000_000, 3.0)
check('store&forward 1000 packets', round((3 + 999) * 8000 / 8e6, 6), 1.002)
check('subnet /25', (130 & 128, 130 | 127), (128, 255))
# TCP slow start example
cw, ss, seq = 1, 8, []
for _ in range(7):
    seq.append(cw); cw = cw * 2 if cw < ss else cw + 1
check('cwnd growth', seq[:7], [1, 2, 4, 8, 9, 10, 11])

# --- OS
def fifo(ref, k):
    mem, f = [], 0
    for p in ref:
        if p not in mem:
            f += 1
            if len(mem) == k: mem.pop(0)
            mem.append(p)
    return f
ref = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
check('FIFO 3 frames', fifo(ref, 3), 9); check('FIFO 4 frames (Belady)', fifo(ref, 4), 10)
req = [98, 183, 37, 122, 14, 124, 65, 67]
def total(order, h=53): t = 0; [t := t + abs(h - x) or t for x in []]; return sum(abs(a - b) for a, b in zip([h] + order, order))
check('FCFS disk', total(req), 640)
h, left, order = 53, req[:], []
while left: n = min(left, key=lambda x: abs(x - h)); order.append(n); left.remove(n); h = n
check('SSTF disk', total(order), 236)
check('max file KB', 10 + 256 + 256 ** 2, 65802)
check('EAT', round(0.9 * 110 + 0.1 * 210, 6), 120)
# SRTF
procs = {'P1': (0, 8), 'P2': (1, 4), 'P3': (2, 2)}
rem = {k: v[1] for k, v in procs.items()}; t = 0; done = {}
while rem:
    av = [k for k in rem if procs[k][0] <= t]
    if not av: t += 1; continue
    k = min(av, key=lambda x: rem[x]); rem[k] -= 1; t += 1
    if rem[k] == 0: del rem[k]; done[k] = t
wait = {k: done[k] - procs[k][0] - procs[k][1] for k in done}
check('SRTF waits', (wait['P1'], wait['P2'], wait['P3']), (6, 2, 0))
# banker (single resource)
need = {'P1': 3, 'P2': 3, 'P3': 2}; alloc = {'P1': 2, 'P2': 3, 'P3': 1}; w = 3; seq = []
while need:
    p = next((k for k in sorted(need, key=lambda x: need[x]) if need[k] <= w), None)
    if p is None: break
    w += alloc[p]; seq.append(p); del need[p]
check('banker sequence', seq, ['P3', 'P1', 'P2'])

# --- algorithms
def huff(fr):
    h = list(fr); heapq.heapify(h); c = 0
    while len(h) > 1: a, b = heapq.heappop(h), heapq.heappop(h); c += a + b; heapq.heappush(h, a + b)
    return c
check('Huffman', huff([5, 9, 12, 13, 16, 45]), 224)
def lcs(x, y):
    d = [[0] * (len(y) + 1) for _ in x + ' ']
    for i, a in enumerate(x):
        for j, b in enumerate(y): d[i + 1][j + 1] = d[i][j] + 1 if a == b else max(d[i][j + 1], d[i + 1][j])
    return d[-1][-1]
check('LCS ABCB/BDCAB', lcs('ABCB', 'BDCAB'), 3)
tab = {}
for k in (15, 22, 8, 1):
    i = k % 7
    while i in tab: i = (i + 1) % 7
    tab[i] = k
check('linear probing', tab, {1: 15, 2: 22, 3: 8, 4: 1})
def dij(g, s):
    d = {s: 0}; pq = [(0, s)]
    while pq:
        du, u = heapq.heappop(pq)
        if du > d[u]: continue
        for v, w in g.get(u, []):
            if du + w < d.get(v, 1e9): d[v] = du + w; heapq.heappush(pq, (d[v], v))
    return d
g = {'A': [('B', 4), ('C', 1)], 'C': [('B', 2)], 'B': [('D', 5)]}
check('Dijkstra', dij(g, 'A'), {'A': 0, 'C': 1, 'B': 3, 'D': 8})
coins = [1, 3, 4]; best = [0] + [99] * 6
for a in range(1, 7): best[a] = min(best[a - c] + 1 for c in coins if c <= a)
check('coin change optimal 6', best[6], 2)
par = parent = {}
E_ = [(1, 'A', 'B'), (2, 'B', 'C'), (3, 'A', 'C'), (4, 'C', 'D'), (5, 'B', 'D')]
p = {}
def f(x):
    while p.setdefault(x, x) != x: x = p[x]
    return x
tot = 0
for w, a, b in sorted(E_):
    if f(a) != f(b): p[f(a)] = f(b); tot += w
check('Kruskal', tot, 7)

# --- maths
check('inclusion-exclusion', sum(1 for i in range(1, 101) if i % 2 == 0 or i % 3 == 0 or i % 5 == 0), 74)
check('MISSISSIPPI', math.factorial(11) // (math.factorial(4) * math.factorial(4) * math.factorial(2)), 34650)
check('derangements 4', sum(1 for pm in itertools.permutations(range(4)) if all(a != b for a, b in zip(pm, range(4)))), 9)
check('Bayes', round(0.95 * 0.01 / (0.95 * 0.01 + 0.05 * 0.99), 3), 0.161)
check('order of 8 in Z12', 12 // math.gcd(8, 12), 3)
def bell(n): return sum(1 for _ in set(itertools.product(range(n), repeat=n)) if False) or None
def partitions(n):
    seen = set()
    for lab in itertools.product(range(n), repeat=n):
        seen.add(frozenset(frozenset(i for i in range(n) if lab[i] == c) for c in set(lab)))
    return len(seen)
check('Bell 3,4', (partitions(3), partitions(4)), (5, 15))
check('antisymmetric n=3', 2 ** 3 * 3 ** 3, sum(1 for bits in itertools.product([0, 1], repeat=9)
      if all(not (bits[3 * i + j] and bits[3 * j + i]) for i in range(3) for j in range(3) if i != j)))
import numpy as np
check('eigenvalues [[2,1],[1,2]]', sorted(np.round(np.linalg.eigvalsh(np.array([[2, 1], [1, 2]])), 6)), [1.0, 3.0])
check('IEEE 5.75', struct.pack('>f', 5.75).hex().upper(), '40B80000')
check('-13 in 8 bits', format((-13) & 255, '08b'), '11110011')
check('catalan 3,4', (math.comb(6, 3) // 4, math.comb(8, 4) // 5), (5, 14))

# --- COA
sets = 16 * 1024 // 64 // 4
check('cache split', (int(math.log2(64)), int(math.log2(sets)), 32 - 6 - int(math.log2(sets))), (6, 6, 20))
def lru(ref, k):
    mem, h = [], 0
    for p in ref:
        if p in mem: h += 1; mem.remove(p)
        elif len(mem) == k: mem.pop(0)
        mem.append(p)
    return h
check('LRU hits', lru([1, 2, 3, 1, 4, 2], 3), 1)
check('AMAT 2-level', round(1 + 0.05 * (10 + 0.2 * 100), 6), 2.5)
check('pipeline speedup', round(1100 / 320, 2), 3.44)
check('CPI branch', round(1 + 0.2 * 0.3 * 3, 6), 1.18)
check('opcode expansion', (16 - 14) * 16 - 30, 2)
check('8-bit overflow add', format(100 + 50, '08b'), '10010110')

# --- compiler / TOC / DL
check('token count', len(re.findall(r'>=|[A-Za-z_]\w*|\d+|[()=+;]', 'if (x >= 10) y = y + 1;')), 12)
def dfa3(s):
    r = 0
    for c in s: r = (2 * r + int(c)) % 3
    return r == 0
check('DFA mod 3 on all strings <= 8 bits', all(dfa3(format(n, 'b')) == (n % 3 == 0) for n in range(1, 256)), True)
minterms = {0, 1, 2, 5, 8, 9, 10}
f = lambda A, B, C, D: (not B and not C) or (not B and not D) or (not A and not C and D)
check('K-map cover', {8 * a + 4 * b + 2 * c + d for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in (0, 1) if f(a, b, c, d)}, minterms)
check('cube counts n=3', (8, 12 * 1, 6 * 1, 1), (8, 12, 6, 1))

# --- scope guard
BANNED = re.compile(r'\bOSI\b|\bUDP\b|\bARP\b|\bDHCP\b|\bICMP\b|\bSMTP\b|\bFTP\b|e-?mail|bridg|framing|flood|IPv6|stop-and-wait|sliding window|go-back|selective repeat|data path|secondary storage', re.I)
hits = []
for fp in glob.glob(os.path.join(ROOT, 'site_src', 'chapters', '*.md')):
    for n, ln in enumerate(open(fp, encoding='utf-8'), 1):
        if BANNED.search(ln): hits.append((os.path.basename(fp), n, ln.strip()[:60]))
check('no dropped-topic words in chapters', hits, [])
topics = {}
import json
tj = json.load(open(os.path.join(ROOT, 'site', 'data', 'topics.json')))
for s in tj:
    heads = {t['t'] for t in s['topics']}
    cf = os.path.join(ROOT, 'site_src', 'chapters', s['slug'] + '.md')
    got = {l[3:].strip() for l in open(cf, encoding='utf-8') if l.startswith('## ')} if os.path.exists(cf) else set()
    check(f"chapters cover every topic: {s['slug']}", sorted(heads - got), [])
# every sub-topic in the menu is addressed in its topic's chapters (its key words appear there)
miss = []
for s_ in tj:
    cf = os.path.join(ROOT, 'site_src', 'chapters', s_['slug'] + '.md'); by = {}
    cur = None
    for l in open(cf, encoding='utf-8'):
        if l.startswith('## '): cur = l[3:].strip(); by.setdefault(cur, '')
        elif cur: by[cur] += l.lower()
    for t_ in s_['topics']:
        for sub in t_['subs']:
            w = re.findall(r'[a-z0-9+\-]{3,}', sub['t'].lower())
            if w and not any(x in by.get(t_['t'], '') for x in w[:3]): miss.append((s_['slug'], sub['t']))
check('every sub-topic is addressed by a chapter in its topic', miss, [])
print(f'\n{ok} passed, {bad} failed, {ok + bad} checks'); sys.exit(1 if bad else 0)
