from lib import *
import re,json,sys
R=rows();rp=verses('Heb_rp.txt');sb=verses('Heb_sbl.txt')
ids=[x['decision_id'] for x in json.load(open(SP+'review/changes_for_confirm.v2.json'))['rows_to_check']]
G=r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0f’ʼ]"
pat=re.compile(r"((?:"+G+r"+[ ,.;·\u0387]*)+?)\s*\((rp|sbl):(Heb\.\d+\.\d+)\)")
n=bad=0
for i in (sys.argv[1:] or ids):
    r=R[i]
    for k,v in r.items():
        t=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)
        for m in pat.finditer(t):
            q,w,ref=m.groups();q=q.strip(' ,.;·\u0387')
            src=(rp if w=='rp' else sb)[ref];n+=1
            if q not in src: bad+=1;print('MISS',i,k,w,ref,repr(q),'|',src[:100])
print(n,bad)
