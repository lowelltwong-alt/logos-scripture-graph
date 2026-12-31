"""Lane W0 step 2: print keys, counts and short slices of the Acts artifacts (mirror copies). Writes nothing."""
import json, os, sys
OUT = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(OUT, "mirror", "M8", "sp_durable", "Acts")
sys.stdout.reconfigure(encoding="utf-8")


def J(n):
    with open(os.path.join(A, n), encoding="utf-8") as f:
        return json.load(f)


def short(x, n=160):
    s = json.dumps(x, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...(%d)" % len(s)


plan = J("strategy_plan_Acts.json")
print("PLAN keys", sorted(plan))
for k, v in plan.items():
    if isinstance(v, list):
        print(" ", k, "list", len(v), short(v[0], 300) if v else "")
    elif isinstance(v, dict):
        print(" ", k, "dict", sorted(v)[:12], short(v, 300))
    else:
        print(" ", k, short(v, 120))
print("PARTS", [(p["id"], p["start"], p["end"], p.get("verses")) for p in plan["parts"]])
pm = J("pmarks_Acts.json")
print("PMARKS keys", sorted(pm))
for k, v in pm.items():
    print(" ", k, type(v).__name__, len(v) if hasattr(v, "__len__") else "", short(v if not isinstance(v, list) else v[:4], 200))
om = J("web_greek_offset_map.json")
print("OMAP keys", sorted(om))
print(" zones", short(om.get("zones"), 1400))
di = J("acts_device_inventory.json")
print("DINV keys", sorted(di))
csc = di.get("citation_sweep_constants", {})
print(" csc keys", sorted(csc))
for k, v in csc.items():
    if k.endswith("_PAIRS"):
        print("  ", k, len(v), short(v[:3], 80))
print(" attribution", short(di.get("attribution"), 400))
vi = J("verse_inventory.json")
print("VINV keys", sorted(vi), short(vi, 300))
vc = J("web_greek_verse_check.json")
print("VCHECK keys", sorted(vc), short(vc, 300))
for n in ("Acts_rp.txt", "Acts_sbl.txt", "Acts_web_clean.txt"):
    with open(os.path.join(A, n), "rb") as f:
        b = f.read()
    ls = b.decode("utf-8").split("\n")
    print(n, "lines", len(ls), "CR", b.count(b"\r"), "head", short(ls[:3], 200))
