# -*- coding: utf-8 -*-
import json
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W4\work"
M8 = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"
rows = [json.loads(l) for l in open(OUT + r"\W4_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
o = []
for r in rows:
    o.append("=" * 20 + " " + r["decision_id"] + " " + r["span"] + " | " + r["unit_type"] + " | " + r["confidence"] + " | " + r["parent_collection"] + " | idx " + str(r["chunk_index_in_book"]))
    o.append("LIT: " + r["literature_type_guess"])
    o.append("MISC: " + json.dumps({k: r[k] for k in ("book", "model_id", "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered", "non_authorizing", "review_status", "writer_part", "writer_decision_id", "writer_attempt_id", "language")}))
    o.append("RATIONALE: " + r["boundary_rationale"])
    o.append("REFS:")
    for x in r["boundary_evidence_refs"]:
        o.append("  - " + x)
    o.append("SRA: " + r["strongest_rejected_alternative"])
    o.append("SIGNALS: " + json.dumps(r["observed_substrate_signals"], ensure_ascii=False))
    o.append("DEVNOTES: " + r["device_notes"])
open(OUT + r"\rows_dump.txt", "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n")
print("lines", len(o))
L = open(M8 + r"\ERROR_PATTERN_LEDGER.v1.md", encoding="utf-8").read().split("\n")
for a, z in ((3412, 3434), (3974, 4012), (4132, 4163)):
    seg = "\n".join(L[a - 1:z])
    print("ledger", a, z, "| first:", L[a - 1][:150], "| has six-book answer:", "Your six-book queue (Recommended)" in seg, "| OW-42" in seg or ("OW-42" in seg), "OW-44" in seg)
