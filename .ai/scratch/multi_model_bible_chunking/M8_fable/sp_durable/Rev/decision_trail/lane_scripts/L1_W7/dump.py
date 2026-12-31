import json, sys
P = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W7\work\W7_rows.jsonl"
rows = [json.loads(l) for l in open(P, encoding="utf-8") if l.strip()]
mode = sys.argv[1]
if mode == "sizes":
    print("fields:", list(rows[0].keys()))
    for r in rows:
        print(r.get("decision_id"), r.get("span"), r.get("parent_id", r.get("parent")), r.get("unit_type"), r.get("confidence"), len(json.dumps(r, ensure_ascii=False)))
else:
    ids = sys.argv[2].split(",")
    fields = sys.argv[3].split(",") if len(sys.argv) > 3 else None
    for r in rows:
        if r.get("decision_id") in ids:
            out = {k: v for k, v in r.items() if fields is None or k in fields}
            print(json.dumps(out, ensure_ascii=False, indent=0))
