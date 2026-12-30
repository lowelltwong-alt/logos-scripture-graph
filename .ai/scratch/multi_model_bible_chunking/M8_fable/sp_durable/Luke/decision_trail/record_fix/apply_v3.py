"""Exact edits to the hand-written entries. usage: apply_v3.py EDITS IN_DIR OUT_DIR EMPTY.json (no new entries in this round)   (an old text stands exactly once in its field; no old text = add at the end)"""
import json, re, sys
from pathlib import Path
E = json.load(open(sys.argv[1], encoding="utf-8")); I, O = Path(sys.argv[2]), Path(sys.argv[3]); O.mkdir(parents=True, exist_ok=True); D = {p.name: json.load(open(p, encoding="utf-8")) for p in sorted(I.glob("b[0-9][0-9].json"))}; W = {k: n for n, d in D.items() for k in d}; bad = []
for e in E:
    d = D[W[e["id"]]][e["id"]]; t = d[e["field"]]
    if e["old"] is None: d[e["field"]] = t.rstrip() + " " + e["new"]
    elif t.count(e["old"]) != 1: bad.append((e["n"], e["id"], e["field"], e["because"], t.count(e["old"]), e["old"][:70]))
    else: d[e["field"]] = t.replace(e["old"], e["new"])
N = json.load(open(sys.argv[4], encoding="utf-8")); assert not set(N) & set(W); assert not N
if bad: print("NOT APPLIED", *bad, sep="\n"); sys.exit(1)
for n, d in D.items(): (O / n).write_bytes((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print("applied", len(E), "edits to", len({e["id"] for e in E}), "entries;", "new entries", list(N))
