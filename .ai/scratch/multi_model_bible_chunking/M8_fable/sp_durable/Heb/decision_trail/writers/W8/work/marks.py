import json
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
p=json.load(open(H+r"\pmarks_Heb.json",encoding="utf-8"))
print({k:(type(v).__name__,len(v) if hasattr(v,'__len__') else v) for k,v in p.items()})
def mine(x):
    s=json.dumps(x,ensure_ascii=False); 
    return s
import re
for k in p:
    v=p[k]
    if isinstance(v,list):
        sel=[x for x in v if re.search(r'12[.:]\s?(1[0-9]|2\d)\b|13[.:]\d|\[12, (1[0-9]|2\d)\b|\[13, ',json.dumps(x))]
        print(k,len(sel),json.dumps(sel,ensure_ascii=False)[:2500])
    elif isinstance(v,(str,int,bool)): print(k,str(v)[:300])
    else: print(k,json.dumps(v,ensure_ascii=False)[:800])
