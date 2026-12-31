import json, sys
from pathlib import Path
sys.dont_write_bytecode = True
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
REV = SP / "Rev"
out = Path(sys.argv[1])
L = []
d = json.loads((REV / "rev_device_inventory.json").read_text(encoding="utf-8"))
csc = d["citation_sweep_constants"]
L.append("inventory top keys: %s" % sorted(d.keys()))
L.append("csc keys sample: %s" % sorted(k for k in csc if not k.endswith("_PAIRS"))[:40])
lo, hi = (3, 20), (6, 2)
for fam, role in sorted(csc["family_role"].items()):
    prs = sorted(tuple(x) for x in csc.get(fam + "_PAIRS", []))
    inr = [p for p in prs if lo <= p <= hi]
    sbl_only = sorted(tuple(x) for x in csc.get(fam + "_SBL_ONLY_PAIRS", []))
    sin = [p for p in sbl_only if lo <= p <= hi]
    if inr or sin:
        L.append("FAM %s role=%s members=%s rp_in=%s sbl_only_in=%s" % (fam, role, csc["family_members"].get(fam), ["%d:%d" % p for p in inr], ["%d:%d" % p for p in sin]))
L.append("attribution: %r" % d.get("attribution"))
# formulae for members hit in range
fams_hit = set()
for fam in csc["family_role"]:
    prs = [tuple(x) for x in csc.get(fam + "_PAIRS", [])]
    if any(lo <= p <= hi for p in prs):
        fams_hit.add(fam)
for fam in sorted(fams_hit):
    for mem in csc["family_members"][fam]:
        f = d["formulae"].get(mem, {})
        L.append("FORMULA %s/%s kind=%s pattern=%s rp_verses_in=%s" % (fam, mem, f.get("pattern_kind"), f.get("pattern"),
                 [v for v in (f.get("rp_verses") or f.get("verses_rp") or []) if isinstance(v, str) and (v.startswith("4:") or v.startswith("5:") or v.startswith("Rev.4.") or v.startswith("Rev.5."))]))
# departures
dep = json.loads((REV / "rev_web_departures.v1.json").read_text(encoding="utf-8"))
L.append("departures keys: %s count=%s" % (sorted(dep.keys()), dep.get("count")))
for e in dep["departure_list"]:
    if e["ref"].startswith(("Rev.4.", "Rev.5.")):
        L.append("DEP %s" % json.dumps(e, ensure_ascii=False))
# plan
plan = json.loads((REV / "strategy_plan_Rev.json").read_text(encoding="utf-8"))
L.append("plan keys: %s" % sorted(plan.keys()))
for p in plan["parents"]:
    if p["id"] in ("P10", "P11", "P12", "P13"):
        L.append("PARENT %s" % json.dumps(p, ensure_ascii=False))
for p in plan["parts"]:
    if p["id"] == "W3":
        L.append("PART %s" % json.dumps(p, ensure_ascii=False))
for k in plan:
    v = plan[k]
    s = json.dumps(v, ensure_ascii=False)
    if k not in ("parents", "parts") and any(t in s for t in ("4:", "5:", "P11", "P12", "W3", "throne", "Rev.4", "Rev.5")):
        if isinstance(v, list):
            for it in v:
                si = json.dumps(it, ensure_ascii=False)
                if any(t in si for t in ("4:1", "4:11", "5:1", "5:9", "5:10", "P11", "P12", "W3", "throne", "Rev.4", "Rev.5", "hymn")):
                    L.append("PLAN[%s] %s" % (k, si[:1500]))
        else:
            L.append("PLAN[%s] (dict/str) %s" % (k, s[:600]))
out.write_text("\n".join(L) + "\n", encoding="utf-8")
print("lines", len(L))
