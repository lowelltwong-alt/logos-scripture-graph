import json, hashlib, sys
p = r'C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_RF\review_RF.json'
b = open(p, 'rb').read()
d = json.loads(b.decode('utf-8'))
rows = [json.loads(l) for l in open(sys.argv[1], encoding='utf-8')]
ids = [r['decision_id'] for r in rows]; spans = {r['decision_id']: r['span'] for r in rows}
out = d['rows']; errs = []
if [r['decision_id'] for r in out] != ids: errs.append('id order/coverage')
import re
VC = {}
for l in open(sys.argv[2], encoding='utf-8'):
    k = l.split('\t')[0]; m = re.match(r'Heb\.(\d+)\.(\d+)$', k)
    if m: VC[k] = 1
for r in out:
    if r['verdict'] == 'change' and not r.get('note'): errs.append('no note ' + r['decision_id'])
    if r['verdict'] == 'change' and not r.get('claims_wrong') and r['proposed'] == [spans[r['decision_id']]]: errs.append('change w/o fault ' + r['decision_id'])
    for s in r['proposed']:
        a, _, z = s.partition('-')
        if a not in VC or z not in VC: errs.append('bad span ' + s)
    if r['verdict'] == 'keep' and r['proposed'] != [spans[r['decision_id']]]: errs.append('keep span differs ' + r['decision_id'])
    if r['span'] != spans[r['decision_id']]: errs.append('span mismatch ' + r['decision_id'])
print('keys', sorted(d.keys()))
print('schema', d.get('schema'), d.get('book'), d.get('lane'), d.get('reviewer_model'), d.get('rows_sha256'))
print('rows', len(out), 'keep', sum(r['verdict'] == 'keep' for r in out), 'change', sum(r['verdict'] == 'change' for r in out))
print('boundary wrong', [r['decision_id'] for r in out if r['boundary'] != 'right'])
print('very close', [r['decision_id'] for r in out if r['closeness'] == 'very close'])
print('end_review', len(d['end_review']), 'book_level', len(d['book_level']), 'open_end', len(d['open_end_rulings']))
print('CR', b.count(b'\r'), 'errs', errs)
print('sha256', hashlib.sha256(b).hexdigest())
print('rows_sha', hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest())
