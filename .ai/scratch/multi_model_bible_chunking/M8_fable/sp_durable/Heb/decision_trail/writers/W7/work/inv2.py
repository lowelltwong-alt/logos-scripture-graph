import json
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
d=json.load(open(SP+r"\heb_device_inventory.json",encoding="utf-8"))
f=d["formulae"]
k0=list(f)[0]; print(json.dumps(f["pistei_anaphora"],ensure_ascii=False)[:1500])
def cv(x):
    if isinstance(x,str):
        try: c,v=x.replace("Heb.","").replace(".",":").split(":")[:2]; return int(c),int(v)
        except: return None
    if isinstance(x,list) and len(x)==2: return tuple(x)
def inp(k): return k and (10,39)<=k<=(12,14)
for k,e in f.items():
    rows={}
    for kk,vv in e.items():
        if isinstance(vv,list):
            h=[x for x in vv if not isinstance(x,dict) and inp(cv(x))]
            if h: rows[kk]=(len(vv),h)
    if rows: print(k,e.get("family"),json.dumps({a:b for a,b in rows.items() if "verses" in a or "pairs" in a.lower()},ensure_ascii=False)[:700])
c=d["citation_sweep_constants"]
for k,v in c.items():
    if k.endswith("PAIRS"):
        h=[x for x in v if inp(cv(x))]
        if h: print(k,h)
print(json.dumps(c["family_role"]))
