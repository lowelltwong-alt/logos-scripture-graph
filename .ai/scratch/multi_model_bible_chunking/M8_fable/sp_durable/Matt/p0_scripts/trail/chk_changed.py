"""Does changed.json match what differs from the story as it stood? usage: chk_changed.py BEFORE.json CHANGED.json S*.json"""
import json, sys
B = {k[-3:]: v for k, v in json.load(open(sys.argv[1], encoding="utf-8")).items()}; C = {k[-3:]: v for k, v in json.load(open(sys.argv[2], encoding="utf-8")).items()}; A = {}
for f in sys.argv[3:]: A.update({k[-3:]: v for k, v in json.load(open(f, encoding="utf-8")).items()})
F = ("reason", "story", "would_change_it", "still_open"); E8 = {"008", "014", "069", "120", "021", "053", "093", "128", "162", "197", "210"}
diff = {d: [f for f in F if A[d][f] != B[d][f] or A[d]["sources"].get(f) != B[d]["sources"].get(f)] for d in A}
un = {d: v for d, v in diff.items() if v and d not in C}; ov = {d: (C[d]["fields"], diff[d]) for d in C if set(C[d]["fields"]) != set(diff.get(d, []))}
print("decisions", len(A), "| differ", sum(bool(v) for v in diff.values()), "| listed changed", len(C)); print("differ but not listed", un); print("listed fields != differing fields", ov)
from collections import Counter; print("fields changed", Counter(f for v in diff.values() for f in v)); print("E8 ids here", {d: diff[d] for d in sorted(E8 & set(A))})
