import json
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W10"
rows = [json.loads(l) for l in open(OUT + r"\work\W10_rows.jsonl", encoding="utf-8") if l.strip()]
SKIP = {"book", "model_id", "non_authorizing", "review_status", "writer_part", "writer_attempt_id", "language", "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered"}
with open(OUT + r"\work\rows_dump.txt", "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write("=== " + r["decision_id"] + "\n")
        for k, v in r.items():
            if k in SKIP or k == "decision_id":
                continue
            if isinstance(v, list):
                f.write(k + ":\n")
                for x in v:
                    f.write("  - " + (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)) + "\n")
            else:
                f.write(k + ": " + (v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)) + "\n")
    f.write("=== CONST\n")
    for k in sorted(SKIP):
        f.write(k + ": " + json.dumps(sorted({json.dumps(r.get(k), ensure_ascii=False) for r in rows}), ensure_ascii=False) + "\n")
print("ok")
