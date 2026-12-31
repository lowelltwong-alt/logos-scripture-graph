import json
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"
p=json.load(open(SP+r"\strategy_plan_Rom.json",encoding="utf-8"))
print(list(p.keys()))
for k,v in p.items():
    s=json.dumps(v,ensure_ascii=False)
    if k in("parents","parts"): 
        for e in v:
            if any(x in json.dumps(e) for x in ['"P30"','"P31"','"P32"','"P33"','"P34"','"W8"']): print(k, json.dumps(e,ensure_ascii=False)[:600])
        continue
    if k=="cal_no_onset": print(k, s[:400]); continue
    if isinstance(v,list):
        for e in v:
            es=json.dumps(e,ensure_ascii=False)
            if any(t in es for t in ["14:","15:1","15:2","15:6","15:7","15:9","P30","P31","P32","P33","P34","W8"]): print(k,"::",es[:700])
    elif isinstance(v,(str,int,float,bool)) or v is None: print(k,":",s[:200])
    else: print(k,"(dict)",list(v.keys())[:20])
