import json, sys
sp = sys.argv[1]
d = json.load(open(sp + "/Rom/disputes.json", encoding="utf-8")); e = d["entries"][5]
print(json.dumps(e, ensure_ascii=False, indent=0)[:3800])
print("NOT_RECORDED", json.dumps(d["not_recorded"], ensure_ascii=False)[:500])
a = json.load(open(sp + "/Rom/decision_trail/disputes_authored.v1.json", encoding="utf-8"))
print("AUTHORED", type(a).__name__, {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in (a.items() if isinstance(a, dict) else [])})
for k, v in a.items():
    if isinstance(v, (list, dict)) and v: print(k, json.dumps(v[0] if isinstance(v, list) else list(v.items())[0], ensure_ascii=False)[:900]); 
