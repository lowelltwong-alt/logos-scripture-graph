"""Sibling audit of joined fix lists: for every FIX_LIST.b1-bN.json, each item's 'from' ('batch k item m') must name FIX_LIST.bk.json's item m with the same rows, fields and
'wrong' text; reports per joined list how many items hold and how many don't (first 5). usage (from SP/Matt/review/r1): audit_from.py"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))  # noqa: E731
batch = {int(m.group(1)): {x["n"]: x for x in J(p)["items"]} for p in Path(".").glob("FIX_LIST.b*.json") for m in [re.fullmatch(r"FIX_LIST\.b(\d+)\.json", p.name)] if m}
for p in sorted(Path(".").glob("FIX_LIST.b1-b*.json"), key=lambda p: int(re.findall(r"b1-b(\d+)", p.name)[0])):
    if ".pre_" in p.name: continue
    ok, bad = 0, []
    for it in J(p)["items"]:
        m = re.fullmatch(r"batch (\d+) item (\d+)", str(it.get("from"))); src = batch.get(int(m.group(1)), {}).get(int(m.group(2))) if m else None
        if src and all(src.get(k) == it.get(k) for k in ("rows", "fields", "wrong")): ok += 1
        else: bad.append((it["n"], it.get("from")))
    print(p.name, "items", ok + len(bad), "hold", ok, "wrong", len(bad), bad[:5])
print("batch lists:", sorted(batch))
