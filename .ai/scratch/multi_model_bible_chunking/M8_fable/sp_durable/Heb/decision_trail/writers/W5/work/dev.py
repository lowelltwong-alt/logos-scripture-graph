import json,re
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
d=json.load(open(H+r"\heb_device_inventory.json",encoding="utf-8"))
for k,v in d["formulae"].items():
    for side in("rp","sbl"):
        vs=[]
        for x in v["verses_"+side]:
            m=re.search(r"(\d+)[.:](\d+)",str(x))
            if m and (8,13)<=(int(m[1]),int(m[2]))<=(10,19): vs.append(m[1]+":"+m[2])
        if side=="rp": a=vs
        elif a or vs: print(k,"|",v["family"],"|",a,"" if a==vs else ("SBL",vs))
