import json
p=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Luke\pmarks_Luke.json"
d=json.load(open(p,encoding='utf-8'))
print([k for k in d.keys()])
rp=d['rp_paragraph_starts']
print(type(rp[0]),rp[:3])
def ch(r,a,b):
    out=[]
    for x in r:
        s=x if isinstance(x,str) else str(x)
        parts=s.split('.')
        c,v=int(parts[1]),int(parts[2])
        if a<=(c)<=b: out.append(f"{c}:{v}")
    return out
for a,b in [(1,1),(2,2),(3,3),(4,4),(5,5),(6,6),(7,7),(8,8)]:
    print("RP",a,ch(rp,a,b))
