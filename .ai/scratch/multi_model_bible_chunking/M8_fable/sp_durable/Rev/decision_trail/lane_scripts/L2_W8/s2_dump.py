import json
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W8\work"
rows = [json.loads(l) for l in open(OUT + r"\W8_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
KEYS = ["span", "unit_type", "confidence", "parent_collection", "literature_type_guess", "boundary_rationale",
        "boundary_evidence_refs", "strongest_rejected_alternative", "observed_substrate_signals", "device_notes",
        "strong_or_hebrew_tags_used", "language", "review_status", "model_id", "chunk_index_in_book"]
with open(OUT + r"\rows_dump.txt", "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write("##### " + r["decision_id"] + "\n")
        for k in KEYS:
            v = r[k]
            if isinstance(v, list):
                f.write("[" + k + "]\n")
                for x in v:
                    f.write("  - " + (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)) + "\n")
            else:
                f.write("[" + k + "] " + str(v) + "\n")
print("ok")
