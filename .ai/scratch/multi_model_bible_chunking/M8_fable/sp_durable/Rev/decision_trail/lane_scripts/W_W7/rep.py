import json, sys, collections
d = json.load(open(sys.argv[1], encoding="utf-8"))
print(list(d.keys()))
for k, v in d.items():
    if isinstance(v, dict):
        print(k, list(v.keys())[:15])
