import re,sys
W=sys.argv[1]; side=sys.argv[2]; vs=sys.argv[3:]
for v in vs:
    t=open(W+"/lex_v_%s.txt"%v,encoding="utf-8").read()
    secs=re.split(r"^== (\w+):",t,flags=re.M)
    d={secs[i]:secs[i+1] for i in range(1,len(secs),2)}
    s=d.get(side,""); out=[]
    L=s.split("\n")
    for i,l in enumerate(L):
        m=re.match(r"\[\d+\] (\S+) .*?strongs (\S+)",l)
        if m:
            p=re.search(r"\| ([A-Z0-9-]+)(?: =|\s*\[|$| \|)",l[m.end():]); g=re.search(r"gloss: (.*?) \[",L[i+1]) if i+1<len(L) else None
            w=m.group(1); 
            code=p.group(1) if p else "?"
            if code[:2] in ("T-",): continue
            out.append(f"{w} {m.group(2)} {code} «{(g.group(1) if g else '')[:38]}»")
        elif l.strip() and not l.strip().startswith("gloss"): out.append("!"+l.strip()[:200])
    print(v,side,"; ".join(out))
