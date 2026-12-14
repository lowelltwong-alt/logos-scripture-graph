import json,re
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
d=json.load(open(H+r"\heb_device_inventory.json",encoding="utf-8"))
print(list(d.keys()))
f=d.get("formulae") or d.get("families")
def walk(o,path=""):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,path+"/"+str(k))
    elif isinstance(o,list):
        s=json.dumps(o,ensure_ascii=False)
        if o and all(isinstance(x,(list,str)) for x in o) :
            m=[x for x in o if re.search(r'^\[?1?2?[^0-9]*|',json.dumps(x)) and re.search(r'(^|[^0-9])(12[.:, ]+(1[2-9]|2\d)|13[.:, ]+\d{1,2})([^0-9]|$)',json.dumps(x))]
            if m: print(path,len(o),json.dumps(m,ensure_ascii=False)[:260])
        else:
            for i,x in enumerate(o): walk(x,path+f"[{i}]")
walk(d)
