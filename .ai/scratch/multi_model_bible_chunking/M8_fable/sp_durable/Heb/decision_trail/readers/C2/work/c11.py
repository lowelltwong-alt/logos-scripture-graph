from lib import *
import re,json
R=rows();w=web();rp=verses('Heb_rp.txt');sb=verses('Heb_sbl.txt')
ids=[x['decision_id'] for x in json.load(open(SP+'review/changes_for_confirm.v2.json'))['rows_to_check']]
def ew(s): return re.findall(r"[a-z]+",s.lower().replace("’","'").replace("'",""))
def span(r):
    m=re.match(r'Heb\.(\d+)\.(\d+)-Heb\.(\d+)\.(\d+)$',r['span']);a=(int(m[1]),int(m[2]));z=(int(m[3]),int(m[4]));return a,z
for i in ids:
    r=R[i];a,z=span(r)
    keys=[k for k in w if (a[0],a[1]-3)<=vkey(k)<=(z[0],z[1]+3)]
    W4=set()
    for k in keys:
        x=ew(w[k])
        for j in range(len(x)-3): W4.add(tuple(x[j:j+4]))
    for k,v in r.items():
        if k in('strong_or_hebrew_tags_used','parent_collection','literature_type_guess','decision_id','span','book','model_id','writer_model','review_status','continuation','non_authorizing','language','writer_attempt_id','writer_decision_id'):continue
        parts=v if isinstance(v,list) else [v]
        for s in parts:
            if not isinstance(s,str):continue
            s2=re.sub(r'[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0f]+','',s)
            x=ew(s2)
            hits=[' '.join(x[j:j+4]) for j in range(len(x)-3) if tuple(x[j:j+4]) in W4]
            if hits: print(i[-3:],k[:12],hits[:6])
