"""Every (entry, change item) where the item's own rows (FIX_LIST) and its fix-log rows do not include the entry. usage: foreign_items.py DISPUTES FIX_LIST FIX_LOG"""
import json, sys
D = json.load(open(sys.argv[1], encoding="utf-8"))["entries"]; FI = {x["n"]: x for x in json.load(open(sys.argv[2], encoding="utf-8"))["items"]}; FL = {x["n"]: x for x in json.load(open(sys.argv[3], encoding="utf-8"))["items"]}
out = []
for e in D:
    d = e["decision_id"]
    for z in e["before_after"].get("fix_list_items") or []:
        i = FI[z["n"]]
        if d not in i["rows"] and d not in (FL[z["n"]].get("rows") or {}): out.append((d[-3:], z["n"], i["kind"], i.get("source"), i["rows"], list(FL[z["n"]].get("rows") or {})))
print(len(out)); [print(x) for x in out]
