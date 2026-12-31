import json, sys
W = "C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W5/work"
lo, hi = int(sys.argv[1]), int(sys.argv[2])
for i, l in enumerate(open(W + "/W5_rows.jsonl", encoding="utf-8"), 1):
    if not lo <= i <= hi:
        continue
    r = json.loads(l)
    print("=" * 8, r["decision_id"], r["span"], r["unit_type"], r["confidence"], "|", r["parent_collection"])
    for k in ("chunk_index_in_book", "literature_type_guess", "strong_or_hebrew_tags_used", "wj_or_red_letter_considered",
              "frontier_flag_considered", "writer_decision_id", "writer_attempt_id", "observed_substrate_signals", "language"):
        print(" ", k, "=", json.dumps(r[k], ensure_ascii=False))
    print("[RAT]", r["boundary_rationale"])
    for e in r["boundary_evidence_refs"]:
        print("[REF]", e)
    print("[SRA]", r["strongest_rejected_alternative"])
    print("[DEV]", r["device_notes"])
