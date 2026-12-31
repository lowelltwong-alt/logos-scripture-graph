import json, os
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB2_W5\work"
rows = [json.loads(l) for l in open(os.path.join(W, "W5_rows_fx1.jsonl"), encoding="utf-8") if l.strip()]
BOIL = "Greek witnesses: Robinson-Pierpont"
out = []
for r in rows:
    out.append("=== %s | %s | idx %s | %s | conf %s | type %s | lit: %s | wdi %s | att %s | status %s | %s" % (
        r["decision_id"], r["span"], r["chunk_index_in_book"], r["parent_collection"], r["confidence"],
        r["unit_type"], r["literature_type_guess"], r.get("writer_decision_id"), r.get("writer_attempt_id"), r.get("review_status"),
        {k: r[k] for k in r if k not in ("decision_id","span","chunk_index_in_book","parent_collection","confidence","unit_type","literature_type_guess","writer_decision_id","writer_attempt_id","review_status","boundary_rationale","boundary_evidence_refs","strongest_rejected_alternative","device_notes","observed_substrate_signals")}))
    out.append("RAT: " + r["boundary_rationale"])
    out.append("REFS: " + " || ".join(r["boundary_evidence_refs"]))
    out.append("ALT: " + r["strongest_rejected_alternative"])
    out.append("SIG: " + " | ".join(r["observed_substrate_signals"]))
    dn = r["device_notes"]
    i = dn.find(BOIL)
    out.append("DN: " + (dn[:i] + "[ATTRIBUTION BOILERPLATE %d chars]" % (len(dn) - i) if i >= 0 else dn))
open(os.path.join(W, "dump_rows.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print(len(rows), sum(len(x) for x in out))
