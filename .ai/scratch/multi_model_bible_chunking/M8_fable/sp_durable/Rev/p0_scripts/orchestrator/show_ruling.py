import json, sys
d = json.loads(open(sys.argv[1], encoding="utf-8").read()); print(list(d))
for k in sys.argv[2:]:
    print("==", k); print(json.dumps(d.get(k), ensure_ascii=False, indent=0)[:6500])
