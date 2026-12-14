import json,re
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
d=json.load(open(SP+r"\heb_device_inventory.json",encoding="utf-8"))
print(list(d.keys()))
def inpart(x):
    if isinstance(x,(list,tuple)) and len(x)==2 and all(isinstance(i,int) for i in x): return x[0] in(1,2) or x in([3,1],[3,2],[3,3])
    if isinstance(x,str):
        m=re.match(r"(?:Heb\.)?(\d+)[.:](\d+)",x); return bool(m) and (int(m[1]) in(1,2) or (int(m[1])==3 and int(m[2])<4))
    return False
csc=d["citation_sweep_constants"]
for k,v in csc.items():
    if isinstance(v,list):
        h=[x for x in v if inpart(x)]
        if h: print("CSC",k,h)
fk=d.get("formulae") or d.get("formula") or d.get("devices")
print(type(fk).__name__, list(d["totals"].keys()))
for k,v in d.items():
    if isinstance(v,(dict,list)): print(k,type(v).__name__,len(v), (list(v)[:6] if isinstance(v,dict) else ''))
