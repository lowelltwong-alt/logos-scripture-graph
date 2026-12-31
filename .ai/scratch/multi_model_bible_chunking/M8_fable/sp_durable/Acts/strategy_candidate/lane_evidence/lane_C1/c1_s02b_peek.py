import json, sys
sys.dont_write_bytecode = True
from c1_common import *
inv = rj("devinv")
csc = inv["citation_sweep_constants"]
print("family_members.SUMMARY_NOTICE", csc["family_members"]["SUMMARY_NOTICE"])
print("family_members.GROWTH_NOTICE", csc["family_members"]["GROWTH_NOTICE"])
print("family_role", json.dumps(csc["family_role"], ensure_ascii=False)[:600])
print("family_role_statement", csc["family_role_statement"][:900])
for k in csc:
    if k not in ("family_members", "family_role", "family_role_statement") and not k.endswith("_PAIRS"):
        print("csc key", k, repr(csc[k])[:300])
for f in csc["family_members"]["SUMMARY_NOTICE"]:
    e = inv["formulae"][f]
    print("FORMULA", f, "| gloss:", e["gloss"][:200], "| pattern:", e["pattern"], "| constraints:", repr(e["constraints"])[:300], "| rp:", e["verses_rp"], "| sbl:", e["verses_sbl"])
ctrl = [k for k in inv["formulae"] if "control" in k]
print("control formulae", len(ctrl), ctrl)
fams = {}
for k, e in inv["formulae"].items():
    fams.setdefault(e["family"], []).append(k)
print("families in formulae", {k: len(v) for k, v in fams.items()})
for i, it in enumerate(inv["for_fable_end_review"]):
    print("FFER", i, it["item"][:400])
print("how_these_are_used[1]", inv["how_these_are_used"][1][:500])
plan = rj("plan")
print("PLAN lens", json.dumps(plan["lens"], ensure_ascii=False)[:600])
print("PLAN cal_no_onset", json.dumps(plan["cal_no_onset"], ensure_ascii=False)[:1200])
for z in plan["zone_dispositions"]:
    print("PLAN zone", z["ref"], z["section"], "|", z["disposition"][:80])
for d in plan["device_review_items"]:
    print("PLAN dri", d["section"], "|", d["item"][:90], "|", d["disposition"][:60])
for s in plan["scrutiny_targets"]:
    print("PLAN st", s["section"], "|", s["target"], "|", s["disposition"][:50])
for q in plan["for_fable_end_review"]:
    print("PLAN ffer", q["question"][:110])
print("offmap zones", [(z.get("ref") or z.get("verse"), z.get("kind")) for z in rj("offmap")["zones"]])
print("offmap zone keys", list(rj("offmap")["zones"][0].keys()))
