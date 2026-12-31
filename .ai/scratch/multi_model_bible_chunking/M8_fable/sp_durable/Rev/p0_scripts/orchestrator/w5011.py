import json, sys
d = json.loads(open(sys.argv[1], encoding="utf-8").read())
for r in d["rows_checked"]:
    if r["row_id"] == "W5-011":
        for x in r["layer_recheck"]:
            if any(".." in l["row"] for l in x["layer_rows"]): print(json.dumps(x, ensure_ascii=False)[:1500])
