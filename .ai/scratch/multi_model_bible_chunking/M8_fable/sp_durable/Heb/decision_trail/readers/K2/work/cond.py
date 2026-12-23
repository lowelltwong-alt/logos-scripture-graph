import json,re,sys
SP='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/'
rows={}
for l in open(SP+'review/Heb_rows.v3.jsonl',encoding='utf8'):
    r=json.loads(l); rows[r['decision_id']]=r
d=json.load(open(SP+'disputes.json',encoding='utf8'))
ents={e['decision_id']:e for e in d['entries']}
def cond(i):
    W='./'
    out=[]
    t=open(W+i+'_text.txt',encoding='utf8').read().split('\n')
    sec=None
    for ln in t:
        if ln.startswith('-- '): sec=ln[3:]; out.append(ln); continue
        if ln.startswith('=='): out.append(ln); continue
        if sec=='SBLGNT': continue
        if sec=='WEB' and not ln.startswith('  >'): continue
        out.append(ln)
    out.append('-- REASONS'); out.append(open(W+i+'_reasons.txt',encoding='utf8').read())
    rv=open(W+i+'_reviewers.txt',encoding='utf8').read()
    tags=[]; keep=[]
    for ln in rv.split('\n'):
        m=re.match(r'  (RF|RS) (end_review|book_level)\[(\d+)\]',ln)
        if m: tags.append('%s %s[%s]'%m.groups()); continue
        if 'Greek quotes, G counts, parse codes, sign/difference/pilcrow marks, WEB paragraph starts' in ln: keep.append('  rows.note: [C1 boilerplate: scripted checks, no fault beyond listed]'); continue
        keep.append(ln)
    out.append('-- REVIEWERS (items named: %s)'%', '.join(tags)); out.append('\n'.join(keep))
    if i in ents:
        e=ents[i]; r=rows[i]
        p0=e['positions'][0]
        ok1= p0['view']==r['boundary_rationale']
        ok2= (r['strongest_rejected_alternative'] in p0['evidence']) and (r['confidence_reason'] in p0['evidence'])
        out.append('-- ENTRY (positions[0] equal rows: view=%s evidence_contains=%s)'%(ok1,ok2))
        raw=[]
        def walk(o):
            if isinstance(o,str): raw.append(o)
            elif isinstance(o,dict):
                for v in o.values(): walk(v)
            elif isinstance(o,list):
                for v in o: walk(v)
        walk(rv)
        newp=[]
        for p in e['positions'][1:]:
            ev=p['evidence'].split(' Asked for:')[0]
            if ev[:60] in rv and p['view'][:0]=='' and ('keep' in p['view'][:6] or 'change' in p['view'][:7] or p['view'] in('true','fault')):
                newp.append({'who':p['who'],'view':p['view'][:90]+'...','evidence':'[matches raw reader text]'})
            else: newp.append(p)
        e2=dict(e); e2['positions']=newp; 
        for k in ['story','story_by','story_date']: e2.pop(k,None)
        out.append(json.dumps(e2,ensure_ascii=False,indent=0))
        out.append('-- STORY'); out.append(e['story'])
    return '\n'.join(out)
if __name__=='__main__':
    for i in sys.argv[1:]:
        open('C_'+i+'.txt','w',encoding='utf8').write(cond(i))
