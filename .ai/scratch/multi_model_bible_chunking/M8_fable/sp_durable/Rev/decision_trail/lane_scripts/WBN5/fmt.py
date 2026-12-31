import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def sh(o, d=0, mx=2):
    if isinstance(o, dict):
        if d >= mx: return "{%d keys: %s}" % (len(o), list(o.keys())[:8])
        return {k: sh(v, d + 1, mx) for k, v in list(o.items())[:14]}
    if isinstance(o, list):
        return "[%d] first=%s" % (len(o), json.dumps(o[0], ensure_ascii=False)[:200] if o else None)
    return json.dumps(o, ensure_ascii=False)[:120]
for f in ("Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt"):
    L = open(SP + "\\Rev\\" + f, encoding="utf-8").read().split("\n")
    print(f, len(L), repr(L[0][:90]), repr([l for l in L if "8.7" in l[:12] or "8:7" in l[:12]][:1])[:160])
for f in ("pmarks_Rev.json", "rev_device_inventory.json", "strategy_plan_Rev.json", "rev_web_departures.v1.json"):
    d = json.load(open(SP + "\\Rev\\" + f, encoding="utf-8"))
    print("##", f); print(json.dumps(sh(d), ensure_ascii=False)[:1800])
