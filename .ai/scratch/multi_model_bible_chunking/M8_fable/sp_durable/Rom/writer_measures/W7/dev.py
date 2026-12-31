import sys, json, re
sys.stdout.reconfigure(encoding="utf-8")
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
d=json.load(open(SP+r"\Rom\rom_device_inventory.json",encoding="utf-8"))
print(list(d.keys()))
rng=set()
for c,n in [(11,36),(12,21),(13,14)]:
    pass
def inr(r):
    m=re.match(r"(?:Rom\.)?(\d+)[.:](\d+)",r); 
    if not m: return False
    c,v=int(m.group(1)),int(m.group(2))
    return (c==11 and v>=32) or c in (12,13) or (c==14 and v==1)
def walk(x,path):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,path+"/"+k)
    elif isinstance(x,list):
        if x and all(isinstance(e,str) for e in x):
            h=[e for e in x if inr(e)]
            if h and "verses" in path: print(path,h)
        else:
            for i,e in enumerate(x): walk(e,path+"[%d]"%i)
walk(d.get("formulae",d),"")
print(json.dumps(d["attribution"],ensure_ascii=False))
