"""Re-measures the facts the two rewritten rows rest on (order FX-W5-01)."""
import json, re, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + "\\Rev\\"
def load(p):
    d = {}
    for l in open(R + p, encoding="utf-8"):
        if "\t" in l:
            a, b = l.rstrip("\n").split("\t", 1)
            d[a] = b
    return d
rp, sbl, web = load("Rev_rp.txt"), load("Rev_sbl.txt"), load("Rev_web_clean.txt")
print("web keys", list(web)[:2], len(rp), len(sbl), len(web))
for k in web:
    if re.search(r"(^|\D)8[.:][5678]$", k):
        print(k, web[k])
inv = json.load(open(R + "rev_device_inventory.json", encoding="utf-8"))
print("inv keys", list(inv))
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from walk(v, path + "/" + k)
    elif isinstance(o, list):
        if o and all(not isinstance(x, (dict, list)) for x in o):
            yield path, o
        else:
            for i, v in enumerate(o):
                yield from walk(v, f"{path}[{i}]")
    else:
        yield path, o
for tgt in ("8.6", "8.7"):
    for p, v in walk(inv):
        t = json.dumps(v, ensure_ascii=False)
        if re.search(r"Rev\." + re.escape(tgt) + r"(?!\d)|\"" + tgt.replace(".", ":") + r"\"", t):
            print("INV", tgt, p, t[:160])
print("TRUMPET_PAIRS", [(k, v) for k, v in walk(inv) if "TRUMPET_PAIRS" in k][:3])
pm = json.load(open(R + "pmarks_Rev.json", encoding="utf-8"))
print("pm keys", list(pm))
for k, v in pm.items():
    t = [x for x in (v if isinstance(v, list) else list(v) if isinstance(v, dict) else []) if re.search(r"^Rev\.8\.([5-8])$", x if isinstance(x, str) else json.dumps(x))]
    t2 = [p + "=" + json.dumps(x, ensure_ascii=False)[:120] for p, x in walk(v) if re.search(r"Rev\.8\.[5678](?!\d)", p + json.dumps(x)) and not isinstance(x, list)]
    print("PM", k, t, t2[:6])
pl = json.load(open(R + "strategy_plan_Rev.json", encoding="utf-8"))
print("plan keys", list(pl))
c = pl.get("cal_no_onset", {})
print("cal", {k: (v if not isinstance(v, (list, dict)) else [x for x in v if re.search(r"8[.:](5|6|7|8)$", str(x))]) for k, v in c.items()} if isinstance(c, dict) else c)
for p, v in walk(pl):
    t = json.dumps(v, ensure_ascii=False)
    if re.search(r"8[:.]5/8[:.]6|\b8[:.]6\b", t) and "cal_no_onset" not in p:
        print("PLAN", p, t[:400])
dep = json.load(open(R + "rev_web_departures.v1.json", encoding="utf-8"))
for p, v in walk(dep):
    if "Rev.8.7" in json.dumps(v):
        print("DEP", p, json.dumps(v)[:200])
