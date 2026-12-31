import json, sys
sys.stdout.reconfigure(encoding="utf-8")
a = {e["decision_id"]: e for e in json.load(open("Acts/disputes.json", encoding="utf-8"))["entries"]}
b = {e["decision_id"]: e for e in json.load(open("Acts/disputes.json.pre_86eb0397d3a8", encoding="utf-8"))["entries"]}
for n in "012 036 048 050 051 053 152".split():
    u = "M8-Acts-" + n; print(n, "items", len(a[u].get("end_review_items") or []), "| lines added", [x[:90] for x in a[u]["listed_because"] if x not in b[u]["listed_because"]])
e = a["M8-Acts-114"]; print("114 21:8 in still_open", "21:8" in str(e["still_open"]), "| positions by", [p["who"][:40] for p in e["positions"]])
