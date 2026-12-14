import sys,re,json,hashlib
sys.dont_write_bytecode=True
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
sys.path.insert(0,H+r"\tools"); import heb_lib as L
rp=open(H+r"\Heb_rp.txt",encoding="utf-8").read(); sb=open(H+r"\Heb_sbl.txt",encoding="utf-8").read()
R=L.g.GREEK_RUN; n=bad=0; a=b=0
raw=open(sys.argv[1],"rb").read()
def st(o):
    if isinstance(o,str): yield o
    elif isinstance(o,list):
        for x in o: yield from st(x)
    elif isinstance(o,dict):
        for x in o.values(): yield from st(x)
for l in raw.decode("utf-8").splitlines():
    r=json.loads(l); assert len(r)==25
    for s in st(r):
        for q in R.findall(s):
            q=q.strip(" ,.·;")
            if not re.search("[Ͱ-Ͽἀ-῿]",q): continue
            n+=1
            if q in rp: a+=1
            elif q in sb: b+=1
            else: bad+=1; print("BAD",r["decision_id"],q)
print("runs",n,"rp",a,"sbl-only",b,"bad",bad,"CR",raw.count(b"\r"),"final LF",raw.endswith(b"\n"),"sha256",hashlib.sha256(raw).hexdigest())
