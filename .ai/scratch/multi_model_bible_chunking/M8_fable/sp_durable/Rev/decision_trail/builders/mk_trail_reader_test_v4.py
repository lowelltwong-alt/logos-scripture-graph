"""trail_reader_test.v4.json in the decision-index session's form (answer_rev_r6_entries_fixed_after_read_2026-12-22T125718Z.md):
readers = v3's as they stand + R6b; earlier_readers = R6 (with a note naming its kept version); grades for the three = R6b's report,
exactly; the test-level disputes_sha256 and read_version stay at v3's read. usage: mk_v4.py SP V3_EXPECT12 OUT"""
import hashlib, json, sys
from pathlib import Path
SP, exp, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); R = SP / "Rev"; sha = lambda b: hashlib.sha256(b).hexdigest()
v3p = R / "decision_trail/trail_reader_test.v3.json"; b3 = v3p.read_bytes(); assert sha(b3)[:12] == exp; d = json.loads(b3)
def rd(rel):
    b = (R / rel).read_bytes(); assert b"\r" not in b; return json.loads(b), sha(b)
r6, h6 = rd("decision_trail/readers/R6/record_check_R6.json"); rb, hb = rd("decision_trail/readers/R6b/record_check_R6b.json")
assert r6["disputes_sha256"].startswith("3b07e42d6ee0") and rb["disputes_sha256"].startswith("16f706638352") and rb["reader"] == "R6b"
assert sha((R / "decision_trail/versions/disputes.3b07e42d6ee0.json").read_bytes()) == r6["disputes_sha256"]
assert sha((R / "decision_trail/versions/disputes.16f706638352.json").read_bytes()) == rb["disputes_sha256"]
ids = {"W1-006", "W4-005", "W6-007"}; assert {g["decision_id"] for g in rb["grades"]} == ids and not any(g["decision_id"] in ids for g in d["grades"])
SPAN = {"W1-006": "Rev.1.12-Rev.1.16", "W4-005": "Rev.6.9-Rev.6.11", "W6-007": "Rev.13.11-Rev.13.18"}
d["readers"].append({"run": "rev_record_check_r6b_a1#e1", "model_ordered": "claude-fable-5-2", "record": "decision_trail/readers/R6b/record_check_R6b.json", "record_sha256": hb, "own_verdict": rb["verdict"], "read_disputes_sha256": rb["disputes_sha256"]})
d["earlier_readers"] = [{"run": "rev_record_check_r6_a1#e1", "model_ordered": "claude-fable-5-2", "record": "decision_trail/readers/R6/record_check_R6.json", "record_sha256": h6, "own_verdict": r6["verdict"], "read_disputes_sha256": r6["disputes_sha256"],
  "note": "R6 read the record kept at Rev/decision_trail/versions/disputes.3b07e42d6ee0.json. Its findings corrected the entries of W1-006, W4-005 and W6-007 (Rev/decision_trail/builders/fix_r6_disputes.py, r6_fix_inputs.json); R6b then read those entries in their current form (versions/disputes.16f706638352.json) and its grades stand for the three."}]
for g in rb["grades"]:
    mk = {x["decision_id"]: x for x in rb["records"]}[g["decision_id"]]
    d["grades"].append({"decision_id": g["decision_id"], "span": SPAN[g["decision_id"]], "grade": g["grade"], "why": g["why"], "reader": "rev_record_check_r6b_a1#e1", "entry": mk["entry"], "story": mk["story"]})
d["supersedes"] = {"path": "Rev/decision_trail/trail_reader_test.v3.json", "sha256": sha(b3), "why": "v3 with two more readers of the three passages made hard after the merged-close lanes landed: R6 (now an earlier reader, whose findings corrected the three entries) and R6b (a fresh grading read of the corrected entries, in force); the test-level read stays at v3's"}
nb = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
fmt3 = (json.dumps(json.loads(b3), ensure_ascii=False, indent=1) + "\n").encode("utf-8"); assert fmt3 == b3, "v3 serialisation differs"
out.write_bytes(nb); print("v4", sha(nb)[:12], "readers", len(d["readers"]), "earlier", len(d["earlier_readers"]), "grades", len(d["grades"]), "R6b grades", [(g["decision_id"], g["grade"]) for g in rb["grades"]])
