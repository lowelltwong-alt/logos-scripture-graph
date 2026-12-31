"""R265 proof: which rows and fields differ between two rows files, and that no id, span, confidence or break changed.
usage: rows_only_this_changed.py BEFORE.jsonl AFTER.jsonl OUT.json   (OUT is create-only)"""
import hashlib, json, sys
from pathlib import Path
A, B, OUT = map(Path, sys.argv[1:4]); a, b = A.read_bytes(), B.read_bytes(); la, lb = a.splitlines(), b.splitlines(); ra, rb = [json.loads(x) for x in la], [json.loads(x) for x in lb]
sha = lambda x: hashlib.sha256(x).hexdigest()
assert len(la) == len(lb), "row count"
diff = [{"decision_id": y["decision_id"], "span": y["span"], "fields": {k: {"before_sha256": sha(json.dumps(x.get(k), ensure_ascii=False).encode()), "after_sha256": sha(json.dumps(y.get(k), ensure_ascii=False).encode())} for k in sorted(set(x) | set(y)) if x.get(k) != y.get(k)}} for x, y in zip(ra, rb) if x != y]
def words(x, y):
    p, q = x.split(" "), y.split(" "); return [[u, v] for u, v in zip(p, q) if u != v] if len(p) == len(q) else "different word counts"
for d in diff:
    x, y = (next(r for r in R if r["decision_id"] == d["decision_id"]) for R in (ra, rb))
    for k, v in d["fields"].items():
        if isinstance(x[k], str) and isinstance(y[k], str): v["words_that_differ"] = words(x[k], y[k])
same = {k: [r.get(k) for r in ra] == [r.get(k) for r in rb] for k in ("decision_id", "span", "confidence", "chunk_index_in_book", "unit_type", "parent_collection", "continuation", "review_status")}
breaks = lambda R: [r["span"].split("-")[-1] for r in R]
o = {"schema": "m8_rows_diff_proof.v1", "ruling": "R265", "before": {"path": A.as_posix(), "sha256": sha(a)}, "after": {"path": B.name, "sha256": sha(b)}, "rows": len(ra), "row_lines_with_other_bytes": sum(x != y for x, y in zip(la, lb)), "changed": diff, "same_in_every_row": same, "breaks_same": breaks(ra) == breaks(rb)}
o["pass"] = all(same.values()) and o["breaks_same"] and o["row_lines_with_other_bytes"] == len(diff) == 1 and list(diff[0]["fields"]) == ["strongest_rejected_alternative"]
with open(OUT, "x", encoding="utf-8", newline="\n") as f: json.dump(o, f, ensure_ascii=False, indent=1); f.write("\n")
print("pass", o["pass"], "| lines", o["row_lines_with_other_bytes"], "|", json.dumps(diff, ensure_ascii=False)[:420]); sys.exit(0 if o["pass"] else 1)
