import json,re
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
def load(n):
    d={}
    for l in open(H+"\\"+n,encoding="utf-8"):
        if "\t" in l:
            r,t=l.rstrip("\n").split("\t",1); d[r]=t
    return d
rp=load("Heb_rp.txt"); sb=load("Heb_sbl.txt")
vs=[f"Heb.10.{v}" for v in range(15,40)]+[f"Heb.11.{v}" for v in (1,2,3)]
for r in vs:
    print(r); print(" RP ",rp[r]); print(" SBL",sb[r])
w=open(H+r"\Heb_web_clean.txt",encoding="utf-8").read()
i=w.index("===== HEBREWS 10"); j=w.index("===== HEBREWS 12")
s=w[i:j]; a=s.index("[v] 15"); b=s.index("[v] 4",s.index("HEBREWS 11"))
print(s[a:b])
