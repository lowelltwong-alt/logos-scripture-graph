import collections, glob, json, re, sys
D = "Mark/review/r1/reader_F/"; keys = collections.defaultdict(collections.Counter); val = collections.defaultdict(collections.Counter); ln = {}
for i in range(1, 12):
    d = json.load(open(D + "R%02d.json" % i, encoding="utf-8")); V = d if isinstance(d, list) else d.get("rows") or d.get("verdicts") or next(v for v in d.values() if isinstance(v, list))
    top = [] if isinstance(d, list) else sorted(k for k in d); g = "1-8" if i < 9 else "9-11"; w = []
    for r in V:
        keys[g][tuple(sorted(r))] += 1
        for k, v in r.items():
            if isinstance(v, str) and len(v) < 28 and not re.match(r"W\d", v): val[k][(g, v)] += 1
            if isinstance(v, str) and len(v) >= 28: w.append(len(v.split()))
    ln[i] = (len(V), round(sum(w) / max(1, len(w))), min(w or [0]), top)
for g in keys: print(g, len(keys[g]), "field sets"); [print("   ", n, k) for k, n in keys[g].most_common(5)]
for k, c in val.items():
    x = {v for g, v in c if g == "1-8"}; y = {v for g, v in c if g == "9-11"}
    if len(x | y) < 15: print(k, "| 1-8:", {v: n for (g, v), n in c.items() if g == "1-8"}, "| 9-11:", {v: n for (g, v), n in c.items() if g != "1-8"}, "| new values in 9-11:", sorted(y - x))
for i, x in ln.items(): print(i, "rows %d mean words %d shortest %d" % x[:3], x[3])
