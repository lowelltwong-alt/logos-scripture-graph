#!/usr/bin/env python3
"""Run lean_quality_check.check_rows on a draft rows file (default: rows.jsonl here)."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "checks"))
import lean_quality_check as q  # noqa: E402

path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "rows.jsonl"
rows = [json.loads(l) for l in path.open(encoding="utf-8") if l.strip()]
r = q.check_rows("Jonah", rows)
print(f"chunks={r['chunks']} verses={r['web_verses']} coverage_ok={r['coverage_ok']} unflagged_open_ends={len(r['open_ends'])}")
for e in r["errors"]: print("  error:", e)
for o in r["open_ends"]: print(f"  open end {o['span']}: ...{o['ends_with']}")
ids = [x.get("decision_id") for x in rows]
assert [x.get("chunk_index_in_book") for x in rows] == list(range(1, len(rows) + 1)), "chunk_index_in_book not 1..N"
assert len(set(ids)) == len(ids) and all(ids), "decision_id missing or duplicated"
sys.exit(0 if r["coverage_ok"] else 1)
