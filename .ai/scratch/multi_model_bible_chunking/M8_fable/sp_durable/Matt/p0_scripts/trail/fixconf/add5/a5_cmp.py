"""Compare two addendum files item by item, ignoring source.entries.sha256; print which keys differ. usage: a5_cmp.py A B"""
import json, sys
a, b = ([json.loads(l) for l in open(p, encoding="utf-8")] for p in sys.argv[1:3]); assert [x["id"] for x in a] == [x["id"] for x in b]
for x, y in zip(a, b):
    d = [k for k in set(x) | set(y) if x.get(k) != y.get(k)]
    if d == ["source"]:
        sx, sy = dict(x["source"]), dict(y["source"]); ex, ey = sx.pop("entries", None), sy.pop("entries", None); d = ["source.entries.sha256"] if sx == sy and ex and ey and ex["path"] == ey["path"] else ["source"]
    print(x["id"], d)
