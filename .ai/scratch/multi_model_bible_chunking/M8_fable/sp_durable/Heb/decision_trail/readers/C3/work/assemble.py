import json,hashlib,sys
SP="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/"
OUT="C:/Users/lowel/AppData/Local/Temp/claude/s/768519703158/scratchpad/heb_rev/lane_C3/confirm_C3.json"
ch=json.load(open(SP+'Heb/review/changes_C3.v1.json',encoding='utf8'))
ids=[r['decision_id'] for r in ch['rows_to_check']]
spans={r['decision_id']:r['span'] for r in ch['rows_to_check']}
R={}
for l in open(SP+'Heb/review/Heb_rows.v3.jsonl',encoding='utf8'):
    r=json.loads(l); R[r['decision_id']]=r
rows=[];changes=[]
for g in range(1,12):
    d=json.load(open(f'rows_G{g:02d}.json',encoding='utf8'))
    rows+=d['rows']; changes+=d['changes']
errs=[]
if [r['decision_id'] for r in rows]!=ids: errs.append('row order/ids mismatch')
if len(changes)!=41: errs.append('changes count %d'%len(changes))
if [c['change'] for c in changes]!=list(range(1,42)): errs.append('change numbering')
for c,cc in zip(changes,ch['changes']):
    if c['decision_id']!=cc['decision_id']: errs.append('change id mismatch %s'%c['change'])
def span_norm(s): return s
for r in rows:
    if r['span']!=spans[r['decision_id']]: errs.append('span '+r['decision_id'])
    for f in r['faults']:
        v=R[r['decision_id']].get(f['field'])
        if v is None: errs.append('no field '+f['field']); continue
        v=' '.join(v) if isinstance(v,list) else str(v)
        if f['text'] not in ' '.join(v.split()): errs.append('fault text not in field %s %s'%(r['decision_id'],f['field']))
        if f['kind'] not in ('false','label','wording'): errs.append('kind')
    exp='fault' if r['faults'] else 'true'
    if r['verdict']!=exp: errs.append('verdict %s %s'%(r['decision_id'],r['verdict']))
    for k in ['claims_checked','edge_from_text','edges','edge_mind_changed','proposed','note']:
        if k not in r: errs.append('missing '+k+' '+r['decision_id'])
    assert r['edge_from_text']['opening']['verdict'] in ('right','close','wrong')
wrong=[c['change'] for c in changes if c['verdict']=='wrong']
fault=[r['decision_id'] for r in rows if r['faults']]
ew=[r['decision_id'] for r in rows if r['edges']=='wrong']
ec=[(r['decision_id'],s) for r in rows for s in ('opening','closing') if r['edge_from_text'][s]['verdict']=='close']
doc={"schema":"m8_heb_confirm.v2","book":"Heb","lane":"C3","reviewer_model":"claude-sonnet-5-5",
"rows_sha256":"0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8",
"verdict":"pass" if not wrong and not fault and not ew else "fail",
"checked_decision_ids":ids,"changes":changes,"rows":rows,"open_end_rulings":[],"not_read":[],
"note":"All 11 text packets and all 11 row packets were read whole with the Read tool, text before rows, edges saved before the rows were opened. Word, count, parse, Strong's, Abbott-Smith, pilcrow, WEB paragraph and SBLGNT-sign claims were checked by script against the lexical layer and pmarks. OT source texts are UNAVAILABLE and not checked. Changes 7 and 39 are wrong. No edge is wrong; 'close' edges are listed in each row's edge_from_text."}
# change 1 was corrected to right
if errs: print('ERRORS',errs); sys.exit(1)
s=json.dumps(doc,ensure_ascii=False,indent=1)+"\n"
open(OUT,'w',encoding='utf8',newline='\n').write(s)
b=open(OUT,'rb').read()
print('sha',hashlib.sha256(b).hexdigest(),'crlf',b.count(b'\r'))
print('changes',len(changes),'wrong',wrong,'rows',len(rows),'faults',fault,'edges_wrong',ew)
print('close',ec)
print('verdict',doc['verdict'])
