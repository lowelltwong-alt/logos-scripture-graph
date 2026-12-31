"""Installed record_packet/papers.json + reader R6b (a fresh grading read of the three passages whose record was corrected after R6
read it). R1-R6 stay byte-unchanged; R6b's entry names the record it reads (disputes 16f706638352, saved as
decision_trail/versions/disputes.16f706638352.json). usage: papers_add_r6b.py INSTALLED R6B_PAPERS OUT"""
import hashlib, json, sys
b = open(sys.argv[1], "rb").read(); assert hashlib.sha256(b).hexdigest()[:12] == "b8bcfa81a477"
d = json.loads(b); assert (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8") == b
n = json.load(open(sys.argv[2], encoding="utf-8")); r = n["readers"][0]; assert r["reader"] == "R6b" and [x["reader"] for x in d["readers"]] == ["R1", "R2", "R3", "R4", "R5", "R6"]
r = dict(r); r["disputes_sha256"] = n["disputes_sha256"]; r["rows_sha256"] = n["rows_sha256"]
r["added"] = "2026-12-22: R6's findings corrected the entries of W1-006, W4-005 and W6-007 after its read; the trail check accepts a later change only when a reader in force read the record in its current form, so a fresh grading read of the corrected entries (the decision-index session's form, answer_rev_r6_entries_fixed_after_read_2026-12-22T125718Z.md)"
d["readers"].append(r); out = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); open(sys.argv[3], "wb").write(out)
print("papers b8bcfa81a477 ->", hashlib.sha256(out).hexdigest()[:12], "| R6b reads", r["disputes_sha256"][:12])
