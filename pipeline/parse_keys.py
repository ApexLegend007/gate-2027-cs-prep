"""Parse the official answer keys (text extracted by pypdf) for 2022-2026 into analysis/answer_keys.json
and join them with the subject/topic tags in text/questions.json (local data, not committed)."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(ROOT, 'text')
KEYS = {'2022': 'Answer_keys2022_cs_2022', '2023': 'Answer_keys2023_CS_ANS_GATE2023',
        '2024-CS1': '2024_CS1FinalAnswerKey', '2024-CS2': '2024_CS2FinalAnswerKey',
        '2025-CS1': '2025_Key_CS1_Keys', '2025-CS2': '2025_Key_CS2_Keys',
        '2026-CS1': '2026_Keys_CS1_Keys', '2026-CS2': '2026_Keys_CS2_Keys'}
ROW = re.compile(r'^\s*(\d{1,2})\s+(\d+)\s+(MCQ|MSQ|NAT)\s+(\S+)\s+(.*?)\s+(\d)\s*$')
out = {}
for paper, f in KEYS.items():
    text = open(os.path.join(T, f + '.txt'), encoding='utf-8').read()
    rows = {}
    for line in text.replace('<<<PAGE>>>', '\n').split('\n'):
        m = ROW.match(line)
        if m:
            q = int(m.group(1))
            rows[q] = {'type': m.group(3), 'section': m.group(4), 'key': m.group(5).strip(), 'marks': int(m.group(6))}
    out[paper] = rows
    print(paper, len(rows), 'rows', sum(r['marks'] for r in rows.values()), 'marks')
os.makedirs(os.path.join(ROOT, 'analysis'), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, 'analysis', 'answer_keys.json'), 'w'), indent=1)
