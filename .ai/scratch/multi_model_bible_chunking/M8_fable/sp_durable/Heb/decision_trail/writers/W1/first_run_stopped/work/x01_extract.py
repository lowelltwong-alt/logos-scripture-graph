"""W1 extraction: slices of the pinned Hebrews inputs for 1:1-3:3 only. Writes only into this work dir."""
import json, sys
from pathlib import Path
SPH = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb")
OUT = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
import importlib.util
spec = importlib.util.spec_from_file_location("heb_lib", SPH / "tools" / "heb_lib.py")
hl = importlib.util.module_from_spec(spec); sys.modules["heb_lib"] = hl; spec.loader.exec_module(hl)

W = hl.load_witnesses()
rng = [(1, v) for v in range(1, 15)] + [(2, v) for v in range(1, 19)] + [(3, v) for v in range(1, 4)]
lines = []
for k in rng:
    lines.append("== %d:%d" % k)
    lines.append("RP  " + W["rp"][k])
    lines.append("SBL " + W["sbl"][k])
    lines.append("WEB " + W["web"][k])
(OUT / "x01_texts.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

def inr(ref):
    try:
        _, c, v = ref.split(".")
        return (int(c), int(v)) in set(rng)
    except Exception:
        return False

pm = hl.load_pmarks()
pmo = {"top_keys": list(pm.keys())}
for key, val in pm.items():
    if isinstance(val, list):
        sel = [x for x in val if (isinstance(x, str) and inr(x)) or (isinstance(x, dict) and any(isinstance(y, str) and inr(y) for y in x.values()))]
        pmo[key] = sel
    elif isinstance(val, dict):
        sub = {}
        for k2, v2 in val.items():
            if inr(k2):
                sub[k2] = v2
            elif isinstance(v2, list):
                s2 = [x for x in v2 if (isinstance(x, str) and inr(x)) or (isinstance(x, dict) and any(isinstance(y, str) and inr(y) for y in x.values()))]
                if s2:
                    sub[k2] = s2
        pmo[key] = sub if sub else ("<dict keys: %s>" % list(val.keys())[:12])
    else:
        pmo[key] = val
(OUT / "x01_pmarks.json").write_text(json.dumps(pmo, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")

plan = json.loads((SPH / "strategy_plan_Heb.json").read_text(encoding="utf-8"))
po = {"top_keys": list(plan.keys())}
for key, val in plan.items():
    s = json.dumps(val, ensure_ascii=False)
    if len(s) < 600:
        po[key] = val
    elif isinstance(val, list):
        po[key] = [x for x in val if any(t in json.dumps(x, ensure_ascii=False) for t in ('"P01"', '"P02"', '"P03"', '"P04"', '"P05"', '"W1"', " 1:", " 2:", "1:5", "1:14", "2:9", "2:6", "1:1|", "1:1/1:2", "1:13"))]
    elif isinstance(val, dict):
        po[key] = {k: v for k, v in val.items() if any(t in k + json.dumps(v, ensure_ascii=False) for t in ("P01", "P02", "P03", "P04", "W1", "1:", "2:"))} or "<dict keys %s>" % list(val.keys())[:20]
(OUT / "x01_plan.json").write_text(json.dumps(po, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")

inv = json.loads((SPH / "heb_device_inventory.json").read_text(encoding="utf-8"))
io = {"top_keys": list(inv.keys())}
def walk_keys(d, depth=0, maxd=2):
    if isinstance(d, dict) and depth < maxd:
        return {k: walk_keys(v, depth + 1, maxd) for k, v in d.items()}
    if isinstance(d, list):
        return "<list %d>" % len(d)
    if isinstance(d, dict):
        return "<dict %d>" % len(d)
    return d if not isinstance(d, str) or len(d) < 120 else d[:120] + "..."
io["shape"] = walk_keys(inv, 0, 2)
(OUT / "x01_inv_shape.json").write_text(json.dumps(io, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print("texts", len(rng), "pmarks keys", len(pm), "plan keys", len(plan), "inv keys", len(inv))
