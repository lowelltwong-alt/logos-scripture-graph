"""Decision numbers per kind and mark in a batch inventory. usage: inv_ids.py INVENTORY.json"""
import json, sys, collections
d = json.load(open(sys.argv[1], encoding="utf-8")); c = collections.defaultdict(list)
for i in d["items"]: c["%s %s" % (i["kind"], i["mark"])].append((i["decision_id"] or "?")[-3:])
for k, v in sorted(c.items()): print("%s (%d): %s" % (k, len(v), " ".join(v)))
print("distinct decisions with any item:", len({i["decision_id"] for i in d["items"]}))
