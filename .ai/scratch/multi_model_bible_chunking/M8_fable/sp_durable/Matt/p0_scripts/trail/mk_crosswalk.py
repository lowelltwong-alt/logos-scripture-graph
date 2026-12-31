"""From the numbers the writers gave, over the numbers the readers and the judge saw, to the numbers of the final rows: every row, by script and by its verses.
usage: mk_crosswalk.py SP FINAL_ROWS OUT.json"""
import hashlib, json, re, sys
from pathlib import Path
SP, FN, O = map(Path, sys.argv[1:4]); L = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]; h = lambda p: hashlib.sha256(p.read_bytes()).hexdigest(); RV, C0 = SP / "Matt/review/r1/reviewed_rows.jsonl", SP / "Matt/decision_trail/Matt_number_crosswalk.v1.json"  # noqa: E731
v = lambda s: (lambda x: (x[0], x[-1]))([tuple(map(int, m)) for m in re.findall(r"\.(\d+)\.(\d+)", s)]); C = json.loads(C0.read_text(encoding="utf-8")); W = {}  # noqa: E731
for x in C["rows"]: W.setdefault(x["decision_id"], []).append(x["writer_decision_id"])
old, new = L(RV), sorted(L(FN), key=lambda r: r["chunk_index_in_book"]); meet = lambda a, b: a[0] <= b[1] and b[0] <= a[1]; inside = lambda a, b: b[0] <= a[0] and a[1] <= b[1]; M, seen = [], set()  # noqa: E731
if C["rows_sha256"] != h(RV): sys.exit("REFUSED: the first crosswalk is not for the reviewed rows")
for r in old:
    to = [n for n in new if meet(v(n["span"]), v(r["span"]))]; seen |= {n["decision_id"] for n in to}; same = len(to) == 1 and to[0]["span"] == r["span"]
    if not to: sys.exit("REFUSED: no final row holds %s" % r["span"])
    if same and to[0]["decision_id"] != r["decision_id"]: sys.exit("REFUSED: %s has the same verses and another number" % r["decision_id"])
    M.append({"writer_decision_id": W[r["decision_id"]], "reviewed_decision_id": r["decision_id"], "reviewed_place": r["chunk_index_in_book"], "reviewed_verses": r["span"], "final": [{"decision_id": n["decision_id"], "place": n["chunk_index_in_book"], "verses": n["span"]} for n in to],
              "change": "same verses" if same else "joined with others" if len(to) == 1 and all(inside(v(q["span"]), v(to[0]["span"])) for q in old if meet(v(q["span"]), v(to[0]["span"]))) else "divided" if len(to) > 1 and all(v(r["span"])[0] <= v(n["span"])[0] and v(n["span"])[1] <= v(r["span"])[1] for n in to) else "edge moved"})
if seen != {n["decision_id"] for n in new}: sys.exit("REFUSED: a final row without an old one")
ids = {r["decision_id"] for r in old}; fin = {n["decision_id"] for n in new}; ch = [m for m in M if m["change"] != "same verses"]
D = {"schema": "matt_number_crosswalk.v2", "book": "Matt", "note": "decision_id is a name and not a place: a passage keeps the number of its first part when rows were joined or divided, and a passage split off takes a new number at the end, so the numbers no longer run in the order of the text; chunk_index_in_book does.", "first_crosswalk": {"path": "sp_durable/Matt/decision_trail/Matt_number_crosswalk.v1.json", "sha256": h(C0)}, "from_rows_sha256": h(RV), "to_rows_sha256": h(FN), "numbers_gone": sorted(ids - fin), "numbers_new": sorted(fin - ids), "changed": len(ch), "rows": M}
with open(O, "xb") as fh: fh.write((json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(len(M), "old rows,", len(new), "final; gone", [x[-3:] for x in D["numbers_gone"]], "new", [x[-3:] for x in D["numbers_new"]]); [print(" ", m["reviewed_decision_id"][-3:], m["reviewed_verses"], m["change"], [(n["decision_id"][-3:], n["verses"]) for n in m["final"]]) for m in ch]
