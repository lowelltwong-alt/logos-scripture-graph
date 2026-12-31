"""P16 (orchestrator, 2026-12-22, on item 35 under 155): for change items other than boundary items, the fix log's rows decide which entries list them.
usage: p_k12.py GEN_IN GEN_OUT (create-only)"""
import sys
t = open(sys.argv[1], encoding="utf-8").read()
old = 'and (i["kind"] == "boundary" or d in i["rows"] or d in (FL[i["n"]].get("rows") or {}))]'
assert t.count(old) == 1, t.count(old); t = t.replace(old, 'and (i["kind"] == "boundary" or d in (FL[i["n"]].get("rows") or {}))]')
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(t); print("ok")
