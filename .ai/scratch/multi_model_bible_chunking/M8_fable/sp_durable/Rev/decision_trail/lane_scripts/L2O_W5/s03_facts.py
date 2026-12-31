import json, re, sys
sys.dont_write_bytecode = True
SP = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"
W = "C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W5/work"
sys.path.insert(0, SP + "/Rev/tools")
import rev_lib as R
wit = R.load_witnesses()
pm = R.load_pmarks()
lo, hi = (8, 1), (11, 19)
def k(r):
    return tuple(int(x) for x in r.split(".")[1:])
def inr(r):
    try:
        return lo <= k(r) <= hi
    except Exception:
        return False
print("PM KEYS", {a: (type(b).__name__, len(b) if hasattr(b, "__len__") else b) for a, b in pm.items()})
for key in ("rp_paragraph_starts", "rp_paragraph_midverse", "rp_paragraph_midverse_without_start", "web_paragraph_starts",
            "web_paragraph_midverse", "web_midverse_paragraphs", "sbl_variant_sites", "rp_sbl_differences", "web_footnotes", "web_footnote_verses"):
    if key in pm:
        v = pm[key]
        sel = [x for x in v if inr(x if isinstance(x, str) else x.get("ref", "Rev.0.0"))] if not isinstance(v, dict) else {a: b for a, b in v.items() if inr(a)}
        print(key, json.dumps(sel, ensure_ascii=False)[:1800])
dep = json.load(open(SP + "/Rev/rev_web_departures.v1.json", encoding="utf-8"))
print("DEP KEYS", list(dep.keys()) if isinstance(dep, dict) else len(dep))
def walk(o, path=""):
    if isinstance(o, dict):
        s = json.dumps(o, ensure_ascii=False)
        if any(isinstance(v, str) and re.fullmatch(r"(Rev\.)?(8|9|10|11)[.:]\d+", v) for v in o.values()):
            print("  DEP", path, s[:700]); return
        for a, b in o.items():
            walk(b, path + "/" + str(a))
    elif isinstance(o, list):
        for i, b in enumerate(o):
            walk(b, path + "/" + str(i))
walk(dep)
inv = json.load(open(SP + "/Rev/rev_device_inventory.json", encoding="utf-8"))
print("INV KEYS", list(inv.keys()))
csc = inv["citation_sweep_constants"]
fam = {}
for a, b in csc.items():
    if a.endswith("_PAIRS"):
        for p in b:
            p = tuple(p)
            if lo <= p <= hi:
                fam.setdefault(p, []).append(a[:-6])
for p in sorted(fam):
    print("FAM %d:%d" % p, fam[p])
for p in [x for x in csc if not x.endswith("_PAIRS")]:
    print("CSC", p, json.dumps(csc[p], ensure_ascii=False)[:500])
