import json, sys
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W10"
rows = [json.loads(l) for l in open(OUT + r"\work\W10_rows.jsonl", encoding="utf-8") if l.strip()]
mode = sys.argv[1]
if mode == "sizes":
    print(len(rows), list(rows[0].keys()))
    for r in rows:
        print(r.get("decision_id"), r.get("span"), r.get("parent_id", r.get("parent")), r.get("unit_type"), len(json.dumps(r, ensure_ascii=False)))
else:
    ids = mode.split(",")
    for r in rows:
        if r.get("decision_id") in ids:
            print(json.dumps(r, ensure_ascii=False, indent=0))
