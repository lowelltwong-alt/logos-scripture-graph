"""Per-decision lines of a lean measure, by part where given. usage: perdec.py measure.json ID..."""
import json, sys
m = json.load(open(sys.argv[1], encoding="utf-8")); pd = m["per_decision"]
for d in sys.argv[2:]:
    k = next(x for x in (pd if isinstance(pd, dict) else {}) if x.endswith(d)) if isinstance(pd, dict) else None
    print(d, json.dumps(pd[k] if k else [x for x in pd if str(x).find(d) >= 0][:1], ensure_ascii=False)[:300])
