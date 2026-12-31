"""amend_k29b.py OLD_RECEIPTS RULES.txt OUT UTC : a second amendment row for K29 that quotes the four rule lines shown before its answers (R255 point 2). Lines are copied from RULES.txt."""
import json, sys
from pathlib import Path
old, rules, out, utc = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]; b = old.read_bytes(); assert b.endswith(b"\n") and b"\r" not in b and not out.exists()
rows = [json.loads(x) for x in b.decode("utf-8").splitlines()]; ex = "acts_record_K29_a1#e7"; am = [r for r in rows if r.get("record_kind") == "amendment" and r.get("amends_execution_id") == ex]; assert len(am) == 1 and "4 of its 14 lines at call 3" in am[0]["corrected_value"]
L = [x.strip() for x in rules.read_text(encoding="utf-8").splitlines()]; assert len(L) == 14
new = {"schema": "m8_attempt_receipt.v1", "record_kind": "amendment", "book": "Acts", "attempt_id": "acts_record_K29_a1", "amends_execution_id": ex, "field": "outcome", "recorded_value": am[0]["corrected_value"],
 "corrected_value": "As in the amendment of %s, with the four lines named: before K29 wrote its answers, the output of call 3 (17:24:54Z) showed it lines 1 to 4 of the word lookup's 14 rule lines, whole, and no part of lines 5 to 14. None of the four names a passage, a break of ours or another reader's result. K29's report stands (R255 point 2)." % am[0]["recorded_at"],
 "lines_shown_before_the_answers": L[:4], "tier": "MEASURED: which_lines.py over the run's own record, sha256 1b17a59ca2ed4c62e34290941a05c13de31f17a3f513462d6873bf8179a0a5f4; the lines are copied from the lookup's own output",
 "reason": "R255 point 2 asks the receipt to quote the lines and to say whether any of them names a passage, a break or another reader's result.", "outcome": None, "recorded_by": "orchestrator", "recorded_at": utc}
out.write_bytes(b + (json.dumps(new, ensure_ascii=False) + "\n").encode("utf-8")); print("rows", len(rows), "->", len(rows) + 1)
