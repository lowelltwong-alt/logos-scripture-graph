import json, sys
W = "C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\436798171448\\scratchpad\\rev_r\\lane_L1_W3\\work\\"
P = W + "W3_rows.jsonl"
rows = [json.loads(l) for l in open(P, encoding="utf-8") if l.strip()]
with open(W + "rows_pretty.txt", "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write("=" * 20 + " " + r["decision_id"] + "\n")
        for k, v in r.items():
            if isinstance(v, str):
                f.write(k + ": " + v + "\n")
            else:
                f.write(k + ": " + json.dumps(v, ensure_ascii=False) + "\n")
print("wrote", len(rows))
