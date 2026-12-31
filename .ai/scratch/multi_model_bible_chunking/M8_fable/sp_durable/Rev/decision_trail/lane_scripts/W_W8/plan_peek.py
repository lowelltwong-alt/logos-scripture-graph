import json
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
p=json.load(open(SP+r"\Rev\strategy_plan_Rev.json",encoding="utf-8"))
print("TOP KEYS", list(p.keys()))
for par in p["parents"]:
    if par["id"] in ("P28","P29","P30","P31","P32"):
        print(json.dumps(par,ensure_ascii=False)[:600])
for part in p["parts"]:
    if part["id"]=="W8": print(json.dumps(part,ensure_ascii=False))
import re
def walk(x,path=""):
    if isinstance(x,dict):
        for k,v in x.items(): yield from walk(v,path+"."+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): yield from walk(v,path+"[%d]"%i)
    else:
        yield path,x
for path,v in walk(p):
    if isinstance(v,str) and re.search(r"\b(17|18|19):\d|P29|P30|P31|Babylon|lament|dirge",v) and not path.startswith(".parents") and "cal_no_onset" not in path:
        print(path, "::", v[:500])
