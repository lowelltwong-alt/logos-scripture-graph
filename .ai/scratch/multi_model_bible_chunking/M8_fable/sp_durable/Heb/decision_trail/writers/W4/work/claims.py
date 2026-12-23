"""Every MEASURED claim of the W4 rows, recomputed; any mismatch raises."""
import sys,re
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0,SP+r"\Heb\tools")
import heb_lib as H
w=H.load_witnesses(); rp,sb=w["rp"],w["sbl"]
sk=lambda t:H.skeleton(t).split()
def occ(g):
    t=open(f"l_{g}.txt",encoding="utf-8").read().split("\n")
    l=next(x for x in t if x.startswith("rp occ")); return re.findall(r"Heb\.(\d+\.\d+)",l)
def nta(g):
    t=open(f"l_{g}.txt",encoding="utf-8").read(); i=t.index("NT set A")
    return int(re.search(r"total (\d+)",t[i:]).group(1)), re.search(r"refs: (.*)",t[i:]).group(1)
def eq(n,a,b):
    print("ok" if a==b else "FAIL",n,a if a!=b else ""); assert a==b,(n,a,b)
def stem(d,ps,rng=None): return [f"{c}.{v}" for (c,v),t in d.items() if (rng is None or rng(c,v)) and any(x.startswith(p) for x in sk(t) for p in ps)]
P10=lambda c,v:c==7 and v>=11
eq("meet",occ("G4876"),["7.1","7.10"]); eq("arise",occ("G0450"),["7.11","7.15"])
for d in (rp,sb): eq("tel P10",stem(d,("τελει","ετελει","τετελ"),P10),["7.11","7.19","7.28"])
eq("oath",occ("G3728"),["7.20","7.20","7.21","7.28"]); eq("command",occ("G1785"),["7.5","7.16","7.18","9.19"])
eq("covenant first",occ("G1242")[0],"7.22"); eq("cov ch8",[x for x in occ("G1242") if x[0]=="8"],["8.6","8.8","8.9","8.9","8.10"])
eq("hp ch6-8",[x for x in occ("G0749") if x[0] in "678"],["6.20","7.26","7.27","7.28","8.1","8.3"])
eq("priesthood",occ("G2420"),["7.11","7.12","7.14","7.24"])
eq("such",[x for x in occ("G5108") if x[0] in "78"],["7.26","8.1"])
for d in (rp,sb): eq("leit ch8",stem(d,("λειτουργ",),lambda c,v:c==8),["8.2","8.6"])
for d in (rp,sb): eq("prot 8.6-9.1",stem(d,("πρωτ",),lambda c,v:c==8 or (c,v)==(9,1)),["8.7","8.13","9.1"])
for d in (rp,sb): eq("pas gar arch",[f"{c}.{v}" for (c,v),t in d.items() if "πασ γαρ αρχιερευσ" in " ".join(sk(t))],["5.1","8.3"])
eq("sbl 8:4 = 7:11 head",sk(sb[(8,4)])[:3],sk(rp[(7,11)])[:3]); eq("rp 8:4 head",sk(rp[(8,4)])[:3]!=sk(rp[(7,11)])[:3],True)
eq("priests become",(" ".join(sk(rp[(7,20)])).endswith("ιερεισ γεγονοτεσ"),"γεγονοτεσ ιερεισ" in " ".join(sk(rp[(7,23)]))),(True,True))
eq("forever P10",[f"{c}.{v}" for (c,v),t in rp.items() if P10(c,v) and "εισ τον αιωνα" in " ".join(sk(t))],["7.17","7.21","7.24","7.28"])
eq("nomothet",(occ("G3549"),nta("G3549")[0]),(["7.11","8.6"],2)); eq("athetesis",nta("G0115"),(2,"HEB.7.18 HEB.9.26"))
eq("teleiosis",nta("G5050"),(2,"HEB.7.11 LUK.1.45")); eq("engyos",nta("G1450"),(1,"HEB.7.22")); eq("aparab",nta("G0531"),(1,"HEB.7.24"))
eq("ephapax",occ("G2178"),["7.27","9.12","10.10"]); eq("prepo",occ("G4241"),["2.10","7.26"]); eq("new",occ("G2537"),["8.8","8.13","9.15"])
eq("mediator",occ("G3316"),["8.6","9.15","12.24"]); eq("approach",occ("G4334"),["4.16","7.25","10.1","10.22","11.6","12.18","12.22"])
eq("appoint",occ("G2525"),["5.1","7.28","8.3"]); eq("old",occ("G3822"),["1.11","8.13","8.13"])
eq("menein",([x for x in occ("G3306") if x[0]=="7"],occ("G3887")),(["7.3","7.24"],["7.23"])); eq("engizo",occ("G1448"),["7.19","10.25"])
g4=lambda t:{tuple(sk(t)[i:i+4]) for i in range(len(sk(t))-3)}
seed=set().union(*(g4(rp[(8,v)]) for v in range(8,13)))
print("jer 4-grams 10:16,10:17",len(seed&g4(rp[(10,16)])),len(seed&g4(rp[(10,17)])))
eq("oath clause",[f"{c}.{v}" for (c,v),t in rp.items() if "ωμοσεν κυριοσ" in " ".join(sk(t))],["7.21"])
eq("swore 5:6/7:17",any(x.startswith("ωμοσ") for v in ((5,6),(7,17)) for x in sk(rp[v])),False)
eq("hoson heb",occ("G3745"),["1.4","2.15","3.3","7.20","8.6","9.27","10.25","10.37","10.37"]); eq("tosout",occ("G5118"),["1.4","4.7","7.22","10.25","12.1"])
eq("Melch 7:21 sbl",any("μελχισεδεκ" in x for x in sk(sb[(7,21)])),False)
print("ALL CLAIMS HOLD")
eq("cov with mediator",all(x in occ("G1242") for x in ("8.6","9.15","12.24")),True)
eq("ouran",[x for x in stem(rp,("ουραν",)) if x[0] in "78"],["7.26","8.1"])
eq("hoson+tosout 1:4",("1.4" in occ("G3745"),"1.4" in occ("G5118")),(True,True))
print("EXTRA CLAIMS HOLD")
