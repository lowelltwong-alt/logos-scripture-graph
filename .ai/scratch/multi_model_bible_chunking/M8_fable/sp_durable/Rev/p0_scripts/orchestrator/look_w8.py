import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
c = d["rows_checked"][3]["checks"][5]
print(d["rows_checked"][3].get("row_id"))
print(json.dumps(c, ensure_ascii=False)[:1500])
