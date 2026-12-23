import sys,json,re
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0,SP+r"\Heb\tools")
import heb_lib as H
w=H.load_witnesses(); rp,sb=w["rp"],w["sbl"]
def sk(x): return H.skeleton(x).split()
def stem(*ps,rng=None):
    for name,d in (("rp",rp),("sbl",sb)):
        print("  ",name,[f"{c}:{v}" for (c,v),t in d.items() if any(x.startswith(p) for x in sk(t) for p in ps)])
for ps in [("τελει","τετελ","ετελει"),("ορκωμοσ",),("τοιουτ",),("αρχιερ",),("ουραν",),("λειτουργ",),("διαθηκ",),("κρειττ",),("πρωτ",),("καιν",),("παλαι","πεπαλαι"),("δευτερ",),("ιερωσυν",),("εντολ",),("νομοθετ","νενομοθετ"),("εγγυος",),("μεσιτ",),("μελχισεδεκ",),("αφανισμ",),("χωρισ",)]:
    print(ps); stem(*ps)
# shared 3-grams of seams within range
def gr(t,n): s=sk(t); return {tuple(s[i:i+n]) for i in range(len(s)-n+1)}
allr=list(rp)
for a in allr:
    if not((a[0]==7 and a[1]>=11) or a[0]==8): continue
    for b in allr:
        if b==a: continue
        c=gr(rp[a],3)&gr(rp[b],3)
        if c and not(a[0]==8 and 8<=a[1]<=12): print(a,b,[" ".join(x) for x in c][:6])
