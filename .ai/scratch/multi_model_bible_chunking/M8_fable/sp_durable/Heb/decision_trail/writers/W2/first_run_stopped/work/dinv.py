"""W2 lane: summarise heb_device_inventory.json for a verse window (read-only). Usage: dinv.py C.V C.V [--struct]"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
SPH = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb")
d = json.loads((SPH / "heb_device_inventory.json").read_text(encoding="utf-8"))
if "--struct" in sys.argv:
    print("top:", list(d.keys()))
    f = d.get("formulae") or d.get("formula") or {}
    print("formulae type", type(f).__name__, len(f))
    if isinstance(f, dict):
        k0 = next(iter(f)); print("first key", k0, "fields", list(f[k0].keys()))
    csc = d["citation_sweep_constants"]
    print("csc keys:", list(csc.keys()))
    print("attribution:", d.get("attribution"))
    print("family_role:", csc.get("family_role"))
    sys.exit(0)
order = []
inv = json.loads((SPH / "verse_inventory.json").read_text(encoding="utf-8"))
for c in sorted(inv["chapters"], key=int):
    for v in range(1, inv["chapters"][c] + 1):
        order.append((int(c), v))
def cv(s):
    s = s.replace("Heb.", "")
    c, v = s.replace(":", ".").split("."); return int(c), int(v)
a, b = cv(sys.argv[1]), cv(sys.argv[2])
win = set(order[order.index(a):order.index(b) + 1])
f = d.get("formulae")
for k, e in f.items():
    hits = []
    for side in ("verses_rp", "verses_sbl"):
        for r in e.get(side, []) or []:
            try:
                x = cv(r)
            except Exception:
                continue
            if x in win:
                hits.append(("ver", "%d:%d" % x, side[-3:].strip("_")))
    if hits:
        rp = sorted({h[1] for h in hits if h[0] == "ver" and h[2] == "rp"}, key=lambda s: cv(s))
        sb = sorted({h[1] for h in hits if h[2] == "sbl"}, key=lambda s: cv(s))
        print("%-28s fam=%-16s role=%-16s onset=%s RP=%s SBL=%s" % (k, e.get("family"), e.get("const_family"), e.get("onset_candidate"), rp, sb if sb != rp else "same"))
