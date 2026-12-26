import itertools, math, random
from fractions import Fraction as F
from common import *

# ======================= ENGINEERING + DISCRETE MATHS
@template('Maths', 'Sets, relations, functions, groups, lattices')
def m_relations(rng):
    n = rng.choice([3, 4, 5, 6]); kind = rng.choice(['reflexive', 'symmetric', 'reflexive and symmetric', 'antisymmetric'])
    if kind == 'reflexive': v = 2 ** (n * n - n)
    elif kind == 'symmetric': v = 2 ** (n * (n + 1) // 2)
    elif kind == 'reflexive and symmetric': v = 2 ** (n * (n - 1) // 2)
    else: v = 2 ** n * 3 ** (n * (n - 1) // 2)
    if n == 3:  # brute-force cross-check
        pairs = [(i, j) for i in range(3) for j in range(3)]; c = 0
        for m in range(2 ** 9):
            R = {pairs[k] for k in range(9) if m >> k & 1}
            ok = {'reflexive': all((i, i) in R for i in range(3)), 'symmetric': all((j, i) in R for i, j in R),
                  'reflexive and symmetric': all((i, i) in R for i in range(3)) and all((j, i) in R for i, j in R),
                  'antisymmetric': all(not ((j, i) in R and i != j) for i, j in R)}[kind]
            c += ok
        assert c == v
    return nat(f'How many {kind} binary relations exist on a set with {n} elements?', v, f'Count the free choices. For this property the number is {v}.')

@template('Maths', 'Sets, relations, functions, groups, lattices')
def m_onto(rng):
    m, n = rng.choice([(4, 2), (4, 3), (5, 2), (5, 3), (6, 3), (6, 4)])
    v = sum((-1) ** k * math.comb(n, k) * (n - k) ** m for k in range(n + 1))
    assert v == sum(1 for f in itertools.product(range(n), repeat=m) if len(set(f)) == n)
    return nat(f'How many onto (surjective) functions are there from a set of {m} elements to a set of {n} elements?', v, 'Inclusion–exclusion: Σ (−1)^k C(n,k) (n−k)^m.')

@template('Maths', 'Linear algebra')
def m_eigen(rng):
    p, q = rng.randint(2, 6), rng.randint(1, 4); k = rng.choice([2, 3, 4]); A = [[p, q], [q, p]]
    M = [[1, 0], [0, 1]]
    for _ in range(k): M = [[sum(M[i][t] * A[t][j] for t in range(2)) for j in range(2)] for i in range(2)]
    tr = M[0][0] + M[1][1]; assert tr == (p + q) ** k + (p - q) ** k
    return nat(f'Let A = [[{p}, {q}], [{q}, {p}]]. What is the trace of A^{k}?', tr, f'Eigenvalues of A are {p+q} and {p-q}; the trace of A^{k} is the sum of their {k}-th powers.')

@template('Maths', 'Linear algebra')
def m_solutions(rng):
    while True:
        A = [[rng.randint(-3, 3) for _ in range(3)] for _ in range(3)]
        if rng.random() < .6: A[2] = [A[0][j] + A[1][j] for j in range(3)]
        b = [rng.randint(-3, 3) for _ in range(3)]
        if rng.random() < .5: b[2] = b[0] + b[1]
        def rank(M):
            M = [[F(x) for x in r] for r in M]; r = 0
            for c in range(len(M[0])):
                piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
                if piv is None: continue
                M[r], M[piv] = M[piv], M[r]
                for i in range(len(M)):
                    if i != r and M[i][c] != 0:
                        f = M[i][c] / M[r][c]; M[i] = [a - f * b_ for a, b_ in zip(M[i], M[r])]
                r += 1
            return r
        ra, rb = rank(A), rank([A[i] + [b[i]] for i in range(3)])
        if ra == 0: continue
        ans = 'no solution' if ra != rb else ('a unique solution' if ra == 3 else 'infinitely many solutions')
        eqs = '\n'.join(f'{A[i][0]}x + {A[i][1]}y + {A[i][2]}z = {b[i]}' for i in range(3))
        return mcq(f'How many solutions does this system have?\n```\n{eqs}\n```', ans, [s for s in ['no solution', 'a unique solution', 'infinitely many solutions', 'exactly two solutions'] if s != ans],
                   f'rank(A) = {ra} and rank([A|b]) = {rb}; with 3 unknowns that means {ans}.', rng=rng)

@template('Maths', 'Probability & statistics', 'A')
def m_bayes(rng):
    N = rng.choice([4, 5, 6, 8, 10]); f = rng.choice([1, 1, 2]); k = rng.choice([2, 3, 4])
    post = F(f, 1) / (f + (N - f) * F(1, 2 ** k)); v = float(post)
    return nat(f'A box holds {N} coins: {f} fake coin(s) that always land heads, and {N - f} fair coins. A coin is picked at random and tossed {k} times; all {k} tosses are heads. What is the probability that the coin is fake? (Give 3 decimal places.)', round(v, 3),
               f'Bayes: ({f}/{N}·1) / ({f}/{N}·1 + {N-f}/{N}·(1/2)^{k}) = {v:.4f}.', tol=0.001)

@template('Maths', 'Probability & statistics')
def m_dist(rng):
    kind = rng.choice(['poisson', 'binom', 'unif'])
    if kind == 'poisson':
        lam = rng.choice([1, 2, 3, 4]); k = rng.choice([0, 1]); v = math.exp(-lam) * lam ** k / math.factorial(k)
        return nat(f'The number of requests per second is Poisson with mean {lam}. What is P(X = {k})? (3 decimal places)', round(v, 3), f'e^(-λ) λ^k / k! = {v:.4f}', tol=0.001)
    if kind == 'binom':
        n = rng.choice([5, 6, 8, 10]); p = rng.choice([0.1, 0.2, 0.25, 0.5]); k = rng.randint(1, 3); v = math.comb(n, k) * p ** k * (1 - p) ** (n - k)
        return nat(f'A fair-looking test has success probability {p} per trial. In {n} independent trials, what is the probability of exactly {k} successes? (3 decimal places)', round(v, 3), f'C({n},{k}) p^{k} (1−p)^{n-k} = {v:.4f}', tol=0.001)
    a, b = rng.randint(0, 5), rng.randint(6, 20); return nat(f'X is uniformly distributed on [{a}, {b}]. What is its variance? (2 decimals)', round((b - a) ** 2 / 12, 2), '(b − a)² / 12', tol=0.01)

@template('Maths', 'Graph theory')
def m_graph_fig(rng):
    while True:
        n = rng.choice([5, 6]); allp = list(itertools.combinations(range(n), 2)); e = rng.randint(n + 1, min(len(allp), n + 4)); E = rng.sample(allp, e)
        adj = {i: set() for i in range(n)}
        for u, v in E: adj[u].add(v); adj[v].add(u)
        seen = {0}; st = [0]
        while st:
            x = st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        if len(seen) == n: break
    chi = next(k for k in range(1, n + 1) if any(all(c[u] != c[v] for u, v in E) for c in itertools.product(range(k), repeat=n)))
    L = [[(len(adj[i]) if i == j else (-1 if j in adj[i] else 0)) for j in range(n)] for i in range(n)]
    M = [[F(x) for x in r[1:]] for r in L[1:]]; det = F(1)
    for c in range(n - 1):
        piv = next(i for i in range(c, n - 1) if M[i][c] != 0)
        if piv != c: M[c], M[piv] = M[piv], M[c]; det = -det
        det *= M[c][c]
        for i in range(c + 1, n - 1):
            f = M[i][c] / M[c][c]; M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    st_ = int(det)
    which = rng.choice(['chi', 'trees', 'deg'])
    fig = graph_svg(n, E)
    if which == 'chi': return nat('What is the chromatic number of the graph in the figure?', chi, 'Try k colours for k = 1, 2, … and take the smallest that colours every edge properly.', svg=fig)
    if which == 'trees': return nat('How many spanning trees does the graph in the figure have?', st_, 'Kirchhoff: any cofactor of the Laplacian matrix.', svg=fig)
    return nat('What is the sum of the degrees of all vertices of the graph in the figure?', 2 * e, 'Handshake lemma: the sum of degrees is twice the number of edges.', svg=fig)

@template('Maths', 'Combinatorics & recurrences')
def m_stars(rng):
    n, r = rng.randint(6, 14), rng.randint(3, 5); mode = rng.choice(['any', 'atleast1'])
    v = math.comb(n + r - 1, r - 1) if mode == 'any' else math.comb(n - 1, r - 1)
    return nat(f'In how many ways can {n} identical sweets be given to {r} children{" if every child must get at least one" if mode=="atleast1" else " (a child may get none)"}?', v, 'Stars and bars.')

@template('Maths', 'Combinatorics & recurrences', 'A')
def m_recur(rng):
    a, b = rng.choice([(5, -6), (3, -2), (7, -12), (4, -3)]); t0, t1 = rng.randint(1, 3), rng.randint(3, 9); n = rng.randint(5, 9)
    T = [t0, t1]
    for i in range(2, n + 1): T.append(a * T[-1] + b * T[-2])
    return nat(f'T(0) = {t0}, T(1) = {t1} and T(n) = {a}·T(n−1) {"+" if b>0 else "−"} {abs(b)}·T(n−2). What is T({n})?', T[n], 'Iterate the recurrence from the initial values.')

@template('Maths', 'Sets, relations, functions, groups, lattices')
def m_lattice(rng):
    N = rng.choice([12, 18, 24, 30, 36, 60, 72]); D = [d for d in range(1, N + 1) if N % d == 0]
    a, b = rng.sample(D, 2); join = next(d for d in D if d % a == 0 and d % b == 0 and all(not (e % a == 0 and e % b == 0) or e % d == 0 for e in D)); meet = math.gcd(a, b)
    ch = rng.choice(['size', 'join', 'meet'])
    if ch == 'size': return nat(f'How many elements does the divisibility lattice of the divisors of {N} have?', len(D), 'Count the divisors.')
    if ch == 'join': return nat(f'In the lattice of divisors of {N} ordered by divisibility, what is the join (least upper bound) of {a} and {b}?', join, 'The join is the lcm.')
    return nat(f'In the lattice of divisors of {N} ordered by divisibility, what is the meet (greatest lower bound) of {a} and {b}?', meet, 'The meet is the gcd.')

@template('Maths', 'Calculus')
def m_integral(rng):
    a, b, c = rng.randint(1, 4), rng.randint(0, 5), rng.randint(1, 3); u = rng.randint(1, 4)
    v = F(a * u ** 3, 3) + F(b * u ** 2, 2) + c * u
    return nat(f'Evaluate the definite integral of ({a}x² + {b}x + {c}) from x = 0 to x = {u}. (2 decimals)', round(float(v), 2), 'Integrate term by term.', tol=0.01)

@template('Maths', 'Logic')
def m_logic(rng):
    imp = lambda a, b: (not a) or b
    good = [('(p → q) ∧ p', 'p ∧ q', lambda p, q, r: imp(p, q) and p, lambda p, q, r: p and q),
            ('¬(p ∨ q)', '¬p ∧ ¬q', lambda p, q, r: not (p or q), lambda p, q, r: (not p) and (not q)),
            ('p → q', '¬p ∨ q', lambda p, q, r: imp(p, q), lambda p, q, r: (not p) or q),
            ('¬(p → q)', 'p ∧ ¬q', lambda p, q, r: not imp(p, q), lambda p, q, r: p and not q),
            ('p ↔ q', '(p → q) ∧ (q → p)', lambda p, q, r: p == q, lambda p, q, r: imp(p, q) and imp(q, p)),
            ('p → q', '¬q → ¬p', lambda p, q, r: imp(p, q), lambda p, q, r: imp(not q, not p)),
            ('p ∨ (p ∧ q)', 'p', lambda p, q, r: p or (p and q), lambda p, q, r: p)]
    bad = [('p → q', 'q → p', lambda p, q, r: imp(p, q), lambda p, q, r: imp(q, p)),
           ('¬(p ∧ q)', '¬p ∧ ¬q', lambda p, q, r: not (p and q), lambda p, q, r: (not p) and (not q)),
           ('(p ∧ q) → r', '(p → r) ∧ (q → r)', lambda p, q, r: imp(p and q, r), lambda p, q, r: imp(p, r) and imp(q, r)),
           ('p ∨ q', 'p ∧ q', lambda p, q, r: p or q, lambda p, q, r: p and q),
           ('p → (q ∨ r)', '(p → q) ∨ r', lambda p, q, r: imp(p, q or r), lambda p, q, r: imp(p, q) or r)]
    k = rng.randint(1, 3); chosen = rng.sample(good, k) + rng.sample(bad, 4 - k)
    pairs = []
    for x, y, f, g in chosen:
        eq = all(bool(f(*v)) == bool(g(*v)) for v in itertools.product([False, True], repeat=3))
        pairs.append((f'{x}  is equivalent to  {y}', eq))
    if all(t_ for _, t_ in pairs) or not any(t_ for _, t_ in pairs): return m_logic(rng)
    return msq('Which of the following equivalences hold?', pairs, 'Check each pair with a truth table (or with p → q ≡ ¬p ∨ q, De Morgan and the contrapositive).', rng=rng)

# ======================= DIGITAL LOGIC
@template('Digital Logic', 'Number representation & arithmetic')
def d_overflow(rng):
    n = rng.choice([4, 5, 6]); lo, hi = -2 ** (n - 1), 2 ** (n - 1) - 1; pairs = []
    for _ in range(4):
        a, b = rng.randint(lo, hi), rng.randint(lo, hi)
        pairs.append((f'{format(a & (2**n-1), f"0{n}b")} + {format(b & (2**n-1), f"0{n}b")} overflows', not lo <= a + b <= hi))
    if all(t for _, t in pairs) or not any(t for _, t in pairs): return d_overflow(rng)
    return msq(f'The numbers below are {n}-bit two\'s-complement integers. Which additions overflow?', pairs, f'Overflow occurs when the true sum lies outside [{lo}, {hi}].', rng=rng)

@template('Digital Logic', 'Number representation & arithmetic')
def d_ieee(rng):
    s, e, fr = rng.randint(0, 1), rng.randint(120, 134), rng.randint(0, 7)
    bits = (s << 31) | (e << 23) | (fr << 20); val = (-1) ** s * (1 + fr / 8) * 2 ** (e - 127)
    import struct; assert struct.unpack('>f', struct.pack('>I', bits))[0] == val
    return nat(f'A 32-bit IEEE-754 single-precision number has the hexadecimal value 0x{bits:08X}. What is its decimal value? (Answer with up to 4 decimals if needed.)', val, 'sign = bit 31; exponent = bits 30–23 minus 127; significand = 1.fraction.', tol=1e-4)

@template('Digital Logic', 'Number representation & arithmetic')
def d_radix(rng):
    r1 = rng.choice([3, 4, 5, 6, 7, 8]); digs = [rng.randint(1, r1 - 1)] + [rng.randint(0, r1 - 1) for _ in range(2)]; v = sum(d * r1 ** (2 - i) for i, d in enumerate(digs))
    r2 = rng.choice([x for x in [3, 4, 5, 6, 7, 8, 9] if x != r1])
    def tob(x, r): 
        s = ''
        while x: s = str(x % r) + s; x //= r
        return s or '0'
    return mcq(f'The number {"".join(map(str, digs))} is written in radix {r1}. Which of these is the same number in radix {r2}?', tob(v, r2), [tob(v + d, r2) for d in (1, -1, 2, r2)], f'Value = {v} in decimal; converting to radix {r2} gives {tob(v, r2)}.', rng=rng)

@template('Digital Logic', 'Sequential circuits')
def d_counter(rng):
    n = rng.choice([3, 4, 5, 6]); period = rng.choice([8, 16, 32, 64, 128]) * 2 ** (n - 3) // 2 ** (n - 3); f_clk = 2 ** n / period * 1000  # kHz when period in microseconds
    return nat(f'In a {n}-bit asynchronous (ripple) counter the output of the last flip-flop has a period of {period} µs. What is the clock frequency in kHz?', round(period and 2 ** n / period * 1000, 6),
               f'The last stage divides the clock by 2^{n} = {2**n}, so f_clk = {2**n} / {period} µs.', tol=0.001)

@template('Digital Logic', 'Sequential circuits', 'A')
def d_shiftreg(rng):
    n = rng.choice([3, 4]); taps = sorted(rng.sample(range(n), 2)); init = rng.randint(1, 2 ** n - 1)
    def step(s): fb = ((s >> taps[0]) ^ (s >> taps[1])) & 1; return ((s << 1) | fb) & (2 ** n - 1)
    seen = {}; s = init; i = 0
    while s not in seen: seen[s] = i; s = step(s); i += 1
    cyc = i - seen[s]
    return nat(f'A {n}-bit shift register shifts left each clock; the new rightmost bit is the XOR of bit {taps[0]} and bit {taps[1]} (bit 0 is the rightmost). It starts at {format(init, f"0{n}b")}. How many distinct states does it visit before the sequence repeats (the length of the cycle it ends up in)?', cyc, 'Simulate until a state repeats.')

def _qm(minterms, nv=4):
    terms = {(m,): format(m, f'0{nv}b') for m in minterms}; primes = []
    cur = {k: v for k, v in terms.items()}
    while cur:
        nxt = {}; used = set(); items = list(cur.items())
        for (k1, p1), (k2, p2) in itertools.combinations(items, 2):
            d = [i for i in range(nv) if p1[i] != p2[i]]
            if len(d) == 1 and '-' not in (p1[d[0]], p2[d[0]]) :
                np_ = p1[:d[0]] + '-' + p1[d[0] + 1:]; nxt[tuple(sorted(set(k1) | set(k2)))] = np_; used |= {k1, k2}
        primes += [(k, p) for k, p in items if k not in used]; cur = nxt
    primes = list({p: (k, p) for k, p in primes}.values())
    return primes
def _kmap_svg(ones):
    gray = [0, 1, 3, 2]; b = text(100, 14, 'CD →', 'middle', size=12) + text(18, 95, 'AB ↓', 'middle', size=12)
    for j, g in enumerate(gray): b += text(60 + j * 40 + 20, 32, format(g, '02b'), size=12)
    for i, g in enumerate(gray):
        b += text(40, 60 + i * 34 + 6, format(g, '02b'), 'end', size=12)
        for j, h in enumerate(gray):
            m = g * 4 + h; b += f'<rect x="{60+j*40}" y="{40+i*34}" width="40" height="34" fill="{"#e7f5ff" if m in ones else "#fff"}" stroke="#555"/>' + text(80 + j * 40, 62 + i * 34, 1 if m in ones else 0)
    return svg(240, 185, b)
@template('Digital Logic', 'Boolean algebra / K-map', 'A')
def d_kmap(rng):
    ones = sorted(rng.sample(range(16), rng.randint(6, 10))); primes = _qm(ones)
    ess = [p for p in primes if any(sum(1 for q in primes if m in q[0]) == 1 for m in p[0])]
    best = min((c for r in range(1, len(primes) + 1) for c in itertools.combinations(primes, r) if set().union(*[set(p[0]) for p in c]) == set(ones)), key=lambda c: (len(c), sum(1 for p in c for ch in p[1] if ch != '-')))
    which = rng.choice(['prime', 'terms'])
    fig = _kmap_svg(set(ones)); lab = f'F(A,B,C,D) is 1 exactly at the shaded cells of this Karnaugh map (rows AB, columns CD in Gray-code order).'
    if which == 'prime': return nat(lab + ' How many prime implicants does F have?', len(primes), 'Group 1-cells into the largest possible rectangles of size 1, 2, 4, 8, 16 (wrap-around allowed); each maximal group is a prime implicant.', svg=fig)
    return nat(lab + ' What is the smallest number of product terms in a sum-of-products expression for F?', len(best), 'Choose the essential prime implicants, then cover the remaining 1s with as few extra groups as possible.', svg=fig)

# ======================= COMPUTER ORGANIZATION
@template('COA', 'Cache & memory hierarchy')
def c_cachebits(rng):
    sz = rng.choice([8, 16, 32, 64, 128, 256]); blk = rng.choice([16, 32, 64, 128]); asz = rng.choice([24, 32, 36, 40]); ways = rng.choice([1, 2, 4, 8, 16])
    lines = sz * 1024 // blk; sets = lines // ways; off = int(math.log2(blk)); idx = int(math.log2(sets)); tag = asz - off - idx
    which = rng.choice(['tag', 'index'])
    org = 'direct-mapped' if ways == 1 else f'{ways}-way set-associative'
    return nat(f'A {org} cache of {sz} KB uses {blk}-byte blocks and {asz}-bit physical addresses. How many bits are in the {which} field of an address?', tag if which == 'tag' else idx, f'offset = {off} bits, sets = {sets} so index = {idx} bits, tag = {asz} − {idx} − {off} = {tag}.')

@template('COA', 'Cache & memory hierarchy')
def c_amat(rng):
    t1, t2, tm = rng.choice([1, 2]), rng.choice([8, 10, 12]), rng.choice([80, 100, 120]); h1 = rng.choice([0.8, 0.9, 0.95]); h2 = rng.choice([0.7, 0.8, 0.9])
    v = t1 + (1 - h1) * (t2 + (1 - h2) * tm)
    return nat(f'A processor has an L1 cache ({t1} ns, hit rate {int(h1*100)}%), an L2 cache ({t2} ns, hit rate {int(h2*100)}% of the accesses that reach it) and a main memory ({tm} ns). Using the model "time = t1 + miss1 × (t2 + miss2 × memory)", what is the average access time in ns? (2 decimals)', round(v, 2), f'{t1} + {1-h1:.2f} × ({t2} + {1-h2:.2f} × {tm}) = {v:.2f}', tol=0.01)

@template('COA', 'Cache & memory hierarchy')
def c_dm_hits(rng):
    L = rng.choice([4, 8]); seq = [rng.randint(0, 3 * L) for _ in range(rng.randint(10, 14))]; c = {}; hits = 0
    for b in seq:
        if c.get(b % L) == b: hits += 1
        c[b % L] = b
    return nat(f'A direct-mapped cache has {L} lines (initially empty). The processor accesses these block numbers in order:\n{", ".join(map(str, seq))}\nHow many accesses are hits?', hits, f'Block b goes to line b mod {L}; it is a hit only if that line already holds b.')

@template('COA', 'Pipelining, hazards, CPU performance')
def c_pipe_fig(rng):
    k = rng.choice([4, 5]); d = [rng.choice([100, 120, 150, 180, 200, 250]) for _ in range(k)]; lat = rng.choice([10, 20]); n = rng.choice([50, 100, 200, 1000])
    clk = max(d) + lat; t_pipe = (k + n - 1) * clk; t_non = n * sum(d); sp = t_non / t_pipe
    b = ''.join(f'<rect x="{40+i*55}" y="{130-d[i]*0.45}" width="40" height="{d[i]*0.45}" fill="#bac8ff" stroke="#3347d9"/>' + text(60 + i * 55, 148, f'S{i+1}', size=12) + text(60 + i * 55, 124 - d[i] * 0.45, f'{d[i]}', size=12) for i in range(k)) + text(150, 14, 'stage delays (ns)', size=12)
    return nat(f'The figure shows the delays of the {k} stages of an instruction pipeline. Each pipeline register adds {lat} ns. For {n} instructions with no stalls, what is the speedup over a non-pipelined unit whose time per instruction is the sum of the stage delays? (2 decimals)', round(sp, 2),
               f'Clock = {max(d)} + {lat} = {clk} ns; pipelined time = ({k}+{n}−1)·{clk} = {t_pipe}; non-pipelined = {n}·{sum(d)} = {t_non}.', tol=0.01, svg=svg(60 + k * 55, 160, b))

@template('COA', 'Instructions & addressing modes')
def c_instr(rng):
    regs, ops, w = rng.choice([16, 32, 64]), rng.choice([40, 50, 60, 100, 150, 200]), rng.choice([32, 32, 24, 48]); nreg = rng.choice([1, 2, 3]); mode = rng.choice([0, 4, 8])
    imm = w - math.ceil(math.log2(ops)) - nreg * int(math.log2(regs)) - (math.ceil(math.log2(mode)) if mode else 0)
    return nat(f'An instruction is {w} bits long. It has an opcode field for {ops} distinct opcodes, {nreg} register field(s) addressing {regs} registers{f", an addressing-mode field for {mode} modes," if mode else ""} and the remaining bits form an immediate operand. What is the maximum number of immediate bits?', imm, 'Subtract the opcode, register and mode fields from the total width.')

@template('COA', 'I/O (interrupt, DMA, disk)')
def c_dma(rng):
    mhz = rng.choice([2, 4, 5, 8]); by = rng.choice([2, 4, 8]); pct = rng.choice([1, 2, 5]); v = mhz * 1e6 * pct / 100 * by * 8
    return nat(f'A {mhz} MHz processor uses cycle-stealing DMA. The DMA controller moves {by} bytes per stolen cycle and steals {pct}% of the cycles. What is the transfer rate in bits per second?', v, f'{mhz}×10⁶ × {pct/100} stolen cycles/s × {by} bytes × 8 bits.')
