"""Tallies: batch_inventory tally and items by (kind, mark); dispose_final1 length and by state; packets.v1 items' keys and how many carry a link to a mark. usage: disp_tally.py SP_MATT"""
import json, sys
from collections import Counter
from pathlib import Path
B = Path(sys.argv[1]); J = lambda p: json.load(open(B / p, encoding="utf-8")); I = J("decision_trail/readers/batch_inventory.v1.json"); D = J("decision_trail/readers/fixconf/dispose_final1.json"); P = J("decision_trail/readers/fixconf/packets.v1/items.json")
print("tally", I["tally"]); print("inventory", Counter((x["kind"], x["mark"]) for x in I["items"]).most_common())
print("dispose", len(D), Counter(x.get("state") for x in D).most_common()); print("dispose keys", sorted(D[0].keys()))
print("items keys", sorted(set(k for x in P for k in x)), Counter(x["id"][0] for x in P)); print("item sample S", json.dumps([x for x in P if x["id"][0] == "S"][0], ensure_ascii=False)[:500])
