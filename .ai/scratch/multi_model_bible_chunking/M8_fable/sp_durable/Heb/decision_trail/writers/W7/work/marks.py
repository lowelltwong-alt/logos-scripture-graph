import json
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
p=json.load(open(SP+r"\pmarks_Heb.json",encoding="utf-8"))
def inr(s):
    import re
    m=re.search(r"(1[0-2])[:.](\d+)",str(s))
    if not m: return False
    k=(int(m.group(1)),int(m.group(2))); return (10,36)<=k<=(12,17)
for k,v in p.items():
    if isinstance(v,list): print(k,len(v),[x for x in v if inr(x)])
    elif isinstance(v,dict):
        print(k,{a:b for a,b in v.items() if inr(a)} or str(v)[:600])
    else: print(k,str(v)[:500])
