"""K1: structure probe of the pinned JSON/text inputs (keys, types, sizes, short slices only)."""
import json, re

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
H = SP + "\\Heb\\"


def shape(v, depth=0, maxd=2):
    if isinstance(v, dict):
        if depth >= maxd:
            return "dict(%d)" % len(v)
        return {k: shape(x, depth + 1, maxd) for k, x in list(v.items())[:40]}
    if isinstance(v, list):
        return "list(%d)%s" % (len(v), (":" + type(v[0]).__name__) if v else "")
    if isinstance(v, str):
        return "str:" + v[:70]
    return v


def load(n):
    with open(H + n, encoding="utf-8") as f:
        return json.load(f)


for n, d in [("pmarks_Heb.json", 2), ("web_greek_offset_map.json", 2), ("verse_inventory.json", 2),
             ("web_greek_verse_check.json", 2), ("heb_stage_report.json", 2)]:
    print("=====", n)
    print(json.dumps(shape(load(n), 0, d), ensure_ascii=False)[:2500])

dev = load("heb_device_inventory.json")
print("===== heb_device_inventory.json top keys:", list(dev.keys()))
print("totals:", json.dumps(shape(dev.get("totals", {}), 0, 2), ensure_ascii=False)[:1500])
g = dev.get("gaps", {})
print("gaps keys:", list(g.keys()))
print("G3:", json.dumps(shape(g.get("G3", {}), 0, 2), ensure_ascii=False)[:1500])
c = dev.get("citation_sweep_constants", {})
print("csc keys(%d):" % len(c), list(c.keys())[:60])
for k in ("formulas", "formula_keys", "families"):
    if k in dev:
        print(k, type(dev[k]).__name__, len(dev[k]))
for line in ("Heb_rp.txt", "Heb_sbl.txt"):
    with open(H + line, encoding="utf-8", newline="") as f:
        L = f.read().split("\n")
    print(line, "split-lines", len(L), "first", repr(L[0][:60]), "last", repr(L[-1][:30]), repr(L[-2][:40]))
with open(H + "Heb_web_clean.txt", encoding="utf-8", newline="") as f:
    L = f.read().split("\n")
print("web_clean split", len(L), [repr(x[:40]) for x in L[:6]], repr(L[-2][:40]), repr(L[-1][:10]))
plan = load("strategy_plan_Heb.json")
print("plan keys:", list(plan.keys()))
for k, v in plan.items():
    print(" ", k, shape(v, 0, 0) if not isinstance(v, (dict, list)) else (type(v).__name__, len(v)))
with open(H + "tools\\heb_lib.py", encoding="utf-8") as f:
    src = f.read()
print("heb_lib defs:", re.findall(r"^(?:def |class )?([A-Za-z_][A-Za-z0-9_]*)\s*(?:\(|=)", src, re.M)[:80])
