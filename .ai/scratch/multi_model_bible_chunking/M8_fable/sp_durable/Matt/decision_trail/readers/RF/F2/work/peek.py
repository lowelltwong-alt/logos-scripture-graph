import json,sys,io
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt"
for n in ("Matt_rp.txt","Matt_sbl.txt","Matt_web_clean.txt"):
    with io.open(SP+"\\"+n,encoding="utf-8") as f:
        L=f.read().split("\n")
    print(n,len(L)); 
    for l in L[:3]: print("  ",repr(l[:110]))
pm=json.load(io.open(SP+r"\pmarks_Matt.json",encoding="utf-8"))
for k,v in pm.items():
    s=json.dumps(v,ensure_ascii=False)
    print(k,type(v).__name__,len(v) if hasattr(v,"__len__") else "",s[:160])
