"""Append one free-form unit (a JSON file) to items.jsonl and set the cursor. args: <unit.json> <NEXT>"""
import json, os, sys
WORK = os.path.dirname(os.path.abspath(__file__))
u = json.load(open(os.path.join(WORK, sys.argv[1]), encoding="utf-8"))
rows = {}
for l in open(os.path.join(WORK, "draft_book.jsonl"), encoding="utf-8").read().splitlines():
    if l.strip():
        r = json.loads(l); rows[r["decision_id"]] = r
if "check_once" in u:
    c = u["check_once"]; n = rows[c["row_id"]][c["field"]].count(c["text"])
    print("sentence occurs in", c["row_id"], c["field"], ":", n)
    if n != 1: raise SystemExit("not once")
p = os.path.join(WORK, "items.jsonl")
prev = [l for l in open(p, encoding="utf-8").read().splitlines() if l.strip()]
unit = {"schema": "m8_review_delta.v1", "attempt_id": "rev_review_wbc_a1", "execution_id": "rev_review_wbc_a1#e1", "unit": len(prev) + 1, "accepted": False, "body": u}
with open(p, "a", encoding="utf-8", newline="\n") as f: f.write(json.dumps(unit, ensure_ascii=False) + "\n")
with open(os.path.join(WORK, "cursor.json"), "w", encoding="utf-8", newline="\n") as f: f.write(json.dumps({"next": sys.argv[2], "saved": len(prev) + 1}) + "\n")
print("saved units", len(prev) + 1, "next", sys.argv[2])
