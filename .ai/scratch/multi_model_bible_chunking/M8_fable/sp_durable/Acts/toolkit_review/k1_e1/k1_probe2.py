"""K1 targeted probe: short structural facts needed to write the measurement script."""
import json, os, re, collections

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
A = os.path.join(SP, "Acts")


def j(n):
    with open(os.path.join(A, n), encoding="utf-8") as f:
        return json.load(f)


dev = j("acts_device_inventory.json")
print("DEV top keys:", list(dev.keys()))
k0 = next(iter(dev["formulae"]))
print("formula fields:", list(dev["formulae"][k0].keys()))
print("totals:", json.dumps({k: v for k, v in dev["totals"].items() if k != "printed_by_none"})[:600])
print("position_census:", json.dumps(dev["position_census"])[:300])
for k in dev:
    if k not in ("formulae", "paragraph_marks", "inputs", "witness", "produced_by", "numbering", "totals", "position_census", "web_format"):
        v = dev[k]
        if isinstance(v, dict):
            print("DEV", k, "dict", len(v), list(v.keys())[:12])
        elif isinstance(v, list):
            print("DEV", k, "list", len(v), (repr(v[0])[:160] if v else ""))
        else:
            print("DEV", k, type(v).__name__, repr(v)[:100])
plan = j("strategy_plan_Acts.json")
print("PLAN top keys:", [(k, type(v).__name__, len(v) if isinstance(v, (list, dict)) else "") for k, v in plan.items()])
for k, v in plan.items():
    if isinstance(v, list) and v and isinstance(v[0], dict):
        print("PLAN", k, "item keys", list(v[0].keys()))
    elif isinstance(v, dict):
        print("PLAN", k, "dict keys", list(v.keys())[:15])
om = j("web_greek_offset_map.json")
print("ZONE0", json.dumps(om["zones"][0])[:300])
print("PERCH1", json.dumps(om["per_chapter"]["1"]))
vc = j("web_greek_verse_check.json")
print("VC per_chapter 19", json.dumps(vc["per_chapter"]["19"]), "flags0", json.dumps(vc["crosswalk_flags"][0])[:200])
print("VC nia0", json.dumps(vc["verses_not_in_all_three"][0])[:200])
# web clean line shapes
shapes = collections.Counter()
ex = {}
with open(os.path.join(A, "Acts_web_clean.txt"), encoding="utf-8") as f:
    for line in f:
        s = line.rstrip("\n")
        m = re.match(r"^(=====|\[v\]|¶|\s*\|+|\s+|$)", s)
        key = (m.group(1) if m else s[:6]) + ("<text>" if s.startswith("¶") and len(s) > 1 else "")
        if s.startswith(" "):
            key = "SP:" + s[:4]
        shapes[key] += 1
        ex.setdefault(key, s[:50])
for k, n in shapes.most_common(20):
    print("WEBSHAPE", repr(k), n, repr(ex[k]))
