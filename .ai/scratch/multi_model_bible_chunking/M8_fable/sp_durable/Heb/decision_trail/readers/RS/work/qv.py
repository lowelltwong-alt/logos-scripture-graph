from common import *
import unicodedata
def n(s): 
    s=unicodedata.normalize('NFC',s)
    return re.sub(r'[\s]+',' ',s)
def sk(s):
    s=s.replace('\u2019',"'").replace('\u02bc',"'").replace('\u1fbd',"'")
    return n(s)
bad=[]
tot=0
for r in rows:
    for k,v in r.items():
        if not isinstance(v,str): continue
        for m in re.finditer(r'[“"]([^"”“]+)[”"]\s*\((rp|sbl):Heb\.(\d+)\.(\d+)\)',v):
            q,w,c,vv=m.groups(); ref='Heb.%s.%s'%(c,vv)
            src=(RP if w=='rp' else SBL)[ref]
            tot+=1
            qq=sk(q); ss=sk(src)
            # strip sbl brackets
            if w=='sbl': ss=re.sub('[⸀⸂⸃⸁⸄⸅]','',ss); qq=re.sub('[⸀⸂⸃⸁⸄⸅]','',qq)
            if qq not in ss:
                # try ignoring punctuation
                p=lambda x: re.sub(r'[,.·;:?!\-\(\)]','',x)
                if p(qq) not in p(ss): bad.append((r['decision_id'][-3:],k,w,ref,q))
print(tot,len(bad))
for b in bad: print(b)
