"""Read-only facts for the Acts T1 brief. usage: peek_t1.py SP"""
import ast
import json
import re
import sys
from pathlib import Path

sp = Path(sys.argv[1])
lib = (sp / "Acts/tools/acts_lib.py").read_text(encoding="utf-8")
t = ast.parse(lib)
print("acts_lib defs:", [n.name for n in t.body if isinstance(n, ast.FunctionDef)])
print("acts_lib consts:", [tg.id for n in t.body if isinstance(n, ast.Assign) for tg in n.targets
                           if isinstance(tg, ast.Name) and tg.id.isupper()])
inv = json.loads((sp / "Acts/acts_device_inventory.json").read_text(encoding="utf-8"))
print("inventory keys:", sorted(inv))
c = inv.get("citation_sweep_constants", {})
print("constants face:", c.get("face"), "| keys:", sorted(k for k in c if k != "face"))
print("nonempty SBL_ONLY:", {k: v for k, v in c.items() if k.endswith("_SBL_ONLY_PAIRS") and v})
for k in ("rom_key_crosswalk", "john_key_crosswalk", "consumer_keys_absent_in_acts", "consumer_keys_absent_in_rom"):
    if k in inv:
        print(k, "->", json.dumps(inv[k], ensure_ascii=False)[:500])
sw = (sp / "Rom/tools/citation_sweep.py").read_text(encoding="utf-8")
m = re.search(r"DEVICE_CLAIM_FAMILIES\s*=\s*(.{0,300})", sw)
print("Rom sweep DEVICE_CLAIM_FAMILIES:", m.group(1).split("\n")[0] if m else None, "| lines:", sw.count("\n"))
print("Rom sweep uses:", sorted(set(re.findall(r"rom_lib\.([A-Za-z_]+)", sw))))
tt = (sp / "Rom/tools/_test_tools_rom.py").read_text(encoding="utf-8")
print("Rom test lines:", tt.count("\n"), "| sections:", re.findall(r"#\s*-+\s*(?:section|SECTION)\s*(\d+[^\n]{0,60})", tt)[:20])
print("Rom test runs:", sorted(set(re.findall(r"\"([a-z_]+\.py)\"", tt))))
