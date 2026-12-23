import json
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
p=json.load(open(H+r"\strategy_plan_Heb.json",encoding="utf-8"))
print(list(p.keys()))
for x in p["parents"]:
    if x["id"] in("P12","P13","P14"): print(json.dumps(x,ensure_ascii=False)[:900])
for k in p:
    if "fable" in k:
        for i,x in enumerate(p[k],1):
            s=json.dumps(x,ensure_ascii=False)
            if any(t in s for t in("9:","10:1","10:5")): print(i,s[:420])
d=json.load(open(H+r"\heb_device_inventory.json",encoding="utf-8"))
rng=lambda r:(8,13)<=r<=(10,18)
import re
for k,v in d["formulae"].items():
    o=[x for x in (v.get("rp_verses") or v.get("rp") or [])] if isinstance(v,dict) else []
    vs=[]
    for x in o:
        m=re.findall(r"(\d+)\.(\d+)",str(x)); 
        if m and rng((int(m[0][0]),int(m[0][1]))): vs.append("%s:%s"%m[0])
    if vs and "rom" not in k: print(k,v.get("family"),vs)
print(list(list(d["formulae"].values())[0].keys()))
