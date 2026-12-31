import json
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W6\work"
rows = [json.loads(l) for l in open(OUT + r"\W6_rows.jsonl", encoding="utf-8") if l.strip()]
with open(OUT + r"\rows_dump.txt", "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write("=" * 20 + " " + r["decision_id"] + "\n")
        for k, v in r.items():
            if isinstance(v, str):
                f.write(f"[{k}] {v}\n")
            else:
                f.write(f"[{k}] {json.dumps(v, ensure_ascii=False)}\n")
print("ok")
