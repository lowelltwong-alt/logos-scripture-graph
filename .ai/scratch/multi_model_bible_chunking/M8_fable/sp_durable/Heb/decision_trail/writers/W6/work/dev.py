import json,re
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
d=json.load(open(H+r"\heb_device_inventory.json",encoding="utf-8"))
f=d["formulae"]
want={f"10:{v}" for v in range(16,40)}|{"11:1","11:2"}
def vs(x):
    t=json.dumps(x,ensure_ascii=False)
    s=set(re.findall(r"\b(1[01]:\d+)\b",t))|{m.replace('.',':') for m in re.findall(r"Heb\.(1[01]\.\d+)",t)}
    return sorted(s&want,key=lambda z:tuple(map(int,z.split(':'))))
first=True
for k,e in f.items():
    if first: print(k,list(e.keys())); first=False
    h=vs({a:b for a,b in e.items() if 'verse' in a or 'hits' in a or 'quote' in a or 'position' in a})
    if h: print(k,"|fam",e.get("family"),"|role",e.get("family_role") or e.get("role"),"|rp",e.get("rp_count") or e.get("count_rp") ,"|",h)
c=d["citation_sweep_constants"]
print("--- constants")
for k,v in c.items():
    if k.endswith("PAIRS"):
        hh=[x for x in v if f"{x[0]}:{x[1]}" in want]
        if hh: print(k,hh)
pl=json.load(open(H+r"\strategy_plan_Heb.json",encoding="utf-8"))
print([p for p in pl["parents"] if p["id"]=="P15"])
print([p for p in pl["parts"] if p["id"]=="W6"])
print([v for v in pl["cal_no_onset"]["verses_web"] if v.startswith("10:") ])
print(d["attribution"])
for k in pl: print(k, end="; ")
