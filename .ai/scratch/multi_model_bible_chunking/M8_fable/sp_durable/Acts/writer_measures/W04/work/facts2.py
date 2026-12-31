"""Per-unit facts from the pinned files: marks, signs, differences and device families inside each planned unit and on the verse
after it; word counts of 9:19; texts of the verses cross-referenced. Inputs by exact path through acts_lib and SP/Acts. Writes facts2.json."""
import json,os,re,sys
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,SP+r"\Acts\tools")
import acts_lib as A
W=A.load_witnesses(); pm=A.load_pmarks()
inv=json.load(open(SP+r"\Acts\acts_device_inventory.json",encoding="utf-8"))
def key(x):
    if isinstance(x,dict): x=x.get("ref") or x.get("verse") or ""
    if isinstance(x,(list,tuple)): x=":".join(map(str,x[:2]))
    m=re.search(r"(\d+)[.:](\d+)",str(x)); return (int(m.group(1)),int(m.group(2))) if m else None
UN=[((8,4),(8,8)),((8,9),(8,13)),((8,14),(8,17)),((8,18),(8,25)),((8,26),(8,35)),((8,36),(8,40)),((9,1),(9,9)),((9,10),(9,19)),((9,20),(9,25)),((9,26),(9,31)),((9,32),(9,35)),((9,36),(9,43))]
vs=sorted(A.WEB_VERSES); nxt={a:b for a,b in zip(vs,vs[1:])}
sk=A.skeleton
diff=[k for k in vs if k in W["sbl"] and sk(W["rp"][k]).split()!=sk(re.sub("["+A.SIGLA+"]","",W["sbl"][k])).split()]
layers={}
for k,v in pm.items():
    if isinstance(v,(list,dict)):
        s={key(x) for x in v}; s.discard(None)
        if len(s)>3: layers[k]=s
dev={k:{key(x) for x in v} for k,v in inv["citation_sweep_constants"].items() if isinstance(v,list)}
out=[]
f=lambda s:" ".join("%d:%d"%k for k in sorted(s))
for a,b in UN:
    sp=[k for k in vs if a<=k<=b]; n=nxt[b]
    d={"unit":"%d:%d-%d:%d"%(a+b),"verses":len(sp),"rp_sbl_word_differences":f(set(diff)&set(sp)),"next":"%d:%d"%n}
    for k,s in layers.items():
        h=s&set(sp)
        if h or n in s: d[k]=f(h)+(" | next "+("yes" if n in s else "no"))
    d["devices"]={k:f(s&set(sp)) for k,s in dev.items() if s&set(sp)}
    d["devices_next"]=[k for k,s in dev.items() if n in s]
    out.append(d)
w=W["rp"][(9,19)].split(); i=w.index("Ἐγένετο") if False else [j for j,x in enumerate(w) if x.endswith(".")][0]+1
res={"units":out,"rp_9_19_words":len(w),"rp_9_19_after_first_full_stop":len(w)-i}
json.dump(res,open(os.path.join(HERE,"facts2.json"),"w",encoding="utf-8",newline="\n"),ensure_ascii=False,indent=1)
for d in out: print({k:v for k,v in d.items()})
print({k:v for k,v in res.items() if k!="units"})
for r in ("8:3","10:1","22:9"):
    k=tuple(map(int,r.split(":"))); print("rp",r,W["rp"][k]); print("sbl",r,W["sbl"][k])
for r in ("21:8","23:10","22:12","22:16","22:17","22:18","22:21","26:20","10:6"):
    k=tuple(map(int,r.split(":"))); print("web",r,W["web"][k])
