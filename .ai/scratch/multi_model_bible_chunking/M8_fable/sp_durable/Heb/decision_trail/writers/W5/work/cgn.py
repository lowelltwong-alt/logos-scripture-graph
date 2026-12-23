import re,sys
W=sys.argv[1]
def parse(v):
    out={"rp":[],"sbl":[]};side=None
    for l in open(f"{W}/lex_v_{v}.txt",encoding="utf-8").read().splitlines():
        m=re.match(r"== (rp|sbl)",l)
        if m: side=m.group(1); continue
        m=re.match(r"\[\d+\] (\S+) \|(.*)",l)
        if m and side:
            g={k:(re.search(k+r"=(\w+)",m.group(2)) or [None,None])[1] for k in("case","number","gender")}
            w=re.sub(r"[^\w]","",m.group(1)); out[side].append((w,{k:(x or "").lower() for k,x in g.items()}))
    return out
for v in sys.argv[2:]:
    o=parse(v); import difflib
    a=[w for w,_ in o["rp"]]; b=[w for w,_ in o["sbl"]]
    for tag in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for i in range(tag.size):
            x=o["rp"][tag.a+i]; y=o["sbl"][tag.b+i]
            if x[1]!=y[1] and any(x[1][k] and y[1][k] and x[1][k]!=y[1][k] for k in x[1]): print(v,x[0],x[1],y[1])
