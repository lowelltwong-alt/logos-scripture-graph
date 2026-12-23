import json,re
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
d=json.load(open(SP+r"\heb_device_inventory.json",encoding="utf-8"))
f=d["formulae"]; k0=next(iter(f)); print(k0, json.dumps(f[k0],ensure_ascii=False)[:900])
hits={}
for k,v in f.items():
    for w in ("rp","sbl"):
        for key in v:
            if w in key and isinstance(v[key],list):
                for x in v[key]:
                    s=x if isinstance(x,str) else None
                    if isinstance(x,list) and len(x)==2: s="Heb.%s.%s"%tuple(x)
                    if isinstance(x,dict): s=x.get("ref") or x.get("verse")
                    if isinstance(s,str):
                        m=re.match(r"(?:Heb\.)?(\d+)[.:](\d+)$",s)
                        if m and (int(m[1])in(1,2) or (m[1]=="3" and int(m[2])<2)): hits.setdefault((int(m[1]),int(m[2])),set()).add((v.get("family"),k,w))
for x in sorted(hits): print(x,sorted(hits[x],key=str))
