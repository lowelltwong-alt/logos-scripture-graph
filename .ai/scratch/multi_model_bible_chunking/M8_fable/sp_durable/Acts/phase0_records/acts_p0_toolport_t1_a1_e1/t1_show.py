"""Print selected keys of OUT/measure.json (args: key names; 'csc:<key>' reads the Acts inventory's
citation_sweep_constants; 'inv:<key>' a top-level inventory key)."""
import json, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T1")
M = json.loads((OUT / "measure.json").read_text(encoding="utf-8"))
inv = json.loads((OUT / "mirror/M8/sp_durable/Acts/acts_device_inventory.json").read_text(encoding="utf-8"))
csc = inv["citation_sweep_constants"]
lim = 2500
for a in sys.argv[1:]:
    if a.startswith("lim="):
        lim = int(a[4:]); continue
    if a.startswith("csc:"):
        v = csc.get(a[4:])
    elif a.startswith("inv:"):
        v = inv.get(a[4:])
    else:
        v = M.get(a)
    print("##", a, json.dumps(v, ensure_ascii=False)[:lim])
