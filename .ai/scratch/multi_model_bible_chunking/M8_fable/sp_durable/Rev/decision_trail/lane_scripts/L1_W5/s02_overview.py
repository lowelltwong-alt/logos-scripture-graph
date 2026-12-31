import json, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W5\work"
rows = [json.loads(l) for l in open(os.path.join(WORK, "W5_rows.jsonl"), encoding="utf-8") if l.strip()]
print("rows", len(rows), "fields", len(rows[0]), sorted(rows[0].keys()))
for r in rows:
    print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], "|", r["parent_collection"][:3], "| front", r["frontier_flag_considered"], "| lit:", r["literature_type_guess"])
    print("   signals:", r["observed_substrate_signals"])
    print("   lens:", {k: len(v) if isinstance(v, (str, list)) else v for k, v in r.items() if k in ("boundary_rationale","strongest_rejected_alternative","device_notes","boundary_evidence_refs")})
dev = json.load(open(os.path.join(SP, r"Rev\rev_device_inventory.json"), encoding="utf-8"))
print("DEV top", list(dev.keys()))
for k, v in dev.items():
    if isinstance(v, dict):
        print("  ", k, "dict keys:", list(v.keys())[:12], len(v))
    elif isinstance(v, list):
        print("  ", k, "list len", len(v), (json.dumps(v[0], ensure_ascii=False)[:300] if v else ""))
pm = json.load(open(os.path.join(SP, r"Rev\pmarks_Rev.json"), encoding="utf-8"))
print("PM top", list(pm.keys()))
for k, v in pm.items():
    s = json.dumps(v, ensure_ascii=False)
    print("  ", k, type(v).__name__, len(s), s[:200])
for rel, key in ((r"Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    d = json.load(open(os.path.join(SP, rel), encoding="utf-8"))[key]
    print("RULING", rel, type(d).__name__, len(json.dumps(d, ensure_ascii=False)))
