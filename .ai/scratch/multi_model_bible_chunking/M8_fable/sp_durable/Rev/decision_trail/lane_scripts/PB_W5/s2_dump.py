import json, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W5\work"
for ln in ["L1", "L1F", "L2", "L2O"]:
    d = json.load(open(os.path.join(SP, r"Rev\review\landed\lens_%s_W5.json" % ln), encoding="utf-8"))
    out = []
    out.append("#### %s findings" % ln)
    for f in d["findings"]:
        out.append(json.dumps(f, ensure_ascii=False, indent=0))
        out.append("")
    for k in ["target_answers", "end_review", "summary", "unresolved_uncertainty", "greek_collation"]:
        if k in d:
            out.append("#### %s %s" % (ln, k))
            out.append(json.dumps(d[k], ensure_ascii=False, indent=0))
    out.append("#### %s rows_checked (shape + non-OK records)" % ln)
    rc = d["rows_checked"]
    out.append("type %s; first keys %s" % (type(rc).__name__, list(rc[0].keys()) if isinstance(rc, list) else list(rc.keys())[:5]))
    for r in (rc if isinstance(rc, list) else list(rc.values())):
        rid = r.get("row_id") or r.get("decision_id")
        small = {k: v for k, v in r.items() if k != "layer_recheck"}
        out.append(json.dumps(small, ensure_ascii=False))
        lr = r.get("layer_recheck")
        if lr is not None:
            if isinstance(lr, list):
                from collections import Counter
                c = Counter(str(x.get("verdict") or x.get("result") or x.get("status")) for x in lr if isinstance(x, dict))
                out.append("  layer_recheck n=%d verdicts=%s keys=%s" % (len(lr), dict(c), list(lr[0].keys()) if lr and isinstance(lr[0], dict) else None))
                for x in lr:
                    if isinstance(x, dict):
                        v = str(x.get("verdict") or x.get("result") or x.get("status"))
                        if v not in ("CONFIRMS", "CONFIRMED", "AGREES", "OK", "NOT_IN_LAYER", "SILENT"):
                            out.append("  !! " + json.dumps(x, ensure_ascii=False))
            else:
                out.append("  layer_recheck " + json.dumps(lr, ensure_ascii=False)[:1500])
    p = os.path.join(W, "lens_%s_dump.txt" % ln)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print(ln, "dump bytes", os.path.getsize(p), "lines", len(out))
