import json,re
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
def load(f):
    d={}
    for l in open(H+"\\"+f,encoding="utf-8"):
        if "\t" in l:
            k,t=l.rstrip("\n").split("\t",1); d[k]=t
    return d
rp=load("Heb_rp.txt"); sb=load("Heb_sbl.txt")
vs=[f"8.{v}" for v in range(10,14)]+[f"9.{v}" for v in range(1,29)]+[f"10.{v}" for v in range(1,23)]
web=open(H+r"\Heb_web_clean.txt",encoding="utf-8").read().split("===== HEBREWS ")
def w(c):
    for s in web:
        if s.startswith(str(c)+" "): return s
for r in vs:
    print(r); print(" R",rp["Heb."+r]); 
    if rp["Heb."+r]!=sb["Heb."+r]: print(" S",sb["Heb."+r])
print(w(9)); 
t=w(10); print(t[:t.index("[v] 23")])
