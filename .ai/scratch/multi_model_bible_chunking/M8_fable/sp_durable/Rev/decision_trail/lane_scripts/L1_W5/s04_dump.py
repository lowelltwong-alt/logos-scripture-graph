import json, os
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W5\work"
rows = [json.loads(l) for l in open(os.path.join(WORK, "W5_rows.jsonl"), encoding="utf-8") if l.strip()]
o = []
for r in rows:
    o.append("=== %s %s %s %s | %s | wj=%s front=%s strong=%s lang=%s idx=%s wdid=%s" % (r["decision_id"], r["span"], r["unit_type"], r["confidence"], r["parent_collection"], r["wj_or_red_letter_considered"], r["frontier_flag_considered"], r["strong_or_hebrew_tags_used"], r["language"], r["chunk_index_in_book"], r["writer_decision_id"]))
    o.append("BR: " + r["boundary_rationale"])
    for e in r["boundary_evidence_refs"]: o.append("  REF: " + e)
    o.append("SRA: " + r["strongest_rejected_alternative"])
    o.append("DN: " + r["device_notes"])
open(os.path.join(WORK, "rows_readable.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n")
print(len(o))
