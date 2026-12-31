"""Structure probe for lane L1 W9: prints key shapes only (no dumps)."""
import json, sys, importlib.util

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"


def shape(o, depth=0, maxd=2):
    if depth > maxd:
        return type(o).__name__
    if isinstance(o, dict):
        return {k: shape(v, depth + 1, maxd) for k, v in list(o.items())[:40]}
    if isinstance(o, list):
        return ["len=%d" % len(o)] + ([shape(o[0], depth + 1, maxd)] if o else [])
    if isinstance(o, str):
        return "str:" + o[:60]
    return o


def load(p):
    with open(SP + p, encoding="utf-8") as f:
        return json.load(f)


inv = load(r"\Rev\rev_device_inventory.json")
print("INV top:", list(inv.keys()))
for k in inv:
    if isinstance(inv[k], (dict, list)):
        s = json.dumps(shape(inv[k], 0, 1), ensure_ascii=False)
        print(" INV", k, s[:700])
pm = load(r"\Rev\pmarks_Rev.json")
print("PM top:", {k: type(v).__name__ for k, v in pm.items()})
for k in ("rp_paragraph_starts", "rp_paragraph_midverse", "web_paragraph_starts", "sbl_variant_sites", "rp_sbl_differences", "web_footnotes"):
    if k in pm:
        print(" PM", k, json.dumps(shape(pm[k], 0, 1), ensure_ascii=False)[:300])
dep = load(r"\Rev\rev_web_departures.v1.json")
print("DEP top:", json.dumps(shape(dep, 0, 1), ensure_ascii=False)[:900])
plan = load(r"\Rev\strategy_plan_Rev.json")
print("PLAN cal_no_onset:", json.dumps(shape(plan["cal_no_onset"], 0, 2), ensure_ascii=False)[:900])
print("PLAN device_review_items:", json.dumps(shape(plan["device_review_items"], 0, 1), ensure_ascii=False)[:400])
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rl)
print("REV_LIB names:", [n for n in dir(rl) if not n.startswith("__")])
print("WJ_SPACE_VERSES:", getattr(rl, "WJ_SPACE_VERSES", "ABSENT"))
