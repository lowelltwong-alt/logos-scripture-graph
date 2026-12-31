"""Print chosen fields of landed rows for the orchestrator's reading. usage: readrows.py ROWS FIELDS(comma) [ID ...]"""
import json, sys
from pathlib import Path
ids = set(sys.argv[3:])
for r in map(json.loads, Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()):
    if ids and r["decision_id"] not in ids: continue
    print("##", r["decision_id"], r["span"], r.get("confidence"), "|", r.get("boundary_label", ""))
    for f in sys.argv[2].split(","): v = r.get(f); print("  [%s] %s" % (f, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)))
