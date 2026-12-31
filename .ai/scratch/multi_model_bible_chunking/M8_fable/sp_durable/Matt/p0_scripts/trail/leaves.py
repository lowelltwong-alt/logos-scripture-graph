"""every leaf that differs between two disputes records. usage: leaves.py OLD NEW"""
import json, sys
def flat(v, p=""):
    if isinstance(v, dict):
        for k, w in v.items(): yield from flat(w, p + "/" + str(k))
        if not v: yield p, {}
    elif isinstance(v, list):
        for i, w in enumerate(v): yield from flat(w, p + "/" + str(i))
        if not v: yield p, []
    else: yield p, v
def load(p):
    d = json.load(open(p, encoding="utf-8")); e = {x["decision_id"]: x for x in d.pop("entries")}
    return dict(list(flat(d)) + [q for k, x in e.items() for q in flat(x, k)])
a, b = load(sys.argv[1]), load(sys.argv[2]); W = 110
print("leaves", len(a), len(b))
def cut(x, y):
    x, y = str(x), str(y); i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y))); s = max(0, i - 40)
    return x[s:s + W], y[s:s + W]
for k in list(a) + [k for k in b if k not in a]:
    if a.get(k, None) != b.get(k, None) or (k in a) != (k in b):
        if k.endswith("story_by"): print("*", k, "(changed; not printed)", len(str(a.get(k))), len(str(b.get(k)))); continue
        o, n = cut(a.get(k, "<absent>"), b.get(k, "<absent>")); print("*", k, "\n    old:", o, "\n    new:", n)
