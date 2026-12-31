import re,unicodedata
b="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/"
def load(f):
    d={}
    for ln in open(f,encoding="utf-8"):
        a=ln.rstrip("\n").split("\t")
        if len(a)>=2: d[a[0]]=a[1]
    return d
rp=load(b+"Acts_rp.txt"); sb=load(b+"Acts_sbl.txt")
def n(s):
    s=re.sub(r"[⸀⸂⸃⸄⸅·,.;·—]","",s).lower()
    return s.split()
for v in ["27.1","27.8","27.9","28.31","27.26","27.27","28.22","28.23"]:
    k="Acts."+v
    print(v, "SAME" if n(rp[k])==n(sb[k]) else "DIFF")
