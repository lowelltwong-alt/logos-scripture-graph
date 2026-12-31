"""Leaf differences between two JSON files (path: a | b), at most N. usage: jdiff.py A.json B.json [N]"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
def leaves(x, p=""):
    if isinstance(x, dict): return {k2: v for k, y in x.items() for k2, v in leaves(y, f"{p}/{k}").items()}
    if isinstance(x, list): return {k2: v for i, y in enumerate(x) for k2, v in leaves(y, f"{p}/{i}").items()} or {p: []}
    return {p: x}
a, b = (leaves(json.load(open(f, encoding="utf-8"))) for f in sys.argv[1:3]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 30
d = sorted(k for k in a.keys() | b.keys() if a.get(k, "<absent>") != b.get(k, "<absent>")); print(len(d), "differ")
for k in d[:n]: print(k, "|", repr(a.get(k, "<absent>"))[:90], "|", repr(b.get(k, "<absent>"))[:90])
