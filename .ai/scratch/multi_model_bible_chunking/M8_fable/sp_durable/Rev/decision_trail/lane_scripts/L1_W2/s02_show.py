import json, sys
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W2\work"
rows = [json.loads(l) for l in open(W + r"\W2_rows.jsonl", encoding="utf-8") if l.strip()]
mode = sys.argv[1] if len(sys.argv) > 1 else "keys"
if mode == "keys":
    print(len(rows))
    for r in rows:
        print(r.get("decision_id"), r.get("span"), r.get("unit_type"), r.get("confidence"), r.get("parent_id") or r.get("parent"))
    print(list(rows[0].keys()))
    for k in rows[0]:
        print(k, [len(json.dumps(r.get(k), ensure_ascii=False)) for r in rows])
else:
    idx = int(mode)
    r = rows[idx]
    for k, v in r.items():
        print("==", k)
        print(json.dumps(v, ensure_ascii=False, indent=0) if not isinstance(v, str) else v)
