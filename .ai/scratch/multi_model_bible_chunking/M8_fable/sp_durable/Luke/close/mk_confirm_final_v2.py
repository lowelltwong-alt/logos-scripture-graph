"""The one confirm record the closer reads. Step 1: three confirm sittings (rows v3). Step 2: two sittings after the second and last fix round (rows v4). Step 3: one fresh reader of the one row corrected after that (rows v5).
A row counts as checked if the last reader to judge it judged it as it now stands, or if it was in the table of rows whose content never changed. A fail of an earlier step counts as answered only if a later step judged that row and passed it.
usage, from SP: mk_confirm_final_v2.py CONFIRM_V3.json S1.json S2.json L1.json ROWS_V3 ROWS_V4 ROWS_V5 NEEDS.json REMARKS.json OUT"""
import hashlib, json, sys
from pathlib import Path
j = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); rows = lambda p: {r["decision_id"]: r for r in map(json.loads, filter(str.strip, Path(p).read_text(encoding="utf-8").split("\n")))}  # noqa: E731
c3, s1, s2, l1, v3, v4, v5, needs, rem, out = sys.argv[1:11]; C, X, Z = j(c3), [j(s1), j(s2)], j(l1); A, B, D = rows(v3), rows(v4), rows(v5); E = []
if C["rows_sha256"] != sha(v3): E.append("step 1 is not bound to the rows it names")
if any(x["rows_sha256"] != sha(v4) for x in X): E.append("step 2 is not bound to the rows it names")
if Z["rows_sha256"] != sha(v5): E.append("step 3 is not bound to the final rows")
if not list(A) == list(B) == list(D) or any(not A[k]["span"] == B[k]["span"] == D[k]["span"] for k in D): E.append("ids or spans changed between the steps")
ch2 = {k for k in B if A[k] != B[k]}; ch3 = {k for k in D if B[k] != D[k]}; j1 = {r["decision_id"]: r for r in C["rows"]}; j2 = {r["decision_id"]: r for x in X for r in x["rows"]}; j3 = {r["decision_id"]: r for r in Z["rows"]}; first = set(C["checked_decision_ids"])
if ch2 - set(j2): E.append("changed in round 2 and not judged in step 2: %s" % sorted(ch2 - set(j2)))
if ch3 - set(j3): E.append("changed after round 2 and not judged in step 3: %s" % sorted(ch3 - set(j3)))
ids = [k for k in D if k in j3 or (k in j2 and k not in ch3) or (k in first and k not in ch2 | ch3)]; left = [k for k in j(needs)["closer_needs"] if k not in ids]
if left: E.append("rows the closer needs and nobody judged: %s" % left)
last = {k: j3.get(k) or j2.get(k) or j1.get(k) for k in ids}; failed = sorted(k for k, r in last.items() if r and r["verdict"] != "pass"); mended = sorted(k for J in (j1, j2) for k, r in J.items() if r["verdict"] != "pass" and k not in failed)
if E: sys.exit("REFUSED: " + "; ".join(E))
R = j(rem); ok = C["verdict"] == "pass" and not failed
o = C | {"rows_sha256": sha(v5), "checked_decision_ids": ids, "verdict": "pass" if ok else "fail", "assembled_by": "mk_confirm_final_v2.py",
    "note": "Three steps. Step 1, three sittings on the rows before the second fix round (rows sha256 %s): 94 rows read whole with RP, SBLGNT and WEB, 90 asked changes, 8 rows read as a table; all passed. Step 2, two sittings on the rows after the second and last fix round (rows sha256 %s): the %d rows that round changed, in device_notes only, and %d neighbours no sitting had judged, read whole with the SBLGNT text of their verses only; %d passed and %s failed. Step 3, one fresh reader on the final rows: %s, whose one false sentence was then corrected, read whole with RP and SBLGNT: %s. Its packet left out the WEB text by the orchestrator's fault, and the row's three WEB quotations were then checked by script. %s" % (C["rows_sha256"], sha(v4), len(ch2), len(set(j2) - ch2), sum(r["verdict"] == "pass" for r in j2.values()), ", ".join(k for k, r in j2.items() if r["verdict"] != "pass") or "none", ", ".join(sorted(ch3)), Z["verdict"], R["note"]),
    "step_1": {"rows_sha256": C["rows_sha256"], "verdict": C["verdict"], "record_sha256": sha(c3), "rows": C["rows"]}, "step_2": [{"rows_sha256": x["rows_sha256"], "record_sha256": sha(p), "verdict": x["verdict"], "text_read": x["text_read"], "rows": x["rows"]} for p, x in ((s1, X[0]), (s2, X[1]))],
    "step_3": {"rows_sha256": Z["rows_sha256"], "record_sha256": sha(l1), "verdict": Z["verdict"], "text_read": "RP and SBLGNT, 3:21-4:13. The reader's own file also names the WEB; its packet did not print it.", "rows": Z["rows"]}, "failed_then_corrected_and_passed": mended, "remarks": R["remarks"]}
o["rows"] = [last[k] for k in ids if last[k]]
with open(out, "xb") as h: h.write((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print("verdict", o["verdict"], "| rows checked", len(ids), "| changed in round 2:", len(ch2), "| after it:", sorted(ch3), "| failed, then mended:", mended, "| still failed:", failed)
