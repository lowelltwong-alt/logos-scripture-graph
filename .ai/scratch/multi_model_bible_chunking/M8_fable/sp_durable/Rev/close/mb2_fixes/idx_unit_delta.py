"""For given units, list index steps present in the new index and not in the old (by a stable step key). usage: OLD NEW UNIT..."""
import json, sys
def load(p): return {json.loads(l)["decision_id"]: json.loads(l) for l in open(p, encoding="utf-8")}
o, n = load(sys.argv[1]), load(sys.argv[2])
for u in sys.argv[3:]:
    a, b = o[u], n[u]
    print("==", u, "| keys differing:", [k for k in b if a.get(k) != b.get(k)][:12])
    sa = a.get("steps") or a.get("trail") or []; sb = b.get("steps") or b.get("trail") or []
    ka = {json.dumps(s, sort_keys=True, ensure_ascii=False) for s in sa}
    for s in sb:
        if json.dumps(s, sort_keys=True, ensure_ascii=False) not in ka: print("   NEW:", json.dumps(s, ensure_ascii=False)[:420])
    for k in ("hard", "hardness", "open_items", "score", "rank", "why_hard"):
        if k in b and a.get(k) != b.get(k): print("   ", k, json.dumps(a.get(k), ensure_ascii=False)[:150], "->", json.dumps(b.get(k), ensure_ascii=False)[:150])
