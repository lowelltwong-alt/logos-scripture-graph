import json, sys
p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W1\work\W1_rows.jsonl"
rows = [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
print("rows", len(rows))
print("keys", list(rows[0].keys()), len(rows[0].keys()))
for r in rows:
    print("=" * 30, r.get("decision_id"))
    for k, v in r.items():
        print("--", k, ":", json.dumps(v, ensure_ascii=False))
