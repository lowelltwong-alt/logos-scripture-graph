import sys; sys.path.insert(0, sys.argv[1]); from story_facts import *
cl = lambda x: re.sub(r" ?\((?:INFERRED|EXTRACTED|RP|WEB|SBLGNT|MEASURED)\)|(?:rp|web|sbl):Luke\.", "", x)
print(list(V["RS"]["034"]))
for i, pat in (("034", "confiden|medium|low"), ("079", "confiden|medium|low"), ("127", "weak")):
    for w in V:
        for f, t in V[w][i].items():
            for m in list(re.finditer(pat, json.dumps(t, ensure_ascii=False)))[:2]: print(i, w, f, json.dumps(t, ensure_ascii=False)[max(0, m.start() - 170):m.end() + 130])
for i in ("045", "063", "046"): print(i, cl(R[i]["strongest_rejected_alternative"])[:900], "\n")
print("BOTH-CLAIMS")
n = 0
for i, e in D.items():
    for s in re.split(r"(?<=[.?!])\s+", e["story"]):
        if re.search(r"\b[Bb]oth (?:blind |full )?(?:readers|of them|had|kept|agreed|named|noted|said|found|called|asked|later)\b|\bthey both\b", s) and re.search(r"named|noted|said|found|because|asked|agreed|weigh|held|thought|gave|point", s) : n += 1; print(i, s[:250])
print(n)
