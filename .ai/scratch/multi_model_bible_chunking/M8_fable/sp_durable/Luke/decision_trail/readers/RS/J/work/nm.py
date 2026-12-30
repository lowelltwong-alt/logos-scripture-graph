import re,unicodedata
def sk(s): 
    s=unicodedata.normalize("NFD",s); return "".join(c for c in s if not unicodedata.combining(c)).lower()
def load(p):
    d={}
    for l in open(p,encoding="utf-8"):
        k,t=l.rstrip("\n").split("\t",1); d[k]=t
    return d
for nm,f in(("RP","Luke/Luke_rp.txt"),("SBL","Luke/Luke_sbl.txt")):
    d=load(f); hits=[]
    for k,t in d.items():
        c,v=map(int,k.split(".")[1:])
        if (8,50)<=(c,v)<=(9,45) and "ιησου" in sk(t).replace("ς",""): hits.append(k)
    print(nm,hits)
    # disciples/twelve/apostles in 9:7-9
    for v in(7,8,9):
        t=sk(d[f"Luke.9.{v}"]); print(nm,v,[w for w in("δωδεκα","αποστολ","μαθητ") if w in t])
