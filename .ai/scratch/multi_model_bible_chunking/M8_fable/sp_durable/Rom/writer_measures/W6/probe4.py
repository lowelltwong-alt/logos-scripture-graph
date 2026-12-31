import json,re
SP=r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/"
d=json.load(open(SP+"rom_device_inventory.json",encoding="utf-8"))
csc=d["citation_sweep_constants"]
def inr(p): c,v=p; return (c==9 and v>=29) or c==10 or (c==11 and v<=33)
for k,v in csc.items():
    if k.endswith("_PAIRS") and isinstance(v,list):
        s=[f"{a}:{b}" for a,b in v if inr((a,b))]
        if s: print(k,s)
print("family_members keys:",list(csc.get("family_members",{}).keys())[:40])
for f,m in csc.get("family_members",{}).items():
    if f in("DIATRIBE_QUESTION","CITATION","INFERENTIAL","VOCATIVE","DISCLOSURE","DIATRIBE_OBJECTOR","ME_GENOITO"): print(f,m)
p=json.load(open(SP+"strategy_plan_Rom.json",encoding="utf-8"))
print("plan keys:",list(p.keys()))
for x in p["parents"]:
    if x["id"] in("P20","P21","P22","P23","P24","P25"): print(json.dumps(x,ensure_ascii=False)[:600])
s=json.dumps(p,ensure_ascii=False)
for m in re.finditer(r"(9:3\d|10:\d+|11:[12]\d|11:\d\b)",s):
    pass
for k in p:
    if k in("parents","parts","cal_no_onset"): continue
    t=json.dumps(p[k],ensure_ascii=False)
    hits=[mm.start() for mm in re.finditer(r"\b(9:3[0-3]|10:\d+|11:(?:[1-9]|[12]\d|3[0-2]))\b",t)]
    if hits: print("KEY",k,"hits",len(hits))
