import sys
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
def load(n):
    d={}
    for l in open(H+"\\"+n,encoding="utf-8"):
        if "\t" in l:
            r,t=l.rstrip("\n").split("\t",1); d[r]=t
    return d
W={"rp":load("Heb_rp.txt"),"sbl":load("Heb_sbl.txt")}
for v in ("10.27","10.33","10.34","10.35","10.36","10.37","10.38","10.39","11.1","10.20","10.25","10.16","10.17","4.14","4.16"):
    for f in("rp","sbl"): print(v,f," ".join(f"{i}:{t}" for i,t in enumerate(W[f]["Heb."+v].split())))
