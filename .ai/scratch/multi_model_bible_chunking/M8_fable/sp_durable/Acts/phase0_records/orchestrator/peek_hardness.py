"""Print selected fields of the Acts hardness entry (read-only). usage: peek_hardness.py SP"""
import json
import sys
from pathlib import Path

sp = Path(sys.argv[1])
d = json.loads((sp / "campaign" / "hardness_batch_02.json").read_text(encoding="utf-8"))
items = d if isinstance(d, list) else next(v for v in d.values() if isinstance(v, list))
e = [x for x in items if isinstance(x, dict) and x.get("book") == "Acts"][0]
print("keys:", sorted(e))
for k in ("ecclesial_contestedness", "literature_type_difficulty", "connections", "translation_difficulty"):
    print("==", k, ":", e["evidence"][k])
for k in ("boundary_risk", "uncertainty", "track", "notes"):
    if k in e:
        print("==", k, ":", e[k])
