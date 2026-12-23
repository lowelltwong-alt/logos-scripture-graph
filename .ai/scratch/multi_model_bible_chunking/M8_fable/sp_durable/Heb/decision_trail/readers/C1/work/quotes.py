from common import *
import unicodedata
R=rows(2)
rp=verses('Heb_rp.txt'); sb=verses('Heb_sbl.txt')
def flat(r):
    out={}
    for f,v in r.items():
        if isinstance(v,list): v=' || '.join(map(str,v))
        out[f]=str(v)
    return out
pat=re.compile(r'"([^"]+)"\s*\((rp|sbl|sblgnt):(Heb\.\d+\.\d+)(?:-(Heb\.\d+\.\d+))?\)')
bad=0;tot=0
for r in R:
    for f,v in flat(r).items():
        for m in pat.finditer(v):
            tot+=1
            q,w,a,bb=m.groups()
            src=rp if w=='rp' else sb
            if bb is None: txt=src.get(a,'')
            else:
                ks=[k for k in src if tuple(map(int,a.split('.')[1:]))<=tuple(map(int,k.split('.')[1:]))<=tuple(map(int,bb.split('.')[1:]))]
                txt=' '.join(src[k] for k in ks)
            if q not in txt:
                bad+=1; print('NOTFOUND',r['decision_id'],f,w,a,bb,'|',q)
print('total',tot,'bad',bad)
