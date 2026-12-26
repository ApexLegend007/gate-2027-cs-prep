"""One-off correction of text/questions.json for GATE 2023.

In the extracted text of the 2023 paper the "Q.n" label of each CS question comes AFTER its body, so the first
parse numbered every CS question one too low and lost official Q11 (the compiler front-end/back-end question).
This script renumbers questions 11..64 -> 12..65, adds Q11, and takes marks from the official answer key.
Run once; it refuses to run twice."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
qp = os.path.join(ROOT, 'text', 'questions.json')
data = json.load(open(qp))
keys = json.load(open(os.path.join(ROOT, 'analysis', 'answer_keys.json')))['2023']
rows = data['2023']
if any(x.get('numbering_fixed') for x in rows):
    raise SystemExit('already fixed')
q11_text = open(os.path.join(ROOT, 'text', '2023_cs_2023.txt'), encoding='utf-8').read()
i = q11_text.index('Consider the following statements regarding the front-end')
q11_text = re.sub(r'\s+', ' ', q11_text[i:i + 700]).split('(D) Only S1 and S3 are TRUE.')[0] + '(D) Only S1 and S3 are TRUE.'
new = []
for x in rows:
    if x['q'] <= 10:
        new.append(x)
    elif x['q'] <= 64:
        x = dict(x); x['q'] += 1; new.append(x)
    # old q65 had no text (an artefact of the same shift) and is dropped
new.append({'q': 11, 'marks': 1, 'subj': 'Compiler', 'text': q11_text, 'topic': 'Intermediate code, optimisation, data flow'})
for x in new:
    x['marks'] = keys[str(x['q'])]['marks']; x['numbering_fixed'] = True
new.sort(key=lambda x: x['q'])
assert [x['q'] for x in new] == list(range(1, 66)), 'numbering not complete'
data['2023'] = new
json.dump(data, open(qp, 'w'), indent=1)
print('2023 fixed:', len(new), 'questions,', sum(x['marks'] for x in new), 'marks')
