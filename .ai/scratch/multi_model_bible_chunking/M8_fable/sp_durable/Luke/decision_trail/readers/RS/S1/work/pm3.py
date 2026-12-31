import json
p=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Luke\pmarks_Luke.json"
d=json.load(open(p,encoding='utf-8'))
w=d['web_paragraph_starts']; wm=d['web_paragraph_midverse']
def ch(r,a,b):
    out=[]
    for x in r:
        c,v=int(x.split('.')[1]),int(x.split('.')[2])
        if a<=c<=b: out.append(f"{c}:{v}")
    return out
for c in range(1,9):
    print("WEB",c,ch(w,c,c))
print("WEBMID",wm if not isinstance(wm,dict) else {k:v for k,v in wm.items() if 1<=int(k.split('.')[1])<=8})
print("SBLvar", [k for k in d['sbl_variant_sites']][:3] if isinstance(d['sbl_variant_sites'],list) else list(d['sbl_variant_sites'].keys())[:3])
