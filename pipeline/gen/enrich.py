"""Worked-solution writers. Each function gets the template's local variables (L) and the finished question (q) and returns a numbered, question-specific solution."""
import itertools, math, heapq
from fractions import Fraction as F
from common import ENRICH

def reg(name):
    def d(fn): ENRICH[name] = fn; return fn
    return d
def steps(*s): return ' '.join(f'Step {i + 1}: {t}' for i, t in enumerate(s))
def ans(q): return q['answer']
def lit(pat):  # K-map pattern '01-1' over ABCD -> literals
    return ''.join(('' if c == '-' else (v if c == '1' else v + "'")) for c, v in zip(pat, 'ABCD')) or '1'

# ---------------- Maths
@reg('m_onto')
def _(L, q):
    m, n = L['m'], L['n']; terms = [(-1) ** k * math.comb(n, k) * (n - k) ** m for k in range(n + 1)]
    return steps(f'All functions from {m} elements to {n} elements: {n}^{m} = {n ** m}.', 'Subtract the functions that miss at least one target value, then add back double counts (inclusion–exclusion).',
                 'Terms Σ(−1)^k·C(n,k)·(n−k)^m: ' + ' '.join(f'{"+" if t >= 0 else "−"} {abs(t)}' for t in terms).lstrip('+ ') + f' = {ans(q)}.', f'So there are {ans(q)} onto functions.')
@reg('m_graph_fig')
def _(L, q):
    n, E, adj, chi, st, which = L['n'], L['E'], L['adj'], L['chi'], L['st_'], L['which']; deg = [len(adj[i]) for i in range(n)]; nm = lambda i: chr(65 + i)
    base = f'Edges: {", ".join(nm(u) + nm(v) for u, v in E)}. Degrees: ' + ', '.join(f'{nm(i)}={deg[i]}' for i in range(n)) + '.'
    if which == 'deg': return steps(base, f'Add the degrees: {" + ".join(map(str, deg))} = {sum(deg)}.', f'This is 2 × {len(E)} edges = {2 * len(E)}, as the handshake lemma says. Answer {ans(q)}.')
    if which == 'chi':
        col = next(c for c in itertools.product(range(chi), repeat=n) if all(c[u] != c[v] for u, v in E)); tri = any(v in adj[u] and w in adj[u] and w in adj[v] for u, v, w in itertools.combinations(range(n), 3))
        return steps(base, ('The graph has a triangle, so at least 3 colours are needed.' if tri else 'Check for a triangle or an odd cycle to see whether 2 colours are enough.'), 'A proper colouring with ' + str(chi) + ' colours: ' + ', '.join(f'{nm(i)}→{col[i] + 1}' for i in range(n)) + '.', f'Fewer colours fail (try them), so the chromatic number is {chi}.')
    return steps(base, 'Build the Laplacian matrix L = D − A (degrees on the diagonal, −1 for each edge).', 'Delete one row and the matching column and take the determinant (Kirchhoff’s matrix-tree theorem).', f'The determinant is {st}, so the graph has {st} spanning trees.')
@reg('m_stars')
def _(L, q):
    n, r, mode = L['n'], L['r'], L['mode']
    return steps(f'Picture {n} identical sweets as stars and {r - 1} dividers as bars: an arrangement of stars and bars is one way to share them.', ('Every child must get at least one, so first give each child 1 sweet and share the remaining ' + str(n - r) + f': C({n - r}+{r}−1, {r}−1) = C({n - 1}, {r - 1}).') if mode == 'atleast1' else f'Total symbols {n + r - 1}; choose where the {r - 1} bars go: C({n + r - 1}, {r - 1}).', f'= {ans(q)}.')
@reg('m_recur')
def _(L, q): return steps(f'Start: T(0) = {L["t0"]}, T(1) = {L["t1"]}.', 'Each next term = ' + f'{L["a"]}×(previous) {"+" if L["b"] > 0 else "−"} {abs(L["b"])}×(the one before).', 'Terms: ' + ', '.join(f'T({i}) = {v}' for i, v in enumerate(L['T'])) + '.', f'So T({L["n"]}) = {ans(q)}.')
@reg('m_lattice')
def _(L, q):
    N, D, a, b, ch = L['N'], L['D'], L['a'], L['b'], L['ch']; common = [d for d in D if d % a == 0 and d % b == 0]
    if ch == 'size': return steps(f'Factorise {N}: ' + ' × '.join(f'{p}^{e}' for p, e in _fac(N)) + '.', 'The number of divisors is the product of (exponent + 1): ' + ' × '.join(str(e + 1) for _, e in _fac(N)) + f' = {len(D)}.', f'Divisors: {D}.')
    if ch == 'join': return steps(f'The divisors of {N}: {D}.', f'Upper bounds of {a} and {b} (multiples of both that divide {N}): {common}.', f'The least one in the divisibility order is lcm({a}, {b}) = {ans(q)}.')
    return steps(f'The divisors of {N}: {D}.', f'Common divisors of {a} and {b}: {[d for d in D if a % d == 0 and b % d == 0]}.', f'The greatest is gcd({a}, {b}) = {ans(q)}.')
def _fac(n):
    out = []; p = 2
    while n > 1:
        e = 0
        while n % p == 0: n //= p; e += 1
        if e: out.append((p, e))
        p += 1
    return out
@reg('m_integral')
def _(L, q):
    a, b, c, u = L['a'], L['b'], L['c'], L['u']
    return steps(f'Antiderivative of {a}x² + {b}x + {c}: {a}x³/3 + {b}x²/2 + {c}x.', f'Evaluate at x = {u}: {a}·{u}³/3 + {b}·{u}²/2 + {c}·{u} = {F(a * u ** 3, 3)} + {F(b * u ** 2, 2)} + {c * u}.', f'At x = 0 the value is 0, so the integral is {float(L["v"]):.4f} ≈ {ans(q)}.')
@reg('m_logic')
def _(L, q):
    out = []
    for x, y, f, g in L['chosen']:
        diff = [v for v in itertools.product([False, True], repeat=3) if bool(f(*v)) != bool(g(*v))]
        out.append(f'“{x}” and “{y}” agree on all 8 rows of the truth table, so they ARE equivalent.' if not diff else f'“{x}” and “{y}” differ, for example at p={int(diff[0][0])}, q={int(diff[0][1])}, r={int(diff[0][2])}, so they are NOT equivalent.')
    return steps(*out)
@reg('m_expect')
def _(L, q):
    vals, w, tot = L['vals'], L['w'], L['tot']; E = L['E']; Ex2 = L['Ex2']
    s1 = f'E[X] = ' + ' + '.join(f'{v}·{x}/{tot}' for v, x in zip(vals, w)) + f' = {E:.4f}.'
    return steps(f'Probabilities: ' + ', '.join(f'P({v}) = {x}/{tot}' for v, x in zip(vals, w)) + f' (they add up to {tot}/{tot}).', s1) if L['ask'] == 'mean' else steps(s1, f'E[X²] = ' + ' + '.join(f'{v * v}·{x}/{tot}' for v, x in zip(vals, w)) + f' = {Ex2:.4f}.', f'Var(X) = E[X²] − (E[X])² = {Ex2:.4f} − {E * E:.4f} = {Ex2 - E * E:.4f}.')
@reg('m_group')
def _(L, q): return steps('x is its own inverse when 2x ≡ 0 modulo every component size.', 'Number of solutions in each Z_m: ' + ', '.join(f'Z{m}: {math.gcd(2, m)}' for m in L['ms']) + '.', 'Multiply across the components: ' + ' × '.join(str(math.gcd(2, m)) for m in L['ms']) + f' = {ans(q)}.')
@reg('m_planar')
def _(L, q): n, tri = L['n'], L['tri']; return steps('For a simple planar graph, Euler’s formula V − E + F = 2 together with every face having at least ' + ('4' if tri else '3') + ' edges on its boundary gives the bound.', f'E ≤ {"2n − 4" if tri else "3n − 6"} = {"2" if tri else "3"}×{n} − {"4" if tri else "6"} = {ans(q)}.')
# ---------------- Digital
@reg('d_ieee')
def _(L, q):
    s, e, fr, bits, val = L['s'], L['e'], L['fr'], L['bits'], L['val']; b = format(bits, '032b')
    return steps(f'Write 0x{bits:08X} in binary: {b[0]} {b[1:9]} {b[9:]}.', f'Sign bit = {s} ({"negative" if s else "positive"}).', f'Exponent field = {b[1:9]} = {e}; subtract the bias 127: {e} − 127 = {e - 127}.', f'Fraction = .{b[9:12]}… = {fr}/8, so the significand is 1 + {fr}/8 = {1 + fr / 8}.', f'Value = {"−" if s else ""}{1 + fr / 8} × 2^{e - 127} = {val}.')
@reg('d_shiftreg')
def _(L, q):
    n, taps, init = L['n'], L['taps'], L['init']; step = L['step']; seq = []; x = init
    while x not in seq: seq.append(x); x = step(x)
    return steps(f'Start: {format(init, f"0{n}b")}. New bit = bit{taps[0]} XOR bit{taps[1]}, then shift left.', 'States in order: ' + ' → '.join(format(v, f'0{n}b') for v in seq) + f' → {format(x, f"0{n}b")} (repeats).', f'The repeating loop starts at {format(x, f"0{n}b")} and contains {ans(q)} states.')
@reg('d_kmap')
def _(L, q):
    primes, best, ones, which, ess = L['primes'], L['best'], L['ones'], L['which'], L['ess']
    pi = '; '.join(f'{lit(p)} (covers {sorted(k)})' for k, p in primes)
    if which == 'prime': return steps(f'The 1-cells (minterms) are {ones}.', f'Maximal rectangles of 1s (prime implicants): {pi}.', f'There are {ans(q)} of them.')
    return steps(f'The 1-cells (minterms) are {ones}.', f'Prime implicants: {pi}.', 'Essential ones (the only cover of some 1-cell): ' + (', '.join(lit(p) for _, p in ess) or 'none') + '.', 'A smallest cover: ' + ' + '.join(lit(p) for _, p in best) + f', which uses {ans(q)} product terms.')
@reg('d_muxfunc')
def _(L, q):
    data = L['data']; rows = []
    for i, (a, b) in enumerate(itertools.product((0, 1), repeat=2)):
        d = data[i]; ones = {'0': 0, '1': 2, 'C': 1, "C'": 1}[d]; rows.append(f'AB={a}{b} selects {d}: output 1 for {ones} of the 2 values of C')
    return steps(*rows, f'Total = {ans(q)} combinations out of 8.')
@reg('d_adder')
def _(L, q):
    n, a, b, cin, s = L['n'], L['a'], L['b'], L['cin'], L['s']
    return steps(f'A = {a}, B = {b}, carry-in = {cin} in decimal.', f'Sum = {a} + {b} + {cin} = {s} = {format(s, f"0{n + 1}b")} in binary.', f'The top bit is the carry-out ({s >> n}); the low {n} bits are the sum output ({s % 2 ** n}).', f'Answer: {ans(q)}.')
@reg('d_ffcount')
def _(L, q): m, ff = L['m'], L['ff']; return steps(f'We need at least {m} distinct states.', f'With n flip-flops there are 2ⁿ states: 2^{ff - 1} = {2 ** (ff - 1)} is too small and 2^{ff} = {2 ** ff} is enough.', f'So n = {ff}.')
# ---------------- COA
@reg('c_dm_hits')
def _(L, q):
    Ln, seq = L['L'], L['seq']; c = {}; tr = []
    for b in seq:
        hit = c.get(b % Ln) == b; tr.append(f'{b}→line {b % Ln}: {"hit" if hit else "miss"}'); c[b % Ln] = b
    return steps(f'Block b maps to line b mod {Ln}.', 'Trace: ' + '; '.join(tr) + '.', f'Hits = {ans(q)}.')
@reg('c_instr')
def _(L, q):
    w, ops, nreg, regs, mode, imm = L['w'], L['ops'], L['nreg'], L['regs'], L['mode'], L['imm']
    return steps(f'Opcode: ⌈log₂ {ops}⌉ = {math.ceil(math.log2(ops))} bits.', f'Registers: {nreg} × log₂ {regs} = {nreg} × {int(math.log2(regs))} = {nreg * int(math.log2(regs))} bits.', f'Addressing mode: ' + (f'⌈log₂ {mode}⌉ = {math.ceil(math.log2(mode))} bits.' if mode else 'none.'), f'Immediate bits = {w} − {math.ceil(math.log2(ops))} − {nreg * int(math.log2(regs))}' + (f' − {math.ceil(math.log2(mode))}' if mode else '') + f' = {ans(q)}.')
@reg('c_addrmode')
def _(L, q):
    mode, base, off, idxr, pc = L['mode'], L['base'], L['off'], L['idxr'], L['pc']; mem = L['mem']
    return steps({'direct': f'Direct: the address field is the effective address: {base + off}.', 'indirect': f'Indirect: read memory at {base + off}; that content is the address: {mem[base + off]}.', 'base': f'Base-register: base + offset = {base} + {off} = {base + off}.', 'indexed': f'Indexed: field + 4 × index = {base} + 4×{idxr} = {base + 4 * idxr}.', 'pcrel': f'PC-relative: PC + offset = {pc} + {off} = {pc + off}.'}[mode], f'The effective address is {ans(q)}.')
@reg('c_hazard')
def _(L, q):
    ins, IF, ID, WB, n = L['ins'], L['IF'], L['ID'], L['WB'], L['n']
    rows = [f'I{i + 1} ({ins[i][0]} ← {ins[i][1][0]}, {ins[i][1][1]}): IF {IF[i]}, ID {ID[i]}, WB {WB[i]}' for i in range(n)]
    return steps('Each instruction needs IF, ID, EX, MEM, WB (WB is 3 cycles after ID).', 'A consumer cannot leave ID before the producer’s WB cycle.', 'Timeline: ' + '; '.join(rows) + '.', f'The last WB is in cycle {ans(q)}.')
@reg('c_ripple')
def _(L, q): n, dc, ds = L['n'], L['dc'], L['ds']; return steps(f'The carry must pass through {n - 1} stages before the last stage has its carry-in: {n - 1} × {dc} = {(n - 1) * dc} ns.', f'Then the last stage needs {ds} ns for its sum: {(n - 1) * dc} + {ds} = {ans(q)} ns.')
@reg('c_controlstore')
def _(L, q): n, ctrl, cond, nxt = L['n'], L['ctrl'], L['cond'], L['nxt']; return steps(f'Next-address field: log₂ {n} = {nxt} bits.', f'Width = {ctrl} + {cond} + {nxt} = {ctrl + cond + nxt} bits.', f'Size = {n} × {ctrl + cond + nxt} = {ans(q)} bits.')
# ---------------- PDS
@reg('p_c_array')
def _(L, q):
    a, i, j, k, mode = L['a'], L['i'], L['j'], L['k'], L['mode']
    if mode == 'ptr': return steps(f'a = {a}; p = a + {i} points to a[{i}] = {a[i]}.', f'*(p + {j}) is the element {j} places further on: a[{i + j}] = {a[i + j]}.', f'a[{k}] = {a[k]}.', f'Printed value = {a[i + j]} + {a[k]} = {ans(q)}.')
    if mode == 'inc': return steps(f'a = {a}; p points to a[{i}] = {a[i]}.', f'(*p)++ changes a[{i}] from {a[i]} to {a[i] + 1}.', f'p++ moves p to a[{i + 1}] = {a[i + 1]}.', f'Printed value = *p + a[{i}] = {a[i + 1]} + {a[i] + 1} = {ans(q)}.')
    return steps(f'a = {a}; p = &a[{i}], q = &a[{i + j}].', f'q − p counts elements between them: {j}.', f'Printed value = {j} × a[{k}] = {j} × {a[k]} = {ans(q)}.')
@reg('p_c_static')
def _(L, q):
    start, step, calls = L['start'], L['step'], L['calls']; vals = [start + step * (i + 1) for i in range(calls)]
    return steps(f'The static variable c starts at {start} and is created only once.', 'Value returned by each call: ' + ', '.join(map(str, vals)) + '.', f'The loop adds them: {" + ".join(map(str, vals))} = {ans(q)}.')
@reg('p_recursion')
def _(L, q):
    a, b, n, base = L['a'], L['b'], L['n'], L['base']; calls = {}
    for m in range(0, n + 1): calls[m] = 1 if m <= base else 1 + calls[m - a if m - a >= 0 else 0] + calls[m - b if m - b >= 0 else 0]
    return steps(f'Let C(m) be the number of calls made by f(m), counting itself. For m ≤ {base}, C(m) = 1.', f'For larger m, C(m) = 1 + C(m − {a}) + C(m − {b}).', 'Values: ' + ', '.join(f'C({m}) = {calls[m]}' for m in range(n + 1)) + '.', f'So f({n}) causes {ans(q)} calls.')
@reg('p_bst_fig')
def _(L, q):
    keys, root, pre, post, ino, hgt, leaves = L['keys'], L['root'], L['pre'], L['post'], L['ino'], L['hgt'], L['leaves']
    return steps(f'Insert {", ".join(map(str, keys))} one by one; a smaller key goes left, a larger key goes right (this gives the figure).', f'Inorder (sorted): {ino(root)}. Preorder: {pre(root)}. Postorder: {post(root)}.', f'Height = {hgt(root)} edges; leaves = {leaves(root)}.', f'Answer: {q["options"][q["answer"]] if q["kind"] == "MCQ" else ans(q)}.')
@reg('p_heap')
def _(L, q):
    keys, kind, pos, h = L['keys'], L['kind'], L['pos'], L['h']; hh = []; tr = []
    for k in keys:
        hh.append(k); i = len(hh) - 1
        while i and ((hh[(i - 1) // 2] > hh[i]) if kind == 'min' else (hh[(i - 1) // 2] < hh[i])): hh[(i - 1) // 2], hh[i] = hh[i], hh[(i - 1) // 2]; i = (i - 1) // 2
        tr.append(f'insert {k}: {hh}')
    return steps(f'In a {kind}-heap the {"smallest" if kind == "min" else "largest"} key is at the root; insert at the end, then swap with the parent while the rule is broken.', '; '.join(tr) + '.', f'Index {pos} of the final array {h} holds {ans(q)}.')
@reg('p_stack_perm')
def _(L, q):
    out = []
    for text, t in L['pairs']:
        seq = [int(c) for c in text]; st = []; i = 1; ok = True; ops = []
        for x in seq:
            while (not st or st[-1] != x) and i <= 4: st.append(i); ops.append(f'push {i}'); i += 1
            if not st or st[-1] != x: ok = False; ops.append(f'cannot pop {x}: top is {st[-1] if st else "empty"}'); break
            st.pop(); ops.append(f'pop {x}')
        out.append(f'{text}: ' + ', '.join(ops) + ('. Possible.' if ok else '. Impossible.'))
    return steps(*out)
@reg('p_list')
def _(L, q):
    vals, m = L['vals'], L['m']; lst = list(reversed(vals)); kept = [v for v in lst if v % m]
    return steps(f'The array is {vals}. Inserting each at the FRONT gives the list {lst}.', f'Remove every node whose value is a multiple of {m}: {kept}.', 'Add position × value from the head: ' + ' + '.join(f'{i + 1}×{v}' for i, v in enumerate(kept)) + f' = {ans(q)}.')
@reg('p_rowmajor')
def _(L, q):
    r, c, es, base, i, j, lb, order = L['r'], L['c'], L['es'], L['base'], L['i'], L['j'], L['lb'], L['order']
    return steps(f'Row index from the start: {i} − {lb} = {i - lb}; column index: {j} − {lb} = {j - lb}.', (f'Row-major: offset = ({i - lb} × {c} + {j - lb}) elements = {(i - lb) * c + (j - lb)} elements.' if order == 'row-major' else f'Column-major: offset = ({j - lb} × {r} + {i - lb}) elements = {(j - lb) * r + (i - lb)} elements.'), f'Address = {base} + offset × {es} = {ans(q)}.')
@reg('p_byvalue')
def _(L, q):
    a, b, k = L['a'], L['b'], L['k']; x = a; bb = b; x += k; bb += x; a2 = a; y = bb; y += k; a2 += y
    return steps(f'Start: a = {a}, b = {b}.', f'f(a, &b): x is a copy of a ({a}); x becomes {a} + {k} = {a + k}; *y = b becomes {b} + {a + k} = {bb}.', f'f(b, &a): x is a copy of b ({bb}); x becomes {bb + k}; a becomes {a} + {bb + k} = {a2}.', f'Print a×100 + b = {a2}×100 + {bb} = {ans(q)}.')
# ---------------- Algorithms
@reg('a_dijkstra')
def _(L, q):
    dist, tgt = L['dist'], L['tgt']; nm = lambda i: chr(65 + i)
    return steps('Start with A at distance 0 and every other vertex at ∞.', 'Repeatedly settle the nearest unsettled vertex and relax its edges. Final shortest distances from A: ' + ', '.join(f'{nm(v)} = {d}' for v, d in sorted(dist.items())) + '.', f'The distance to {nm(tgt)} is {ans(q)}.')
@reg('a_mst')
def _(L, q):
    E, used, tot = L['E'], L['used'], L['tot']; nm = lambda i: chr(65 + i)
    return steps('Sort the edges by weight: ' + ', '.join(f'{nm(u)}{nm(v)}({w})' for (u, v), w in sorted(E.items(), key=lambda kv: kv[1])) + '.', 'Add each edge that does not close a cycle: ' + ', '.join(f'{nm(u)}{nm(v)}({E[(u, v)]})' for u, v in used) + '.', f'Total = {" + ".join(str(E[e]) for e in used)} = {tot}.')
@reg('a_huffman')
def _(L, q):
    f = L['f']; h = list(f); heapq.heapify(h); mer = []
    while len(h) > 1: a, b = heapq.heappop(h), heapq.heappop(h); mer.append(f'{a} + {b} = {a + b}'); heapq.heappush(h, a + b)
    return steps(f'Frequencies: {sorted(f)}.', 'Merge the two smallest repeatedly: ' + '; '.join(mer) + '.', f'The total cost is the sum of the merge results: {" + ".join(m.split("= ")[1] for m in mer)} = {ans(q)}.')
@reg('a_lcs')
def _(L, q):
    x, y, d = L['x'], L['y'], L['d']; i, j = len(x), len(y); out = []
    while i and j:
        if x[i - 1] == y[j - 1]: out.append(x[i - 1]); i -= 1; j -= 1
        elif d[i - 1][j] >= d[i][j - 1]: i -= 1
        else: j -= 1
    return steps(f'Build a table T[i][j] for the first i letters of {x} and first j letters of {y}.', 'If the letters match, T = diagonal + 1; otherwise T = max(above, left).', f'The bottom-right cell is {ans(q)}. One longest common subsequence is {"".join(reversed(out))}.')
@reg('a_knap')
def _(L, q):
    items, cap = L['items'], L['cap']; best = max((c for r in range(len(items) + 1) for c in itertools.combinations(items, r) if sum(w for w, _ in c) <= cap), key=lambda c: sum(v for _, v in c))
    return steps(f'Items (weight, value): {items}; capacity {cap}.', 'Check which subsets fit and compare their values (or fill a table over items and capacities).', f'The best subset is {list(best)} with total weight {sum(w for w, _ in best)} ≤ {cap} and value {ans(q)}.')
@reg('a_sortcmp')
def _(L, q):
    arr = L['arr']; a = list(arr); tr = []; tot = 0
    for i in range(1, len(a)):
        k = a[i]; j = i - 1; c = 0
        while j >= 0:
            c += 1
            if a[j] > k: a[j + 1] = a[j]; j -= 1
            else: break
        a[j + 1] = k; tot += c; tr.append(f'insert {k}: {c} comparison(s) → {a}')
    return steps(f'Array: {arr}; the first element is already a sorted part.', '; '.join(tr) + '.', f'Total comparisons = {ans(q)}.')
@reg('a_bfs_fig')
def _(L, q):
    dist, n, E = L['dist'], L['n'], L['E']; lv = {}
    for v, d in dist.items(): lv.setdefault(d, []).append(chr(65 + v))
    return steps(f'Edges: {", ".join(chr(65 + u) + chr(65 + v) for u, v in E)}.', 'BFS from A by levels: ' + '; '.join(f'level {d}: {sorted(vs)}' for d, vs in sorted(lv.items())) + '.', f'Answer: {ans(q)}.')
@reg('a_inversions')
def _(L, q):
    arr = L['arr']; pairs = [(arr[i], arr[j]) for i in range(len(arr)) for j in range(i + 1, len(arr)) if arr[i] > arr[j]]
    return steps(f'Array: {arr}.', f'An inversion is a pair in the wrong order. They are: {pairs}.', f'Each bubble-sort swap fixes exactly one inversion, so swaps = {ans(q)}.')
@reg('a_hash')
def _(L, q):
    m, keys, probe, t, place = L['m'], L['keys'], L['probe'], L['t'], L['place']
    return steps('Insert the keys in order; slot = (k mod ' + str(m) + ' + probe step) mod ' + str(m) + '.', 'Final slots: ' + ', '.join(f'{k}→{place[k]}' for k in keys) + '.', f'Table: {t}.', f'{L["ask"]} ends in slot {ans(q)}.')
@reg('a_growth')
def _(L, q):
    ch = L['ch']; vals = [(nm, f(60)) for nm, f in ch]
    return steps('Compare the functions at a large n, here n = 60 (or take logarithms).', ', '.join(f'{nm} ≈ {v:.3g}' for nm, v in vals) + '.', f'Sorted: {q["options"][q["answer"]]}.')
# ---------------- TOC
@reg('t_dfa')
def _(L, q):
    trans, acc, pairs = L['trans'], L['acc'], L['pairs']; out = [f'Accepting states: {["q" + str(s) for s in sorted(acc)]}.']
    for txt, _ in pairs:
        w = txt.split('"')[1]; s = 0; path = ['q0']
        for c in w: s = trans[(s, c)]; path.append(f'q{s}')
        out.append(f'“{w}”: ' + ' → '.join(path) + (' (accept)' if s in acc else ' (reject)') + '.')
    return steps(*out)
@reg('t_count_strings')
def _(L, q):
    al, pat, n = L['alpha'], L['pat'], L['n']; cnt = [sum(1 for w in itertools.product(al, repeat=k) if pat not in ''.join(w)) for k in range(1, n + 1)]
    return steps(f'Count the strings of each length that avoid “{pat}”.', 'Counts for lengths 1 to ' + str(n) + ': ' + ', '.join(map(str, cnt)) + '.', f'For length {n} the answer is {ans(q)}.')
@reg('t_min_states')
def _(L, q): pat = L['pat']; return steps(f'The DFA must remember how much of the pattern “{pat}” the input currently ends with: {len(pat) + 1} possibilities (0 to {len(pat)} letters matched).', f'Each possibility needs its own state and no two can be merged, so the minimal DFA has {ans(q)} states.')
@reg('t_tmsteps')
def _(L, q):
    w, steps_n = L['w'], ans(q); n = len(w) // 2
    return steps(f'Input {w}: {n} zeros followed by {n} ones.', f'Each round marks one 0 as X, sweeps right to the first unmarked 1, marks it Y and sweeps back left to the next 0.', f'After the zeros are used up the machine sweeps right over the Y symbols and the blank to accept.', f'Counting every transition gives {steps_n}.')
@reg('t_palin')
def _(L, q): n = L['n']; return steps(f'A palindrome of length {n} is fixed by its first ⌈{n}/2⌉ = {math.ceil(n / 2)} letters; the rest mirror them.', f'Each of those letters is a or b: 2^{math.ceil(n / 2)} = {ans(q)}.')
@reg('t_cnf')
def _(L, q): n = L['n']; return steps(f'To get {n} terminals from the start symbol using rules A → BC we need {n - 1} binary splits.', f'Each of the {n} terminals needs one rule A → a.', f'Total {n - 1} + {n} = {ans(q)} steps.')
# ---------------- Compiler
@reg('k_first_follow')
def _(L, q):
    first, follow, G, X, which, S = L['first'], L['follow'], L['G'], L['X'], L['which'], L['S']
    return steps('Rules: ' + '; '.join(f'{A} → ' + ' | '.join(' '.join(p) if p else 'ε' for p in P) for A, P in G.items()) + '.', 'FIRST sets: ' + '; '.join(f'FIRST({A}) = {sorted(first[A])}' for A in G) + '.', 'FOLLOW sets: ' + '; '.join(f'FOLLOW({A}) = {sorted(follow[A])}' for A in G) + '.', f'{which.upper()}({X}) = {sorted(S)}, which has {ans(q)} terminal(s) (not counting ε).')
@reg('k_tokens')
def _(L, q): return steps('Split the statement into tokens: ' + ' | '.join(L['toks']) + '.', f'That is {ans(q)} tokens.')
@reg('k_blocks')
def _(L, q): code, leaders = L['code'], L['leaders']; return steps('Leaders (first instructions of blocks): instruction 1, every jump target and every instruction after a jump.', f'Leaders here: {sorted(leaders)}.', f'Each leader starts a new block, so there are {ans(q)} basic blocks.')
@reg('k_scope')
def _(L, q): a, b, c, which = L['a'], L['b'], L['c'], L['which']; return steps(f'Calls: main → h (x = {c}) → g (x = {b}) → f, then h calls f again.', f'Static scoping: f always uses the global x = {a}, so it prints {a}, {a}.', f'Dynamic scoping: the first f uses the latest x on the call stack ({b} from g), the second f uses h’s x ({c}): {b}, {c}.', f'Under {which} scoping the output is {q["options"][q["answer"]]}.')
@reg('k_lr0items')
def _(L, q): gr = L['gr']; return steps('A rule with k right-hand symbols has k + 1 items.', 'Counts: ' + ', '.join(f'{l} → {" ".join(r)}: {len(r) + 1}' for l, r in gr) + ", plus S' → S: 2.", f'Total = {ans(q)}.')
@reg('k_sdd')
def _(L, q): return steps(f'Integer part: process the bits left to right with val = 2·val + bit.', f'Fractional part: add each bit × 2^(−position).', f'Total value = {ans(q)}.')
# ---------------- OS
@reg('o_pagerep')
def _(L, q):
    ref, n, pol = L['ref'], L['n'], L['pol']; fr = []; tr = []
    for i, r in enumerate(ref):
        if r in fr:
            if pol == 'LRU': fr.remove(r); fr.append(r)
            tr.append(f'{r}: hit {fr}'); continue
        evict = None
        if len(fr) == n:
            if pol == 'Optimal': fut = ref[i + 1:]; evict = max(fr, key=lambda x: fut.index(x) if x in fut else 10 ** 6); fr.remove(evict)
            else: evict = fr.pop(0)
        fr.append(r); tr.append(f'{r}: FAULT{f" (evict {evict})" if evict is not None else ""} {fr}')
    return steps(f'{pol} with {n} frames; reference string {" ".join(map(str, ref))}.', ' | '.join(tr) + '.', f'Faults = {ans(q)}.')
@reg('o_sem')
def _(L, q):
    s, ops = L['s'], L['ops']; v = s; bl = 0; tr = []
    for o in ops:
        if o == 'W':
            if v: v -= 1
            else: bl += 1
        else:
            if bl: bl -= 1
            else: v += 1
        tr.append(f'{o}→(value {v}, blocked {bl})')
    return steps(f'Start: value = {s}, blocked = 0.', 'After each operation: ' + ' '.join(tr) + '.', f'Blocked at the end = {ans(q)}.')
@reg('o_memalloc')
def _(L, q):
    holes, reqs, pol = L['holes'], L['reqs'], L['pol']; h = list(holes); tr = []
    for r in reqs:
        c = [i for i, x in enumerate(h) if x >= r]
        if not c: tr.append(f'{r}: no hole is big enough'); continue
        i = c[0] if pol == 'first fit' else min(c, key=lambda i: h[i]) if pol == 'best fit' else max(c, key=lambda i: h[i]); tr.append(f'{r}: placed in the {h[i]} KB hole'); h[i] -= r
    return steps(f'Holes: {holes}; policy: {pol}.', '; '.join(tr) + '.', f'Requests satisfied = {ans(q)}.')
@reg('o_disk')
def _(L, q):
    reqs, head, pol = L['reqs'], L['head'], L['pol']
    if pol == 'FCFS': order = reqs
    elif pol == 'SSTF':
        r = list(reqs); h = head; order = []
        while r: m = min(r, key=lambda x: abs(x - h)); order.append(m); h = m; r.remove(m)
    else:
        up = sorted(x for x in reqs if x >= head); dn = sorted((x for x in reqs if x < head), reverse=True); order = up + [199] + dn
    path = [head] + list(order); mv = [abs(a - b) for a, b in zip(path, path[1:])]
    return steps(f'Head at {head}. Service order under {pol.split(" (")[0]}: ' + ' → '.join(map(str, path)) + '.', 'Moves: ' + ' + '.join(map(str, mv)) + f' = {sum(mv)}.', f'Total head movement = {ans(q)} cylinders.')
@reg('o_fork')
def _(L, q): return steps('Each fork() makes every running process split in two.', {'loop': f'The loop runs fork() {L["k"]} times in every process, doubling each time: 2^{L["k"]} = {L["n"]} processes.', 'ifchild': 'The first fork gives 2 processes. Only the child of the second fork calls the third fork: 2 processes → 4, and 2 of them (the new children) fork again → 6.', 'nested': 'Three successive forks double the count three times: 2³ = 8.'}[L['form']], f'Every process prints once at the end, so "x" appears {ans(q)} times.')
@reg('o_sched')
def _(L, q):
    return steps('Processes (name, arrival, burst): ' + ', '.join(f'{p}({a},{b})' for p, a, b in L['ps']) + f'. Algorithm: {L["algo"]}' + (f', quantum {L["q"]}' if L['q'] else '') + '.', 'Completion times: ' + ', '.join(f'{p}={t}' for p, t in sorted(L['fin'].items())) + '.', 'Waiting = completion − arrival − burst: ' + ', '.join(f'{p}={L["fin"][p] - L["arr"][p] - L["bur"][p]}' for p in sorted(L['fin'])) + '.', f'Average = {sum(L["wt"])}/{L["n"]} = {ans(q)}.')
@reg('o_banker')
def _(L, q):
    return steps('Need = Max − Allocation, per process: ' + ', '.join(f'P{i}: {tuple(L["need"][i])}' for i in range(L['n'])) + f'. Available = {tuple(L["avail"])}.', ('A process whose need fits in Available can finish and return its allocation. Order found: ' + ', '.join(f'P{i}' for i in L['done']) + '.') if L['done'] else 'No process can finish with the available resources.', 'Safe state.' if L['safe'] else f'Only {["P" + str(i) for i in L["done"]]} can finish; the other processes can never get their needs: unsafe.')
@reg('o_inode')
def _(L, q):
    d, B, P, ppb, levels, blocks = L['d'], L['B'], L['P'], L['ppb'], L['levels'], L['blocks']
    return steps(f'Pointers per block = {B} ÷ {P} = {ppb}.', f'Data blocks = {d} direct + ' + ' + '.join(f'{ppb}^{k} = {ppb ** k}' for k in range(1, levels + 1)) + f' = {blocks}.', f'File size = {blocks} × {B // 1024} KB = {blocks * B // 1024} KB = {ans(q)} MB.')
@reg('o_dlmin')
def _(L, q): n, m = L['n'], L['m']; return steps(f'Worst case: every process holds {m - 1} units and needs one more.', f'That uses {n} × {m - 1} = {n * (m - 1)} units and is a deadlock.', (f'One more unit lets some process finish, so {n * (m - 1) + 1} units guarantee no deadlock.' if L['ask'] == 'safe' else f'So deadlock is possible with up to {n * (m - 1)} units.'))
@reg('o_pagetable')
def _(L, q):
    return steps('offset bits = log₂(page size); page-number bits = address bits − offset bits.', f'Here: {L["va"]} − {L["off"]} = {L["vpn"]} page-number bits, so 2^{L["vpn"]} entries.', f'Answer: {ans(q)}.')
# ---------------- Databases
@reg('b_sql')
def _(L, q):
    rows = L['rows']; from collections import Counter
    c = Counter(r[1] for r in rows); nn = sum(1 for r in rows if r[2] is not None)
    return steps(f'E has {len(rows)} rows. Rows per dept: {dict(c)}; non-NULL sal values: {nn}.', 'Evaluate the query: FROM and WHERE first, then GROUP BY and HAVING, then the aggregate (NULLs are skipped by COUNT(col) and never satisfy a comparison).', f'The query returns {ans(q)}.')
@reg('b_er')
def _(L, q): return steps(f'Entity sets: {L["e"]} tables.', f'Many-to-many relationships: {L["mn"]} extra tables.', f'Multivalued attributes: {L["multi"]} extra tables.', f'One-to-many relationships need no table (a foreign key on the many side).', f'Total = {L["e"]} + {L["mn"]} + {L["multi"]} = {ans(q)}.')
@reg('b_ra')
def _(L, q): return steps(f'|R| = {L["r"]}, |S| = {L["s"]}.', {'x': 'Every R tuple pairs with every S tuple: |R| × |S|.', 'union': 'The union has at most every tuple of both (no duplicates removed in the best case for size).', 'inter': 'A tuple must be in both relations, so at most the size of the smaller.', 'diff': 'R − S keeps R tuples not in S: at most all of R.', 'join': 'Each R tuple matches at most one S tuple (the primary key), so at most |R|.'}[L['op']], f'Answer: {ans(q)}.')
@reg('b_serial')
def _(L, q): return steps('Conflicting pairs (same item, different transactions, at least one write), earlier → later give the edges: ' + (', '.join(f'T{u}→T{v}' for u, v in sorted(L['edges'])) or 'none') + '.', ('There is a cycle in the precedence graph, so the schedule is NOT conflict serializable.' if L['c'] else 'The graph has no cycle, so a serial order exists: the schedule is conflict serializable.'))
@reg('b_keys')
def _(L, q):
    R, fds, ks = L['R'], L['fds'], L['ks']
    return steps('FDs: ' + '; '.join(f'{l} → {r}' for l, r in fds) + '.', 'Candidate keys (minimal sets with closure = all attributes): ' + ', '.join(''.join(k) for k in ks) + '.', ('Count the candidate keys: ' + str(len(ks)) + '.') if L['which'] == 'nkeys' else f'A superkey is any set that contains a candidate key: {ans(q)} of the {2 ** len(R) - 1} non-empty subsets.')
@reg('b_index')
def _(L, q): return steps(('Largest m with (m − 1)·key + m·pointer ≤ block: ' if L['which'] == 'order' else 'Records per block = ⌊block ÷ record⌋ (records do not span blocks), then blocks = ⌈records ÷ records per block⌉.'), f'Answer: {ans(q)}.')
@reg('b_btree')
def _(L, q): p, h = L['p'], L['h']; return steps(f'Level k holds at most {p}^(k−1) nodes, so the {h}-th level (the leaves) has at most {p}^{h - 1} = {p ** (h - 1)} nodes.', f'Each leaf holds at most {p - 1} keys.', f'Maximum keys = {p ** (h - 1)} × {p - 1} = {ans(q)}.')
# ---------------- Networks
@reg('n_lpm')
def _(L, q):
    net, dest = L['net'], L['dest']; import ipaddress
    ms = [(str(n[0]), n[1]) for n in net if ipaddress.ip_address(dest) in n[0]]
    return steps(f'Destination {dest}.', 'Prefixes that contain it: ' + ', '.join(f'{p} → {r}' for p, r in ms) + '.', f'The longest prefix wins: {L["m"]}.')
@reg('n_frag')
def _(L, q):
    mtu, total, data, per, n, last = L['mtu'], L['total'], L['data'], L['per'], L['n'], L['last']
    return steps(f'Data in the datagram = {total} − 20 header = {data} bytes.', f'Each fragment can carry at most {mtu} − 20 = {mtu - 20} bytes, rounded down to a multiple of 8: {per} bytes.', f'Fragments: {n - 1} full ones of {per} bytes and a last one of {last} bytes ({n} in all).', f'Offsets (in 8-byte units): ' + ', '.join(str(i * per // 8) for i in range(n)) + '.', f'Answer: {ans(q)}.')
@reg('n_handshake')
def _(L, q): return steps('SYN and FIN each use one sequence number; data uses one per byte.', {'synack': f'Client SYN has seq {L["x"]}, so the server acknowledges {L["x"]} + 1.', 'ack3': f'Server SYN+ACK has seq {L["y"]}, so the client acknowledges {L["y"]} + 1.', 'data': f'ACK = next byte expected = {L["x"]} + {L["ln"]}.'}[L['which']], f'Answer: {ans(q)}.')
@reg('n_http')
def _(L, q): obj, mode, n = L['obj'], L['mode'], L['n']; return steps(f'There are {n} objects in total (1 base + {obj}).', {'nonpersist': f'Each object needs a new connection (1 RTT) plus the request (1 RTT): 2 × {n}.', 'persist': f'1 RTT to open the connection, then 1 RTT per object: 1 + {n}.', 'pipeline': '1 RTT to connect, 1 RTT for the base file, 1 RTT for all embedded objects together: 3.'}[mode], f'Total = {ans(q)} RTT.')
@reg('n_csma')
def _(L, q): bw, d = L['bw'], L['d']; return steps(f'Round-trip propagation time = 2 × {d} / 2×10⁸ = {2 * d / 2e8 * 1e6:g} µs.', f'The frame must last at least that long: {2 * d / 2e8 * 1e6:g} µs × {bw} Mbps = {L["bits"]:g} bits.', f'In bytes: {L["bits"]:g} / 8 = {ans(q)}.')
@reg('n_dns')
def _(L, q): return steps(f'Host ↔ resolver: {L["rl"]} ms.', {'none': f'Plus root {L["root"]} + TLD {L["tld"]} + authoritative {L["auth"]}.', 'root': f'The root answer is cached, so only TLD {L["tld"]} + authoritative {L["auth"]}.', 'tld': f'The TLD answer is cached, so only the authoritative server {L["auth"]}.'}[L['cached']], f'Total = {ans(q)} ms.')
@reg('n_dv_fig')
def _(L, q): return steps(f'Each round, every router combines its neighbours’ vectors with the link costs, so after k rounds it knows the cheapest path that uses at most k links.', f'After {L["rounds"]} round(s), A’s vector is {L["D"]} (A, B, C, … in order; 999999999 = unknown).', f'Answer for router {chr(65 + L["tgt"])}: {ans(q)}.')
@reg('n_tcp')
def _(L, q): return steps(f'cwnd at the start of rounds 1 to {L["rounds"]}: {L["hist"]}.', f'Slow start doubles up to ssthresh ({L["ss0"]}), then grows by 1 per round; the timeout at the end of round {L["loss"]} sets ssthresh = {L["ss"]} and cwnd = 1.', f'At the start of round {L["target"]}: {ans(q)}.')
@reg('n_tcpthru')
def _(L, q): W, rtt, bw, rate = L['W'], L['rtt'], L['bw'], L['rate']; return steps(f'One window per RTT: {W} KB × 8 × 1024 = {W * 8 * 1024} bits per {rtt} ms = {rate:.3f} Mbps.', f'The link allows {bw} Mbps, so the connection gets min({rate:.3f}, {bw}) = {min(rate, bw):.3f} Mbps.', ('Answer ' if L['ask'] == 'rate' else 'Utilisation = that rate ÷ bandwidth, as a percentage: ') + f'{ans(q)}.')
@reg('n_switch')
def _(L, q): return steps(f'Packet size {L["M"] if L["mode"] == "whole" else L["L"]} bits; link rate {L["R"] / 1e6:g} Mbps.', (f'Each link needs {L["M"] / L["R"] * 1000:g} ms to send the whole packet, and there are {L["k"]} links.' if L['mode'] == 'whole' else f'One packet takes {L["L"] / L["R"] * 1000:g} ms per link. The pipeline needs N + k − 1 = {L["N"]} + {L["k"]} − 1 = {L["N"] + L["k"] - 1} packet-times.'), f'Total = {ans(q)} ms.')
@reg('n_subnet')
def _(L, q): net, plen, which = L['net'], L['plen'], L['which']; return steps(f'/{plen} leaves {32 - plen} host bits: block size {net.num_addresses}.', f'The subnet containing the address is {net}.', f'Network address {net.network_address}, broadcast {net.broadcast_address}, usable hosts {net.num_addresses - 2}.', f'Answer: {q["options"][q["answer"]] if q["kind"] == "MCQ" else ans(q)}.')
@reg('n_crc')
def _(L, q): g, data, rem = L['g'], L['data'], L['rem']; return steps(f'Generator {g} has {len(g)} bits, so append {len(g) - 1} zeros: {data + "0" * (len(g) - 1)}.', 'Divide by the generator using XOR (no borrowing): whenever the leading bit is 1, XOR the generator in; then shift.', f'The remainder is {rem}, which becomes the CRC.')
# ---------------- Aptitude
@reg('q_speed')
def _(L, q): v1, v2 = L['v1'], L['v2']; return steps(f'Take the one-way distance as d. Time out = d/{v1}, time back = d/{v2}.', f'Average speed = 2d / (d/{v1} + d/{v2}) = 2·{v1}·{v2} / ({v1} + {v2}) = {2 * v1 * v2} / {v1 + v2}.', f'= {ans(q)} km/h.')
@reg('q_series')
def _(L, q): seq = L['seq']; d = [b - a for a, b in zip(seq, seq[1:])]; r = [b / a for a, b in zip(seq, seq[1:])]; return steps(f'Differences: {d}. Ratios: {[round(x, 2) for x in r]}.', {'ap': 'The differences are constant, so add the same amount again.', 'gp': 'The ratios are constant, so multiply by the same number again.', 'sq': 'The terms are consecutive squares, so take the next square.'}[L['kind']], f'Next term = {ans(q)}.')
@reg('q_verbal')
def _(L, q):
    rules = {'its': 'its (no apostrophe) is the possessive of "it"; "it\'s" means "it is".', 'is': '"Neither" is singular, so the verb is singular.', 'to': 'We say "senior to", not "senior than".', 'was': '"The experiment" is singular and the sentence is in the past.', 'since': '"Since" goes with a starting point in time (2019); "for" goes with a length of time.', 'were': 'In a hypothetical "if" clause we use the subjunctive "were".', 'has': '"Each" is singular, so the verb is "has".', 'mood': 'After "my" we need a noun.'}
    return steps(f'The correct word is “{L["r"]}”.', rules[L['r']], 'The other options break that rule.')
@reg('q_percent')
def _(L, q): a, b, up = L['a'], L['b'], L['up']; return steps(f'A {"rise" if up else "fall"} of {a}% multiplies the price by {L["f1"]:g}.', f'A fall of {b}% multiplies it by {1 - b / 100:g}.', f'Overall factor = {L["f1"]:g} × {1 - b / 100:g} = {L["net"]:.4f}.', f'Change = {L["net"]:.4f} − 1 = {L["net"] - 1:+.4f} = {ans(q)}%.')

# ---------------- machine-readable data kept with figure questions, so tests can recompute the answer with a different algorithm
from common import DATA
def data(name):
    def d(fn): DATA[name] = fn; return fn
    return d
@data('a_dijkstra')
def _(L): return {'n': L['n'], 'E': [[u, v, w] for (u, v), w in L['E'].items()], 'tgt': L['tgt']}
@data('a_mst')
def _(L): return {'n': L['n'], 'E': [[u, v, w] for (u, v), w in L['E'].items()]}
@data('a_bfs_fig')
def _(L): return {'n': L['n'], 'E': [list(e) for e in L['E']], 'which': L['which'], 'd': L.get('d')}
@data('m_graph_fig')
def _(L): return {'n': L['n'], 'E': [list(e) for e in L['E']], 'which': L['which']}
@data('m_euler_fig')
def _(L): return {'n': L['n'], 'E': [list(e) for e in L['E']]}
@data('n_dv_fig')
def _(L): return {'n': L['n'], 'E': [[u, v, w] for (u, v), w in L['E'].items()], 'rounds': L['rounds'], 'tgt': L['tgt']}
@data('d_kmap')
def _(L): return {'ones': L['ones'], 'which': L['which']}
@data('p_bst_fig')
def _(L): return {'keys': L['keys'], 'which': L['which']}
@data('c_pipe_fig')
def _(L): return {'d': L['d'], 'lat': L['lat'], 'n': L['n']}
@data('t_dfa')
def _(L): return {'n': L['n'], 'trans': [[s, c, t] for (s, c), t in L['trans'].items()], 'acc': sorted(L['acc'])}
@data('b_serial')
def _(L): return {'seq': [[t, a, x] for t, a, x in L['seq']]}
@data('o_sched')
def _(L): return {'ps': L['ps'], 'algo': L['algo'], 'q': L['q']}
@data('c_hazard')
def _(L): return {'ins': [[d, s] for d, s in L['ins']]}
@data('k_first_follow')
def _(L): return {'G': L['G'], 'start': L['start'], 'X': L['X'], 'which': L['which']}
@data('b_nf')
def _(L): return {'R': L['R'], 'fds': L['fds']}
@data('b_keys')
def _(L): return {'R': L['R'], 'fds': L['fds'], 'which': L['which']}
@data('o_banker')
def _(L): return {'alloc': L['alloc'], 'mx': L['mx'], 'avail': L['avail']}
@data('c_dm_hits')
def _(L): return {'L': L['L'], 'seq': L['seq']}
@data('n_lpm')
def _(L): return {'table': [[str(n[0]), n[1]] for n in L['net']], 'dest': L['dest']}
