import json, sys
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W8\work"
rows = [json.loads(l) for l in open(W + r"\W8_rows.jsonl", encoding="utf-8") if l.strip()]
mode = sys.argv[1] if len(sys.argv) > 1 else "keys"
if mode == "keys":
    for r in rows:
        print(r.get("decision_id"), r.get("span"), r.get("parent_id") or r.get("parent"), r.get("unit_type"), r.get("confidence"), len(json.dumps(r, ensure_ascii=False)))
    print(list(rows[0].keys()))
else:
    ids = mode.split(",")
    out = []
    for r in rows:
        if r.get("decision_id") in ids:
            out.append(json.dumps(r, ensure_ascii=False, indent=0))
    open(W + r"\dump_out.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out))
    print("written", len(out))
