"""Compare two final_check reports: verdicts per part, and warnings/problems added or removed. usage: cmp_final.py A B"""
import json, sys
a, b = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:3])
print("verdict", a["verdict"], "->", b["verdict"], "| validator same", a["validator_sha256"] == b["validator_sha256"], "| ruled same", a["ruled_sha256"] == b["ruled_sha256"], "| owner same", a["owner_exception_sha256"] == b["owner_exception_sha256"])
for k in sorted(set(a["parts"]) | set(b["parts"])):
    x, y = a["parts"].get(k, {}), b["parts"].get(k, {})
    for f in ("problems", "warnings"):
        A, B = set(x.get(f, [])), set(y.get(f, []))
        if A != B: print(k, f, "removed", sorted(A - B)[:3], "added", sorted(B - A)[:3])
    if x.get("verdict") != y.get("verdict"): print(k, "verdict", x.get("verdict"), "->", y.get("verdict"))
