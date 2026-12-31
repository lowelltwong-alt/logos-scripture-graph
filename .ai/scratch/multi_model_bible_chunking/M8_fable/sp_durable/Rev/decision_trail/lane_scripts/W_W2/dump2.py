import json, sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
REV = SP / "Rev"
W = Path(__file__).resolve().parent
inv = json.loads((REV / "rev_device_inventory.json").read_text(encoding="utf-8"))
csc = inv["citation_sweep_constants"]
out = []
out.append("top keys: %s" % list(inv.keys()))
out.append("csc keys sample: %s" % [k for k in csc if not k.endswith("_PAIRS")])
out.append("attribution: %r" % inv["attribution"])
def inrange(c, v):
    return (c == 1 and v >= 17) or c in (2, 3) or (c == 4 and v <= 2)
for fam, role in csc["family_role"].items():
    prs = [tuple(x) for x in csc[fam + "_PAIRS"]]
    hit = [p for p in prs if inrange(*p)]
    if hit:
        out.append("FAMILY %s role=%s members=%s hits=%s" % (fam, role, csc["family_members"].get(fam), hit))
        sp = csc.get(fam + "_SBL_ONLY_PAIRS")
        if sp:
            out.append("   SBL_ONLY: %s" % sp)
# formulae for members of those families
fams = [f for f in csc["family_role"] if any(inrange(*tuple(x)) for x in csc[f + "_PAIRS"])]
for f in fams:
    for mem in csc["family_members"].get(f, []):
        fo = inv["formulae"][mem]
        out.append("FORMULA %s (%s): kind=%s pattern=%s rp_count=%s sbl_count=%s" % (
            mem, f, fo.get("pattern_kind"), fo.get("pattern"), fo.get("rp_count"), fo.get("sbl_count")))
        dis = fo.get("witness_disagreements")
        if dis:
            out.append("   disagreements: %s" % json.dumps(dis, ensure_ascii=False)[:400])
        out.append("   keys: %s" % list(fo.keys()))
out.append("for_fable_end_review: %s" % json.dumps(inv.get("for_fable_end_review"), ensure_ascii=False)[:3000])
(W / "dump_dev.txt").write_text("\n".join(out), encoding="utf-8")
plan = json.loads((REV / "strategy_plan_Rev.json").read_text(encoding="utf-8"))
o2 = ["plan keys: %s" % list(plan.keys())]
for p in plan["parts"]:
    if p["id"] == "W2":
        o2.append(json.dumps(p, ensure_ascii=False))
for p in plan["parents"]:
    if p["id"] in ("P03", "P04", "P05", "P06", "P07", "P08", "P09", "P10", "P11"):
        o2.append(json.dumps(p, ensure_ascii=False))
for k in plan:
    if k not in ("parts", "parents"):
        s = json.dumps(plan[k], ensure_ascii=False)
        if any(t in s for t in ("2:", "3:", "W2", "P04", "P10", "proclamation", "LETTER", "HEARING", "VICTOR")):
            o2.append("== %s: %s" % (k, s[:2500]))
(W / "dump_plan.txt").write_text("\n".join(o2), encoding="utf-8")
print("ok")
