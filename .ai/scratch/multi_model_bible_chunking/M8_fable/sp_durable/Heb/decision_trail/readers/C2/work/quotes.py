from lib import *
import re,json,sys
R=rows();rp=verses('Heb_rp.txt');sb=verses('Heb_sbl.txt');web=web()
ids=json.load(open(SP+'review/changes_for_confirm.v2.json'))['rows_to_check']
ids=[x['decision_id'] for x in ids]
bad=0;n=0
for i in (sys.argv[1:] or ids):
    r=R[i]
    for k,v in r.items():
        t=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)
        t=t.replace('\\"','"')
        for m in re.finditer(r'"([^"]+)"\s*\((rp|sbl|web):(Heb\.\d+\.\d+)\)',t):
            q,w,ref=m.groups();src={'rp':rp,'sbl':sb,'web':web}[w]
            n+=1
            if q not in src[ref]:
                bad+=1;print('MISS',i,k,w,ref,q,'|',src[ref][:120])
print('checked',n,'bad',bad)
