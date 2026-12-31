"""Own measurements over the staged RP and SBLGNT text (prints only)."""
import sys
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt"
sys.dont_write_bytecode=True
sys.path.insert(0,SP+r"\tools")
import matt_lib as R
w=R.load_witnesses(); rp,sb=w["rp"],w["sbl"]
sk=lambda t:R.skeleton(t).split()
def seq(ref,i,j): return sk(rp[ref])[i:j]
def hits(q,d):
    out=[]
    for k,t in d.items():
        s=sk(t)
        for i in range(len(s)-len(q)+1):
            if s[i:i+len(q)]==q: out.append("%d:%d"%k)
    return out
def show(name,q): print(name," ".join(q),"| RP",hits(q,rp),"| SBL",hits(q,sb))
a,b=set(sk(rp[(4,23)])),set(sk(rp[(9,35)])); print("4:23/9:35 RP distinct",len(a),len(b),"shared",len(a&b),sorted(a^b))
a,b=set(sk(sb[(4,23)])),set(sk(sb[(9,35)])); print("4:23/9:35 SBL distinct",len(a),len(b),"shared",len(a&b))
t37=sk(rp[(3,7)]); i=t37.index(R.skeleton(rp[(3,7)].split(", ")[2].split()[0]).strip()) if 0 else None
s=sk(rp[(3,7)]); k=[n for n,x in enumerate(s) if x.startswith("γεννηματα")][0]; show("vipers",s[k:k+2])
s=sk(rp[(3,2)]); show("proclaim",s[2:]);
s=sk(rp[(2,13)]); k=[n for n,x in enumerate(s) if x.startswith("εγερθεισ")][0]; show("rise/take",s[k:k+8])
s=sk(rp[(2,14)]); show("rose/took",s[0:9]); show("de egertheis",s[0:3])
s=sk(rp[(2,13)]); show("angel kyriou idou",s[3:6])
s=sk(rp[(4,5)]); show("paralambanei",s[0:6]); show("paralambanei2",s[1:6])
s=sk(rp[(4,11)]); show("tote aphiesin",s[0:3])
s=sk(rp[(4,20)]); show("de eutheos aphentes",s[0:4])
s=sk(rp[(4,23)]); show("kai periegen",s[0:2]); 
s=sk(rp[(5,1)]); show("idon de tous ochlous",s[0:4])
s=sk(rp[(4,17)]); show("apo tote erxato",s[0:3])
s=sk(rp[(4,3)]); k=[n for n,x in enumerate(s) if x=="ει"][0]; show("if son of God",s[k:k+5])
s=sk(rp[(3,17)]); show("houtos estin ho huios mou",s[6:13])
s=sk(rp[(4,12)]); show("akousas de",s[0:2])
s=sk(rp[(1,21)]); k=s.index("καλεσεισ"); show("to onoma autou Iesoun",s[k+1:k+5])
s=sk(rp[(2,15)]); show("heos tes teleutes",s[3:6])
s=sk(rp[(3,1)]); show("en te eremo",s[10:13])
s=sk(rp[(1,16)]); print("1:16 same skeleton", sk(rp[(1,16)])==sk(sb[(1,16)]))
names=[]
for v in range(2,17):
    t=rp[(1,v)]
print("verses with egennesen count", sum(sk(rp[(1,v)]).count("εγεννησεν") for v in range(2,17)), [ (v,sk(rp[(1,v)]).count("εγεννησεν")) for v in range(2,17)])
for r in [(1,5),(1,6),(1,13),(1,14),(2,16),(2,14),(4,13),(4,15),(4,2)]:
    x,y=sk(rp[r]),sk(sb[r]); print(r,"RP-only",[q for q in x if q not in y],"SBL-only",[q for q in y if q not in x])
s=sk(rp[(4,10)]); show("hypage opiso mou satana",s[5:9]); s=sk(sb[(4,10)]); show("sbl hypage satana",s[5:7])
s=sk(rp[(4,5)]); show("holy city",s[6:9])
s=sk(rp[(2,12)]); show("chrematistheis kat onar stem",s[2:4])
s=sk(rp[(2,15)]); show("hina plerothe",s[7:11]); s=sk(rp[(2,17)]); show("tote eplerothe",s[0:4])
s=sk(rp[(4,18)]); show("eiden duo adelphous",s[8:10]); s=sk(rp[(4,21)]); show("duo adelphous 2",s[5:7])
s=sk(rp[(1,16)]); show("ho legomenos christos",s[12:15])
for q in ((4,17),(4,18),(4,19),(4,20),(4,21),(4,22),(1,12),(1,15),(1,16),(1,17)): print(q, sk(rp[q])==sk(sb[q]))
for r in [(2,3),(2,5),(2,8),(2,9),(2,22),(3,10),(3,4),(4,24),(5,1),(1,19),(1,20),(1,22)]:
    x,y=sk(rp[r]),sk(sb[r]); print(r,"RP-only",[q for q in x if q not in y],"SBL-only",[q for q in y if q not in x])
