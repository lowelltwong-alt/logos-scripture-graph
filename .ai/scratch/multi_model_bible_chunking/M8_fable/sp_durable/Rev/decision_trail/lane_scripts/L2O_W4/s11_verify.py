import json, hashlib
O = 'C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W4/'
b = open(O + 'lens_L2O_W4.json', 'rb').read(); D = json.loads(b)
src = [json.loads(l) for l in open(O + 'work/W4_rows.copy.jsonl', encoding='utf-8')]; R = {r['decision_id']: r for r in src}
out = []; p = out.append
p('sha %s cr %d keys %s' % (hashlib.sha256(b).hexdigest(), b.count(b'\r'), list(D)))
bad = []
for f in D['findings']:
    c = f['exact_correction']; v = R[f['row_id']][f['field']]
    ok = (v.count(c['old']) == 1) if isinstance(v, str) else v == c['old']
    if not ok or c['field'] != f['field'] or c['old'] == c['new'] or not f['evidence']: bad.append(f['id'])
p('corrections bad %s; ids sequential %s' % (bad, [f['id'] for f in D['findings']] == ['L2O-W4-%03d' % (i + 1) for i in range(len(D['findings']))]))
p('summary ok %s' % (D['summary']['defects'] + D['summary']['concerns'] == len(D['findings']) == sum(D['summary']['by_tier'].values())))
p('rows order ok %s; checks per row %s' % (D['rows_reviewed'] == list(R), [len(x['checks']) for x in D['rows_checked']]))
fid = {f['id'] for f in D['findings']}
from collections import Counter
cv = Counter()
for x in D['rows_checked']:
    for l in x['layer_recheck']:
        cv[(l['verdict'], bool(l['finding_id']))] += 1
        v = R[x['row_id']][l['claim']['field']]
        assert l['claim']['text'] in (v if isinstance(v, str) else '\n'.join(v)); assert l['finding_id'] is None or l['finding_id'] in fid
        assert all(set(y) == {'row', 'field', 'tier', 'src'} for y in l['layer_rows'])
        if l['verdict'] == 'UNAVAILABLE' or (l['finding_id'] and l['verdict'] != 'CONFLICTS'): p('  %s %s %s | %s' % (x['row_id'], l['verdict'], l['finding_id'], l['claim']['text'][:90]))
p('layer verdicts %s' % dict(cv))
brief = open('C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/review/BRIEF_L2O_W4.md', encoding='utf-8').read()
p('targets in brief %s' % [t['target'] in brief for t in D['target_answers']])
it = open(O + 'work/items.jsonl', 'rb').read(); p('items %d cr %d cursor %s' % (it.count(b'\n'), it.count(b'\r'), open(O + 'work/cursor.json').read()))
for x in D['rows_checked']:
    if x['row_id'] in ('W4-002', 'W4-007', 'W4-010'):
        for c in x['checks'][:3] + x['checks'][4:5] + x['checks'][7:]: p('%s | %s | %s' % (x['row_id'], c['step'], c['result'][:700]))
print('\n'.join(out)[:7800])
