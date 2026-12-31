"""Compare two executions' answers to the same pack, item by item (by n): way, row, field and new text. For NOTES when a re-run differs from a refused run
(the coordinating session's ruling of 2026-12-22: if e2 differs from e1, e2 stands, and the differences are listed). Writes OUT.json (create-only), prints counts
and each differing item compactly. usage: compare_answers.py A.jsonl B.jsonl OUT.json [LABEL_A LABEL_B]"""
import collections, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); la, lb = (sys.argv[4], sys.argv[5]) if len(sys.argv) > 5 else ("A", "B")
def per_item(p):
    d = {}
    for a in (json.loads(l) for l in Path(p).read_text(encoding="utf-8").splitlines() if l.strip()):
        for n in a.get("ns", []): d[n] = {"way": a.get("way"), "row": a.get("row"), "field": a.get("field"), "new": a.get("new"), "why": a.get("why")}
    return d
A, B = per_item(sys.argv[1]), per_item(sys.argv[2]); diffs = []
for n in sorted(set(A) | set(B)):
    a, b = A.get(n), B.get(n)
    if a is None or b is None or a["way"] != b["way"] or (a["way"] == b["way"] == "FIX" and (a["new"], a["field"]) != (b["new"], b["field"])):
        diffs.append({"n": n, la: a, lb: b})
kinds = collections.Counter("%s->%s" % ((d[la] or {}).get("way"), (d[lb] or {}).get("way")) for d in diffs)
out = {"a": sys.argv[1], "b": sys.argv[2], "items_a": len(A), "items_b": len(B), "differing_items": len(diffs), "kinds": dict(kinds), "diffs": diffs}
with open(sys.argv[3], "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({k: out[k] for k in ("items_a", "items_b", "differing_items", "kinds")}))
for d in diffs:
    a, b = d[la] or {}, d[lb] or {}
    print("n%s %s %s | %s %s | %s %s" % (d["n"], a.get("row") or b.get("row"), a.get("field") or b.get("field"), la, a.get("way"), lb, b.get("way")))
