import json, sys
from collections import Counter
B = {k[-3:]: v for k, v in json.load(open(sys.argv[1], encoding="utf-8")).items()}; A = {k[-3:]: v for k, v in json.load(open(sys.argv[2], encoding="utf-8")).items()}; C = json.load(open(sys.argv[3], encoding="utf-8"))["corrections"]
F = ("reason", "story", "would_change_it", "still_open"); diff = {d: [f for f in F if A[d][f] != B[d][f] or A[d]["sources"].get(f) != B[d]["sources"].get(f)] for d in A}
print("changed decisions", sum(bool(v) for v in diff.values()), Counter(f for v in diff.values() for f in v))
t = [d for d in A if A[d]["would_change_it"] != B[d]["would_change_it"]]; print("wci text changed", len(t), "cite N", sum(any("N" in q for q in A[d]["sources"]["would_change_it"]) for d in t), "no N:", [d for d in t if not any("N" in q for q in A[d]["sources"]["would_change_it"])][:12])
rw = [c for c in C if not c.get("after_last")]; print("v10 rewordings", len(rw), "in", len({c["decision"] for c in rw}), "decisions; all", len(C), "in", len({c["decision"] for c in C}))
