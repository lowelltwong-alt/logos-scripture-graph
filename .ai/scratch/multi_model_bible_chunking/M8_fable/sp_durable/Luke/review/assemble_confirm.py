"""Turn the confirm reader's answers into the confirm.json that lean_close_book.py reads. It judges nothing: verdict is
"pass" only when every row passes and every asked change is settled.
ANSWERS.json (the confirm reader writes it): {"reviewer_model": "...", "rows": [{"decision_id", "verdict": "pass"|"fail", "kind":
  "boundary"|"fact", "note"}], "items": [{"n", "settled": true|false, "note"}], "renumbered_table_read": true,
  "open_end_rulings": [{"span", "ruling": "accept"|"fix", "reason"}]}   a fail, or a change not settled, needs a note.
A change that was asked for and not made (todo.json "not_made") goes into confirm.json as "declined", with the reason given and
this reader's own note; settling one therefore needs a note too.
FIRST.json (Dnn.json, one for each part, written before that part's rows are opened): {"part": 11, "reviewer_model": "...", "places": [{"at": "18:31", "turn": "yes"|"close"|"no", "why": "..."}],
  "elsewhere": [{"at": "19:5", "why": "..."}]}   every place the part's text file lists, once. This script checks that they are complete and that a row passed against the reader's own "no" at one of its edges says why;
  measure_confirm.py checks from the run's record that each was written before the rows were opened and never changed.
usage: assemble_confirm.py --todo todo.json --first D01.json D02.json ... --answers ANSWERS.json (or A01.json A02.json ..., one for each part of the packet) --rows FINAL_ROWS --model MODEL --writer-model MODEL --out confirm.json"""
import argparse, hashlib, json, sys
from pathlib import Path
ap = argparse.ArgumentParser()
for k in ("todo", "answers", "rows", "model", "writer-model", "out"): ap.add_argument("--" + k, required=True, **({"nargs": "+"} if k == "answers" else {}))
ap.add_argument("--first", nargs="+", default=[])
a = ap.parse_args(); j = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); T, X = j(a.todo), j(a.answers[0]); E = []; words = lambda s: len(str(s or "").split())  # noqa: E731
if T.get("parts") or len(a.answers) > 1:
    Y = [j(p) for p in a.answers]; X = {"reviewer_model": a.model if all(y.get("reviewer_model") == a.model for y in Y) else [y.get("reviewer_model") for y in Y], "rows": [r for y in Y for r in y.get("rows") or []], "items": sorted((i for y in Y for i in y.get("items") or []), key=lambda i: T["items"].index(i.get("n")) if i.get("n") in T["items"] else 10 ** 9), "renumbered_table_read": any(y.get("renumbered_table_read") is True for y in Y), "open_end_rulings": [o for y in Y for o in y.get("open_end_rulings") or []]}
    if len(Y) != len(T.get("parts") or []): E.append("%d answer files for %d parts" % (len(Y), len(T.get("parts") or [])))
    for y, p in zip(Y, T.get("parts") or []):
        if sorted(str(r.get("decision_id")) for r in y.get("rows") or []) != sorted(p["rows"]) or sorted(str(i.get("n")) for i in y.get("items") or []) != sorted(map(str, p["items"])): E.append("part %d: its answer file does not answer exactly its rows and items" % p["part"])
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
TURN, FP = {}, [p for p in T.get("parts") or [] if "places" in p]
if FP:
    if len(a.first) != len(FP): E.append("--first: %d files for %d parts" % (len(a.first), len(FP)))
    for f, p in zip(a.first, FP):
        x = j(f); at = [str(q.get("at")) for q in x.get("places") or []]; n = "%s (part %d)" % (Path(f).name, p["part"])
        if x.get("part") != p["part"] or x.get("reviewer_model") != a.model: E.append("%s: part or model is not right" % n)
        if sorted(at) != sorted(p["places"]): E.append("%s: missing %s, extra or double %s" % (n, [v for v in p["places"] if v not in at][:6], [v for v in at if v not in p["places"] or at.count(v) > 1][:6]))
        for q in x.get("places") or []:
            if q.get("turn") not in ("yes", "close", "no") or words(q.get("why")) < 3: E.append("%s %s: turn must be yes, close or no, with a reason" % (n, q.get("at")))
        for q in x.get("elsewhere") or []:
            if not __import__("re").fullmatch(r"\d+:\d+", str(q.get("at"))) or words(q.get("why")) < 3: E.append("%s: elsewhere needs a verse such as 19:5 and a reason" % n)
        TURN[p["part"]] = {str(q.get("at")): q.get("turn") for q in x.get("places") or []}
    FR = [json.loads(l) for l in Path(a.rows).read_text(encoding="utf-8").split("\n") if l.strip()]; v1 = lambda z: "%s:%s" % tuple(z.split("-")[0].split(".")[-2:]); EDGE = {z["decision_id"]: [v1(z["span"])] + ([v1(y["span"])] if y else []) for z, y in zip(FR, FR[1:] + [None])}; V = {z.get("decision_id"): z for z in R}  # noqa: E731
    for p in FP:
        for k in p["rows"]:
            no = [e for e in EDGE.get(k, []) if TURN.get(p["part"], {}).get(e) == "no"]
            if no and V.get(k, {}).get("verdict") == "pass" and words(V[k].get("note")) < 6: E.append("%s: you had answered no at %s and now pass the row; its note must say what changed your mind" % (k, ", ".join(no)))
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
       "boundary_failures": [r["decision_id"] for r in fail if r["kind"] == "boundary"], "rows": R, "items": I, "fix_list_sha256": T["fix_list_sha256"], "answers_sha256": hashlib.sha256(Path(a.answers[0]).read_bytes()).hexdigest() if len(a.answers) == 1 else {Path(p).name: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in a.answers}, **({"first_judgements": {"files": {Path(q).name: hashlib.sha256(Path(q).read_bytes()).hexdigest() for q in a.first}, "limit": "Written from the text of each part before that part's rows were opened. The reader had read the book plan first, and rows of earlier parts, so these judgements are not independent of the plan."}} if FP else {}), "assembled_by": "assemble_confirm.py"}
with open(a.out, "xb") as fh: fh.write((json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"status": "WRITTEN", "verdict": rec["verdict"], "boundary_failures": rec["boundary_failures"], "failed_rows": [r["decision_id"] for r in fail], "items_not_settled": [i["n"] for i in left]})); sys.exit(0)
