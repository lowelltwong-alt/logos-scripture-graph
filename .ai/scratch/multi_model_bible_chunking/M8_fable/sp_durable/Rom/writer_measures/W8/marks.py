import json,re
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"
pm=json.load(open(SP+r"\pmarks_Rom.json",encoding="utf-8"))
def inr(s):
    m=re.search(r"(\d+)[.:](\d+)\s*$",str(s)) or re.search(r"Rom\.(\d+)\.(\d+)",str(s))
    if not m: return False
    c,v=int(m.group(1)),int(m.group(2)); return (c==13 and v==14) or c==14 or (c==15 and v<=22)
print("PMARKS keys:",list(pm.keys()))
for k,val in pm.items():
    if isinstance(val,list):
        sel=[x for x in val if inr(x if not isinstance(x,dict) else json.dumps(x,ensure_ascii=False)[:60])]
        print(k,len(val),"->",json.dumps(sel,ensure_ascii=False)[:1500])
    elif isinstance(val,dict):
        print(k,"(dict) keys:",list(val.keys())[:15])
    else: print(k,":",str(val)[:300])
