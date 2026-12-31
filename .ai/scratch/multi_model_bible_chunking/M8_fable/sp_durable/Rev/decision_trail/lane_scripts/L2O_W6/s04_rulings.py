import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + r"\Rev"
def J(p): return json.load(open(p, encoding="utf-8"))
for p, k in ((r"\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    v = J(R + p)[k]
    print("=====", p, k)
    for i, x in enumerate(v if isinstance(v, list) else v.items()):
        print(i, json.dumps(x, ensure_ascii=False))
dev = J(R + r"\rev_device_inventory.json")
f = dev["formulae"]
print("==== formula entries")
for k in ("kai_edothe", "woe_apelthen", "enoixen_any", "eis_tous_aionas_ton_aionon"):
    print(k, json.dumps(f[k], ensure_ascii=False)[:1300])
c = dev["citation_sweep_constants"]
print("==== PAIRS in 11:14-14:1")
def ok(a, b): return (a == 11 and b >= 14) or a in (12, 13) or (a == 14 and b == 1)
for k, v in c.items():
    try:
        h = [tuple(x) for x in v if isinstance(x, list) and len(x) == 2 and ok(*x)]
    except Exception:
        h = []
    if h: print("  ", k, h)
print([k for k in c if "ONSET" in k or "CLOS" in k], json.dumps(c.get("DEVICE_NO_ONSET"))[:900])
print(json.dumps(dev["how_these_are_used"], ensure_ascii=False)[:2500])
