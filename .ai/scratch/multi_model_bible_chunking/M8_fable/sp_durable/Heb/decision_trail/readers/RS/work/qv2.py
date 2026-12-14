from common import *
import unicodedata
def sk(s):
    s=unicodedata.normalize('NFC',s).replace('\u2019',"'").replace('\u02bc',"'").replace('\u1fbd',"'")
    s=re.sub('[⸀⸂⸃⸁⸄⸅]','',s)
    s=re.sub(r'[,.·;:?!\-\(\)—]','',s)
    return re.sub(r'\s+',' ',s).strip()
allrp=sk(' '.join(RP.values())); allsb=sk(' '.join(SBL.values()))
greek=re.compile(r'[\u0370-\u03ff\u1f00-\u1fff]')
bad=[];tot=0
for r in rows:
    for k,v in r.items():
        vv=v if isinstance(v,str) else ' || '.join(map(str,v)) if isinstance(v,list) else ''
        for m in re.finditer(r'[“"]([^"”“]+)[”"]',vv):
            q=m.group(1)
            if not greek.search(q): continue
            tot+=1
            # allow ellipsis splits
            parts=[sk(x) for x in re.split(r'…|\.\.\.',q) if sk(x)]
            ok=all((p in allrp) or (p in allsb) for p in parts)
            if not ok: bad.append((r['decision_id'][-3:],k,q))
print(tot,len(bad))
for b in bad: print(b)
