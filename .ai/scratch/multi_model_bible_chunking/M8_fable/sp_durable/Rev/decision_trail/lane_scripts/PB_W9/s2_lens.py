import json, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W9\work"
mode = sys.argv[1]
out = []
def short(v, n=300):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...[%d]" % len(s)
for lane in ("L1", "L1F", "L2", "L2O"):
    d = json.load(open(os.path.join(SP, r"Rev\review\landed\lens_%s_W9.json" % lane), encoding="utf-8"))
    if mode == "findings":
        out.append("=== %s findings" % lane)
        for f in d["findings"]:
            out.append(json.dumps(f, ensure_ascii=False))
    elif mode == "shape":
        out.append("=== %s" % lane)
        rc = d["rows_checked"]
        out.append("rows_checked[0] keys: " + short({k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in rc[0].items()}, 1500))
        for r in rc:
            lr = r.get("layer_recheck")
            if lr is None: continue
            if isinstance(lr, list):
                vs = {}
                for x in lr:
                    v = x.get("verdict") or x.get("result") or x.get("status")
                    vs[v] = vs.get(v, 0) + 1
                out.append("%s layer_recheck n=%d %s keys=%s" % (r.get("row_id"), len(lr), vs, sorted(lr[0].keys()) if lr else None))
            else:
                out.append("%s layer_recheck %s" % (r.get("row_id"), short(lr, 600)))
        out.append("summary: " + short(d["summary"], 3000))
        out.append("unresolved: " + json.dumps(d["unresolved_uncertainty"], ensure_ascii=False))
        out.append("target_answers: " + json.dumps(d["target_answers"], ensure_ascii=False))
        out.append("end_review: " + json.dumps(d.get("end_review"), ensure_ascii=False))
    elif mode == "rows_checked":
        out.append("=== %s" % lane)
        for r in d["rows_checked"]:
            rr = dict(r)
            lr = rr.pop("layer_recheck", None)
            out.append(json.dumps(rr, ensure_ascii=False))
            if isinstance(lr, list):
                for x in lr:
                    v = json.dumps(x, ensure_ascii=False)
                    if "CONFLICT" in v:
                        out.append("   CONFLICTREC " + v)
p = os.path.join(OUT, "lens_%s.txt" % mode)
with open(p, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print(p, os.path.getsize(p))
