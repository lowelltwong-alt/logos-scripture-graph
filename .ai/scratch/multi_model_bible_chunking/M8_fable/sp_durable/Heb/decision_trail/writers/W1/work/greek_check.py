import json,sys,re,unicodedata
f=sys.argv[1]; B=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
b=open(f,"rb").read(); assert b"\r" not in b
rp=open(B+r"\Heb_rp.txt",encoding="utf-8").read(); sb=open(B+r"\Heb_sbl.txt",encoding="utf-8").read()
n=bad=ref=0
L=lambda c: "Ͱ"<=c<="Ͽ" or "ἀ"<=c<="῿"
V={"rp":dict(l.split("\t",1) for l in rp.splitlines()),"sbl":dict(l.split("\t",1) for l in sb.splitlines())}
def walk(x):
    if isinstance(x,str): yield x
    elif isinstance(x,list):
        for y in x: yield from walk(y)
    elif isinstance(x,dict):
        for y in x.values(): yield from walk(y)
for l in b.decode("utf-8").splitlines():
    r=json.loads(l); assert len(r)==25
    for s in walk(r):
        for q in re.findall(r'"([^"]*)"',s):
            if any(map(L,q)): 
                n+=1; bad+= not (q in rp or q in sb)
        for q,w,v in re.findall(r'"([^"]*)" \((rp|sbl):(Heb\.\d+\.\d+)\)',s):
            ref+=1; assert q in V[w][v],(q,w,v)
        out=re.sub(r'"[^"]*"',"",s)
        if any(map(L,out)): 
            rest=[t for t in re.findall(r"[Ͱ-Ͽἀ-῿]+",out)]; print("outside quotes:",r["decision_id"],rest); bad+=sum(t not in rp and t not in sb for t in rest)
        assert unicodedata.normalize("NFC",s)==s
print("greek quotes",n,"bound to a named verse",ref,"bad",bad)
