"""Print the Acts plan's top keys, its parts (id + range) and a few pmarks counts. Read-only."""
import json
import sys
from pathlib import Path

BK = Path(sys.argv[1])
plan = json.loads((BK / "strategy_plan_Acts.json").read_text(encoding="utf-8"))
pm = json.loads((BK / "pmarks_Acts.json").read_text(encoding="utf-8"))
print("plan keys:", sorted(plan))
parts = plan.get("parts") or plan.get("writer_parts") or []
print("parts:", len(parts))
for p in parts:
    print("  ", {k: p[k] for k in p if k in ("id", "part", "part_id", "range", "start", "end", "verses", "first", "last")})
print("pmarks keys:", sorted(pm))
d = pm.get("rp_sbl_differences")
print("rp_sbl_differences:", type(d).__name__, len(d) if hasattr(d, "__len__") else d)
