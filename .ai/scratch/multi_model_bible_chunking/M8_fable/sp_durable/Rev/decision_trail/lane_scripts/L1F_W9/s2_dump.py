import json, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W9"
mode = sys.argv[1]
def shape(v, d=0, maxd=2):
    if isinstance(v, dict):
        if d >= maxd: return "dict%d" % len(v)
        return {k: shape(x, d + 1, maxd) for k, x in list(v.items())[:40]}
    if isinstance(v, list):
        return "list%d[%s]" % (len(v), json.dumps(shape(v[0], d + 1, maxd), ensure_ascii=False)[:300] if v else "")
    if isinstance(v, str): return v if len(v) < 60 else "str%d" % len(v)
    return v
if mode == "rows":
    ids = sys.argv[2:]
    for l in open(OUT + r"\work\W9_rows.jsonl", encoding="utf-8"):
        r = json.loads(l)
        if ids and r["decision_id"] not in ids: continue
        print("=" * 20, r["decision_id"], r["span"], r["unit_type"], r["confidence"])
        for k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
            print("[%s]" % k); print(r[k])
        for k in ("boundary_evidence_refs", "observed_substrate_signals"):
            print("[%s]" % k)
            for x in r[k]: print("  ", json.dumps(x, ensure_ascii=False))
elif mode == "shapes":
    for rel in (r"\Rev\pmarks_Rev.json", r"\Rev\rev_device_inventory.json", r"\Rev\rev_web_departures.v1.json", r"\Rev\strategy_plan_Rev.json", r"\Rev\web_greek_offset_map.json"):
        j = json.load(open(SP + rel, encoding="utf-8"))
        print("##", rel); print(json.dumps(shape(j), ensure_ascii=False)[:2500])
    for rel, key in ((r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
        j = json.load(open(SP + rel, encoding="utf-8"))
        print("##", rel, key); print(json.dumps(j[key], ensure_ascii=False, indent=0))
elif mode == "text":
    want = set()
    for c, a, b in ((19, 9, 21), (20, 1, 15), (21, 1, 10)):
        for v in range(a, b + 1): want.add("Rev.%d.%d" % (c, v))
    for rel in (r"\Rev\Rev_rp.txt", r"\Rev\Rev_web_clean.txt"):
        print("##", rel)
        for l in open(SP + rel, encoding="utf-8"):
            ref = l.split("\t", 1)[0]
            if ref in want: print(l.rstrip("\n"))
