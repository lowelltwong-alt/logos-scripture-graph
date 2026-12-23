import os
W=os.path.dirname(os.path.abspath(__file__)); p=os.path.join(W,"own.py"); t=open(p,encoding="utf-8").read()
a='V=lambda t,c:'
assert t.count(a)==1
t=t.replace(a,'''WB={}; _c=0; _v=None
for _l in web.splitlines():
    _m=re.match(r"===== HEBREWS (\\d+)",_l)
    if _m: _c=int(_m.group(1)); _v=None; continue
    _m=re.match(r"\\[v\\] (\\d+) ?(.*)",_l)
    if _m: _v="%d.%s"%(_c,_m.group(1)); WB[_v]=_m.group(2)
    elif _v: WB[_v]+=" "+_l
'''+a)
b='w=V(web,last).rstrip(" \\"\'\\u201d\\u2019")'
assert t.count(b)==1
t=t.replace(b,'w=WB[last].replace("\\u00b6","").rstrip(" \\"\'\\u201d\\u2019")')
t+='''
CONN={heb for heb in ()}
def bare(x):
    import unicodedata as u
    return re.sub(r"[^\\u03b1-\\u03c9]","","".join(c for c in u.normalize("NFD",x.lower()) if not u.combining(c)))
names={bare(V(rp,c).split()[i]) for c,i in (("11.1",1),("12.3",1),("12.1",0),("12.12",0),("12.5",0),("11.19",9))}
for c in ("12.4","12.14"):
    print("connectives (words sliced from 11.1 12.3 12.1 12.12 12.5 11.19) at head of",c,[w for w in V(rp,c).split()[:3] if bare(w) in names],"SBL",[w for w in V(sb,c).split()[:3] if bare(w) in names])
print("verse ends",{r["span"].split("-Heb.")[1]:WB[r["span"].split("-Heb.")[1]].replace("\\u00b6","").rstrip()[-1] for r in rows})
'''
t=t.replace("CONN={heb for heb in ()}\n","")
open(p,"w",encoding="utf-8",newline="\n").write(t)
