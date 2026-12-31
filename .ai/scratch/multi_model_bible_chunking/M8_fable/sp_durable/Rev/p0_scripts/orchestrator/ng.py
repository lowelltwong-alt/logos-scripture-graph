import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8")); print(list(d)[:12])
def find(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if "ngram" in str(k): yield k, v
            yield from find(v)
    elif isinstance(o, list):
        for v in o: yield from find(v)
for k, v in list(find(d))[:2]: print(k, json.dumps(v, ensure_ascii=False)[:1800])
