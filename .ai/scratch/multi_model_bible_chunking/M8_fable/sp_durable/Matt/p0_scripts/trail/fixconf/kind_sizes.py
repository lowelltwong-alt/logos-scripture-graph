"""Chars by kind and by E class in items.json (now / witness), and for S the chars of facts repeated within one decision. usage: kind_sizes.py ITEMS"""
import collections, json, sys
I = json.load(open(sys.argv[1], encoding="utf-8")); c = collections.Counter(); w = collections.Counter(); seen = collections.defaultdict(set); rep = 0
for x in I:
    k = x["kind"] + (":" + x["where"].split(":")[0] if x["kind"] == "E" else ""); c[k] += len(x["now"]); w[k] += sum(map(len, x["witness"]))
    if x["kind"] == "S":
        for f in x["witness"]:
            if f in seen[x["decision"]]: rep += len(f)
            seen[x["decision"]].add(f)
for k in sorted(c): print(k, "now", c[k], "witness", w[k])
print("S facts repeated within a decision:", rep)
