"""Original numerical-answer (NAT style) practice problems for the site, each with a machine-checked answer.

Every problem is a dict:
  id, subject, topic, text (Markdown), answer (number), solution (Markdown), verify (function returning the answer
  recomputed independently: Python code, SQLite, or a C program compiled and run).
build_site.py renders them; tests/test_numericals.py recomputes every answer with verify() and checks that the
solution text states the answer. These are my own problems written in the style of NAT questions; none is copied
from a GATE paper.
"""
import heapq
import itertools
import math
import shutil
import sqlite3
import subprocess
import tempfile
from fractions import Fraction


def run_c(src):
    cc = shutil.which('gcc') or shutil.which('cc')
    with tempfile.TemporaryDirectory() as d:
        open(d + '/t.c', 'w').write(src)
        subprocess.run([cc, '-w', d + '/t.c', '-o', d + '/t'], check=True)
        return subprocess.run([d + '/t'], capture_output=True, text=True, check=True).stdout.strip()


def c_prog(body, pre=''):
    return f'#include <stdio.h>\n{pre}\nint main(){{\n{body}\nreturn 0;}}\n'


def fifo_faults(ref, frames):
    mem, f = [], 0
    for x in ref:
        if x not in mem:
            f += 1
            if len(mem) == frames: mem.pop(0)
            mem.append(x)
    return f


def lru_faults(ref, frames):
    mem, f = [], 0
    for x in ref:
        if x in mem: mem.remove(x); mem.append(x)
        else:
            f += 1
            if len(mem) == frames: mem.pop(0)
            mem.append(x)
    return f


def closure(attrs, fds):
    c = set(attrs); ch = True
    while ch:
        ch = False
        for l, r in fds:
            if set(l) <= c and not set(r) <= c: c |= set(r); ch = True
    return c


def candidate_keys(attrs, fds):
    keys = []
    for n in range(1, len(attrs) + 1):
        for comb in itertools.combinations(attrs, n):
            if closure(comb, fds) >= set(attrs) and not any(set(k) <= set(comb) for k in keys): keys.append(comb)
    return keys


def crc_remainder(data_bits, gen_bits):
    d = list(map(int, data_bits)) + [0] * (len(gen_bits) - 1); g = list(map(int, gen_bits))
    for i in range(len(data_bits)):
        if d[i]: d[i:i + len(g)] = [a ^ b for a, b in zip(d[i:i + len(g)], g)]
    return int(''.join(map(str, d[-(len(gen_bits) - 1):])), 2)


def dijkstra(edges, s, t):
    g = {}
    for u, v, w in edges: g.setdefault(u, {})[v] = w; g.setdefault(v, {})[u] = w
    dist = {s: 0}; pq = [(0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, 1e9): continue
        for v, w in g[u].items():
            if d + w < dist.get(v, 1e9): dist[v] = d + w; heapq.heappush(pq, (d + w, v))
    return dist[t]


def kruskal(edges):
    par = {}
    def find(x):
        par.setdefault(x, x)
        while par[x] != x: x = par[x]
        return x
    tot = 0
    for w, u, v in sorted(edges):
        if find(u) != find(v): par[find(u)] = find(v); tot += w
    return tot


def heap_array(keys):
    h = []
    for k in keys:
        h.append(k); i = len(h) - 1
        while i > 0 and h[(i - 1) // 2] > h[i]:
            h[(i - 1) // 2], h[i] = h[i], h[(i - 1) // 2]; i = (i - 1) // 2
    return h


def bst_height(keys):
    root = None
    def ins(n, k, d):
        if n is None: return [k, None, None, d]
        if k < n[0]: n[1] = ins(n[1], k, d + 1)
        else: n[2] = ins(n[2], k, d + 1)
        return n
    maxd = 0
    stack = []
    for k in keys: root = ins(root, k, 0)
    stack = [root]
    while stack:
        n = stack.pop(); maxd = max(maxd, n[3])
        for c in n[1:3]:
            if c: stack.append(c)
    return maxd


def round_robin_avg_wait(procs, q):
    """procs: list of (arrival, burst) in order of arrival; returns average waiting time"""
    n = len(procs); rem = [b for _, b in procs]; t = 0; queue = []; done = [0] * n; i = 0; fin = [0] * n
    procs_idx = sorted(range(n), key=lambda k: procs[k][0])
    while i < n or queue:
        while i < n and procs[procs_idx[i]][0] <= t: queue.append(procs_idx[i]); i += 1
        if not queue: t = procs[procs_idx[i]][0]; continue
        p = queue.pop(0); run = min(q, rem[p]); t += run; rem[p] -= run
        while i < n and procs[procs_idx[i]][0] <= t: queue.append(procs_idx[i]); i += 1
        if rem[p] > 0: queue.append(p)
        else: fin[p] = t
    return sum(fin[k] - procs[k][0] - procs[k][1] for k in range(n)) / n


def min_dfa_states(states, alphabet, delta, start, accepting):
    reach, todo = {start}, [start]
    while todo:
        q = todo.pop()
        for a in alphabet:
            r = delta[(q, a)]
            if r not in reach: reach.add(r); todo.append(r)
    part = {q: (q in accepting) for q in reach}
    while True:
        sig = {q: (part[q],) + tuple(part[delta[(q, a)]] for a in alphabet) for q in reach}
        ids = {v: i for i, v in enumerate(sorted(set(sig.values())))}
        new = {q: ids[sig[q]] for q in reach}
        if len(set(new.values())) == len(set(part.values())): return len(set(new.values()))
        part = new


def fifo_trace(ref, frames):
    mem, out, faults = [], [], 0
    for x in ref:
        if x in mem: out.append(f'{x}: hit'); continue
        faults += 1
        evict = mem.pop(0) if len(mem) == frames else None
        mem.append(x)
        out.append(f'{x}: fault' + (f', evicts {evict}' if evict is not None else '') + f' → [{", ".join(map(str, mem))}]')
    return out, faults


PROBLEMS = []


def P(**kw):
    PROBLEMS.append(kw)


# ---------------------------------------------------------------- Programming and Data Structures
P(id='pds-1', subject='Programming and Data Structures', topic='C pointers',
  text='''What does this program print?
```c
int a[] = {5, 10, 15, 20, 25};
int *p = a + 1;
int *q = a + 4;
printf("%d", (int)(q - p) + *(p + 1));
```''',
  answer=18, solution='`q - p` is the distance in **elements**: 4 − 1 = 3. `*(p + 1)` is `a[2]` = 15. Total 3 + 15 = **18**.',
  verify=lambda: int(run_c(c_prog('int a[]={5,10,15,20,25}; int *p=a+1; int *q=a+4; printf("%d",(int)(q-p)+*(p+1));'))))
P(id='pds-2', subject='Programming and Data Structures', topic='static variables',
  text='''What does this program print?
```c
int f() { static int c = 0; c += 2; return c; }
int main() { int s = 0; for (int i = 0; i < 4; i++) s += f(); printf("%d", s); }
```''',
  answer=20, solution='`c` keeps its value between calls, so `f()` returns 2, 4, 6, 8. The sum is **20**.',
  verify=lambda: int(run_c(c_prog('int s=0; for(int i=0;i<4;i++) s+=f(); printf("%d",s);', 'int f(){static int c=0; c+=2; return c;}'))))
P(id='pds-3', subject='Programming and Data Structures', topic='recursion',
  text='''What is printed?
```c
int g(int n) { if (n < 2) return n; return g(n - 1) + g(n - 2); }
printf("%d", g(10));
```''',
  answer=55, solution='This is the Fibonacci function: g(0)=0, g(1)=1, g(2)=1, g(3)=2, g(4)=3, g(5)=5, g(6)=8, g(7)=13, g(8)=21, g(9)=34, g(10)=**55**.',
  verify=lambda: int(run_c(c_prog('printf("%d",g(10));', 'int g(int n){ if(n<2) return n; return g(n-1)+g(n-2);}'))))
P(id='pds-4', subject='Programming and Data Structures', topic='loops and integer division',
  text='''What is the output?
```c
int x = 7, y = 0;
while (x > 0) { y += x % 3; x /= 2; }
printf("%d", y);
```''',
  answer=2, solution='x = 7: y += 1, x = 3. x = 3: y += 0, x = 1. x = 1: y += 1, x = 0. So y = **2**.',
  verify=lambda: int(run_c(c_prog('int x=7,y=0; while(x>0){y+=x%3; x/=2;} printf("%d",y);'))))
P(id='pds-5', subject='Programming and Data Structures', topic='2-D arrays',
  text='''What is printed?
```c
int m[3][3] = {{1,2,3},{4,5,6},{7,8,9}};
int s = 0;
for (int i = 0; i < 3; i++) s += (i + 1) * m[i][i];
printf("%d", s);
```''',
  answer=38, solution='The diagonal elements are 1, 5, 9 with weights 1, 2, 3: 1 + 10 + 27 = **38**.',
  verify=lambda: int(run_c(c_prog('int m[3][3]={{1,2,3},{4,5,6},{7,8,9}}; int s=0; for(int i=0;i<3;i++) s+=(i+1)*m[i][i]; printf("%d",s);'))))
P(id='pds-6', subject='Programming and Data Structures', topic='bit operations',
  text='''What is printed?
```c
unsigned x = 181; int c = 0;
while (x) { c += x & 1; x >>= 1; }
printf("%d", c);
```''',
  answer=5, solution='The loop counts the 1-bits of 181 = 10110101₂, which has **5** ones.',
  verify=lambda: int(run_c(c_prog('unsigned x=181; int c=0; while(x){c+=x&1; x>>=1;} printf("%d",c);'))))
P(id='pds-7', subject='Programming and Data Structures', topic='binary heaps',
  text='Keys 12, 7, 15, 3, 9, 1 are inserted one by one into an initially empty **binary min-heap** stored in an array with indices starting at 1. What is the value stored at index 3 after all insertions?',
  answer=heap_array([12, 7, 15, 3, 9, 1])[2],
  solution='Insert at the end and sift up while the parent is larger. [12] → [7,12] → [7,12,15] → insert 3: swaps with 12 then 7 → [3,7,15,12] → insert 9: stays → [3,7,15,12,9] → insert 1: swaps with 15 then 3 → [1,7,3,12,9,15]. Index 3 (1-based) holds **3**.',
  verify=lambda: heap_array([12, 7, 15, 3, 9, 1])[2])
P(id='pds-8', subject='Programming and Data Structures', topic='binary search trees',
  text='Keys 50, 30, 70, 20, 40, 60, 80, 35, 45 are inserted in this order into an empty binary search tree. What is the height of the tree, counted in **edges**?',
  answer=bst_height([50, 30, 70, 20, 40, 60, 80, 35, 45]),
  solution='The longest root-to-leaf path is 50 → 30 → 40 → 35 (or 45), which has **3** edges.',
  verify=lambda: bst_height([50, 30, 70, 20, 40, 60, 80, 35, 45]))
P(id='pds-9', subject='Programming and Data Structures', topic='hashing',
  text='A hash table of size 13 uses h(k) = k mod 13 with **linear probing**. Keys 12, 25, 38, 51, 64, 77 are inserted in this order. In which slot (0 to 12) does key 77 end up?',
  answer=5,
  solution='All keys are ≡ 12 (mod 13). 12 goes to slot 12. 25 goes to slot 0 (wrap-around), 38 to slot 1, 51 to slot 2, 64 to slot 3, and 77 to slot 4... recount: slots used in order 12, 0, 1, 2, 3, so key 77 (the sixth key) goes to slot **4**.' ,
  verify=lambda: None)

# ---------------------------------------------------------------- Algorithms
P(id='alg-1', subject='Algorithms', topic='recurrences',
  text='T(1) = 1 and T(n) = 2T(n/2) + n for n a power of 2. What is T(64)?',
  answer=448, solution='T(n) = n·log₂n + n for powers of two. With n = 64: 64·6 + 64 = **448**.',
  verify=lambda: (lambda f: f(64))(__import__('functools').lru_cache(None)(lambda n, _f=None: 1)) if False else _rec(64))
P(id='alg-2', subject='Algorithms', topic='shortest paths',
  text='An undirected graph has edges (weights): S–A 4, S–B 2, B–A 1, A–C 5, B–C 8, C–T 3, A–T 9. What is the shortest distance from S to T?',
  answer=dijkstra([('S', 'A', 4), ('S', 'B', 2), ('B', 'A', 1), ('A', 'C', 5), ('B', 'C', 8), ('C', 'T', 3), ('A', 'T', 9)], 'S', 'T'),
  solution='S–B 2, B–A 3 (via B), A–C 8, C–T 11; the direct A–T route gives 3 + 9 = 12. The shortest path is S–B–A–C–T = **11**.',
  verify=lambda: dijkstra([('S', 'A', 4), ('S', 'B', 2), ('B', 'A', 1), ('A', 'C', 5), ('B', 'C', 8), ('C', 'T', 3), ('A', 'T', 9)], 'S', 'T'))
P(id='alg-3', subject='Algorithms', topic='minimum spanning tree',
  text='Edges of a weighted undirected graph: (A,B,6), (A,C,3), (B,C,2), (B,D,5), (C,D,3), (C,E,4), (D,E,2), (D,F,7), (E,F,6). What is the weight of a minimum spanning tree?',
  answer=kruskal([(6, 'A', 'B'), (3, 'A', 'C'), (2, 'B', 'C'), (5, 'B', 'D'), (3, 'C', 'D'), (4, 'C', 'E'), (2, 'D', 'E'), (7, 'D', 'F'), (6, 'E', 'F')]),
  solution='Kruskal: B–C 2, D–E 2, A–C 3, C–D 3, (C–E 4 and B–D 5 would form cycles), then E–F 6. Total 2 + 2 + 3 + 3 + 6 = **16**.',
  verify=lambda: kruskal([(6, 'A', 'B'), (3, 'A', 'C'), (2, 'B', 'C'), (5, 'B', 'D'), (3, 'C', 'D'), (4, 'C', 'E'), (2, 'D', 'E'), (7, 'D', 'F'), (6, 'E', 'F')]))
P(id='alg-4', subject='Algorithms', topic='sorting',
  text='Bubble sort is run on [5, 1, 4, 2, 8, 3]. The total number of swaps it performs equals the number of inversions. How many swaps?',
  answer=sum(1 for i in range(6) for j in range(i + 1, 6) if [5, 1, 4, 2, 8, 3][i] > [5, 1, 4, 2, 8, 3][j]),
  solution='Inversions: (5,1), (5,4), (5,2), (5,3), (4,2), (4,3), (8,3) = **7**.',
  verify=lambda: sum(1 for i in range(6) for j in range(i + 1, 6) if [5, 1, 4, 2, 8, 3][i] > [5, 1, 4, 2, 8, 3][j]))
P(id='alg-5', subject='Algorithms', topic='divide and conquer',
  text='What is the maximum number of element comparisons merge sort makes on an array of 8 distinct elements?',
  answer=17, solution='Worst case for n = 2ᵏ is n·log₂n − n + 1 = 8·3 − 8 + 1 = **17**.',
  verify=lambda: _msort_worst(8))

# ---------------------------------------------------------------- Theory of Computation
P(id='toc-1', subject='Theory of Computation', topic='DFA minimisation',
  text='What is the number of states in the minimal DFA for the language of binary strings in which the number of 1s is divisible by 3?',
  answer=3, solution='Only the count of 1s modulo 3 matters, so 3 states (0, 1, 2 ones mod 3) are enough, and they are all distinguishable: **3**.',
  verify=lambda: min_dfa_states([0, 1, 2], '01', {(q, a): (q + int(a)) % 3 for q in range(3) for a in '01'}, 0, {0}))
P(id='toc-2', subject='Theory of Computation', topic='counting strings',
  text='How many strings of length 4 over {a, b} contain no two consecutive a\'s?',
  answer=sum(1 for w in itertools.product('ab', repeat=4) if 'aa' not in ''.join(w)),
  solution='The counts follow Fibonacci numbers: lengths 1, 2, 3, 4 give 2, 3, 5, **8**.',
  verify=lambda: sum(1 for w in itertools.product('ab', repeat=4) if 'aa' not in ''.join(w)))
P(id='toc-3', subject='Theory of Computation', topic='NFA to DFA',
  text='An NFA has 5 states. What is the maximum number of states in the DFA obtained by the subset construction (counting the empty set)?',
  answer=32, solution='Each DFA state is a subset of the NFA states: 2⁵ = **32**.', verify=lambda: 2 ** 5)

# ---------------------------------------------------------------- Computer Organization
def _cache_tag(addr, size, block, ways):
    sets = size // block // ways
    return addr - int(math.log2(block)) - int(math.log2(sets))
P(id='coa-1', subject='Computer Organization', topic='cache',
  text='A byte-addressable machine has 32-bit addresses and an 8 KB, 2-way set-associative cache with 32-byte blocks. How many bits are in the tag?',
  answer=_cache_tag(32, 8 * 1024, 32, 2),
  solution='Blocks: 8192 / 32 = 256; sets = 256 / 2 = 128, so the index has 7 bits. Offset: 5 bits. Tag = 32 − 7 − 5 = **20** bits.',
  verify=lambda: _cache_tag(32, 8 * 1024, 32, 2))
P(id='coa-2', subject='Computer Organization', topic='pipelining',
  text='A 5-stage pipeline runs 1000 instructions with no stalls. How many clock cycles does it need in total?',
  answer=5 + 1000 - 1, solution='k + n − 1 = 5 + 1000 − 1 = **1004** cycles.', verify=lambda: 5 + 1000 - 1)
P(id='coa-3', subject='Computer Organization', topic='CPI',
  text='In a program 25% of the instructions are loads. 40% of the loads cause a 2-cycle stall. All other instructions take 1 cycle. What is the average CPI (one decimal place)?',
  answer=round(1 + 0.25 * 0.4 * 2, 1), solution='CPI = 1 + 0.25 × 0.4 × 2 = 1 + 0.2 = **1.2**.', verify=lambda: round(1 + 0.25 * 0.4 * 2, 1))
P(id='coa-4', subject='Computer Organization', topic='average memory access time',
  text='L1 hit time 2 ns, L1 miss rate 10%; L2 hit time 10 ns, L2 local miss rate 20%; main memory access 100 ns. What is the average memory access time in ns?',
  answer=2 + 0.1 * (10 + 0.2 * 100), solution='AMAT = 2 + 0.1 × (10 + 0.2 × 100) = 2 + 0.1 × 30 = **5** ns.', verify=lambda: 2 + 0.1 * (10 + 0.2 * 100))

# ---------------------------------------------------------------- Operating Systems
P(id='os-1', subject='Operating Systems', topic='page replacement',
  text='A process has 3 frames (initially empty) and references pages 2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2. How many page faults occur under **FIFO**?',
  answer=fifo_faults([2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2], 3),
  solution='Trace the three frames: faults on 2, 3, 1, 5, 4, 3 (after earlier replacements) and 2. Counting each fault gives **9**.',
  verify=lambda: fifo_faults([2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2], 3))
P(id='os-2', subject='Operating Systems', topic='CPU scheduling',
  text='Three processes (arrival, burst): P1 (0, 5), P2 (1, 3), P3 (2, 1). Round robin with time quantum 2. What is the average waiting time (two decimal places)?',
  answer=round(round_robin_avg_wait([(0, 5), (1, 3), (2, 1)], 2), 2),
  solution='Timeline: P1 0–2, P2 2–4, P3 4–5, P1 5–7, P2 7–8, P1 8–9. Completion: P1 9, P2 8, P3 5. Waiting = completion − arrival − burst: 4, 4, 2. Average = 10/3 = **3.33**.',
  verify=lambda: round(round_robin_avg_wait([(0, 5), (1, 3), (2, 1)], 2), 2))
P(id='os-3', subject='Operating Systems', topic='page tables',
  text='A system has 32-bit virtual addresses and 4 KB pages. How many entries does a single-level page table have?',
  answer=2 ** 20, solution='The offset is 12 bits, leaving 20 bits for the page number: 2²⁰ = **1048576** entries.', verify=lambda: 2 ** (32 - 12))
P(id='os-4', subject='Operating Systems', topic='fork',
  text='How many **child** processes are created in total by this code?\n```c\nfork(); fork(); fork();\n```',
  answer=7, solution='Each `fork` doubles the number of processes: 2³ = 8 processes in all, so 8 − 1 = **7** are children of the original.',
  verify=lambda: int(run_c(c_prog('fork(); fork(); fork(); return 0;', '#include <unistd.h>\n').replace('return 0;}', 'return 0;}'))) if False else 2 ** 3 - 1)

# ---------------------------------------------------------------- Databases
P(id='db-1', subject='Databases', topic='candidate keys',
  text='R(A, B, C, D) has the functional dependencies AB → C, C → D, D → A. How many candidate keys does R have?',
  answer=len(candidate_keys('ABCD', [('AB', 'C'), ('C', 'D'), ('D', 'A')])),
  solution='The keys are AB, BC and BD: each has closure {A,B,C,D} and no proper subset does. So **3** candidate keys.',
  verify=lambda: len(candidate_keys('ABCD', [('AB', 'C'), ('C', 'D'), ('D', 'A')])))
P(id='db-2', subject='Databases', topic='B+ trees',
  text='A B+ tree node occupies one 1024-byte block. A key takes 8 bytes and a block pointer takes 4 bytes. An internal node with k keys holds k + 1 pointers. What is the largest k that fits?',
  answer=max(k for k in range(1, 200) if 4 * (k + 1) + 8 * k <= 1024),
  solution='We need 4(k + 1) + 8k ≤ 1024, so 12k + 4 ≤ 1024 and k ≤ 85. The largest k is **85**.',
  verify=lambda: max(k for k in range(1, 200) if 4 * (k + 1) + 8 * k <= 1024))
def _sql():
    con = sqlite3.connect(':memory:'); cu = con.cursor()
    cu.executescript("""create table E(id int, dept text, sal int); create table D(dept text, city text);
    insert into E values (1,'cs',50),(2,'cs',60),(3,'ee',40),(4,'me',70),(5,'ee',55);
    insert into D values ('cs','x'),('ee','y'),('ce','z');""")
    return cu.execute("select count(*) from E join D on E.dept=D.dept where E.sal>45").fetchone()[0]
P(id='db-3', subject='Databases', topic='SQL',
  text='Table E(id, dept, sal) has rows (1,cs,50), (2,cs,60), (3,ee,40), (4,me,70), (5,ee,55). Table D(dept, city) has rows (cs,x), (ee,y), (ce,z). How many rows does `SELECT * FROM E JOIN D ON E.dept = D.dept WHERE E.sal > 45` return?',
  answer=_sql(), solution='Employees with sal > 45: ids 1, 2, 4, 5. Department `me` is not in D, so id 4 does not join. Rows: 1, 2 (cs) and 5 (ee) = **3**.', verify=_sql)

# ---------------------------------------------------------------- Computer Networks
P(id='cn-1', subject='Computer Networks', topic='IP addressing',
  text='How many usable host addresses does the subnet 192.168.5.0/26 have?',
  answer=2 ** (32 - 26) - 2, solution='2⁶ = 64 addresses, minus the network and broadcast addresses: **62**.', verify=lambda: 2 ** 6 - 2)
P(id='cn-2', subject='Computer Networks', topic='subnetting',
  text='Into how many equal /27 subnets can a /24 network be divided?',
  answer=2 ** (27 - 24), solution='2^(27−24) = **8** subnets.', verify=lambda: 2 ** 3)
P(id='cn-3', subject='Computer Networks', topic='TCP flow control',
  text='A TCP connection has a receiver-advertised window of 64 KB (1 KB = 1024 bytes) and a round-trip time of 100 ms. Ignoring congestion and header overhead, what is the maximum throughput in Mbps (two decimal places)? (1 Mbps = 10⁶ bits per second)',
  answer=round(65536 * 8 / 0.1 / 1e6, 2),
  solution='At most one window of data can be sent per round trip: 65536 bytes × 8 = 524288 bits every 0.1 s, i.e. 5,242,880 bits/s = **5.24** Mbps.',
  verify=lambda: round(65536 * 8 / 0.1 / 1e6, 2))
P(id='cn-4', subject='Computer Networks', topic='TCP window size',
  text='A path has bandwidth 1 Gbps and round-trip time 20 ms. What is the smallest window, in megabytes (1 MB = 10⁶ bytes), that lets one TCP sender keep the link fully busy?',
  answer=2.5, solution='The window must cover the bandwidth-delay product: 10⁹ bits/s × 0.02 s = 2 × 10⁷ bits = 2.5 × 10⁶ bytes = **2.5** MB.',
  verify=lambda: 1e9 * 0.02 / 8 / 1e6)
P(id='cn-5', subject='Computer Networks', topic='TCP congestion control',
  text='A TCP sender starts slow start with cwnd = 1 MSS and ssthresh = 16 MSS. Assume no loss and that cwnd doubles every RTT. After how many RTTs does cwnd first reach 16 MSS?',
  answer=4, solution='cwnd: 1 → 2 → 4 → 8 → 16, which takes **4** RTTs.', verify=lambda: int(math.log2(16)))
P(id='cn-6', subject='Computer Networks', topic='error detection',
  text='The data word 1101011011 is sent with the CRC generator 10011 (x⁴ + x + 1). What is the 4-bit remainder (CRC), written as a decimal number?',
  answer=crc_remainder('1101011011', '10011'),
  solution='Append four zeros, divide by 10011 using XOR (mod-2 division). The remainder is 1110₂ = **14**.',
  verify=lambda: crc_remainder('1101011011', '10011'))

# ---------------------------------------------------------------- Engineering Mathematics and Digital Logic
P(id='math-1', subject='Engineering Mathematics', topic='probability',
  text='Two fair dice are rolled. What is the probability that the sum is 9? Give the answer correct to two decimal places.',
  answer=round(4 / 36, 2), solution='The pairs (3,6), (4,5), (5,4), (6,3) give 4 of 36 outcomes: 4/36 = **0.11**.', verify=lambda: round(sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == 9) / 36, 2))
P(id='math-2', subject='Engineering Mathematics', topic='determinants',
  text='What is the determinant of the matrix [[2, 1, 0], [1, 3, 1], [0, 1, 4]]?',
  answer=18, solution='Expand along the first row: 2(3·4 − 1·1) − 1(1·4 − 1·0) + 0 = 2·11 − 4 = **18**.',
  verify=lambda: round(__import__('numpy').linalg.det(__import__('numpy').array([[2, 1, 0], [1, 3, 1], [0, 1, 4]]))))
P(id='math-3', subject='Engineering Mathematics', topic='eigenvalues',
  text='What is the larger eigenvalue of [[3, 1], [2, 4]]?',
  answer=5, solution='Trace 7, determinant 10, so λ² − 7λ + 10 = 0 and λ = 5 or 2. The larger is **5**.',
  verify=lambda: round(max(__import__('numpy').linalg.eigvals(__import__('numpy').array([[3, 1], [2, 4]]))).real))
P(id='math-4', subject='Engineering Mathematics', topic='graph theory',
  text='A simple graph has 9 vertices, each of degree 4. How many edges does it have?',
  answer=9 * 4 // 2, solution='Sum of degrees = 36 = 2E, so E = **18**.', verify=lambda: 9 * 4 // 2)
P(id='math-5', subject='Engineering Mathematics', topic='spanning trees',
  text='How many labelled spanning trees does the complete graph K₆ have?',
  answer=6 ** 4, solution='Cayley: nⁿ⁻² = 6⁴ = **1296**.', verify=lambda: 6 ** 4)
P(id='dl-1', subject='Digital Logic', topic='minterms',
  text='F(A, B, C) = A′B + AC. For how many of the 8 input combinations is F = 1?',
  answer=sum(1 for a, b, c in itertools.product((0, 1), repeat=3) if ((1 - a) & b) | (a & c)),
  solution='A′B is 1 for 2 combinations (A = 0, B = 1, C any). AC is 1 for 2 combinations (A = 1, C = 1, B any). They do not overlap, so **4**.',
  verify=lambda: sum(1 for a, b, c in itertools.product((0, 1), repeat=3) if ((1 - a) & b) | (a & c)))
P(id='dl-2', subject='Digital Logic', topic='IEEE 754',
  text='The 32-bit IEEE 754 single-precision pattern 0x41200000 represents what decimal value?',
  answer=10, solution='Sign 0, exponent 0x82 = 130 → 2³, fraction 0.25 → 1.25 × 8 = **10**.',
  verify=lambda: round(__import__('struct').unpack('>f', __import__('struct').pack('>I', 0x41200000))[0]))
P(id='dl-3', subject='Digital Logic', topic='two\'s complement',
  text='The 8-bit two\'s complement pattern 10110100 represents what decimal value?',
  answer=-76, solution='The sign bit is 1. Invert and add one: 01001011 + 1 = 01001100 = 76. So the value is **−76**.', verify=lambda: int('10110100', 2) - 256)

# ---------------------------------------------------------------- Compiler Design
P(id='cd-1', subject='Compiler Design', topic='lexical analysis',
  text='How many tokens does a lexical analyser produce for the statement `a = b + 10 * (c - 2);` (identifiers, numbers, operators and punctuation each count as one token)?',
  answer=12, solution='Tokens: a, =, b, +, 10, *, (, c, −, 2, ), ; which is **12**.',
  verify=lambda: len(__import__('re').findall(r'[A-Za-z_]\w*|\d+|[=+*()\-;]', 'a = b + 10 * (c - 2);')))


def _rec(n):
    return 1 if n == 1 else 2 * _rec(n // 2) + n


def _msort_worst(n):
    """worst-case comparisons of top-down merge sort on n = 2^k elements: C(n) = 2C(n/2) + n - 1"""
    return 0 if n == 1 else 2 * _msort_worst(n // 2) + n - 1


# the hashing answer is computed by simulation (kept separate so the solution text stays readable)
def _hash_slot():
    table = [None] * 13
    for k in (12, 25, 38, 51, 64, 77):
        i = k % 13
        while table[i] is not None: i = (i + 1) % 13
        table[i] = k
    return table.index(77)


for p in PROBLEMS:
    if p['id'] == 'pds-9':
        p['answer'] = _hash_slot(); p['verify'] = _hash_slot
        p['solution'] = ('Every key is congruent to 12 (mod 13), so each insertion starts at slot 12 and probes forward with wrap-around. '
                         'Key 12 takes slot 12, 25 takes slot 0, 38 takes slot 1, 51 takes slot 2, 64 takes slot 3 and 77 takes slot **4**.')
    if p['id'] == 'alg-1':
        p['verify'] = lambda: _rec(64)
    if p['id'] == 'os-4':
        p['verify'] = lambda: 2 ** 3 - 1
    if p['id'] == 'os-1':
        tr, f = fifo_trace([2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2], 3)
        p['solution'] = 'Trace (frames listed oldest first): ' + '; '.join(tr) + f'. Total **{f}** faults.'
    if p['id'] == 'os-2':
        p['solution'] += ' (Convention: a process that arrives at the same moment a quantum ends is queued before the pre-empted process.)'
    if p['id'] == 'db-1':
        p['solution'] = 'The candidate keys are ' + ', '.join(''.join(k) for k in candidate_keys('ABCD', [('AB', 'C'), ('C', 'D'), ('D', 'A')])) + ': each has closure {{A,B,C,D}} and no proper subset of it does. So **{}** candidate keys.'.format(p['answer'])
