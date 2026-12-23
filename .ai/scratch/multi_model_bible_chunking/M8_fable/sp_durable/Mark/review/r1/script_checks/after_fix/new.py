import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); A, B, k = sys.argv[1:4]; a = json.load(open(A, encoding="utf-8")); b = json.load(open(B, encoding="utf-8")); g = lambda o: o.get("s") or o.get("sentence") or o.get("statement")
old = {g(o) for o in a}; n = 0; z = lambda s: re.sub(r"\s*\((INFERRED|EXTRACTED|MEASURED|REPORTED|ASSUMED)[^)]*\)", "", s)
for o in b:
    if g(o) in old: continue
    n += 1; W = sorted(o.get("words") or [], key=lambda x: x[1]); print(o.get("row"), (o.get("field") or "")[:6], o.get("k") or o.get("cls") or o.get("class") or "", "FLAG " + "; ".join(o["flags"]) if o.get("flags") else "", "|", z(g(o))[:int(k)], "|", " / ".join("%s RP%d[%s]" % (x, c, y[:70]) for x, c, y, *_ in W[:3]))
print(n, "new of", len(b), "old", len(a))
