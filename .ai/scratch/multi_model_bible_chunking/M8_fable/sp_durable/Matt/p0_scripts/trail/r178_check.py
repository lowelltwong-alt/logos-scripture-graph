"""R178 items (all routed files): count, which carry rows_sha256 and of which rows file, and whether every decision_id exists in the given rows with its span unchanged from b6. usage: r178_check.py SP_MATT"""
import collections, glob, json, sys
from pathlib import Path
B = Path(sys.argv[1]); fe = B / "fable_end_review"
L = lambda p: [json.loads(l) for l in Path(p).read_text(encoding="utf-8").split("\n") if l.strip()]
b6 = {r["decision_id"]: r["span"] for r in L(B / "review/r1/rows_fixed.b6.jsonl")}; b7 = {r["decision_id"]: r["span"] for r in L(B / "review/r1/rows_fixed.b7.jsonl")}
files = [fe / "routed_items.v1.jsonl"] + sorted(fe.glob("routed_items.addendum_*.jsonl")); c = collections.Counter(); bad = []
for f in files:
    for x in L(f):
        if not x["id"].startswith("R178"): continue
        c[f.name] += 1; c["sha:" + str(x.get("rows_sha256", "none"))[:12]] += 1
        for d in x.get("decision_ids", []):
            if d not in b7 or b7[d] != b6.get(d): bad.append((x["id"], d))
print(dict(c)); print("ids missing or span changed:", bad[:10], len(bad)); print("spans b6==b7:", b6 == b7)
