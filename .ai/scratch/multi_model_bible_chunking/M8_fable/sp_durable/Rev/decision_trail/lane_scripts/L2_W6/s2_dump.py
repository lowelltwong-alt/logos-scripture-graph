import json, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W6\work"
def P(rel): return os.path.join(SP, rel)
what = sys.argv[1]
def k(r):
    a = r.split("."); return (int(a[1]), int(a[2]))
def inr(r): return (11, 14) <= k(r) <= (14, 1)
if what == "wit":
    for name in ("Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt"):
        print("#####", name)
        for l in open(P("Rev\\" + name), encoding="utf-8"):
            ref, _, t = l.rstrip("\n").partition("\t")
            if ref.startswith("Rev.") and inr(ref): print(ref, "|", t)
    pm = json.load(open(P(r"Rev\pmarks_Rev.json"), encoding="utf-8"))
    print("rp_starts", [r for r in pm["rp_paragraph_starts"] if inr(r)])
    print("rp_mid", {r: v for r, v in pm["rp_paragraph_midverse_offsets"].items() if inr(r)})
    print("web_starts", [r for r in pm["web_paragraph_starts"] if inr(r)])
    print("web_mid", [r for r in pm["web_paragraph_midverse"] if inr(r)])
    print("sbl_sites", {r: v for r, v in pm["sbl_variant_sites"].items() if inr(r)})
    print("diffs", [r for r in pm["rp_sbl_differences"] if inr(r)])
    print("web_fn", {r: v for r, v in pm["web_footnote_verses"].items() if inr(r)})
    dep = json.load(open(P(r"Rev\rev_web_departures.v1.json"), encoding="utf-8"))
    print("departures all refs", [d["ref"] for d in dep["departure_list"]])
    for d in dep["departure_list"]:
        if inr(d["ref"]): print("DEP", json.dumps(d, ensure_ascii=False))
    dv = json.load(open(P(r"Rev\rev_device_inventory.json"), encoding="utf-8"))
    print("DEV keys", list(dv.keys()))
    def walk(o, path):
        if isinstance(o, dict):
            for a, b in o.items(): walk(b, path + "/" + str(a))
        elif isinstance(o, list):
            hits = [x for x in o if isinstance(x, str) and x.startswith("Rev.") and x.count(".") == 2 and inr(x)]
            if hits: print(" dev", path, hits)
            for i, x in enumerate(o):
                if isinstance(x, (dict, list)): walk(x, path + "/%d" % i)
        elif isinstance(o, str) and o.startswith("Rev.") and o.count(".") == 2 and inr(o):
            print(" dev", path, o)
    walk(dv, "")
else:
    rows = [json.loads(l) for l in open(os.path.join(W, "W6_rows.jsonl"), encoding="utf-8") if l.strip()]
    for r in rows:
        if r["decision_id"] not in sys.argv[2:]: continue
        print("=" * 20, r["decision_id"], r["span"], r["unit_type"], r["confidence"])
        for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
            print("--", f); print(r[f])
        print("-- boundary_evidence_refs")
        for x in r["boundary_evidence_refs"]: print("  ", json.dumps(x, ensure_ascii=False))
        print("-- observed_substrate_signals", json.dumps(r["observed_substrate_signals"], ensure_ascii=False))
        print("-- tags", r["strong_or_hebrew_tags_used"])
