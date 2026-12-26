"""Recompute every numerical practice problem independently and check the site's stated answer.

For each problem in pipeline/numericals.py:
  * verify() recomputes the answer from scratch (Python, SQLite, or a C program compiled and run) and must equal the stored answer
  * the written solution must state that answer
Usage: python3 tests/test_numericals.py     (needs numpy and a C compiler)"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'pipeline'))
import numericals  # noqa: E402

fmt = lambda a: str(int(a)) if isinstance(a, float) and a == int(a) else str(a)
results = []


def check(ok, name, detail=''):
    results.append(bool(ok))
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  -> ' + detail))


ids = [p['id'] for p in numericals.PROBLEMS]
check(len(ids) == len(set(ids)), 'problem ids are unique')
check(len(ids) >= 40, f'at least 40 problems ({len(ids)})')
for p in numericals.PROBLEMS:
    try:
        v = p['verify']()
    except Exception as e:  # noqa: BLE001
        v = f'ERROR {e}'
    same = (v == p['answer']) or (isinstance(v, float) and isinstance(p['answer'], (int, float)) and abs(v - p['answer']) < 1e-9)
    check(same, f"{p['id']} answer {p['answer']} equals independent recomputation", f'got {v}')
    check(fmt(p['answer']) in p['solution'].replace('−', '-').replace(',', ''), f"{p['id']} solution states the answer", p['solution'][-120:])
print(f'\n{sum(results)} passed, {len(results) - sum(results)} failed, {len(results)} checks')
sys.exit(0 if all(results) else 1)
