import json,re
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
p=json.load(open(H+r"\pmarks_Heb.json",encoding="utf-8"))
span={f"10:{v}" for v in range(15,40)}|{"11:1","11:2","11:3"}
for k,v in p.items():
    if isinstance(v,(list,dict)):
        t=json.dumps(v,ensure_ascii=False)
        items=v if isinstance(v,list) else [f"{a}={b}" for a,b in v.items()]
        hit=[x for x in items if re.search(r"(Heb\.)?\b1[01][.:]\d+",json.dumps(x,ensure_ascii=False)) and any(re.search(rf"\b{s.split(':')[0]}[.:]{s.split(':')[1]}\b",json.dumps(x,ensure_ascii=False)) for s in span)]
        print(k,type(v).__name__,len(v),"->",json.dumps(hit,ensure_ascii=False)[:1500])
    else: print(k,"=",str(v)[:300])
d=json.load(open(H+r"\heb_device_inventory.json",encoding="utf-8"))
print(list(d.keys()))
fam=d.get("formulae") or d.get("formulas") or d.get("families")
print(type(fam), len(fam))
def walk(name,e):
    pass
for k in d:
    v=d[k]
    print(k,type(v).__name__, len(v) if hasattr(v,'__len__') else v)
