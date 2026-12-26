"""Extra templates for the thinnest topics: cube nets, Boolean expressions, quantifiers over a relation, recursion depth,
stack/queue traces, hash chains, regular-language classification, tokens, switching delay, verbal usage, linked lists,
translation schemes and scope. Answers are computed by code (or, for the hand-labelled banks, by reviewed tables)."""
import itertools, math, random, re
from common import *
from enrich import steps, data
from t_pds_algo_toc_comp import run_c
from t_figs import rect, poly, PAL

# ======================= Aptitude: cube nets (opposite faces)
NETS = []
for i in range(4):
    for j in range(4): NETS.append({(1, 0), (1, 1), (1, 2), (1, 3), (0, i), (2, j)})
NETS += [{(0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (2, 3)}, {(0, 0), (0, 1), (0, 2), (1, 2), (1, 3), (1, 4)}]
def fold(cells):
    """Roll a cube over the net; the face on the ground in each cell is the net square there. Returns {cell: 'B','T','N','S','E','W'} (cube face id)."""
    start = min(cells); st = dict(B='B', T='T', N='N', S='S', E='E', W='W'); out = {start: st['B']}; seen = {start: st}; todo = [start]
    while todo:
        c = todo.pop()
        for d, (dr, dc) in {'E': (0, 1), 'W': (0, -1), 'N': (-1, 0), 'S': (1, 0)}.items():
            n = (c[0] + dr, c[1] + dc)
            if n in cells and n not in seen:
                s = dict(seen[c]); o = {'E': 'W', 'W': 'E', 'N': 'S', 'S': 'N'}[d]
                s['B'], s[d], s['T'], s[o] = seen[c][d], seen[c]['T'], seen[c][o], seen[c]['B']
                seen[n] = s; out[n] = s['B']; todo.append(n)
    return out
@template('Aptitude', 'Spatial aptitude')
def q_cubenet(rng):
    cells = sorted(rng.choice(NETS)); letters = rng.sample('ABCDEF', 6); lab = dict(zip(cells, letters)); f = fold(set(cells)); opp = {'B': 'T', 'T': 'B', 'N': 'S', 'S': 'N', 'E': 'W', 'W': 'E'}
    at = {f[c]: lab[c] for c in cells}; target = rng.choice(letters); face = next(k for k, v in at.items() if v == target); right = at[opp[face]]
    b = ''.join(rect(10 + c * 36, 10 + r * 36, 36, 36, '#eef1ff', '#3347d9') + text(10 + c * 36 + 18, 10 + r * 36 + 24, lab[(r, c)], size=15) for r, c in cells)
    wrong = [x for x in letters if x not in (right, target)]
    fig = svg(30 + 36 * (max(c for _, c in cells) + 1), 30 + 36 * 3, b)
    return mcq(f'The figure shows the net of a cube with a letter on each square. When the net is folded into a cube, which letter is on the face OPPOSITE to the face marked {target}?', right, wrong, steps('Pick one square as the bottom face and fold the others up around it, or use the rule: in a straight row of four squares, squares two apart are opposite.', f'Folding the net, the face opposite {target} carries {right}.'), svg=fig, rng=rng)

# ======================= Digital logic: evaluating a Boolean expression
@template('Digital Logic', 'Boolean algebra / K-map')
def d_expr_ones(rng):
    vs = 'ABC'; lit = lambda: rng.choice(vs) + rng.choice(["", "'"])
    terms = [''.join(lit() for _ in range(rng.randint(1, 3))) for _ in range(rng.randint(2, 3))]
    expr = ' + '.join(terms)
    def ev(t, a): return all((a[ch] ^ (nxt == "'")) if False else True for ch, nxt in [(t[0], '')]) if False else None
    def val(term, a):
        i = 0; r = 1
        while i < len(term):
            v = a[term[i]]; i += 1
            if i < len(term) and term[i] == "'": v = 1 - v; i += 1
            r &= v
        return r
    rows = [(dict(zip(vs, bits)), int(any(val(t, dict(zip(vs, bits))) for t in terms))) for bits in itertools.product((0, 1), repeat=3)]
    ones = sum(r for _, r in rows)
    if ones in (0, 8): return d_expr_ones(rng)
    return nat(f'F(A, B, C) = {expr}  (juxtaposition is AND, + is OR, a prime is NOT). For how many of the 8 input combinations is F = 1?', ones, steps('Write the 8 rows of the truth table.', 'Evaluate each product term row by row and OR them: ' + '; '.join(f'{"".join(str(a[v]) for v in vs)} → {r}' for a, r in rows) + '.', f'F = 1 in {ones} rows.'))

# ======================= Maths: quantifiers over a relation figure
@template('Maths', 'Logic')
def m_quant_fig(rng):
    n = 4; E = sorted({(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(5, 8))}); E = [e for e in E]
    which = rng.choice(['exists_out', 'forall_in', 'asym'])
    R = set(E)
    if which == 'exists_out': v = sum(1 for x in range(n) if any((x, y) in R for y in range(n))); qt = 'How many elements x satisfy: there exists y with R(x, y)?'
    elif which == 'forall_in': v = sum(1 for y in range(n) if all((x, y) in R for x in range(n))); qt = 'How many elements y satisfy: for every x, R(x, y)?'
    else: v = sum(1 for x in range(n) if any((x, y) in R and (y, x) not in R for y in range(n))); qt = 'How many elements x satisfy: there exists y with R(x, y) and NOT R(y, x)?'
    pos = {i: (60 + 100 * (i % 2), 50 + 90 * (i // 2)) for i in range(n)}; b = ARROW
    for u, w in E:
        if u == w: b += f'<path d="M{pos[u][0] - 8},{pos[u][1] - 16} C{pos[u][0] - 24},{pos[u][1] - 44} {pos[u][0] + 24},{pos[u][1] - 44} {pos[u][0] + 8},{pos[u][1] - 16}" fill="none" stroke="#555" stroke-width="1.5" marker-end="url(#a)"/>'; continue
        (x1, y1), (x2, y2) = pos[u], pos[w]; d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d; px, py = -uy * 6, ux * 6
        b += line(x1 + ux * 17 + px, y1 + uy * 17 + py, x2 - ux * 19 + px, y2 - uy * 19 + py, '#555', True)
    for i in range(n): b += node(pos[i][0], pos[i][1], str(i + 1), 16)
    ex = ', '.join(f'({u + 1},{w + 1})' for u, w in E)
    return nat(f'A relation R on {{1, 2, 3, 4}} is drawn as a directed graph (an arrow from x to y means R(x, y)). {qt}', v, steps(f'Read the pairs from the figure: R = {{{ex}}}.', 'Check the condition for each element in turn.', f'The count is {v}.'), svg=svg(220, 200, b))

# ======================= PDS: recursion depth
@template('PDS', 'Recursion')
def p_rec_depth(rng):
    a, b = rng.choice([(1, 2), (1, 3), (2, 3), (1, 1)]); n = rng.randint(7, 12); base = rng.randint(1, 2)
    src = f'#include <stdio.h>\nint depth = 0, maxd = 0;\nint f(int n) {{\n    depth++;\n    if (depth > maxd) maxd = depth;\n    int r = 1;\n    if (n > {base}) r = f(n - {a}) + f(n - {b});\n    depth--;\n    return r;\n}}\nint main() {{\n    f({n});\n    printf("%d", maxd);\n    return 0;\n}}'
    v = int(run_c(src))
    return nat(f'The program below tracks how many calls of f are active at once. What does it print (the maximum number of simultaneously active calls)?\n```c\n{src}\n```', v, steps('Follow the deepest chain of calls: the branch that reduces n by the smaller step each time.', f'Starting at n = {n} and subtracting {min(a, b)} each time, stop when n ≤ {base}.', f'Number of frames on that chain = {v} (verified by running the program).'))

# ======================= PDS: stack and queue trace
@template('PDS', 'Stacks & queues')
def p_stackq_trace(rng):
    kind = rng.choice(['stack', 'queue']); ops = []; size = 0; vals = iter(rng.sample(range(10, 99), 12))
    for _ in range(rng.randint(8, 11)):
        if size == 0 or (size < 4 and rng.random() < .6): ops.append(('push', next(vals))); size += 1
        else: ops.append(('pop', None)); size -= 1
    S = []; popped = []
    for o, v in ops:
        if o == 'push': S.append(v)
        else: popped.append(S.pop() if kind == 'stack' else S.pop(0))
    if not popped: return p_stackq_trace(rng)
    k = rng.randint(1, len(popped)); verb = ('push', 'pop') if kind == 'stack' else ('enqueue', 'dequeue')
    txt = ', '.join(f'{verb[0]}({v})' if o == 'push' else f'{verb[1]}()' for o, v in ops)
    return nat(f'An initially empty {kind} is operated on as follows: {txt}. What is the value returned by the {k}{"st" if k == 1 else "nd" if k == 2 else "rd" if k == 3 else "th"} {verb[1]} operation?', popped[k - 1], steps(f'{"Last in, first out" if kind == "stack" else "First in, first out"}.', 'Track the contents after each operation: ' + _trace(kind, ops) + '.', f'The values removed, in order: {popped}. The {k}-th is {popped[k - 1]}.'))
def _trace(kind, ops):
    S = []; out = []
    for o, v in ops:
        if o == 'push': S.append(v)
        else: S.pop() if kind == 'stack' else S.pop(0)
        out.append('[' + ','.join(map(str, S)) + ']')
    return ' '.join(out)

# ======================= Algorithms: hashing with chaining (figure)
@template('Algorithms', 'Hashing')
def a_hash_chain_fig(rng):
    m = rng.choice([5, 7]); keys = rng.sample(range(10, 100), rng.randint(8, 11)); ch = {i: [] for i in range(m)}
    for k in keys: ch[k % m].append(k)
    ask = rng.choice(['longest', 'unsucc', 'succ']); tgt = rng.choice(keys)
    b = ''
    for i in range(m):
        y = 10 + i * 30; b += rect(10, y, 40, 24, '#f3f4f6') + text(30, y + 17, i)
        x = 50
        for k in ch[i]: b += line(x, y + 12, x + 10, y + 12, '#555', True) + rect(x + 10, y, 38, 24, '#eef1ff', '#3347d9') + text(x + 29, y + 17, k); x += 48
    fig = svg(60 + 48 * max(len(c) for c in ch.values()) + 20, 20 + m * 30, ARROW + b)
    if ask == 'longest': return nat(f'The figure shows a hash table with {m} slots using chaining, with the hash function h(k) = k mod {m}. Keys were inserted at the END of each chain. What is the length of the longest chain?', max(len(c) for c in ch.values()), steps(f'Each key goes to slot k mod {m}.', 'Count the keys in each chain: ' + ', '.join(f'slot {i}: {len(ch[i])}' for i in range(m)) + '.', f'Longest = {max(len(c) for c in ch.values())}.'), svg=fig)
    if ask == 'succ': p = ch[tgt % m].index(tgt) + 1; return nat(f'The figure shows a hash table with chaining, h(k) = k mod {m}, new keys added at the end of the chain. How many key comparisons does a SUCCESSFUL search for {tgt} need?', p, steps(f'Slot = {tgt} mod {m} = {tgt % m}.', f'Walk the chain {ch[tgt % m]} until {tgt} is found.', f'It is the {p}-th key, so {p} comparisons.'), svg=fig)
    x = rng.choice([z for z in range(10, 100) if z not in keys]); L = len(ch[x % m]); return nat(f'The figure shows a hash table with chaining, h(k) = k mod {m}. How many key comparisons does an UNSUCCESSFUL search for {x} need?', L, steps(f'Slot = {x} mod {m} = {x % m}.', f'The whole chain {ch[x % m]} must be scanned.', f'{L} comparisons.'), svg=fig)

# ======================= TOC: regular or not (hand-labelled bank)
REG_BANK = [('{aⁿbⁿ | n ≥ 0}', False), ('{aⁿbᵐ | n, m ≥ 0}', True), ('strings over {a, b} with equal numbers of a and b', False), ('strings over {a, b} whose number of a is divisible by 3', True),
 ('{aⁿ | n is prime}', False), ('{aⁿ | n is even}', True), ('{ww | w ∈ {a, b}*}', False), ('{aⁿbⁿ | 0 ≤ n ≤ 100}', True), ('{a^(2ⁿ) | n ≥ 0}', False), ('strings over {0, 1} ending in 01', True),
 ('{wwᴿ | w ∈ {a, b}*}', False), ('{aⁿbᵐcᵏ | n + m = k}', False), ('{aⁿ | n ≥ 0 and n is a perfect square}', False), ('strings over {a, b} that contain the substring aba', True), ('{aⁿbᵐ | n ≠ m}', False),
 ('binary strings that represent multiples of 5', True), ('strings over {a, b} with an even number of a and an odd number of b', True), ('{aⁿ bⁿ cⁿ | n ≥ 0}', False), ('{xcx | x ∈ {a, b}*}', False), ('{aⁿb²ⁿ | n ≥ 0}', False)]
@template('TOC', 'Pumping lemma & closure properties')
def t_regular_bank(rng):
    picks = rng.sample(REG_BANK, 4)
    if all(t for _, t in picks) or not any(t for _, t in picks): return t_regular_bank(rng)
    return msq('Which of these languages are REGULAR?', [(d, t) for d, t in picks], 'A language is regular if a finite automaton can remember all it needs: a bounded amount of information. Languages that must compare or count unbounded quantities (equal counts, copies, primes, powers of two) are not regular (use the pumping lemma).', rng=rng)

# ======================= Compiler: counting tokens
KW = {'int', 'if', 'else', 'while', 'return', 'for'}
def tokens_of(s):
    out = []; i = 0; ops = ['<<=', '>>=', '++', '--', '+=', '-=', '==', '!=', '<=', '>=', '&&', '||', '<<', '>>', '->']
    while i < len(s):
        c = s[i]
        if c.isspace(): i += 1; continue
        if c == '"': j = s.index('"', i + 1); out.append(s[i:j + 1]); i = j + 1; continue
        if c.isalpha() or c == '_':
            j = i
            while j < len(s) and (s[j].isalnum() or s[j] == '_'): j += 1
            out.append(s[i:j]); i = j; continue
        if c.isdigit():
            j = i
            while j < len(s) and (s[j].isdigit() or s[j] == '.'): j += 1
            out.append(s[i:j]); i = j; continue
        m = next((o for o in ops if s.startswith(o, i)), None); out.append(m or c); i += len(m or c)
    return out
@template('Compiler', 'Lexical analysis')
def k_tokcount(rng):
    v = rng.sample(['count', 'x', 'total', 'i', 'sum', 'n'], 3); n = rng.randint(2, 40)
    lines = [f'int {v[0]} = {n};', f'while ({v[0]} >= {rng.randint(1, 9)}) {{ {v[1]} += {v[0]}--; }}', f'if ({v[1]} != {v[2]} && {v[0]} <= {rng.randint(1, 5)}) return {v[1]} << 2;', f'printf("{rng.choice(["ok", "done", "sum is"])}", {v[2]});']
    code = rng.choice(lines[:3]) if rng.random() < .5 else '\n'.join(rng.sample(lines, 2))
    cnt = len(tokens_of(code))
    return nat(f'A lexical analyser for C breaks the source into the longest possible tokens (keywords, identifiers, constants, string literals, operators and punctuation each count as one token; white space is ignored). How many tokens are in this fragment?\n```c\n{code}\n```', cnt, steps('Scan left to right, always taking the longest match (for example `>=`, `+=`, `--`, `&&` and `<<` are single tokens).', 'Tokens: ' + ' '.join(f'[{t}]' for t in tokens_of(code)) + '.', f'Count = {cnt}.'))

# ======================= CN: store-and-forward with packets (figure)
@template('CN', 'Layering/switching/metrics')
def n_path_fig(rng):
    links = rng.randint(2, 4); R = rng.choice([1, 2, 4, 8, 10]); M = rng.choice([8, 16, 32, 64]); N = rng.choice([1, 2, 4, 8]); hdr = rng.choice([0, 0, 100])
    bits = M * 1000 * 8; L = bits / N + hdr * 8; t_one = L / (R * 1e6) * 1000; total = (links + N - 1) * t_one
    b = ''
    nodes = links + 1
    for i in range(nodes):
        x = 15 + i * 100; b += rect(x, 40, 50, 36, '#eef1ff' if i in (0, nodes - 1) else '#fff4e6', '#3347d9' if i in (0, nodes - 1) else '#d9480f') + text(x + 25, 63, 'Host' if i == 0 else 'Dest' if i == nodes - 1 else f'Router {i}', size=11)
        if i < nodes - 1: b += line(x + 50, 58, x + 100, 58, '#555') + text(x + 75, 50, f'{R} Mbps', size=11)
    fig = svg(30 + 100 * links + 50, 100, b)
    return nat(f'A message of {M} kilobytes (1 KB = 1000 bytes) is sent over the path shown ({links} links, each with the rate marked). It is split into {N} equal packet{"s" if N > 1 else ""}{f", and every packet also carries a {hdr}-byte header" if hdr else ""}. Routers use store-and-forward; ignore propagation and queueing delay. How long does the whole message take to arrive, in milliseconds? (Give the answer to 2 decimals.)', round(total, 2), steps(f'Packet size = {M * 1000} bytes ÷ {N}{f" + {hdr} header" if hdr else ""} = {L / 8:g} bytes = {L:g} bits.', f'Time to send one packet on one link = {L:g} ÷ {R}×10⁶ = {t_one:.4f} ms.', f'With {links} links and {N} packets pipelined, total = ({links} + {N} − 1) × {t_one:.4f} ms = {total:.2f} ms.'), tol=0.01, svg=fig)

# ======================= Aptitude: verbal usage (hand-written bank)
VERBAL = [
 ('The committee ___ yet to announce its decision.', 'has', ['have', 'are', 'were']), ('Neither the manager nor the employees ___ aware of the change.', 'were', ['was', 'is', 'has been']),
 ('Each of the students ___ a separate book.', 'has', ['have', 'are having', 'were having']), ('If I ___ you, I would accept the offer.', 'were', ['am', 'was being', 'will be']),
 ('She has lived in this city ___ 2015.', 'since', ['for', 'from', 'during']), ('The new rules will ___ everyone in the department.', 'affect', ['effect', 'infect', 'afflict']),
 ('He is the ___ of the school.', 'principal', ['principle', 'principals', 'principality']), ('By the time we arrived, the film ___.', 'had started', ['has started', 'starts', 'will start']),
 ('The data ___ collected over six months.', 'were', ['was being', 'is', 'has']), ('Hardly had he left ___ the phone rang.', 'when', ['than', 'then', 'while']),
 ('She is senior ___ me by two years.', 'to', ['than', 'from', 'over']), ('The teacher, along with her students, ___ going on a trip.', 'is', ['are', 'were', 'have been']),
 ('I look forward ___ you soon.', 'to seeing', ['to see', 'seeing', 'for seeing']), ('The number of applicants ___ increased this year.', 'has', ['have', 'are', 'were']),
 ('He insisted that she ___ the report today.', 'submit', ['submits', 'submitted', 'will submitted']), ('Please ___ the letter to the right department.', 'forward', ['foreword', 'forwards the', 'forwarded the']),
 ('Choose the correctly spelt word.', 'necessary', ['neccessary', 'necesary', 'neccesary']), ('Choose the word closest in meaning to "scarce".', 'rare', ['abundant', 'common', 'ample']),
 ('Choose the word opposite in meaning to "ephemeral".', 'lasting', ['brief', 'fleeting', 'momentary']), ('Choose the correct sentence.', 'He and I went to the market.', ['Him and me went to the market.', 'Me and him went to the market.', 'He and me went to the market.']),
 ('One of my friends ___ a doctor.', 'is', ['are', 'were', 'have been']), ('The more you practise, ___ you become.', 'the better', ['better', 'the best', 'more better']),
 ('He suggested ___ early.', 'leaving', ['to leave', 'to leaving', 'leave']), ('The audience ___ clapping loudly.', 'was', ['were being', 'have been', 'are']),
]
@template('Aptitude', 'Verbal aptitude')
def q_verbal2(rng):
    t, r, w = rng.choice(VERBAL); return mcq(t if t.startswith('Choose') else f'Choose the option that best completes the sentence: {t}', r, w, steps('Find the subject and its number, or the tense signal in the sentence.', f'The correct choice is “{r}”.', 'Check the others: each breaks agreement, tense or meaning.'), rng=rng)

# ======================= PDS: linked list with a figure
@template('PDS', 'Linked lists')
def p_ll_fig(rng):
    vals = rng.sample(range(1, 50), rng.randint(5, 7)); L = list(vals); ops = []
    for _ in range(rng.randint(2, 3)):
        o = rng.choice(['delete', 'insert', 'reverse'])
        if o == 'delete' and len(L) > 3: i = rng.randrange(len(L)); ops.append(f'delete the node holding {L[i]}'); L.pop(i)
        elif o == 'insert': i = rng.randrange(len(L)); nv = rng.choice([x for x in range(50, 99) if x not in L]); ops.append(f'insert a new node holding {nv} immediately after the node holding {L[i]}'); L.insert(i + 1, nv)
        else: ops.append('reverse the list'); L.reverse()
    k = rng.randint(1, len(L)); b = ARROW
    for i, v in enumerate(vals): b += rect(10 + i * 60, 10, 40, 26, '#eef1ff', '#3347d9') + text(30 + i * 60, 28, v) + (line(50 + i * 60, 23, 70 + i * 60, 23, '#555', True) if i < len(vals) - 1 else text(65 + i * 60, 28, '∅', size=12))
    b += text(30, 56, 'head', size=11)
    return nat(f'The figure shows a singly linked list. The operations below are applied in order: {"; ".join(ops)}. After they finish, what is the value stored in the node at position {k} (counting the head as position 1)?', L[k - 1], steps(f'Start: {vals}.', 'After each operation: ' + _lltrace(vals, ops) + '.', f'Final list {L}; position {k} holds {L[k - 1]}.'), svg=svg(20 + len(vals) * 60, 70, b))
def _lltrace(vals, ops):
    L = list(vals); out = []
    for o in ops:
        if o.startswith('delete'): L.remove(int(o.split()[-1]))
        elif o.startswith('insert'):
            m = re.search(r'holding (\d+) immediately after the node holding (\d+)', o); L.insert(L.index(int(m.group(2))) + 1, int(m.group(1)))
        else: L.reverse()
        out.append(str(L))
    return ' → '.join(out)

# ======================= Compiler: translation scheme output
@template('Compiler', 'Syntax-directed translation')
def k_sdt_out(rng):
    ids = rng.sample('abcdxyz', rng.randint(3, 4)); ops = [rng.choice('+*') for _ in range(len(ids) - 1)]; s = ids[0] + ''.join(o + i for o, i in zip(ops, ids[1:]))
    mode = rng.choice(['post', 'pre'])
    def parse_E(toks, i):   # E -> T (+ T)*, T -> F (* F)*   (left-associative)
        node, i = parse_T(toks, i)
        while i < len(toks) and toks[i] == '+': r, i = parse_T(toks, i + 1); node = ('+', node, r)
        return node, i
    def parse_T(toks, i):
        node = toks[i]; i += 1
        while i < len(toks) and toks[i] == '*': node = ('*', node, toks[i + 1]); i += 2
        return node, i
    tree, _ = parse_E(list(s), 0)
    def out(t): return t if isinstance(t, str) else (out(t[1]) + out(t[2]) + t[0] if mode == 'post' else t[0] + out(t[1]) + out(t[2]))
    r = out(tree)
    rules = ['E → E + T   { print("+") }' if mode == 'post' else 'E → E + T   (print "+" first)', 'E → T', 'T → T * F   { print("*") }' if mode == 'post' else 'T → T * F   (print "*" first)', 'T → F', 'F → id   { print(id.name) }']
    if mode == 'pre': return k_sdt_out(rng) if False else _sdt_pre(rng, s, tree)
    wrong = [out2 for out2 in {_pre(tree), r[::-1], ''.join(ch for ch in r if ch.isalpha()) + ''.join(ch for ch in r if not ch.isalpha())} if out2 != r]
    wrong += [s]
    return mcq(f'In the translation scheme below, the print action in each rule is executed at the END of the right-hand side (bottom-up evaluation, as in an LR parser). What is printed when the input {s} is parsed?\nE → E + T {{ print("+") }} | T\nT → T * F {{ print("*") }} | F\nF → id {{ print(id.name) }}', r, wrong, steps(f'The grammar gives * higher precedence than + and both are left-associative, so {s} parses as {_paren(tree)}.', 'Each operator is printed after its two operands have been printed, and identifiers print when reduced.', f'Output: {r} (postfix form).'), rng=rng)
def _post(t): return t if isinstance(t, str) else _post(t[1]) + _post(t[2]) + t[0]
def _pre(t): return t if isinstance(t, str) else t[0] + _pre(t[1]) + _pre(t[2])
def _paren(t): return t if isinstance(t, str) else f'({_paren(t[1])} {t[0]} {_paren(t[2])})'
def _sdt_pre(rng, s, tree):
    r = _pre(tree); post = _post(tree)
    wrong = [x for x in dict.fromkeys([post, r[::-1], s]) if x != r]
    while len(wrong) < 3: wrong.append(r[1:] + r[0])
    return mcq(f'In the translation scheme below, the print action is the FIRST thing in each rule that has an operator (it runs before the operands are processed, as in a top-down translation of the same tree). What is printed for the input {s}?\nE → E + T {{ print("+") }} … (print before the operands)\nT → T * F {{ print("*") }} … (print before the operands)\nF → id {{ print(id.name) }}', r, wrong, steps(f'Parse {s} as {_paren(tree)} (* binds tighter, left-associative).', 'Print each operator before its two operands, left operand first.', f'Output: {r} (prefix form).'), rng=rng)

# ======================= Compiler: scope and activation records
@template('Compiler', 'Runtime environments / symbol table')
def k_scopes(rng):
    kind = rng.choice(['static', 'dynamic', 'depth'])
    if kind == 'depth':
        n = rng.randint(4, 9); return nat(f'A recursive function is defined as: fact(n) = (n ≤ 1) ? 1 : n × fact(n − 1). When main calls fact({n}), what is the maximum number of activation records of fact on the stack at the same time?', n, steps('Each call of fact(n) with n > 1 makes one more call before returning, so the calls pile up.', f'The calls are fact({n}), fact({n - 1}), …, fact(1), all active together.', f'That is {n} activation records.'))
    a, b, c = rng.sample(range(1, 50), 3); scope = kind
    prog = f'int x = {a};\nvoid f() {{ print(x); }}\nvoid g() {{ int x = {b}; f(); }}\nvoid h() {{ int x = {c}; g(); }}\nmain() {{ h(); }}'
    v = a if scope == 'static' else b
    return nat(f'A language allows nested calls and global variables. Under {scope.upper()} scoping, what does this program print?\n```\n{prog}\n```', v, steps('Call chain: main → h → g → f.', 'Static scoping: a name refers to the declaration visible where the function is written; dynamic scoping: to the most recent binding on the call stack.', f'In f, x is the global ({a}) under static scoping and the x of g ({b}, the nearest caller that declares x) under dynamic scoping.', f'Answer for {scope} scoping: {v}.'))

# ---- raw figure data kept with the questions so tests can recompute the answers independently
@data('q_cubenet')
def _(L): return {'cells': [list(c) for c in L['cells']], 'lab': {f'{r},{c}': v for (r, c), v in L['lab'].items()}, 'target': L['target']}
@data('m_quant_fig')
def _(L): return {'E': [list(e) for e in L['E']], 'which': L['which']}
@data('a_hash_chain_fig')
def _(L): return {'m': L['m'], 'keys': L['keys'], 'ask': L['ask'], 'tgt': L['tgt'], 'x': L.get('x')}
@data('n_path_fig')
def _(L): return {'links': L['links'], 'R': L['R'], 'M': L['M'], 'N': L['N'], 'hdr': L['hdr']}
@data('p_ll_fig')
def _(L): return {'vals': L['vals'], 'ops': L['ops'], 'k': L['k']}
