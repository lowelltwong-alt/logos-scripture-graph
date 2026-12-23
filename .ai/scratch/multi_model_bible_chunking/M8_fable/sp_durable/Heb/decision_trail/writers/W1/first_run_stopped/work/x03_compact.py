"""Compact summary of x02_inv.json plus PAIRS format. Writes only into this work dir."""
import json, sys
from pathlib import Path
sys.dont_write_bytecode = True
OUT = Path(__file__).resolve().parent
SPH = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb")
d = json.loads((OUT / "x02_inv.json").read_text(encoding="utf-8"))
inv = json.loads((SPH / "heb_device_inventory.json").read_text(encoding="utf-8"))
lines = []
for name, h in d["formula_hits_in_range"].items():
    fam = inv["formulae"][name]["family"]
    lines.append("%s [%s] rp=%s sbl=%s pos_rp=%s quotes_rp=%s" % (
        name, fam, ",".join(x.replace("Heb.", "") for x in h.get("verses_rp", [])),
        ",".join(x.replace("Heb.", "") for x in h.get("verses_sbl", [])),
        {k.replace("Heb.", ""): v for k, v in h.get("positions_rp", {}).items()},
        {k.replace("Heb.", ""): v for k, v in h.get("quotes_rp", {}).items()}))
csc = inv["citation_sweep_constants"]
lines.append("CITATION_PAIRS sample: %r" % (csc["CITATION_PAIRS"][:3],))
lines.append("family_role: %r" % csc["family_role"])
lines.append("family_members: %r" % csc["family_members"])
lines.append("G3 keys: %r" % list(d["G3"].keys()))
for k, v in d["G3"].items():
    s = json.dumps(v, ensure_ascii=False)
    lines.append("G3.%s: %s" % (k, s[:700]))
lines.append("allocation_seams: %s" % json.dumps(d["allocation_seams"], ensure_ascii=False)[:600])
lines.append("attribution: %s" % json.dumps(d["attribution"], ensure_ascii=False))
lines.append("G1: %s" % json.dumps(d["G1"], ensure_ascii=False)[:900])
for x in d["fable_items"]:
    lines.append("FABLE: %s" % json.dumps(x, ensure_ascii=False)[:600])
for rc in d["reading_candidates_in_range"]:
    lines.append("RC: %s" % json.dumps(rc, ensure_ascii=False)[:300])
(OUT / "x03_compact.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print(len(lines))
