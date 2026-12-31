"""Witness line heads (first C chars) of built sitting-4 items, by id. usage: wit_heads.py ITEMS.json C ID..."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8"); I = {x["id"]: x for x in json.load(open(sys.argv[1], encoding="utf-8"))}; c = int(sys.argv[2])
for i in sys.argv[3:]:
    print("==", i, I[i]["where"][:160], "| now", len(I[i]["now"]))
    for w in I[i]["witness"]: print("   -", w[:c])
