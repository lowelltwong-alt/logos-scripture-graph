"""Fields that differ between two rows files, per decision. usage: rows_diff.py A B"""
import json, sys
A, B = ({json.loads(l)["decision_id"]: json.loads(l) for l in open(p, encoding="utf-8") if l.strip()} for p in sys.argv[1:3])
assert list(A) == list(B), "order or ids differ"
d = {u: [f for f in sorted(set(A[u]) | set(B[u])) if A[u].get(f) != B[u].get(f)] for u in A}; d = {u: v for u, v in d.items() if v}
print(len(d), "rows differ:", {u[-3:]: v for u, v in d.items()})
