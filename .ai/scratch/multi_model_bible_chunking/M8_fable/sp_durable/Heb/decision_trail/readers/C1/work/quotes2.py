from common import *
R=rows(2)
rp=verses('Heb_rp.txt'); sb=verses('Heb_sbl.txt')
def flat(r):
    out={}
    for f,v in r.items():
        if isinstance(v,list): v=' || '.join(map(str,v))
        out[f]=str(v)
    return out
def vkey(k): return tuple(map(int,k.split('.')[1:]))
def run(only=None):
    bad=0;tot=0;nocite=[]
    for r in R:
        if only and r['decision_id'] not in only: continue
        for f,v in flat(r).items():
            parts=v.split('"')
            if len(parts)%2==0: print('ODD QUOTES',r['decision_id'],f)
            for i in range(1,len(parts),2):
                q=parts[i]; nxt=parts[i+1] if i+1<len(parts) else ''
                if not re.search(r'[Ͱ-Ͽἀ-῿]',q): continue
                m=re.match(r'\s*\((rp|sbl):(Heb\.\d+\.\d+)(?:-(Heb\.\d+\.\d+))?\)',nxt)
                tot+=1
                if not m: nocite.append((r['decision_id'],f,q[:40],nxt[:25])); continue
                w,a,bb=m.groups(); src=rp if w=='rp' else sb
                if bb is None: txt=src.get(a,'')
                else:
                    txt=' '.join(src[k] for k in src if vkey(a)<=vkey(k)<=vkey(bb))
                if q not in txt:
                    bad+=1; print('NOTFOUND',r['decision_id'],f,w,a,bb,'|',q)
    print('greek quotes',tot,'notfound',bad,'nocite',len(nocite))
    for x in nocite: print('  NOCITE',x)
if __name__=='__main__': run()
