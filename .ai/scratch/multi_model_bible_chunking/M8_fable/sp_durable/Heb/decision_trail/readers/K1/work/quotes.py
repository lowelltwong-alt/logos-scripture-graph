import json,re,sys
V={}
for w,f in(('rp','Heb_rp.txt'),('sbl','Heb_sbl.txt'),('web','Heb_web_clean.txt')):
    V[w]={}
    for l in open(f,encoding='utf-8'):
        p=l.rstrip('\n').split('\t',1)
        if len(p)==2: V[w][p[0]]=p[1]
tot=0;bad=[];skip=0
def chk(i,s):
    global tot,skip
    for m in re.finditer(r'\((rp|sbl|web):(Heb\.\d+\.\d+)\)',s):
        w,v=m.groups(); pre=s[:m.start()].rstrip()
        if not pre or pre[-1] not in '"”': skip+=1; continue
        a=max(pre.rfind('"',0,len(pre)-1),pre.rfind('“',0,len(pre)-1))
        q=pre[a+1:-1]; tot+=1
        if q not in V[w].get(v,''): bad.append((i,w,v,q))
for l in open('review/Heb_rows.v3.jsonl',encoding='utf-8'):
    r=json.loads(l)
    chk(r['decision_id'],' '.join(str(r.get(k,'')) for k in('boundary_rationale','strongest_rejected_alternative','confidence_reason','device_notes')))
print(tot,'quotes; skipped markers',skip,'bad:',len(bad))
for b in bad: print(b)
