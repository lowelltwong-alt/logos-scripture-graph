import sys,re,json
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
sys.dont_write_bytecode=True
sys.path.insert(0,H+r"\tools")
import heb_lib as h
w=h.load_witnesses(); rp,sb,web=w["rp"],w["sbl"],w["web"]
def g(t,n):
    s=h.skeleton(t).split(); return {tuple(s[i:i+n]) for i in range(len(s)-n+1)}
def sh(a,b,n=3,wit=rp): 
    r=g(wit[a],n)&g(wit[b],n); return sorted(" ".join(x) for x in r)
P=[((1,13),(10,13)),((1,13),(10,12)),((8,1),(10,12)),((8,10),(10,16)),((8,12),(10,17)),((10,5),(10,8)),((10,6),(10,8)),((10,7),(10,9)),((10,1),(10,12)),((10,1),(10,14)),((10,12),(10,14)),((9,25),(10,1)),((9,25),(10,3)),((10,1),(10,3)),((10,1),(10,11)),((9,9),(10,1)),((9,22),(9,23)),((9,26),(9,28)),((9,18),(9,22)),((9,6),(9,10)),((9,1),(9,10)),((9,11),(10,1)),((9,15),(9,20)),((9,12),(9,25)),((9,7),(9,25)),((9,13),(10,4)),((9,28),(10,2))]
for a,b in P:
    for n in (4,3,2):
        x=sh(a,b,n); y=sh(a,b,n,sb)
        if x or y:
            print("%d:%d/%d:%d"%(a+b),n,"RP",x[:8],"SBL" if y!=x else "same",y[:8] if y!=x else ""); break
    else: print("%d:%d/%d:%d"%(a+b),"none")
def stem(st,lo,hi):
    o=[v for v in rp if lo<=v<=hi and any(t.startswith(st) for t in h.skeleton(rp[v]).split())]
    o2=[v for v in sb if lo<=v<=hi and any(t.startswith(st) for t in h.skeleton(sb[v]).split())]
    return o,o2
for st in ["διαθηκ","αιμα","χριστ","πνευμα","αγι","διηνεκ","εφαπαξ","απαξ","προσφορ","προσφερ","θυσι","ιερ","αρχιερ","νομο","σκην","θελημα","τελει","τετελει","καθαρ","θανατ","λατρ","ελπιδ","εισηλθεν","εισερχ"]:
    a,b=stem(st,(8,13),(10,19)); print(st,["%d:%d"%x for x in a],"" if a==b else ("SBL",["%d:%d"%x for x in b]))
