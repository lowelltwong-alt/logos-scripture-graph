"""W1 extraction 2: device-inventory hits in 1:1-3:3 only. Writes only into this work dir."""
import json, sys
from pathlib import Path
sys.dont_write_bytecode = True
SPH = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb")
OUT = Path(__file__).resolve().parent
inv = json.loads((SPH / "heb_device_inventory.json").read_text(encoding="utf-8"))
RNG = {(1, v) for v in range(1, 15)} | {(2, v) for v in range(1, 19)} | {(3, v) for v in range(1, 4)}

def key(r):
    r = r.split(":", 1)[-1] if r.startswith(("web:", "rp:", "sbl:")) else r
    p = r.split(".")
    if len(p) == 3 and p[0] == "Heb":
        try:
            return (int(p[1]), int(p[2]))
        except ValueError:
            return None
    if ":" in r:
        a, b = r.split(":", 1)
        try:
            return (int(a), int(b))
        except ValueError:
            return None
    return None

def inr(x):
    return isinstance(x, str) and key(x) in RNG

out = {}
f0 = next(iter(inv["formulae"].values()))
out["formula_entry_fields"] = list(f0.keys())
hits = {}
for name, e in inv["formulae"].items():
    rec = {}
    for k, v in e.items():
        if isinstance(v, list):
            sel = [x for x in v if inr(x)]
            if sel:
                rec[k] = sel
        elif isinstance(v, dict):
            sel = {k2: v2 for k2, v2 in v.items() if inr(k2)}
            if sel:
                rec[k] = sel
    if rec:
        rec["_role"] = e.get("role") or e.get("onset_candidate")
        rec["_pattern"] = e.get("pattern")
        hits[name] = rec
out["formula_hits_in_range"] = hits
csc = inv["citation_sweep_constants"]
out["family_members"] = csc["family_members"]
out["family_role"] = csc["family_role"]
pairs = {}
for k, v in csc.items():
    if k.endswith("_PAIRS") and isinstance(v, list):
        sel = [x for x in v if (isinstance(x, str) and inr(x)) or (isinstance(x, list) and any(inr(y) for y in x if isinstance(y, str)))]
        if sel:
            pairs[k] = sel
out["pairs_in_range"] = pairs
out["reading_candidates_in_range"] = [rc for rc in inv["reading_candidates"] if any(inr(y) for y in rc.values() if isinstance(y, str))]
out["G3"] = {k: (v if len(json.dumps(v, ensure_ascii=False)) < 1500 else "<long>") for k, v in inv["gaps"]["G3"].items()}
out["allocation_seams"] = inv["totals"]["allocation_seams"]
out["attribution"] = inv["attribution"]
out["G1"] = inv["gaps"]["G1"]
out["fable_items"] = [x for x in inv["for_fable_end_review"] if any(t in json.dumps(x, ensure_ascii=False) for t in ("1:", "2:", "Heb.1.", "Heb.2."))]
(OUT / "x02_inv.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print("formulas hit", len(hits), "pairs keys", list(pairs.keys()), "rc", len(out["reading_candidates_in_range"]))
