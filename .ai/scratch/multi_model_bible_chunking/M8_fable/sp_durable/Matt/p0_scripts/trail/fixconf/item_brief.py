"""Short fields of packet items by id: kind, decision, where, and the 'now' text around a phrase (W chars). usage: item_brief.py ITEMS.json W ID:PHRASE..."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); I = json.load(open(sys.argv[1], encoding="utf-8")); its = {x["id"]: x for x in (I["items"] if isinstance(I, dict) else I)}; w = int(sys.argv[2])
for a in sys.argv[3:]:
    i, ph = a.split(":", 1); x = its[i]; t = x.get("now") or ""; m = t.find(ph)
    print("==", i, x["kind"], x.get("decision"), x.get("where"), "|", t[max(0, m - w): m + len(ph) + w] if m >= 0 else "(phrase not found) " + t[:w])
