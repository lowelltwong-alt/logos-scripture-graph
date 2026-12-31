"""The one confirm record the closer reads: the three confirm sittings as they stand (rows v3), and the reader of the second fix round (rows v4).
A row counts as checked if a confirm sitting judged it and it has not changed since, or if the later reader judged it as it now stands, or if it was in the table of rows whose content never changed.
usage, from SP: mk_confirm_final.py CONFIRM_V3.json S1.json S2.json ROWS_V3 ROWS_V4 NEEDS.json REMARKS.json OUT"""
import hashlib, json, sys
from pathlib import Path
j = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); rows = lambda p: {r["decision_id"]: r for r in map(json.loads, filter(str.strip, Path(p).read_text(encoding="utf-8").split("\n")))}  # noqa: E731
c3, s1, s2, v3, v4, needs, rem, out = sys.argv[1:9]; C, X = j(c3), [j(s1), j(s2)]; A, B = rows(v3), rows(v4); E = []
if C["rows_sha256"] != sha(v3): E.append("the first record is not bound to the rows it names")
if any(x["rows_sha256"] != sha(v4) for x in X): E.append("a later record is not bound to the final rows")
if list(A) != list(B) or any(A[k]["span"] != B[k]["span"] for k in A): E.append("ids or spans changed between the two")
changed = {k for k in B if A[k] != B[k]}; later = {k for x in X for k in x["checked_decision_ids"]}; first = set(C["checked_decision_ids"])
if changed - later: E.append("changed rows the later reader did not judge: %s" % sorted(changed - later))
ids = [k for k in B if k in later or (k in first and k not in changed)]; left = [k for k in j(needs)["closer_needs"] if k not in ids]
if left: E.append("rows the closer needs and nobody judged: %s" % left)
if E: sys.exit("REFUSED: " + "; ".join(E))
R = j(rem); one = {r["decision_id"]: r for r in C["rows"]}
o = C | {"rows_sha256": sha(v4), "checked_decision_ids": ids, "verdict": "pass" if C["verdict"] == "pass" and all(x["verdict"] == "pass" for x in X) else "fail", "assembled_by": "mk_confirm_final.py",
    "note": "Two steps. Step 1, three sittings on the rows before the second fix round (rows sha256 %s): 94 rows read whole with RP, SBLGNT and WEB, 90 asked changes, 8 rows read as a table; all passed. Step 2, two sittings on the final rows after the second fix round: the %d rows that round changed, in device_notes only, and %d neighbours no sitting had judged, read whole with the SBLGNT text of their verses only. %s" % (C["rows_sha256"], len(changed), len(later - changed), R["note"]),
    "step_1": {"rows_sha256": C["rows_sha256"], "verdict": C["verdict"], "record_sha256": sha(c3), "rows": C["rows"]}, "step_2": [{"record_sha256": sha(p), "verdict": x["verdict"], "text_read": x["text_read"], "rows": x["rows"]} for p, x in ((s1, X[0]), (s2, X[1]))], "remarks": R["remarks"]}
o["rows"] = [next((r for x in X for r in x["rows"] if r["decision_id"] == k), one.get(k)) for k in ids if k in later or k in one]
with open(out, "xb") as h: h.write((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print("verdict", o["verdict"], "| rows checked", len(ids), "| changed", len(changed), "| later reader", len(later))
