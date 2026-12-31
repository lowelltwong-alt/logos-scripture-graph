"""Measured largest context of the one-part readers against their share's size and number of passages. usage: peak_fit.py PK5 PK6 PK7 (from SP)"""
import json, sys, statistics as st
from pathlib import Path
P5, P6, P7 = map(Path, sys.argv[1:4])
def size(p, n): return sum(len((p / ("Q%02d_%s.md" % (n, x))).read_text(encoding="utf-8")) for x in ("records", "reasons"))
def nd(p, k): t = json.loads((p / ("todo_%s.json" % k)).read_text(encoding="utf-8")); return len(t.get("decisions") or t.get("todo") or t.get("ids") or [])
runs = [("K17", 14, 147258), ("K18", 16, 147834), ("K19", 18, 144673), ("K20", 19, 140622), ("K21", 22, 144415), ("K22", 25, 158138), ("K23", 26, 156605), ("K24", 27, 152161)]
if len(sys.argv) > 4: runs += [(a.split("=")[0], int(a.split("=")[1]), int(a.split("=")[2])) for a in sys.argv[4:]]
xs, ys = [], []
for k, n, pk in runs:
    s = size(P6 if k == "K24" else P5, n); xs.append(s); ys.append(pk); print(k, "part", n, "chars", s, "passages", nd(P6 if k == "K24" else P5, k), "peak", pk)
mx, my = st.mean(xs), st.mean(ys); b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs); res = [y - (my + b * (x - mx)) for x, y in zip(xs, ys)]
print("mean chars %d mean peak %d slope %.3f tok/char resid sd %d" % (mx, my, b, (sum(r * r for r in res) / (len(res) - 2)) ** .5), "peak sd %d" % st.stdev(ys))
f = 1 / 2.27; r2 = [y - f * x for x, y in zip(xs, ys)]; print("with the measured 1/2.27 tok/char: rest mean %d sd %d" % (st.mean(r2), st.stdev(r2)))
for nm, p, n, k in (("v5 K30", P5, 33, "K30"), ("v6 K32", P6, 35, "K32"), ("v7 K30", P7, 33, "K30"), ("v7 K32", P7, 35, "K32")):
    s = size(p, n); e = st.mean(r2) + f * s; print(nm, "part", n, "chars", s, "passages", nd(p, k), "expected peak %d" % e, "room to 165000: %d (%.1f sd)" % (165000 - e, (165000 - e) / st.stdev(r2)))
for n, k in ((30, "K27"), (31, "K28"), (32, "K29"), (34, "K31")): s = size(P5, n); print("v5", k, n, s, "expected %d" % (st.mean(r2) + f * s))
