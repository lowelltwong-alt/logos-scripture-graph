import re,sys
W=sys.argv[1]
for v in sys.argv[2:]:
    t=open(f"{W}/lex_v_{v}.txt",encoding="utf-8").read()
    side=None; out={"rp":[],"sbl":[]}
    for l in t.splitlines():
        m=re.match(r"== (rp|sbl)",l)
        if m: side=m.group(1); continue
        m=re.match(r"\[\d+\] (\S+) \|.*?strongs (\S+).*?\| (\S+) =",l)
        if m and side: out[side].append(f"{m.group(1)} {m.group(2)} {m.group(3)}")
        elif side and l.startswith("["): out[side].append("RAW:"+l[:200])
    print("##",v); print(" RP:", " ; ".join(out["rp"])); 
