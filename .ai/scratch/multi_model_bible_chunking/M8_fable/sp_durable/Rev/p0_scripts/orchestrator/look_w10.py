import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8")); out = []
def walk(o):
    if isinstance(o, dict):
        if {"row", "field"} <= set(o) and o.get("field") == "twin": out.append(o)
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
walk(d); print("twin records", len(out)); 
for o in out[:3]: print(json.dumps(o, ensure_ascii=False)[:420])
n = 0
for l in open(sys.argv[2], encoding="utf-8"):
    r = json.loads(l)
    if '"Rev.22.21' in l and "twin" in l and n < 1: n += 1; print("EXTRACT", json.dumps(r, ensure_ascii=False)[:200], "...", json.dumps(r.get("twin"), ensure_ascii=False)[:300])
