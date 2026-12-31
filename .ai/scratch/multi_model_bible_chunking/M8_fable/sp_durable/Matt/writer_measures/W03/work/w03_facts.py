"""Measured facts for the W03 rows: verse sweeps of phrases over RP and SBLGNT (accents, case and punctuation removed)."""
from tl import *
PH=["apo tou orous","pantas tous kakos echontas","tous kakos echontas","kakos echontes","prosenenkan auto","prosenegkan auto","opsias de genomenes","eis to peran","eleeson emas","pasan noson kai pasan malakian",
"idon de tous ochlous","en to archonti ton daimonion","archonti ton daimonion","kai embas eis","embanti auto eis","eis olen ten gen ekeinen","en ole te ge ekeine","tauta autou lalountos","autou lalountos","kai elthon o iesous eis ten oikian",
"apo tes oras ekeines","en te ora ekeine","akolouthei moi","kai egeneto","telonai kai amartoloi","autou anakeimenou","ekballei ta daimonia","edoxasan ton theon","uie dauid","e pistis sou","en to israel","oudepote","kai idou","tote","thugater","tharsei","o uios tou anthropou","polloi telonai","uios tou anthropou","eleon thelo kai ou thusian","eleos thelo kai ou thusian"]
def shared(w):
    a,b=(set(R.skeleton(w[k]).split()) for k in ((4,23),(9,35)))
    return len(a&b),len(a),len(b)
if __name__=="__main__":
    print("4:23/9:35 shared word forms (shared, forms in 4:23, forms in 9:35): RP",shared(rp),"SBLGNT",shared(sbl))
    for k,q in (((8,16),"pantas tous kakos echontas"),((9,22),"apo tes oras ekeines"),((9,27),"eleeson emas"),((9,33),"en to israel"),((9,35),"pasan noson kai pasan malakian"),((9,36),"idon de tous ochlous"),((8,20),"uios tou anthropou")):
        s=" "+" ".join(R.skeleton(find(rp,k,q)).split())+" "
        print("exact letters",q,{n:["%d:%d"%v for v,t in sorted(w.items()) if s in " "+" ".join(R.skeleton(t).split())+" "] for n,w in (("rp",rp),("sbl",sbl))})
    b=sweep("prosenegkan auto"); c=sweep("pantas tous kakos echontas")
    print("both bringing verb and 'all the sick':",{n:[v for v in c[n] if v in b[n]] for n in c})
    for q in PH:
        s=sweep(q); print(q,"| RP",len(s["rp"]),' '.join(s["rp"])[:150],"" if s["rp"]==s["sbl"] else "| SBL %d %s"%(len(s["sbl"]),' '.join(s["sbl"])[:150]))
    for ch in (8,9):
        print(ch,[ "%d:%d"%k for k in rp if k[0]==ch and lat(rp[k].split()[0])=="kai"][:0])
    def facts(a,b):
        ks=[k for k in sorted(web) if a<=k<=b]; nx=[k for k in sorted(web) if k>b][0]
        f=lambda key:{tuple(int(x) for x in r.split(".")[1:]) for r in pm[key]}
        g=lambda S:" ".join("%d:%d"%k for k in ks if k in S) or "-"
        P,Q,S,D,N,Mi=f("rp_paragraph_starts"),f("web_paragraph_starts"),f("sbl_variant_sites"),f("rp_sbl_differences"),f("web_footnote_verses"),f("web_paragraph_midverse")
        print("%d:%d-%d:%d"%(a+b),"RP",g(P),"after",("%d:%d"%nx if nx in P else "none@%d:%d"%nx),"| WEB",g(Q),"mid",g(Mi),"after",("%d:%d"%nx if nx in Q else "none@%d:%d"%nx),"| SIGN",g(S),"| DIFF",g(D),"| FN",g(N))
    for a,b in (((8,1),(8,4)),((8,5),(8,13)),((8,14),(8,15)),((8,16),(8,17)),((8,18),(8,22)),((8,23),(8,27)),((8,28),(8,34)),((9,1),(9,8)),((9,9),(9,13)),((9,14),(9,17)),((9,18),(9,26)),((9,27),(9,31)),((9,32),(9,34)),((9,35),(9,35))): facts(a,b)
