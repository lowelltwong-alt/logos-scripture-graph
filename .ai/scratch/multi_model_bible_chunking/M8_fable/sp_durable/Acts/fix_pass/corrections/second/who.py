"""For each fault of the wording check: does a reader's own fix hold the faulty words? usage: who.py CHECK.json FINDINGS.json OLD.json NEW.json"""
import json, sys
E, F, O, N = [json.load(open(p, encoding="utf-8")) for p in sys.argv[1:5]]; fs = F["findings"] if isinstance(F, dict) else F
def leaves(x, at=""):
    if isinstance(x, dict): return {k: v for a, b in x.items() for k, v in leaves(b, at + "/" + a).items()}
    if isinstance(x, list): return {k: v for i, b in enumerate(x) for k, v in leaves(b, at + "/%d" % i).items()}
    return {at: x}
ent = lambda d: {e["decision_id"]: e for e in (d["entries"] if "entries" in d else d["disputes"])}
o, n = ent(O), ent(N)
for f in E["faults"]:
    u = f["decision_id"]; print("== n", f["n"], u, f["kind"])
    for k, v in leaves(n[u]).items():
        if isinstance(v, str) and f["old"] in v: print("   stands in", k, v.count(f["old"]), "| in the record as read:", f["old"] in str(leaves(o[u]).get(k)))
    for x in fs:
        if x["decision_id"] == u: print("   ", x["id"], x["where"], [(y["old"][:160], y["new"][:200]) for y in x["fixes"]])
