"""Two disputes records: top-level keys that differ (with the differing leaf paths, first 6), entries that differ (ids), and whether the frozen entries still match the freeze file. usage: rec_cmp.py OLD NEW FREEZE"""
import hashlib, json, sys
sys.stdout.reconfigure(encoding="utf-8"); o, n, fz = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:4])
def leaves(x, p=""):
    if isinstance(x, dict): return {k2: v2 for k, v in x.items() for k2, v2 in leaves(v, p + "/" + str(k)).items()}
    if isinstance(x, list): return {k2: v2 for i, v in enumerate(x) for k2, v2 in leaves(v, p + "/" + str(i)).items()}
    return {p: x}
top = [k for k in set(o) | set(n) if k != "entries" and o.get(k) != n.get(k)]
print("top differ", top, [k for k in set(leaves({t: o.get(t) for t in top})) ^ set() if leaves({t: o.get(t) for t in top}).get(k) != leaves({t: n.get(t) for t in top}).get(k)][:6])
E0, E1 = ({e["decision_id"]: e for e in d["entries"]} for d in (o, n)); print("entries differ", [u for u in E0 if E0[u] != E1.get(u)][:10], "only old/new", set(E0) ^ set(E1))
canon = lambda e: hashlib.sha256(json.dumps(e, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()  # noqa: E731
print("frozen", {x["decision_id"][-3:]: canon(E1[x["decision_id"]]) == x["canonical_json_sha256"] for x in fz["entries"]})
