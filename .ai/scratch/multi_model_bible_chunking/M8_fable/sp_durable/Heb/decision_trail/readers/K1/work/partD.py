import json,re,collections
L=lambda p:json.load(open(p,encoding='utf-8'))
RF=L('decision_trail/readers/RF/review_RF.json');RS=L('decision_trail/readers/RS/review_RS.json')
C1=L('decision_trail/readers/C1/confirm_C1.json');C2=L('decision_trail/readers/C2/confirm_C2.json')
RQ=L('decision_trail/request_origin.v2.json');D=L('decision_trail/disputes.draft.json')
rows=[json.loads(l) for l in open('review/Heb_rows.v3.jsonl',encoding='utf-8')]
listed=[e['decision_id'] for e in D['entries']]
print('rowkeys',list(rows[0])[:25])
conf=collections.Counter(r.get('confidence') for r in rows);print(conf)
ids=[r['decision_id'] for r in rows]
spans={r['decision_id']:r.get('span') or r.get('spans') for r in rows}
sp=lambda s:re.findall(r'Heb\.\d+\.\d+-Heb\.\d+\.\d+|Heb\.\d+\.\d+',s)
why={}
def add(i,w):why.setdefault(i,[]).append(w)
for r in rows:
    if r.get('confidence') not in('high',): add(r['decision_id'],'conf=%s'%r.get('confidence'))
for n,R in(('RF',RF),('RS',RS)):
    for x in R['rows']:
        i=x['decision_id']
        if x['verdict']!='keep': add(i,n+' verdict '+x['verdict'])
        if x.get('claims_wrong'): add(i,n+' claims_wrong')
        if x['closeness']=='very close': add(i,n+' very close')
        f=sp(x['my_reading_first'])
        sps=[spans[i]] if isinstance(spans[i],str) else spans[i]
        if sorted(f)!=sorted(sps) and not (len(f)==1 and f[0] in sps): add(i,n+' first reading differs: '+x['my_reading_first'][:90])
        if x['proposed'] and sorted(x['proposed'])!=sorted(sps): add(i,n+' proposed '+str(x['proposed']))
for n,C in(('C1',C1),('C2',C2)):
    for x in C['rows']:
        i=x['decision_id']
        if x['verdict']!='true': add(i,n+' row verdict '+x['verdict']+' '+str(x['faults'])[:100])
        if x.get('edges') not in('right',None): add(i,n+' edges '+x['edges'])
    for x in C['left_behind']: add(x['decision_id'],n+' left_behind '+x['field'])
    for x in C['changes']:
        if x['verdict']!='right': add(x['decision_id'],n+' change verdict '+x['verdict'])
for c in RQ['changes']:
    if c['asked_by'] in('RF','RS','RC'): add(c['decision_id'],'request by '+c['asked_by'])
for k in(RF,RS):
    pass
out={i:why.get(i,[]) for i in ids}
for i in ids:
    mark='L' if i in listed else '-'
    if why.get(i) and mark=='-': print('UNLISTED',i,spans[i],why[i])
print('listed',len(listed),'with-why',sum(1 for i in listed if why.get(i)))
print('listed w/o why',[i for i in listed if not why.get(i)])
json.dump(why,open('../../../../../../../../Users/lowel/AppData/Local/Temp/claude/s/768519703158/scratchpad/heb_rev/lane_K1/work/whyD.json','w'),ensure_ascii=False,indent=0)
