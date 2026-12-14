import sys,re,json
sys.dont_write_bytecode=True
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
sys.path.insert(0,H+r"\tools")
import heb_lib as L
w=L.load_witnesses(); rp,sb=w["rp"],w["sbl"]
CON={"γαρ":"gar","δε":"de","ουν":"oun","διο":"dio","τοινυν":"toinyn","ωστε":"hoste","αλλα":"alla","και":"kai"}
CON={L.skeleton(k).strip():v for k,v in CON.items()}
def con(t):
    s=L.skeleton(t).split()[:3]
    return [CON[x] for x in s if x in CON]
for k in [(12,v) for v in range(12,30)]+[(13,v) for v in range(1,26)]:
    print("%d:%d"%k,"RP",con(rp[k]),"SBL",con(sb[k]),end=" | ")
print()
def stem(st,lo=(1,1),start=False):
    for nm,W in(("RP",rp),("SBL",sb)):
        hit=[(k,sum(1 for x in L.skeleton(t).split() if (x.startswith(st) if start else st in x))) for k,t in W.items()]
        hit=[("%d:%d"%k+("x%d"%n if n>1 else "")) for k,n in hit if n]
        print(st,nm,len(hit)," ".join(hit))
for s,st in [("σαλευ",0),("θυσια",1),("ηγουμεν",1),("προσεληλυθατε",1),("παραιτη",1),("ειρην",1),("μεν",None),("εξω",2),("βλεπετε",1),("αναστροφ",1),("ταχιον",1),("καταναλ",1),("βρωμα",1),("πορν",1),("επιλανθαν",1),("ευαρεστ",1),("αμην",1)]:
    if st is None: continue
    stem(L.skeleton(s).strip(),start=bool(st))
a=json.loads
def lem(g):
    t=open(f"lex_lemma_{g}.txt",encoding="utf-8").read()
    L_=[x for x in t.splitlines() if x.startswith("rp occ")][0]
    return set(re.findall(r"Heb\.(\d+\.\d+)",L_))
print("blood&covenant",sorted(lem("G0129")&lem("G1242")))
