import json, sys
d = json.loads(open(sys.argv[1], encoding="utf-8").read())
bf = d["byte_fixes"]; print(type(bf).__name__, list(bf) if isinstance(bf, dict) else len(bf))
items = bf if isinstance(bf, list) else next(v for v in bf.values() if isinstance(v, list))
for i, x in enumerate(items):
    print(i, {k: (len(v) if isinstance(v, str) and len(v) > 80 else v) for k, v in x.items()} if isinstance(x, dict) else str(x)[:100])
x = items[0]; print("NEW:", str(x.get("new_text") or x.get("new"))[:1500])
ins = d["install"]; print("INSTALL keys", list(ins) if isinstance(ins, dict) else type(ins))
