import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def sh(o, d=0, maxd=2):
    if isinstance(o, dict):
        return "{" + ", ".join(f"{k}:{sh(v, d+1, maxd) if d < maxd else type(v).__name__}" for k, v in list(o.items())[:40]) + "}"
    if isinstance(o, list):
        return f"list[{len(o)}]" + (("<" + sh(o[0], d+1, maxd) + ">") if o and d < maxd else "")
    s = repr(o); return s[:60]
for name in ["pmarks_Rev.json", "rev_device_inventory.json", "rev_web_departures.v1.json", "strategy_plan_Rev.json"]:
    j = json.load(open(SP + "\\Rev\\" + name, encoding="utf-8"))
    print("##", name); print(sh(j, 0, 1)[:3000]); print()
for p, key in [(r"Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")]:
    j = json.load(open(SP + "\\" + p, encoding="utf-8"))
    v = j.get(key)
    print("##", p, key, type(v).__name__, len(v) if hasattr(v, "__len__") else "")
