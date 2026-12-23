import json,sys
r=json.load(open(sys.argv[1],encoding="utf-8"))
print(list(r)); print(json.dumps(r["summary"],ensure_ascii=False)[:1500])
def walk(o,p=""):
    if isinstance(o,dict):
        for k,v in o.items():
            if k in("flags","problems","fails","warns") and isinstance(v,list):
                for f in v: print(p+"/"+k,json.dumps(f,ensure_ascii=False)[:420])
            elif isinstance(v,(dict,list)): walk(v,p+"/"+k)
    elif isinstance(o,list):
        for i,v in enumerate(o):
            if isinstance(v,(dict,list)): walk(v,p+"[%d]"%i)
walk({k:v for k,v in r.items() if k!="summary"})
