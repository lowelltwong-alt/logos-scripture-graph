import json,sys,io,re,unicodedata
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt"
def load(n):
    d={}
    for l in io.open(SP+"\\"+n,encoding="utf-8").read().split("\n"):
        if "\t" in l:
            r,t=l.split("\t",1); d[r]=t
    return d
RP=load("Matt_rp.txt"); SBL=load("Matt_sbl.txt")
pm=json.load(io.open(SP+r"\pmarks_Matt.json",encoding="utf-8"))
def sk(s):
    s=unicodedata.normalize("NFD",s)
    s="".join(c for c in s if not unicodedata.combining(c))
    s=re.sub(r"[^\w\s]","",s.lower()).replace("ς","σ")
    return re.sub(r"\s+"," ",s).strip()
def key(r):
    a=r.split("."); return (int(a[1]),int(a[2]))
mode=sys.argv[1]
if mode=="pm":
    # pm C1 C2 : list all marks in chapters C1..C2
    c1,c2=int(sys.argv[2]),int(sys.argv[3])
    def f(lst): return " ".join("%d:%d"%key(r) for r in lst if c1<=key(r)[0]<=c2)
    print("RP ¶:",f(pm["rp_paragraph_starts"]))
    print("WEB ¶:",f(pm["web_paragraph_starts"]))
    print("WEB mid:",f(pm["web_paragraph_midverse"]))
    print("SBL signs:",f(sorted(pm["sbl_variant_sites"],key=key)))
    print("WEB fn:",f(sorted(pm["web_footnote_verses"],key=key)))
    print("no RP/SBL diff:"," ".join("%d:%d"%key(r) for r in sorted(RP,key=key) if c1<=key(r)[0]<=c2 and r not in pm["rp_sbl_differences"]))
elif mode=="g":
    # g phrase [phrase...] : verses whose skeleton contains phrase, per edition
    for ph in sys.argv[2:]:
        p=sk(ph)
        for nm,T in (("RP",RP),("SBL",SBL)):
            hits=[(r,sk(T[r]).count(p)) for r in sorted(T,key=key) if p in sk(T[r])]
            print(nm,repr(ph),len(hits)," ".join("%d:%d%s"%(key(r)+(("x%d"%n) if n>1 else "",)) for r,n in hits))
elif mode=="v":
    for r in sys.argv[2:]:
        c,v=r.split(":"); k="Matt.%s.%s"%(c,v)
        print(r,"RP:",RP.get(k)); print(r,"SBL:",SBL.get(k))
