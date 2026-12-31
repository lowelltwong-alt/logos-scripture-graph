"""Compare two FIX_LIST files item by item (by n): items only in one, and per field the items whose value differs (first 12 with old -> new). usage: fl_diff.py A B"""
import json, sys, collections
sys.stdout.reconfigure(encoding="utf-8"); A, B = ({x["n"]: x for x in json.load(open(f, encoding="utf-8"))["items"]} for f in sys.argv[1:3])
print("only A", sorted(set(A) - set(B)), "only B", sorted(set(B) - set(A)), "| top keys A", list(json.load(open(sys.argv[1], encoding="utf-8")))[:8])
C = collections.defaultdict(list)
for n in sorted(set(A) & set(B)):
    for k in set(A[n]) | set(B[n]):
        if A[n].get(k) != B[n].get(k): C[k].append((n, str(A[n].get(k))[:50], str(B[n].get(k))[:50]))
for k, v in C.items(): print(k, len(v), v[:12])
