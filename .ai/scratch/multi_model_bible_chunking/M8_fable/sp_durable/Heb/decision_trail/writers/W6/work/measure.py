import sys,re,json
sys.dont_write_bytecode=True
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
sys.path.insert(0,H+r"\tools")
import heb_lib as L
w=L.load_witnesses(); rp,sb=w["rp"],w["sbl"]
order=sorted(rp)
sk={f:{x:L.skeleton(w[f][x]).split() for x in order} for f in("rp","sbl")}
def lines(c,v):  # 1-4-gram sharing of a seam in RP and SBL
    pass
def grams(t,n): return {tuple(t[i:i+n]) for i in range(len(t)-n+1)}
# first-person / second-person words and device words by verse, 10:15-11:3
def show(label,pred):
    for f in("rp","sbl"):
        print(label,f,[f"{c}:{v}" for (c,v) in order if pred(sk[f][(c,v)])])
show("ouketi",lambda t:"ουκετι" in t)
show("parresi-",lambda t:any(x.startswith("παρρησι") for x in t))
show("oun",lambda t:"ουν" in t)
show("phober-",lambda t:any(x.startswith("φοβερ") for x in t))
show("hypomon-/hypem-",lambda t:any(x.startswith(("υπομον","υπομεν","υπεμειν","υπομεμεν")) for x in t))
show("hypostol-/hypost(e/ei)l-",lambda t:any(x.startswith(("υποστολ","υποστειλ","υποστελλ")) for x in t))
show("theou zontos",lambda t:("θεου","ζωντοσ") in grams(t,2))
show("huion tou theou",lambda t:("υιον","του","θεου") in grams(t,3))
show("peri hamarti-",lambda t:any(a=="περι" and b.startswith("αμαρτι") for a,b in zip(t,t[1:])))
show("homolog-",lambda t:any(x.startswith("ομολογ") for x in t))
show("misthapod-",lambda t:any(x.startswith("μισθαποδο") for x in t))
show("photis-",lambda t:any(x.startswith("φωτισ") for x in t))
show("kai palin",lambda t:("και","παλιν") in grams(t,2))
show("poso/tosouto+mallon",lambda t:"ποσω" in t)
show("epangel-",lambda t:any(x.startswith("επαγγελ") or x.startswith("επηγγελ") for x in t))
show("komis-",lambda t:any(x.startswith(("κομισ","εκομισ")) for x in t))
show("hemera-",lambda t:any(x.startswith("ημερ") for x in t))
show("megan",lambda t:"μεγαν" in t)
# shared words at each candidate seam
stop=set("και δε γαρ ο η το του τησ των τω τη τον την τοισ ταισ τουσ τασ τα εισ εν εκ επι ου ουκ μη ημων υμων αυτου αυτων αυτω οι αι μου".split())
for a,b in (((10,18),(10,19)),((10,25),(10,26)),((10,31),(10,32)),((10,34),(10,35)),((10,35),(10,36)),((10,39),(11,1))):
    for f in("rp","sbl"):
        print(a,b,f,"shared",sorted((set(sk[f][a])&set(sk[f][b]))-stop),"ends",sk[f][a][-3:],"opens",sk[f][b][:4])
# 10:26 vs 10:18
for f in("rp","sbl"): print(f,"10:18^10:26",sorted(set(sk[f][(10,18)])&set(sk[f][(10,26)])))
for a,b in (((4,14),(10,19)),((4,14),(10,21)),((4,16),(10,19)),((4,16),(10,22)),((4,14),(10,23))):
    print(a,b,sorted(set(sk["rp"][a])&set(sk["rp"][b])))
