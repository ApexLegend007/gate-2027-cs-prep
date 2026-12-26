"""Check that every question cited on the 'repeated questions' page really is what the page says it is.

For each (paper, question number, phrase) the official question paper (2022-2026, downloaded from the GATE 2027
download page) is opened, the text printed next to the label "Q.n" is read, and the phrase must occur there.
This guards against numbering slips (the 2023 paper prints its labels after the question text, which once caused
an off-by-one error in my own data).

Usage: python3 tests/test_references.py      (needs: pip install pymupdf)
"""
import os
import re
import sys
import urllib.request

import fitz  # PyMuPDF

CACHE = os.path.join(os.path.expanduser('~'), '.cache', 'gate27-tests', 'papers')
B = 'https://gate2027.iitm.ac.in/static/doc/download/'
URL = {'2022': '2022/cs_2022.pdf', '2023': '2023/cs_2023.pdf', '2024-CS1': '2024/CS124S5.pdf', '2024-CS2': '2024/CS224S6.pdf',
       '2025-CS1': '2025/CS12025.pdf', '2025-CS2': '2025/CS22025.pdf', '2026-CS1': '2026/QPs/CS1.pdf', '2026-CS2': '2026/QPs/CS2.pdf'}
# (paper, question, words that must all appear in that question's opening text; case-insensitive)
CLAIMS = [
    ('2022', 12, 'regular expressions', 'finite automaton'), ('2022', 21, 'printed'), ('2022', 24, 'WB', 'WT'), ('2022', 28, 'binary search tree'),
    ('2022', 33, 'hit rate'), ('2022', 38, 'TLB'), ('2022', 43, 'printed'), ('2022', 44, 'char'), ('2022', 47, 'languages'), ('2022', 48, 'languages'),
    ('2022', 54, 'direct mapped', 'P, Q, R'), ('2022', 55, 'routing table'), ('2022', 64, 'demand paging'),
    ('2023', 12, 'max-heap'), ('2023', 17, 'Stop-and-Wait'), ('2023', 19, 'lexical token'), ('2023', 24, 'intersection of two regular'),
    ('2023', 33, '3-stage'), ('2023', 35, 'integer value printed'), ('2023', 36, 'f1'), ('2023', 37, 'control'), ('2023', 40, 'pushdown'),
    ('2023', 46, 'priority queue'), ('2023', 57, 'two-dimensional array'), ('2023', 63, 'language L'), ('2023', 64, '8-way'), ('2023', 65, 'forwarding table'),
    ('2024-CS1', 23, 'regular'), ('2024-CS1', 31, 'address translation'), ('2024-CS1', 38, 'FIRST', 'FOLLOW'), ('2024-CS1', 41, 'heapified'),
    ('2024-CS1', 43, 'min-heap'), ('2024-CS1', 50, 'DFA'), ('2024-CS1', 51, 'chromatic'), ('2024-CS1', 53, 'WBC'), ('2024-CS1', 56, 'CPI'),
    ('2024-CS1', 58, 'forwarding table'), ('2024-CS1', 59, 'Chomsky'), ('2024-CS1', 61, 'regular expressions'), ('2024-CS1', 65, 'IP datagram'),
    ('2024-CS2', 11, 'DMA'), ('2024-CS2', 14, 'single-precision'), ('2024-CS2', 22, 'regular expression'), ('2024-CS2', 28, 'fragmentation'),
    ('2024-CS2', 32, 'IP header'), ('2024-CS2', 38, 'CIDR'), ('2024-CS2', 41, 'NFA'), ('2024-CS2', 50, '4-variable'), ('2024-CS2', 52, 'context-free'),
    ('2024-CS2', 58, 'non-pipelined'), ('2024-CS2', 59, 'minimum-weight spanning'), ('2024-CS2', 60, 'chromatic'),
    ('2025-CS1', 36, 'cache'), ('2025-CS1', 40, 'routing table'), ('2025-CS1', 41, 'eigenvalues'), ('2025-CS1', 44, 'languages'),
    ('2025-CS1', 45, 'languages'), ('2025-CS1', 50, 'deterministic finite'), ('2025-CS1', 53, 'two-level'), ('2025-CS1', 57, 'IPv4'),
    ('2025-CS2', 23, 'Ethernet'), ('2025-CS2', 24, 'deterministic pushdown'), ('2025-CS2', 36, 'Stop-and-Wait'), ('2025-CS2', 39, 'direct-mapped'),
    ('2025-CS2', 47, 'demand paging'), ('2025-CS2', 55, 'two levels of cache'),
    ('2026-CS1', 10, 'dice'), ('2026-CS1', 23, 'minheap'), ('2026-CS1', 25, 'grammar'), ('2026-CS1', 38, 'physical address space'),
    ('2026-CS1', 40, 'binary search tree'), ('2026-CS1', 42, 'control flow graph'), ('2026-CS1', 48, 'minterm'), ('2026-CS1', 51, 'languages'),
    ('2026-CS1', 56, 'ISP'), ('2026-CS1', 62, 'preorder'),
    ('2024-CS1', 54, 'hard disk'), ('2024-CS2', 23, 'MAC'), ('2025-CS1', 16, 'OSI'), ('2025-CS2', 16, 'ARP'), ('2025-CS2', 18, 'ICMP'), ('2026-CS2', 22, 'DHCP'),
    ('2026-CS2', 10, 'dice'), ('2026-CS2', 29, 'ambiguous'), ('2026-CS2', 33, 'subnet mask'), ('2026-CS2', 40, 'Boolean'),
    ('2026-CS2', 45, 'control flow graph'), ('2026-CS2', 47, 'finite automata'), ('2026-CS2', 52, 'direct mapped'), ('2026-CS2', 57, 'non-pipelined'),
]


def paper(name):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, name + '.pdf')
    if not os.path.exists(path):
        req = urllib.request.Request(B + URL[name], headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, 'wb') as f:
            f.write(r.read())
    return fitz.open(path)


def openings(doc):
    """{question number: text printed next to / after its label}, read by page geometry."""
    out = {}
    for page in doc:
        blocks = [b for b in page.get_text('blocks') if b[6] == 0]
        labels = []
        for b in blocks:
            m = re.match(r'\s*Q\.(\d+)\b(?!\s*[–-]\s*Q)(.*)', b[4], re.S)
            if m:
                labels.append((b, int(m.group(1)), m.group(2)))
        labels.sort(key=lambda t: t[0][1])
        for i, (b, n, rest) in enumerate(labels):
            nxt = labels[i + 1][0][1] if i + 1 < len(labels) else page.rect.height
            same_row = [bb for bb in blocks if bb is not b and bb[0] >= b[2] - 2 and bb[1] < b[3] and bb[3] > b[1]]       # text beside the label
            below = [bb for bb in blocks if bb is not b and not re.match(r'\s*Q\.\d+', bb[4]) and bb[1] >= b[3] - 1 and bb[1] < nxt - 1 and bb[0] >= b[0] - 2]
            rows = sorted({id(x): x for x in same_row + below}.values(), key=lambda x: (x[1], x[0]))
            body = rest + ' ' + ' '.join(x[4] for x in rows if not re.match(r'\s*Q\.\d+', x[4]))
            out.setdefault(n, re.sub(r'\s+', ' ', body)[:900])
    return out


def main():
    ok_all = []
    cache = {}
    for claim in CLAIMS:
        name, q, *phrases = claim
        if name not in cache:
            cache[name] = openings(paper(name))
        text = cache[name].get(q, '')
        ok = bool(text) and all(p.lower() in text.lower() for p in phrases)
        ok_all.append(ok)
        print(('PASS ' if ok else 'FAIL ') + f'{name} Q{q} contains {phrases}' + ('' if ok else f'  -> found: {text[:110]!r}'))
    print(f'\n{sum(ok_all)} passed, {len(ok_all) - sum(ok_all)} failed, {len(ok_all)} citations checked')
    sys.exit(0 if all(ok_all) else 1)


if __name__ == '__main__':
    main()
