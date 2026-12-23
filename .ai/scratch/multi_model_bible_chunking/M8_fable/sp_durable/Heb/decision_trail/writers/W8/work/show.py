import re,json,sys
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
rp=dict(l.rstrip("\n").split("\t",1) for l in open(H+r"\Heb_rp.txt",encoding="utf-8") if "\t" in l)
sb=dict(l.rstrip("\n").split("\t",1) for l in open(H+r"\Heb_sbl.txt",encoding="utf-8") if "\t" in l)
vs=[(12,v) for v in range(10,30)]+[(13,v) for v in range(1,26)]
for c,v in vs:
    k=f"Heb.{c}.{v}"; print(f"{c}:{v} R {rp[k]}\n      S {sb[k]}")
w=open(H+r"\Heb_web_clean.txt",encoding="utf-8").read()
i=w.index("===== HEBREWS 12"); print(w[i+900:])
