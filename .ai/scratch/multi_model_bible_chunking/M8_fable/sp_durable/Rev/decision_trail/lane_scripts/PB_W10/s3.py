import json, os, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W10"
W = os.path.join(OUT, "work")
rows = [json.loads(l) for l in open(os.path.join(W, "W10_rows.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
with open(os.path.join(W, "rows_dump.txt"), "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write("### %s %s %s conf=%s parent=%s lit=%s\n" % (r["decision_id"], r["span"], r["unit_type"], r["confidence"], r["parent_collection"], r["literature_type_guess"]))
        for k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
            f.write("[%s] %s\n" % (k, r[k]))
        f.write("[refs]\n")
        for i, e in enumerate(r["boundary_evidence_refs"]):
            f.write("  %d: %s\n" % (i, e))
        f.write("[signals] %s\n\n" % json.dumps(r["observed_substrate_signals"], ensure_ascii=False))
for lane in ("L2", "L2O"):
    d = json.load(open(os.path.join(SP, "Rev", "review", "landed", "lens_%s_W10.json" % lane), encoding="utf-8"))
    c = collections.Counter()
    keys = collections.Counter()
    out = []
    for rc in d["rows_checked"]:
        for lr in rc.get("layer_recheck", []):
            keys.update(lr.keys())
            v = lr.get("verdict") or lr.get("status") or lr.get("result")
            c[(rc["row_id"], str(v)[:30])] += 1
            if "CONFLICT" in json.dumps(lr.get("verdict", "")) or "CONFLICT" in str(v):
                out.append((rc["row_id"], lr))
    print("==", lane, "keys", dict(keys))
    tot = collections.Counter()
    for (rid, v), n in sorted(c.items()):
        tot[v] += n
    print("  totals", dict(tot))
    print("  per row", {rid + "|" + v: n for (rid, v), n in sorted(c.items())})
    with open(os.path.join(W, "conflicts_%s.txt" % lane), "w", encoding="utf-8", newline="\n") as f:
        for rid, lr in out:
            f.write(rid + " " + json.dumps(lr, ensure_ascii=False) + "\n\n")
    print("  conflicts", len(out), "bytes", os.path.getsize(os.path.join(W, "conflicts_%s.txt" % lane)))
