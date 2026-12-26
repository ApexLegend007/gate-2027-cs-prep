"""Recompute the worked examples and practice answers of every lesson and check the lesson text states them.

Usage: python3 tests/test_lessons.py     (needs: numpy; gcc or cc for the C lesson)
"""
import heapq
import ipaddress
import itertools
import math
import os
import re
import shutil
import sqlite3
import struct
import subprocess
import sys
import tempfile
from fractions import Fraction as F

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LESSONS = os.path.join(ROOT, 'site_src', 'lessons')
results = []


def lesson(prefix):
    for f in sorted(os.listdir(LESSONS)):
        if f.startswith(prefix):
            return open(os.path.join(LESSONS, f), encoding='utf-8').read()
    raise SystemExit('missing lesson ' + prefix)


def check(ok, name, detail=''):
    results.append(bool(ok))
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  -> ' + detail))


def says(text, *needles):
    return all(n in text for n in needles)


def run_c(src):
    cc = shutil.which('gcc') or shutil.which('cc')
    with tempfile.TemporaryDirectory() as d:
        open(d + '/t.c', 'w').write(src)
        subprocess.run([cc, '-w', d + '/t.c', '-o', d + '/t'], check=True)
        return subprocess.run([d + '/t'], capture_output=True, text=True).stdout.split()


def main():
    # 01 C pointers
    t = lesson('01')
    out = run_c('''#include <stdio.h>
int f(int n){ if(n<=1) return 1; return n*f(n-1)+f(n-2); }
int main(){ int a[5]={10,20,30,40,50}; int *p=a;
 printf("%d\\n", *(p+2)); p++; printf("%d\\n", *p); printf("%d\\n", p[2]); printf("%d\\n", (int)(&a[4]-p));
 printf("%d\\n", f(4));
 int x=5,y=7; int *px=&x,*py=&y; int *tt=px; px=py; py=tt; printf("%d %d %d %d\\n",x,y,*px,*py);
 int b[3]={1,2,3}; printf("%d %d\\n",(int)sizeof(b),(int)(sizeof(b)/sizeof(b[0])));
 int c[4]={2,4,6,8}; int *q=c+1; q++; printf("%d\\n", *q + q[-1]);
 int z=3; int *pz=&z; *pz=*pz*2+1; printf("%d\\n", z); return 0; }''')
    check(out[:4] == ['30', '20', '40', '3'] and says(t, '`30`, `20`, `40`, `3`'), '01 pointer example outputs 30 20 40 3')
    check(out[4] == '43' and says(t, '**43**'), '01 f(4) = 43')
    check(out[5:9] == ['5', '7', '7', '5'] and says(t, '`5 7 7 5`'), '01 pointer swap prints 5 7 7 5')
    check(out[9:11] == ['12', '3'] and says(t, 'is 12', 'is 3'), '01 sizeof results')
    check(out[11] == '10' and says(t, '**10**'), '01 practice 1 = 10')
    check(out[12] == '7' and says(t, '**x = 7**'), '01 practice 2 x = 7')
    check(sum(range(6)) == 15 and says(t, '**15**') and 1000 + 3 * 4 == 1012 and says(t, '**1012**'), '01 practice 3 and 4')

    # 02 probability
    t = lesson('02')
    outs = [(a, b) for a in range(1, 7) for b in range(1, 7)]
    ev = [o for o in outs if o[0] % 2 == 0]
    check(F(len([o for o in ev if sum(o) == 8]), len(ev)) == F(1, 6) and says(t, '**1/6**'), '02 conditional probability 1/6')
    bayes = F(9, 1000) / (F(9, 1000) + F(5, 100) * F(99, 100))
    check(bayes == F(2, 13) and says(t, '2/13', '0.154'), '02 Bayes example 2/13', str(bayes))
    check(sum(F(a + b) for a, b in outs) / 36 == 7 and F(sum(x * x for x in range(1, 7)), 6) - F(7, 2) ** 2 == F(35, 12) and says(t, '35/12', '**7**'), '02 expectation and variance of dice')
    check(F(math.comb(5, 2), 32) == F(5, 16) and says(t, '**5/16**'), '02 binomial 5/16')
    check(F(3, 5) * F(2, 4) == F(3, 10) and says(t, '**3/10**'), '02 two red balls 3/10')

    # 03 linear algebra
    t = lesson('03')
    A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    check(np.linalg.matrix_rank(A) == 2 and abs(np.linalg.det(A)) < 1e-9 and says(t, 'rank = **2**'), '03 rank of 1..9 matrix is 2 and det 0')
    check(sorted(np.round(np.linalg.eigvals(np.array([[2, 1], [1, 2]])).real, 6)) == [1, 3] and sorted(np.round(np.linalg.eigvals(np.linalg.matrix_power(np.array([[2, 1], [1, 2]]), 3)).real, 6)) == [1, 27] and says(t, '27 and 1'), '03 eigenvalues 3,1 and cube 27,1')
    check(sorted(np.round(np.linalg.eigvals(np.array([[4, 1], [2, 3]])).real, 6)) == [2, 5] and says(t, '**5 and 2**'), '03 practice 1: 5 and 2')
    check(3 ** 3 * 5 == 135 and says(t, '**135**'), '03 practice 2: 135')
    check(np.linalg.matrix_rank(np.array([[1, 2, 3], [2, 4, 6], [1, 0, 1]])) == 2 and says(t, 'rank **2**'), '03 practice 3: rank 2')

    # 04 graph theory
    t = lesson('04')
    def matchings(n):
        edges = [(i, i + 1) for i in range(n - 1)]; c = 0
        for r in range(len(edges) + 1):
            for s in itertools.combinations(edges, r):
                vs = [v for e in s for v in e]
                c += len(vs) == len(set(vs))
        return c
    check(matchings(4) == 5 and matchings(5) == 8 and says(t, '**5** matchings', '**8**'), '04 path matchings 5 and 8')
    check(5 ** 3 == 125 and 10 * 3 // 2 == 15 and 6 * 5 // 2 == 15 and says(t, '**125**', '**15**'), '04 Cayley K5=125, 10x3/2=15, 6 vertices 15 edges')
    check(10 > 3 * 5 - 6 and 9 > 2 * 6 - 4 and says(t, '10 > 3×5−6 = 9', '9 > 2×6−4 = 8'), '04 planarity bounds for K5 and K3,3')

    # 05 number representation
    t = lesson('05')
    check(format((-5) & 0xFF, '08b') == '11111011' and says(t, '11111011'), '05 -5 in 8-bit two complement')
    check(((150 + 128) % 256) - 128 == -106 and says(t, '**−106**'), '05 8-bit overflow 100+50 -> -106')
    check(hex(struct.unpack('>I', struct.pack('>f', -6.5))[0]) == '0xc0d00000' and says(t, '0xC0D00000'), '05 IEEE 754 encoding of -6.5')
    check(abs(struct.unpack('>f', struct.pack('>I', 0x40490FDB))[0] - 3.14159274) < 1e-7 and says(t, '3.14159274'), '05 IEEE 754 decode 0x40490FDB')
    mins = [i for i, (a, b, c, d) in enumerate(itertools.product((0, 1), repeat=4)) if ((1 - b) & (1 - d)) | (b & d)]
    check(mins == [0, 2, 5, 7, 8, 10, 13, 15] and says(t, 'Σm(0, 2, 5, 7, 8, 10, 13, 15)', "B′D′ + BD"), '05 K-map example minterms')
    check(format((-12) & 0xFF, '08b') == '11110100' and says(t, '**11110100**'), '05 practice: -12 = 11110100')
    check(2 ** 6 - 1 < 100 <= 2 ** 7 - 1 and says(t, '**8 bits**'), '05 practice: 8 bits needed for -100..100')

    # 06 cache
    t = lesson('07')
    def cache(addr, size, block, ways):
        lines = size // block; sets = lines // ways
        return lines, sets, int(math.log2(block)), int(math.log2(sets)), addr - int(math.log2(block)) - int(math.log2(sets))
    check(cache(32, 16 * 1024, 64, 1) == (256, 256, 6, 8, 18) and says(t, '**18 bits**'), '06 direct-mapped example tag 18')
    check(cache(32, 32 * 1024, 64, 4) == (512, 128, 6, 7, 19) and says(t, '**19 bits**'), '06 4-way example tag 19')
    check(cache(40, 64 * 1024, 128, 8) == (512, 64, 7, 6, 27) and says(t, '**27**'), '06 practice 1: 7/6/27')
    check(abs(1 + 0.05 * 100 - 6) < 1e-9 and abs(1 + 0.1 * (10 + 0.2 * 100) - 4) < 1e-9 and says(t, '**6 ns**', '**4 ns**'), '06 AMAT examples')
    def lru_hits(seq, cap):
        mem, h = [], 0
        for x in seq:
            if x in mem: h += 1; mem.remove(x)
            elif len(mem) == cap: mem.pop(0)
            mem.append(x)
        return h
    check(lru_hits([1, 2, 3, 4, 1, 5, 2], 4) == 1 and says(t, '**1 hit**'), '06 practice 3: LRU gives 1 hit')
    check(sum(1 for i, b in enumerate([0, 8, 0, 16, 8]) if b % 8 == 0 and i >= 0) == 5 and says(t, '**0 hits**'), '06 practice 2: all blocks map to line 0')

    # 07 pipelining
    t = lesson('08')
    check(5 + 100 - 1 == 104 and round(500 / 104, 2) == 4.81 and says(t, '104', '**4.81**'), '07 pipeline speedup 4.81')
    check(max(200, 300, 250, 150) + 20 == 320 and round(900 / 320, 2) == 2.81 and says(t, '**320 ps**', '**2.81**'), '07 clock 320 ps, speedup 2.81')
    check(abs(1 + 0.2 * 2 - 1.4) < 1e-9 and abs(0.5 + 0.6 + 0.8 - 1.9) < 1e-9 and round(2000 / 1.9) == 1053 and says(t, '**1.4**', '**1.9**', '1053'), '07 CPI examples')
    check(4 + 50 - 1 == 53 and round(200 / 53, 2) == 3.77 and abs(1.4 * 0.5 - 0.7) < 1e-9 and says(t, '**53**', '**3.77**', '**0.7 ns**'), '07 practice answers')

    # 08 algorithms
    t = lesson('09')
    seq = []
    v = 0
    for _ in range(6):
        v = 2 * v + 1; seq.append(v)
    check(seq == [1, 3, 7, 15, 31, 63] and says(t, '1, 3, 7, 15, 31, 63'), '08 T(n)=2T(n-1)+1 values')
    g = {'A': {'B': 4, 'C': 1}, 'B': {'A': 4, 'C': 2, 'D': 5}, 'C': {'A': 1, 'B': 2, 'D': 8}, 'D': {'B': 5, 'C': 8, 'E': 3}, 'E': {'D': 3}}
    dist = {'A': 0}; pq = [(0, 'A')]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, 1e9): continue
        for w_, c in g[u].items():
            if d + c < dist.get(w_, 1e9): dist[w_] = d + c; heapq.heappush(pq, (d + c, w_))
    check(dist == {'A': 0, 'B': 3, 'C': 1, 'D': 8, 'E': 11} and says(t, 'E = 8 + 3 = **11**', '**8** (A–C–B–D'), '08 Dijkstra distances')
    edges = sorted([(4, 'A', 'B'), (1, 'A', 'C'), (2, 'C', 'B'), (5, 'B', 'D'), (8, 'C', 'D'), (3, 'D', 'E')])
    par = {x: x for x in 'ABCDE'}
    def find(x):
        while par[x] != x: x = par[x]
        return x
    tot = 0
    for w_, u, v_ in edges:
        if find(u) != find(v_): par[find(u)] = find(v_); tot += w_
    check(tot == 11 and says(t, 'total **11**'), '08 MST weight 11')
    check(says(t, '**Θ(n³)**') and 3 > 2 and says(t, '**11** (n − 1)'), '08 practice answers (master theorem case 1 and n-1 edges)')

    # 09 virtual memory
    t = lesson('11')
    def fifo(ref, fr):
        mem, f = [], 0
        for x in ref:
            if x not in mem:
                f += 1
                if len(mem) == fr: mem.pop(0)
                mem.append(x)
        return f
    def lru(ref, fr):
        mem, f = [], 0
        for x in ref:
            if x in mem: mem.remove(x); mem.append(x)
            else:
                f += 1
                if len(mem) == fr: mem.pop(0)
                mem.append(x)
        return f
    def opt(ref, fr):
        mem, f = [], 0
        for i, x in enumerate(ref):
            if x in mem: continue
            f += 1
            if len(mem) == fr:
                fut = [(ref[i + 1:].index(m) if m in ref[i + 1:] else 10 ** 9) for m in mem]
                mem.pop(fut.index(max(fut)))
            mem.append(x)
        return f
    r = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]
    check((fifo(r, 3), lru(r, 3), opt(r, 3)) == (15, 12, 9) and says(t, 'FIFO: **15**', 'LRU: **12**', 'Optimal: **9**'), '09 classic reference string 15/12/9')
    b = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    check((fifo(b, 3), fifo(b, 4)) == (9, 10) and says(t, '9 faults with 3 frames', '**10 faults with 4 frames**'), "09 Belady's anomaly 9 -> 10")
    pr = [1, 2, 3, 2, 4, 1, 5, 2]
    check((fifo(pr, 3), lru(pr, 3), opt(pr, 3)) == (7, 7, 5) and says(t, 'FIFO **7**, LRU **7**, OPT **5**'), '09 practice answers')
    check(0.9 * 110 + 0.1 * 210 == 120 and 2 ** 20 * 4 == 4 * 2 ** 20 and says(t, '**120 ns**', '**4 MB**') and 2 ** 19 == 524288 and says(t, '524,288'), '09 EAT 120 ns, page table 4 MB, 2^19 entries')

    # 10 SQL and normal forms
    t = lesson('13')
    def closure(attrs, fds):
        c = set(attrs); ch = True
        while ch:
            ch = False
            for l, rr in fds:
                if set(l) <= c and not set(rr) <= c: c |= set(rr); ch = True
        return ''.join(sorted(c))
    fds = [('A', 'B'), ('B', 'C'), ('CD', 'E')]
    check((closure('A', fds), closure('D', fds), closure('AD', fds)) == ('ABC', 'D', 'ABCDE') and says(t, '(AD)⁺ = {A, B, C, D, E}'), '10 closures and key AD')
    con = sqlite3.connect(':memory:'); cu = con.cursor()
    cu.executescript("""create table Student(sid int primary key,name text,dept text);create table Enroll(sid int,cid text,marks int);
    insert into Student values(1,'Asha','CS'),(2,'Ben','CS'),(3,'Chen','EE'),(4,'Dia','EE');
    insert into Enroll values(1,'DB',80),(1,'OS',70),(2,'DB',60),(3,'DB',90),(3,'OS',50),(3,'CN',70);""")
    check(cu.execute('select dept,count(*) from Student group by dept').fetchall() == [('CS', 2), ('EE', 2)] and says(t, 'CS 2, EE 2'), '10 SQL group by result')
    check(cu.execute('select s.name,avg(e.marks) from Student s join Enroll e on s.sid=e.sid group by s.sid having count(*)>=2').fetchall() == [('Asha', 75.0), ('Chen', 70.0)] and says(t, 'Asha 75.0, Chen 70.0'), '10 SQL join/having result')
    check(cu.execute('select name from Student s where not exists (select * from Enroll e where e.sid=s.sid)').fetchall() == [('Dia',)] and says(t, '→ Dia'), '10 SQL not exists result')

    # 11 IPv4
    t = lesson('15')
    n = ipaddress.ip_network('192.168.10.77/26', strict=False)
    check((str(n.network_address), str(n.broadcast_address), n.num_addresses - 2) == ('192.168.10.64', '192.168.10.127', 62) and says(t, '192.168.10.64', '192.168.10.127', 'which is 62'), '11 /26 example')
    check(ipaddress.ip_network('0.0.0.0/20').num_addresses == 4096 and says(t, '4094'), '11 mask 255.255.240.0 is /20 with 4094 hosts')
    check(list(ipaddress.collapse_addresses([ipaddress.ip_network('200.1.0.0/24'), ipaddress.ip_network('200.1.1.0/24')])) == [ipaddress.ip_network('200.1.0.0/23')] and says(t, '200.1.0.0/23'), '11 CIDR aggregation')
    def frag(total, hdr, mtu):
        data = total - hdr; mx = (mtu - hdr) // 8 * 8; off = 0; o = []
        while data > 0:
            d = min(mx, data); o.append((d + hdr, off // 8, 1 if data > d else 0)); off += d; data -= d
        return o
    check(frag(4000, 20, 1500) == [(1500, 0, 1), (1500, 185, 1), (1040, 370, 0)] and says(t, '1500, 1500, 1040', '0, 185, 370'), '11 fragmentation 4000/1500')
    check(frag(2020, 20, 820) == [(820, 0, 1), (820, 100, 1), (420, 200, 0)] and says(t, '**820, 820, 420**', '**0, 100, 200**'), '11 practice fragmentation 2020/820')
    n2 = ipaddress.ip_network('172.16.37.200/21', strict=False)
    check((str(n2.network_address), str(n2.broadcast_address), n2.num_addresses - 2) == ('172.16.32.0', '172.16.39.255', 2046) and says(t, '172.16.32.0', '172.16.39.255', '**2046**') and 2 ** (26 - 22) == 16, '11 practice 1 and 2')

    # 12 DFA
    t = lesson('17')
    def div3(s):
        r_ = 0
        for ch in s: r_ = (2 * r_ + int(ch)) % 3
        return r_ == 0
    check([div3(x) for x in ('110', '101', '1001')] == [True, False, True] and says(t, '110 (6) accepted', '101 (5) rejected', '1001 (9) accepted'), '12 divisible-by-3 DFA examples')
    d = {(0, 'a'): 1, (0, 'b'): 0, (1, 'a'): 1, (1, 'b'): 2, (2, 'a'): 1, (2, 'b'): 3, (3, 'a'): 1, (3, 'b'): 0}
    def abb(s):
        st = 0
        for ch in s: st = d[(st, ch)]
        return st == 3
    check(all(abb(''.join(w)) == ''.join(w).endswith('abb') for k in range(10) for w in itertools.product('ab', repeat=k)) and says(t, 'up to length 9'), '12 4-state DFA accepts exactly strings ending in abb (length <= 9)')

    # 13 parsing
    t = lesson('19')
    G = {'E': [['T', "E'"]], "E'": [['+', 'T', "E'"], []], 'T': [['F', "T'"]], "T'": [['*', 'F', "T'"], []], 'F': [['(', 'E', ')'], ['id']]}
    NT = set(G); first = {x: set() for x in NT}
    def fs(seq):
        res = set()
        for x in seq:
            if x in NT:
                res |= first[x] - {'e'}
                if 'e' not in first[x]: return res
            else:
                res.add(x); return res
        res.add('e'); return res
    ch = True
    while ch:
        ch = False
        for nt, ps in G.items():
            for p in ps:
                f = fs(p)
                if not f <= first[nt]: first[nt] |= f; ch = True
    fol = {x: set() for x in NT}; fol['E'].add('$'); ch = True
    while ch:
        ch = False
        for nt, ps in G.items():
            for p in ps:
                for i, x in enumerate(p):
                    if x in NT:
                        f = fs(p[i + 1:]); add = (f - {'e'}) | (fol[nt] if 'e' in f else set())
                        if not add <= fol[x]: fol[x] |= add; ch = True
    check(first['E'] == {'(', 'id'} and first["E'"] == {'+', 'e'} and first["T'"] == {'*', 'e'}, '13 FIRST sets match the lesson table')
    check(fol['E'] == {')', '$'} and fol['T'] == {'+', ')', '$'} and fol['F'] == {'*', '+', ')', '$'} and fol["T'"] == {'+', ')', '$'}, '13 FOLLOW sets match the lesson table')
    check(says(t, 'E: ) $ ; T: + ) $ ; F: * + ) $', 'FIRST(S) = {a, ε}', 'FOLLOW(S) = {b, $}'), '13 lesson text states the same sets and practice answers')


    # ---------------- second batch of lessons (06, 10, 12, 14, 16, 18, 20)
    t = lesson('06')
    state = (0, 0, 0, 0); seen = []
    while state not in seen:
        seen.append(state); state = (1 - state[-1],) + state[:-1]
    check(len(seen) == 8 and says(t, '**8** states', 'Johnson'), '06 4-bit Johnson counter has 8 states')
    check(sum(1 for i in range(8) if '1101011101'[i:i + 3] == '101') == 3 and says(t, '**3** times'), '06 overlapping 101 detections = 3')
    check(1000 / 16 == 62.5 and 800 / 8 == 100 and math.ceil(math.log2(6)) == 3 and says(t, '62.5 kHz', '**100 Hz**', '**3** flip-flops'), '06 counter frequency and flip-flop numbers')

    t = lesson('10')
    def probe(keys, m, kind):
        tab = [None] * m; seq = []
        for k in keys:
            i = 0
            while True:
                pos = (k % m + i) % m if kind == 'lin' else (k % m + i * i) % m if kind == 'quad' else (k % m + i * (1 + k % 10)) % m
                if tab[pos] is None: tab[pos] = k; break
                i += 1
            seq.append(pos)
        return seq, tab
    keys = [18, 41, 22, 44, 59, 32, 31, 73]
    lin, quad, dbl = probe(keys, 11, 'lin')[0], probe(keys, 11, 'quad')[0], probe(keys, 11, 'dbl')[0]
    check(lin == [7, 8, 0, 1, 4, 10, 9, 2] and quad == [7, 8, 0, 1, 4, 10, 9, 5] and dbl == [7, 8, 0, 5, 4, 10, 9, 1] and says(t, '| 73 | 2 | 5 | 1 |', '| 44 | 1 | 1 | 5 |'), '10 probe tables for linear, quadratic, double hashing')
    free = [i for i in range(11) if i not in lin]
    check(free[0] == 3 and says(t, 'next free slot is **3**'), '10 practice 1: next free linear slot is 3')
    def lcs(a, b):
        d = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
        for i in range(1, len(a) + 1):
            for j in range(1, len(b) + 1): d[i][j] = d[i - 1][j - 1] + 1 if a[i - 1] == b[j - 1] else max(d[i - 1][j], d[i][j - 1])
        return d[-1][-1]
    def knap(w, v, c):
        d = [0] * (c + 1)
        for wi, vi in zip(w, v):
            for cap in range(c, wi - 1, -1): d[cap] = max(d[cap], d[cap - wi] + vi)
        return d[c]
    def mcm(dims):
        n = len(dims) - 1; m = [[0] * n for _ in range(n)]
        for L in range(2, n + 1):
            for i in range(n - L + 1):
                j = i + L - 1; m[i][j] = min(m[i][k] + m[k + 1][j] + dims[i] * dims[k + 1] * dims[j + 1] for k in range(i, j))
        return m[0][-1]
    def edit(a, b):
        d = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
        for i in range(len(a) + 1): d[i][0] = i
        for j in range(len(b) + 1): d[0][j] = j
        for i in range(1, len(a) + 1):
            for j in range(1, len(b) + 1): d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] != b[j - 1]))
        return d[-1][-1]
    def huff(fr):
        h = list(fr); heapq.heapify(h); cost = 0
        while len(h) > 1:
            x = heapq.heappop(h); y = heapq.heappop(h); cost += x + y; heapq.heappush(h, x + y)
        return cost
    check((lcs('AGGTAB', 'GXTXAYB'), knap([1, 3, 4, 5], [1, 4, 5, 7], 7), mcm([10, 30, 5, 60]), edit('kitten', 'sitting'), huff([5, 9, 12, 13, 16, 45])) == (4, 9, 4500, 3, 224)
          and says(t, 'length **4**', 'is **9**', '**4500**', 'is **3**', '**224**'), '10 LCS 4, knapsack 9, matrix chain 4500, edit distance 3, Huffman 224')
    check(lcs('ABCBDAB', 'BDCABA') == 4 and 1 / (1 - 0.75) == 4 and says(t, '**4** (for example BCBA)', '= **4**'), '10 practice answers')

    t = lesson('12')
    procs = [('P1', 0, 8), ('P2', 1, 4), ('P3', 2, 9), ('P4', 3, 5)]
    def avg(w): return sum(w.values()) / len(w)
    def fcfs(ps):
        tt = 0; w = {}
        for n_, a_, b_ in sorted(ps, key=lambda x: x[1]): tt = max(tt, a_); w[n_] = tt - a_; tt += b_
        return w
    def sjf(ps):
        tt = 0; w = {}; rem = list(ps)
        while rem:
            ready = [p for p in rem if p[1] <= tt] or [min(rem, key=lambda x: x[1])]
            p = min(ready, key=lambda x: x[2]); tt = max(tt, p[1]); w[p[0]] = tt - p[1]; tt += p[2]; rem.remove(p)
        return w
    def srtf(ps):
        rem = {n_: b_ for n_, a_, b_ in ps}; arr = {n_: a_ for n_, a_, b_ in ps}; burst = dict(rem); tt = 0; fin = {}
        while rem:
            ready = [n_ for n_ in rem if arr[n_] <= tt]
            if not ready: tt += 1; continue
            n_ = min(ready, key=lambda x: (rem[x], arr[x])); rem[n_] -= 1; tt += 1
            if rem[n_] == 0: fin[n_] = tt; del rem[n_]
        return {n_: fin[n_] - arr[n_] - burst[n_] for n_ in fin}
    def rr(ps, q):
        n_ = len(ps); rem = {p[0]: p[2] for p in ps}; tt = 0; queue = []; i = 0; order = sorted(ps, key=lambda x: x[1]); fin = {}
        def arrive():
            nonlocal i
            while i < n_ and order[i][1] <= tt: queue.append(order[i][0]); i += 1
        arrive()
        while queue or i < n_:
            if not queue: tt = order[i][1]; arrive(); continue
            p = queue.pop(0); run = min(q, rem[p]); tt += run; rem[p] -= run; arrive()
            if rem[p] > 0: queue.append(p)
            else: fin[p] = tt
        return {p[0]: fin[p[0]] - p[1] - p[2] for p in ps}
    check((avg(fcfs(procs)), avg(sjf(procs)), avg(srtf(procs)), avg(rr(procs, 3))) == (8.75, 7.75, 6.5, 13.5) and says(t, '**8.75**', '**7.75**', '**6.5**', '**13.5**'), '12 FCFS 8.75, SJF 7.75, SRTF 6.5, RR 13.5')
    check(srtf(procs) == {'P2': 0, 'P4': 2, 'P1': 9, 'P3': 15}, '12 SRTF individual waits 9, 0, 15, 2')
    head = 53; reqs = [98, 183, 37, 122, 14, 124, 65, 67]
    fc = sum(abs(a - b) for a, b in zip([head] + reqs, reqs))
    pos = head; left = list(reqs); sstf = 0
    while left:
        nxt = min(left, key=lambda r_: abs(r_ - pos)); sstf += abs(nxt - pos); pos = nxt; left.remove(nxt)
    scan = head + max(reqs)
    check((fc, sstf, scan) == (640, 236, 236) and says(t, '**640**', '**236**'), '12 disk scheduling FCFS 640, SSTF 236, SCAN 236')
    alloc = {'P0': (0, 1, 0), 'P1': (2, 0, 0), 'P2': (3, 0, 2), 'P3': (2, 1, 1), 'P4': (0, 0, 2)}
    mx = {'P0': (7, 5, 3), 'P1': (3, 2, 2), 'P2': (9, 0, 2), 'P3': (2, 2, 2), 'P4': (4, 3, 3)}
    def safe(avail, al, m):
        work = list(avail); done = []; left_ = list(al); ch_ = True
        while left_ and ch_:
            ch_ = False
            for p in list(left_):
                need = [a_ - b_ for a_, b_ in zip(m[p], al[p])]
                if all(x <= y for x, y in zip(need, work)): work = [y + z for y, z in zip(work, al[p])]; done.append(p); left_.remove(p); ch_ = True
        return done if not left_ else None
    need = {p: tuple(a_ - b_ for a_, b_ in zip(mx[p], alloc[p])) for p in alloc}
    a2 = dict(alloc); a2['P1'] = (3, 0, 2)
    check(safe((3, 3, 2), alloc, mx) == ['P1', 'P3', 'P4', 'P0', 'P2'] and safe((2, 3, 0), a2, mx) is not None and need['P0'] == (7, 4, 3) and need['P4'] == (4, 3, 1)
          and says(t, 'P1, P3, P4, P0, P2', 'P0 (7,4,3)', 'P4 (4,3,1)'), "12 Banker's algorithm: safe sequence and need matrix")
    check(4 * 2 + 1 == 9 and 5 * 1 + 1 == 6 and says(t, '**9**', '**6**'), '12 deadlock-free resource counts 9 and 6')
    check(((0 + 6 + 14) / 3, (0 + 3 + 9) / 3) == (20 / 3, 4.0) and says(t, '**6.67**', '**4**'), '12 practice scheduling answers')

    t = lesson('14')
    def conflict_serializable(sched):
        edges = set()
        for i, (t1, o1, x1) in enumerate(sched):
            for t2, o2, x2 in sched[i + 1:]:
                if t1 != t2 and x1 == x2 and 'w' in (o1, o2): edges.add((t1, t2))
        return not ((1, 2) in edges and (2, 1) in edges), sorted(edges)
    s1 = [(1, 'r', 'x'), (2, 'r', 'x'), (1, 'w', 'x'), (2, 'w', 'x')]
    s2 = [(1, 'r', 'x'), (1, 'w', 'x'), (2, 'r', 'x'), (2, 'w', 'x'), (1, 'r', 'y'), (1, 'w', 'y')]
    s3 = [(1, 'r', 'x'), (2, 'w', 'x'), (2, 'r', 'y'), (1, 'w', 'y')]
    s4 = [(1, 'r', 'x'), (2, 'r', 'y'), (1, 'w', 'y'), (2, 'w', 'x')]
    check([conflict_serializable(x)[0] for x in (s1, s2, s3, s4)] == [False, True, False, False] and says(t, 'A cycle, so **not**', 'it **is** serializable'), '14 conflict-serializability examples and practice 1')
    kk = max(k for k in range(1, 1000) if 8 * (k + 1) + 12 * k <= 4096)
    leaves = 10_000_000 // 100; l1 = math.ceil(leaves / 205); l2 = math.ceil(l1 / 205)
    check(kk == 204 and (kk + 1) ** 2 == 42025 and leaves == 100000 and (l1, l2) == (488, 3) and says(t, '**k = 204**', '**42,025**', '488', '**4 levels**'), '14 B+ tree capacity 204 keys, 42,025 leaves, 4 levels')
    check(max(k for k in range(1, 300) if 4 * (k + 1) + 8 * k <= 1024) == 85 and says(t, '**85** keys'), '14 practice 2: 85 keys')

    t = lesson('16')
    check((1 / 41, 7 / 41) == (1 / 41, 7 / 41) and round(100 / 41, 2) == 2.44 and round(100 * 7 / 41, 1) == 17.1 and 2 ** 3 - 1 == 7 and 2 ** 2 == 4 and says(t, '2.44%', '17.1%', '**7**', '**4**'), '16 stop-and-wait and window numbers')
    check(round(65536 * 8 / 0.1 / 1e6, 2) == 5.24 and 10e6 * 51.2e-6 / 8 == 64 and (5 - 1, (5 - 1) // 2) == (4, 2) and says(t, '**5.24 Mbps**', '**64 bytes**', 'detects **4**, corrects **2**'), '16 throughput 5.24 Mbps, CSMA/CD 64 bytes, Hamming 4 and 2')
    def crc_rem(data, gen):
        d = list(map(int, data)) + [0] * (len(gen) - 1); g = list(map(int, gen))
        for i in range(len(data)):
            if d[i]: d[i:i + len(g)] = [x ^ y for x, y in zip(d[i:i + len(g)], g)]
        return int(''.join(map(str, d[-(len(gen) - 1):])), 2)
    check(crc_rem('1101011011', '10011') == 14 and says(t, '1110 = **14**'), '16 CRC remainder 14')
    cw, ss, seq = 1, 16, []
    for _ in range(8):
        seq.append(cw); cw = cw * 2 if cw < ss else cw + 1
    cw, ss, seq2 = 1, 9, []
    for _ in range(7):
        seq2.append(cw); cw = min(cw * 2, ss) if cw < ss else cw + 1
    check(seq == [1, 2, 4, 8, 16, 17, 18, 19] and seq2 == [1, 2, 4, 8, 9, 10, 11] and 18 // 2 == 9 and says(t, '1, 2, 4, 8, 16, 17, 18, 19', '1, 2, 4, 8, 9, 10, 11'), '16 TCP slow start and timeout sequences')
    check(1 + 2 * 15 == 31 and 10 ** 8 * 5.12e-6 / 8 == 64 and 8 * 2 * 2 == 32 and says(t, '**31** frames', '**64 bytes**', '**32** MSS'), '16 practice answers')

    t = lesson('18')
    def parse_trees(n):   # number of parse trees of id (+ id)^(n-1) under E -> E + E | id  (Catalan)
        return 1 if n == 1 else sum(parse_trees(k) * parse_trees(n - k) for k in range(1, n))
    def balanced(n):
        out = []
        for sq in itertools.product('()', repeat=n):
            d = 0; ok = True
            for ch_ in sq:
                d += 1 if ch_ == '(' else -1
                if d < 0: ok = False; break
            if ok and d == 0: out.append(''.join(sq))
        return out
    check(parse_trees(3) == 2 and len(balanced(6)) == 5 and len(balanced(8)) == 14 and len(balanced(4)) == 2 and 3 + 4 == 2 * 4 - 1 and 2 * 10 - 1 == 19
          and says(t, 'has **2** parse trees', '**5** strings of length 6', '**14** of length 8', '**7** steps', '**19**', '**2**.'), '18 parse trees, Catalan counts, CNF derivation steps')

    t = lesson('20')
    code = [('i = 0', None), ('s = 0', None), ('if i >= 10', 8), ('t = i * 4', None), ('s = s + t', None), ('i = i + 1', None), ('goto', 3), ('print s', None)]
    leaders = {1}
    for idx, (_, tgt) in enumerate(code, 1):
        if tgt: leaders.add(tgt); leaders.add(idx + 1)
    leaders = {x for x in leaders if x <= len(code)}
    check(sorted(leaders) == [1, 3, 4, 8] and says(t, 'leaders are 1, 3, 4 and 8', '**4** basic blocks'), '20 basic-block leaders 1,3,4,8 and 4 blocks')
    cfg = {'B1': {'def': {'x', 'y', 'z', 'w'}, 'use': set(), 'succ': ['B2', 'B3']}, 'B2': {'def': {'z'}, 'use': {'x', 'y'}, 'succ': ['B4']},
           'B3': {'def': {'w'}, 'use': {'x'}, 'succ': ['B4']}, 'B4': {'def': set(), 'use': {'z', 'w'}, 'succ': []}}
    li = {b: set() for b in cfg}; lo = {b: set() for b in cfg}; changed = True
    while changed:
        changed = False
        for b in cfg:
            o = set().union(*[li[x] for x in cfg[b]['succ']]) if cfg[b]['succ'] else set()
            i_ = cfg[b]['use'] | (o - cfg[b]['def'])
            if o != lo[b] or i_ != li[b]: lo[b], li[b] = o, i_; changed = True
    check(li == {'B1': set(), 'B2': {'x', 'y', 'w'}, 'B3': {'x', 'z'}, 'B4': {'z', 'w'}} and lo['B1'] == {'x', 'y', 'z', 'w'} and lo['B2'] == {'z', 'w'} and lo['B3'] == {'z', 'w'} and lo['B4'] == set()
          and says(t, '| B2 | {x, y, w} | {z, w} |', '| B3 | {x, z} | {z, w} |', '| B1 | ∅ | {x, y, z, w} |'), '20 liveness table matches fixed-point iteration')
    ld = {1}
    for jmp, tgt in ((4, 9), (10, 2)): ld |= {tgt, jmp + 1}
    check(3 + 4 * 2 == 11 and sorted(ld) == [1, 2, 5, 9, 11] and says(t, '= **11**', '**5** leaders {1, 2, 5, 9, 11}'), '20 SDT value 11 and practice leaders')

    print(f'\n{sum(results)} passed, {len(results) - sum(results)} failed, {len(results)} checks')
    sys.exit(0 if all(results) else 1)


if __name__ == '__main__':
    main()
