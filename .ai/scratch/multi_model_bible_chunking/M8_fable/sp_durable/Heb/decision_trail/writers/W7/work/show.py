import re,sys
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
def load(n):
    d={}
    for l in open(SP+"\\"+n,encoding="utf-8"):
        l=l.rstrip("\n")
        if "\t" in l:
            r,t=l.split("\t",1); _,c,v=r.split("."); d[(int(c),int(v))]=t
    return d
rp=load("Heb_rp.txt"); sb=load("Heb_sbl.txt")
for k in rp:
    if (10,36)<=k<=(12,17):
        print(f"{k[0]}:{k[1]} RP {rp[k]}")
        print(f"     SB {sb[k]}")
