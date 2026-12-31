"""s01: probe the structure of the pinned Acts inventories; prints keys, counts and short slices only."""
import json
import sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
A = SP / "Acts"
sys.stdout.reconfigure(encoding="utf-8")


def short(x, n=160):
    s = json.dumps(x, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...(%d chars)" % len(s)


dev = json.loads((A / "acts_device_inventory.json").read_text(encoding="utf-8"))
print("DEV keys:", list(dev.keys()))
for k, v in dev.items():
    if k in ("families", "for_fable_end_review"):
        continue
    print("  DEV", k, short(v, 220))
fam = dev.get("families")
if isinstance(fam, dict):
    for name, f in fam.items():
        if isinstance(f, dict):
            print("FAM", name, {kk: (len(vv) if isinstance(vv, (list, dict)) else vv) for kk, vv in f.items()
                                if kk not in ("description",)})
        else:
            print("FAM", name, short(f))
elif isinstance(fam, list):
    for f in fam:
        print("FAM", short(f, 300))
print("FFER count", len(dev.get("for_fable_end_review", [])))
for x in dev.get("for_fable_end_review", []):
    print("  ITEM", short(x, 400))

pm = json.loads((A / "pmarks_Acts.json").read_text(encoding="utf-8"))
print("PM keys:", list(pm.keys()))
for k, v in pm.items():
    print("  PM", k, type(v).__name__, (len(v) if isinstance(v, (list, dict)) else ""), short(v, 140))

om = json.loads((A / "web_greek_offset_map.json").read_text(encoding="utf-8"))
print("OM keys:", list(om.keys()))
for z in om.get("zones", []):
    print("  ZONE", short(z, 200))
inv = json.loads((A / "verse_inventory.json").read_text(encoding="utf-8"))
print("INV", short({k: v for k, v in inv.items()}, 400))
chk = json.loads((A / "web_greek_verse_check.json").read_text(encoding="utf-8"))
print("CHK keys", list(chk.keys()))
