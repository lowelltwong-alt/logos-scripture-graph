import json, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W9\work"
out = []
for line in open(os.path.join(OUT, "W9_rows.jsonl"), encoding="utf-8").read().split("\n"):
    if not line.strip(): continue
    r = json.loads(line)
    out.append("##### " + r["decision_id"] + " | " + r["writer_decision_id"] + " | " + r["span"] + " | " + r["unit_type"] + " | " + r["confidence"] + " | " + r["parent_collection"] + " | " + r["literature_type_guess"])
    for k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        out.append("[%s] %s" % (k, r[k]))
    for i, e in enumerate(r["boundary_evidence_refs"]):
        out.append("[ref %d] %s" % (i, e))
    out.append("[signals] " + json.dumps(r["observed_substrate_signals"], ensure_ascii=False))
out.append("##### LAYER non-HOLDS and L2O W9-004/005")
for lane in ("L2", "L2O"):
    d = json.load(open(os.path.join(SP, r"Rev\review\landed\lens_%s_W9.json" % lane), encoding="utf-8"))
    for r in d["rows_checked"]:
        for x in r.get("layer_recheck", []):
            if x["verdict"] != "HOLDS" or (lane == "L2O" and r["row_id"] in ("W9-004", "W9-005", "W9-008")) or (lane == "L2" and r["row_id"] in ("W9-004",)):
                out.append("%s %s %s" % (lane, r["row_id"], json.dumps(x, ensure_ascii=False)))
p = os.path.join(OUT, "rows_dump.txt")
with open(p, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print(p, os.path.getsize(p))
