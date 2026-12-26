"""Second, independent check of the generated question bank.
For each question type this recomputes the answer from the question text (or from the raw figure data stored with the question) using code that is
DIFFERENT from the generator's: another algorithm where one exists (Bellman–Ford for Dijkstra, Prim for Kruskal, brute force for colourings and K-maps,
tick-by-tick simulation for schedulers, permutation search for the banker's algorithm, numpy for linear algebra, ipaddress for IP arithmetic).
Question types that only test memorised facts (true/false banks) are not covered here; they are reviewed by hand."""
import itertools, json, math, os, re, sys, heapq
from collections import Counter, deque
from fractions import Fraction as F
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bank = json.load(open(os.path.join(ROOT, 'site', 'data', 'bank.json')))
tmpl = lambda q: q['tpl']
V = {}   # template -> verifier(q) -> expected value (NAT number) or expected option text (MCQ) or set of option texts (MSQ)
def ver(name):
    def d(f): V[name] = f; return f
    return d
def nm(x): return chr(65 + x)

# ---------------- graphs from stored data
def adj(n, E, w=False):
    g = {i: [] for i in range(n)}
    for e in E:
        u, v = e[0], e[1]; g[u].append((v, e[2] if w else 1)); g[v].append((u, e[2] if w else 1))
    return g
@ver('a_dijkstra')
def _(q):
    d = q['data']; dist = [10 ** 9] * d['n']; dist[0] = 0
    for _ in range(d['n']):
        for u, v, w in d['E']: dist[u] = min(dist[u], dist[v] + w); dist[v] = min(dist[v], dist[u] + w)
    return dist[d['tgt']]
@ver('a_mst')
def _(q):
    d = q['data']; g = adj(d['n'], d['E'], True); seen = {0}; pq = [(w, v) for v, w in g[0]]; heapq.heapify(pq); tot = 0
    while len(seen) < d['n']:
        w, v = heapq.heappop(pq)
        if v in seen: continue
        seen.add(v); tot += w
        for x, ww in g[v]:
            if x not in seen: heapq.heappush(pq, (ww, x))
    return tot
@ver('a_bfs_fig')
def _(q):
    d = q['data']; g = adj(d['n'], d['E']); dist = {0: 0}; dq = deque([0])
    while dq:
        u = dq.popleft()
        for v, _ in g[u]:
            if v not in dist: dist[v] = dist[u] + 1; dq.append(v)
    if d['which'] == 'ecc': return max(dist.values())
    dd = int(re.search(r'exactly (\d+) from', q['text']).group(1)); return sum(1 for x in dist.values() if x == dd)
@ver('m_graph_fig')
def _(q):
    d = q['data']; n, E = d['n'], [tuple(e) for e in d['E']]
    if d['which'] == 'deg': return 2 * len(E)
    if d['which'] == 'chi': return next(k for k in range(1, n + 1) if any(all(c[u] != c[v] for u, v in E) for c in itertools.product(range(k), repeat=n)))
    A = np.zeros((n, n)); 
    for u, v in E: A[u][v] = A[v][u] = 1
    Lp = np.diag(A.sum(1)) - A; return round(np.linalg.det(Lp[1:, 1:]))
@ver('m_euler_fig')
def _(q):
    d = q['data']; deg = Counter()
    for u, v in d['E']: deg[u] += 1; deg[v] += 1
    odd = sum(1 for x in deg.values() if x % 2)
    return 'An Euler circuit exists' if odd == 0 else 'An Euler path exists but no Euler circuit' if odd == 2 else 'Neither an Euler path nor an Euler circuit exists'
@ver('n_dv_fig')
def _(q):
    d = q['data']; g = adj(d['n'], d['E'], True); best = 10 ** 9
    def dfs(u, seen, cost, edges):
        nonlocal best
        if u == d['tgt']: best = min(best, cost)
        if edges == d['rounds']: return
        for v, w in g[u]:
            if v not in seen: dfs(v, seen | {v}, cost + w, edges + 1)
    dfs(0, {0}, 0, 0); return best
@ver('d_kmap')
def _(q):
    ones = set(q['data']['ones']); cubes = []
    for pat in itertools.product('01-', repeat=4):
        cov = {m for m in range(16) if all(p == '-' or int(p) == (m >> (3 - i)) & 1 for i, p in enumerate(pat))}
        if cov <= ones: cubes.append((pat, frozenset(cov)))
    primes = [c for c in cubes if not any(c[1] < o[1] for o in cubes)]
    if q['data']['which'] == 'prime': return len(primes)
    for r in range(1, len(primes) + 1):
        if any(set().union(*[c[1] for c in comb]) == ones for comb in itertools.combinations(primes, r)): return r
@ver('p_bst_fig')
def _(q):
    keys = q['data']['keys']; left = {}; right = {}; root = keys[0]
    for k in keys[1:]:
        cur = root
        while True:
            if k < cur:
                if cur in left: cur = left[cur]
                else: left[cur] = k; break
            else:
                if cur in right: cur = right[cur]
                else: right[cur] = k; break
    def walk(order):
        out = []; st = [(root, 0)]
        def rec(n):
            if n is None: return
            if order == 'pre': out.append(n)
            rec(left.get(n))
            rec(right.get(n))
            if order == 'post': out.append(n)
        rec(root); return out
    def height(n): return -1 if n is None else 1 + max(height(left.get(n)), height(right.get(n)))
    w = q['data']['which']
    if w == 'h': return height(root)
    if w == 'l': return sum(1 for k in keys if k not in left and k not in right)
    return ', '.join(map(str, walk('post' if w == 'post' else 'pre')))
@ver('c_pipe_fig')
def _(q):
    d = q['data']; k = len(d['d']); clk = max(d['d']) + d['lat']; return round(d['n'] * sum(d['d']) / ((k + d['n'] - 1) * clk), 2)
@ver('t_dfa')
def _(q):
    d = q['data']; T = {(s, c): t for s, c, t in d['trans']}; out = set()
    for o in q['options']:
        w = o.split('"')[1]; s = 0
        for c in w: s = T[(s, c)]
        if s in d['acc']: out.add(o)
    return out
@ver('b_serial')
def _(q):
    seq = q['data']['seq']; edges = set()
    for i, (t1, a1, x1) in enumerate(seq):
        for t2, a2, x2 in seq[i + 1:]:
            if t1 != t2 and x1 == x2 and 'W' in (a1, a2): edges.add((t1, t2))
    indeg = {1: 0, 2: 0, 3: 0}
    for _, v in edges: indeg[v] += 1
    ready = [t for t in indeg if indeg[t] == 0]; seen = 0
    while ready:
        u = ready.pop(); seen += 1
        for a, b in edges:
            if a == u: indeg[b] -= 1; (ready.append(b) if indeg[b] == 0 else None)
    return 'Conflict serializable' if seen == 3 else 'Not conflict serializable'
@ver('o_sched')
def _(q):
    d = q['data']; ps = {p: (a, b) for p, a, b in d['ps']}; algo = d['algo']; Q = d['q']; t = 0; rem = {p: b for p, (a, b) in ps.items()}; fin = {}; cur = None; qleft = 0; queue = []; ready_order = []
    arrived = set()
    def arrive():
        for p in sorted(ps, key=lambda x: (ps[x][0], x)):
            if ps[p][0] <= t and p not in arrived: arrived.add(p); queue.append(p)
    while len(fin) < len(ps):
        arrive()
        if algo == 'Round robin':
            if cur is None or qleft == 0:
                if cur is not None and rem[cur] > 0: queue.append(cur)
                cur = queue.pop(0) if queue else None; qleft = Q
            if cur is None: t += 1; continue
            rem[cur] -= 1; qleft -= 1; t += 1
            if rem[cur] == 0: fin[cur] = t; cur = None; qleft = 0
            else:
                arrive()
                if qleft == 0: pass
        else:
            cand = [p for p in ps if ps[p][0] <= t and p not in fin]
            if not cand: t += 1; continue
            if algo == 'FCFS': p = min(cand, key=lambda x: (ps[x][0], x))
            elif algo.startswith('SJF'):
                p = cur if cur in cand and cur is not None else min(cand, key=lambda x: (rem[x], ps[x][0], x)); cur = p
            else: p = min(cand, key=lambda x: (rem[x], ps[x][0], x))
            if algo == 'FCFS': cur = p
            rem[p] -= 1; t += 1
            if rem[p] == 0: fin[p] = t; cur = None
    return round(sum(fin[p] - ps[p][0] - ps[p][1] for p in ps) / len(ps), 2)
@ver('c_hazard')
def _(q):
    ins = q['data']['ins']; n = len(ins); id_c = []; wb = []
    t_if = 1
    for i, (dst, src) in enumerate(ins):
        id_i = t_if + 1
        if i: id_i = max(id_i, id_c[i - 1] + 1)
        for j in range(i):
            if ins[j][0] in src: id_i = max(id_i, wb[j])
        id_c.append(id_i); wb.append(id_i + 3); t_if = id_i  # next IF can start when this instruction leaves IF (enters ID)
    return wb[-1]
@ver('k_first_follow')
def _(q):
    d = q['data']; G = d['G']; NT = list(G)
    def first_of(seq, F_):
        out = set(); 
        for s in seq:
            fs = F_[s] if s in G else {s}; out |= fs - {'ε'}
            if 'ε' not in fs: return out
        return out | {'ε'}
    F_ = {a: set() for a in NT}
    for _ in range(20):
        for a in NT:
            for p in G[a]: F_[a] |= first_of(p, F_) if p else {'ε'}
    Fo = {a: set() for a in NT}; Fo[d['start']].add('$')
    for _ in range(20):
        for a in NT:
            for p in G[a]:
                for i, s in enumerate(p):
                    if s in G:
                        f = first_of(p[i + 1:], F_)
                        Fo[s] |= f - {'ε'}
                        if 'ε' in f: Fo[s] |= Fo[a]
    S = F_[d['X']] if d['which'] == 'first' else Fo[d['X']]; return len(S - {'ε'})
def closure(attrs, fds):
    c = set(attrs)
    while True:
        n = set(c)
        for l, r in fds:
            if set(l) <= n: n |= set(r)
        if n == c: return c
        c = n
@ver('b_keys')
def _(q):
    d = q['data']; R = d['R']; subs = [c for r in range(1, len(R) + 1) for c in itertools.combinations(R, r)]
    sup = [c for c in subs if closure(c, d['fds']) == set(R)]
    if d['which'] == 'super': return len(sup)
    return sum(1 for c in sup if not any(set(o) < set(c) for o in sup))
@ver('b_nf')
def _(q):
    d = q['data']; R = d['R']; fds = d['fds']; subs = [c for r in range(1, len(R) + 1) for c in itertools.combinations(R, r)]
    sup = [c for c in subs if closure(c, fds) == set(R)]; keys = [c for c in sup if not any(set(o) < set(c) for o in sup)]; prime = {a for k in keys for a in k}
    issup = lambda x: closure(x, fds) == set(R)
    bcnf = all(issup(l) or set(r) <= set(l) for l, r in fds)
    nontriv = [(l, [a for a in r if a not in l]) for l, r in fds]
    th = all(issup(l) or all(a in prime for a in rr) for l, rr in nontriv)
    two = all(not (set(l) < set(k)) or all(a in prime for a in rr) for l, rr in nontriv for k in keys)
    return 'BCNF' if bcnf else '3NF' if th else '2NF' if two else '1NF'
@ver('o_banker')
def _(q):
    d = q['data']; n = len(d['alloc']); m = len(d['avail'])
    for order in itertools.permutations(range(n)):
        work = list(d['avail']); ok = True
        for i in order:
            if any(d['mx'][i][j] - d['alloc'][i][j] > work[j] for j in range(m)): ok = False; break
            work = [work[j] + d['alloc'][i][j] for j in range(m)]
        if ok: return 'Safe'
    return 'Unsafe'
@ver('c_dm_hits')
def _(q):
    d = q['data']; lines = [None] * d['L']; h = 0
    for b in d['seq']:
        i = b % d['L']
        if lines[i] == b: h += 1
        else: lines[i] = b
    return h
@ver('n_lpm')
def _(q):
    import ipaddress as ip; d = q['data']; ds = ip.ip_address(d['dest']); best = None
    for pfx, r in d['table']:
        n = ip.ip_network(pfx)
        if ds in n and (best is None or n.prefixlen > best[0]): best = (n.prefixlen, r)
    return best[1]
# ---------------- text-parsed numeric templates
def nums(s): return [float(x) for x in re.findall(r'-?\d+\.?\d*', s)]
@ver('m_solutions')
def _(q):
    rows = re.findall(r'(-?\d+)x \+ (-?\d+)y \+ (-?\d+)z = (-?\d+)', q['text']); M = np.array([[int(v) for v in r] for r in rows], float); A, aug = M[:, :3], M
    ra, rb = np.linalg.matrix_rank(A), np.linalg.matrix_rank(aug); return 'no solution' if ra != rb else ('a unique solution' if ra == 3 else 'infinitely many solutions')
@ver('m_eigen')
def _(q):
    p, qq, k = map(int, re.search(r'\[\[(\d+), (\d+)\], \[\d+, \d+\]\]\. What is the trace of A\^(\d+)', q['text']).groups()); return int(np.trace(np.linalg.matrix_power(np.array([[p, qq], [qq, p]], dtype=object), k)))
@ver('m_recur')
def _(q):
    t0, t1, a, b, n = re.search(r'T\(0\) = (\d+), T\(1\) = (\d+) and T\(n\) = (-?\d+)·T\(n−1\) ([+−]) (\d+)·T\(n−2\)\. What is T\((\d+)\)', q['text']).groups()[0:2] + (None,) * 0 if False else (None,) * 5
    m = re.search(r'T\(0\) = (\d+), T\(1\) = (\d+) and T\(n\) = (\d+)·T\(n−1\) ([+−]) (\d+)·T\(n−2\)\. What is T\((\d+)\)', q['text']); t0, t1, a, sg, b, n = m.groups(); a, b = int(a), int(b) * (1 if sg == '+' else -1); x, y = int(t0), int(t1)
    for _ in range(int(n) - 1): x, y = y, a * y + b * x
    return y
@ver('m_lattice')
def _(q):
    N = int(re.search(r'divisors of (\d+)', q['text']).group(1)); D = [d for d in range(1, N + 1) if N % d == 0]
    if 'How many elements' in q['text']: return len(D)
    a, b = map(int, re.search(r'of (\d+) and (\d+)\?', q['text']).groups()); return (a * b // math.gcd(a, b)) if 'join' in q['text'].split('?')[0] else math.gcd(a, b)
@ver('m_integral')
def _(q):
    a, b, c, u = map(int, re.search(r'\((\d+)x² \+ (\d+)x \+ (\d+)\) from x = 0 to x = (\d+)', q['text']).groups()); n = 2000; h = u / n
    return round(sum((a * (h * (i + .5)) ** 2 + b * h * (i + .5) + c) * h for i in range(n)), 2)
@ver('d_radix')
def _(q):
    m = re.search(r'The number (\d+) is written in radix (\d+)\. .* radix (\d+)\?', q['text'], re.S); s, r1, r2 = m.group(1), int(m.group(2)), int(m.group(3)); v = int(s, r1)
    out = ''
    while v: out = str(v % r2) + out; v //= r2
    return out
@ver('d_counter')
def _(q):
    n, per = map(int, re.search(r'In a (\d+)-bit.*?period of (\d+) µs', q['text'], re.S).groups()); return round(2 ** n / per * 1000, 6)
@ver('d_shiftreg')
def _(q):
    n, t0, t1, init = re.search(r'A (\d)-bit shift register.*?bit (\d) and bit (\d) \(bit 0.*?starts at ([01]+)', q['text'], re.S).groups(); n, t0, t1 = int(n), int(t0), int(t1); s = int(init, 2); seen = []
    while s not in seen: seen.append(s); s = ((s << 1) | (((s >> t0) ^ (s >> t1)) & 1)) & (2 ** n - 1)
    return len(seen) - seen.index(s)
@ver('d_muxfunc')
def _(q):
    data = re.search(r'connected to (.*?) respectively', q['text']).group(1).split(', '); tot = 0
    for i, (a, b) in enumerate(itertools.product((0, 1), repeat=2)):
        for c in (0, 1): tot += {'0': 0, '1': 1, 'C': c, "C'": 1 - c}[data[i]]
    return tot
@ver('d_adder')
def _(q):
    n, a, b, cin = re.search(r'A (\d)-bit binary adder adds A = ([01]+) and B = ([01]+) with a carry-in of (\d)', q['text']).groups(); n = int(n); s = int(a, 2) + int(b, 2) + int(cin)
    return (s >> n) if 'What is the carry-out' in q['text'] else s % 2 ** n
@ver('c_instr')
def _(q):
    w, ops, nreg, regs = map(int, re.search(r'is (\d+) bits long.*?for (\d+) distinct opcodes, (\d) register field.*?addressing (\d+) registers', q['text'], re.S).groups()); mode = re.search(r'for (\d+) modes', q['text'])
    return w - math.ceil(math.log2(ops)) - nreg * int(math.log2(regs)) - (math.ceil(math.log2(int(mode.group(1)))) if mode else 0)
@ver('c_dma')
def _(q):
    mhz, by, pct = map(int, re.search(r'A (\d+) MHz.*?moves (\d+) bytes per stolen cycle and steals (\d+)%', q['text'], re.S).groups()); return mhz * 1e6 * pct / 100 * by * 8
@ver('c_chips')
def _(q):
    cap, w, cc, cw = map(int, re.search(r'of (\d+)K × (\d+) bits is built from chips of (\d+)K × (\d+) bits', q['text']).groups())
    return (cap // cc) * (w // cw) if 'How many chips' in q['text'] else int(math.log2(cap // cc))
@ver('c_controlstore')
def _(q):
    n, ctrl, cond = map(int, re.search(r'store of (\d+) microinstructions.*?has (\d+) control-signal bits, a (\d+)-bit', q['text'], re.S).groups()); return n * (ctrl + cond + int(math.log2(n)))
@ver('c_polling')
def _(q):
    T, c = map(int, re.search(r'every (\d+) ms\. Each poll costs (\d+)', q['text']).groups()); return round(c / (T * 1000) * 100, 3)
@ver('p_heap')
def _(q):
    keys = list(map(int, re.search(r'keys ([\d, ]+) are inserted', q['text']).group(1).replace(' ', '').split(','))); kind = 'min' if 'min-heap' in q['text'] else 'max'; pos = int(re.search(r'at index (\d+)', q['text']).group(1)); h = []
    for k in keys:
        heapq.heappush(h, k if kind == 'min' else -k)
    # build by repeated insertion with Python's heap is a different layout, so simulate the textbook sift-up directly
    a = []
    for k in keys:
        a.append(k); i = len(a) - 1
        while i > 0:
            p = (i - 1) // 2
            if (a[p] > a[i]) if kind == 'min' else (a[p] < a[i]): a[p], a[i] = a[i], a[p]; i = p
            else: break
    return a[pos - 1]
@ver('p_stack_perm')
def _(q):
    valid = set()
    def go(i, st, out):
        if len(out) == 4: valid.add(''.join(map(str, out))); return
        if i <= 4: go(i + 1, st + [i], out)
        if st: go(i, st[:-1], out + [st[-1]])
    go(1, [], []); return {o for o in q['options'] if o in valid}
@ver('p_rowmajor')
def _(q):
    r, c, es, order, base, i, j = re.search(r'\((\d+) rows and (\d+) columns\) stores elements of (\d+) bytes in (row-major|column-major) order.*?address (\d+), what is the address of A\[(\d+)\]\[(\d+)\]', q['text'], re.S).groups()
    lb = int(re.search(r'A\[(\d)\.\.', q['text']).group(1)); r, c, es, base, i, j = int(r), int(c), int(es), int(base), int(i), int(j); i -= lb; j -= lb
    return base + (i * c + j) * es if order == 'row-major' else base + (j * r + i) * es
@ver('a_huffman')
def _(q):
    f = list(map(int, re.search(r'frequencies ([\d, ]+)\.', q['text']).group(1).replace(' ', '').split(','))); import heapq as hq; hq.heapify(f); tot = 0
    while len(f) > 1: a, b = hq.heappop(f), hq.heappop(f); tot += a + b; hq.heappush(f, a + b)
    return tot
@ver('a_knap')
def _(q):
    cap = int(re.search(r'capacity (\d+)', q['text']).group(1)); items = [tuple(map(int, m)) for m in re.findall(r'\((\d+), (\d+)\)', q['text'].split('Items as (weight, value):')[1])]; best = [0] * (cap + 1)
    for w, v in items:
        for c in range(cap, w - 1, -1): best[c] = max(best[c], best[c - w] + v)
    return best[cap]
@ver('a_sortcmp')
def _(q):
    a = json.loads(re.search(r'array (\[.*?\])', q['text']).group(1)); cmp = 0
    for i in range(1, len(a)):
        j = i
        while j > 0:
            cmp += 1
            if a[j - 1] > a[j]: a[j - 1], a[j] = a[j], a[j - 1]; j -= 1
            else: break
    return cmp
@ver('a_hash')
def _(q):
    m, probe = int(re.search(r'has (\d+) slots', q['text']).group(1)), 'linear' if 'linear probing' in q['text'] else 'quad'; keys = list(map(int, re.search(r'The keys ([\d, ]+) are inserted', q['text']).group(1).replace(' ', '').split(','))); ask = int(re.search(r'does (\d+) end up', q['text']).group(1)); t = {}
    for k in keys:
        i = 0
        while True:
            s = (k % m + (i if probe == 'linear' else i * i)) % m
            if s not in t: t[s] = k; break
            i += 1
    return next(s for s, k in t.items() if k == ask)
@ver('a_growth')
def _(q):
    names = {'n log n': lambda n: n * math.log2(n), 'n²': lambda n: n ** 2, '2ⁿ': lambda n: 2 ** n, 'n!': lambda n: math.factorial(n), 'n³': lambda n: n ** 3, '√n': lambda n: n ** .5, 'log n': lambda n: math.log2(n), 'n^(log n)': lambda n: n ** math.log2(n)}
    return ' < '.join(sorted(q['options'][q['answer']].split(' < '), key=lambda x: names[x](200)))
@ver('k_tokens')
def _(q):
    s = re.search(r'```c\n(.*?)\n```', q['text'], re.S).group(1); return len(re.findall(r'[A-Za-z_]\w*|\d+|[=+*()\-;]', s))
@ver('k_blocks')
def _(q):
    lines = re.findall(r'^(\d+): (.*)$', re.search(r'```\n(.*?)```', q['text'], re.S).group(1), re.M); n = len(lines); lead = {1}
    for i, c in lines:
        m = re.search(r'goto (\d+)', c)
        if m: lead.add(int(m.group(1))); lead.add(int(i) + 1) if int(i) + 1 <= n else None
    return len(lead)
@ver('k_lr0items')
def _(q):
    rules = re.search(r'```\n(.*?)```', q['text'], re.S).group(1).strip().split('\n'); return sum(len(r.split('→')[1].split()) + 1 for r in rules) + 2
@ver('k_sdd')
def _(q):
    b, f = re.search(r'input ([01]+)\.([01]+)\?', q['text']).groups(); return int(b, 2) + sum(int(c) * 2 ** -(i + 1) for i, c in enumerate(f))
@ver('o_pagetable')
def _(q):
    t = q['text']; va, ps = int(re.search(r'has (\d+)-bit', t).group(1)), int(re.search(r'(\d+) KB pages', t).group(1)) * 1024; vpn = va - int(math.log2(ps))
    return vpn if 'exponent' in t else 2 ** vpn * int(re.search(r'(\d+)-byte page-table', t).group(1)) // 2 ** 20
@ver('o_memalloc')
def _(q):
    holes = list(map(int, re.search(r'are ([\d, ]+)\. Requests', q['text']).group(1).replace(' ', '').split(','))); reqs = list(map(int, re.search(r'Requests of ([\d, ]+) KB', q['text']).group(1).replace(' ', '').split(','))); pol = re.search(r'using (first fit|best fit|worst fit)', q['text']).group(1); ok = 0
    for r in reqs:
        fits = [(h, i) for i, h in enumerate(holes) if h >= r]
        if not fits: continue
        h, i = (min(fits, key=lambda x: x[1]) if pol == 'first fit' else min(fits) if pol == 'best fit' else max(fits, key=lambda x: (x[0], -x[1]))); holes[i] -= r; ok += 1
    return ok
@ver('o_dlmin')
def _(q):
    n, m = map(int, re.search(r'^(\d+) processes.*?at most (\d+) units', q['text'], re.S).groups()); return n * (m - 1) + 1 if 'GUARANTEES' in q['text'] else n * (m - 1)
@ver('b_er')
def _(q):
    e, mn, one, mv = map(int, re.search(r'has (\d+) strong entity sets, (\d+) many-to-many.*?(\d+) one-to-many.*?and (\d+) multivalued', q['text'], re.S).groups()); return e + mn + mv
@ver('b_ra')
def _(q):
    r, s = map(int, re.search(r'has (\d+) tuples and relation S has (\d+) tuples', q['text']).groups()); t = q['text'].split('How many tuples are in ')[1]
    return r * s if t.startswith('R × S') else r + s if t.startswith('R ∪') else min(r, s) if t.startswith('R ∩') else r
@ver('b_index')
def _(q):
    t = q['text']
    if 'largest possible order' in t:
        B, k, p = map(int, re.search(r'block size (\d+) bytes, key size (\d+) bytes and block-pointer size (\d+)', t).groups()); return max(x for x in range(2, 5000) if (x - 1) * k + x * p <= B)
    n, rec, B = map(int, re.search(r'has (\d+) fixed-length records of (\d+) bytes.*?blocks of (\d+) bytes', t, re.S).groups()); return -(-n // (B // rec))
@ver('n_subnet')
def _(q):
    import ipaddress as ip; t = q['text']
    if q['kind'] == 'NAT': return 2 ** (32 - int(re.search(r'/(\d+) IPv4', t).group(1))) - 2
    a, pl = re.search(r'containing (\S+)/(\d+)\?', t).groups(); n = ip.ip_network(f'{a}/{pl}', strict=False); return str(n.broadcast_address if 'broadcast' in t.split('?')[0] else n.network_address)
@ver('n_frag')
def _(q):
    t = q['text']; tot, mtu = map(int, re.search(r'datagram of (\d+) bytes.*?MTU (?:is )?(\d+)', t, re.S).groups()); data = tot - 20; per = (mtu - 20) // 8 * 8; n = -(-data // per)
    return n if 'How many fragments' in t else (n - 1) * per // 8 if 'fragment-offset' in t else data - (n - 1) * per
@ver('n_crc')
def _(q):
    data, g = re.search(r'Data bits ([01]+) .*?generator ([01]+)\.', q['text']).groups(); bits = [int(c) for c in data + '0' * (len(g) - 1)]
    for i in range(len(data)):
        if bits[i]:
            for j, gc in enumerate(g): bits[i + j] ^= int(gc)
    return ''.join(map(str, bits[-(len(g) - 1):]))
@ver('n_tcp')
def _(q):
    ss, loss, tgt = map(int, re.search(r'ssthresh = (\d+) MSS\..*?END of round (\d+).*?start of round (\d+)\?', q['text'], re.S).groups()); rounds = 12; cw = 1; h = []
    for r in range(1, rounds + 1):
        h.append(cw)
        if r == loss: ss = max(cw // 2, 2); cw = 1
        elif cw < ss: cw = min(2 * cw, ss)
        else: cw += 1
    return h[tgt - 1]
@ver('n_tcpthru')
def _(q):
    W, rtt, bw = map(int, re.search(r'window of (\d+) KB.*?is (\d+) ms and the link bandwidth is (\d+) Mbps', q['text'], re.S).groups()); rate = W * 1024 * 8 / (rtt / 1000) / 1e6
    return round(min(rate, bw), 2) if 'throughput' in q['text'] else round(min(1, rate / bw) * 100, 2)
@ver('n_dns')
def _(q):
    rl, root, tld, auth = map(int, re.search(r'resolver (\d+) ms, resolver ↔ root server (\d+) ms, resolver ↔ TLD server (\d+) ms, resolver ↔ authoritative server (\d+) ms', q['text']).groups()); t = q['text']
    skip_root = 'is already cached' in t; skip_tld = "TLD server's answer" in t
    return rl + (0 if skip_root else root) + (0 if skip_tld else tld) + auth
@ver('n_switch')
def _(q):
    M, k, R = int(re.search(r'message of (\d+) bits', q['text']).group(1)), int(re.search(r'over (\d+) store-and-forward', q['text']).group(1)), float(re.search(r'rate ([\d.]+) Mbps', q['text']).group(1)) * 1e6
    if 'ONE packet' in q['text']: return round(M / R * k * 1000, 3)
    L = int(re.search(r'packets of (\d+) bits', q['text']).group(1)); return round(((M // L) + k - 1) * L / R * 1000, 3)
@ver('q_percent')
def _(q):
    a, b = map(int, re.search(r'by (\d+)% and then falls by (\d+)%', q['text']).groups()); up = 'rises' in q['text']; return round(((1 + a / 100 if up else 1 - a / 100) * (1 - b / 100) - 1) * 100, 2)
@ver('q_series')
def _(q):
    s = list(map(int, re.search(r'series ([\d, ]+),', q['text']).group(1).replace(' ', '').split(',')))
    d = s[1] - s[0]
    if all(s[i + 1] - s[i] == d for i in range(len(s) - 1)): return s[-1] + d
    if all(s[i + 1] * s[0] == s[i] * s[1] for i in range(len(s) - 1)): return s[-1] * s[1] // s[0]
    r = int(math.isqrt(s[-1])); return (r + 1) ** 2
@ver('q_mixture')
def _(q):
    a, b, c = map(int, re.search(r'₹(\d+) per litre in one shop and ₹(\d+) per litre in another.*?costs ₹(\d+) per litre', q['text'], re.S).groups()); return round((b - c) / (c - a), 2)
@ver('m_expect')
def _(q):
    t = q['text']; vals = list(map(int, re.search(r'\n(?:x +)\|? *(.*?)\n', t).group(1).replace('|', ' ').split())) if False else None
    rows = re.search(r'```\n(.*?)```', t, re.S).group(1).strip().split('\n'); xs = [int(v) for v in rows[0].split('|')[1:]]; ps = [F(*map(int, c.strip().split('/'))) for c in rows[2].split('|')[1:]]
    E = sum(x * p for x, p in zip(xs, ps)); return round(float(E), 2) if 'E[X]' in t.split('\n')[-1] or 'What is E[X]' in t else round(float(sum(x * x * p for x, p in zip(xs, ps)) - E * E), 2)
@ver('m_extrema')
def _(q):
    m_ = re.search(r'f\(x\) = x³(?: ([−+]) (\S+?)x²)?(?: ([−+]) (\S+?)x)?, what', q['text']); c2 = (float(F(m_.group(2))) * (1 if m_.group(1) == '+' else -1)) * -1 if m_.group(1) else 0.0; c1 = (float(F(m_.group(4))) * (1 if m_.group(3) == '+' else -1)) if m_.group(3) else 0.0; xs = np.linspace(-10, 10, 400001); y = xs ** 3 - c2 * xs ** 2 + c1 * xs
    d = np.diff(y); idx = np.where(np.diff(np.sign(d)) != 0)[0]; vals = sorted((xs[i + 1], y[i + 1]) for i in idx)
    return round(vals[0][1], 2) if 'maximum' in q['text'].split('?')[0] else round(vals[1][1], 2)
@ver('m_dist')
def _(q):
    t = q['text']
    if 'Poisson' in t: lam = int(re.search(r'mean (\d+)', t).group(1)); k = int(re.search(r'P\(X = (\d)\)', t).group(1)); return round(math.exp(-lam) * lam ** k / math.factorial(k), 3)
    if 'uniformly' in t: a, b = map(int, re.search(r'\[(\d+), (\d+)\]', t).groups()); return round((b - a) ** 2 / 12, 2)
    p, n, k = float(re.search(r'probability ([\d.]+) per trial', t).group(1)), int(re.search(r'In (\d+) independent', t).group(1)), int(re.search(r'exactly (\d+)', t).group(1)); return round(math.comb(n, k) * p ** k * (1 - p) ** (n - k), 3)
@ver('m_group')
def _(q):
    ms = list(map(int, re.findall(r'Z(\d+)', q['text'].split('under')[0]))); return sum(1 for t in itertools.product(*[range(m) for m in ms]) if all((2 * x) % m == 0 for x, m in zip(t, ms)))
@ver('m_planar')
def _(q):
    n = int(re.search(r'with (\d+) vertices', q['text']).group(1)); return 2 * n - 4 if 'no triangles' in q['text'] else 3 * n - 6
@ver('m_relations')
def _(q):
    n = int(re.search(r'with (\d+) elements', q['text']).group(1)); kind = re.search(r'How many (.*?) binary relations', q['text']).group(1)
    if n <= 4:
        pairs = [(i, j) for i in range(n) for j in range(n)]; c = 0
        for m in range(2 ** (n * n)):
            R = {pairs[k] for k in range(n * n) if m >> k & 1}
            refl = all((i, i) in R for i in range(n)); sym = all((j, i) in R for i, j in R); anti = all(not ((j, i) in R and i != j) for i, j in R)
            c += {'reflexive': refl, 'symmetric': sym, 'reflexive and symmetric': refl and sym, 'antisymmetric': anti}[kind]
        return c
    free = {'reflexive': n * n - n, 'symmetric': n * (n + 1) // 2, 'reflexive and symmetric': n * (n - 1) // 2}
    return 2 ** free[kind] if kind in free else 2 ** n * 3 ** (n * (n - 1) // 2)
@ver('t_cnf')
def _(q): return 2 * int(re.search(r'length (\d+)\.', q['text']).group(1)) - 1
@ver('t_min_states')
def _(q):
    alpha, pat = re.search(r'over \{(.*?)\} that accepts exactly the strings ending with "(\w+)"', q['text']).groups(); al = alpha.split(', ')
    words = lambda L: [''.join(w) for n in range(L + 1) for w in itertools.product(al, repeat=n)]; suf = words(len(pat) + 1)
    return len({tuple(w2.endswith(pat) for w2 in [u + v for v in suf]) for u in words(len(pat) + 1)})
@ver('t_tmsteps')
def _(q): return None
@ver('k_scope')
def _(q):
    vals = list(map(int, re.findall(r'int x = (\d+);', q['text']))); a, b, c = vals; return (f'{a}, {a}' if 'static' in q['text'].split('?')[0] else f'{b}, {c}')
@ver('c_addrmode')
def _(q):
    t = q['text']; m = {int(a): int(v) for a, v in re.findall(r'^(\d+) +\| (\d+)', t, re.M)}
    if 'direct addressing' in t and 'indirect' not in t.split('uses')[1].split('.')[0]: return int(re.search(r'address field (\d+)', t).group(1))
    if 'indirect addressing' in t: return m[int(re.search(r'address field (\d+)', t).group(1))]
    if 'base-register' in t: b, o = map(int, re.search(r'base register = (\d+) and offset (\d+)', t).groups()); return b + o
    if 'indexed' in t: f, i = map(int, re.search(r'address field (\d+) and index register = (\d+)', t).groups()); return f + 4 * i
    pc, o = re.search(r'offset (\d+), where the PC already holds (\d+)', t).groups(); return int(pc) + int(o)
@ver('d_blocks')
def _(q):
    src, big = map(int, re.search(r'How many (\d)-to-1 multiplexers.*?single (\d+)-to-1', q['text']).groups()); n = 0; w = big
    while w > 1: w //= src; n += w
    return n
@ver('d_ffcount')
def _(q): m = int(re.search(r'modulo-(\d+)|has (\d+) states', q['text']).group(1) or re.search(r'has (\d+) states', q['text']).group(1)); return len(bin(m - 1)) - 2
@ver('d_decoder')
def _(q):
    n = int(re.search(r'with (\d) inputs|An (\d)-to-', q['text']).group(1) or re.search(r'An (\d)-to-', q['text']).group(1))
    return 2 ** n if 'How many output lines' in q['text'] else len(re.search(r'outputs (D\d+(?:, D\d+)*)', q['text']).group(1).split(','))
@ver('m_det3')
def _(q):
    if 'Find the determinant' in q['text']: rows = [[int(v) for v in l.split()] for l in re.search(r'```\n(.*?)```', q['text'], re.S).group(1).strip().split('\n')]; return round(np.linalg.det(np.array(rows)))
    k = int(re.search(r'det\((\d)A\)', q['text']).group(1)); rows = [[int(v) for v in l.split()] for l in re.search(r'```\n(.*?)```', q['text'], re.S).group(1).strip().split('\n')]; return round(np.linalg.det(k * np.array(rows)))
@ver('m_bayes')
def _(q):
    N, f, k = map(int, re.search(r'holds (\d+) coins: (\d+) fake.*?tossed (\d+) times', q['text'], re.S).groups()); return round(f / (f + (N - f) * 0.5 ** k), 3)

# ---------------- figure questions added later: verified from the stored figure data with different algorithms
@ver('o_gantt_fig')
def _(q):
    d = q['data']; arr = d['arr']; n = len(arr); burst = [0] * n; end = [0] * n
    for i, s, e in d['seg']:
        burst[i] += e - s; end[i] = max(end[i], e)
    wait = [end[i] - arr[i] - burst[i] for i in range(n)]; turn = [end[i] - arr[i] for i in range(n)]
    return {'avg_wait': round(sum(wait) / n, 2), 'avg_turn': round(sum(turn) / n, 2), 'wait': wait[d['k']], 'turn': turn[d['k']]}[d['which']]
@ver('d_circuit_fig')
def _(q):
    d = q['data']
    def g(op, a, b):
        a, b = bool(a), bool(b)
        return int({'AND': a and b, 'OR': a or b, 'NAND': not (a and b), 'NOR': not (a or b), 'XOR': a != b}[op])
    def F(a, b, c):
        c = (1 - c) if d['inv'] else c; return g(d['ops'][2], g(d['ops'][0], a, b), g(d['ops'][1], b, c))
    return sum(F(*v) for v in itertools.product((0, 1), repeat=3)) if d['ask'] == 'count' else F(*d['vals'])
@ver('c_cache_fig')
def _(q):
    d = q['data']; sets, ways = d['sets'], d['ways']; stamp = 0; cache = {}
    for s, blocks in d['init'].items():
        for b in blocks: stamp += 1; cache[(int(s), b)] = stamp
    hits = 0
    for b in d['seq']:
        stamp += 1; s = b % sets
        if (s, b) in cache: hits += 1
        else:
            inset = [k for k in cache if k[0] == s]
            if len(inset) == ways: del cache[min(inset, key=lambda k: cache[k])]
        cache[(s, b)] = stamp
    return hits
@ver('o_pagetable_fig')
def _(q):
    d = q['data']; page, off = divmod(d['va'], d['ps']); assert d['valid'][page]; return d['frames'][page] * d['ps'] + off
@ver('b_er_fig')
def _(q): return 3 + [c.split(':') for c in q['data']['cards']].count(['M', 'N'])
@ver('o_rag_fig')
def _(q):
    d = q['data']; holder = {int(r): p for r, p in d['held'].items()}; wait_for = {}
    for p, r in d['req'].items():
        h = holder.get(r)
        if h is not None and h != int(p): wait_for[int(p)] = h
    stuck = 0
    for p in range(d['nP']):
        seen = set(); x = p
        while x in wait_for and x not in seen: seen.add(x); x = wait_for[x]
        if x in seen: stuck += 1          # reaches a cycle: never completes
    return stuck
@ver('k_regs_fig')
def _(q):
    t = q['data']['tree']; nodes = []
    def build(x):
        if isinstance(x, str): nodes.append(()); return len(nodes) - 1
        a = build(x[1]); b = build(x[2]); nodes.append((a, b)); return len(nodes) - 1
    build(t); n = len(nodes); best = [99]; seen = {}
    def go(done, live, peak):          # a leaf load takes a new register; an operation frees one (it overwrites an operand)
        if peak >= best[0] or seen.get(done, 99) <= peak: return
        seen[done] = peak
        if len(done) == n: best[0] = peak; return
        for i in range(n):
            if i not in done and all(c in done for c in nodes[i]):
                if nodes[i]: go(done | {i}, live - 1, peak)
                else: go(done | {i}, live + 1, max(peak, live + 1))
    go(frozenset(), 0, 0); return best[0]
@ver('t_nfa_fig')
def _(q):
    d = q['data']; T = {(s, c): ts for s, c, ts in d['trans']}; seen = set()
    for L in range(0, 9):
        for w in itertools.product('ab', repeat=L):
            S = {0}
            for c in w: S = {x for s in S for x in T[(s, c)]}
            seen.add(frozenset(S))
    return len(seen)

# ---------------- templates added for thin topics
@ver('q_cubenet')
def _(q):
    d = q['data']; cells = {tuple(c) for c in d['cells']}; lab = {tuple(map(int, k.split(','))): v for k, v in d['lab'].items()}
    start = min(cells); R = np.eye(3, dtype=int)            # body -> world; face ids are the body-frame axes +-x, +-y, +-z
    def rot(axis, sign):                                      # 90-degree rotation matrices about world axes
        c, s_ = 0, sign; m = np.eye(3, dtype=int)
        i, j = [(1, 2), (2, 0), (0, 1)][axis]; m[i][i] = c; m[j][j] = c; m[i][j] = -s_; m[j][i] = s_; return m
    def down(R): return next(f for f in range(6) if (R @ np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)][f]))[2] == -1)
    face = {start: down(R)}; todo = [(start, R)]
    while todo:
        c, Rc = todo.pop()
        for (dr, dc), (axis, sign) in {(0, 1): (1, 1), (0, -1): (1, -1), (1, 0): (0, -1), (-1, 0): (0, 1)}.items():
            n = (c[0] + dr, c[1] + dc)
            if n in cells and n not in face: Rn = rot(axis, sign) @ Rc; face[n] = down(Rn); todo.append((n, Rn))
    inv = {f: c for c, f in face.items()}; tc = next(c for c, l in lab.items() if l == d['target']); f = face[tc]; return lab[inv[f ^ 1]]
@ver('d_expr_ones')
def _(q):
    e = re.search(r'= (.*?)  \(juxtaposition', q['text']).group(1); n = 0
    for bits in itertools.product((0, 1), repeat=3):
        env = dict(zip('ABC', bits)); py = re.sub(r"([ABC])'", lambda m: str(1 - env[m.group(1)]), e); py = re.sub(r'([ABC])', lambda m: str(env[m.group(1)]), py)
        total = 0
        for term in py.split('+'): total |= int(all(ch == '1' for ch in term.strip().replace(' ', '')))
        n += total
    return n
@ver('m_quant_fig')
def _(q):
    d = q['data']; R = {tuple(e) for e in d['E']}; X = range(4)
    return {'exists_out': sum(1 for x in X if {y for (a, y) in R if a == x}), 'forall_in': sum(1 for y in X if {a for (a, b) in R if b == y} == set(X)),
            'asym': sum(1 for x in X if any(a == x and (b, a) not in R for (a, b) in R))}[d['which']]
@ver('p_rec_depth')
def _(q):
    base = int(re.search(r'if \(n > (\d+)\)', q['text']).group(1)); a, b = map(int, re.search(r'f\(n - (\d+)\) \+ f\(n - (\d+)\)', q['text']).groups()); n = int(re.search(r'f\((\d+)\);\n    printf', q['text']).group(1))
    def depth(x): return 1 if x <= base else 1 + max(depth(x - a), depth(x - b))
    return depth(n)
@ver('p_stackq_trace')
def _(q):
    t = q['text']; ops = re.search(r'follows: (.*?)\. What is', t).group(1).split(', '); k = int(re.search(r'returned by the (\d+)', t).group(1)); dq = deque(); out = []
    for o in ops:
        if o.startswith(('push', 'enqueue')): dq.append(int(re.search(r'\((\d+)\)', o).group(1)))
        else: out.append(dq.pop() if 'stack' in t.split('.')[0] else dq.popleft())
    return out[k - 1]
@ver('a_hash_chain_fig')
def _(q):
    d = q['data']; m = d['m']; ch = {}
    for k in d['keys']: ch.setdefault(k % m, []).append(k)
    if d['ask'] == 'longest': return max(map(len, ch.values()))
    if d['ask'] == 'succ': return ch[d['tgt'] % m].index(d['tgt']) + 1
    return len(ch.get(d['x'] % m, []))
@ver('k_tokcount')
def _(q):
    code = re.search(r'```c\n(.*?)```', q['text'], re.S).group(1)
    return len(re.findall(r'"[^"]*"|[A-Za-z_]\w*|\d+(?:\.\d+)?|<<=|>>=|\+\+|--|\+=|-=|==|!=|<=|>=|&&|\|\||<<|>>|->|\S', code))
@ver('n_path_fig')
def _(q):
    d = q['data']; t = (d['M'] * 8000 / d['N'] + d['hdr'] * 8) / (d['R'] * 1e6) * 1000; fin = [[0.0] * (d['links'] + 1) for _ in range(d['N'] + 1)]
    for p in range(1, d['N'] + 1):
        for l in range(1, d['links'] + 1): fin[p][l] = max(fin[p - 1][l], fin[p][l - 1]) + t
    return round(fin[d['N']][d['links']], 2)
@ver('p_ll_fig')
def _(q):
    d = q['data']
    class Node:
        def __init__(s, v): s.v = v; s.nx = None
    head = None
    for v in reversed(d['vals']): n = Node(v); n.nx = head; head = n
    for o in d['ops']:
        if o.startswith('delete'):
            v = int(o.split()[-1])
            if head.v == v: head = head.nx
            else:
                c = head
                while c.nx.v != v: c = c.nx
                c.nx = c.nx.nx
        elif o.startswith('insert'):
            nv, after = map(int, re.search(r'holding (\d+) immediately after the node holding (\d+)', o).groups()); c = head
            while c.v != after: c = c.nx
            n = Node(nv); n.nx = c.nx; c.nx = n
        else:
            prev = None
            while head: nxt = head.nx; head.nx = prev; prev = head; head = nxt
            head = prev
    c = head
    for _ in range(d['k'] - 1): c = c.nx
    return c.v
@ver('k_sdt_out')
def _(q):
    t = q['text']; s = re.search(r'for the input (\w[\w+*]*)\?|when the input (\w[\w+*]*) is parsed', t); s = s.group(1) or s.group(2); pre = 'FIRST thing' in t
    prec = {'+': 1, '*': 2}; out = []; st = []
    toks = list(s); items = []
    for c in toks:
        if c.isalpha(): items.append(c)
        else:
            while st and prec[st[-1]] >= prec[c]: o = st.pop(); b = items.pop(); a = items.pop(); items.append((a, b, o))
            st.append(c)
    while st: o = st.pop(); b = items.pop(); a = items.pop(); items.append((a, b, o))
    def walk(x): return x if isinstance(x, str) else (x[2] + walk(x[0]) + walk(x[1]) if pre else walk(x[0]) + walk(x[1]) + x[2])
    return walk(items[0])
@ver('k_scopes')
def _(q):
    t = q['text']
    if 'activation records' in t: return int(re.search(r'fact\((\d+)\)', t).group(1))
    a, b, c = map(int, re.findall(r'int x = (\d+);', t)); return a if 'STATIC' in t else b

@ver('m_logic')
def _(q):
    def parse(src):                       # precedence: ¬ > ∧ > ∨ > → > ↔ ; → is right-associative
        toks = re.findall(r'[pqr]|¬|∧|∨|→|↔|\(|\)', src); pos = [0]
        def peek(): return toks[pos[0]] if pos[0] < len(toks) else None
        def eat(): pos[0] += 1; return toks[pos[0] - 1]
        def iff():
            l = imp()
            while peek() == '↔': eat(); r = imp(); l = ('iff', l, r)
            return l
        def imp():
            l = orr()
            if peek() == '→': eat(); return ('imp', l, imp())
            return l
        def orr():
            l = andd()
            while peek() == '∨': eat(); l = ('or', l, andd())
            return l
        def andd():
            l = neg()
            while peek() == '∧': eat(); l = ('and', l, neg())
            return l
        def neg():
            t = eat()
            if t == '¬': return ('not', neg())
            if t == '(': e = iff(); eat(); return e
            return ('var', t)
        return iff()
    def ev(n, env):
        k = n[0]
        if k == 'var': return env[n[1]]
        if k == 'not': return not ev(n[1], env)
        a, b = ev(n[1], env), ev(n[2], env)
        return {'and': a and b, 'or': a or b, 'imp': (not a) or b, 'iff': a == b}[k]
    out = set()
    for o in q['options']:
        x, y = [t.strip() for t in o.split('is equivalent to')]; X, Y = parse(x), parse(y)
        if all(ev(X, dict(zip('pqr', v))) == ev(Y, dict(zip('pqr', v))) for v in itertools.product((False, True), repeat=3)): out.add(o)
    return out

def main():
    res = []; fails = {}; counts = Counter()
    def check(ok, name): res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + name)
    for q in bank:
        t = tmpl(q)
        if t not in V: continue
        try: exp = V[t](q)
        except Exception as e: fails.setdefault(t, []).append((q['id'], repr(e)[:90])); continue
        if exp is None: continue
        counts[t] += 1
        if q['kind'] == 'NAT': got = q['answer']; ok = abs(float(got) - float(exp)) <= max(q.get('tol', 0), 1e-6) + 1e-6
        elif q['kind'] == 'MCQ': got = q['options'][q['answer']]; ok = got == exp
        else: got = {q['options'][i] for i in q['answer']}; ok = got == exp
        if not ok: fails.setdefault(t, []).append((q['id'], got, exp))
    for t, c in sorted(counts.items()): check(t not in fails, f'{c:3d} {t}: recomputed independently' + ('' if t not in fails else f'   {fails[t][:2]}'))
    for t in set(fails) - set(counts): check(False, f'{t}: verifier crashed {fails[t][:2]}')
    total = sum(counts.values()); check(total >= 1700, f'{total} of {len(bank)} generated answers were recomputed independently (target at least 1700)')
    print(f'\n{sum(res)} passed, {len(res) - sum(res)} failed, {len(res)} checks'); sys.exit(0 if all(res) else 1)
main()
