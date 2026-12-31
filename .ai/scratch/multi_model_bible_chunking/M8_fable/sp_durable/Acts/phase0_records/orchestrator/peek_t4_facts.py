"""Print the Acts facts the T4 brief states: pmarks tally, and top-level key differences Rom vs Acts (pmarks, inventory,
inventory totals). Read-only."""
import json
import sys
from pathlib import Path

SP = Path(sys.argv[1])
pa = json.loads((SP / "Acts/pmarks_Acts.json").read_text(encoding="utf-8"))
pr = json.loads((SP / "Rom/pmarks_Rom.json").read_text(encoding="utf-8"))
ia = json.loads((SP / "Acts/acts_device_inventory.json").read_text(encoding="utf-8"))
ir = json.loads((SP / "Rom/rom_device_inventory.json").read_text(encoding="utf-8"))
print("acts tally:", json.dumps(pa.get("tally"), ensure_ascii=False))
print("pmarks acts-only:", sorted(set(pa) - set(pr)))
print("pmarks rom-only:", sorted(set(pr) - set(pa)))
print("inventory acts-only:", sorted(set(ia) - set(ir)))
print("inventory rom-only:", sorted(set(ir) - set(ia)))
ta, tr = ia.get("totals", {}), ir.get("totals", {})
print("totals acts-only:", sorted(set(ta) - set(tr)) if isinstance(ta, dict) else type(ta).__name__)
print("totals rom-only:", sorted(set(tr) - set(ta)) if isinstance(tr, dict) else type(tr).__name__)
print("rp_sbl_differences:", len(pa.get("rp_sbl_differences", [])))
