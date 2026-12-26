import itertools, math, random, subprocess, tempfile, os
from fractions import Fraction as F
from common import *
from t_pds_algo_toc_comp import _reg, run_c

# ======================= COA: ALU / control / memory interfacing / hazards / addressing / I/O
@template('COA', 'Instructions & addressing modes')
def c_addrmode(rng):
    base, off, idxr = rng.choice([100, 200, 500, 1000]), rng.choice([4, 8, 12, 20]), rng.choice([2, 3, 5]); mem = {base + off: rng.randint(1000, 2000), base: rng.randint(2000, 3000)}
    mode = rng.choice(['direct', 'indirect', 'base', 'indexed', 'pcrel'])
    mem[mem[base + off]] = rng.randint(50, 99); pc = rng.choice([400, 800, 1200])
    ea = {'direct': base + off, 'indirect': mem[base + off], 'base': base + off, 'indexed': base + idxr * 4, 'pcrel': pc + off}[mode]
    tbl = table_html_text(['Address', 'Memory content'], [[a, v] for a, v in sorted(mem.items())])
    desc = {'direct': f'direct addressing with address field {base + off}', 'indirect': f'indirect addressing with address field {base + off}', 'base': f'base-register addressing with base register = {base} and offset {off}',
            'indexed': f'indexed addressing with address field {base} and index register = {idxr} (each index step is 4 bytes, so the effective address is address field + 4 × index)', 'pcrel': f'PC-relative addressing with offset {off}, where the PC already holds {pc} (address of the next instruction)'}[mode]
    return nat(f'An instruction uses {desc}. Memory contents are shown below. What is the EFFECTIVE ADDRESS of the operand?\n{tbl}', ea, 'Direct: the address field. Indirect: the contents at that address. Base/index: add base (or scaled index) to the field. PC-relative: PC + offset.')

@template('COA', 'ALU / data path / control unit')
def c_ripple(rng):
    n = rng.choice([8, 16, 32, 64]); dc, ds = rng.choice([1, 2, 3]), rng.choice([2, 3, 4]); v = (n - 1) * dc + ds
    return nat(f'An {n}-bit ripple-carry adder is built from full adders. Each full adder takes {dc} ns to produce its carry-out and {ds} ns to produce its sum bit, after its carry-in is available (the first carry-in is available at time 0). What is the worst-case time, in ns, until the last sum bit is ready?', v, f'The carry ripples through {n - 1} stages ({n - 1} × {dc} ns), then the last stage needs {ds} ns for its sum.')

@template('COA', 'ALU / data path / control unit')
def c_controlstore(rng):
    n = rng.choice([64, 128, 256, 512]); ctrl = rng.choice([16, 24, 32, 40]); cond = rng.choice([2, 3, 4]); nxt = int(math.log2(n)); w = ctrl + cond + nxt
    return nat(f'A microprogrammed control unit has a control store of {n} microinstructions. Each microinstruction has {ctrl} control-signal bits, a {cond}-bit condition-select field and a next-address field wide enough to address every microinstruction. What is the total size of the control store in bits?', n * w, f'Width = {ctrl} + {cond} + {nxt} = {w} bits; total = {n} × {w}.')

@template('COA', 'Cache & memory hierarchy')
def c_chips(rng):
    cap, w = rng.choice([(64, 8), (128, 16), (256, 8), (32, 16)]); cc, cw = rng.choice([(16, 8), (8, 8), (16, 4), (32, 4), (8, 4)])
    if cc > cap or cw > w: return c_chips(rng)
    chips = (cap // cc) * (w // cw); sel = int(math.log2(cap // cc)); ask = rng.choice(['chips', 'select'])
    if ask == 'chips': return nat(f'A memory of {cap}K × {w} bits is built from chips of {cc}K × {cw} bits. How many chips are needed?', chips, f'({cap}/{cc}) rows × ({w}/{cw}) chips side by side.')
    return nat(f'A memory of {cap}K × {w} bits is built from chips of {cc}K × {cw} bits. How many of the address bits go to a decoder that selects the chip row?', sel, f'Rows = {cap // cc}; the decoder needs log₂({cap // cc}) = {sel} address bits.')

@template('COA', 'Pipelining, hazards, CPU performance')
def c_hazard(rng):
    n = rng.randint(4, 6); regs = ['R1', 'R2', 'R3', 'R4', 'R5']; ins = []
    for i in range(n):
        d = rng.choice(regs); s = [rng.choice(regs[:i + 1] if i else regs) for _ in range(2)]; ins.append((d, s))
    IF = [0] * n; ID = [0] * n; WB = [0] * n
    for i in range(n):
        IF[i] = 1 if i == 0 else max(IF[i - 1] + 1, ID[i - 1])
        need = IF[i] + 1 if i == 0 else max(IF[i] + 1, ID[i - 1] + 1)
        for j in range(i):
            if ins[j][0] in ins[i][1]: need = max(need, WB[j])
        ID[i] = need; WB[i] = ID[i] + 3
    prog = '\n'.join(f'I{i+1}: ADD {d}, {s[0]}, {s[1]}' for i, (d, s) in enumerate(ins))
    return nat(f'A 5-stage pipeline (IF, ID, EX, MEM, WB) has NO forwarding. A register is written in the first half of the WB cycle and read in the second half of the ID cycle, so a dependent instruction can read in the same cycle as the producer\'s WB. An instruction waits in ID until its operands are ready. How many clock cycles does this sequence take, from the first IF to the last WB?\n```\n{prog}\n```', WB[-1], 'Find each instruction\'s ID cycle: it cannot be earlier than the WB cycle of any earlier instruction that writes one of its sources. WB = ID + 3.')

@template('COA', 'I/O (interrupt, DMA, disk)')
def c_polling(rng):
    T = rng.choice([5, 10, 20, 50]); c = rng.choice([50, 100, 200]); v = c / (T * 1000) * 100
    return nat(f'The CPU polls a keyboard every {T} ms. Each poll costs {c} µs of CPU time. What percentage of the CPU is spent on polling? (3 decimals)', round(v, 3), f'{c} µs per {T * 1000} µs = {v:.4f}%.', tol=0.001)

# ======================= PDS
@template('PDS', 'Linked lists')
def p_list(rng):
    vals = [rng.randint(1, 20) for _ in range(rng.randint(5, 7))]; m = rng.choice([2, 3])
    src = f'''#include <stdio.h>
#include <stdlib.h>
struct node {{ int v; struct node *next; }};
int main() {{
    int a[] = {{{", ".join(map(str, vals))}}};
    struct node *head = NULL;
    for (int i = 0; i < {len(vals)}; i++) {{
        struct node *p = malloc(sizeof(struct node));
        p->v = a[i]; p->next = head; head = p;      /* insert at the front */
    }}
    struct node **pp = &head;
    while (*pp) {{
        if ((*pp)->v % {m} == 0) *pp = (*pp)->next; /* remove */
        else pp = &(*pp)->next;
    }}
    int sum = 0, pos = 0;
    for (struct node *p = head; p; p = p->next) sum += (++pos) * p->v;
    printf("%d", sum);
    return 0;
}}'''
    return nat(f'What does this C program print?\n```c\n{src}\n```', int(run_c(src)), 'Because each node is inserted at the FRONT, the list is the array in reverse. Then remove the multiples, and add up position × value from the head. (Verified by running the program.)')

@template('PDS', 'Arrays & hashing')
def p_rowmajor(rng):
    r, c = rng.choice([10, 20, 50, 100]), rng.choice([10, 20, 40, 100]); es = rng.choice([2, 4, 8]); base = rng.choice([1000, 2000, 4000]); i, j = rng.randint(1, r - 1), rng.randint(1, c - 1); lb = rng.choice([0, 1])
    order = rng.choice(['row-major', 'column-major'])
    ii, jj = i - 0, j - 0
    v = base + ((ii - lb) * c + (jj - lb)) * es if order == 'row-major' else base + ((jj - lb) * r + (ii - lb)) * es
    return nat(f'A two-dimensional array A[{lb}..{r - 1 + lb}][{lb}..{c - 1 + lb}] ({r} rows and {c} columns) stores elements of {es} bytes in {order} order. If A[{lb}][{lb}] is at address {base}, what is the address of A[{i}][{j}]?', v, 'Row-major: base + (row_index × columns + col_index) × size. Column-major: base + (col_index × rows + row_index) × size.')

@template('PDS', 'C programming (pointers, recursion, output)')
def p_byvalue(rng):
    a, b = rng.randint(1, 9), rng.randint(1, 9); k = rng.randint(2, 5)
    src = f'#include <stdio.h>\nvoid f(int x, int *y) {{\n    x = x + {k};\n    *y = *y + x;\n}}\nint main() {{\n    int a = {a}, b = {b};\n    f(a, &b);\n    f(b, &a);\n    printf("%d", a * 100 + b);\n    return 0;\n}}'
    return nat(f'What does this C program print?\n```c\n{src}\n```', int(run_c(src)), 'x is a copy (call by value) so changes to it vanish; *y is the caller\'s variable (through the pointer), so changes stick. Trace both calls.')

# ======================= ALGORITHMS
@template('Algorithms', 'Sorting, searching & data-structure ops')
def a_inversions(rng):
    arr = rng.sample(range(1, 40), rng.randint(6, 9)); inv = sum(1 for i in range(len(arr)) for j in range(i + 1, len(arr)) if arr[i] > arr[j])
    return nat(f'Bubble sort is run on the array {arr}. How many swaps does it perform in total?', inv, 'Each swap removes exactly one inversion (a pair that is out of order), so the number of swaps equals the number of inversions.')

@template('Algorithms', 'Sorting, searching & data-structure ops')
def a_bsearch(rng):
    n = rng.choice([100, 500, 1000, 5000, 10000, 100000]); v = math.floor(math.log2(n)) + 1
    return nat(f'What is the maximum number of comparisons binary search needs to search a sorted array of {n} elements (one three-way comparison per step)?', v, f'⌊log₂ {n}⌋ + 1 = {v}.')

@template('Algorithms', 'Asymptotics & recurrences')
def a_growth(rng):
    pool = [('n log n', lambda n: n * math.log2(n)), ('n²', lambda n: n ** 2), ('2ⁿ', lambda n: 2 ** n), ('n!', lambda n: math.factorial(n)), ('n³', lambda n: n ** 3), ('√n', lambda n: n ** .5), ('log n', lambda n: math.log2(n)), ('n^(log n)', lambda n: n ** math.log2(n))]
    ch = rng.sample(pool, 4); order = sorted(ch, key=lambda x: x[1](60))
    return mcq('Which list shows these functions in increasing order of asymptotic growth rate?', ' < '.join(x[0] for x in order), [' < '.join(x[0] for x in rng.sample(order, 4)) for _ in range(12)][:6], 'Compare using logarithms or by plugging in a large n: log n < √n < n < n log n < n² < n³ < n^(log n) < 2ⁿ < n!.', rng=rng)

# ======================= TOC
@template('TOC', 'CFG & PDA')
def t_palin(rng):
    n = rng.randint(3, 9); v = 2 ** math.ceil(n / 2)
    assert v == sum(1 for w in itertools.product('ab', repeat=n) if ''.join(w) == ''.join(w)[::-1])
    return nat(f'How many palindromes of length {n} are there over the alphabet {{a, b}}? (These are the strings generated by the grammar S → aSa | bSb | a | b | ε, restricted to length {n}.)', v, f'Choose the first ⌈{n}/2⌉ letters freely; the rest are forced: 2^{math.ceil(n / 2)}.')

@template('TOC', 'CFG & PDA')
def t_cnf(rng):
    n = rng.randint(4, 15); return nat(f'A context-free grammar in Chomsky normal form (rules A → BC or A → a) derives a string of length {n}. How many derivation steps (rule applications) does it take?', 2 * n - 1, f'{n - 1} steps of type A → BC to build {n} variables, then {n} steps A → a: {2 * n - 1}.')

FACTS_CFG = [('Every regular language is context-free', True), ('Every context-free language is regular', False), ('A deterministic PDA that accepts by final state is less powerful than a nondeterministic PDA', True), ('{wwᴿ} can be accepted by a deterministic PDA', False),
             ('A grammar with two different leftmost derivations for some string is ambiguous', True), ('Every ambiguous grammar describes an inherently ambiguous language', False), ('Context-free languages are closed under union', True), ('Context-free languages are closed under complement', False),
             ('Whether a given string is generated by a CFG is decidable', True), ('Whether two CFGs generate the same language is decidable', False), ('A PDA with two stacks is more powerful than a PDA with one stack', True), ('{aⁿbⁿ} is accepted by a deterministic PDA', True)]
_reg('t_cfg_facts', 'TOC', 'CFG & PDA', FACTS_CFG, 'Which of the following statements are TRUE?', 'CFL facts: DPDA ⊂ PDA; closed under union, concatenation, star, reversal, intersection with a regular language; not closed under intersection or complement; ambiguity and equivalence are undecidable but membership is decidable; two stacks give Turing power.')
FACTS_TM = [('The halting problem is undecidable', True), ('The halting problem is semi-decidable (recursively enumerable)', True), ('The complement of the halting problem is recursively enumerable', False), ('A multi-tape Turing machine can compute more than a single-tape machine', False),
            ('Rice\'s theorem says every non-trivial property of the language of a Turing machine is undecidable', True), ('A language is decidable if both it and its complement are recursively enumerable', True), ('Recursively enumerable languages are closed under complement', False),
            ('Deciding whether a Turing machine accepts at least one string is decidable', False), ('Every context-free language is decidable', True), ('A nondeterministic Turing machine accepts more languages than a deterministic one', False), ('Recursive languages are closed under intersection', True)]
_reg('t_tm_facts', 'TOC', 'Turing machines & undecidability', FACTS_TM, 'Which of the following statements are TRUE?', 'Decidable ⊂ recursively enumerable. A language is decidable iff both it and its complement are r.e. Rice\'s theorem makes every non-trivial semantic property undecidable. Extra tapes or nondeterminism do not add power.')
@template('TOC', 'Turing machines & undecidability')
def t_tmsteps(rng):
    R = {('q0', '0'): ('X', 'R', 'q1'), ('q0', 'Y'): ('Y', 'R', 'q3'), ('q1', '0'): ('0', 'R', 'q1'), ('q1', 'Y'): ('Y', 'R', 'q1'), ('q1', '1'): ('Y', 'L', 'q2'), ('q2', '0'): ('0', 'L', 'q2'), ('q2', 'Y'): ('Y', 'L', 'q2'), ('q2', 'X'): ('X', 'R', 'q0'), ('q3', 'Y'): ('Y', 'R', 'q3'), ('q3', '_'): ('_', 'R', 'acc')}
    n = rng.randint(1, 5); w = '0' * n + '1' * n; tape = list(w) + ['_']; st = 'q0'; pos = 0; steps = 0
    while st != 'acc':
        w_, d, st = R[(st, tape[pos])]; tape[pos] = w_; pos += 1 if d == 'R' else -1; steps += 1
        if pos >= len(tape): tape.append('_')
    tbl = table_html_text(['State', 'Read', 'Write', 'Move', 'Next'], [[k[0], k[1], v[0], v[1], v[2]] for k, v in R.items()])
    return nat(f'A Turing machine (blank is _, accepting state acc) has these transitions; any missing transition rejects.\n{tbl}\nHow many transitions does it make on the input {w}, up to the moment it enters acc?', steps, 'It marks one 0 as X and the matching 1 as Y each round, sweeping across the tape each time. Simulate step by step (the count was computed by running the machine).')

# ======================= COMPILER
@template('Compiler', 'Syntax-directed translation')
def k_sdd(rng):
    bits = ''.join(rng.choice('01') for _ in range(rng.randint(4, 6))); frac = ''.join(rng.choice('01') for _ in range(rng.randint(1, 3))); v = int(bits, 2) + int(frac, 2) / 2 ** len(frac)
    return nat(f'A syntax-directed definition computes the value of a binary number with a fraction. Integer-part bits are processed left to right with val = 2·val + bit (a synthesised attribute), and fractional bits contribute bit × 2^(−position). What is the value S.val for the input {bits}.{frac}? (Give the decimal value.)', v, f'Integer part {bits} = {int(bits, 2)}; fractional part 0.{frac} in binary = {int(frac, 2) / 2 ** len(frac)}.', tol=1e-6)

@template('Compiler', 'Runtime environments / symbol table')
def k_scope(rng):
    a, b = rng.sample(range(1, 9), 2); c = rng.choice([x for x in range(1, 9) if x not in (a, b)])
    code = f'int x = {a};\nvoid f() {{ print(x); }}\nvoid g() {{ int x = {b}; f(); }}\nvoid h() {{ int x = {c}; g(); f(); }}\nmain() {{ h(); }}'
    static = [a, a]; dyn = [b, c]
    wrong = [f'{a}, {b}', f'{b}, {a}', f'{c}, {a}', f'{b}, {b}', f'{c}, {c}']
    which = rng.choice(['dynamic', 'static']); ans = ', '.join(map(str, dyn if which == 'dynamic' else static))
    return mcq(f'Consider this program (print writes its argument). What is printed, in order, under {which} scoping?\n```\n{code}\n```', ans, [w for w in wrong if w != ans], 'Static scoping: a name refers to the declaration that textually encloses the function, so f always sees the global x. Dynamic scoping: it refers to the most recent binding on the call stack.', rng=rng)

@template('Compiler', 'Parsing (LL/LR/FIRST/FOLLOW)')
def k_lr0items(rng):
    gr = rng.choice([[['S', ['A', 'B']], ['A', ['a', 'A']], ['A', ['a']], ['B', ['b']]], [['S', ['a', 'S', 'b']], ['S', ['c']]], [['E', ['E', '+', 'T']], ['E', ['T']], ['T', ['T', '*', 'id']], ['T', ['id']]], [['S', ['A', 'a']], ['S', ['b', 'A', 'c']], ['A', ['d']]]])
    items = sum(len(r) + 1 for _, r in gr) + 1  # +1 for the augmenting production S' -> S (one item before, one after = 2)
    items = sum(len(r) + 1 for _, r in gr) + 2
    rules = '\n'.join(f'{l} → {" ".join(r)}' for l, r in gr)
    return nat(f'How many LR(0) items does the augmented grammar have? (First add S\' → S where S is the start symbol, then count every production with the dot in each possible position.)\n```\n{rules}\n```', items, 'A production with k symbols on the right has k + 1 items. Add up over all productions, including the added S\' → S (2 items).')

# ======================= OS
@template('OS', 'Synchronization/concurrency')
def o_sem(rng):
    s = rng.randint(0, 3); ops = [rng.choice('WS') for _ in range(rng.randint(7, 10))]
    val = s; blocked = 0
    for o in ops:
        if o == 'W':
            if val > 0: val -= 1
            else: blocked += 1
        else:
            if blocked > 0: blocked -= 1
            else: val += 1
    return nat(f'A counting semaphore is initialised to {s}. Different processes execute these operations in this order (W = wait/P, S = signal/V): {" ".join(ops)}. A wait on a zero semaphore blocks the process; a signal wakes one blocked process if there is one, otherwise it increments the semaphore. How many processes are blocked at the end?', blocked, 'Track the value and the number of blocked processes after each operation.')

@template('OS', 'Deadlock')
def o_dlmin(rng):
    n, m = rng.randint(3, 8), rng.randint(2, 5); ask = rng.choice(['safe', 'dead'])
    if ask == 'safe': return nat(f'{n} processes share identical units of one resource type. Each process needs at most {m} units at any time. What is the minimum total number of units that GUARANTEES the system can never deadlock?', n * (m - 1) + 1, f'Worst case each holds {m - 1} and waits for one more: {n}×({m}−1) = {n * (m - 1)} units deadlock; one more unit guarantees someone can finish.')
    return nat(f'{n} processes share identical units of one resource type. Each process needs at most {m} units at any time. What is the LARGEST number of units for which a deadlock is still possible?', n * (m - 1), f'Each of the {n} processes can hold {m - 1} units and wait for one more: {n}×({m}−1).')

@template('OS', 'File systems')
def o_inode(rng):
    B = rng.choice([1, 2, 4]) * 1024; P = rng.choice([4, 8]); d = rng.choice([10, 12]); ppb = B // P; levels = rng.choice([1, 2, 3])
    blocks = d + sum(ppb ** k for k in range(1, levels + 1)); size = blocks * B; unit = 1024 ** 2
    desc = {1: 'one single-indirect pointer', 2: 'one single-indirect and one double-indirect pointer', 3: 'single, double and triple indirect pointers'}[levels]
    return nat(f'A Unix-style inode has {d} direct block pointers and {desc}. Block size is {B // 1024} KB and each pointer is {P} bytes. What is the maximum file size in megabytes (1 MB = 1024 × 1024 bytes)? (2 decimals)', round(size / unit, 2), f'Pointers per block = {ppb}; data blocks = {d} + {" + ".join(f"{ppb}^{k}" for k in range(1, levels + 1))} = {blocks}.', tol=0.01)

@template('OS', 'Memory management/virtual memory')
def o_memalloc(rng):
    holes = [rng.choice([50, 100, 150, 200, 300, 400, 500]) for _ in range(5)]; reqs = [rng.choice([40, 90, 120, 180, 250, 350]) for _ in range(4)]; pol = rng.choice(['first fit', 'best fit', 'worst fit'])
    h = list(holes); placed = 0
    for r in reqs:
        c = [i for i, x in enumerate(h) if x >= r]
        if not c: continue
        i = c[0] if pol == 'first fit' else min(c, key=lambda i: h[i]) if pol == 'best fit' else max(c, key=lambda i: h[i]); h[i] -= r; placed += 1
    return nat(f'Free memory holes (in KB, in address order) are {", ".join(map(str, holes))}. Requests of {", ".join(map(str, reqs))} KB arrive in this order and are placed using {pol}. How many of the requests can be satisfied?', placed, 'Handle the requests one at a time and update the hole sizes after each placement. First fit takes the first big-enough hole, best fit the smallest big-enough hole, worst fit the largest.')

FACTS_THR = [('Threads of one process share the heap', True), ('Each thread has its own stack', True), ('Each thread has its own address space', False), ('Switching between threads of the same process is cheaper than switching between processes', True),
             ('fork() returns 0 in the child process', True), ('fork() returns the child\'s process id in the child', False), ('A zombie process has finished but still has a process-table entry', True), ('A system call always causes a switch to kernel mode', True),
             ('A process in the waiting state can move directly to running', False), ('Pipes can be used for inter-process communication', True), ('Shared memory is generally the fastest form of IPC', True)]
_reg('o_thr_facts', 'OS', 'System calls/processes/threads/IPC', FACTS_THR, 'Which of the following statements are TRUE?', 'Threads share code, data and heap but have their own stack and registers; a waiting process must become ready first; fork returns 0 to the child and the child pid to the parent.')

# ======================= DATABASES
@template('DBMS', 'ER/relational model')
def b_er(rng):
    e, mn, one_n, multi = rng.randint(3, 6), rng.randint(1, 3), rng.randint(1, 3), rng.randint(0, 2)
    return nat(f'An ER diagram has {e} strong entity sets, {mn} many-to-many relationship set(s), {one_n} one-to-many relationship set(s) (always total on the "many" side) and {multi} multivalued attribute(s) (each on a different entity). What is the minimum number of tables in the relational schema?', e + mn + multi, 'Each entity → a table; each M:N relationship → a table; each multivalued attribute → a table; each 1:N relationship is absorbed as a foreign key on the "many" side (no new table).')

@template('DBMS', 'Relational algebra/calculus/SQL')
def b_ra(rng):
    r, s = rng.randint(5, 60), rng.randint(5, 60); op = rng.choice(['x', 'union', 'inter', 'diff', 'join']); 
    d = {'x': (f'R × S', r * s, 'the Cartesian product always has |R|·|S| tuples'), 'union': ('R ∪ S (union-compatible)', r + s, 'at most |R| + |S| (when there is no overlap)'), 'inter': ('R ∩ S (union-compatible)', min(r, s), 'at most the smaller relation'), 'diff': ('R − S (union-compatible)', r, 'at most |R|'), 'join': ('the natural join of R and S, where R\'s foreign key refers to the primary key of S', r, 'each R tuple matches at most one S tuple')}[op]
    word = 'exactly' if op == 'x' else 'the MAXIMUM possible number of'
    return nat(f'Relation R has {r} tuples and relation S has {s} tuples. How many tuples are in {d[0]}? Give {word} tuples.', d[1], d[2][0].upper() + d[2][1:] + '.')

@template('DBMS', 'Indexing/file organization (B/B+)')
def b_btree(rng):
    p = rng.choice([3, 4, 5, 6, 8]); h = rng.choice([2, 3, 4]); mx = p ** (h - 1) * (p - 1)
    return nat(f'A B+ tree has order p = {p}: an internal node has at most {p} child pointers (so at most {p - 1} keys) and a leaf holds at most {p - 1} keys. The tree has height {h} (the root is level 1 and the leaves are at level {h}). What is the maximum number of keys that can be stored in the leaves?', mx, f'Level k has at most {p}^(k−1) nodes, so there are at most {p}^{h - 1} leaves with {p - 1} keys each.')

FACTS_TX = [('Every serial schedule is conflict serializable', True), ('Every conflict serializable schedule is view serializable', True), ('Every recoverable schedule is cascadeless', False), ('A cascadeless schedule is always recoverable', True),
            ('Strict 2PL schedules are cascadeless', True), ('Two-phase locking can deadlock', True), ('Timestamp ordering can lead to deadlock', False), ('In 2PL a transaction may acquire locks after releasing one', False),
            ('A dirty read reads data written by an uncommitted transaction', True), ('Atomicity is ensured by the recovery manager', True), ('Isolation is ensured by the concurrency-control manager', True)]
_reg('b_tx_facts', 'DBMS', 'Transactions/concurrency control', FACTS_TX, 'Which of the following statements are TRUE?', 'Serial ⊂ conflict serializable ⊂ view serializable. Strict ⊂ cascadeless ⊂ recoverable. 2PL guarantees serializability, not deadlock freedom; timestamp ordering has no deadlocks but may restart transactions.')

# ======================= NETWORKS
@template('CN', 'Data link (errors, MAC, Ethernet)')
def n_csma(rng):
    bw = rng.choice([10, 100, 1000]); d = rng.choice([1000, 2000, 2500, 5000]); v = 2e8; bits = 2 * d / v * bw * 1e6
    return nat(f'A CSMA/CD Ethernet segment runs at {bw} Mbps and has a maximum length of {d} m. Signals travel at 2×10⁸ m/s. What is the minimum frame size, in bytes, that lets the sender detect every collision? (Ignore jam time; 2 decimals if needed)', round(bits / 8, 2), 'The sender must still be transmitting when the collision signal returns: frame time ≥ 2 × propagation delay, so size = 2 × d/v × bandwidth.', tol=0.01)

@template('CN', 'Data link (errors, MAC, Ethernet)')
def n_hamming(rng):
    n = rng.choice([5, 6, 7, 8]); cw = rng.sample(range(2 ** n), rng.randint(3, 4)); dmin = min(bin(a ^ b).count('1') for a, b in itertools.combinations(cw, 2))
    return nat(f'A code uses these {n}-bit codewords: {", ".join(format(c, f"0{n}b") for c in cw)}. What is the largest number of bit errors that this code is guaranteed to DETECT?', dmin - 1, f'The minimum Hamming distance between two codewords is {dmin}; a code with minimum distance d detects up to d − 1 errors.')

@template('CN', 'Application (DNS, HTTP)')
def n_dns(rng):
    rl = rng.choice([2, 5, 10]); root = rng.choice([30, 40, 60]); tld = rng.choice([20, 30]); auth = rng.choice([10, 15, 25]); cached = rng.choice(['none', 'root', 'tld'])
    t = rl + (0 if cached != 'none' else root) + (tld if cached != 'tld' else 0) + auth if cached != 'tld' else rl + auth
    if cached == 'root': t = rl + tld + auth
    if cached == 'none': t = rl + root + tld + auth
    txt = {'none': 'Nothing is cached anywhere.', 'root': 'The root server\'s answer (the address of the TLD server) is already cached at the local resolver.', 'tld': 'The TLD server\'s answer (the address of the authoritative server) is already cached at the local resolver.'}[cached]
    return nat(f'A host asks its local resolver for the IP address of a name, using iterative resolution. Round-trip times: host ↔ local resolver {rl} ms, resolver ↔ root server {root} ms, resolver ↔ TLD server {tld} ms, resolver ↔ authoritative server {auth} ms. {txt} What is the total resolution time seen by the host, in ms? (Ignore processing time.)', t, 'Add the host–resolver round trip and one round trip to each server the resolver still has to ask.')

@template('CN', 'Routing (DV/LS)')
def n_dv_fig(rng):
    n = rng.choice([5, 6]); E = _wg(rng, n); rounds = rng.randint(1, 3); INF = 10 ** 9; D = [INF] * n; D[0] = 0
    for _ in range(rounds):
        nd = list(D)
        for (u, v), w in E.items():
            nd[u] = min(nd[u], D[v] + w); nd[v] = min(nd[v], D[u] + w)
        D = nd
    tgt = rng.randint(2, n - 1)
    return nat(f'Routers run distance-vector routing on the network in the figure (link costs on the edges). In each round every router sends its vector to its neighbours and then updates its own. All routers start knowing only themselves (distance 0 to itself). After {rounds} round(s), what is router A\'s distance to router {chr(65 + tgt)}? (Enter 999999999 if it is still unknown.)', D[tgt], f'After k rounds a router knows the best path that uses at most k links. Round by round vectors: A = {D}.', svg=graph_svg(n, list(E), weights=E))
def _wg(rng, n):
    edges = {(i, i + 1): rng.randint(1, 9) for i in range(n - 1)}; allp = [p for p in itertools.combinations(range(n), 2) if p not in edges]
    for p in rng.sample(allp, min(rng.randint(2, 4), len(allp))): edges[p] = rng.randint(1, 9)
    return edges

# ======================= DIGITAL LOGIC
@template('Digital Logic', 'Combinational circuits')
def d_blocks(rng):
    k = rng.choice([2, 3, 4]); n = 2 * k
    def tree(width, size_in):  # number of size_in:1 muxes to build a width:1 mux
        cnt, w = 0, width
        while w > 1: w //= size_in; cnt += w
        return cnt
    big = 4 ** k if rng.random() < .5 else 2 ** n
    src = rng.choice([2, 4]); 
    if big == 4 ** k and src == 4: pass
    if src == 4 and big < 4: return d_blocks(rng)
    if math.log(big, src) != int(math.log(big, src)): src = 2
    v = tree(big, src)
    return nat(f'How many {src}-to-1 multiplexers are needed to build a single {big}-to-1 multiplexer (using a tree of multiplexers)?', v, f'Each level divides the number of inputs by {src}: ' + ' + '.join(str(big // src ** i) for i in range(1, int(math.log(big, src)) + 1)) + f' = {v}.')

@template('Digital Logic', 'Sequential circuits')
def d_ffcount(rng):
    m = rng.randint(5, 200); ff = math.ceil(math.log2(m)); kind = rng.choice(['counter', 'states'])
    if kind == 'counter': return nat(f'What is the minimum number of flip-flops needed to build a modulo-{m} counter?', ff, f'Need 2^n ≥ {m} states: n = ⌈log₂ {m}⌉ = {ff}.')
    return nat(f'A finite state machine has {m} states. What is the minimum number of flip-flops needed to encode its state?', ff, f'⌈log₂ {m}⌉ = {ff}.')

# ======================= MATHS (more)
@template('Maths', 'Linear algebra')
def m_det3(rng):
    A = [[rng.randint(-4, 5) for _ in range(3)] for _ in range(3)]
    det = (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0]) + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))
    k = rng.choice([2, 3]); ask = rng.choice(['det', 'scaled'])
    rows = '\n'.join('  '.join(f'{x:3d}' for x in r) for r in A)
    if ask == 'det': return nat(f'Find the determinant of the matrix\n```\n{rows}\n```', det, 'Expand along the first row (cofactors) or use row operations.')
    return nat(f'The determinant of the 3 × 3 matrix A below is d. What is det({k}A)?\n```\n{rows}\n```', k ** 3 * det, f'For an n × n matrix det(kA) = kⁿ det(A) = {k}³ × {det}.')

@template('Maths', 'Calculus')
def m_extrema(rng):
    p, q = rng.sample(range(-4, 5), 2)
    while (p + q) % 2: p, q = rng.sample(range(-4, 5), 2)
    f = lambda x: x ** 3 - F(3 * (p + q), 2) * x ** 2 + 3 * p * q * x
    lo, hi = min(p, q), max(p, q); ask = rng.choice(['max', 'min'])
    v = f(lo) if ask == 'max' else f(hi)
    c2s = F(3 * (p + q), 2); poly = 'x³' + (f' − {c2s}x²' if c2s > 0 else f' + {-c2s}x²' if c2s < 0 else '') + (f' + {3 * p * q}x' if 3 * p * q > 0 else f' − {-3 * p * q}x' if 3 * p * q < 0 else '')
    return nat(f'For f(x) = {poly}, what is the value of f at its local {"maximum" if ask == "max" else "minimum"}?', float(v), f'f′(x) = 3(x − {p})(x − {q}), so the critical points are x = {p} and x = {q}; the smaller one is the local maximum.'.replace('{', '').replace('}', ''), tol=0.01)

@template('Maths', 'Probability & statistics')
def m_expect(rng):
    vals = sorted(rng.sample(range(1, 12), 4)); w = [rng.randint(1, 6) for _ in vals]; tot = sum(w); E = sum(v * x for v, x in zip(vals, w)) / tot; Ex2 = sum(v * v * x for v, x in zip(vals, w)) / tot
    ask = rng.choice(['mean', 'var'])
    tab = table_html_text(['x'] + vals.__class__(map(str, vals)), [['P(X = x)'] + [f'{x}/{tot}' for x in w]])
    if ask == 'mean': return nat(f'A random variable X has this distribution.\n{tab}\nWhat is E[X]? (2 decimals)', round(E, 2), 'E[X] = Σ x·P(x).', tol=0.01)
    return nat(f'A random variable X has this distribution.\n{tab}\nWhat is Var(X)? (2 decimals)', round(Ex2 - E * E, 2), 'Var(X) = E[X²] − (E[X])².', tol=0.01)

@template('Maths', 'Sets, relations, functions, groups, lattices')
def m_group(rng):
    ms = rng.choice([[2, 4], [2, 3, 4], [4, 6], [2, 6], [3, 6], [2, 2, 4]]); selfinv = sum(1 for t in itertools.product(*[range(m) for m in ms]) if all((2 * x) % m == 0 for x, m in zip(t, ms)))
    return nat(f'In the group Z{"×Z".join(f"{m}" for m in ms).join(["", ""])} under component-wise addition modulo the respective numbers, how many elements are their own inverse (a + a = identity)?'.replace('Z' + '×Z'.join(map(str, ms)), '×'.join(f'Z{m}' for m in ms)), selfinv, 'An element is its own inverse when 2x ≡ 0 in every component; in Zm that has gcd(2, m) solutions.')

@template('Maths', 'Graph theory')
def m_planar(rng):
    n = rng.randint(5, 20); tri = rng.random() < .5
    return nat(f'What is the maximum number of edges in a simple planar graph with {n} vertices{" that has no triangles (no cycle of length 3)" if tri else ""}?', 2 * n - 4 if tri else 3 * n - 6, 'Euler\'s formula gives E ≤ 3n − 6 for simple planar graphs with n ≥ 3, and E ≤ 2n − 4 if there are no triangles.')

# ======================= APTITUDE (more)
@template('Aptitude', 'Quantitative aptitude')
def q_interest(rng):
    P, r, t = rng.choice([1000, 2000, 5000, 10000]), rng.choice([5, 8, 10, 12]), rng.choice([2, 3]); ci = P * (1 + r / 100) ** t - P; si = P * r * t / 100
    return nat(f'What is the difference between the compound interest (compounded yearly) and the simple interest on {P} at {r}% per year for {t} years? (2 decimals)', round(ci - si, 2), f'CI = P(1+r)^t − P = {ci:.2f}; SI = Prt/100 = {si:.2f}.', tol=0.01)

@template('Aptitude', 'Quantitative aptitude')
def q_mixture(rng):
    a, b = rng.sample([20, 30, 40, 50, 60], 2); c = (a + b) // 2 + rng.choice([-5, 0, 5]); 
    if not (min(a, b) < c < max(a, b)): return q_mixture(rng)
    ratio = F(abs(b - c), abs(c - a))
    return nat(f'Milk costs ₹{a} per litre in one shop and ₹{b} per litre in another. In what ratio (first : second, as a single number first/second, 2 decimals) must they be mixed so that the mixture costs ₹{c} per litre?', round(float(ratio), 2), f'Alligation: first : second = (b − c) : (c − a) = {abs(b-c)} : {abs(c-a)}.', tol=0.01)

@template('Aptitude', 'Analytical aptitude')
def q_syll(rng):
    items = [('All cats are animals. All animals are living things.', 'All cats are living things', True), ('Some pens are books. All books are papers.', 'Some pens are papers', True), ('All roses are flowers. Some flowers fade.', 'Some roses fade', False),
             ('No fish is a bird. Some birds fly.', 'Some fish do not fly', False), ('All engineers are graduates. Some graduates are artists.', 'Some engineers are artists', False), ('All squares are rectangles. No rectangle is a circle.', 'No square is a circle', True),
             ('Some doctors are teachers. All teachers are readers.', 'Some doctors are readers', True), ('No dogs are cats. All cats are pets.', 'No dogs are pets', False)]
    ch = rng.sample(items, 4)
    return msq('For each pair of statements, which conclusions DEFINITELY follow?', [(f'"{p}" ⇒ "{c}"', t) for p, c, t in ch] if any(t for _, _, t in ch) and not all(t for _, _, t in ch) else [(f'"{p}" ⇒ "{c}"', t) for p, c, t in items[:4]], 'Draw Venn diagrams: a conclusion follows only if it is true in EVERY diagram that fits the statements.', rng=rng)

@template('Digital Logic', 'Combinational circuits')
def d_muxfunc(rng):
    sel = ['A', 'B']; data = [rng.choice(['0', '1', 'C', "C'"]) for _ in range(4)]
    def ev(a, b, c):
        d = data[a * 2 + b]; return {'0': 0, '1': 1, 'C': c, "C'": 1 - c}[d]
    ones = sum(ev(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1))
    return nat(f'A 4-to-1 multiplexer has select inputs S1 = A (most significant) and S0 = B. Its data inputs I0, I1, I2, I3 are connected to {", ".join(data)} respectively (C\' means the complement of C). For how many of the 8 combinations of (A, B, C) is the output 1?', ones, 'For each value of (A, B) the multiplexer passes one data input; then count the values of C for which that input is 1.')

@template('Digital Logic', 'Combinational circuits')
def d_adder(rng):
    n = rng.choice([4, 5, 6]); a, b, cin = rng.randint(0, 2 ** n - 1), rng.randint(0, 2 ** n - 1), rng.randint(0, 1); s = a + b + cin; ask = rng.choice(['cout', 'sum'])
    if ask == 'cout': return nat(f'A {n}-bit binary adder adds A = {format(a, f"0{n}b")} and B = {format(b, f"0{n}b")} with a carry-in of {cin}. What is the carry-out of the most significant stage (0 or 1)?', s >> n, 'Add the three numbers; the carry-out is the bit above the top sum bit.')
    return nat(f'A {n}-bit binary adder adds A = {format(a, f"0{n}b")} and B = {format(b, f"0{n}b")} with a carry-in of {cin}. What is the decimal value of its {n}-bit sum output (without the carry-out)?', s % 2 ** n, f'{a} + {b} + {cin} = {s}; keep the low {n} bits.')

@template('Digital Logic', 'Combinational circuits')
def d_decoder(rng):
    n = rng.choice([2, 3, 4]); k = rng.randint(2, 2 ** n - 1); ms = sorted(rng.sample(range(2 ** n), k)); ask = rng.choice(['or', 'lines'])
    if ask == 'or': return nat(f'An {n}-to-{2 ** n} decoder with active-high outputs (one output is 1 for each input combination) feeds an OR gate that is connected to outputs {", ".join("D" + str(m) for m in ms)}. For how many of the {2 ** n} input combinations is the OR output 1?', k, 'The OR output is 1 exactly when the decoder activates one of the connected outputs.')
    return nat(f'How many output lines does a decoder with {n} inputs and an enable input have?', 2 ** n, f'{n} inputs select one of 2^{n} outputs.')
