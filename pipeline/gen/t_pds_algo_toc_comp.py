import itertools, math, random, subprocess, tempfile, os, heapq
from fractions import Fraction as F
from common import *

def run_c(src):
    d = tempfile.mkdtemp(); f = os.path.join(d, 'p.c'); open(f, 'w').write(src)
    subprocess.run(['gcc', '-w', '-o', os.path.join(d, 'p'), f], check=True, capture_output=True)
    return subprocess.run([os.path.join(d, 'p')], capture_output=True, text=True, timeout=5).stdout

# ======================= PROGRAMMING AND DATA STRUCTURES
@template('PDS', 'C programming (pointers, recursion, output)')
def p_c_array(rng):
    n = rng.randint(5, 7); a = [rng.randint(1, 20) for _ in range(n)]; i, j, k = rng.randint(0, 2), rng.randint(1, 3), rng.randint(0, n - 1)
    mode = rng.choice(['ptr', 'inc', 'diff'])
    body = {'ptr': f'int *p = a + {i};\n    printf("%d", *(p + {j}) + a[{k}]);',
            'inc': f'int *p = a + {i};\n    (*p)++;\n    p++;\n    printf("%d", *p + a[{i}]);',
            'diff': f'int *p = &a[{i}], *q = &a[{i + j}];\n    printf("%d", (int)(q - p) * a[{k}]);'}[mode]
    src = f'#include <stdio.h>\nint main() {{\n    int a[] = {{{", ".join(map(str, a))}}};\n    {body}\n    return 0;\n}}'
    out = int(run_c(src))
    return nat(f'What does this C program print?\n```c\n{src}\n```', out, 'Draw the array, mark where each pointer points, and apply the statements one at a time. (Checked by compiling and running the program.)')

@template('PDS', 'C programming (pointers, recursion, output)')
def p_c_static(rng):
    start, step, calls = rng.randint(0, 3), rng.randint(1, 4), rng.randint(3, 5)
    src = f'#include <stdio.h>\nint f() {{\n    static int c = {start};\n    c += {step};\n    return c;\n}}\nint main() {{\n    int s = 0;\n    for (int i = 0; i < {calls}; i++) s += f();\n    printf("%d", s);\n    return 0;\n}}'
    return nat(f'What does this C program print?\n```c\n{src}\n```', int(run_c(src)), 'A static local variable is created once and keeps its value between calls: write the value after each call and add them up.')

@template('PDS', 'Recursion')
def p_recursion(rng):
    a, b = rng.choice([(1, 2), (1, 3), (2, 3), (1, 4)]); n = rng.randint(6, 9); base = rng.randint(1, 2)
    src = f'#include <stdio.h>\nint calls = 0;\nint f(int n) {{\n    calls++;\n    if (n <= {base}) return 1;\n    return f(n - {a}) + f(n - {b});\n}}\nint main() {{\n    f({n});\n    printf("%d", calls);\n    return 0;\n}}'
    return nat(f'How many times is f called (including the first call) by this program?\n```c\n{src}\n```', int(run_c(src)), 'Draw the call tree: each call with n above the base case makes two more calls. Count all the nodes. (Verified by running the program.)')

def _bst_insert(root, k):
    if root is None: return [k, None, None]
    if k < root[0]: root[1] = _bst_insert(root[1], k)
    else: root[2] = _bst_insert(root[2], k)
    return root
def _tree_svg(root):
    pos = {}; cnt = [0]
    def lay(n, d):
        if n is None: return
        lay(n[1], d + 1); pos[id(n)] = (cnt[0], d); cnt[0] += 1; lay(n[2], d + 1)
    lay(root, 0); b = ''; mx = max(d for _, d in pos.values())
    def edges(n):
        s = ''
        for c in (n[1], n[2]):
            if c: s += line(30 + pos[id(n)][0] * 40, 25 + pos[id(n)][1] * 50, 30 + pos[id(c)][0] * 40, 25 + pos[id(c)][1] * 50) + edges(c)
        return s
    def nodes(n):
        if n is None: return ''
        return node(30 + pos[id(n)][0] * 40, 25 + pos[id(n)][1] * 50, n[0], 15) + nodes(n[1]) + nodes(n[2])
    return svg(60 + cnt[0] * 40, 50 + mx * 50, edges(root) + nodes(root))
@template('PDS', 'Trees, BST, heaps')
def p_bst_fig(rng):
    keys = rng.sample(range(1, 60), rng.randint(6, 8)); root = None
    for k in keys: root = _bst_insert(root, k)
    pre = lambda n: [] if not n else [n[0]] + pre(n[1]) + pre(n[2])
    post = lambda n: [] if not n else post(n[1]) + post(n[2]) + [n[0]]
    ino = lambda n: [] if not n else ino(n[1]) + [n[0]] + ino(n[2])
    hgt = lambda n: -1 if not n else 1 + max(hgt(n[1]), hgt(n[2])); leaves = lambda n: 0 if not n else (1 if not n[1] and not n[2] else leaves(n[1]) + leaves(n[2]))
    fig = _tree_svg(root); seq = ', '.join(map(str, keys)); which = rng.choice(['h', 'l', 'post', 'pre'])
    head = f'The keys {seq} are inserted, in this order, into an empty binary search tree (smaller keys go left). The figure shows the result.'
    if which == 'h': return nat(head + ' What is the height of the tree (the number of edges on the longest root-to-leaf path)?', hgt(root), 'Count edges, not nodes, on the longest downward path.', svg=fig)
    if which == 'l': return nat(head + ' How many leaf nodes does it have?', leaves(root), 'A leaf has no children.', svg=fig)
    r = post(root) if which == 'post' else pre(root); name = 'postorder' if which == 'post' else 'preorder'
    wrong = [x for x in [post(root), pre(root), ino(root), list(reversed(post(root)))] if x != r][:3]
    return mcq(head + f' Which sequence is the {name} traversal?', ', '.join(map(str, r)), [', '.join(map(str, w)) for w in wrong], f'{name}: ' + ('left, right, root' if which == 'post' else 'root, left, right') + '.', svg=fig, rng=rng)

@template('PDS', 'Trees, BST, heaps')
def p_heap(rng):
    keys = rng.sample(range(1, 50), rng.randint(5, 7)); kind = rng.choice(['min', 'max']); h = []
    for k in keys:
        h.append(k); i = len(h) - 1
        while i and ((h[(i - 1) // 2] > h[i]) if kind == 'min' else (h[(i - 1) // 2] < h[i])): h[(i - 1) // 2], h[i] = h[i], h[(i - 1) // 2]; i = (i - 1) // 2
    pos = rng.randint(2, len(h))
    return nat(f'The keys {", ".join(map(str, keys))} are inserted one at a time into an initially empty {kind}-heap stored in an array with indices starting at 1. What is stored at index {pos} after all insertions?', h[pos - 1], f'Insert each key at the end and swap it with its parent while the heap rule is violated. Final array: {h}.')

@template('PDS', 'Stacks & queues')
def p_stack_perm(rng):
    n = 4
    def valid(seq):
        st = []; i = 1
        for x in seq:
            while (not st or st[-1] != x) and i <= n: st.append(i); i += 1
            if not st or st[-1] != x: return False
            st.pop()
        return True
    allp = list(itertools.permutations(range(1, n + 1))); good = [p for p in allp if valid(p)]; bad = [p for p in allp if not valid(p)]
    pairs = [(''.join(map(str, p)), True) for p in rng.sample(good, rng.randint(1, 3))]
    pairs += [(''.join(map(str, p)), False) for p in rng.sample(bad, 4 - len(pairs))]
    return msq('The numbers 1, 2, 3, 4 are pushed onto a stack in this order, and pops may be done at any time. Which of these sequences can be the order in which they are popped?', pairs, f'There are {len(good)} possible pop orders for 4 items (the Catalan number). A sequence is possible if you can make it by pushing in order and popping exactly when needed.', rng=rng)

# ======================= ALGORITHMS
@template('Algorithms', 'Asymptotics & recurrences')
def a_master(rng):
    a, b, c = rng.choice([(1, 2, 0), (2, 2, 1), (4, 2, 1), (8, 2, 2), (2, 2, 0), (3, 2, 1), (4, 2, 2), (9, 3, 2), (2, 4, 1), (1, 2, 1)]); lg = math.log(a, b)
    if abs(c - lg) < 1e-9: ans = f'Θ(n^{c} log n)' if c not in (0,) else 'Θ(log n)'; ans = ans.replace('n^1 ', 'n ').replace('n^0 ', '')
    elif c < lg:
        e = round(lg, 3); ans = f'Θ(n^{int(e) if e == int(e) else e})'
    else: ans = f'Θ(n^{c})'.replace('n^1)', 'n)')
    def norm(x): return x.replace('n^1)', 'n)').replace('n^1 ', 'n ')
    ans = norm(ans); pool = ['Θ(n)', 'Θ(n log n)', 'Θ(n²)', 'Θ(log n)', 'Θ(n² log n)', 'Θ(n³)', 'Θ(n^1.585)']
    ans = ans.replace('n^2', 'n²').replace('n^3', 'n³'); 
    if ans not in pool: pool.append(ans)
    return mcq(f'Solve the recurrence T(n) = {a}·T(n/{b}) + n^{c} for n > 1 (T(1) = 1) using the master theorem.'.replace('n^0', '1').replace('n^1', 'n'), ans, [x for x in pool if x != ans], f'Compare n^(log_b a) = n^{lg:.3g} with the extra work n^{c}; the bigger one wins, and if they are equal multiply by log n.', rng=rng)

@template('Algorithms', 'Hashing')
def a_hash(rng):
    m = rng.choice([7, 9, 11, 13]); keys = rng.sample(range(10, 100), rng.randint(5, 7)); t = [None] * m; probe = rng.choice(['linear', 'quadratic'])
    place = {}
    for k in keys:
        for i in range(m):
            s = (k % m + (i if probe == 'linear' else i * i)) % m
            if t[s] is None: t[s] = k; place[k] = s; break
        else: return a_hash(rng)
    ask = rng.choice(keys[2:])
    return nat(f'A hash table has {m} slots (0 to {m-1}) and h(k) = k mod {m}. Collisions use {probe} probing: the i-th probe is (h(k) + {"i" if probe=="linear" else "i²"}) mod {m}. The keys {", ".join(map(str, keys))} are inserted in this order. In which slot does {ask} end up?', place[ask], f'Final table: {t}. Probe 0, 1, 2, … until an empty slot is found.')

def _rand_weighted_graph(rng, n, extra):
    edges = {(i, i + 1): rng.randint(1, 9) for i in range(n - 1)}
    allp = [p for p in itertools.combinations(range(n), 2) if p not in edges]
    for p in rng.sample(allp, min(extra, len(allp))): edges[p] = rng.randint(1, 9)
    return edges
@template('Algorithms', 'Graph traversal & shortest paths')
def a_dijkstra(rng):
    n = rng.choice([5, 6]); E = _rand_weighted_graph(rng, n, rng.randint(2, 4)); adj = {i: [] for i in range(n)}
    for (u, v), w in E.items(): adj[u].append((v, w)); adj[v].append((u, w))
    dist = {0: 0}; pq = [(0, 0)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, 1e9): continue
        for v, w in adj[u]:
            if d + w < dist.get(v, 1e9): dist[v] = d + w; heapq.heappush(pq, (d + w, v))
    tgt = rng.randint(2, n - 1)
    return nat(f'In the weighted undirected graph in the figure, what is the length of a shortest path from A to {chr(65+tgt)}?', dist[tgt], 'Dijkstra: keep a distance for every vertex, repeatedly settle the closest unsettled vertex and relax its edges.', svg=graph_svg(n, list(E), weights=E))

@template('Algorithms', 'Greedy & MST')
def a_mst(rng):
    n = rng.choice([5, 6]); E = _rand_weighted_graph(rng, n, rng.randint(3, 5)); par = list(range(n))
    def f(x):
        while par[x] != x: x = par[x]
        return x
    tot = 0; used = []
    for (u, v), w in sorted(E.items(), key=lambda kv: kv[1]):
        if f(u) != f(v): par[f(u)] = f(v); tot += w; used.append((u, v))
    return nat('What is the total weight of a minimum spanning tree of the weighted graph in the figure?', tot, 'Kruskal: sort the edges by weight and add each edge that does not close a cycle, until n − 1 edges are chosen.', svg=graph_svg(n, list(E), weights=E))

@template('Algorithms', 'Greedy & MST')
def a_huffman(rng):
    f = [rng.randint(2, 30) for _ in range(rng.randint(5, 7))]; h = list(f); heapq.heapify(h); tot = 0
    while len(h) > 1: a, b = heapq.heappop(h), heapq.heappop(h); tot += a + b; heapq.heappush(h, a + b)
    return nat(f'Characters have frequencies {", ".join(map(str, f))}. What is the total number of bits in the Huffman encoding of the whole text (sum over characters of frequency × code length)?', tot, 'Repeatedly merge the two smallest weights; the answer is the sum of all merge results.')

@template('Algorithms', 'Dynamic programming')
def a_lcs(rng):
    x = ''.join(rng.choice('ABCD') for _ in range(rng.randint(6, 8))); y = ''.join(rng.choice('ABCD') for _ in range(rng.randint(6, 8)))
    d = [[0] * (len(y) + 1) for _ in range(len(x) + 1)]
    for i in range(1, len(x) + 1):
        for j in range(1, len(y) + 1): d[i][j] = d[i - 1][j - 1] + 1 if x[i - 1] == y[j - 1] else max(d[i - 1][j], d[i][j - 1])
    return nat(f'What is the length of a longest common subsequence of {x} and {y}?', d[-1][-1], 'Fill a table: if the letters match, take the diagonal + 1, otherwise the larger of the cell above and the cell to the left.')

@template('Algorithms', 'Dynamic programming')
def a_knap(rng):
    items = [(rng.randint(1, 6), rng.randint(2, 15)) for _ in range(rng.randint(4, 5))]; cap = rng.randint(7, 12)
    best = max(sum(v for _, v in c) for r in range(len(items) + 1) for c in itertools.combinations(items, r) if sum(w for w, _ in c) <= cap)
    return nat(f'0/1 knapsack with capacity {cap}. Items as (weight, value): {", ".join(map(str, items))}. What is the maximum total value?', best, 'Dynamic programming over (item, remaining capacity), or try every subset for a small instance.')

@template('Algorithms', 'Sorting, searching & data-structure ops')
def a_sortcmp(rng):
    arr = rng.sample(range(1, 30), rng.randint(6, 8)); a = list(arr); cmp = 0; sw = 0
    for i in range(1, len(a)):
        k = a[i]; j = i - 1
        while j >= 0:
            cmp += 1
            if a[j] > k: a[j + 1] = a[j]; j -= 1; sw += 1
            else: break
        a[j + 1] = k
    return nat(f'Insertion sort is run on the array {arr}. Counting each comparison of the key with an element of the sorted part, how many key comparisons are made?', cmp, 'For each element, compare with the sorted elements from right to left until you find one that is not larger (or run out).')

# ======================= THEORY OF COMPUTATION
def _dfa_svg(states, trans, start, accept, alpha):
    n = states; R = 80; cx = 130; cy = 110; pos = {i: (cx + R * math.cos(2 * math.pi * i / n - math.pi / 2), cy + R * math.sin(2 * math.pi * i / n - math.pi / 2)) for i in range(n)}
    body = ARROW; drawn = {}
    for (s, c), t in trans.items(): drawn.setdefault((s, t), []).append(c)
    for (s, t), cs in drawn.items():
        (x1, y1), (x2, y2) = pos[s], pos[t]
        if s == t: body += f'<path d="M{x1-8} {y1-16} C{x1-30} {y1-50} {x1+30} {y1-50} {x1+8} {y1-16}" fill="none" stroke="#555" marker-end="url(#a)"/>' + text(x1, y1 - 46, ','.join(cs), size=12, color='#b02a00')
        else:
            d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d; off = 7 if (t, s) in drawn else 0
            ox, oy = -uy * off, ux * off
            body += line(x1 + ux * 17 + ox, y1 + uy * 17 + oy, x2 - ux * 19 + ox, y2 - uy * 19 + oy, arrow=True) + text((x1 + x2) / 2 + ox * 2.2, (y1 + y2) / 2 + oy * 2.2, ','.join(cs), size=12, color='#b02a00')
    for i in range(n): body += node(pos[i][0], pos[i][1], f'q{i}', dbl=i in accept)
    sx, sy = pos[start]; body += line(sx - 42, sy, sx - 18, sy, arrow=True)
    return svg(260, 220, body)
@template('TOC', 'Regular languages, DFA/NFA, regex')
def t_dfa(rng):
    while True:
        n = rng.choice([3, 3, 4]); alpha = 'ab'; trans = {(s, c): rng.randrange(n) for s in range(n) for c in alpha}; acc = {i for i in range(n) if rng.random() < .4}
        if not acc or len(acc) == n: continue
        reach = {0}; st = [0]
        while st:
            x = st.pop()
            for c in alpha:
                y = trans[(x, c)]
                if y not in reach: reach.add(y); st.append(y)
        if len(reach) < n: continue
        def run(w):
            s = 0
            for c in w: s = trans[(s, c)]
            return s in acc
        words = [''.join(rng.choice(alpha) for _ in range(rng.randint(2, 5))) for _ in range(12)]; words = list(dict.fromkeys(words))
        yes = [w for w in words if run(w)]; no = [w for w in words if not run(w)]
        if len(yes) >= 1 and len(no) >= 2: break
    k = rng.randint(1, min(3, len(yes))); pairs = [(f'"{w}" is accepted', True) for w in yes[:k]] + [(f'"{w}" is accepted', False) for w in no[:4 - k]]
    if len(pairs) < 4: return t_dfa(rng)
    return msq('The figure shows a DFA over {a, b} with start state q0 (arrow in) and accepting states drawn with a double circle. Which of these strings does it accept?', pairs, 'Start at q0 and follow one arrow per letter; accept if you finish in a double-circled state.', svg=_dfa_svg(n, trans, 0, acc, alpha), rng=rng)

@template('TOC', 'Regular languages, DFA/NFA, regex')
def t_count_strings(rng):
    alpha = rng.choice(['ab', '01']); pat = ''.join(rng.choice(alpha) for _ in range(rng.choice([2, 2, 3]))); n = rng.randint(5, 8)
    v = sum(1 for w in itertools.product(alpha, repeat=n) if pat not in ''.join(w))
    return nat(f'How many strings of length {n} over {{{", ".join(alpha)}}} do NOT contain "{pat}" as a substring?', v, 'Build the recurrence from a small DFA that tracks how much of the pattern has been matched, or enumerate small lengths and spot the pattern. (Verified by brute force.)')

@template('TOC', 'Regular languages, DFA/NFA, regex')
def t_min_states(rng):
    alpha = rng.choice(['ab', '01']); pat = ''.join(rng.choice(alpha) for _ in range(rng.randint(2, 4)))
    return nat(f'What is the number of states in the minimal DFA over {{{", ".join(alpha)}}} that accepts exactly the strings ending with "{pat}"?', len(pat) + 1, 'The DFA only has to remember the longest suffix of the input that is a prefix of the pattern: lengths 0 to |pattern|, so |pattern| + 1 states.')

FACTS_TOC = [('Regular languages are closed under complement', True), ('Context-free languages are closed under intersection', False), ('Context-free languages are closed under union', True), ('The halting problem is decidable', False),
             ('{aⁿbⁿ : n ≥ 0} is regular', False), ('{aⁿbⁿ : n ≥ 0} is context-free', True), ('Every regular language is context-free', True), ('Every NFA has an equivalent DFA', True),
             ('Deciding whether a context-free grammar is ambiguous is decidable', False), ('{aⁿbⁿcⁿ : n ≥ 0} is context-free', False), ('Deterministic and nondeterministic PDAs accept the same languages', False),
             ('Recursive (decidable) languages are closed under complement', True), ('Regular languages are closed under reversal', True), ('Emptiness of a context-free language is decidable', True),
             ('The intersection of a context-free language and a regular language is context-free', True), ('Any finite language is regular', True)]
def _fact_template(bank, subj, topic, qtext, expl):
    def f(rng):
        for _ in range(50):
            ch = rng.sample(bank, 4)
            if any(t for _, t in ch) and not all(t for _, t in ch): return msq(qtext, ch, expl, rng=rng)
    return f
def _reg(name, subj, topic, bank, qtext, expl, level='F'):
    from common import REGISTRY
    fn = _fact_template(bank, subj, topic, qtext, expl); fn.__name__ = name; REGISTRY.append((name, subj, topic, level, fn))
_reg('t_facts', 'TOC', 'Pumping lemma & closure properties', FACTS_TOC, 'Which of the following statements are TRUE?', 'Closure and decidability facts to memorise: regular ⊂ context-free ⊂ decidable ⊂ recognisable. Regular is closed under everything standard; CFLs are closed under union, concatenation, star and reversal but not intersection or complement.')

# ======================= COMPILER DESIGN
GRAMMARS = [
 {'S': [['A', 'B']], 'A': [['a', 'A'], []], 'B': [['b', 'B'], ['c']]},
 {'E': [['T', 'X']], 'X': [['+', 'T', 'X'], []], 'T': [['id'], ['(', 'E', ')']]},
 {'S': [['a', 'S', 'b'], ['A']], 'A': [['c', 'A'], []]},
 {'S': [['A', 'a'], ['b']], 'A': [['b', 'A2'], ['c']], 'A2': [['d'], []]},
 {'S': [['A', 'B', 'C']], 'A': [['a'], []], 'B': [['b'], []], 'C': [['c'], ['d']]},
]
def first_follow(G, start):
    NT = set(G); first = {x: set() for x in NT}; nullable = set()
    ch = True
    while ch:
        ch = False
        for A, prods in G.items():
            for p in prods:
                if all(s in nullable for s in p) and A not in nullable: nullable.add(A); ch = True
                for s in p:
                    add = first[s] if s in NT else {s}
                    if not add <= first[A]: first[A] |= add; ch = True
                    if s not in nullable: break
    follow = {x: set() for x in NT}; follow[start].add('$'); ch = True
    while ch:
        ch = False
        for A, prods in G.items():
            for p in prods:
                for i, s in enumerate(p):
                    if s in NT:
                        trailer = set(); allnull = True
                        for t in p[i + 1:]:
                            trailer |= (first[t] if t in NT else {t})
                            if t not in nullable: allnull = False; break
                        if allnull: trailer |= follow[A]
                        if not trailer <= follow[s]: follow[s] |= trailer; ch = True
    return first, follow, nullable
@template('Compiler', 'Parsing (LL/LR/FIRST/FOLLOW)')
def k_first_follow(rng):
    G = rng.choice(GRAMMARS); start = next(iter(G)); first, follow, nullable = first_follow(G, start); X = rng.choice(list(G))
    which = rng.choice(['first', 'follow']); S = first[X] if which == 'first' else follow[X]
    rules = '\n'.join(f'{A} → ' + ' | '.join(' '.join(p) if p else 'ε' for p in P) for A, P in G.items())
    cnt = len(S - {'ε'})
    return nat(f'Consider the grammar (start symbol {start}; lower-case words and symbols are terminals):\n```\n{rules}\n```\nHow many terminals (counting $ if it appears, not counting ε) are in {which.upper()}({X})?', cnt, f'{which.upper()}({X}) = {sorted(S)}. FIRST looks at what a derivation can start with; FOLLOW looks at what can come right after {X}, and includes $ for the start symbol.')

@template('Compiler', 'Intermediate code, optimisation, data flow')
def k_blocks(rng):
    n = rng.randint(9, 13); code = []; targets = set(); jumps = set()
    for i in range(1, n + 1):
        r = rng.random()
        if r < .18 and i < n: t = rng.randint(1, n); code.append(f'if x{i%3} < {rng.randint(1,9)} goto {t}'); targets.add(t); jumps.add(i)
        elif r < .26 and i < n: t = rng.randint(1, n); code.append(f'goto {t}'); targets.add(t); jumps.add(i)
        else: code.append(f't{i} = x{i%3} + {rng.randint(1,9)}')
    leaders = {1} | targets | {i + 1 for i in jumps if i + 1 <= n}
    src = '\n'.join(f'{i}: {c}' for i, c in enumerate(code, 1))
    return nat(f'How many basic blocks does this three-address code split into?\n```\n{src}\n```', len(leaders), f'Leaders: the first instruction, every jump target and every instruction right after a jump. Leaders here: {sorted(leaders)}; each leader starts a block.')

@template('Compiler', 'Lexical analysis')
def k_tokens(rng):
    v = ['x', 'y', 'count', 'a1']; ex = f'{rng.choice(v)} = {rng.choice(v)} {rng.choice(["+","*","-"])} ({rng.choice(v)} {rng.choice(["+","*"])} {rng.randint(2,99)});'
    import re; toks = re.findall(r'[A-Za-z_]\w*|\d+|[=+*()\-;]', ex)
    return nat(f'How many tokens does a lexical analyser produce for this statement?\n```c\n{ex}\n```', len(toks), 'Count identifiers, numbers, operators and punctuation separately; spaces are not tokens.')

FACTS_COMP = [('Every LL(1) grammar is unambiguous', True), ('LALR(1) parsers can have reduce–reduce conflicts that LR(1) parsers do not', True), ('A left-recursive grammar can be LL(1)', False), ('SLR(1) is more powerful than LALR(1)', False),
              ('Live-variable analysis is a backward data-flow analysis', True), ('Available-expressions analysis uses union at join points', False), ('An S-attributed definition uses only synthesised attributes', True),
              ('Shift–reduce parsers build a rightmost derivation in reverse', True), ('An ambiguous grammar can be LR(1)', False), ('Constant folding is done at run time', False),
              ('Predictive parsers are top-down parsers', True), ('The symbol table is used only by the lexical analyser', False), ('Reaching-definitions analysis is a forward analysis', True)]
_reg('k_facts', 'Compiler', 'Parsing (LL/LR/FIRST/FOLLOW)', FACTS_COMP, 'Which of the following statements are TRUE?', 'Remember: LL(1) ⊂ LR(1); LR(0) ⊂ SLR(1) ⊂ LALR(1) ⊂ LR(1); liveness is backward, reaching definitions and available expressions are forward (available expressions use intersection).')

@template('Algorithms', 'Graph traversal & shortest paths')
def a_bfs_fig(rng):
    while True:
        n = rng.choice([6, 7]); allp = list(itertools.combinations(range(n), 2)); E = rng.sample(allp, rng.randint(n, n + 3)); adj = {i: [] for i in range(n)}
        for u, v in E: adj[u].append(v); adj[v].append(u)
        dist = {0: 0}; q = [0]
        for x in q:
            for y in adj[x]:
                if y not in dist: dist[y] = dist[x] + 1; q.append(y)
        if len(dist) == n: break
    d = rng.randint(1, max(dist.values())); cnt = sum(1 for v in dist.values() if v == d)
    which = rng.choice(['at', 'ecc'])
    if which == 'at': return nat(f'In the undirected graph in the figure, how many vertices are at distance exactly {d} from vertex A (distance = number of edges on a shortest path)?', cnt, 'Run BFS from A, level by level; count the vertices that first appear at level ' + str(d) + '.', svg=graph_svg(n, E))
    return nat('In the undirected graph in the figure, what is the largest distance (in edges) from vertex A to any other vertex?', max(dist.values()), 'BFS from A: the number of the last level is the answer.', svg=graph_svg(n, E))

@template('Maths', 'Graph theory')
def m_euler_fig(rng):
    while True:
        n = rng.choice([5, 6, 7]); allp = list(itertools.combinations(range(n), 2)); E = rng.sample(allp, rng.randint(n, min(len(allp), n + 5))); deg = [0] * n
        for u, v in E: deg[u] += 1; deg[v] += 1
        adj = {i: set() for i in range(n)}
        for u, v in E: adj[u].add(v); adj[v].add(u)
        seen = {0}; st = [0]
        while st:
            x = st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        if len(seen) == n: break
    odd = sum(1 for d in deg if d % 2)
    ans = 'An Euler circuit exists' if odd == 0 else 'An Euler path exists but no Euler circuit' if odd == 2 else 'Neither an Euler path nor an Euler circuit exists'
    return mcq('Which statement is true for the connected graph in the figure?', ans, [x for x in ['An Euler circuit exists', 'An Euler path exists but no Euler circuit', 'Neither an Euler path nor an Euler circuit exists', 'The graph is a tree'] if x != ans],
               f'Count the vertices of odd degree: here {odd}. Zero odd vertices: Euler circuit; exactly two: Euler path only; otherwise neither.', svg=graph_svg(n, E), rng=rng)
