"""Counts the rows lean on. Inputs: Acts_rp.txt, Acts_sbl.txt, Acts_web_clean.txt (via acts_lib). Output: measure.json"""
import json,re
from wit import *
sk=lambda s:" "+" ".join(A.skeleton(s).split())+" "
def pat(words): # words taken from the witness itself: (verse, i, j) of RP
    c,v,i,j=words; return sk(" ".join(RP[(c,v)].split()[i:j]))
def hits(d,p,stem=False):
    r=[]
    for k in sorted(d):
        t=sk(d[k]); n=t.count(p.rstrip() if stem else p)
        if n: r.append("%d:%d%s"%(k+(("x%d"%n) if n>1 else "",)))
    return r
Q={
 "epi to auto (2:1 w11-13)":(2,1,11,14),
 "tauta eipon (1:9 w1-2)":(1,9,1,3),
 "tais hemerais tautais (1:15 w2-4)":(1,15,2,5),
 "te hemera ekeine (2:41 w11-13)":(2,41,11,14),
 "kath hemeran (2:46 w0-1)":(2,46,0,2),
 "andres (1:16 w0)":(1,16,0,1),
 "andres adelphoi (1:16 w0-1)":(1,16,0,2),
 "andres israelitai (2:22 w0-1)":(2,22,0,2),
 "ton ouranon (1:11)":(1,11,9,11),
 "ten basileian (1:6)":(1,6,14,16),
 "akousantes de (2:37 w0-1)":(2,37,0,2),
 "men oun (1:6 w1-2)":(1,6,1,3),
 "ekcheo apo tou pneumatos (2:17)":(2,17,9,13),
 "terata (2:19)":(2,19,2,3),
 "ta megaleia (2:11)":(2,11,9,11),
 "te idia dialekto (2:6)":(2,6,14,17),
 "ton kleron (1:17)":(1,17,7,9),
 "tes diakonias tautes (1:17)":(1,17,9,12),
 "ten epangelian (1:4)":(1,4,11,13),
 "hoi katoikountes (2:9)":(2,9,6,8),
}
out={}
for n,w in Q.items():
    p=pat(w); out[n]={"pattern":p.strip(),"rp":hits(RP,p),"sbl":hits(SB,p)}
stems={"proskart":(2,42,2,3,9),"homothym":(2,1,10,11,10),"analem/analeph":None}
for n,w in stems.items():
    if w:
        p=sk(RP[(w[0],w[1])].split()[w[2]])[:w[4]]; out[n]={"pattern":p,"rp":hits(RP,p,True),"sbl":hits(SB,p,True)}
json.dump(out,open("measure.json","w",encoding="utf-8",newline="\n"),ensure_ascii=False,indent=1)
for n,v in out.items(): print(n,"|",v["pattern"],"| RP",len(v["rp"]),v["rp"][:14],"| SBL","same" if v["sbl"]==v["rp"] else (len(v["sbl"]),v["sbl"][:14]))
