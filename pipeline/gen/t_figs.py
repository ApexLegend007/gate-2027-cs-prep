"""More figure questions: Gantt charts, logic circuits, cache contents, page tables, ER diagrams, resource-allocation graphs,
expression trees and NFAs. Every answer is computed by code; tests recompute it from the stored figure data with other algorithms."""
import itertools, math, random
from common import *
from enrich import reg, steps, ans, data

PAL = ['#dbeafe', '#fde68a', '#bbf7d0', '#fecaca', '#e9d5ff', '#fed7aa']
def rect(x, y, w, h, fill='#fff', stroke='#555', r=4, sw=1.5): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def poly(pts, color='#555', arrow=False, w=1.5):
    m = ' marker-end="url(#a)"' if arrow else ''
    return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{color}" stroke-width="{w}"{m}/>'

# ======================= OS: Gantt chart
def _schedule(policy, arr, bur, q=2):
    n = len(arr); rem = bur[:]; t = 0; seg = []; done = set(); ready = []; added = set()
    def add_arrivals(upto):
        for i in sorted(range(n), key=lambda i: (arr[i], i)):
            if i not in added and arr[i] <= upto: ready.append(i); added.add(i)
    add_arrivals(0)
    while len(done) < n:
        if not ready:
            t = min(arr[i] for i in range(n) if i not in added); add_arrivals(t); continue
        if policy == 'FCFS': i = ready.pop(0); run = rem[i]
        elif policy == 'SJF': i = min(ready, key=lambda k: (rem[k], arr[k], k)); ready.remove(i); run = rem[i]
        else: i = ready.pop(0); run = min(q, rem[i])
        seg.append((i, t, t + run)); t += run; rem[i] -= run; add_arrivals(t)
        if rem[i] == 0: done.add(i)
        elif policy == 'RR': ready.append(i)
    merged = []
    for i, s, e in seg:
        if merged and merged[-1][0] == i and merged[-1][2] == s: merged[-1] = (i, merged[-1][1], e)
        else: merged.append((i, s, e))
    return merged

@template('OS', 'CPU/IO scheduling')
def o_gantt_fig(rng):
    n = rng.randint(3, 4); arr = sorted(rng.sample(range(0, 6), n)); arr[0] = 0; bur = [rng.randint(2, 7) for _ in range(n)]
    policy = rng.choice(['FCFS', 'SJF', 'RR']); q = rng.choice([2, 3]); seg = _schedule(policy, arr, bur, q)
    T = seg[-1][2]; sc = min(44, 460 / T); b = ''
    for i, s, e in seg:
        b += rect(20 + s * sc, 30, (e - s) * sc, 34, PAL[i % 6]) + text(20 + (s + e) / 2 * sc, 52, f'P{i + 1}')
    for t in sorted({s for _, s, _ in seg} | {T}): b += line(20 + t * sc, 64, 20 + t * sc, 72) + text(20 + t * sc, 86, t, size=11)
    fig = svg(40 + T * sc, 98, b)
    comp = {i: max(e for j, s, e in seg if j == i) for i in range(n)}
    which = rng.choice(['avg_wait', 'avg_turn', 'wait', 'turn']); k = rng.randrange(n)
    wait = [comp[i] - arr[i] - bur[i] for i in range(n)]; turn = [comp[i] - arr[i] for i in range(n)]
    tbl = table_html_text(['Process', 'Arrival time'], [[f'P{i + 1}', arr[i]] for i in range(n)])
    head = f'Processes arrive as shown. The Gantt chart (times in ms) shows the order in which the CPU actually ran them; each process runs until it finishes (the chart gives every burst).\n{tbl}\n'
    if which == 'avg_wait': v = round(sum(wait) / n, 2); qt = 'What is the average waiting time (ms)? (2 decimals)'
    elif which == 'avg_turn': v = round(sum(turn) / n, 2); qt = 'What is the average turnaround time (ms)? (2 decimals)'
    elif which == 'wait': v = wait[k]; qt = f'What is the waiting time of P{k + 1} (ms)?'
    else: v = turn[k]; qt = f'What is the turnaround time of P{k + 1} (ms)?'
    return nat(head + qt, v, 'Turnaround = completion − arrival; waiting = turnaround − burst; the burst is the total time the process spends on the CPU in the chart.', tol=0.01 if which.startswith('avg') else 0, svg=fig)
@data('o_gantt_fig')
def _(L): return {'arr': L['arr'], 'seg': [list(s) for s in L['seg']], 'which': L['which'], 'k': L['k']}
@reg('o_gantt_fig')
def _(L, q):
    arr, seg, n, bur, comp, which, k = L['arr'], L['seg'], len(L['arr']), L['bur'], L['comp'], L['which'], L['k']
    rows = ', '.join(f'P{i + 1}: arrival {arr[i]}, burst {bur[i]}, completion {comp[i]}' for i in range(n))
    if which.endswith('wait') or which == 'wait': body = 'Waiting = completion − arrival − burst. ' + ', '.join(f'P{i + 1}: {comp[i]} − {arr[i]} − {bur[i]} = {L["wait"][i]}' for i in (range(n) if which == 'avg_wait' else [k])) + '.'
    else: body = 'Turnaround = completion − arrival. ' + ', '.join(f'P{i + 1}: {comp[i]} − {arr[i]} = {L["turn"][i]}' for i in (range(n) if which == 'avg_turn' else [k])) + '.'
    return steps('Read the chart: add up the blocks of each process to get its burst, and note the end of its last block as the completion time.', rows + '.', body, ('Average = sum ÷ ' + str(n) + f' = {ans(q)}.') if which.startswith('avg') else f'Answer: {ans(q)}.')

# ======================= Digital logic: gate-level circuit
OPS = {'AND': lambda a, b: a & b, 'OR': lambda a, b: a | b, 'NAND': lambda a, b: 1 - (a & b), 'NOR': lambda a, b: 1 - (a | b), 'XOR': lambda a, b: a ^ b}
@template('Digital Logic', 'Combinational circuits')
def d_circuit_fig(rng):
    o1, o2, o3 = (rng.choice(list(OPS)) for _ in range(3)); inv = rng.choice([True, False])
    def F(a, b, c):
        cc = 1 - c if inv else c
        return OPS[o3](OPS[o1](a, b), OPS[o2](b, cc))
    ones = sum(F(*v) for v in itertools.product((0, 1), repeat=3))
    if ones in (0, 8): return d_circuit_fig(rng)
    ask = rng.choice(['count', 'value']); vals = tuple(rng.randint(0, 1) for _ in range(3)); out = F(*vals)
    b = ''
    for lab, y in (('A', 35), ('B', 80), ('C', 125)): b += text(14, y + 4, lab, size=14)
    b += rect(110, 22, 56, 44, '#eef1ff', '#3347d9') + text(138, 48, o1) + rect(110, 92, 56, 44, '#eef1ff', '#3347d9') + text(138, 118, o2) + rect(240, 57, 56, 44, '#fff4e6', '#d9480f') + text(268, 83, o3)
    b += poly([(26, 35), (110, 35)]) + poly([(26, 80), (60, 80), (60, 53), (110, 53)]) + poly([(60, 80), (60, 103), (110, 103)]) + f'<circle cx="60" cy="80" r="3" fill="#555"/>'
    b += (poly([(26, 125), (50, 125)]) + f'<circle cx="57" cy="125" r="6" fill="#fff" stroke="#555"/>' + poly([(63, 125), (80, 125), (80, 125), (110, 125)]) + text(40, 140, 'NOT', size=10)) if inv else poly([(26, 125), (110, 125)])
    b += poly([(166, 44), (200, 44), (200, 70), (240, 70)]) + poly([(166, 114), (200, 114), (200, 90), (240, 90)]) + poly([(296, 79), (340, 79)], arrow=True) + text(356, 83, 'F', size=14)
    fig = svg(380, 160, ARROW + b)
    if ask == 'count': return nat(f'In the circuit shown, the lower input of the bottom gate is C{" passed through a NOT gate" if inv else ""}. For how many of the 8 combinations of (A, B, C) is the output F equal to 1?', ones, 'Fill the truth table: compute the two first-level gate outputs for each (A, B, C) and combine them in the last gate.', svg=fig)
    return nat(f'In the circuit shown, the lower input of the bottom gate is C{" passed through a NOT gate" if inv else ""}. What is F when A = {vals[0]}, B = {vals[1]}, C = {vals[2]}?', out, 'Work left to right: first-level gates, then the last gate.', svg=fig)
@data('d_circuit_fig')
def _(L): return {'ops': [L['o1'], L['o2'], L['o3']], 'inv': L['inv'], 'ask': L['ask'], 'vals': list(L['vals'])}
@reg('d_circuit_fig')
def _(L, q):
    o1, o2, o3, inv, ask, vals = L['o1'], L['o2'], L['o3'], L['inv'], L['ask'], L['vals']
    def parts(a, b, c): cc = 1 - c if inv else c; x, y = OPS[o1](a, b), OPS[o2](b, cc); return x, y, OPS[o3](x, y)
    if ask == 'value':
        x, y, f = parts(*vals); return steps(f'Top gate: {o1}(A={vals[0]}, B={vals[1]}) = {x}.', f'Bottom gate: {o2}(B={vals[1]}, {"NOT C" if inv else "C"}={(1 - vals[2]) if inv else vals[2]}) = {y}.', f'Last gate: {o3}({x}, {y}) = {f}.')
    rows = [(v, *parts(*v)) for v in itertools.product((0, 1), repeat=3)]
    return steps(f'Top gate = {o1}(A, B); bottom gate = {o2}(B, {"NOT C" if inv else "C"}); F = {o3}(top, bottom).', 'Truth table (ABC → top, bottom, F): ' + '; '.join(f'{"".join(map(str, v))} → {x}, {y}, {f}' for v, x, y, f in rows) + '.', f'F = 1 in {ans(q)} rows.')

# ======================= COA: cache contents figure
@template('COA', 'Cache & memory hierarchy')
def c_cache_fig(rng):
    ways = rng.choice([1, 1, 2]); lines = rng.choice([4, 8]); sets = lines // ways
    init = {s: [] for s in range(sets)}
    for s in range(sets):
        pool = [s + sets * k for k in range(8)]; rng.shuffle(pool); init[s] = pool[:rng.randint(0, ways)]
    seq = []
    for _ in range(rng.randint(8, 10)):
        s = rng.randrange(sets); seq.append(rng.choice([s + sets * k for k in range(4)]) if rng.random() < .6 else rng.choice([x for v in init.values() for x in v] or [s]))
    st = {s: list(v) for s, v in init.items()}; hits = 0; trace = []
    for blk in seq:
        s = blk % sets
        if blk in st[s]: hits += 1; st[s].remove(blk); st[s].append(blk); trace.append('H')
        else:
            if len(st[s]) == ways: st[s].pop(0)
            st[s].append(blk); trace.append('M')
    b = ''; cw = 54
    for s in range(sets):
        y = 12 + s * 30; b += text(14, y + 19, f'set {s}' if ways > 1 else f'line {s}', anchor='start', size=12)
        for w in range(ways):
            x = 80 + w * cw; v = init[s][w] if w < len(init[s]) else None
            b += rect(x, y, cw, 26, '#eef1ff' if v is not None else '#f3f4f6', '#3347d9') + text(x + cw / 2, y + 18, v if v is not None else '–')
    fig = svg(100 + ways * cw + 20, 24 + sets * 30, b)
    kind = 'direct-mapped' if ways == 1 else '2-way set-associative with LRU replacement'
    note = '' if ways == 1 else ' In each set the left block is the least recently used.'
    return nat(f'The figure shows the current contents of a {kind} cache with {lines} lines (– means empty). Each block holds one word, and a memory block number b maps to set (b mod {sets}). The CPU now reads these block numbers in order: {", ".join(map(str, seq))}.{note} How many of these reads are cache hits?', hits, f'Simulate each read: a read is a hit if its block is in its set. A miss loads the block (replacing {"the block in that line" if ways == 1 else "the least recently used block of the set"}).', svg=fig)
@data('c_cache_fig')
def _(L): return {'init': {str(k): v for k, v in L['init'].items()}, 'ways': L['ways'], 'sets': L['sets'], 'seq': L['seq']}
@reg('c_cache_fig')
def _(L, q):
    seq, trace, sets, ways = L['seq'], L['trace'], L['sets'], L['ways']
    return steps(f'Each block b goes to set b mod {sets}. ' + ('Direct-mapped: each set holds one block.' if ways == 1 else '2-way: each set holds two blocks; on a miss the least recently used block (left) is replaced.'),
                 'Reads in order: ' + ', '.join(f'{b}→set {b % sets}: {"hit" if t == "H" else "miss"}' for b, t in zip(seq, trace)) + '.', f'Hits = {trace.count("H")}.')

# ======================= OS: page table figure
@template('OS', 'Memory management/virtual memory')
def o_pagetable_fig(rng):
    ps = rng.choice([512, 1024, 2048, 4096]); n = rng.choice([6, 8]); frames = rng.sample(range(0, 16), n); valid = [rng.random() < .75 for _ in range(n)]
    if not any(valid): valid[0] = True
    p = rng.choice([i for i in range(n) if valid[i]]); off = rng.randrange(0, ps); va = p * ps + off; pa = frames[p] * ps + off
    b = text(40, 14, 'page', size=12) + text(100, 14, 'frame', size=12) + text(160, 14, 'valid', size=12)
    for i in range(n):
        y = 20 + i * 24; b += rect(10, y, 62, 22, '#f3f4f6') + text(41, y + 16, i) + rect(72, y, 56, 22, '#eef1ff' if valid[i] else '#f3f4f6') + text(100, y + 16, frames[i] if valid[i] else '–') + rect(128, y, 56, 22) + text(156, y + 16, 1 if valid[i] else 0)
    fig = svg(200, 30 + n * 24, b)
    return nat(f'A system uses paging with a page size of {ps} bytes. The single-level page table (figure) maps page numbers to frame numbers. What PHYSICAL address (in decimal) does the virtual address {va} map to?', pa, f'Page number = {va} ÷ {ps}, offset = remainder. Physical address = frame × {ps} + offset.', svg=fig)
@data('o_pagetable_fig')
def _(L): return {'ps': L['ps'], 'frames': L['frames'], 'valid': L['valid'], 'va': L['va']}
@reg('o_pagetable_fig')
def _(L, q):
    ps, p, off, va = L['ps'], L['p'], L['off'], L['va']
    return steps(f'Page size {ps} = 2^{int(math.log2(ps))}, so the low {int(math.log2(ps))} bits are the offset.', f'Page number = ⌊{va} ÷ {ps}⌋ = {p}; offset = {va} mod {ps} = {off}.', f'The table maps page {p} to frame {L["frames"][p]} (valid bit 1).', f'Physical address = {L["frames"][p]} × {ps} + {off} = {ans(q)}.')

# ======================= DBMS: ER diagram to tables
@template('DBMS', 'ER/relational model')
def b_er_fig(rng):
    names = rng.choice([('Student', 'Course', 'Teacher'), ('Doctor', 'Patient', 'Ward'), ('Author', 'Book', 'Publisher'), ('Employee', 'Project', 'Department')])
    cards = [rng.choice(['1:1', '1:N', 'M:N']) for _ in range(2)]
    if cards == ['1:1', '1:1']: cards[1] = 'M:N'
    b = ''; xs = [20, 170, 320]
    for i, nme in enumerate(names): b += rect(xs[i], 50, 90, 36, '#eef1ff', '#3347d9') + text(xs[i] + 45, 73, nme)
    for j in range(2):
        cx = xs[j] + 90 + 30 / 1; mx = (xs[j] + 90 + xs[j + 1]) / 2
        b += poly([(xs[j] + 90, 68), (mx - 24, 68)]) + poly([(mx + 24, 68), (xs[j + 1], 68)]) + f'<polygon points="{mx - 24},68 {mx},50 {mx + 24},68 {mx},86" fill="#fff4e6" stroke="#d9480f" stroke-width="1.5"/>' + text(mx, 72, f'R{j + 1}', size=11)
        a, c = cards[j].split(':'); b += text(xs[j] + 100, 62, a, size=12, color='#b02a00') + text(xs[j + 1] - 10, 62, c, size=12, color='#b02a00')
    fig = svg(430, 110, b)
    tables = 3 + sum(1 for c in cards if c == 'M:N')
    return nat(f'The ER diagram shows three entity sets (each has a key attribute, not drawn) and two relationship sets R1 and R2 with the cardinalities marked: R1 is {cards[0]} and R2 is {cards[1]}. All participation is partial. What is the MINIMUM number of tables in a relational schema that represents this diagram?', tables, 'Each entity set gets a table. A many-to-many relationship needs its own table; a one-to-many or one-to-one relationship can be folded into an entity table with a foreign key.', svg=fig)
@data('b_er_fig')
def _(L): return {'cards': L['cards']}
@reg('b_er_fig')
def _(L, q):
    cards = L['cards']
    return steps('Three entity sets give 3 tables.', f'R1 is {cards[0]}: ' + ('many-to-many, so it needs its own table.' if cards[0] == 'M:N' else 'it can be folded into one of the entity tables using a foreign key, so no extra table.'), f'R2 is {cards[1]}: ' + ('many-to-many, so it needs its own table.' if cards[1] == 'M:N' else 'folded into an entity table, no extra table.'), f'Total = 3 + {sum(1 for c in cards if c == "M:N")} = {ans(q)}.')

# ======================= OS: resource-allocation graph
@template('OS', 'Deadlock')
def o_rag_fig(rng):
    nP = rng.randint(3, 4); nR = rng.randint(3, 4); held = {}; res = list(range(nR)); rng.shuffle(res)
    for r in res[:rng.randint(2, nR)]: held[r] = rng.randrange(nP)
    req = {}
    for p in range(nP):
        if rng.random() < .8:
            c = [r for r in range(nR) if held.get(r) != p]
            if c: req[p] = rng.choice(c)
    fin = set(); changed = True
    while changed:
        changed = False
        for p in range(nP):
            if p in fin: continue
            r = req.get(p)
            if r is None or r not in held or held[r] in fin or held[r] == p: fin.add(p); changed = True
    stuck = nP - len(fin)
    px = lambda i: 50 + i * 380 / max(nP - 1, 1) * 0.9; rx = lambda i: 40 + i * 400 / max(nR - 1, 1) * 0.9
    b = ARROW
    for r, p in held.items(): b += line(rx(r), 128, px(p), 52, '#2b8a3e', True, 1.8)
    for p, r in req.items(): b += line(px(p), 52, rx(r), 128, '#c92a2a', True, 1.8)
    for i in range(nP): b += node(px(i), 40, f'P{i + 1}', 17)
    for i in range(nR): b += rect(rx(i) - 15, 128, 30, 26, '#fff4e6', '#d9480f') + text(rx(i), 146, f'R{i + 1}') + f'<circle cx="{rx(i)}" cy="162" r="3" fill="#d9480f"/>'
    b += text(230, 14, 'green: resource held by process   red: process waiting for resource', size=11)
    fig = svg(470, 175, b)
    return nat('The figure is a resource-allocation graph. Every resource has a single instance (the dot). An arrow from a resource to a process means the process holds it; an arrow from a process to a resource means the process is waiting for it. How many processes can NEVER complete (they are in a deadlock, or are waiting for a resource that a deadlocked process holds)?', stuck, 'Repeatedly let any process finish whose requested resource is free (or held by a process that has finished); it then releases what it holds. Processes that never get to finish are stuck.', svg=fig)
@data('o_rag_fig')
def _(L): return {'nP': L['nP'], 'nR': L['nR'], 'held': {str(k): v for k, v in L['held'].items()}, 'req': {str(k): v for k, v in L['req'].items()}}
@reg('o_rag_fig')
def _(L, q):
    held, req, nP = L['held'], L['req'], L['nP']
    return steps('Read the arrows. Holds: ' + (', '.join(f'R{r + 1}→P{p + 1}' for r, p in sorted(held.items())) or 'none') + '. Waits: ' + (', '.join(f'P{p + 1}→R{r + 1}' for p, r in sorted(req.items())) or 'none') + '.',
                 'A process can finish if it waits for nothing, or for a free resource, or for one held by a process that has finished. Finishing releases its resources.', 'Reducing the graph repeatedly: ' + ', '.join(f'P{p + 1}' for p in range(nP) if p not in L['fin']) + ' remain stuck' + ('.' if nP - len(L['fin']) else ' (none).'), f'Answer: {ans(q)}.')

# ======================= Compiler: registers for an expression tree
def _tree(rng, leaves):
    if leaves == 1: return chr(97 + rng.randrange(6))
    l = rng.randint(1, leaves - 1); return (rng.choice('+-*/'), _tree(rng, l), _tree(rng, leaves - l))
def _layout(t, depth, xs, out, nodes):
    if isinstance(t, str):
        x = xs[0]; xs[0] += 46; nid = len(nodes); nodes.append((x, 30 + depth * 46, t, True, None, None)); return nid
    a = _layout(t[1], depth + 1, xs, out, nodes); c = _layout(t[2], depth + 1, xs, out, nodes)
    x = (nodes[a][0] + nodes[c][0]) / 2; nid = len(nodes); nodes.append((x, 30 + depth * 46, t[0], False, a, c)); return nid
def _depth(t): return 0 if isinstance(t, str) else 1 + max(_depth(t[1]), _depth(t[2]))
@template('Compiler', 'Intermediate code, optimisation, data flow')
def k_regs_fig(rng):
    leaves = rng.randint(4, 6); t = _tree(rng, leaves)
    def need(x):
        if isinstance(x, str): return 1
        a, c = need(x[1]), need(x[2]); return a + 1 if a == c else max(a, c)
    regs = need(t)
    if regs < 3: return k_regs_fig(rng)
    nodes = []; _layout(t, 0, [30], [], nodes); b = ''
    for x, y, lab, leaf, a, c in nodes:
        if a is not None: b += line(x, y, nodes[a][0], nodes[a][1], '#555') + line(x, y, nodes[c][0], nodes[c][1], '#555')
    for x, y, lab, leaf, a, c in nodes: b += node(x, y, lab, 15, '#eef1ff' if not leaf else '#f3f4f6')
    W = max(n[0] for n in nodes) + 40; fig = svg(W, 60 + _depth(t) * 46, b)
    return nat('The expression tree is to be evaluated on a machine whose arithmetic instructions work only on registers (every leaf must first be loaded into a register, and an operation overwrites one of its operand registers). Evaluation order of the two subtrees of any node may be chosen freely. What is the minimum number of registers needed to evaluate the whole tree without storing any intermediate result in memory?', regs, 'Label each leaf 1. For an internal node with child labels l and r: if l = r the label is l + 1, otherwise it is max(l, r). The root label is the answer (Sethi–Ullman).', svg=fig)
def _expr_str(t): return t if isinstance(t, str) else f'({_expr_str(t[1])} {t[0]} {_expr_str(t[2])})'
@data('k_regs_fig')
def _(L): return {'tree': L['t']}
@reg('k_regs_fig')
def _(L, q):
    t = L['t']; lab = []
    def go(x):
        if isinstance(x, str): return 1
        a, c = go(x[1]), go(x[2]); v = a + 1 if a == c else max(a, c); lab.append(f'{x[0]}: children {a},{c} → {v}'); return v
    go(t)
    return steps(f'The tree is {_expr_str(t)}. Each leaf needs 1 register.', 'Label each internal node bottom-up: equal child labels l give l + 1, unequal give the larger. ' + '; '.join(lab) + '.', f'The root label is {ans(q)}, so {ans(q)} registers are enough and necessary.')

# ======================= TOC: NFA figure, subset construction
@template('TOC', 'Regular languages, DFA/NFA, regex')
def t_nfa_fig(rng):
    n = rng.choice([3, 4]); trans = {}
    for s in range(n):
        for c in 'ab': trans[(s, c)] = sorted(rng.sample(range(n), rng.choice([0, 1, 1, 2])))
    acc = sorted(rng.sample(range(n), rng.randint(1, 2)))
    def reach():
        start = frozenset([0]); seen = {start}; todo = [start]
        while todo:
            S = todo.pop()
            for c in 'ab':
                T = frozenset(x for s in S for x in trans[(s, c)])
                if T not in seen: seen.add(T); todo.append(T)
        return len(seen)
    cnt = reach()
    if cnt < 4: return t_nfa_fig(rng)
    pos = {i: (110 + 80 * math.cos(2 * math.pi * i / n - math.pi / 2), 100 + 62 * math.sin(2 * math.pi * i / n - math.pi / 2)) for i in range(n)}; b = ARROW
    lab = {}
    for (s, c), ts in trans.items():
        for t_ in ts: lab.setdefault((s, t_), []).append(c)
    for (s, t_), cs in lab.items():
        (x1, y1), (x2, y2) = pos[s], pos[t_]
        if s == t_: b += f'<path d="M{x1 - 8},{y1 - 15} C{x1 - 22},{y1 - 42} {x1 + 22},{y1 - 42} {x1 + 8},{y1 - 15}" fill="none" stroke="#555" stroke-width="1.5" marker-end="url(#a)"/>' + text(x1, y1 - 40, ','.join(cs), size=12, color='#b02a00'); continue
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d; px, py = -uy, ux; mx, my = (x1 + x2) / 2 + px * 20, (y1 + y2) / 2 + py * 20
        sx, sy, ex, ey = x1 + ux * 17, y1 + uy * 17, x2 - ux * 19, y2 - uy * 19
        b += f'<path d="M{sx:.1f},{sy:.1f} Q{mx:.1f},{my:.1f} {ex:.1f},{ey:.1f}" fill="none" stroke="#555" stroke-width="1.5" marker-end="url(#a)"/>' + text(mx + px * 6, my + py * 6 + 4, ','.join(cs), size=12, color='#b02a00')
    b += line(pos[0][0] - 44, pos[0][1], pos[0][0] - 19, pos[0][1], '#555', True)
    for i in range(n): b += node(pos[i][0], pos[i][1], f'q{i}', 16, dbl=i in acc)
    fig = svg(230, 200, b)
    return nat('The NFA over {a, b} in the figure has start state q0 (the unlabelled arrow); double circles are accepting. A missing arrow means no move. The subset construction is used to convert it to a DFA, building only subsets that are reachable from {q0} and including the empty set if it is reached. How many states does the resulting DFA have?', cnt, 'Start with {q0}. For each subset and each symbol take the union of moves; add any new subset; repeat until nothing new appears.', svg=fig)
@data('t_nfa_fig')
def _(L): return {'n': L['n'], 'trans': [[s, c, ts] for (s, c), ts in L['trans'].items()], 'acc': L['acc']}
@reg('t_nfa_fig')
def _(L, q):
    trans, n = L['trans'], L['n']; start = frozenset([0]); order = [start]; seen = {start}; rows = []
    for S in order:
        for c in 'ab':
            T = frozenset(x for s in S for x in trans[(s, c)]); nm = lambda X: '{' + ','.join(f'q{i}' for i in sorted(X)) + '}' if X else '∅'
            rows.append(f'{nm(S)} on {c} → {nm(T)}')
            if T not in seen: seen.add(T); order.append(T)
    return steps('Start from {q0}.', 'Moves: ' + '; '.join(rows) + '.', f'The distinct subsets reached are {", ".join(("{" + ",".join(f"q{i}" for i in sorted(S)) + "}") if S else "∅" for S in order)}.', f'The DFA has {ans(q)} states.')
