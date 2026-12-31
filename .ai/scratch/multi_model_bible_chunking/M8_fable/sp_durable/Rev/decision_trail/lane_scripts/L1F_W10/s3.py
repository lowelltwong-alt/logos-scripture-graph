import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def short(v, n=260):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...<%d>" % len(s)
def shape(name, path, depth=2):
    d = json.load(open(path, encoding="utf-8"))
    print("#####", name, type(d).__name__)
    if isinstance(d, dict):
        for k, v in d.items():
            if isinstance(v, dict):
                print("  ", k, "{dict %d}" % len(v), list(v.keys())[:40])
            elif isinstance(v, list):
                print("  ", k, "[list %d]" % len(v), short(v[:2], 400))
            else:
                print("  ", k, "=", short(v))
    return d
dev = shape("device", SP + r"\Rev\rev_device_inventory.json")
pm = shape("pmarks", SP + r"\Rev\pmarks_Rev.json")
plan = shape("plan", SP + r"\Rev\strategy_plan_Rev.json")
dep = shape("departures", SP + r"\Rev\rev_web_departures.v1.json")
for nm, p, k in (("T1B", SP + r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"),
                 ("T3B", SP + r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"),
                 ("FXB", SP + r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    d = json.load(open(p, encoding="utf-8"))[k]
    print("#####", nm, k, type(d).__name__, len(d))
    if isinstance(d, list):
        for x in d:
            print("  -", short(x, 700))
    else:
        for kk, x in d.items():
            print("  -", kk, ":", short(x, 700))
t = open(SP + r"\Rev\tools\TOOLKIT.md", encoding="utf-8").read().split("\n")
print("##### TOOLKIT lines", len(t))
for i, l in enumerate(t, 1):
    if l.startswith("#") or "python" in l:
        print(i, l[:200])
s = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
print("##### STRATEGY lines", len(s))
for i, l in enumerate(s, 1):
    if l.startswith("#") or re.search(r"22[:.](5|6|9|10)\b|P36|P37|P38|21:9", l):
        print(i, l[:600])
