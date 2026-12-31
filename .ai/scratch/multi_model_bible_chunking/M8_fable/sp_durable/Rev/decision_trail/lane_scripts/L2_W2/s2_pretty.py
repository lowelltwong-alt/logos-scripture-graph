import json
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W2"
rows = [json.loads(l) for l in open(OUT + r"\work\W2_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
SKIP = {"book", "model_id", "non_authorizing", "review_status", "writer_part", "writer_attempt_id", "language"}
out = []
for r in rows:
    out.append("######## " + r["decision_id"])
    for k, v in r.items():
        if k in SKIP and r is not rows[0]:
            continue
        if isinstance(v, list):
            out.append("[" + k + "]")
            for x in v:
                out.append("  - " + (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)))
        else:
            out.append("[" + k + "] " + (v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)))
with open(OUT + r"\work\rows_pretty.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print(len(out), "lines")
