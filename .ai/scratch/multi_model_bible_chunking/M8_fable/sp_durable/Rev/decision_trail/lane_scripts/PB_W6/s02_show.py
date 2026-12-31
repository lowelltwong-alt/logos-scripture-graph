import json, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W6"
mode = sys.argv[1]
if mode == "rows":
    for l in open(OUT + r"\work\W6_rows.jsonl", encoding="utf-8"):
        if not l.strip(): continue
        r = json.loads(l)
        print("=" * 20, r["decision_id"], r["writer_decision_id"], r["span"], r["unit_type"], r["confidence"])
        for k in ("boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative",
                  "literature_type_guess", "parent_collection", "observed_substrate_signals", "device_notes",
                  "strong_or_hebrew_tags_used", "review_status", "language"):
            print("--", k, ":", r[k] if isinstance(r[k], str) else json.dumps(r[k], ensure_ascii=False))
elif mode == "struct":
    for ln in ("L1", "L1F", "L2", "L2O"):
        d = json.load(open(SP + r"\Rev\review\landed\lens_%s_W6.json" % ln, encoding="utf-8"))
        print("=" * 10, ln)
        for k, v in d.items():
            s = json.dumps(v, ensure_ascii=False)
            extra = ""
            if isinstance(v, list) and v and isinstance(v[0], dict):
                extra = " keys0=" + ",".join(v[0].keys())
            print(k, type(v).__name__, len(v) if hasattr(v, "__len__") else "", len(s), extra)
elif mode == "lens":
    ln = sys.argv[2]
    skip = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else set()
    d = json.load(open(SP + r"\Rev\review\landed\lens_%s_W6.json" % ln, encoding="utf-8"))
    for k, v in d.items():
        if k in skip:
            continue
        if isinstance(v, list) and v and isinstance(v[0], dict):
            print("##", k)
            for it in v:
                print(json.dumps(it, ensure_ascii=False))
        else:
            print("##", k, json.dumps(v, ensure_ascii=False))
