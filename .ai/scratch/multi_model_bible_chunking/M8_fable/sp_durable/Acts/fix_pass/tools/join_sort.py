"""Join the triage sorting pages into one JSONL and count it; check that every item of the triage file has exactly one sorting line.
usage: join_sort.py TRIAGE.md OUT.jsonl PAGE.jsonl ..."""
import json, re, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
tri, op = sys.argv[1:3]; pages = sys.argv[3:]
items = Counter()
cur = None
for l in open(tri, encoding="utf-8"):
    m = re.match(r"## (M8-Acts-\d{3}) ", l)
    if m: cur = m.group(1)
    m = re.match(r"### ITEM (\S+) \|", l)
    if m: items[(cur, m.group(1))] += 1
rows = [json.loads(l) for p in pages for l in open(p, encoding="utf-8") if l.strip()]
got = Counter((r["entry"], r["field"]) for r in rows)
missing = sorted(k for k in items if k not in got); extra = sorted(k for k in got if k not in items); dup = sorted(k for k, v in got.items() if v > 1)
with open(op, "w", encoding="utf-8", newline="\n") as fh:
    for r in rows: fh.write(json.dumps(r, ensure_ascii=False) + "\n")
print(json.dumps({"triage_items": sum(items.values()), "distinct_entry_field": len(items), "sorted_lines": len(rows), "classes": Counter(r["class"] for r in rows),
                  "real_faults": [r["entry"][-3:] + " " + r["field"] for r in rows if r["class"] == "real_fault"],
                  "pattern_U_notes": sum(1 for r in rows if "pattern U" in r.get("note", "")), "missing": missing, "extra": extra, "dup": dup}, ensure_ascii=False))
