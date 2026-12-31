import json, sys, io
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt"
for n in ("Matt_rp.txt","Matt_sbl.txt","Matt_web_clean.txt"):
    with open(SP+"\\"+n, encoding="utf-8") as f:
        L = f.read().split("\n")
    print(n, len(L)); 
    for l in L[:3]: print("  ", repr(l[:160]))
p = json.load(open(SP+r"\pmarks_Matt.json", encoding="utf-8"))
for k,v in p.items():
    if isinstance(v,(list,dict)):
        s = json.dumps(v, ensure_ascii=False)
        print(k, type(v).__name__, len(v), s[:200])
    else: print(k, repr(v)[:200])
