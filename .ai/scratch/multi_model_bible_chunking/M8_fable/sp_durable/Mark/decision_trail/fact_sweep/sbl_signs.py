"""SBLGNT signs in Mark: every sign character by verse, and pairs that open in one verse and close in another. Then every sentence of the rows, the records and the plan that speaks of signs."""
import json,re
from pathlib import Path
T={}
for l in Path("Mark/Mark_sbl.txt").read_text(encoding="utf-8").split("\n"):
    m=re.match(r"(?:Mark\.|Mark |MRK )?(\d+)[.:](\d+)[\t |:]+(.*\S)",l)
    if m: T[(int(m[1]),int(m[2]))]=m[3]
SG="⸀⸁⸂⸃⸄⸅⟦⟧[]"; per={v:[c for c in x if c in SG] for v,x in T.items()}; per={v:s for v,s in per.items() if s}
print(len(T),"verses;",len(per),"with a sign printed in them;",{c:sum(s.count(c) for s in per.values()) for c in SG})
op=None; cross=[]
for v in sorted(T):
    for c in T[v]:
        if c in "⸂⸄": 
            if op: print("opened twice",op,v)
            op=(v,c)
        if c in "⸃⸅":
            if not op: print("closed without opening",v)
            elif op[0]!=v: cross.append((op[0],v))
            op=None
print("pairs that cross a verse end:",cross)
inside={w for a,b in cross for w in sorted(T) if a<w<b}; print("verses wholly inside such a pair, with no sign of their own:",sorted(w for w in inside if w not in per))
X=re.compile(r"\bsigns?\b|\bsigl|critical mark|\bbracket|⸀|⸂",re.I)
R=[json.loads(x) for x in open("Mark/review/r1/fix_out_v2/rows_fixed.jsonl",encoding="utf-8")]
def leaves(x,p=""):
    if isinstance(x,dict):
        for k,v in x.items(): yield from leaves(v,p+"/"+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): yield from leaves(v,p+"/%d"%i)
    elif isinstance(x,str): yield p,x
r=next(r for r in R if r["decision_id"]=="W4-014")
for p,x in leaves(r):
    for s in re.split(r"(?<=[.;)])\s+(?=[A-Z])",x):
        if re.search(r"7:2[12]|sbl:Mark\.7\.2[12]|\bsigns?\b|apparatus|sigl",s): print("W4-014",p,"|",s[:500])
n=0
for r in R:
    for p,x in leaves(r):
        for s in re.split(r"(?<=[.;)])\s+(?=[A-Z])",x):
            if re.search(r"apparatus|sigl|critical (?:mark|sign)|text-critical|\bsign sites?|verses? (?:with|that carry|carrying) (?:a )?(?:sign|mark)",s,re.I): n+=1; print(r["decision_id"],p,"|",s[:260]) if n<14 else None
print(n,"sentences on signs in the rows")

# every row's own list of sign verses against the text
c=lambda q:tuple(map(int,q.split(".")[1:])); ok=bad=none=0
for r in R:
    a,b=(c(x) for x in r["span"].split("-")); real={v for v in per if a<=v<=b}; got=set(); sent=[]
    for p,x in leaves(r):
        for s in re.split(r"(?<=[.;)])\s+(?=[A-Z])",x):
            if re.search(r"SBLGNT.{0,60}\bsigns?\b|\bsigns?\b.{0,60}SBLGNT|sign sites",s): 
                sent.append(s); part=re.split(r"\b(?:and prints|without (?:one|a sign|any)|no critical sign|reads alike|has none|, and \d+:\d+ reads)",s)[0]
                for ch,x1,y1 in re.findall(r"(\d+):(\d+)(?:-(\d+))?",part): got|={(int(ch),n) for n in range(int(x1),int(y1 or x1)+1)}
    if not sent: none+=1; continue
    if got==real: ok+=1
    else: bad+=1; print(r["decision_id"],"listed not real",sorted(got-real),"real not listed",sorted(real-got),"|"," / ".join(sent)[:230])
print("rows whose list agrees",ok,"differs",bad,"no such sentence",none)
