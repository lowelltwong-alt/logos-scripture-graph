"""Character counts (Python len, not bytes). usage: view_size.py FILE ... [--disputes DISPUTES.json]
For --disputes: the size of a record-whole confirm view, as JSON indent=1 per entry: the written text (reason in ruling, still_open,
would_change_it, story) plus positions, escalation, ruling, before_after, outcome; reported with and without end_review_items."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
a = sys.argv[1:]; dp = a[a.index("--disputes") + 1] if "--disputes" in a else None
for f in [x for x in a if x != "--disputes" and x != dp]:
    print(len(open(f, encoding="utf-8").read()), f)
if dp:
    E = json.load(open(dp, encoding="utf-8"))["entries"]; K = ["spans", "positions", "escalation", "ruling", "before_after", "outcome", "still_open", "would_change_it", "story"]
    base = sum(len(json.dumps({k: e.get(k) for k in K}, ensure_ascii=False, indent=1)) + 40 for e in E)
    eri = sum(len(json.dumps(e.get("end_review_items", []), ensure_ascii=False, indent=1)) for e in E if e.get("end_review_items"))
    print("disputes view chars: without end_review_items", base, "| end_review_items", eri, "| with", base + eri, "| entries", len(E))
