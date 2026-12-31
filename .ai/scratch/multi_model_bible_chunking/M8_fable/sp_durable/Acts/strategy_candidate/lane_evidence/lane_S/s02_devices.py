"""s02: device-inventory families as compact verse lists (C:V), plus the overlay, the usage notes and the gaps keys."""
import json
import sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
A = SP / "Acts"
sys.stdout.reconfigure(encoding="utf-8")
dev = json.loads((A / "acts_device_inventory.json").read_text(encoding="utf-8"))


def cv(r):
    r = r.split(":")[-1]
    _, c, v = r.split(".")
    return (int(c), int(v))


def fmt(refs):
    return " ".join("%d:%d" % x for x in sorted({cv(r) for r in refs}))


fams = {}
print("FORMULAE", len(dev["formulae"]))
for name, f in dev["formulae"].items():
    fam = f.get("family")
    rp = f.get("verses_rp") or []
    sb = f.get("verses_sbl") or []
    fams.setdefault(fam, set()).update(cv(r) for r in rp)
    extra = {k: v for k, v in f.items() if k not in ("family", "gloss", "pattern", "verses_rp", "verses_sbl",
                                                     "constraints", "count_rp", "count_sbl", "quotes_rp",
                                                     "quotes_sbl")}
    print("F %-26s %-22s rp=%s sbl=%s %s" % (name, fam, f.get("count_rp"), f.get("count_sbl"),
                                             json.dumps(extra, ensure_ascii=False)[:120] if extra else ""))
print()
for fam, s in sorted(fams.items(), key=lambda kv: str(kv[0])):
    print("FAMILY %s (%d verses RP union): %s" % (fam, len(s), " ".join("%d:%d" % x for x in sorted(s))))
print()
print("OVERLAY")
for o in dev["we_section_overlay"]:
    hits = {k: v for k, v in o.get("family_hits_rp", {}).items() if v}
    rest = {k: v for k, v in o.items() if k not in ("family_hits_rp",)}
    print(" ", json.dumps(rest, ensure_ascii=False)[:300])
    print("   hits:", {k: fmt(v) for k, v in hits.items()})
print("HOW")
for h in dev["how_these_are_used"]:
    print(" -", h)
print("GAPS keys", list(dev["gaps"].keys()))
for k, v in dev["gaps"].items():
    print("  GAP", k, json.dumps({kk: vv for kk, vv in v.items() if kk != "measured"}, ensure_ascii=False)[:400])
print("CSC keys", list(dev["citation_sweep_constants"].keys()))
pmk = dev["paragraph_marks"]
print("PM keys", list(pmk.keys()))
for k, v in pmk.items():
    if isinstance(v, dict):
        print("  PMK", k, {kk: (vv if not isinstance(vv, list) else len(vv)) for kk, vv in v.items()})
rc = dev["reading_candidates"]
print("RC", len(rc), "classes", sorted({x.get("class") for x in rc}))
print("RC families", sorted({x.get("family") for x in rc}))
