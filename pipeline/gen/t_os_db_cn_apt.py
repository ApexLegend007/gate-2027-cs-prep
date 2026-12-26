import itertools, math, random, sqlite3
from fractions import Fraction as F
from common import *
from t_pds_algo_toc_comp import _reg

# ======================= OPERATING SYSTEM
@template('OS', 'CPU/IO scheduling')
def o_sched(rng):
    n = rng.randint(3, 4); ps = [(f'P{i+1}', rng.randint(0, 5), rng.randint(1, 8)) for i in range(n)]; algo = rng.choice(['FCFS', 'SJF (non-preemptive)', 'SRTF (preemptive)', 'Round robin'])
    q = rng.choice([2, 3]) if algo == 'Round robin' else None
    arr = {p: a for p, a, b in ps}; bur = {p: b for p, a, b in ps}; fin = {}
    if algo == 'FCFS':
        t = 0
        for p, a, b in sorted(ps, key=lambda x: (x[1], x[0])): t = max(t, a) + b; fin[p] = t
    elif algo.startswith('SJF'):
        t = 0; left = dict(bur)
        while left:
            ready = [p for p in left if arr[p] <= t]
            if not ready: t = min(arr[p] for p in left); continue
            p = min(ready, key=lambda p: (left[p], arr[p], p)); t += left.pop(p); fin[p] = t
    elif algo.startswith('SRTF'):
        t = 0; rem = dict(bur)
        while rem:
            ready = [p for p in rem if arr[p] <= t]
            if not ready: t = min(arr[p] for p in rem); continue
            p = min(ready, key=lambda p: (rem[p], arr[p], p)); rem[p] -= 1; t += 1
            if rem[p] == 0: del rem[p]; fin[p] = t
    else:
        rem = dict(bur); t = 0; queue = []; idx = 0; order = sorted(ps, key=lambda x: (x[1], x[0]))
        def admit():
            nonlocal idx
            while idx < n and order[idx][1] <= t: queue.append(order[idx][0]); idx += 1
        admit()
        while queue or idx < n:
            if not queue: t = order[idx][1]; admit(); continue
            p = queue.pop(0); r = min(q, rem[p]); t += r; rem[p] -= r; admit()
            if rem[p]: queue.append(p)
            else: fin[p] = t
    wt = [fin[p] - arr[p] - bur[p] for p in arr]; avg = sum(wt) / n
    tbl = table_html_text(['Process', 'Arrival', 'Burst'], [[p, a, b] for p, a, b in ps])
    return nat(f'{algo}{f" with time quantum {q}" if q else ""} is used on the processes below (times in ms). If a process arrives exactly when another\'s quantum ends, the new arrival joins the queue first; ties are broken by process number. What is the average waiting time? (2 decimals)\n{tbl}', round(avg, 2),
               f'Completion times: {fin}. Waiting = completion − arrival − burst: {wt}.', tol=0.01)

def _faults(ref, n, pol):
    fr = []; f = 0
    for i, r in enumerate(ref):
        if r in fr:
            if pol == 'LRU': fr.remove(r); fr.append(r)
            continue
        f += 1
        if len(fr) == n:
            if pol == 'FIFO' or pol == 'LRU': fr.pop(0)
            else:
                fut = ref[i + 1:]; far = max(fr, key=lambda x: fut.index(x) if x in fut else 10 ** 6); fr.remove(far)
        fr.append(r)
    return f
@template('OS', 'Memory management/virtual memory')
def o_pagerep(rng):
    ref = [rng.randint(1, 6) for _ in range(rng.randint(12, 15))]; n = rng.choice([3, 4]); pol = rng.choice(['FIFO', 'LRU', 'Optimal'])
    return nat(f'A demand-paging system has {n} frames (initially empty) and uses {pol} replacement. The page reference string is {" ".join(map(str, ref))}. How many page faults occur?', _faults(ref, n, pol), 'Simulate: a hit changes nothing (LRU: refresh the recency); a miss counts a fault and, if full, evicts according to the rule.')

@template('OS', 'Memory management/virtual memory')
def o_pagetable(rng):
    va = rng.choice([32, 36, 40, 48]); ps = rng.choice([1, 2, 4, 8]) * 1024; pte = rng.choice([4, 8]); off = int(math.log2(ps)); vpn = va - off
    which = rng.choice(['entries', 'size'])
    if which == 'entries': return nat(f'A system has {va}-bit virtual addresses and {ps // 1024} KB pages. How many entries does a single-level page table have? Give the answer as a power of two: enter the exponent.', vpn, f'offset bits = log₂({ps}) = {off}; page-number bits = {va} − {off} = {vpn}; entries = 2^{vpn}.')
    sz = 2 ** vpn * pte // 1024 // 1024
    if sz < 1: return o_pagetable(rng)
    return nat(f'A system has {va}-bit virtual addresses, {ps // 1024} KB pages and {pte}-byte page-table entries. What is the size of a single-level page table in megabytes?', sz, f'entries = 2^{vpn}; size = 2^{vpn} × {pte} bytes = {sz} MB.')

@template('OS', 'Deadlock')
def o_banker(rng):
    while True:
        n, m = 4, 2; alloc = [[rng.randint(0, 3) for _ in range(m)] for _ in range(n)]; mx = [[alloc[i][j] + rng.randint(0, 4) for j in range(m)] for i in range(n)]; avail = [rng.randint(0, 3) for _ in range(m)]
        need = [[mx[i][j] - alloc[i][j] for j in range(m)] for i in range(n)]; work = list(avail); done = []; left = set(range(n)); ch = True
        while ch:
            ch = False
            for i in sorted(left):
                if all(need[i][j] <= work[j] for j in range(m)): work = [work[j] + alloc[i][j] for j in range(m)]; done.append(i); left.discard(i); ch = True
        safe = not left; break
    tbl = table_html_text(['Process', 'Allocation (A,B)', 'Max (A,B)'], [[f'P{i}', tuple(alloc[i]), tuple(mx[i])] for i in range(n)])
    ans = 'Safe' if safe else 'Unsafe'
    return mcq(f'A system has two resource types A and B. Currently available: {tuple(avail)}.\n{tbl}\nIs the system in a safe state?', ans, ['Unsafe' if safe else 'Safe', 'Deadlocked right now' if safe else 'Safe only if one process releases first', 'Cannot be decided'],
               f'Need = Max − Allocation = {need}. ' + (f'A safe sequence is {["P"+str(i) for i in done]}.' if safe else f'Only {["P"+str(i) for i in done]} can finish; the rest cannot get their needs.'), rng=rng)

@template('OS', 'File systems')
def o_disk(rng):
    reqs = rng.sample(range(0, 200), 7); head = rng.randint(20, 120); pol = rng.choice(['FCFS', 'SSTF', 'SCAN (head moving towards higher numbers first, going to the end 199)'])
    if pol == 'FCFS': tot = sum(abs(a - b) for a, b in zip([head] + reqs, reqs))
    elif pol == 'SSTF':
        r = list(reqs); h = head; tot = 0
        while r: m = min(r, key=lambda x: abs(x - h)); tot += abs(m - h); h = m; r.remove(m)
    else:
        up = [x for x in reqs if x >= head]; dn = [x for x in reqs if x < head]
        tot = (199 - head) + ((199 - min(dn)) if dn else 0)
    return nat(f'A disk has cylinders 0 to 199. The head is at cylinder {head}. Pending requests: {", ".join(map(str, reqs))}. Using {pol}, what is the total head movement in cylinders?', tot, 'Add up the distance travelled between consecutive stops (for SCAN, go to the end first, then reverse to the lowest request).')

@template('OS', 'System calls/processes/threads/IPC')
def o_fork(rng):
    form = rng.choice(['loop', 'ifchild', 'nested']); k = rng.randint(2, 4)
    if form == 'loop': code = f'for (int i = 0; i < {k}; i++)\n    fork();'; n = 2 ** k
    elif form == 'ifchild': code = f'fork();\nif (fork() == 0)\n    fork();'; n = 2 * 3 if False else 6
    else: code = 'fork();\nfork();\nfork();'; n = 8
    import subprocess, tempfile, os as _os
    src = f'#include <stdio.h>\n#include <unistd.h>\n#include <sys/wait.h>\nint main() {{\n    {code.replace(chr(10), chr(10)+"    ")}\n    printf("x\\n");\n    return 0;\n}}'
    d = tempfile.mkdtemp(); f = _os.path.join(d, 'p.c'); open(f, 'w').write(src); subprocess.run(['gcc', '-w', '-o', _os.path.join(d, 'p'), f], check=True)
    out = subprocess.run(_os.path.join(d, 'p'), capture_output=True, text=True, timeout=10).stdout.count('x')
    assert out == n
    return nat(f'How many times is "x" printed by this program, counting the output of every process created? (Assume all fork calls succeed.)\n```c\n#include <stdio.h>\n#include <unistd.h>\nint main() {{\n    {code.replace(chr(10), chr(10)+"    ")}\n    printf("x\\n");\n    return 0;\n}}\n```', out, 'Every fork doubles the number of processes that go on to run the following code; each of them prints once. (Checked by running the program.)')

FACTS_OS = [('Round robin can cause starvation', False), ('Priority scheduling can cause starvation', True), ('SJF gives the minimum average waiting time among non-preemptive algorithms when all jobs arrive together', True), ('A thread has its own stack', True),
            ('Threads of the same process share the same address space', True), ('Belady\'s anomaly can occur with LRU', False), ('Belady\'s anomaly can occur with FIFO', True), ('Mutual exclusion is a necessary condition for deadlock', True),
            ('A cycle in a resource-allocation graph with single-instance resources means deadlock', True), ('A system in an unsafe state is always deadlocked', False), ('Paging suffers from external fragmentation', False), ('Segmentation can suffer from external fragmentation', True),
            ('A binary semaphore initialised to 1 can be used for mutual exclusion', True), ('Spinlocks are efficient on a single-processor system with long critical sections', False), ('Optimal page replacement can be implemented exactly in practice', False)]
_reg('o_facts', 'OS', 'Synchronization/concurrency', FACTS_OS, 'Which of the following statements are TRUE?', 'Key ideas: FIFO can show Belady\'s anomaly but LRU and Optimal cannot; priority scheduling can starve; unsafe is not the same as deadlocked; paging has internal but not external fragmentation.')

# ======================= DATABASES
def closure(attrs, fds):
    c = set(attrs); ch = True
    while ch:
        ch = False
        for l, r in fds:
            if set(l) <= c and not set(r) <= c: c |= set(r); ch = True
    return c
def keys_of(R, fds):
    ks = []
    for r in range(1, len(R) + 1):
        for c in itertools.combinations(R, r):
            if closure(c, fds) == set(R) and not any(set(k) <= set(c) for k in ks): ks.append(c)
    return ks
FDSETS = [('ABCDE', [('AB', 'C'), ('C', 'D'), ('D', 'E')]), ('ABCDE', [('A', 'B'), ('BC', 'D'), ('D', 'E'), ('E', 'A')]), ('ABCD', [('A', 'B'), ('B', 'C'), ('C', 'D')]),
          ('ABCDE', [('A', 'BC'), ('CD', 'E'), ('B', 'D'), ('E', 'A')]), ('ABCD', [('AB', 'C'), ('C', 'D'), ('D', 'A')]), ('ABCDEF', [('A', 'B'), ('C', 'DE'), ('AC', 'F')]), ('ABC', [('A', 'B'), ('B', 'C'), ('C', 'A')])]
@template('DBMS', 'Normal forms/dependencies')
def b_keys(rng):
    R, fds = rng.choice(FDSETS); ks = keys_of(R, fds); which = rng.choice(['nkeys', 'super'])
    f = '; '.join(f'{l} → {r}' for l, r in fds)
    if which == 'nkeys': return nat(f'Relation R({", ".join(R)}) has the functional dependencies {f}. How many candidate keys does R have?', len(ks), f'Candidate keys: {["".join(k) for k in ks]}. A key is a minimal set of attributes whose closure is every attribute.')
    sup = sum(1 for r in range(1, len(R) + 1) for c in itertools.combinations(R, r) if closure(c, fds) == set(R))
    return nat(f'Relation R({", ".join(R)}) has the functional dependencies {f}. How many superkeys does R have?', sup, f'A superkey is any attribute set whose closure is all attributes (candidate keys {["".join(k) for k in ks]} and everything that contains them).')

@template('DBMS', 'Normal forms/dependencies', 'A')
def b_nf(rng):
    R, fds = rng.choice(FDSETS); ks = keys_of(R, fds); prime = set(a for k in ks for a in k)
    def sup(x): return closure(x, fds) == set(R)
    bcnf = all(sup(l) or set(r) <= set(l) for l, r in fds)
    th = all(sup(l) or set(a for a in r if a not in l) <= prime for l, r in fds)
    two = all(not (set(l) < set(k) and any(a not in prime for a in set(r) - set(l))) for l, r in fds for k in ks)
    nf = 'BCNF' if bcnf else '3NF' if th else '2NF' if two else '1NF'
    f = '; '.join(f'{l} → {r}' for l, r in fds)
    return mcq(f'Relation R({", ".join(R)}) has the functional dependencies {f}. What is the highest normal form that R satisfies?', nf, [x for x in ['1NF', '2NF', '3NF', 'BCNF'] if x != nf],
               f'Candidate keys: {["".join(k) for k in ks]}. BCNF needs every determinant to be a superkey; 3NF also allows right-hand attributes that are prime; 2NF forbids partial dependencies.', rng=rng)

@template('DBMS', 'Transactions/concurrency control')
def b_serial(rng):
    while True:
        T = 3; items = 'XY'; ops = []
        for t in range(1, T + 1):
            for _ in range(2): ops.append((t, rng.choice('RW'), rng.choice(items)))
        rng.shuffle(ops)
        # keep each transaction's own order stable (shuffle then stable-sort per txn counter)
        seq = []; per = {t: [o for o in ops if o[0] == t] for t in range(1, T + 1)}
        order = [o[0] for o in ops]; cnt = {t: 0 for t in per}
        for t in order: seq.append(per[t][cnt[t]]); cnt[t] += 1
        edges = set()
        for i, (t1, a1, x1) in enumerate(seq):
            for t2, a2, x2 in seq[i + 1:]:
                if t1 != t2 and x1 == x2 and 'W' in (a1, a2): edges.add((t1, t2))
        if not edges: continue
        def cyc():
            g = {t: [v for u, v in edges if u == t] for t in range(1, T + 1)}; col = {}
            def dfs(u):
                col[u] = 1
                for v in g[u]:
                    if col.get(v) == 1 or (col.get(v) is None and dfs(v)): return True
                col[u] = 2; return False
            return any(col.get(t) is None and dfs(t) for t in g)
        c = cyc(); break
    s = '; '.join(f'{a}{t}({x})' for t, a, x in seq)
    ans = 'Not conflict serializable' if c else 'Conflict serializable'
    pos = [ ('Conflict serializable'), ('Not conflict serializable') ]
    return mcq(f'Consider the schedule S: {s}, where Rᵢ(X) and Wᵢ(X) are a read and a write of item X by transaction Tᵢ. Which statement is correct?', ans, [x for x in ['Conflict serializable', 'Not conflict serializable', 'Serial schedule', 'Not recoverable by definition'] if x != ans],
               f'Precedence-graph edges (conflicting pairs, earlier → later): {sorted(edges)}. ' + ('The graph has a cycle, so no serial order is equivalent.' if c else 'The graph is acyclic, so a topological order gives an equivalent serial schedule.'), rng=rng)

@template('DBMS', 'Indexing/file organization (B/B+)')
def b_index(rng):
    B = rng.choice([512, 1024, 2048, 4096]); k = rng.choice([4, 8, 10, 12]); p = rng.choice([4, 6, 8]); rec = rng.choice([50, 100, 120, 200]); nrec = rng.choice([5000, 10000, 25000, 40000]); which = rng.choice(['order', 'blocks'])
    if which == 'order':
        m = max(x for x in range(2, 5000) if (x - 1) * k + x * p <= B)
        return nat(f'A B+ tree has block size {B} bytes, key size {k} bytes and block-pointer size {p} bytes. What is the largest possible order m of an internal node (m = maximum number of child pointers, (m − 1) keys)?', m, f'(m − 1)·{k} + m·{p} ≤ {B}, so m ≤ {(B + k) / (k + p):.2f}; take the integer part.')
    per = B // rec; blocks = -(-nrec // per)
    return nat(f'A file has {nrec} fixed-length records of {rec} bytes each, stored unspanned in blocks of {B} bytes. How many blocks does the file need?', blocks, f'Records per block = ⌊{B}/{rec}⌋ = {per}; blocks = ⌈{nrec}/{per}⌉ = {blocks}.')

@template('DBMS', 'Relational algebra/calculus/SQL')
def b_sql(rng):
    con = sqlite3.connect(':memory:'); cu = con.cursor()
    cu.execute('create table E(id int, dept text, sal int)'); cu.execute('create table D(dept text, city text)')
    depts = ['CS', 'EE', 'ME', 'CE']; rows = [(i, rng.choice(depts[:3]), rng.choice([10, 20, 30, 40, None] if rng.random() < .4 else [10, 20, 30, 40, 50])) for i in range(1, rng.randint(7, 10))]
    cu.executemany('insert into E values (?,?,?)', rows); cu.executemany('insert into D values (?,?)', [(d, rng.choice(['A', 'B'])) for d in depts])
    q = rng.choice([('SELECT COUNT(*) FROM E', 'rows in E'), ('SELECT COUNT(sal) FROM E', 'non-NULL sal values'), ('SELECT COUNT(DISTINCT dept) FROM E', 'distinct depts'),
                    ('SELECT COUNT(*) FROM E, D WHERE E.dept = D.dept', 'join rows'), ('SELECT COUNT(*) FROM (SELECT dept FROM E GROUP BY dept HAVING COUNT(*) >= 2)', 'groups with ≥2 rows'),
                    ('SELECT COUNT(*) FROM E WHERE sal > 20', 'sal > 20'), ('SELECT COUNT(*) FROM E WHERE sal NOT IN (SELECT sal FROM E WHERE dept = \'EE\')', 'NOT IN subquery')])
    v = cu.execute(q[0]).fetchone()[0]
    tbl = table_html_text(['id', 'dept', 'sal'], [[a, b, 'NULL' if c is None else c] for a, b, c in rows]); dtbl = table_html_text(['dept', 'city'], cu.execute('select * from D').fetchall())
    return nat(f'Table E:\n{tbl}\nTable D:\n{dtbl}\nWhat does this query return?\n```sql\n{q[0]}\n```', v, 'Evaluate step by step: FROM and WHERE first, then GROUP BY / HAVING, then the aggregate. Remember that comparisons with NULL are never true and COUNT(col) skips NULLs. (Checked by running it in SQLite.)')

FACTS_DB = [('A relation with two attributes is always in BCNF', True), ('Every BCNF relation is in 3NF', True), ('Every 3NF relation is in BCNF', False), ('A decomposition into BCNF is always dependency-preserving', False), ('A lossless 3NF decomposition that preserves dependencies always exists', True),
            ('Two-phase locking guarantees conflict serializability', True), ('Two-phase locking cannot lead to deadlock', False), ('Strict 2PL avoids cascading aborts', True), ('In a B+ tree all data pointers are in the leaf nodes', True),
            ('A weak entity set has a primary key of its own', False), ('NULL = NULL evaluates to true in SQL', False), ('COUNT(*) ignores NULL values', False), ('A foreign key must refer to a primary or candidate key', True), ('Natural join is the same as a Cartesian product', False)]
_reg('b_facts', 'DBMS', 'ER/relational model', FACTS_DB, 'Which of the following statements are TRUE?', 'Remember: BCNF ⊂ 3NF ⊂ 2NF ⊂ 1NF; BCNF may lose dependencies but is lossless; 3NF synthesis keeps both; 2PL guarantees serializability but not freedom from deadlock.')

# ======================= COMPUTER NETWORKS
@template('CN', 'IP (fragmentation, CIDR, NAT)')
def n_subnet(rng):
    import ipaddress
    plen = rng.randint(18, 29); base = f'{rng.choice([10,172,192])}.{rng.randint(0,255)}.{rng.randint(0,255)}.{rng.randint(1,254)}'; net = ipaddress.ip_network(f'{base}/{plen}', strict=False)
    which = rng.choice(['hosts', 'broadcast', 'network'])
    if which == 'hosts': return nat(f'How many usable host addresses does a /{plen} IPv4 network have?', net.num_addresses - 2, f'2^(32−{plen}) − 2 (network and broadcast addresses are not usable).')
    ans = str(net.broadcast_address if which == 'broadcast' else net.network_address)
    return mcq(f'What is the {which} address of the subnet containing {base}/{plen}?', ans, [str(ipaddress.ip_address(int(ipaddress.ip_address(ans)) + d)) for d in (1, -1, 2 ** (32 - plen))], f'Block size = 2^(32−{plen}) = {net.num_addresses}. The subnet is {net}; its broadcast address is {net.broadcast_address}.', rng=rng)

@template('CN', 'IP (fragmentation, CIDR, NAT)')
def n_lpm(rng):
    import ipaddress
    base = f'{rng.choice([10,172,192])}.{rng.randint(0,255)}'; table = [(f'{base}.0.0/16', 'R1'), (f'{base}.{rng.randint(0,127)*2}.0/23', 'R2'), (f'{base}.{rng.randint(1,3)*64}.0/18', 'R3'), ('0.0.0.0/0', 'R4')]
    net = [(ipaddress.ip_network(p, strict=False), r) for p, r in table]; dest = f'{base}.{rng.randint(0,255)}.{rng.randint(1,254)}'
    m = max((n for n in net if ipaddress.ip_address(dest) in n[0]), key=lambda n: n[0].prefixlen)[1]
    tbl = table_html_text(['Prefix', 'Next hop'], [[str(n[0]), n[1]] for n in net])
    return mcq(f'A router has this forwarding table. A packet arrives for {dest}. Which next hop is used?\n{tbl}', m, [r for r in ['R1', 'R2', 'R3', 'R4'] if r != m], 'Find every prefix that contains the address, then pick the one with the longest prefix (most specific match). 0.0.0.0/0 matches everything but is the least specific.', rng=rng)

@template('CN', 'IP (fragmentation, CIDR, NAT)')
def n_frag(rng):
    mtu = rng.choice([576, 800, 1000, 1500]); total = rng.randint(2000, 6000); data = total - 20; per = (mtu - 20) // 8 * 8; n = -(-data // per)
    last = data - (n - 1) * per
    which = rng.choice(['count', 'offset', 'last'])
    if which == 'count': return nat(f'An IP datagram of {total} bytes (including a 20-byte header) must cross a link with MTU {mtu} bytes. How many fragments are produced?', n, f'Data = {data} bytes; each fragment carries at most ⌊({mtu}−20)/8⌋×8 = {per} data bytes (a multiple of 8); fragments = ⌈{data}/{per}⌉ = {n}.')
    if which == 'offset': return nat(f'An IP datagram of {total} bytes (including a 20-byte header) crosses a link with MTU {mtu}. What is the fragment-offset field of the LAST fragment? (Offsets count 8-byte units.)', (n - 1) * per // 8, f'Each non-last fragment carries {per} bytes = {per//8} units, so the last starts at {(n-1)} × {per//8} units.')
    return nat(f'An IP datagram of {total} bytes (including a 20-byte header) crosses a link with MTU {mtu}. How many bytes of data are in the last fragment?', last, f'Total data {data}; the first {n-1} fragments carry {per} each; the rest is in the last.')

@template('CN', 'Data link (errors, MAC, Ethernet)')
def n_crc(rng):
    gens = ['1011', '1101', '10011', '11001']; g = rng.choice(gens); data = ''.join(rng.choice('01') for _ in range(rng.randint(7, 10))); data = '1' + data[1:]
    d = list(map(int, data + '0' * (len(g) - 1))); gg = list(map(int, g))
    for i in range(len(data)):
        if d[i]:
            for j in range(len(gg)): d[i + j] ^= gg[j]
    rem = ''.join(map(str, d[-(len(g) - 1):]))
    wrong = [format((int(rem, 2) + k) % 2 ** (len(g) - 1), f'0{len(g)-1}b') for k in (1, 2, 3)]
    return mcq(f'Data bits {data} are protected with a CRC using the generator {g}. What is the CRC remainder (the check bits that are appended)?', rem, wrong, f'Append {len(g)-1} zeros ({data + "0"*(len(g)-1)}) and divide by {g} using XOR (modulo-2) long division; the remainder is {rem}.', rng=rng)

@template('CN', 'Transport (TCP flow/congestion, sockets)')
def n_tcp(rng):
    ss0 = rng.choice([8, 12, 16]); ss = ss0; rounds = rng.randint(7, 10); loss = rng.randint(4, rounds - 1); cw = 1; hist = []
    for r in range(1, rounds + 1):
        hist.append(cw)
        if r == loss: ss = max(cw // 2, 2); cw = 1
        elif cw < ss: cw = min(cw * 2, ss)
        else: cw += 1
    target = rng.randint(2, rounds)
    return nat(f'A TCP connection starts with cwnd = 1 MSS in round 1 and ssthresh = {ss0} MSS. cwnd is measured at the start of each round. In slow start it doubles each round (but never goes above ssthresh); in congestion avoidance it grows by 1 MSS per round. A timeout at the END of round {loss} sets ssthresh = cwnd/2 and cwnd = 1 MSS. What is cwnd (in MSS) at the start of round {target}?', hist[target - 1], f'cwnd at the start of rounds 1 to {rounds}: {hist}. After the timeout ssthresh = {ss}.')

@template('CN', 'Transport (TCP flow/congestion, sockets)')
def n_tcpthru(rng):
    W = rng.choice([16, 32, 64, 128]); rtt = rng.choice([10, 20, 50, 100, 200]); bw = rng.choice([1, 2, 10, 100]); ask = rng.choice(['rate', 'util'])
    rate = W * 1024 * 8 / (rtt / 1000) / 1e6; v = min(rate, bw)
    if ask == 'rate': return nat(f'A TCP sender uses a constant window of {W} KB (1 KB = 1024 bytes), the round-trip time is {rtt} ms and the link bandwidth is {bw} Mbps. What is the maximum throughput in Mbps (window and bandwidth limits only)? (2 decimals)', round(v, 2), f'Throughput = min(window/RTT, bandwidth) = min({rate:.3f}, {bw}) Mbps.', tol=0.01)
    return nat(f'A TCP sender uses a constant window of {W} KB (1 KB = 1024 bytes), the round-trip time is {rtt} ms and the link bandwidth is {bw} Mbps. What percentage of the link bandwidth can the connection use? (2 decimals)', round(min(1, rate / bw) * 100, 2), f'Utilisation = min(1, (window/RTT)/bandwidth) = min(1, {rate:.3f}/{bw}).', tol=0.01)

@template('CN', 'Transport (TCP flow/congestion, sockets)')
def n_handshake(rng):
    x = rng.randint(100, 9000); y = rng.randint(100, 9000); ln = rng.choice([100, 250, 500, 1000]); which = rng.choice(['synack', 'ack3', 'data'])
    if which == 'synack': return nat(f'In a TCP three-way handshake the client sends a SYN segment with initial sequence number {x}. The server replies with SYN+ACK carrying its own sequence number {y}. What is the acknowledgement number in the server\'s SYN+ACK?', x + 1, 'A SYN consumes one sequence number, so the server acknowledges x + 1.')
    if which == 'ack3': return nat(f'In a TCP three-way handshake the client sends SYN with sequence number {x}; the server replies SYN+ACK with sequence number {y}. What acknowledgement number does the client send in the final ACK?', y + 1, 'The final ACK acknowledges the server\'s SYN: y + 1.')
    return nat(f'A TCP receiver gets a segment with sequence number {x} carrying {ln} bytes of data. What acknowledgement number does it send back (cumulative acknowledgement, all earlier bytes received)?', x + ln, 'The ACK number is the next byte expected: sequence number + data length.')

@template('CN', 'Layering/switching/metrics')
def n_switch(rng):
    M = rng.choice([8000, 12000, 24000, 48000]); L = rng.choice([1000, 2000, 4000]); k = rng.randint(2, 4); R = rng.choice([1, 2, 10]) * 10 ** 6; mode = rng.choice(['whole', 'packets'])
    if M % L: return n_switch(rng)
    N = M // L
    if mode == 'whole': return nat(f'A message of {M} bits is sent as ONE packet over {k} store-and-forward links, each of rate {R/1e6:g} Mbps (ignore propagation and queueing). How long does the transfer take, in milliseconds?', M / R * k * 1000, f'Each link must receive the whole packet before forwarding it: {k} × {M}/{R:g} s.', tol=0.001)
    return nat(f'A message of {M} bits is split into packets of {L} bits and sent over {k} store-and-forward links, each of rate {R/1e6:g} Mbps (ignore propagation, queueing and headers). How long does the whole message take to arrive, in milliseconds?', (N + k - 1) * L / R * 1000, f'The first packet needs {k} link-times; every other packet follows one link-time later: (N + k − 1)·L/R with N = {N}.', tol=0.001)

FACTS_NAT = [('A NAT device rewrites the source IP address of packets leaving the private network', True), ('A NAT device rewrites the destination IP address of packets leaving the private network', False), ('NAT lets many hosts with private addresses share one public IP address', True),
             ('NAT must recompute the IP header checksum when it changes the addresses', True), ('The port number is never changed by a NAT device', False), ('A NAT translation table maps (private IP, port) to (public IP, port)', True),
             ('Private addresses such as 10.0.0.0/8 are routed on the public Internet', False), ('NAT breaks the end-to-end principle for connections started from outside', True)]
_reg('n_nat', 'CN', 'IP (fragmentation, CIDR, NAT)', FACTS_NAT, 'Which of the following statements about network address translation (NAT) are TRUE?', 'For an outgoing packet NAT changes the source address and usually the source port, then fixes the checksums; the destination is unchanged. The translation table lets replies find the right host.')
FACTS_SOCK = [('A TCP server calls listen() before accept()', True), ('bind() associates a socket with a local address and port', True), ('connect() is normally called by the server to accept clients', False), ('accept() returns a new socket for each client connection', True),
              ('A TCP socket is identified at the server by the IP address alone', False), ('close() on a TCP socket can start the connection teardown', True), ('A client usually must bind() to a fixed port number before connecting', False), ('Sockets are the programming interface to the transport layer', True)]
_reg('n_socket', 'CN', 'Transport (TCP flow/congestion, sockets)', FACTS_SOCK, 'Which of the following statements about the socket API for TCP are TRUE?', 'Server: socket → bind → listen → accept (a new socket per client). Client: socket → connect. A connection is identified by the pair of (IP, port) endpoints.')

@template('CN', 'Application (DNS, HTTP)')
def n_http(rng):
    obj = rng.randint(2, 8); mode = rng.choice(['nonpersist', 'persist', 'pipeline'])
    n = obj + 1; v = {'nonpersist': 2 * n, 'persist': 1 + n, 'pipeline': 3}[mode]
    desc = {'nonpersist': 'non-persistent HTTP (a new TCP connection for every object, one after another)', 'persist': 'persistent HTTP without pipelining (one connection, one request at a time)', 'pipeline': 'persistent HTTP with pipelining (all requests for the embedded objects are sent together)'}[mode]
    return nat(f'A web page has one base HTML file and {obj} embedded objects. Using {desc}, how many round-trip times (RTT) are needed to fetch the whole page? (Ignore transmission time and DNS.)', v, 'Opening a TCP connection costs 1 RTT; each request–response costs 1 RTT; with pipelining the embedded objects share one RTT.')

FACTS_CN = [("Link-state routing runs Dijkstra's algorithm on a map of the whole network", True), ('Distance-vector routing uses only information from direct neighbours', True), ('Distance-vector routing can suffer from the count-to-infinity problem', True), ('Every link-state router learns the link costs of the whole network', True),
            ('Distance-vector routing is based on Dijkstra\'s algorithm', False), ('TCP provides unreliable delivery', False), ('The TCP three-way handshake uses SYN, SYN+ACK and ACK', True), ('The IPv4 header checksum covers only the header', True),
            ('The fragment offset field counts 8-byte units', True), ('HTTP is a stateless protocol', True), ('DNS maps host names to IP addresses', True), ('Datagram packet switching needs a path to be set up before any data is sent', False),
            ('Circuit switching reserves capacity for the whole call', True), ('CSMA/CD detects collisions while a station is transmitting', True), ('Fragments of an IPv4 datagram are reassembled at the destination host', True)]
_reg('n_facts', 'CN', 'Routing (DV/LS)', FACTS_CN, 'Which of the following statements are TRUE?', 'Link state = Dijkstra on a full map of the network; distance vector = Bellman–Ford using neighbours only. IPv4 datagrams are fragmented in routers and reassembled at the destination. HTTP is stateless; datagram packet switching needs no setup, circuit switching reserves a path.')

# ======================= GENERAL APTITUDE
@template('Aptitude', 'Quantitative aptitude')
def q_percent(rng):
    a, b = rng.choice([5, 10, 15, 20, 25, 30, 40]), rng.choice([5, 10, 15, 20, 25, 30, 40]); up = rng.random() < .5
    f1 = 1 + a / 100 if up else 1 - a / 100; net = f1 * (1 - b / 100); ch = (net - 1) * 100
    return nat(f'A price {"rises" if up else "falls"} by {a}% and then falls by {b}%. What is the overall percentage change? (Use a minus sign for a fall; 2 decimals.)', round(ch, 2), f'Multiply the factors: {f1:g} × {1-b/100:g} = {net:.4f}.', tol=0.01)

@template('Aptitude', 'Quantitative aptitude')
def q_work(rng):
    a, b = rng.choice([(6, 12), (10, 15), (12, 18), (8, 24), (20, 30), (9, 18)]); t = F(a * b, a + b)
    return nat(f'A can do a job in {a} days and B in {b} days. Working together, how many days do they take? (2 decimals)', round(float(t), 2), f'Rates add: 1/{a} + 1/{b} = {a+b}/{a*b} per day, so time = {a*b}/{a+b}.', tol=0.01)

@template('Aptitude', 'Quantitative aptitude')
def q_speed(rng):
    v1, v2 = rng.choice([(30, 60), (40, 60), (20, 30), (60, 90), (30, 45)]); avg = 2 * v1 * v2 / (v1 + v2)
    return nat(f'A car travels from P to Q at {v1} km/h and returns at {v2} km/h over the same road. What is its average speed for the round trip in km/h? (2 decimals)', round(avg, 2), 'Average speed = total distance / total time = harmonic mean for equal distances: 2·v1·v2/(v1 + v2).', tol=0.01)

@template('Aptitude', 'Quantitative aptitude')
def q_arrange(rng):
    from collections import Counter
    w = rng.choice(['LEVEL', 'BANANA', 'MISSISSIPPI', 'COMMITTEE', 'APTITUDE', 'GATE', 'ENGINEER']); v = math.factorial(len(w))
    for c in Counter(w).values(): v //= math.factorial(c)
    return nat(f'How many distinct arrangements are there of all the letters of the word {w}?', v, f"n!/(p!·q!·…) for repeated letters: {len(w)}! divided by the factorial of each letter's count.")

@template('Aptitude', 'Quantitative aptitude')
def q_dice(rng):
    s = rng.randint(4, 10); fav = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s); g = math.gcd(fav, 36)
    fr = lambda x: f'{x // math.gcd(x, 36)}/{36 // math.gcd(x, 36)}'
    return mcq(f'Two fair dice are thrown. What is the probability that the sum is {s}?', fr(fav), [fr(x) for x in range(1, 9) if fr(x) != fr(fav)][:5], f'Count the pairs that sum to {s}: {fav}. Total pairs = 36.', rng=rng)

@template('Aptitude', 'Analytical aptitude')
def q_series(rng):
    kind = rng.choice(['ap', 'gp', 'sq']); a = rng.randint(2, 9)
    if kind == 'ap': d = rng.randint(2, 7); seq = [a + d * i for i in range(5)]; nxt = a + d * 5
    elif kind == 'gp': r = rng.choice([2, 3]); seq = [a * r ** i for i in range(5)]; nxt = a * r ** 5
    else: seq = [(i + a) ** 2 for i in range(5)]; nxt = (a + 5) ** 2
    return nat(f'What is the next number in the series {", ".join(map(str, seq))}, … ?', nxt, 'Look at the differences (constant: arithmetic), the ratios (constant: geometric) or whether the terms are squares.')

@template('Aptitude', 'Spatial aptitude')
def q_cubes(rng):
    n = rng.choice([3, 4, 5, 6]); k = rng.choice([1, 2, 3, 0]); cnt = {3: 8, 2: 12 * (n - 2), 1: 6 * (n - 2) ** 2, 0: (n - 2) ** 3}[k]
    return nat(f'A solid cube of side {n} is painted on all faces and then cut into {n**3} unit cubes. How many unit cubes have exactly {k} painted face(s)?', cnt, {3: 'Corner cubes: always 8.', 2: 'Edge cubes (not corners): 12 edges × (n − 2).', 1: 'Face-centre cubes: 6 faces × (n − 2)².', 0: 'Inner cubes: (n − 2)³.'}[k])

@template('Aptitude', 'Verbal aptitude')
def q_verbal(rng):
    items = [('The committee has finished ___ work.', 'its', ["it's", "their's", "its'"]), ('Neither of the answers ___ correct.', 'is', ['are', 'were', 'be']), ('She is senior ___ me.', 'to', ['than', 'from', 'over']),
             ('The experiment ___ completed last week.', 'was', ['were', 'are', 'have']), ('He has been working here ___ 2019.', 'since', ['for', 'from', 'by']), ('If I ___ you, I would apologise.', 'were', ['am', 'was', 'be']),
             ('Each of the students ___ a book.', 'has', ['have', 'are', 'were']), ('The weather affects my ___.', 'mood', ['affect', 'moody', 'moods are'])]
    t, r, w = rng.choice(items)
    return mcq(f'Choose the word that correctly fills the blank: {t}', r, w, 'Look for the grammar rule: possessive "its", singular "neither/each" takes a singular verb, "senior to", "since" with a point in time, "if I were".', rng=rng)
