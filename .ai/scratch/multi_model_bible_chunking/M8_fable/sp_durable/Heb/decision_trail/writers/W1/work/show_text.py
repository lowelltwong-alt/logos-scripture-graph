import sys,re
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
rp=dict(l.rstrip("\n").split("\t",1) for l in open(SP+r"\Heb\Heb_rp.txt",encoding="utf-8") if "\t" in l)
sb=dict(l.rstrip("\n").split("\t",1) for l in open(SP+r"\Heb\Heb_sbl.txt",encoding="utf-8") if "\t" in l)
for k in rp:
    c,v=map(int,k.split(".")[1:])
    if c in(1,2) or (c==3 and v<=3):
        print("R",k[4:],rp[k]); print("S",k[4:],sb[k])
w=open(SP+r"\Heb\Heb_web_clean.txt",encoding="utf-8").read()
i=w.index("===== HEBREWS 1 ====="); j=w.index("===== HEBREWS 3 =====")
print(w[i:j+700])
