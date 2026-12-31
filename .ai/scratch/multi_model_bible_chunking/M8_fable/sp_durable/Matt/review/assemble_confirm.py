"""Turn the confirm reader's answers into the confirm.json that lean_close_book.py reads. It judges nothing: verdict is
"pass" only when every row passes and every asked change is settled.
ANSWERS.json (the confirm reader writes it): {"reviewer_model": "...", "rows": [{"decision_id", "verdict": "pass"|"fail", "kind":
  "boundary"|"fact", "note"}], "items": [{"n", "settled": true|false, "note"}], "renumbered_table_read": true,
  "open_end_rulings": [{"span", "ruling": "accept"|"fix", "reason"}]}   a fail, or a change not settled, needs a note.
A change that was asked for and not made (todo.json "not_made") goes into confirm.json as "declined", with the reason given and
this reader's own note; settling one therefore needs a note too.
Where join_sittings.py joined several sittings, todo.json names the answers that a later sitting replaced; they are not counted, and they stay in confirm.json under read_again.
usage: assemble_confirm.py --todo todo.json --answers ANSWERS.json (or A01.json A02.json ..., one for each part of the packet) --rows FINAL_ROWS --model MODEL --writer-model MODEL --out confirm.json"""
import argparse, hashlib, json, sys
from pathlib import Path
ap = argparse.ArgumentParser()
for k in ("todo", "answers", "rows", "model", "writer-model", "out"): ap.add_argument("--" + k, required=True, **({"nargs": "+"} if k == "answers" else {}))
ap.add_argument("--own-first", help="own_first.json from open_part.py finish; needed where the packet says text_first"); a = ap.parse_args(); j = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); T, X = j(a.todo), j(a.answers[0]); E = []; words = lambda s: len(str(s or "").split())  # noqa: E731
if T.get("parts") or len(a.answers) > 1:
    Y = [j(p) for p in a.answers]; X = {"reviewer_model": a.model if all(y.get("reviewer_model") == a.model for y in Y) else [y.get("reviewer_model") for y in Y], "rows": [r for y in Y for r in y.get("rows") or []], "items": sorted((i for y in Y for i in y.get("items") or []), key=lambda i: T["items"].index(i.get("n")) if i.get("n") in T["items"] else 10 ** 9), "renumbered_table_read": any(y.get("renumbered_table_read") is True for y in Y), "open_end_rulings": [o for y in Y for o in y.get("open_end_rulings") or []]}
    if len(Y) != len(T.get("parts") or []): E.append("%d answer files for %d parts" % (len(Y), len(T.get("parts") or [])))
    for y, p in zip(Y, T.get("parts") or []):
        if sorted(str(r.get("decision_id")) for r in y.get("rows") or []) != sorted(p["rows"]) or sorted(str(i.get("n")) for i in y.get("items") or []) != sorted(map(str, p["items"])): E.append("part %d: its answer file does not answer exactly its rows and items" % p["part"])
again = []; rp = T.get("replaced") or {}
if rp:
    RR, RI = ({(p, k): q for p, k, q in rp[x]} for x in ("rows", "items")); keepr, keepi = [], []
    for y, p in zip(Y, T["parts"]):
        for r in y.get("rows") or []: (again.append({"decision_id": r["decision_id"], "part": p["part"], "read_again_in_part": RR[(p["part"], r["decision_id"])], "earlier_verdict": r.get("verdict"), "earlier_kind": r.get("kind"), "earlier_note": r.get("note")}) if (p["part"], r["decision_id"]) in RR else keepr.append(r))
        for i in y.get("items") or []: (again.append({"item": i["n"], "part": p["part"], "answered_again_in_part": RI[(p["part"], i["n"])], "earlier_settled": i.get("settled"), "earlier_note": i.get("note")}) if (p["part"], i["n"]) in RI else keepi.append(i))
    X["rows"] = keepr; X["items"] = sorted(keepi, key=lambda i: T["items"].index(i["n"]) if i["n"] in T["items"] else 10 ** 9)
if T.get("text_first"):
    q = j(a.own_first) if a.own_first else {}; h = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
    if q.get("status") != "PASS" or [p["answers_sha256"] for p in q["parts"]] != [h(p) for p in a.answers] or [p["part"] for p in q["parts"]] != [p["part"] for p in T["parts"]]: E.append("run open_part.py finish first: the reader's own division of every part must be sealed before its rows were opened, and the answers must be the ones that finish read")
fsha = hashlib.sha256(Path(a.rows).read_bytes()).hexdigest()
if fsha != T["rows_sha256"]: E.append("the rows are not the ones in the packet")
if X.get("reviewer_model") != a.model: E.append("the answers name model %r, not %s" % (X.get("reviewer_model"), a.model))
if a.model == a.writer_model: E.append("the confirm reader may not run on the writer's model")
R, I = X.get("rows") or [], X.get("items") or []; ids, ns = [r.get("decision_id") for r in R], [i.get("n") for i in I]
if sorted(map(str, ids)) != sorted(T["judge_rows"]): E.append("rows answered do not match the packet: missing %s, extra or double %s" % ([x for x in T["judge_rows"] if x not in ids][:6], [x for x in ids if x not in T["judge_rows"] or ids.count(x) > 1][:6]))
if sorted(map(str, ns)) != sorted(map(str, T["items"])): E.append("items answered do not match the list: missing %s" % [x for x in T["items"] if x not in ns][:6])
for r in R:
    if r.get("verdict") not in ("pass", "fail"): E.append("%s: verdict %r" % (r.get("decision_id"), r.get("verdict")))
    if r.get("verdict") == "fail" and (r.get("kind") not in ("boundary", "fact") or words(r.get("note")) < 6): E.append("%s: a fail needs kind boundary or fact and a note a fixer can act on" % r.get("decision_id"))
for i in I:
    if not isinstance(i.get("settled"), bool): E.append("item %s: settled must be true or false" % i.get("n"))
    if i.get("settled") is True and i.get("n") in {x["n"] for x in T["not_made"]} and words(i.get("note")) < 6: E.append("item %s was not made: say in a note what in the text bears that out" % i.get("n"))
    if i.get("settled") is False and words(i.get("note")) < 6: E.append("item %s: not settled needs a note" % i.get("n"))
if T["renumbered_rows"] and X.get("renumbered_table_read") is not True: E.append("the table of renumbered rows was not read")
for o in X.get("open_end_rulings") or []:
    if o.get("ruling") not in ("accept", "fix") or words(o.get("reason")) < 4: E.append("open end %s: ruling or reason missing" % o.get("span"))
if E: print(json.dumps({"status": "REFUSED", "errors": E[:12]}, ensure_ascii=False)); sys.exit(2)
fail = [r for r in R if r["verdict"] == "fail"]; left = [i for i in I if not i["settled"]]
said = {i["n"]: i.get("note") for i in I if i["settled"]}; D = {}
for x in T["not_made"]:
    for r in x["rows"] if x["n"] in said else []: D.setdefault(r, []).append("item %s: %s. The confirm reader: %s" % (x["n"], str(x["why"]).rstrip("."), said[x["n"]]))
rec = {"book": T["book"], "reviewer_model": a.model, "rows_sha256": fsha, "checked_decision_ids": T["judge_rows"] + T["renumbered_rows"], "verdict": "fail" if fail or left else "pass", "declined": [{"decision_id": r, "reason": " | ".join(v)} for r, v in sorted(D.items())], "open_end_rulings": X.get("open_end_rulings") or [],
       "note": "%d rows read whole with their text; %d rows whose position number or a neighbour's alone changed were read as a table, their content compared by script." % (len(T["judge_rows"]), len(T["renumbered_rows"])),
       "boundary_failures": [r["decision_id"] for r in fail if r["kind"] == "boundary"], "rows": R, "items": I, "fix_list_sha256": T["fix_list_sha256"], "answers_sha256": hashlib.sha256(Path(a.answers[0]).read_bytes()).hexdigest() if len(a.answers) == 1 else {Path(p).name: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in a.answers}, "assembled_by": "assemble_confirm.py", **({"read_again": again} if again else {})}
with open(a.out, "xb") as fh: fh.write((json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"status": "WRITTEN", "verdict": rec["verdict"], "boundary_failures": rec["boundary_failures"], "failed_rows": [r["decision_id"] for r in fail], "items_not_settled": [i["n"] for i in left]})); sys.exit(0)
