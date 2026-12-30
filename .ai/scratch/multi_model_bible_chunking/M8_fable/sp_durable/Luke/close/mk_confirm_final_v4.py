"""The one confirm record the closer reads, with step 4 added: one fresh reader of the one row corrected after a reader of the decision record found a false statement in it (rows v6). Steps 1 to 3 are taken as confirm.final.v3.json has them.
usage, from SP: mk_confirm_final_v4.py CONFIRM_FINAL_V3.json L2.json ROWS_V5 ROWS_V6 NEEDS.json REMARKS.json OUT"""
import hashlib, json, sys
from pathlib import Path
j = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); rows = lambda p: {r["decision_id"]: r for r in map(json.loads, filter(str.strip, Path(p).read_text(encoding="utf-8").split("\n")))}  # noqa: E731
f3, l2, v5, v6, needs, rem, out = sys.argv[1:8]; C, Z = j(f3), j(l2); A, B = rows(v5), rows(v6); E = []
if C["rows_sha256"] != sha(v5): E.append("the record of steps 1 to 3 is not bound to the rows it names")
if Z["rows_sha256"] != sha(v6): E.append("step 4 is not bound to the final rows")
if C["verdict"] != "pass": E.append("steps 1 to 3 did not pass")
if list(A) != list(B) or any(A[k]["span"] != B[k]["span"] or A[k]["confidence"] != B[k]["confidence"] for k in B): E.append("an id, a span or a confidence changed")
ch = sorted(k for k in B if A[k] != B[k]); j4 = {r["decision_id"]: r for r in Z["rows"]}
if ch != sorted(j4) or ch != sorted(Z["checked_decision_ids"]): E.append("changed after step 3: %s, judged in step 4: %s" % (ch, sorted(j4)))
if Z["reviewer_model"] == Z["writer_model"]: E.append("the reader and the writer of step 4 are the same model")
ids = [k for k in B if k in set(C["checked_decision_ids"]) | set(j4)]; left = [k for k in j(needs)["closer_needs"] if k not in ids]
if left: E.append("rows the closer needs and nobody judged: %s" % left)
if E: sys.exit("REFUSED: " + "; ".join(E))
R = j(rem); a = "one fresh reader on the final rows:"; b = "one fresh reader on the rows after that (rows sha256 %s):" % sha(v5); assert C["note"].count("Three steps.") == C["note"].count(a) == 1; ok = all(r["verdict"] == "pass" for r in j4.values())
o = C | {"rows_sha256": sha(v6), "checked_decision_ids": ids, "verdict": "pass" if ok else "fail", "assembled_by": "mk_confirm_final_v4.py", "remarks": R["remarks"],
    "note": C["note"].replace("Three steps.", "Four steps.").replace(a, b) + " Step 4, one fresh reader on the final rows: %s, whose sentence on the woes at 11:42-44 a reader of the decision record had found false, was corrected in two fields and read whole with its neighbours and with RP and SBLGNT: %s. Its packet again left out the WEB text, by the orchestrator's fault: the builder had not been fixed after the same fault in step 3. The WEB quotations of the row and its two neighbours, 18 in all, were then checked by script and stand word for word at the cited verse, and the two statements the reader could not tell were checked by script: the count of G0709 holds, and the licence names hold against the editions' own licence files; a point of wording on the WEB goes to the end review. Its pass covers the edges, the neighbours and every claim on the Greek and the paragraph marks." % (", ".join(ch), Z["verdict"])}
o["rows"] = [j4.get(r["decision_id"], r) if r["decision_id"] in j4 else r for r in C["rows"]] + [r for k, r in j4.items() if k not in {x["decision_id"] for x in C["rows"]}]
Path(out).write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print("verdict", o["verdict"], "|", len(ids), "rows checked | step 4:", ch)
