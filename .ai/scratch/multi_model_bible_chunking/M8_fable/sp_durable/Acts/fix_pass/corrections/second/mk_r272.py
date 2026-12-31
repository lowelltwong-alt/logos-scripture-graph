"""R272: the two end-review items as ruled (095 marked as a remark, 132 as false; the ruling named), from the draft the coordinating session saw. Only `note` changes and `marked_as` is added.
usage: mk_r272.py DRAFT.jsonl OUT.jsonl (create-only)"""
import json, sys
from pathlib import Path
R = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").split("\n") if l.strip()]
M = {"Acts-ROWS-095": "a remark in the reader's later answer; the reader did not call the sentence false", "Acts-ROWS-132": "false, in the reader's finding K4-13; the reader's own list of false row statements does not name it"}
A = "(the coordinating session's ruling R253, point 2)"
out = []
if sorted(M) != sorted(r["id"] for r in R): sys.exit("REFUSED: other items")
for r in R:
    if r["note"].count(A) != 1: sys.exit("REFUSED: note")
    r["note"] = r["note"].replace(A, "(the coordinating session's rulings R253, point 2, and R272, point 1)")
    n = {}
    for k, v in r.items():
        n[k] = v
        if k == "row_sentence": n["marked_as"] = M[r["id"]]
    out.append(n)
with open(sys.argv[2], "xb") as f: f.write("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in out).encode("utf-8"))
print(len(out))
