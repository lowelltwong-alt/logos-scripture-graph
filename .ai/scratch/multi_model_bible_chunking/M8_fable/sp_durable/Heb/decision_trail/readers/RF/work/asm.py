import json, sys, io, hashlib, re, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', newline='\n')
SP = r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb'
OUT = r'C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_RF'
RS = 'd4022e5dbe1fb24764883a5b63ba37a2356222e17dd96d76e5cec20a24380cea'
rows = [json.loads(l) for l in open(SP + r'\review\Heb_rows.v1.jsonl', encoding='utf-8') if l.strip()]
ids = [r['decision_id'] for r in rows]; span = {r['decision_id']: r['span'] for r in rows}
verses = set(l.split('\t')[0] for l in open(SP + r'\Heb_rp.txt', encoding='utf-8') if l.strip())
ent = {}
for fn in sorted(f for f in ['res_%02d.jsonl' % i for i in range(1, 14)] if os.path.exists(f)):
    for l in open(fn, encoding='utf-8'):
        if l.strip():
            e = json.loads(l); assert e['decision_id'] not in ent, e['decision_id']; ent[e['decision_id']] = e
out = []; errs = []
for d in ids:
    if d not in ent: continue
    e = ent[d]; e['span'] = span[d]
    for k in ('verdict', 'my_reading_first', 'boundary', 'closeness', 'proposed', 'strongest_rival', 'claims_checked', 'claims_wrong', 'note'):
        if k not in e: errs.append((d, 'missing ' + k))
    if e['verdict'] not in ('keep', 'change'): errs.append((d, 'verdict'))
    if e['boundary'] not in ('right', 'wrong'): errs.append((d, 'boundary'))
    if e['closeness'] not in ('clear', 'close', 'very close'): errs.append((d, 'closeness'))
    if e['verdict'] == 'change' and not e['note'].strip(): errs.append((d, 'no note'))
    if e['verdict'] == 'keep' and e['claims_wrong']: errs.append((d, 'keep with claims_wrong'))
    if e['verdict'] == 'change' and e['boundary'] == 'right' and e['proposed'] != [span[d]]: errs.append((d, 'proposed should be own span'))
    if e['boundary'] == 'wrong' and e['verdict'] != 'change': errs.append((d, 'wrong but keep'))
    for p in e['proposed']:
        m = re.fullmatch(r'(Heb\.\d+\.\d+)-(Heb\.\d+\.\d+)', p)
        if not m or m.group(1) not in verses or m.group(2) not in verses: errs.append((d, 'bad span ' + p))
    out.append({k: e[k] for k in ('decision_id', 'span', 'verdict', 'my_reading_first', 'boundary', 'closeness', 'proposed', 'strongest_rival', 'claims_checked', 'claims_wrong', 'note')})
extra = json.load(open('extra.json', encoding='utf-8')) if os.path.exists('extra.json') else {'open_end_rulings': [], 'end_review': [], 'book_level': []}
doc = {'schema': 'm8_heb_full_read.v1', 'book': 'Heb', 'lane': 'RF', 'reviewer_model': 'claude-fable-5-2', 'rows_sha256': RS, 'rows': out,
       'open_end_rulings': extra['open_end_rulings'], 'end_review': extra['end_review'], 'book_level': extra['book_level']}
b = (json.dumps(doc, ensure_ascii=False, indent=1) + '\n').encode('utf-8')
open(OUT + r'\review_RF.json', 'wb').write(b)
nxt = next((d for d in ids if d not in ent), None)
st = {'schema': 'm8_review_delta.v1', 'reviewer_id': 'RF', 'execution_id': 'heb_review_RF#e1', 'input_identities': {'Heb_rows.v1.jsonl': RS, 'BRIEF_RF.md': '7038d9f2829ab28c8bed0a5898ec2c40a98e8e74f67848804353b66be32e3345'},
      'completed_units': [o['decision_id'] for o in out], 'next_cursor': nxt, 'status': 'partial' if nxt else 'ready_for_final_check', 'accepted': False,
      'deliverable_sha256_at_save': hashlib.sha256(b).hexdigest(), 'note': 'full findings for completed units are in work/res_NN.jsonl and review_RF.json'}
open('cursor_%02d.json' % (len(out)), 'w', encoding='utf-8', newline='\n').write(json.dumps(st, ensure_ascii=False, indent=1) + '\n')
print('rows', len(out), 'keep', sum(o['verdict'] == 'keep' for o in out), 'change', sum(o['verdict'] == 'change' for o in out), 'next', nxt, 'errs', errs, hashlib.sha256(b).hexdigest())
