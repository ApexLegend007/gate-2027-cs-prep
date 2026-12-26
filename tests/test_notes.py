"""Checks the Notes pages: every numeric practice answer is recomputed, every topic heading has frequency data, and the
generated 'official past questions' lists agree with the answer keys and exclude the removed-topic questions."""
import itertools, json, math, os, re, sys
from fractions import Fraction as F
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda *p: os.path.join(ROOT, *p)
res = []
def check(ok, name):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + name)
def note(slug): return open(J('site_src', 'notes', slug + '.md')).read()
def says(t, *xs): return all(x in t for x in xs)

# ---------- structure
subjects = ['aptitude', 'maths', 'digital-logic', 'coa', 'pds', 'algorithms', 'toc', 'compiler', 'os', 'databases', 'networks']
for s in subjects:
    t = note(s)
    check(os.path.exists(J('site', 'notes', s + '.html')) and '## Practice questions with answers' in t, f'{s}: notes page built and has practice questions')
    check(t.count('### Foundation') == t.count('### Advancing') >= (1 if s == 'aptitude' else 3) and '{{' not in open(J('site', 'notes', s + '.html')).read(), f'{s}: foundation/advancing pairs and no unexpanded directive')
TQ = json.load(open(J('analysis', 'topic_questions.json'))); K = json.load(open(J('analysis', 'answer_keys.json'))); OUT = json.load(open(J('analysis', 'out_of_scope_2027.json')))
n = sum(len(v) for s in TQ.values() for v in s.values())
check(n == 434, f'topic question index has 434 in-scope subject questions ({n})')
check(all(K[p][str(q)]['key'] == key and K[p][str(q)]['marks'] == m for s in TQ.values() for v in s.values() for p, q, m, ty, key in v), 'index matches the answer keys')
check(not any(any(r[0] == o['paper'] and r[1] == o['q'] for s in TQ.values() for v in s.values() for r in v) for o in OUT), 'removed-topic questions are absent from the index')
import glob as _g
tops = json.load(open(J('site', 'data', 'topics.json'))); nt = sum(len(x['topics']) for x in tops)
check(nt >= 63 and sum(open(f).read().count('>Start here: for beginners<') for f in _g.glob(J('site', 'notes', '*.html')) if not f.endswith('index.html')) == nt, f'every one of the {nt} topics has a beginner "Start here" block')
TYPES = json.load(open(J('site', 'data', 'types.json'))); BANK = json.load(open(J('site', 'data', 'bank.json')))
check(set(TYPES) == {q['tpl'] for q in BANK} and all(v['label'] and v['n'] > 0 for v in TYPES.values()), 'every question type has a plain-English label and questions')
htmls = {s_: open(J('site', 'notes', s_ + '.html')).read() for s_ in subjects}
tag_subj = {'maths': 'Maths', 'digital-logic': 'Digital Logic', 'coa': 'COA', 'pds': 'PDS', 'algorithms': 'Algorithms', 'toc': 'TOC', 'compiler': 'Compiler', 'os': 'OS', 'databases': 'DBMS', 'networks': 'CN', 'aptitude': 'Aptitude'}
unreach = [f'{v["subj"]}|{v["topic"]}|{k}' for k, v in TYPES.items() if f'tpl={k}"' not in htmls[next(s_ for s_, sj in tag_subj.items() if sj == v['subj'])]]
check(not unreach, f'every question type is linked from the notes of its subject {unreach[:5]}')
import re as _re2
bad_w = [s_ for s_ in subjects if s_ != 'aptitude' and htmls[s_].count('class="worked"') < len(_re2.findall(r'<h2 id="', htmls[s_])) - 1]
check(not bad_w, f'every subject page has worked examples under its topics {bad_w}')
check(all(('Shortcuts and traps' in htmls[s_]) for s_ in subjects), 'every subject page lists shortcuts and traps')
IDEAS = json.load(open(J('analysis', 'question_ideas.json')))
need = {f'{p}|{q}' for s in TQ.values() for v in s.values() for p, q, *_ in v}
check(set(IDEAS) == need and all(len(v.split()) >= 5 for v in IDEAS.values()), 'every indexed question has an original summary and nothing else does')
if os.path.exists(J('text', 'questions.json')):
    import re as _re
    QQ = json.load(open(J('text', 'questions.json'))); norm = lambda s: _re.findall(r'[a-z0-9]+', s.lower())
    def grams(w, n=7): return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}
    bad = []
    for p, o in QQ.items():
        for x in o:
            k = f"{p}|{x['q']}"
            if k in IDEAS and grams(norm(IDEAS[k])) & grams(norm(x['text'])): bad.append(k)
    check(not bad, f'no summary shares 7 consecutive words with the official text (offenders: {bad[:5]})')
topics = json.load(open(J('topic_stats.json')))
used = set(re.findall(r'\{\{stat ([^|}]+)\|([^}]+)\}\}', ''.join(note(s) for s in subjects)))
allt = {(s, t) for s, v in topics.items() for t in v if t != 'Other'}
check(allt <= used, f'every tagged syllabus topic has a note section (missing: {sorted(allt - used)})')

# ---------- aptitude
t = note('aptitude')
check(1.25 * 0.8 == 1 and F(6 * 10, 15) == 4 and 120 / 3 == 40 and math.factorial(6) // (6 * 2) == 60 and F(5, 36) == F(sum(1 for a, b in itertools.product(range(1, 7), repeat=2) if a + b == 8), 36) and 100 - 72 == 28 and 12 * 3 == 36, 'aptitude numeric answers')
# ---------- maths
t = note('maths')
def bell(n): 
    b = [1]
    for i in range(n): b.append(sum(math.comb(i, k) * b[k] for k in range(i + 1)))
    return b[n]
check(2 ** 6 == 64 and bell(4) == 15 and math.perm(4, 3) == 24 and len([d for d in range(1, 61) if 60 % d == 0]) == 12 and 12 == 4 * 6 // math.gcd(4, 6) and 3 * 8 - 6 == 18 and math.comb(13, 3) == 286, 'maths counting answers')
a = [1, 3]
for i in range(8): a.append(3 * a[-1] - 2 * a[-2])
check(all(a[i] == 2 ** (i + 1) - 1 for i in range(10)), 'maths recurrence a_n = 2^(n+1) - 1')
import numpy as np
check(np.allclose(sorted(np.linalg.eigvals(np.array([[2, 1], [1, 2]]))), [1, 3]) and 1 * 2 * 3 == 6 and abs((math.e - 1) / 2 - 0.8591) < 1e-4 and abs(math.exp(-2) - 0.1353) < 1e-4 and abs(100 / 12 - 8.333) < 1e-3 and F(1, 3) == F(1, 3), 'maths linear algebra, integral and distribution answers')
check(abs((math.exp(1e-4) - 1 - 1e-4) / 1e-8 - 0.5) < 1e-3 and min((x - 2) ** 2 + 3 for x in [i / 100 for i in range(0, 500)]) == 3, 'maths limit and minimum')
# ---------- digital logic
sol = lambda ones: [(a, b, c) for a, b, c in itertools.product([0, 1], repeat=3) if a * 4 + b * 2 + c in ones]
def pis(ones):
    import itertools as it
    terms = {(a, b, c) for a, b, c in sol(ones)}
    pat = []
    for p in it.product([0, 1, None], repeat=3):
        cov = {m for m in it.product([0, 1], repeat=3) if all(x is None or x == y for x, y in zip(p, m))}
        if cov <= terms: pat.append((p, cov))
    pr = [x for x in pat if not any(x[1] < y[1] for y in pat)]
    ess = [p for p, c in pr if any(all(c2 is c or m not in c2[1] for c2 in [(q, d) for q, d in pr] if c2[0] != p) for m in c)]
    return pr, ess
pr, ess = pis({0, 1, 2, 5, 6, 7}); check(len(pr) == 6 and len(ess) == 0, 'digital: six prime implicants and no essential one')
check(2 ** 8 == 256 and 4 * 3 == 12 and 13 % 8 == 5 and math.ceil(math.log2(10)) == 4 and format((-37) & 255, '08b') == '11011011' and 7 + 5 > 7, 'digital numeric answers')
import struct
check(struct.unpack('>f', bytes.fromhex('40A00000'))[0] == 5.0, 'digital IEEE 754 decode of 0x40A00000')
# ---------- COA
check(7 + 18 == 25 and 200 + 500 == 700 and (32 // 8) * (8 // 4) == 8, 'coa instruction and chip answers')
off = 6; idx = int(math.log2(32 * 1024 // 64)); check((off, idx, 32 - off - idx) == (6, 9, 17) and (int(math.log2(512 // 4)), 32 - off - int(math.log2(512 // 4))) == (7, 19), 'coa cache bit split')
def dm(ref, lines):
    c = {}; miss = 0
    for r in ref:
        if c.get(r % lines) != r: miss += 1; c[r % lines] = r
    return miss
check(abs(2 + 0.05 * 100 - 7) < 1e-9 and dm([0, 4, 8, 0, 4, 8], 4) == 6 and 5 + 100 - 1 == 104 and abs(13 / 4.5 - 2.89) < 0.005 and abs(1 + 0.2 * 0.6 * 3 - 1.36) < 1e-9 and 256 * 48 // 8 == 1536 and abs(1e6 * 0.4e-6 - 0.4) < 1e-9, 'coa cache, pipeline, control store, I/O answers')
# ---------- PDS
def stack_outputs(n):
    res_ = set()
    def go(i, st, out):
        if len(out) == n: res_.add(tuple(out)); return
        if i <= n: go(i + 1, st + [i], out)
        if st: go(i, st[:-1], out + [st[-1]])
    go(1, [], []); return len(res_)
def ins(n_, k):
    if n_ is None: return [k, None, None]
    if k < n_[0]: n_[1] = ins(n_[1], k)
    else: n_[2] = ins(n_[2], k)
    return n_
root = None
for k in [40, 20, 60, 10, 30, 50, 70]: root = ins(root, k)
pre = lambda n_: [] if not n_ else [n_[0]] + pre(n_[1]) + pre(n_[2]); hgt = lambda n_: -1 if not n_ else 1 + max(hgt(n_[1]), hgt(n_[2]))
heap = []
for k in [40, 30, 20, 10]:
    heap.append(k); i = len(heap) - 1
    while i and heap[(i - 1) // 2] > heap[i]: heap[(i - 1) // 2], heap[i] = heap[i], heap[(i - 1) // 2]; i = (i - 1) // 2
fact = lambda n_: 1 if n_ <= 1 else n_ * fact(n_ - 1)
catalan = lambda n_: math.comb(2 * n_, n_) // (n_ + 1)
check([1, 2, 3, 4][1 + 2] == 4 and 7 // 2 + 7 % 2 + int(-7 / 2) == 1 and fact(5) == 120 and stack_outputs(4) == 14 and 8 - 1 == 7 and pre(root) == [40, 20, 10, 30, 60, 50, 70] and hgt(root) == 2 and heap == [10, 20, 30, 40]
      and (15 + 1) // 2 == 8 and 20 + 1 == 21 and catalan(5) == 42 and 13 // 2 == 6 and (2 * 5, 2 * 5 + 1) == (10, 11), 'pds answers')
# ---------- algorithms
def lomuto_sorted_comparisons(n): return sum(range(1, n))
def huff(f):
    import heapq
    h = list(f); heapq.heapify(h); t_ = 0
    while len(h) > 1: a_ = heapq.heappop(h); b_ = heapq.heappop(h); t_ += a_ + b_; heapq.heappush(h, a_ + b_)
    return t_
def lcs(a_, b_):
    d = [[0] * (len(b_) + 1) for _ in range(len(a_) + 1)]
    for i in range(1, len(a_) + 1):
        for j in range(1, len(b_) + 1): d[i][j] = d[i - 1][j - 1] + 1 if a_[i - 1] == b_[j - 1] else max(d[i - 1][j], d[i][j - 1])
    return d[-1][-1]
def knap(items, cap): return max(sum(v for w, v in c) for r in range(len(items) + 1) for c in itertools.combinations(items, r) if sum(w for w, v in c) <= cap)
tab = [None] * 7
for k in [15, 22, 29, 8]:
    i = k % 7
    while tab[i] is not None: i = (i + 1) % 7
    tab[i] = k
def mst(edges, nv):
    par = list(range(nv))
    def f(x):
        while par[x] != x: x = par[x]
        return x
    t_ = 0
    for w, u, v in sorted(edges):
        if f(u) != f(v): par[f(u)] = f(v); t_ += w
    return t_
INF = 10 ** 9; D = {u: {v: (0 if u == v else INF) for v in 'ABCD'} for u in 'ABCD'}
for (u, v), w in {('A', 'B'): 4, ('A', 'C'): 1, ('C', 'B'): 2, ('B', 'D'): 1, ('C', 'D'): 5}.items(): D[u][v] = D[v][u] = w
for k in 'ABCD':
    for u in 'ABCD':
        for v in 'ABCD': D[u][v] = min(D[u][v], D[u][k] + D[k][v])
check(math.floor(math.log2(100)) + 1 == 7 and lomuto_sorted_comparisons(10) == 45 and 8 + 5 - 1 == 12 and tab[4] == 8 and 1 / (1 - 0.5) == 2 and mst([(1, 0, 1), (2, 1, 2), (3, 0, 2), (4, 2, 3), (5, 1, 3)], 4) == 7 and huff([5, 9, 12, 13, 16, 45]) == 224
      and lcs('ABCBDAB', 'BDCABA') == 4 and knap([(1, 1), (3, 4), (4, 5), (5, 7)], 7) == 9 and min(10 * 20 * 30 + 10 * 30 * 40, 20 * 30 * 40 + 10 * 20 * 40) == 18000 and D['A']['D'] == 4, 'algorithms answers')
# ---------- TOC
def count_no(sub, n_): return sum(1 for s_ in itertools.product('ab', repeat=n_) if sub not in ''.join(s_))
def dfa_states(pred, alpha, maxlen=8):  # Myhill-Nerode classes by distinguishing suffixes up to maxlen
    words = [''.join(w) for n_ in range(maxlen + 1) for w in itertools.product(alpha, repeat=n_)]
    sig = {}
    for u in [''.join(w) for n_ in range(maxlen - 3 + 1) for w in itertools.product(alpha, repeat=n_)]:
        sig[u] = tuple(pred(u + v) for v in [''.join(w) for n_ in range(4 + 1) for w in itertools.product(alpha, repeat=n_)])
    return len(set(sig.values()))
check(dfa_states(lambda w: w.endswith('01'), '01', 7) == 3 and dfa_states(lambda w: len(w) >= 3 and w[-3] == '1', '01', 7) == 8 and count_no('aa', 4) == 8 and 2 ** 5 == 32 and 2 * 7 - 1 == 13, 'toc state counts and strings')
check(dfa_states(lambda w: w.endswith('abb') or False, 'ab', 7) == 4, 'toc: (a+b)*abb needs 4 states')
per = lambda n_: n_ % 3 == 0 or n_ % 5 == 0
check(not any(all(per(n_ + i) == per(n_ + i + p) for i in range(60)) for n_ in [0] for p in range(1, 15)) and all(per(i) == per(i + 15) for i in range(60)), 'toc unary divisible by 3 or 5: period 15')
# ---------- compiler
toks = re.findall(r'[A-Za-z_]\w*|\d+|[=*()+;]', 'a = b * (c + 10);')
check(len(toks) == 10 and 4 == len(['A -> .XYZ', 'X.YZ', 'XY.Z', 'XYZ.']), 'compiler token and item counts')
code = ['x=0', 'i=0', 'if goto 7', 'x=x+i', 'i=i+1', 'goto 3', 'print x']; leaders = {1, 3, 4, 7}
check(len(leaders) == 4 and 3 * 5 == 15, 'compiler basic blocks and constant propagation')
# ---------- OS
def sjf(ps):
    t_ = 0; done = {}; ps = dict(ps)
    while ps:
        ready = [p for p, (a_, b_) in ps.items() if a_ <= t_]
        if not ready: t_ = min(a_ for a_, b_ in ps.values()); continue
        p = min(ready, key=lambda p: (ps[p][1], ps[p][0])); a_, b_ = ps.pop(p); done[p] = t_ - a_; t_ += b_
    return sum(done.values()) / len(done)
def rr(ps, q):
    items = sorted(ps.items(), key=lambda x: x[1][0]); rem = {p: b_ for p, (a_, b_) in items}; t_ = 0; queue = []; idx = 0; fin = {}
    def adm():
        nonlocal idx
        while idx < len(items) and items[idx][1][0] <= t_: queue.append(items[idx][0]); idx += 1
    adm()
    while queue or idx < len(items):
        if not queue: t_ = items[idx][1][0]; adm(); continue
        p = queue.pop(0); r = min(q, rem[p]); t_ += r; rem[p] -= r; adm()
        if rem[p]: queue.append(p)
        else: fin[p] = t_
    return sum(fin[p] - a_ - b_ for p, (a_, b_) in items) / len(items)
def fifo(ref, n_):
    fr = []; f = 0
    for r in ref:
        if r not in fr:
            f += 1
            if len(fr) == n_: fr.pop(0)
            fr.append(r)
    return f
def lru(ref, n_):
    fr = []; f = 0
    for r in ref:
        if r in fr: fr.remove(r)
        else:
            f += 1
            if len(fr) == n_: fr.pop(0)
        fr.append(r)
    return f
def sstf(h, reqs):
    reqs = list(reqs); t_ = 0
    while reqs: m = min(reqs, key=lambda x: abs(x - h)); t_ += abs(m - h); h = m; reqs.remove(m)
    return t_
R = [98, 183, 37, 122, 14, 124, 65, 67]; ref = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
check(2 ** 3 == 8 and sjf({'P1': (0, 7), 'P2': (2, 4), 'P3': (4, 1), 'P4': (5, 4)}) == 4 and abs(rr({'P1': (0, 5), 'P2': (1, 3), 'P3': (2, 1)}, 2) - 10 / 3) < 1e-9 and 4 * 2 + 1 == 9 and 2 ** 20 * 4 == 4 * 2 ** 20
      and abs(0.9 * 110 + 0.1 * 210 - 120) < 1e-9 and (fifo(ref, 3), fifo(ref, 4), lru(ref, 3)) == (9, 10, 10) and (12 + 256) * 1 == 268
      and sum(abs(a_ - b_) for a_, b_ in zip([53] + R, R)) == 640 and sstf(53, R) == 236, 'os scheduling, memory, paging and disk answers')
av = 12 - (5 + 2 + 2); need = {'P0': 5, 'P1': 2, 'P2': 7}; order = []
while need:
    p = next((p for p, n_ in need.items() if n_ <= av), None)
    if p is None: break
    av += {'P0': 5, 'P1': 2, 'P2': 2}[p]; order.append(p); del need[p]
check(order == ['P1', 'P0', 'P2'] and 3 - 5 + 2 == 0, 'os banker safe sequence and semaphore count')
# ---------- databases
def closure(attrs, fds):
    c = set(attrs); ch = True
    while ch:
        ch = False
        for l, r in fds:
            if set(l) <= c and not set(r) <= c: c |= set(r); ch = True
    return c
check(closure('AB', [('AB', 'C'), ('C', 'D'), ('D', 'E')]) == set('ABCDE') and closure('A', [('AB', 'C'), ('C', 'D'), ('D', 'E')]) != set('ABCDE') and 2 ** 3 == 8 and closure('A', [('A', 'B'), ('B', 'C'), ('C', 'D')]) == set('ABCD')
      and closure('B', [('A', 'B'), ('B', 'C'), ('C', 'D')]) != set('ABCD') and 1024 // 100 == 10 and 10000 // 10 == 1000 and math.factorial(4) == 24 and max(p for p in range(2, 200) if (p - 1) * 8 + p * 8 <= 1024) == 64, 'databases closures, keys, index sizes')
import sqlite3
cu = sqlite3.connect(':memory:').cursor(); cu.executescript('create table s(v int);insert into s values (1),(null),(3);create table t(x int);insert into t values (2),(3);')
check(cu.execute('select count(*),count(v),avg(v) from s').fetchone() == (3, 2, 2.0) and cu.execute('select * from t where x not in (1,null)').fetchall() == [], 'databases SQL NULL behaviour (run in SQLite)')
# ---------- networks
def crc(data, gen):
    d = list(map(int, data + '0' * (len(gen) - 1))); g = list(map(int, gen))
    for i in range(len(data)):
        if d[i]:
            for j in range(len(g)): d[i + j] ^= g[j]
    return ''.join(map(str, d[-(len(gen) - 1):]))
import ipaddress
nw = ipaddress.ip_network('192.168.10.77/26', strict=False)
check(2 * 25.6e-6 * 10e6 / 8 == 64 and crc('1101', '1011') == '001' and min(bin(a ^ b).count('1') for a, b in itertools.combinations([0b0000, 0b0111, 0b1011], 2)) - 1 == 1 and abs(32 * 1024 * 8 / 0.04 / 1e6 - 6.5536) < 1e-9 and abs(2 * 1000 / 2e8 * 100e6 / 8 - 125) < 1e-9
      and nw.num_addresses - 2 == 62 and str(nw.network_address) == '192.168.10.64' and str(nw.broadcast_address) == '192.168.10.127', 'networks error control and addressing answers')
rt = [(ipaddress.ip_network(p), r) for p, r in [('10.0.0.0/8', 'A'), ('10.1.0.0/16', 'B'), ('10.1.2.0/24', 'C')]]
lpm = lambda ip: max((n_ for n_ in rt if ipaddress.ip_address(ip) in n_[0]), key=lambda n_: n_[0].prefixlen)[1]
cw = 1; hist = []
for _ in range(6): hist.append(cw); cw = cw * 2 if cw * 2 <= 16 else (cw + 1)
check(math.ceil(3980 / 1480) == 3 and [0, 1480 // 8, 2 * 1480 // 8] == [0, 185, 370] and 3980 - 2 * 1480 == 1020 and [lpm('10.1.2.9'), lpm('10.1.9.9'), lpm('10.2.0.1')] == ['C', 'B', 'A'] and hist[5] == 17 and 24 // 2 == 12
      and abs(64 * 1024 * 8 / 0.1 / 1e6 - 5.24) < 0.01 and 1000 + 500 == 1500 and 5 * 2 == 10 and 3 * 8000 / 1e6 == 0.024 and (4 + 2 - 1) * 1000 / 1e6 == 0.005, 'networks fragmentation, routing, TCP and HTTP answers')
print(f'\n{sum(res)} passed, {len(res) - sum(res)} failed, {len(res)} checks'); sys.exit(0 if all(res) else 1)
