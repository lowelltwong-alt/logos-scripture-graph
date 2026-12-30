import json,re
d=json.load(open(r"Luke/pmarks_Luke.json",encoding="utf-8"))
print(type(d), list(d.keys())[:20] if isinstance(d,dict) else len(d))
for k,v in d.items():
    s=json.dumps(v,ensure_ascii=False)
    print(k, s[:300])
