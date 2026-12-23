from quotes2 import *
from show import vlist
miss=[]
for r in R:
    vs=vlist(r['span']); txt=' '.join(rp[k]+' '+sb[k] for k in vs)
    # also neighbors +-1 verse
    for f,v in flat(r).items():
        parts=v.split('"')
        for i in range(1,len(parts),2):
            q=parts[i]
            if re.search(r'[Ͱ-Ͽἀ-῿]',q) and q not in txt:
                miss.append((r['decision_id'],r['span'],f,q))
print(len(miss))
for x in miss: print(x)
