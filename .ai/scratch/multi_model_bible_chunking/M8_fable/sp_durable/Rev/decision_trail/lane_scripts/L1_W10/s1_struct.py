import json, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W10\work"

def shape(o, d=0, maxd=2):
    if isinstance(o, dict):
        if d >= maxd:
            return "{%d keys}" % len(o)
        return "{" + ", ".join("%s: %s" % (k, shape(v, d + 1, maxd)) for k, v in list(o.items())[:40]) + "}"
    if isinstance(o, list):
        return "[%d x %s]" % (len(o), shape(o[0], d + 1, maxd) if o else "")
    if isinstance(o, str):
        return "str(%d)" % len(o)
    return type(o).__name__

rows = [json.loads(l) for l in open(W + r"\W10_rows.jsonl", encoding="utf-8") if l.strip()]
print("ROWS", len(rows))
for r in rows:
    print(r.get("decision_id"), r.get("span"), r.get("unit_type"), r.get("parent_collection"), r.get("confidence"))
print("ROW KEYS", [(k, len(json.dumps(v, ensure_ascii=False))) for k, v in rows[0].items()])
for name in ["pmarks_Rev.json", "rev_device_inventory.json", "rev_web_departures.v1.json", "strategy_plan_Rev.json", "web_greek_offset_map.json", "verse_inventory.json"]:
    o = json.load(open(SP + "\\Rev\\" + name, encoding="utf-8"))
    print("==", name, shape(o, 0, 2)[:1500])
for p, key in [(r"Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")]:
    o = json.load(open(SP + "\\" + p, encoding="utf-8"))
    print("==", p, key, shape(o.get(key), 0, 3)[:800])
