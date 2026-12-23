import sys
T=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb\tools"
sys.path.insert(0,T)
import heb_lib as H
w=H.load_witnesses(); rp,sb=w["rp"],w["sbl"]
R=[k for k in rp if (10,32)<=k<=(12,17)]
def stem(p,mode="pre"):
    o=[]
    for nm,W in(("RP",rp),("SB",sb)):
        h=[]
        for k in R:
            t=H.skeleton(W[k]).split()
            n=sum((x.startswith(p) if mode=="pre" else p in x) for x in t)
            if n: h.append(f"{k[0]}:{k[1]}"+(f"x{n}" if n>1 else ""))
        o.append(nm+" "+" ".join(h))
    print(p,mode,"|"," || ".join(o))
for p in ["βλεπ","βλεψ","δικαι","μαρτυρ","μαρτυσ","ευαρεστ","ευηρεστ","κληρονομ","συγκληρονομ","πολιν","πολισ","περι","φοβ","εφοβηθησ","βασιλε","αιγυπτ","παιδ","επαιδ","εκλυ","παραλελ","υπομ","υπεμ","αγων","ανταγων","αμαρτ","τελει","επαγγελ","κομισ","εκομισ","πιστ","χωρισ","υι","μετοχ","μεταλαβ","χαρασ","ονειδ","αισχυν","ορασ","ορων","ιδοντεσ","εξελθ","εξηλθ","εξοδ","μελλ","εμνημ","θανατ","αποθαν","απεθαν","αποθν","αναστασ","νεκρ","πειρα","ισαακ","ιακωβ","ιωσηφ","αβρααμ","ημων","ημιν","ημεισ","μισθαποδο","κοσμ","γησ","κρειττ","σπερμα","ειρην"]:
    stem(p)
def ng(q):
    q=H.skeleton(q)
    print("phrase",q,[f"{k[0]}:{k[1]}" for k in rp if (" "+q+" ") in (" "+H.skeleton(rp[k])+" ") and k in R],[f"{k[0]}:{k[1]}" for k in sb if (" "+q+" ") in (" "+H.skeleton(sb[k])+" ") and k in R])
ng("δι ησ"); ng("ουτοι παντεσ"); ng("δια πιστεωσ"); ng("δια τησ πιστεωσ");ng("κατα πιστιν");ng("του βασιλεωσ");ng("πειραν ελαβον");
n=[k for k in rp if (11,1)<=k<=(12,13) and H.skeleton(rp[k]).split()[0]=="πιστει"]; print(len(n),n)
print("first words",[(f"{k[0]}:{k[1]}",rp[k].split()[0]) for k in R if k>=(11,1)and k<=(12,14)])
