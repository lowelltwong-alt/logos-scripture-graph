# -*- coding: utf-8 -*-
"""Condensed remainder of lens L2O, a dump of the rows, and a probe of the extract."""
import json, os

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W2\work"

out = []
d = json.load(open(SP + r"\Rev\review\landed\lens_L2O_W2.json", encoding="utf-8"))
out.append("KEYS " + ",".join(d.keys()))
for rc in d["rows_checked"]:
    rid = rc["row_id"]
    late = rid >= "W2-005"
    out.append("=== " + rid)
    if late:
        for c in rc["checks"]:
            out.append("  [" + c["step"] + "] " + c["result"])
    for lr in rc.get("layer_recheck", []):
        if late or lr["verdict"] not in ("HOLDS",):
            pass
        if late:
            rows = [x.get("row", "") + "|" + x.get("tier", "") for x in lr.get("layer_rows", [])]
            out.append("  LR %s | fid=%s | %s :: %s | tokens=%s | rows=%s" % (
                lr["verdict"], lr.get("finding_id"), lr["claim"]["field"], lr["claim"]["text"],
                ",".join(lr.get("tokens", [])), ";".join(rows)))
    vs = [lr["verdict"] for lr in rc.get("layer_recheck", [])]
    out.append("  verdict counts: " + json.dumps({v: vs.count(v) for v in set(vs)}))
for k in ("target_answers", "end_review", "summary", "unresolved_uncertainty", "greek_collation", "e19_selfreport"):
    out.append("## " + k)
    out.append(json.dumps(d.get(k), ensure_ascii=False, indent=1))
out.append("## tool_runs")
for t in d.get("tool_runs", []):
    out.append("  %s | %s | rc=%s | %s" % (t.get("tool"), t.get("args"), t.get("rc"), t.get("result")))
# any CONFLICTS anywhere in either Greek lens
for name in ("lens_L2_W2.json", "lens_L2O_W2.json"):
    dd = json.load(open(SP + "\\Rev\\review\\landed\\" + name, encoding="utf-8"))
    n = 0
    tot = 0
    for rc in dd["rows_checked"]:
        for lr in rc.get("layer_recheck", []):
            tot += 1
            if lr["verdict"] == "CONFLICTS":
                n += 1
                out.append("CONFLICTS in %s %s: %s" % (name, rc["row_id"], json.dumps(lr["claim"], ensure_ascii=False)))
    out.append("%s layer_recheck records %d, CONFLICTS %d" % (name, tot, n))
open(os.path.join(WORK, "l2o_rest.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")

rows = [json.loads(l) for l in open(os.path.join(WORK, "W2_rows.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
o2 = []
for r in rows:
    o2.append("=" * 20 + " " + r["decision_id"] + " " + r["span"] + " conf=" + r["confidence"] + " type=" + r["unit_type"])
    for k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        o2.append("--- " + k)
        o2.append(r[k])
    o2.append("--- observed_substrate_signals")
    o2.append(json.dumps(r["observed_substrate_signals"], ensure_ascii=False))
    o2.append("--- other: " + json.dumps({k: r[k] for k in ("literature_type_guess", "review_status", "parent_collection", "writer_decision_id", "writer_attempt_id", "language", "model_id", "chunk_index_in_book")}, ensure_ascii=False))
open(os.path.join(WORK, "rows_dump.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(o2) + "\n")

# extract probe
o3 = []
p = SP + r"\Rev\review\extracts\W2_word_study.v1.jsonl"
kinds = {}
with open(p, encoding="utf-8") as f:
    for i, line in enumerate(f):
        row = json.loads(line)
        if i == 0:
            o3.append("HEADER keys: " + ",".join(row.keys()))
            o3.append(json.dumps({k: (v if len(json.dumps(v)) < 200 else "<%d chars>" % len(json.dumps(v))) for k, v in row.items()}, ensure_ascii=False))
            continue
        kind = row.get("kind") or row.get("type") or row.get("row_type") or "?"
        if kind not in kinds:
            kinds[kind] = 0
            o3.append("FIRST of kind %s: keys %s" % (kind, ",".join(row.keys())))
            o3.append(json.dumps({k: (v if len(json.dumps(v, ensure_ascii=False)) < 160 else "<%d chars>" % len(json.dumps(v, ensure_ascii=False))) for k, v in row.items()}, ensure_ascii=False))
        kinds[kind] += 1
o3.append("kind counts: " + json.dumps(kinds))
ap = open(SP + r"\Rev\review\apply_part_ruling.py", encoding="utf-8").read()
o3.append("apply_part_ruling.py lines: %d" % ap.count("\n"))
open(os.path.join(WORK, "probe.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(o3) + "\n")
print("written", len(out), len(o2), len(o3))
