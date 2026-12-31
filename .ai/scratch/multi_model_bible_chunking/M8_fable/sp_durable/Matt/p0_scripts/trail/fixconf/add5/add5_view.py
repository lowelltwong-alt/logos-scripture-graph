"""Short view of addendum items: id, checked (cut), quotes' fields and first 70 chars. usage: add5_view.py FILE"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
for l in open(sys.argv[1], encoding="utf-8"):
    x = json.loads(l); print(x["id"], x.get("linked_item", ""), "|", x.get("checked", "")[:60], "|", "; ".join("%s: %s" % (q["field"].split("/")[1], q["text"][:50]) for q in x.get("positions_quoted", [])))
