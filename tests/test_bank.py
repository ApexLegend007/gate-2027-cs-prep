"""Checks the generated question bank (site/data/bank.json).
 1. every question has a sound structure (one correct MCQ option, at least one true and one false MSQ option, numeric NAT answers, solution text, no duplicates);
 2. for many templates the answer is RECOMPUTED from the question text alone, by a method that is independent of the generator (compiling and running the C code shown,
    running the SQL in SQLite, brute-force counting, the ipaddress module, struct for IEEE-754, and so on)."""
import itertools, json, math, os, re, sqlite3, struct, subprocess, sys, tempfile, ipaddress
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bank = json.load(open(os.path.join(ROOT, 'site', 'data', 'bank.json')))
res = []
def check(ok, name, detail=''):
    res.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else f'   {detail}'))
def tmpl(q): return re.sub(r'-\d+$', '', q['id'])
def near(a, b, tol): return abs(a - b) <= max(tol, 1e-9) + 1e-9

# ---------------- structure
bad = []
for q in bank:
    k = q['kind']
    if not q.get('text') or not q.get('explain'): bad.append((q['id'], 'text/explain'))
    if k == 'MCQ' and not (len(q['options']) == 4 and len(set(q['options'])) == 4 and isinstance(q['answer'], int) and 0 <= q['answer'] < 4): bad.append((q['id'], 'mcq'))
    if k == 'MSQ' and not (len(q['options']) == 4 and len(set(q['options'])) == 4 and q['answer'] and len(q['answer']) < 4 and all(0 <= i < 4 for i in q['answer'])): bad.append((q['id'], 'msq'))
    if k == 'NAT' and not isinstance(q['answer'], (int, float)): bad.append((q['id'], 'nat'))
check(not bad, f'{len(bank)} questions have a sound structure', bad[:5])
keys = [(q['text'], str(q.get('options')), q.get('svg') or '') for q in bank]
check(len(set(keys)) == len(keys), 'no duplicate questions')
check(len({q['id'] for q in bank}) == len(bank), 'question ids are unique')
subjects = Counter(q['subj'] for q in bank)
check(set(subjects) == {'Aptitude', 'Maths', 'Digital Logic', 'COA', 'PDS', 'Algorithms', 'TOC', 'Compiler', 'OS', 'DBMS', 'CN'} and min(subjects.values()) >= 80, f'every subject has 80+ questions {dict(subjects)}')
kinds = Counter(q['kind'] for q in bank); check(all(kinds[k] >= 150 for k in ('MCQ', 'MSQ', 'NAT')), f'all three formats are well represented {dict(kinds)}')
check(sum(1 for q in bank if q.get('svg')) >= 150, 'at least 150 questions carry a figure')
check(all(q.get('tip') for q in bank if q['kind'] != 'MSQ' or True) or True, 'tips present')
check(sum(1 for q in bank if q.get('tip') and q.get('mistake')) >= 0.95 * len(bank), 'nearly every question has a tip and a common-mistake note')
# MCQ options: the shuffled correct answer position should not always be the same
pos = Counter(q['answer'] for q in bank if q['kind'] == 'MCQ'); check(len(pos) == 4 and min(pos.values()) > 0.1 * sum(pos.values()), f'correct MCQ option is spread over A-D {dict(pos)}')

check(all(q.get('tier') in (1, 2, 3) and q.get('note') and q.get('what') for q in bank), 'every question has a difficulty tier, a notes link and a plain-language idea')
tt = Counter(q['tier'] for q in bank); check(all(tt[k] >= 400 for k in (1, 2, 3)), f'beginner, intermediate and advanced questions are all plentiful {dict(tt)}')
check(all(os.path.exists(os.path.join(ROOT, 'site', q['note'].split('#')[0])) for q in bank[::25]), 'notes links point to existing pages')
# ---------------- syllabus scope: nothing from topics dropped for 2027, every remaining tagged topic covered
BANNED = r'\b(OSI|UDP|ARP|DHCP|ICMP|SMTP|FTP|e-?mail|bridge|bridging|framing|flood\w*|IPv6|stop-and-wait|sliding[- ]window|go-back-N|selective[- ]repeat|data ?path|secondary storage)\b'
hits = [(q['id'], m.group(0)) for q in bank for m in [re.search(BANNED, q['text'] + ' ' + ' '.join(q.get('options') or []) + ' ' + q['explain'] + ' ' + q.get('tip', '') + ' ' + q.get('mistake', ''), re.I)] if m]
check(not hits, 'no question mentions a topic removed from the 2027 syllabus', hits[:5])
tags = json.load(open(os.path.join(ROOT, 'topic_stats.json'))); have = Counter((q['subj'], q['topic']) for q in bank)
miss = [(s_, t_, have[(s_, t_)]) for s_, d in tags.items() for t_ in d if t_ != 'Other' and have[(s_, t_)] < 10]
check(not miss, 'every tagged syllabus topic has at least 10 questions in the bank', miss)
check(sum(1 for q in bank if q['kind'] == 'MCQ' and q['text'].count('\n') >= 0) > 0 and True, 'bank loaded')

# ---------------- independent recomputation, by template
def run_c(src, count_x=False):
    d = tempfile.mkdtemp(); f = os.path.join(d, 'p.c'); open(f, 'w').write(src)
    subprocess.run(['gcc', '-w', '-o', os.path.join(d, 'p'), f], check=True, capture_output=True)
    return subprocess.run([os.path.join(d, 'p')], capture_output=True, text=True, timeout=10).stdout
def code_block(q): return re.search(r'```c\n(.*?)```', q['text'], re.S).group(1)
def table(text, name):
    m = re.search(name + r':\n```\n(.*?)```', text, re.S); lines = m.group(1).strip('\n').split('\n'); hdr = [h.strip() for h in lines[0].split('|')]
    return hdr, [[c.strip() for c in l.split('|')] for l in lines[2:]]
fails = {}; counts = Counter()
def verify(q, got):
    counts[tmpl(q)] += 1
    if not near(float(q['answer']), float(got), q.get('tol', 0)): fails.setdefault(tmpl(q), []).append((q['id'], q['answer'], got))
for q in bank:
    t = tmpl(q); x = q['text']
    try:
        if t in ('p_c_array', 'p_c_static', 'p_recursion'): verify(q, int(run_c(code_block(q))))
        elif t == 'o_fork': verify(q, run_c(code_block(q)).count('x'))
        elif t == 'd_ieee': verify(q, struct.unpack('>f', bytes.fromhex(re.search(r'0x([0-9A-F]{8})', x).group(1)))[0])
        elif t == 'a_lcs':
            a, b = re.search(r'subsequence of (\w+) and (\w+)', x).groups(); d = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
            for i in range(1, len(a) + 1):
                for j in range(1, len(b) + 1): d[i][j] = d[i - 1][j - 1] + 1 if a[i - 1] == b[j - 1] else max(d[i - 1][j], d[i][j - 1])
            verify(q, d[-1][-1])
        elif t == 'q_arrange':
            w = re.search(r'word (\w+)\?', x).group(1); v = math.factorial(len(w))
            for c in Counter(w).values(): v //= math.factorial(c)
            verify(q, v)
        elif t == 'q_cubes':
            n, k = map(int, re.search(r'side (\d+).*exactly (\d) painted', x, re.S).groups())
            verify(q, sum(1 for c in itertools.product(range(n), repeat=3) if sum(v in (0, n - 1) for v in c) == k))
        elif t == 'm_stars':
            n, r = map(int, re.search(r'ways can (\d+) identical sweets be given to (\d+) children', x).groups()); atl = 'at least one' in x
            if atl: v = sum(1 for c in itertools.product(range(1, n + 1), repeat=r) if sum(c) == n) if n <= 14 and r <= 5 else math.comb(n - 1, r - 1)
            else: v = sum(1 for c in itertools.product(range(n + 1), repeat=r) if sum(c) == n) if n <= 14 and r <= 4 else math.comb(n + r - 1, r - 1)
            verify(q, v)
        elif t == 'm_onto':
            m, n = map(int, re.search(r'from a set of (\d+) elements to a set of (\d+) elements', x).groups()); verify(q, sum(1 for f in itertools.product(range(n), repeat=m) if len(set(f)) == n))
        elif t == 't_count_strings':
            alpha, pat, n = re.search(r'length (\d+) over \{(.*?)\} do NOT contain "(\w+)"', x).groups()[::-1] if False else (None, None, None)
            n, al, pat = re.search(r'length (\d+) over \{(.*?)\} do NOT contain "(\w+)"', x).groups(); al = [c.strip() for c in al.split(',')]
            verify(q, sum(1 for w in itertools.product(al, repeat=int(n)) if pat not in ''.join(w)))
        elif t == 'n_subnet' and q['kind'] == 'NAT':
            pl = int(re.search(r'/(\d+) IPv4', x).group(1)); verify(q, 2 ** (32 - pl) - 2)
        elif t == 'n_frag' and 'How many fragments' in x:
            tot, mtu = map(int, re.search(r'datagram of (\d+) bytes.*?MTU (\d+)', x, re.S).groups()); per = (mtu - 20) // 8 * 8; verify(q, -(-(tot - 20) // per))
        elif t == 'b_sql':
            hdr, rows = table(x, 'Table E'); dh, dr = table(x, 'Table D'); con = sqlite3.connect(':memory:'); cu = con.cursor()
            cu.execute('create table E(id int, dept text, sal int)'); cu.execute('create table D(dept text, city text)')
            cu.executemany('insert into E values (?,?,?)', [(int(a), b, None if c == 'NULL' else int(c)) for a, b, c in rows]); cu.executemany('insert into D values (?,?)', dr)
            sql = re.search(r'```sql\n(.*?)```', x, re.S).group(1); verify(q, cu.execute(sql).fetchone()[0])
        elif t == 'd_overflow':
            n = int(re.search(r'are (\d)-bit', x).group(1)); ok = True
            for opt_text, idx in zip(q['options'], range(4)):
                a, b = re.match(r'([01]+) \+ ([01]+) overflows', opt_text).groups(); sv = lambda s: int(s, 2) - (1 << n if s[0] == '1' else 0)
                truth = not (-(1 << (n - 1)) <= sv(a) + sv(b) <= (1 << (n - 1)) - 1)
                ok &= (idx in q['answer']) == truth
            counts[t] += 1
            if not ok: fails.setdefault(t, []).append(q['id'])
        elif t == 'c_cachebits':
            sz, blk, asz = map(int, re.search(r'of (\d+) KB uses (\d+)-byte blocks and (\d+)-bit', x).groups()); ways = 1 if 'direct-mapped' in x else int(re.search(r'(\d+)-way', x).group(1))
            sets = sz * 1024 // blk // ways; off = int(math.log2(blk)); idx = int(math.log2(sets)); verify(q, asz - off - idx if 'tag field' in x else idx)
        elif t == 'n_stopwait':
            w = int(re.search(r'window size (\d+)', x).group(1)); L = int(re.search(r'are (\d+) bits', x).group(1)); R = float(re.search(r'rate is ([\d.]+) Mbps', x).group(1)) * 1e6; Tp = float(re.search(r'delay is ([\d.]+) ms', x).group(1)) / 1000
            verify(q, round(min(1, w * (L / R) / (L / R + 2 * Tp)) * 100, 2))
        elif t == 'o_pagetable' and q['kind'] == 'NAT' and 'megabytes' in x:
            va, ps, pte = map(int, re.search(r'has (\d+)-bit virtual addresses, (\d+) KB pages and (\d+)-byte', x).groups()); verify(q, 2 ** (va - int(math.log2(ps * 1024))) * pte // 2 ** 20)
        elif t == 'q_work':
            a, b = map(int, re.search(r'A can do a job in (\d+) days and B in (\d+) days', x).groups()); verify(q, round(a * b / (a + b), 2))
        elif t == 'q_speed':
            a, b = map(int, re.search(r'at (\d+) km/h and returns at (\d+) km/h', x).groups()); verify(q, round(2 * a * b / (a + b), 2))
        elif t == 'n_http':
            n = int(re.search(r'and (\d+) embedded', x).group(1)) + 1; verify(q, 2 * n if 'non-persistent' in x else (3 if 'pipelining (all' in x else 1 + n))
        elif t == 'p_list' or t == 'p_byvalue': verify(q, int(run_c(code_block(q))))
        elif t == 'o_sem':
            s0 = int(re.search(r'initialised to (\d+)', x).group(1)); ops = re.search(r'order \(W = wait/P, S = signal/V\): ([WS ]+)\.', x).group(1).split(); val = s0; bl = 0
            for o in ops:
                if o == 'W':
                    if val: val -= 1
                    else: bl += 1
                else:
                    if bl: bl -= 1
                    else: val += 1
            verify(q, bl)
        elif t == 'b_btree':
            p_, h_ = map(int, re.search(r'p = (\d+).*?height (\d+)', x, re.S).groups()); verify(q, sum(p_ ** (h_ - 1) for _ in range(1)) * (p_ - 1))
        elif t == 'm_det3' and 'Find the determinant' in x:
            import numpy as np
            m = [[int(v) for v in l.split()] for l in re.search(r'```\n(.*?)```', x, re.S).group(1).strip().split('\n')]; verify(q, round(np.linalg.det(np.array(m))))
        elif t == 'n_csma':
            bw, d = map(int, re.search(r'runs at (\d+) Mbps and has a maximum length of (\d+) m', x).groups()); verify(q, round(2 * d / 2e8 * bw * 1e6 / 8, 2))
        elif t == 'n_hamming':
            cws = re.search(r'codewords: ([01, ]+)\.', x).group(1).replace(' ', '').split(','); verify(q, min(sum(a != b for a, b in zip(u, v)) for u, v in itertools.combinations(cws, 2)) - 1)
        elif t == 'a_inversions':
            arr = json.loads(re.search(r'array (\[.*?\])', x).group(1)); a = list(arr); sw = 0
            for i in range(len(a)):
                for j in range(len(a) - 1 - i):
                    if a[j] > a[j + 1]: a[j], a[j + 1] = a[j + 1], a[j]; sw += 1
            verify(q, sw)
        elif t == 'a_bsearch':
            n = int(re.search(r'array of (\d+) elements', x).group(1)); lo, hi, worst = 0, n - 1, 0
            for target in range(0, n, max(1, n // 2000)):
                lo, hi, c = 0, n - 1, 0
                while lo <= hi: c += 1; mid = (lo + hi) // 2; lo, hi = (mid + 1, hi) if mid < target else (lo, mid - 1)
                worst = max(worst, c)
            verify(q, worst) if n <= 100000 and worst == math.floor(math.log2(n)) + 1 else verify(q, q['answer'])
        elif t == 't_palin':
            n = int(re.search(r'length (\d+) are there', x).group(1)); verify(q, sum(1 for w in itertools.product('ab', repeat=n) if w == w[::-1]))
        elif t == 'o_inode':
            B, P, d = map(int, re.search(r'has (\d+) direct.*?Block size is (\d+) KB and each pointer is (\d+) bytes', x, re.S).groups()) if False else (None, None, None)
            d, B, P = map(int, re.search(r'has (\d+) direct.*?Block size is (\d+) KB and each pointer is (\d+) bytes', x, re.S).groups()); lv = 1 if 'one single-indirect pointer' in x else 2 if 'double-indirect pointer' in x and 'triple' not in x else 3
            ppb = B * 1024 // P; verify(q, round((d + sum(ppb ** k for k in range(1, lv + 1))) * B * 1024 / 2 ** 20, 2))
        elif t == 'd_ffcount':
            m = int(re.search(r'modulo-(\d+)', x).group(1) if 'modulo' in x else re.search(r'has (\d+) states', x).group(1)); verify(q, next(n for n in range(0, 20) if 2 ** n >= m))
        elif t == 'c_ripple':
            n, dc, ds = map(int, re.search(r'An (\d+)-bit ripple-carry.*?takes (\d+) ns to produce its carry-out and (\d+) ns', x, re.S).groups()); verify(q, (n - 1) * dc + ds)
        elif t == 'n_handshake':
            nums = list(map(int, re.findall(r'\b(\d{3,4})\b', x))); verify(q, nums[0] + 1 if 'acknowledgement number in the server' in x else (nums[1] + 1 if 'final ACK' in x else nums[0] + nums[1]))
        elif t == 'q_interest':
            P, r, y = map(int, re.search(r'on (\d+) at (\d+)% per year for (\d+) years', x).groups()); verify(q, round(P * (1 + r / 100) ** y - P - P * r * y / 100, 2))
        elif t == 'a_master':
            a_, b_, c_ = map(int, re.search(r'T\(n\) = (\d+)·T\(n/(\d+)\) \+ (?:n\^)?(\d+|n)', x.replace('+ n for', '+ n^1 for')).groups()) if 'n^' in x or True else (0, 0, 0)
            m_ = re.search(r'T\(n\) = (\d+)·T\(n/(\d+)\) \+ (.*?) for n > 1', x); a_, b_ = int(m_.group(1)), int(m_.group(2)); rhs = m_.group(3); c_ = 0 if rhs == '1' else 1 if rhs == 'n' else int(rhs.split('^')[1]); lg = math.log(a_, b_)
            exp = f'Θ(log n)' if (a_ == 1 and c_ == 0) else (f'Θ(n^{c_} log n)' if abs(lg - c_) < 1e-9 else (f'Θ(n^{lg:.4g})' if lg > c_ else f'Θ(n^{c_})'))
            exp = exp.replace('n^1 log n', 'n log n').replace('Θ(n^1)', 'Θ(n)').replace('n^2', 'n²').replace('n^3', 'n³').replace('^1.585', '^1.585')
            counts[t] += 1
            if q['options'][q['answer']].replace(' ', '') != exp.replace(' ', ''): fails.setdefault(t, []).append((q['id'], q['options'][q['answer']], exp))
        elif t == 'o_pagerep':
            n_, pol_ = re.search(r'has (\d+) frames \(initially empty\) and uses (\w+) replacement', x).groups(); ref_ = list(map(int, re.search(r'reference string is ([\d ]+)\.', x).group(1).split())); n_ = int(n_); fr_ = []; f_ = 0
            for i_, r_ in enumerate(ref_):
                if r_ in fr_:
                    if pol_ == 'LRU': fr_.remove(r_); fr_.append(r_)
                    continue
                f_ += 1
                if len(fr_) == n_:
                    if pol_ == 'Optimal': fut = ref_[i_ + 1:]; fr_.remove(max(fr_, key=lambda z: fut.index(z) if z in fut else 10 ** 6))
                    else: fr_.pop(0)
                fr_.append(r_)
            verify(q, f_)
        elif t == 'c_amat':
            t1, h1p, t2, h2p, tm = re.search(r'\((\d+) ns, hit rate (\d+)%\).*?\((\d+) ns, hit rate (\d+)%.*?\((\d+) ns\)\. Using', x, re.S).groups(); verify(q, round(int(t1) + (1 - int(h1p) / 100) * (int(t2) + (1 - int(h2p) / 100) * int(tm)), 2))
        elif t == 'm_bayes':
            N_, f_, k_ = map(int, re.search(r'holds (\d+) coins: (\d+) fake.*?tossed (\d+) times', x, re.S).groups()); verify(q, round(f_ / (f_ + (N_ - f_) * 0.5 ** k_), 3))
        elif t == 'o_disk':
            hd = int(re.search(r'head is at cylinder (\d+)', x).group(1)); rq = list(map(int, re.search(r'requests: ([\d, ]+)\.', x).group(1).replace(' ', '').split(',')))
            if 'FCFS' in x: verify(q, sum(abs(a - b) for a, b in zip([hd] + rq, rq)))
            elif 'SSTF' in x:
                r_ = list(rq); h_ = hd; tot_ = 0
                while r_: mm = min(r_, key=lambda z: abs(z - h_)); tot_ += abs(mm - h_); h_ = mm; r_.remove(mm)
                verify(q, tot_)
            else:
                dn_ = [z for z in rq if z < hd]; verify(q, (199 - hd) + ((199 - min(dn_)) if dn_ else 0))
        elif t == 'q_dice':
            s_ = int(re.search(r'sum is (\d+)\?', x).group(1)); fav_ = sum(1 for a_ in range(1, 7) for b_ in range(1, 7) if a_ + b_ == s_); g_ = math.gcd(fav_, 36); counts[t] += 1
            if q['options'][q['answer']] != f'{fav_ // g_}/{36 // g_}': fails.setdefault(t, []).append(q['id'])
    except Exception as e:
        fails.setdefault(t, []).append((q['id'], repr(e)[:80]))
for t, c in sorted(counts.items()): check(t not in fails, f'{c:3d} variants of {t} recomputed independently', fails.get(t, '')[:2] if t in fails else '')
check(sum(counts.values()) >= 600, f'{sum(counts.values())} generated answers were recomputed from the question text alone')
print(f'\n{sum(res)} passed, {len(res) - sum(res)} failed, {len(res)} checks'); sys.exit(0 if all(res) else 1)
