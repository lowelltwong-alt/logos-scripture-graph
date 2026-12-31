"""Which identical word do the two editions parse differently at 1:8 and 2:25? Input: lex/verse_1_8.txt, lex/verse_2_25.txt"""
import re
from wit import A
for k in ("1_8","2_25"):
    w=None; d={"rp":[],"sbl":[]}
    for l in open("lex/verse_%s.txt"%k,encoding="utf-8"):
        if l.startswith("== "): w=l[3:].split(":")[0]
        m=re.match(r"\[(\d+)\] (\S+) \|.*?\| ([^|]*?part_of_speech.*)$",l)
        if m:
            f={a.lower():b.lower() for a,b in re.findall(r"(case|number|gender|person|mood)=([^,\[]+?)(?=,| \[|$)",m[3])}
            d[w].append((A.skeleton(m[2]).strip(),m[2],f))
    s=list(d["sbl"])
    for sk,g,f in d["rp"]:
        for i,(sk2,g2,f2) in enumerate(s):
            if sk==sk2:
                bad={x:(f.get(x),f2.get(x)) for x in set(f)&set(f2) if f[x]!=f2[x]}
                if bad: print(k,g,g2,bad)
                s.pop(i); break
