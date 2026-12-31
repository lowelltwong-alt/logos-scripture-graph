import json, sys
sp = sys.argv[1]
pm = json.load(open(sp + "/Acts/pmarks_Acts.json", encoding="utf-8"))
print("pmarks keys:", sorted(pm))
print("tally:", pm.get("tally"))
om = json.load(open(sp + "/Acts/web_greek_offset_map.json", encoding="utf-8"))
print("om keys:", sorted(om))
for z in om["zones"]:
    print(" zone", {k: z[k] for k in z if k != "note"})
