import json
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
p=json.load(open(H+r"\pmarks_Heb.json",encoding="utf-8"))
def inr(r):
    r=str(r); r=r.replace("Heb.","").replace(".",":")
    try: c,v=r.split(":")[:2]; c=int(c); v=int(''.join(x for x in v if x.isdigit()))
    except Exception: return False
    return (c==8 and v>=12) or c==9 or (c==10 and v<=22)
for k,v in p.items():
    if isinstance(v,list):
        sel=[]
        for x in v:
            r=x if isinstance(x,str) else (x.get("ref") or x.get("web") or x.get("verse") or json.dumps(x)) if isinstance(x,dict) else json.dumps(x)
            if inr(r): sel.append(x)
        print(k,len(v),json.dumps(sel,ensure_ascii=False)[:1500])
    elif isinstance(v,dict): print(k,"DICT",json.dumps(v,ensure_ascii=False)[:600])
    else: print(k,str(v)[:400])
d=json.load(open(H+r"\heb_device_inventory.json",encoding="utf-8"))
print(list(d.keys()))
c=d["citation_sweep_constants"]
for k,v in c.items():
    s=json.dumps(v,ensure_ascii=False); print(k,s[:260])
