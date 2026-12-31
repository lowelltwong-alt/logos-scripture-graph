"""Sentences of an entry's positions/ruling/story containing a string, with their field path (cut W); and an addendum item's order (cut W). usage: sent_with.py DISPUTES DEC STRING W [ADDENDUM ID]"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); E = [e for e in json.load(open(sys.argv[1], encoding="utf-8"))["entries"] if e["decision_id"].endswith(sys.argv[2])][0]; s, w = sys.argv[3], int(sys.argv[4])
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "." + k)
    elif isinstance(o, list):
        for j, v in enumerate(o): yield from walk(v, p + "[%d]" % j)
    elif isinstance(o, str): yield p, o
for p, t in walk(E):
    for z in re.split(r"(?<=[.;])\s+(?=[A-Z\[])", t):
        if s in z: print(p.lstrip("."), "|", z[:w])
if len(sys.argv) > 6:
    for l in open(sys.argv[5], encoding="utf-8"):
        x = json.loads(l)
        if x["id"] == sys.argv[6]: print("==", x["id"], x["order"][:w])
