# transliteration-keyed slicer: Greek is never typed; a macro names words by plain-letter spelling and the bytes come from the witness
import sys,re,unicodedata
T="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Matt/tools"
sys.path.insert(0,T)
import matt_lib as R
w=R.load_witnesses(); RP,SB,WE=w["rp"],w["sbl"],w["web"]
M={0x3b1:"a",0x3b2:"b",0x3b3:"g",0x3b4:"d",0x3b5:"e",0x3b6:"z",0x3b7:"e",0x3b8:"th",0x3b9:"i",0x3ba:"k",0x3bb:"l",0x3bc:"m",0x3bd:"n",0x3be:"x",0x3bf:"o",0x3c0:"p",0x3c1:"r",0x3c2:"s",0x3c3:"s",0x3c4:"t",0x3c5:"u",0x3c6:"ph",0x3c7:"ch",0x3c8:"ps",0x3c9:"o"}
def tr(t): return "".join(M.get(ord(c),"") for c in unicodedata.normalize("NFD",t).lower())
def cut(txt,key,fn,where):
    toks=[(m[0],m.start(),m.end()) for m in re.finditer(r"\S+",txt)]
    k=key.split(); f=[fn(t) for t,_,_ in toks]
    f=[(i,x) for i,x in enumerate(f) if x]
    hits=[i for i in range(len(f)-len(k)+1) if [x for _,x in f[i:i+len(k)]]==k]
    if not hits: raise SystemExit("NO SLICE %s | %s"%(where,key))
    a,b=toks[f[hits[0]][0]][1],toks[f[hits[0]+len(k)-1][0]][2]
    return txt[a:b].rstrip(" ,.;:\u00b7\u0387\u037e!?\u2014")
def wfn(t): return re.sub(r"[^a-z0-9']","",t.replace("\u2019","'").lower().replace("[fn]",""))
def g(c,v,key,f): return cut(f[(c,v)],key,tr,"%d:%d"%(c,v))
def e(c,v,key):
    s=cut(WE[(c,v)]," ".join(wfn(x) for x in key.split()),wfn,"web %d:%d"%(c,v))
    s=re.sub(r"[ .,;:]*\[fn\]$","",s).strip("\u201c\u201d\u2018"); assert "[fn]" not in s,(c,v,key)
    if s.endswith("\u2019") : s=s[:-1].rstrip(",.;")
    return s
def sweep(q):
    s=R.skeleton(q).split(); o=[]
    for f in (RP,SB):
        L=[]
        for x,t in f.items():
            k=R.skeleton(t).split(); n=sum(k[i:i+len(s)]==s for i in range(len(k)-len(s)+1))
            if n: L.append("%d:%d"%x+("x%d"%n if n>1 else ""))
        o.append(" ".join(L))
    return o
