"""Print chosen fields of one disputes entry in full, and the same reader rows' fields from the review records.
usage: entry_fields.py DISPUTES.json RF.json RS.json NNN
Prints still_open, would_change_it, story, each position (who, view, evidence), before_after spans, end_review_items, and each reader's
my_reading_first, closeness, strongest_rival and note for that row."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
dp, rf, rs, n = sys.argv[1:5]; k = "M8-Acts-" + n
e = [x for x in json.load(open(dp, encoding="utf-8"))["entries"] if x["decision_id"] == k][0]
for f in ("still_open", "would_change_it", "story"): print("##", f, "::", e[f])
for p in e["positions"]: print("## position", p["who"], "| view ::", p["view"], "| evidence ::", p.get("evidence"))
b = e["before_after"]; print("## before_after spans ::", (b.get("before"), b.get("after")) if isinstance(b, dict) else b)
print("## end_review_items ::", [it["item"] for it in e.get("end_review_items", [])])
for nm, p in (("Fable", rf), ("Sonnet", rs)):
    r = [x for x in json.load(open(p, encoding="utf-8"))["rows"] if x["decision_id"] == k][0]
    print("## %s review row ::" % nm, {f: r.get(f) for f in ("my_reading_first", "closeness", "strongest_rival", "note", "verdict")})
