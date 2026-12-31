# PB2 W3: schema probe of the pinned inputs (small output only).
import json, os, re
from collections import Counter
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = os.path.join(SP, "Rev")
def short(v, n=260):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...(%d)" % len(s)
print("== extract")
kinds = Counter(); shown = set()
with open(os.path.join(R, r"review\extracts\W3_word_study.v1.jsonl"), encoding="utf-8") as f:
    for i, line in enumerate(f):
        d = json.loads(line)
        k = d.get("kind") or d.get("type") or d.get("row_type") or ("header" if i == 0 else "?")
        kinds[k] += 1
        if k not in shown:
            shown.add(k)
            print(" kind", k, "line", i, "keys", sorted(d.keys()))
            print("  ", {kk: short(vv, 140) for kk, vv in d.items() if kk not in ("lexicon", "entries", "sources")})
print(" kinds", dict(kinds))
print("== inventory")
inv = json.load(open(os.path.join(R, "rev_device_inventory.json"), encoding="utf-8"))
print(" keys", list(inv.keys()))
c = inv.get("citation_sweep_constants")
if isinstance(c, dict):
    ks = list(c.keys()); print(" csc keys", len(ks), ks[:60])
    for k in ks[:3]: print("  ", k, short(c[k]))
    for k in ks:
        if "role" in k.lower() or "famil" in k.lower(): print("  ", k, short(c[k], 900))
print("== plan")
plan = json.load(open(os.path.join(R, "strategy_plan_Rev.json"), encoding="utf-8"))
print(" keys", list(plan.keys()))
def find(o, name, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == name: print("  found", path + "/" + k, short(v, 700))
            find(v, name, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): find(v, name, path + "[%d]" % i)
find(plan, "cal_no_onset")
print("== pmarks")
pm = json.load(open(os.path.join(R, "pmarks_Rev.json"), encoding="utf-8"))
for k, v in pm.items(): print(" ", k, type(v).__name__, short(v, 200))
print("== departures")
dep = json.load(open(os.path.join(R, "rev_web_departures.v1.json"), encoding="utf-8"))
for k, v in dep.items(): print(" ", k, short(v, 500))
print("== verse_inventory")
vi = json.load(open(os.path.join(R, "verse_inventory.json"), encoding="utf-8"))
print(" ", short(vi, 400))
print("== strategy lines")
L = open(os.path.join(R, "book_strategy_Rev.md"), encoding="utf-8").read().split("\n")
for n in (46, 87, 89, 93, 229, 276):
    print(" L%d: %s" % (n, L[n - 1][:900]))
for i, s in enumerate(L, 1):
    if re.search(r"three to nine|informs and never|5:9-5:10|^## §", s): print(" L%d: %s" % (i, s[:420]))
print("== toolkit 230")
T = open(os.path.join(R, r"tools\TOOLKIT.md"), encoding="utf-8").read().split("\n")
print(" ", T[229][:900])
print("== lens layer_recheck")
for n in ("lens_L2_W3.json", "lens_L2O_W3.json"):
    d = json.load(open(os.path.join(R, r"review\landed", n), encoding="utf-8"))
    rc = d["rows_checked"]
    print(" ", n, "rows_checked[0] keys", list(rc[0].keys()))
    cnt = Counter()
    for r in rc:
        for x in r.get("layer_recheck", []):
            cnt[x.get("verdict") or x.get("result") or x.get("status")] += 1
            if (x.get("verdict") or x.get("result") or x.get("status")) not in ("HOLDS",): print("   non-HOLDS", r.get("row_id"), short(x, 700))
    print("   counts", dict(cnt))
    if rc[0].get("layer_recheck"): print("   sample keys", list(rc[0]["layer_recheck"][0].keys()))
