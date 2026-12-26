"""Builds site/data/bank.json: many randomized variants of every original question template.
Run:  python3 pipeline/gen/build_bank.py     (deterministic: seeds are fixed, so the output only changes when a template changes)"""
import json, os, random, sys, importlib, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import REGISTRY
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for m in ('t_math_dl_coa', 't_pds_algo_toc_comp', 't_os_db_cn_apt', 't_extra', 't_figs', 't_more'):
    if os.path.exists(os.path.join(os.path.dirname(__file__), m + '.py')): importlib.import_module(m)
import enrich  # noqa: F401  (registers the worked-solution writers)
from tips import TIPS, LABELS
import re as _re
SRC = os.path.join(ROOT, 'site_src')
def _slugid(h): return _re.sub(r'[^a-z0-9]+', '-', h.lower()).strip('-')
BEG = {}
for _l in open(os.path.join(ROOT, 'pipeline', 'beginner.txt'), encoding='utf-8').read().strip().split('\n'):
    _p = _l.split('|'); BEG[(_p[0], _p[1])] = (_p[2], _p[5])
NOTE = {}   # (subject, topic tag) -> (slug, heading)
for _f in sorted(os.listdir(os.path.join(SRC, 'notes'))):
    _slug = _f[:-3]; _h = ''
    for _ln in open(os.path.join(SRC, 'notes', _f), encoding='utf-8'):
        _m = _re.match(r'^## (.+)$', _ln)
        if _m: _h = _m.group(1); NOTE.setdefault(('Aptitude' if _slug == 'aptitude' else None, _h), (_slug, _h)); NOTE.setdefault((None, _h), (_slug, _h))
        _m = _re.search(r'\{\{stat ([^|}]+)\|([^}]+)\}\}', _ln)
        if _m: NOTE.setdefault((_m.group(1).strip(), _m.group(2).strip()), (_slug, _h))
def _noteinfo(subj, topic):
    k = NOTE.get((subj, topic)) or NOTE.get(('Aptitude', topic)) or NOTE.get((None, topic))
    if not k: return None
    slug, h = k; w = BEG.get((slug, h), ('', ''))
    return {'note': f'notes/{slug}.html#{_slugid(h)}-start', 'ntitle': h, 'what': w[0], 'first': w[1]}
from tips import TIER3
def _tier(q, name=''):
    if q['level'] == 'A' or name in TIER3: return 3
    if q.get('svg') or '```' in q['text'] or q['kind'] == 'MSQ': return 2
    return 1
PER = {True: 22, False: 24}   # variants with a figure / without

def main():
    bank = []; problems = []
    for name, subj, topic, level, fn in REGISTRY:
        seen = set(); n = 0; tries = 0
        want = None
        while tries < 400:
            tries += 1
            rng = random.Random(f'{name}-{tries}')
            try: q = fn(rng)
            except AssertionError as e: problems.append((name, 'assert', str(e)[:100])); continue
            except Exception as e: problems.append((name, type(e).__name__, str(e)[:100])); break
            want = PER[bool(q.get('svg'))]
            key = q['text'] + '|' + str(q.get('options')) + (q.get('svg') or '')
            if key in seen: continue
            seen.add(key); n += 1
            tip, mistake = TIPS.get(name, ('', ''))
            q.pop('_done', None); q['tpl'] = name; q.update(id=f'{name}-{tries}', subj=subj, topic=topic, level=level, tip=tip, mistake=mistake); q['tier'] = _tier(q, name); ni = _noteinfo(subj, topic)
            if ni: q.update(ni)
            q.setdefault('tol', 0); bank.append(q)
            if n >= want: break
        if n < 4: problems.append((name, 'few variants', n))
    out = os.path.join(ROOT, 'site', 'data', 'bank.json')
    json.dump(bank, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    # one question per day until the exam, rotating through the subjects (small file for the home page)
    import itertools as _it
    order = ['Maths', 'PDS', 'COA', 'Algorithms', 'OS', 'DBMS', 'CN', 'TOC', 'Digital Logic', 'Compiler', 'Aptitude']; rngd = random.Random('daily'); daily = []
    for day in range(60):
        subj = order[day % len(order)]; pool = [q for q in bank if q['subj'] == subj and q['tier'] <= 2 and len(q.get('svg') or '') < 4000]; daily.append(pool[rngd.randrange(len(pool))])
    json.dump(daily, open(os.path.join(ROOT, 'site', 'data', 'daily.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    miss = [n for n, *_ in REGISTRY if n not in LABELS]
    if miss: problems.append(('missing label', miss))
    types = {}
    for q in bank:
        t = types.setdefault(q['tpl'], {'label': LABELS.get(q['tpl'], q['tpl']), 'subj': q['subj'], 'topic': q['topic'], 'n': 0, 'tiers': set(), 'note': q.get('note', ''), 'ntitle': q.get('ntitle', '')}); t['n'] += 1; t['tiers'].add(q['tier'])
    for t in types.values(): t['tiers'] = sorted(t['tiers'])
    json.dump(types, open(os.path.join(ROOT, 'site', 'data', 'types.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    kinds = {}; subs = {}
    for q in bank: kinds[q['kind']] = kinds.get(q['kind'], 0) + 1; subs[q['subj']] = subs.get(q['subj'], 0) + 1
    print(f'{len(bank)} questions from {len(REGISTRY)} templates;', kinds, subs, f'{os.path.getsize(out)//1024} KB')
    for p in problems: print('PROBLEM', p)
    return 1 if problems else 0

if __name__ == '__main__': sys.exit(main())
