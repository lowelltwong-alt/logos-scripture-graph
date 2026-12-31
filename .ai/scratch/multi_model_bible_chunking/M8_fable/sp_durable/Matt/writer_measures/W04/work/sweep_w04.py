# W04 measurements over the pinned witnesses; every MEASURED recurrence or absence claim in the rows comes from here
from lib04 import *
import unicodedata
def sk(s):
    s="".join(c for c in unicodedata.normalize("NFD",s.lower()) if unicodedata.category(c)!="Mn")
    s=re.sub("[\u2e00-\u2e05]","",s); return re.sub(r"[^\w\s]"," ",s).split()
def hits(ref,i,j,wit):
    q=sk(" ".join(rp[ref].split()[i:j])); o=[]
    for v in sorted(wit):
        t=sk(wit[v]); n=sum(t[a:a+len(q)]==q for a in range(len(t)-len(q)+1))
        o+=["%d:%d"%v]*n
    return " ".join(q),o
Q=[((9,36),0,4),((9,35),19,24),((10,1),16,21),((10,5),0,3),((10,16),0,3),((10,15),0,3),((10,15),3,5),((10,23),0,3),((10,26),0,3),((10,28),0,3),((10,31),0,3),
 ((10,32),5,8),((10,32),13,20),((10,34),0,4),((10,37),8,12),((10,40),0,2),((11,1),0,6),((11,1),6,8),((11,1),11,13),((11,7),2,4),((11,7),9,11),((11,7),11,13),
 ((11,15),0,5),((11,16),2,5),((11,20),0,2),((11,21),0,2),((11,24),0,3),((11,24),7,10),((11,25),0,4),((11,25),4,8),((11,28),0,3),((12,1),0,4),((12,2),8,11),((12,3),4,6),((12,5),0,3),
 ((12,9),0,3),((12,14),3,5),((12,15),4,6),((12,17),0,3),((10,13),3,7),((10,11),11,15),((10,10),10,15),((10,21),0,1),((11,27),0,3),((11,13),0,6),((12,8),0,6),((12,22),0,2)]
for r,i,j in Q:
    q,a=hits(r,i,j,rp); _,b=hits(r,i,j,sbl); print("%d:%d[%d:%d] %s | rp %d %s | sbl %s"%(*r,i,j,q,len(a)," ".join(a[:16]),"same" if a==b else "%d %s"%(len(b)," ".join(b[:16]))))
print("== more phrases")
for r,i,j in [((10,37),7,11),((10,37),0,2),((11,15),0,3),((11,21),16,20),((10,24),0,3),((10,15),13,16),((12,14),0,3),((12,9),5,8),((10,42),0,3),((11,18),0,3),((9,37),0,3),((10,7),0,3),((10,19),0,3),((10,14),0,3),((10,32),0,3),((11,11),0,3),((11,12),0,4),((10,2),0,3),((12,15),1,4)]:
    q,a=hits(r,i,j,rp); _,b=hits(r,i,j,sbl); print("%d:%d[%d:%d] %s | rp %d %s | sbl %s"%(*r,i,j,q,len(a)," ".join(a[:24]),"same" if a==b else "%d %s"%(len(b)," ".join(b[:24]))))
print("== speech words by verse")
SW={"ειπεν","λεγει","ελεγεν","λεγων","αποκριθεις","ηρξατο","εφη","λεγειν"}
for lo,hi in [((9,36),(10,4)),((10,5),(11,1)),((11,2),(11,19)),((11,20),(11,30)),((12,1),(12,21))]:
    for nm,wt in (("rp",rp),("sbl",sbl)):
        print(lo,hi,nm,[("%d:%d"%v,[t for t in sk(wt[v]) if t in SW]) for v in sorted(wt) if lo<=v<=hi and any(t in SW for t in sk(wt[v]))])
for nm,st in (("Jesus","ιησου"),("John","ιωανν"),("city","πολ"),("twelve","δωδεκα"),("pharisees","φαρισαι"),("disciples","μαθητ")):
    print(nm,"rp",["%d:%d"%v for v in sorted(rp) if (9,35)<=v<=(12,22) and any(t.startswith(st) for t in sk(rp[v]))],"| sbl same" if ["%d:%d"%v for v in sorted(rp) if (9,35)<=v<=(12,22) and any(t.startswith(st) for t in sk(rp[v]))]==["%d:%d"%v for v in sorted(sbl) if (9,35)<=v<=(12,22) and any(t.startswith(st) for t in sk(sbl[v]))] else "| sbl differs")
print("== marks per planned row: first verse / inside / verse after")
ps={k(x) for x in pm["rp_paragraph_starts"]};ws={k(x) for x in pm["web_paragraph_starts"]};sv={k(x) for x in pm["sbl_variant_sites"]};df={k(x) for x in pm["rp_sbl_differences"]};fn={k(x) for x in pm["web_footnote_verses"]}
SP18=["9:36-9:38","10:1-10:4","10:5-10:10","10:11-10:15","10:16-10:23","10:24-10:31","10:32-10:33","10:34-10:39","10:40-11:1","11:2-11:6","11:7-11:15","11:16-11:19","11:20-11:24","11:25-11:27","11:28-11:30","12:1-12:8","12:9-12:14","12:15-12:21"]
V=sorted(rp); f=lambda S:" ".join("%d:%d"%v for v in S) or "-"
for s in SP18:
    a,b=[tuple(map(int,x.split(":"))) for x in s.split("-")]; m=[v for v in V if a<=v<=b]; nx=V[V.index(b)+1]
    print(s,"| RP",f([v for v in [a] if v in ps]),"/",f([v for v in m[1:] if v in ps]),"/",f([nx] if nx in ps else []),"| WEB",f([v for v in [a] if v in ws]),"/",f([v for v in m[1:] if v in ws]),"/",f([nx] if nx in ws else []),"| signs",f([v for v in m if v in sv]),"| diff",f([v for v in m if v in df]),"| fn",f([v for v in m if v in fn]))
print("== overlap 4:23 / 9:35")
from difflib import SequenceMatcher
for nm,wt in (("rp",rp),("sbl",sbl)):
    a,b=sk(wt[(4,23)]),sk(wt[(9,35)]); m=sum(x.size for x in SequenceMatcher(None,a,b,False).get_matching_blocks()); print(nm,"tokens",len(a),len(b),"shared in order",m)
for r,i,j in [((10,22),9,16),((10,16),1,4),((11,22),0,3),((12,10),17,20),((12,9),1,3),((11,1),16,20),((11,19),-8,-2)]:
    q=sk(" ".join(rp[r].split()[i:j])); o={}
    for nm,wt in (("rp",rp),("sbl",sbl)):
        o[nm]=["%d:%d"%v for v in sorted(wt) for t in [sk(wt[v])] if any(t[x:x+len(q)]==q for x in range(len(t)))]
    print(r," ".join(q),o)
print("second person plural pronouns by verse, 10:16-10:34:",{"%d:%d"%v:[t for t in sk(rp[v]) if t in ("υμας","υμιν","υμων","υμεις")] for v in sorted(rp) if (10,16)<=v<=(10,42)})
print("== names")
for st in ("χοραζ","βηθσαιδ","καπερναουμ","καφαρναουμ","συμβουλ"):
    print(st,"rp",["%d:%d"%v for v in sorted(rp) if any(t.startswith(st) for t in sk(rp[v]))],"sbl",["%d:%d"%v for v in sorted(sbl) if any(t.startswith(st) for t in sk(sbl[v]))])
