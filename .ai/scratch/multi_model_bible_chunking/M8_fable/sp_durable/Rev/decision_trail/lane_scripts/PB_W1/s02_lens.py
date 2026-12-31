# Compact full rendering of a lens deliverable (every text kept; layer_rows on one line each).
import json, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
lane = sys.argv[1]
start_row = sys.argv[2] if len(sys.argv) > 2 else None
skip_findings = len(sys.argv) > 3 and sys.argv[3] == "nofind"
d = json.load(open(SP + r"\Rev\review\landed\lens_%s_W1.json" % lane, encoding="utf-8"))
def J(x): return json.dumps(x, ensure_ascii=False)
if not skip_findings:
    for f in d["findings"]:
        print("##", f["id"], f["row_id"], f["field"], f["kind"], f["tier"])
        for e in f["evidence"]: print("   ev:", e)
        ec = f.get("exact_correction")
        if ec is None: print("   NOCORR:", f.get("no_correction_reason"))
        elif isinstance(ec.get("old"), list):
            for i, (a, b) in enumerate(zip(ec["old"], ec["new"])):
                if a != b: print("   LIST[%d] old: %s\n   LIST[%d] new: %s" % (i, a, i, b))
            if len(ec["old"]) != len(ec["new"]): print("   LIST LEN DIFF", len(ec["old"]), len(ec["new"]))
        else: print("   old:", J(ec.get("old")), "\n   new:", J(ec.get("new")), "field:", ec.get("field"))
        extra = {k: v for k, v in f.items() if k not in ("id", "row_id", "field", "kind", "tier", "evidence", "exact_correction", "no_correction_reason")}
        if extra: print("   extra:", J(extra))
on = start_row is None or start_row == "ALL"
for rc in d["rows_checked"]:
    if rc["row_id"] == start_row: on = True
    if not on: continue
    print("== ROW", rc["row_id"])
    for c in rc["checks"]: print("  [%s] %s" % (c["step"], c["result"]))
    for lr in rc.get("layer_recheck", []):
        print("  LR %s | %s | %s :: %s" % (lr["verdict"], lr.get("finding_id"), lr["claim"]["field"], lr["claim"]["text"]))
        print("     tokens:", ",".join(lr.get("tokens", [])))
        if lr["verdict"] != "HOLDS" or True:
            print("     rows:", "; ".join("%s %s [%s %s]" % (x["row"], x["field"], x["tier"], x["src"]) for x in lr.get("layer_rows", [])))
        extra = {k: v for k, v in lr.items() if k not in ("claim", "tokens", "layer_rows", "verdict", "finding_id")}
        if extra: print("     extra:", J(extra))
    extra = {k: v for k, v in rc.items() if k not in ("row_id", "checks", "layer_recheck")}
    if extra: print("  rowextra:", J(extra))
for k in ("target_answers", "end_review", "tool_runs", "greek_collation", "summary", "unresolved_uncertainty", "e19_selfreport"):
    if k in d:
        print("==", k)
        v = d[k]
        if isinstance(v, list):
            for x in v: print("  -", J(x))
        else: print("  ", J(v))
