import json, os, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = os.path.join(SP, "Rev")
def J(n): return json.load(open(os.path.join(R, n), encoding="utf-8"))
def shape(d, depth=0, maxd=2, pre=""):
    if isinstance(d, dict):
        for k, v in list(d.items())[:60]:
            t = type(v).__name__
            n = len(v) if hasattr(v, "__len__") else ""
            print(pre + str(k)[:60], t, n, (repr(v)[:110] if not isinstance(v, (dict, list)) else (repr(v[:3])[:110] if isinstance(v, list) else "")))
            if depth < maxd and isinstance(v, dict): shape(v, depth + 1, maxd, pre + "  ")
print("--- pmarks"); pm = J("pmarks_Rev.json"); shape(pm, 0, 0)
print("--- departures"); dp = J("rev_web_departures.v1.json"); shape(dp, 0, 1)
print("--- inventory"); inv = J("rev_device_inventory.json"); shape(inv, 0, 0)
csc = inv.get("citation_sweep_constants", {})
print("csc keys sample", list(csc.keys())[:8])
print("--- plan"); pl = J("strategy_plan_Rev.json"); shape(pl, 0, 0)
print("--- strategy lines")
st = open(os.path.join(R, "book_strategy_Rev.md"), encoding="utf-8").read().splitlines()
pat = re.compile(r"P2[0123]\b|12:12|13:9|13:10|11:19|12:17|13:4|13:5|8:1-8:5|closing-side|row-internal|texture")
for i, l in enumerate(st, 1):
    if pat.search(l): print(i, l[:700])
