"""verify_w9.py: own re-check of a W9 rows file. argv[1] = rows file, argv[2] = trace file from gen_rows.py.
Checks: every traced slice is byte-exact in its witness verse and stands in the rows; every Greek run of the rows
stands byte-exact in a verse of RP or SBLGNT inside one verse; departure lines verbatim in the row holding the verse;
both attribution lines in every row; 23 fields in order. Prints a short JSON summary."""
import json
import re
import sys

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib as R  # noqa: E402

W = R.load_witnesses()
INV = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
DEPS = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))["departure_list"]
FIELDS = ["decision_id", "book", "model_id", "chunk_index_in_book", "span", "boundary_rationale", "boundary_evidence_refs",
          "strongest_rejected_alternative", "literature_type_guess", "confidence", "strong_or_hebrew_tags_used",
          "wj_or_red_letter_considered", "frontier_flag_considered", "non_authorizing", "review_status",
          "parent_collection", "unit_type", "writer_part", "writer_decision_id", "writer_attempt_id",
          "observed_substrate_signals", "device_notes", "language"]
rows = [json.loads(x) for x in open(sys.argv[1], encoding="utf-8")]
blob = "\n".join(json.dumps(r, ensure_ascii=False) for r in rows)
probs = []
trace = [x for x in open(sys.argv[2], encoding="utf-8").read().splitlines() if x]
for t in trace:
    wit, cv, ij, s = t.split(" ", 3)
    c, v = (int(n) for n in cv.split(":"))
    if s not in W[wit][(c, v)]:
        probs.append("trace slice not in witness: " + t[:40])
    if s not in blob:
        probs.append("trace slice not used in rows: " + t[:40])
GK = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05][\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05\u0300-\u036f\u2019\u02bc\u00b7\u0387, ]*")
runs = 0


def key(span):
    a, b = span.split("-")
    return tuple(int(n) for n in a.split(".")[1:]), tuple(int(n) for n in b.split(".")[1:])


for r in rows:
    if list(r.keys()) != FIELDS:
        probs.append(r["decision_id"] + ": field order")
    texts = [r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"]] + r["boundary_evidence_refs"]
    for s in texts:
        for m in GK.finditer(s):
            run = m.group(0).strip(" ,\u00b7\u0387")
            if sum(ch.isalpha() for ch in run) < 3:
                continue
            runs += 1
            if not any(run in vv for wit in ("rp", "sbl") for vv in W[wit].values()):
                probs.append("%s: Greek run not byte-exact in one verse: %s" % (r["decision_id"], run[:30]))
    for a in (INV["attribution"]["greek"], INV["attribution"]["english"]):
        if a not in r["device_notes"]:
            probs.append(r["decision_id"] + ": attribution line missing")
    lo, hi = key(r["span"])
    for d in DEPS:
        cv = tuple(int(n) for n in d["ref"].split(".")[1:])
        if lo <= cv <= hi and d["disclosure_line"] not in r["device_notes"]:
            probs.append(r["decision_id"] + ": departure line missing for " + d["ref"])
print(json.dumps({"rows": len(rows), "traced_slices_checked": len(trace), "greek_runs_checked": runs,
                  "problems": probs}, ensure_ascii=False))
