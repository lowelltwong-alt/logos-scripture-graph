import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
for f in d["universals"]["flags"]: print("U", json.dumps(f, ensure_ascii=False)[:330])
for f in d["register"]["flags"]:
    if "cross_part" in json.dumps(f): print("X", json.dumps(f, ensure_ascii=False)[:300])
print("S", json.dumps(d["register"]["flags"][0], ensure_ascii=False)[:300])
