"""Compact probe: C2's own seams at the five silent places, its hard_places, and pmarks_Acts.json's key shapes."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
r = json.load(open(SP + r"\Acts\strategy_candidate\checks\c2_independent_reading.json", encoding="utf-8"))
WANT = {"15:30", "17:10", "19:1", "19:23", "28:11", "9:20", "10:24", "21:15", "22:1", "26:2"}
for s in r["seams"]:
    if s["at"] in WANT:
        print("SEAM", s["at"], s["level"], s["confidence"], "| close:", s["closing_side"], "| open:", s["opening_side"],
              "| RP:", s["slices"].get("RP_head"), "| note:", s.get("note"))
hp = r["hard_places"]
print("HARD_PLACES type", type(hp).__name__, len(hp))
for h in hp:
    print("HP", json.dumps(h, ensure_ascii=False)[:260])
print("META", json.dumps(r["meta"], ensure_ascii=False)[:600])
pm = json.load(open(SP + r"\Acts\pmarks_Acts.json", encoding="utf-8"))
for k, v in pm.items():
    if isinstance(v, (list, dict)):
        print("PM", k, type(v).__name__, len(v), json.dumps(v, ensure_ascii=False)[:160])
    else:
        print("PM", k, json.dumps(v, ensure_ascii=False)[:160])
