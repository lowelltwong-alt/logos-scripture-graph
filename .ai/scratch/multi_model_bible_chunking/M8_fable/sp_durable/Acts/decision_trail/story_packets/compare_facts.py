"""Compare two facts files entry by entry: list each decision id whose entry changed, which top-level fields changed, and for positions which 'who'
changed. Also compare two share files block by block (## headings). usage: compare_facts.py OLD.json NEW.json [OLD_SHARE.md NEW_SHARE.md]"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
a, b = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:3])
for k in ("rows_file", "rows_sha256", "trail"):
    if a.get(k) != b.get(k): print("HEAD differs:", k)
A, B = ({e["decision_id"]: e for e in x["entries"]} for x in (a, b))
print("ids equal:", list(A) == list(B), len(A), len(B))
for d in A:
    if A[d] == B.get(d): continue
    fs = [f for f in set(A[d]) | set(B[d]) if A[d].get(f) != B[d].get(f)]
    who = [p["who"][:40] for p, q in zip(A[d].get("positions", []), B[d].get("positions", [])) if p != q] if "positions" in fs else []
    print("CHANGED", d, fs, who, "| positions count", len(A[d].get("positions", [])), len(B[d].get("positions", [])))
if len(sys.argv) > 4:
    def blocks(p):
        t = open(p, encoding="utf-8").read(); return {m.group(1): m.group(0) for m in re.finditer(r"^## (M8-Acts-\d{3}) .*?(?=^## |\Z)", t, re.S | re.M)}, t.split("\n", 1)[0]
    (x, hx), (y, hy) = blocks(sys.argv[3]), blocks(sys.argv[4])
    print("share heads equal:", hx == hy, "| block ids equal:", list(x) == list(y), len(x), len(y))
    print("share blocks changed:", [d for d in x if x[d] != y.get(d)])
