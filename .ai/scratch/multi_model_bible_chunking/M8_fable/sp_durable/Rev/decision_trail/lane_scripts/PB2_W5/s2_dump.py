import json, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB2_W5\work"
L = os.path.join(SP, "Rev", "review", "landed")
def J(n): return json.load(open(os.path.join(L, n), encoding="utf-8"))
def c(o): return json.dumps(o, ensure_ascii=False, separators=(",", ":"))
out = []
for lane in ["L1", "L1F", "L2", "L2O"]:
    j = J("lens_%s_W5.json" % lane)
    out.append("##### LENS %s" % lane)
    f0 = j["findings"][0]
    out.append("finding keys: " + ",".join(f0.keys()))
    for f in j["findings"]:
        out.append(c(f))
    rc = j["rows_checked"]
    r0 = rc[0] if isinstance(rc, list) else rc
    out.append("rows_checked[0] keys: " + (",".join(r0.keys()) if isinstance(r0, dict) else str(type(r0))))
    # layer recheck conflicts
    nrec = 0; ver = {}
    for r in (rc if isinstance(rc, list) else []):
        lr = r.get("layer_recheck") if isinstance(r, dict) else None
        if isinstance(lr, list):
            for x in lr:
                nrec += 1
                v = x.get("verdict") or x.get("result") or x.get("status")
                ver[v] = ver.get(v, 0) + 1
                if v and "CONFLICT" in str(v).upper():
                    out.append("CONFLICT %s %s" % (r.get("row_id"), c(x)))
        elif lr is not None:
            out.append("layer_recheck type %s row %s: %s" % (type(lr).__name__, r.get("row_id"), c(lr)[:600]))
    out.append("layer_recheck records %d verdicts %s" % (nrec, ver))
    if "end_review" in j:
        out.append("end_review: " + c(j["end_review"]))
    out.append("target_answers: " + c(j["target_answers"]))
    out.append("unresolved: " + c(j["unresolved_uncertainty"]))
    out.append("summary: " + c(j["summary"]))
open(os.path.join(W, "dump_lenses.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("dump_lenses", sum(len(x) for x in out))
r = J("ruling_PB_W5.json")
out = []
for k in ["rulings", "dismissed", "for_fable_end_review", "layer_rulings", "end_review", "target_answers", "unresolved_uncertainty"]:
    out.append("##### " + k)
    for x in r[k]: out.append(c(x))
open(os.path.join(W, "dump_ruling1.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("dump_ruling1", sum(len(x) for x in out))
fx = J("fixup_W5_changes.json")
out = ["id_map: " + c(fx["id_map"]), "checks: " + c(fx["checks"]), "notes: " + c(fx["notes"]), "blocked: " + c(fx["blocked"])]
ch = fx["changes"]
out.append("change keys: " + ",".join(ch[0].keys()))
for x in ch:
    y = {k: (v if not isinstance(v, str) or len(v) < 260 else v[:260] + "...[%d]" % len(v)) for k, v in x.items()}
    out.append(c(y))
open(os.path.join(W, "dump_fixup.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("dump_fixup", sum(len(x) for x in out))
