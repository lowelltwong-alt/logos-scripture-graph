import json, os, re, sys, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = os.path.dirname(os.path.abspath(__file__))
def lines(name):
    return open(os.path.join(SP, "Rev", name), encoding="utf-8").read().splitlines()
rp = lines("Rev_rp.txt"); sbl = lines("Rev_sbl.txt"); web = lines("Rev_web_clean.txt")
print("line counts rp sbl web", len(rp), len(sbl), len(web))
print("rp line 0 head (ascii-escaped):", ascii(rp[0][:40]))
print("web line 0 head:", web[0][:60])
def find(lst, ref):
    return [l for l in lst if l.startswith(ref)]
# verse-line format probe, then 18:14 pronoun tokens
cands = [l for l in rp if re.match(r"\S*18[.:]14\b", l)]
print("rp 18:14 candidates", len(cands))
if cands:
    v = cands[0]
    toks = re.findall(r"\w+", unicodedata.normalize("NFD", v))
    def strip(s): return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()
    sig = "\u03c3\u03bf\u03c5"
    n = sum(1 for t in re.findall(r"\w+", strip(v)) if t == sig)
    print("18:14 tokens equal to accent-stripped s-o-u:", n)
c20 = [l for l in rp if re.match(r"\S*22[.:]20\b", l)]
if c20:
    kyr = "\u03ba\u03c5\u03c1\u03b9\u03b5"
    print("22:20 holds accent-stripped k-u-r-i-e token:", kyr in re.findall(r"\w+", strip(c20[0])))
plan = json.load(open(os.path.join(SP, "Rev", "strategy_plan_Rev.json"), encoding="utf-8"))
print("plan keys", list(plan.keys()))
def walk(x, path=""):
    if isinstance(x, dict):
        for k, v in x.items():
            if "cal_no_onset" in k:
                s = json.dumps(v, ensure_ascii=False)
                print("found", path + "/" + k, "len", len(s), "has 22:8:", ("22:8" in s) or ("22.8" in s), s[:300])
            walk(v, path + "/" + k)
    elif isinstance(x, list):
        for i, v in enumerate(x[:400]): walk(v, path + "[%d]" % i)
walk(plan)
dep = json.load(open(os.path.join(SP, "Rev", "rev_web_departures.v1.json"), encoding="utf-8"))
s = json.dumps(dep, ensure_ascii=False)
print("departures holds the 16:4 line:", "RP and SBLGNT have a 3sg verb of becoming with no stated subject after the rivers and springs" in s)
inv = json.load(open(os.path.join(SP, "Rev", "rev_device_inventory.json"), encoding="utf-8"))
print("inventory keys", list(inv.keys())[:30])
pm = json.load(open(os.path.join(SP, "Rev", "pmarks_Rev.json"), encoding="utf-8"))
print("pmarks keys", list(pm.keys()))
for k, v in pm.items():
    print(" ", k, type(v).__name__, (len(v) if hasattr(v, "__len__") else v), json.dumps(v, ensure_ascii=False)[:160])
