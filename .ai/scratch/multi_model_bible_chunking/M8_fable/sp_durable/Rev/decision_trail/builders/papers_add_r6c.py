"""Installed record_packet/papers.json + reader R6c (one capped confirm read of the three passages whose stories were corrected after
R6b read them). R1-R6b stay unchanged; R6c's entry names the record it reads (disputes dd695dc769fc, saved as
decision_trail/versions/disputes.dd695dc769fc.json). usage: papers_add_r6c.py INSTALLED R6C_PAPERS OUT"""
import hashlib, json, sys
b = open(sys.argv[1], "rb").read(); assert hashlib.sha256(b).hexdigest()[:12] == "65b4cace72cd"
d = json.loads(b); assert (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8") == b
n = json.load(open(sys.argv[2], encoding="utf-8")); r = n["readers"][0]
assert r["reader"] == "R6c" and [x["reader"] for x in d["readers"]] == ["R1", "R2", "R3", "R4", "R5", "R6", "R6b"] and n["disputes_sha256"][:12] == "dd695dc769fc"
r = dict(r); r["disputes_sha256"] = n["disputes_sha256"]; r["rows_sha256"] = n["rows_sha256"]
r["added"] = "2026-12-22: R6b's findings corrected the stories of W1-006, W4-005 and W6-007 after its read; the trail check accepts a later change only when a reader in force read the record in its current form. One more confirm read, approved by the owner (lowell_answers_2026-12-21.md, section 2026-12-22T16:53:14Z, Revelation: \"Yes, both (Recommended)\")"
d["readers"].append(r); out = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); open(sys.argv[3], "wb").write(out)
print("papers 65b4cace72cd ->", hashlib.sha256(out).hexdigest()[:12], "| R6c reads", r["disputes_sha256"][:12])
