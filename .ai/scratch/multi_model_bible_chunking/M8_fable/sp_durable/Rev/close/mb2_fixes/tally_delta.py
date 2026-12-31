"""Tally every low-cardinality scalar field (<= 12 values) per record type in two atlas dimension files and print the tallies that differ.
Also record counts per type and per kind. usage: OLD NEW OUT_JSON"""
import json, sys, collections
def tallies(p):
    T, vals = collections.Counter(), collections.defaultdict(set)
    recs = [json.loads(l) for l in open(p, encoding="utf-8")]
    for r in recs:
        t = r.get("record"); T[(t, "#records", "")] += 1
        def walk(x, path):
            if isinstance(x, dict):
                for k, v in x.items(): walk(v, path + "/" + k)
            elif isinstance(x, (str, bool, int)) and not isinstance(x, float):
                vals[(t, path)].add(json.dumps(x)); T[(t, path, json.dumps(x))] += 1
            elif isinstance(x, list):
                T[(t, path + "#len", str(len(x)))] += 1
        walk(r, "")
    keep = {k for k, v in vals.items() if len(v) <= 12}
    return {k: c for k, c in T.items() if k[1] == "#records" or (k[0], k[1]) in keep}
o, n = tallies(sys.argv[1]), tallies(sys.argv[2])
diff = sorted(("|".join(k), o.get(k, 0), n.get(k, 0)) for k in set(o) | set(n) if o.get(k, 0) != n.get(k, 0) and not k[1].endswith("#len"))
json.dump(diff, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
for d in diff: print("%-110s %5d -> %5d" % d)
