"""Fact-check the site against the official GATE documents.

Downloads (once, to ~/.cache/gate27-tests) and reads with pypdf:
  - the GATE 2027 information brochure
  - the official CS and GA syllabus PDFs for 2027 and 2026
Then asserts that every key fact written on the site has evidence in those documents, and that the claims
"section X is unchanged / changed in 2027" are true by comparing the two syllabus PDFs.

Usage: python3 tests/test_facts.py        (needs: pip install pypdf)
"""
import os
import re
import sys
import urllib.request

from pypdf import PdfReader

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
CACHE = os.path.join(os.path.expanduser('~'), '.cache', 'gate27-tests')
DOCS = {
    'ib': 'https://gate2027ib.iitm.ac.in/GATE2027-IB.pdf',
    'cs27': 'https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/CS_GATE2027_Syllabus.pdf',
    'ga27': 'https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/GA_GATE2027_Syllabus.pdf',
    'cs26': 'https://gate2026.iitg.ac.in/doc/GATE2026_Syllabus/CS_2026_Syllabus.pdf',
    'ga26': 'https://gate2026.iitg.ac.in/doc/GATE2026_Syllabus/GA_2026_Syllabus.pdf',
}
results = []


def check(ok, name, detail=''):
    results.append(bool(ok))
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '  -> ' + detail))


def norm(s):
    s = s.replace('\u2010', '-').replace('\u2011', '-').replace('\u2013', '-').replace('\u2014', '-').replace('\u2212', '-')
    s = s.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"').replace('\ufb01', 'fi').replace('\ufb02', 'fl')
    s = re.sub(r'\s+', ' ', s).strip().lower()
    return re.sub(r'\s*([,;:.()])\s*', r'\1', s)


def fetch(name):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, name + '.pdf')
    if not os.path.exists(path):
        req = urllib.request.Request(DOCS[name], headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, 'wb') as f:
            f.write(r.read())
    txt = '\n'.join((p.extract_text() or '') for p in PdfReader(path).pages)
    return txt


def page_text(rel):
    t = open(os.path.join(SITE, rel), encoding='utf-8').read()
    t = re.sub(r'(?s)<(script|style).*?</\1>', '', t)
    import html
    return html.unescape(re.sub(r'<[^>]+>', ' ', t))


def sections(text):
    """Split a CS syllabus text into {section number: body}."""
    text = re.sub(r'GATE 20\d\d\s+IIT [A-Za-z]+\s*\|\s*Organizing Institute', ' ', text)
    parts = re.split(r'Section (\d+):\s*', text)
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}


def main():
    ib = norm(fetch('ib'))
    # (description, page, phrase that must appear on the page, regex evidence that must appear in the brochure)
    facts = [
        ('exam dates', 'exam/overview.html', '6, 7, 13, 14, 20 and 21 february 2027', 'february 6, 7, 13, 14, 20 & 21, 2027'),
        ('forenoon session', 'exam/overview.html', '9:30 am to 12:30 pm', 'forenoon: 9:30 am to 12:30 pm'),
        ('afternoon session', 'exam/overview.html', '2:30 pm to 5:30 pm', 'afternoon: 2:30 pm to 5:30 pm'),
        ('results date', 'exam/faq.html', '19 march 2027', 'march 19, 2027'),
        ('exam cities date', 'exam/overview.html', '4 january 2027', 'january 04, 2027'),
        ('65 questions', 'exam/overview.html', '10 general aptitude + 55 subject', '10 (general aptitude) + 55 (subject) = 65 questions'),
        ('CS marks 15/13/72', 'exam/overview.html', 'subject questions (the rest of the cs syllabus) 72', 'general aptitude: 15 marks engineering mathematics$: 13 marks subject questions: 72 marks'),
        ('GA 5x1 and 5x2', 'exam/overview.html', '5 one-mark and 5 two-mark', '5 questions carrying 1 mark each and 5 questions carrying 2 marks each'),
        ('negative marking 1/3', 'exam/overview.html', '1/3 mark', 'for a 1-mark mcq, 1/3 will be deducted'),
        ('negative marking 2/3', 'exam/overview.html', '2/3 mark', 'for a 2-mark mcq, 2/3 will be deducted'),
        ('no partial marking', 'exam/overview.html', 'no partial marks', 'there is no partial marking for any question'),
        ('duration 3 hours', 'exam/overview.html', '3 hours', 'duration 3 hours'),
        ('PwD compensatory time', 'exam/overview.html', '20 minutes per hour', 'compensatory time of 20 minutes per hour'),
        ('NAT numeric keypad', 'exam/overview.html', 'virtual numeric keypad', 'virtual numeric keypad'),
        ('no age limit', 'exam/overview.html', 'no age limit', 'there is no age limit'),
        ('no international centres', 'exam/overview.html', 'no international centres', 'there are no international centres'),
        ('CS secondary papers', 'exam/overview.html', 'da, ec, ge, ma, ph, ra, st and me', 'cs da, ec, ge, ma, ph, ra, st, me'),
        ('seat 40 min', 'exam/exam-day.html', '40 minutes', '40 minutes before the scheduled start'),
        ('login 20 min', 'exam/exam-day.html', '20 minutes', '20 minutes before the start of examination'),
        ('no login after 15 min', 'exam/exam-day.html', '15 minutes', 'not be permitted to login after 15 minutes'),
        ('virtual calculator', 'exam/exam-day.html', 'virtual scientific calculator', 'virtual scientific calculator'),
        ('3-year ban', 'exam/exam-day.html', '3 years', 'ban the candidate from appearing in gate for the next 3 years'),
        ('A4 admit card', 'exam/exam-day.html', 'a4', 'printed copy (preferably in color) of the admit card on a4 paper'),
        ('photo IDs', 'exam/exam-day.html', 'passport', 'aadhaar-uid, aadhaar virtual id, passport, pan card, voter id card, driving license'),
        ('score anchor Sq', 'exam/scoring.html', 'sq = 350', '= 350 is the score assigned'),
        ('score anchor St', 'exam/scoring.html', 'st = 900', '= 900 is the score assigned'),
        ('qualifying formula', 'exam/scoring.html', 'max(25, min(40', 'max(25, min(40'),
        ('OBC/EWS 9/10', 'exam/scoring.html', '9/10', '(9/10)'),
        ('SC/ST/PwD 2/3', 'exam/scoring.html', '2/3 of the general', '(2/3)'),
        ('scorecard fee', 'exam/scoring.html', '₹500', '₹ 500'),
        ('scorecard stop date', 'exam/scoring.html', '1 january 2028', 'from january 1, 2028 onward'),
        ('scorecard validity', 'exam/scoring.html', 'three years', 'valid for three years'),
        ('top 0.1% or top 10', 'exam/scoring.html', 'top 0.1% or top 10', 'top 0.1% or top 10'),
        ('MoE 70% weightage', 'exam/after-gate.html', '70%', 'minimum of 70% weightage'),
        ('registration closed', 'more/sources.html', '16 october 2026', 'october 16 2026'),
    ]
    for desc, rel, phrase, evid in facts:
        pt = norm(page_text(rel))
        check(norm(phrase) in pt, f'site states: {desc}  [{rel}]', f'"{phrase}" not found on page')
        check(norm(evid) in ib, f'brochure confirms: {desc}', f'{evid!r} not in brochure')

    # syllabus: official text on each subject page must match the official 2027 PDF, and unchanged claims must be true
    s27, s26 = sections(fetch('cs27')), sections(fetch('cs26'))
    names = {1: 'maths', 2: 'digital-logic', 3: 'coa', 4: 'pds', 5: 'algorithms', 6: 'toc', 7: 'compiler', 8: 'os', 9: 'databases', 10: 'networks'}
    check(sorted(s27) == list(range(1, 11)) and sorted(s26) == list(range(1, 11)), 'both official CS syllabi have sections 1-10')
    changed = {2: 'reword', 3: 'changed', 10: 'changed'}
    for n, slug in names.items():
        body27 = norm(s27[n]); body26 = norm(s26[n])
        page = norm(page_text(f'syllabus/{slug}.html'))
        official = s27[n].split('\n', 1)[1] if '\n' in s27[n] else s27[n]          # drop the section title line
        sentences = [x for x in re.split(r'(?<=\.)\s', re.sub(r'\s+', ' ', official).strip()) if len(x) > 25]
        missing = [x for x in sentences if norm(x).rstrip('.') not in page]
        check(not missing, f'syllabus/{slug}.html reproduces the official 2027 text', f'missing: {[m[:60] for m in missing][:3]}')
        same = body27 == body26
        if n in changed:
            check(not same, f'official 2027 text of section {n} ({slug}) differs from 2026 (site says: {changed[n]})')
        else:
            check(same, f'official 2027 text of section {n} ({slug}) is identical to 2026 (site says: unchanged)', 'texts differ')
    ga27, ga26 = norm(fetch('ga27')), norm(fetch('ga26'))
    strip = lambda t: re.sub(r'(gate 20\d\d[^.]*?organizing institute|section \d+:|ga general aptitude|general aptitude)', '', t)
    check(re.sub(r'\W+', '', strip(ga27)) == re.sub(r'\W+', '', strip(ga26)), 'General Aptitude syllabus is unchanged 2026 -> 2027 (as the site says)')

    # networks: the specific removed items must really be absent from 2027 and present in 2026
    cn27, cn26 = norm(s27[10]), norm(s26[10])
    for term in ('arp', 'dhcp', 'icmp', 'udp', 'smtp', 'ftp'):
        check(re.search(r'\b' + term + r'\b', cn26) and not re.search(r'\b' + term + r'\b', cn27), f'networks: {term.upper()} is in the 2026 syllabus and absent from 2027')
    for term in ('cidr', 'network address translation', 'distance vector', 'link state', 'dns', 'http', 'socket'):
        check(term in cn27, f'networks: "{term}" is still in the 2027 syllabus')
    coa27 = norm(s27[3])
    for term in ('hardwired', 'microprogrammed', 'cache memory mapping', 'memory interfacing'):
        check(term in coa27, f'coa: "{term}" is in the 2027 syllabus')
    check('secondary storage' in norm(s26[3]) and 'secondary storage' not in coa27, 'coa: "secondary storage" removed in 2027')
    check('karnaugh' in norm(s27[2]) and 'tabular method' in norm(s27[2]), 'digital logic: K-map and tabular method named in 2027')

    print(f'\n{sum(results)} passed, {len(results) - sum(results)} failed, {len(results)} checks')
    sys.exit(0 if all(results) else 1)


if __name__ == '__main__':
    main()
