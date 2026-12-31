"""Names, joined phrases and SBLGNT sign counts used in the rows. Output: count3.json. Inputs: witness files via acts_lib."""
import json
from wit import *
o={}
def stem(d,v,i,n):
    p=A.skeleton(RP[v].split()[i])[:n]; return p
def hits(d,p): return ["%d:%d"%k for k in sorted(d) if any(w.startswith(p) for w in A.skeleton(d[k]).split())]
for name,(v,i,n) in {"Matthias (RP 1:26 w9)":((1,26),9,6)}.items():
    o[name]={"rp":hits(RP,stem(RP,v,i,n)),"stem":stem(RP,v,i,n)}
p=A.skeleton(SB[(1,26)].split()[9])[:6]; o["Matthias SBL"]={"sbl":hits(SB,p),"stem":p}
def phrase(d,v,i,j):
    p=" "+" ".join(A.skeleton(" ".join(RP[v].split()[i:j])).split())+" "
    return ["%d:%d"%k for k in sorted(d) if p in " "+" ".join(A.skeleton(d[k]).split())+" "]
for nm,(v,i,j) in {"te hemera ekeine 2:41":((2,41),11,14),"tes diakonias tautes 1:17":((1,17),9,12),"exist. de pantes 2:7":((2,7),0,3),"hoi men oun 1:6":((1,6),0,3),"hoi men oun 2:41":((2,41),0,3),"hapanta koina 2:44":((2,44),10,12),"esan proskarterountes 1:14":((1,14),2,4),"kath hemeran 2:46":((2,46),0,2),"tois hendeka 2:14":((2,14),4,6),"te idia dialekto 2:6":((2,6),14,17),"kath' andres adelphoi 2:29":((2,29),0,2)}.items():
    o[nm]={"rp":phrase(RP,v,i,j),"sbl":phrase(SB,v,i,j)}
o["pilcrows_1_2"]=sorted("%d:%d"%tuple(map(int,(r.split(":") if ":" in r else r.split(".")[1:3]))) for r in PM["rp_paragraph_starts"] if r.replace("Acts.","").replace(".",":").split(":")[0] in("1","2"))
o["signs"]={"%d:%d"%k:sum(SB[k].count(c) for c in "⸀⸁⸂⸄") for k in sorted(SB) if k<(3,2)}
json.dump(o,open("count3.json","w",encoding="utf-8",newline="\n"),ensure_ascii=False,indent=0)
for k,v in o.items(): print(k,json.dumps(v,ensure_ascii=False)[:420])
