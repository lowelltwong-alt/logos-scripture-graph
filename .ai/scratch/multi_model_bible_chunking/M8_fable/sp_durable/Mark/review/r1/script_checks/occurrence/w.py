import sys
src = open(__file__.replace("w.py", "test.py"), encoding="utf-8").read().split("C = json.load(open(sys.argv[3]")[0]; A = sys.argv[3:]; exec(src)
fmt = lambda V: " ".join("%d:%d%s" % (*v, "x%d" % c if c > 1 else "") for v, c in sorted(collections.Counter(V).items()))
LEX = {}
for w in D:
    for v in D[w]:
        for t, g in D[w][v]:
            for k in g: LEX.setdefault(k, set()).add(t)
for x in A:
    if x.startswith("G"): a, b = occ["rp"][x], occ["sbl"][x]; print(x, "/".join(sorted(LEX.get(x, []))[:3]), "RP", len(a), "in", len(set(a)), "v [%s]" % fmt(a), "| SBL", len(b), "in", len(set(b)), "v" + (" same" if a == b else " [%s]" % fmt(b)))
    else:  # a stem or phrase; * at the end or start = open
        if "*" in x:
            s = sk(x); m = lambda t: t.startswith(s) if x.endswith("*") and not x.startswith("*") else t.endswith(s) if not x.endswith("*") else s in t
            H = {w: [v for v in sorted(D[w]) for t, _ in D[w][v] if m(t)] for w in D}
        else: H = {w: phrase(w, x) for w in D}
        print(x, *["%s %d in %d v [%s]" % (w.upper(), len(H[w]), len(set(H[w])), fmt(H[w])) for w in D])
