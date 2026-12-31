import sys; sys.path.insert(0, sys.argv[1]); from story_facts import *
c = collections.Counter()
for i, e in D.items():
    n = bool(re.match(r"(?i)(nothing|no\b|none)", e["still_open"])); c[n] += 1; u = {w: near(w, i) for w in V}; st = e["story"] + " " + e["still_open"]
    P = []
    if n and Q[i]: P.append("sent on: " + ",".join(x["id"] for x in Q[i]))
    if n and R[i]["confidence"] not in ("high",): P.append("conf " + R[i]["confidence"])
    if any(u.values()) and "unsure" not in st and "either way" not in st: P.append("unsure not told %s" % u)
    if P: print(i, E[i], P, "| OPEN:", e["still_open"][:150]) 
print(c)
