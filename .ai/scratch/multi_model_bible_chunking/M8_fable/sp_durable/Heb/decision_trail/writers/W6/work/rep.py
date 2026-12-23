import json,sys
r=json.load(open(sys.argv[1],encoding="utf-8"))
print(json.dumps(r.get("summary"),ensure_ascii=False,indent=1)[:2500])
print(list(r.keys()))
def flags(x,path=""):
    if isinstance(x,dict):
        for k,v in x.items():
            if k in("flags","problems","warnings","flagged") and v: print(path+"/"+k, json.dumps(v,ensure_ascii=False)[:2600])
            else: flags(v,path+"/"+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): flags(v,path+"[%d]"%i)
m=r.get("members") or r.get("results") or r
flags(m)
