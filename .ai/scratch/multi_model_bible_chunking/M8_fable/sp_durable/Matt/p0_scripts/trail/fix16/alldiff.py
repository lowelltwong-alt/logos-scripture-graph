"""alldiff.py OLD NEW : each entry that differs and which leaves; then every top key but entries that differs"""
import json,sys,collections
sys.stdout.reconfigure(encoding="utf-8")
def leaves(v,p=""):
    if isinstance(v,dict):
        for k,x in v.items(): yield from leaves(x,p+"/"+k)
    elif isinstance(v,list):
        for i,x in enumerate(v): yield from leaves(x,p+"/%d"%i)
    else: yield p,v
a,b=[json.load(open(f,encoding="utf-8")) for f in sys.argv[1:3]]
E=[{e["decision_id"][-3:]:dict(leaves(e)) for e in d["entries"]} for d in (a,b)]; assert list(E[0])==list(E[1])
same=0
for n in E[0]:
    x,y=E[0][n],E[1][n]; ch=[k for k in list(y)+[k for k in x if k not in y] if x.get(k,0)!=y.get(k,0)]
    if ch: print(n,len(ch)," ".join(k.lstrip("/") for k in ch))
    else: same+=1
print("same",same)
for k in b:
    if k!="entries" and a.get(k)!=b[k]:
        x,y=dict(leaves(a.get(k))),dict(leaves(b[k])); print("TOP",k,[(q,str(x.get(q))[:60],str(y.get(q))[:90]) for q in y if x.get(q)!=y[q]][:8])
