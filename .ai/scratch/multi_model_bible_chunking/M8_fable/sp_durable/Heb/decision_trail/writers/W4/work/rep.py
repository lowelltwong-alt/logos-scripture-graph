import json
v=json.load(open("val.json",encoding="utf-8")); print(v["verdict"]); [print(" P",x[:300]) for x in v["problems"]]; [print(" W",x[:260]) for x in v["warnings"]]
r=json.load(open("W4_rows.copy.jsonl.validator_report.json",encoding="utf-8")); print(json.dumps(r["summary"],ensure_ascii=False)[:2500]); print(list(r))
