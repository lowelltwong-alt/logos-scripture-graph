"""Every hard decision of disputes.json read by an in-force lean reader at 0.99 or more (measure files), and graded in its record check. usage: coverage.py SP LANE..."""
import json, sys
from pathlib import Path
B = Path(sys.argv[1]) / "Matt"; E = {e["decision_id"] for e in json.load(open(B / "disputes.json", encoding="utf-8"))["entries"]}; seen, graded = {}, set()
for k in sys.argv[2:]:
    m = json.load(open(B / "decision_trail/readers" / k / ("measure_lean_%s.json" % k), encoding="utf-8")); r = json.load(open(B / "decision_trail/readers" / k / ("record_check_%s.json" % k), encoding="utf-8"))
    for d, v in m["per_decision"].items(): seen.setdefault(d, []).append((k, v["share"]))
    graded |= {u["decision_id"] for u in r["decisions"]}
low = {d: v for d, v in seen.items() if max(s for _, s in v) < 0.99}
print("decisions", len(E), "| measured", len(set(seen) & E), "| graded", len(graded & E), "| unread", sorted(E - set(seen)), "| ungraded", sorted(E - graded), "| under 0.99", low, "| read twice", {d: v for d, v in seen.items() if len(v) > 1})
