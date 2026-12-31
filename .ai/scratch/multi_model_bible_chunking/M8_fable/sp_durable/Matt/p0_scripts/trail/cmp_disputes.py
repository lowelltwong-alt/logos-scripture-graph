"""Compare two disputes.json files: top-level keys that differ (records sub-keys listed), and per entry the fields that differ, counted; a few examples.
usage: cmp_disputes.py A B [N]"""
import json, sys, collections
a, b = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:3]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 3
for k in sorted(set(a) | set(b)):
    if k == "entries": continue
    if a.get(k) != b.get(k):
        if isinstance(a.get(k), dict) and isinstance(b.get(k), dict): print("top", k, [s for s in sorted(set(a[k]) | set(b[k])) if a[k].get(s) != b[k].get(s)])
        else: print("top", k, str(a.get(k))[:120], "|", str(b.get(k))[:120])
A, B = ({e["decision_id"]: e for e in d["entries"]} for d in (a, b)); c = collections.Counter(); ex = []
for u in sorted(set(A) | set(B)):
    x, y = A.get(u, {}), B.get(u, {})
    for f in sorted(set(x) | set(y)):
        if x.get(f) != y.get(f):
            c[f] += 1
            if len(ex) < n: ex.append((u, f, json.dumps(x.get(f), ensure_ascii=False)[:200], json.dumps(y.get(f), ensure_ascii=False)[:200]))
print("fields differing (entries):", dict(c))
for e in ex: print(e)
