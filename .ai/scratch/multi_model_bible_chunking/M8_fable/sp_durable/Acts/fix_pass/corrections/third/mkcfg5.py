"""The settings of the reader test for the third correction (ruling R275): the old settings, plus record version 5, the third answers file and rule R8-01. usage (from sp_durable): mkcfg5.py OUT.json FINAL_DISPUTES V5 ANSWERS_V3 WORKER_RUNS FIND_TEST.json [EARLIER.json]"""
import json, sys
from pathlib import Path
out, final, v5, a3, wr, ft = sys.argv[1:7]; early = sys.argv[7] if len(sys.argv) > 7 else None
c = json.loads(Path("Acts/fix_pass/corrections/second/reader_test_settings.v1.json").read_text(encoding="utf-8"))
c["versions"].append(v5); c["version_paths"].append("Acts/decision_trail/disputes.as_read.v5.json"); c["final"] = final
c["answers"].append({"file": a3, "path": "Acts/decision_trail/record_answers.v3.json", "step": 5}); c["worker_runs"] = wr; c["find_test"] = ft
if early: c["earlier_find_tests"] = early
for k, v in c["later_answers"].items():
    assert Path(k).read_bytes() == Path(v["file"]).read_bytes() if Path(v["file"]).exists() else Path(k).exists(), k
    v["file"] = k
c["rules"].append({"id": "R8-01", "step": 5, "only": ["M8-Acts-027", "M8-Acts-028"], "fields": "end_review_items(/.*)?|positions/[12]/view|still_open",
 "by": "the coordinating session's ruling R275 (points 2 to 4), carried out by the orchestrating session", "where": "end_review_items, positions/1/view, positions/2/view and still_open",
 "why": "The first find test did not pass, and its finder showed that the page told the reader two things that the fix pass had already made false: that Acts has no break at 7:1, and that it makes one at 7:2. The items keep their place and now say that the fix pass settled them. For M8-Acts-028 the entry also says, in the readers' own words, that both called only the front edge wrong and held the end at 7:8/7:9."})
def put(where, i, a, b):
    s = where[i]; assert s.count(a) == 1, (i, a); where[i] = s.replace(a, b)
put(c, "read_version_note", "read version 4. Each reader", "read version 4. Version 5 is the one that the readers' later answers and the first find test were given. Each reader")
L = c["limits"]; put(L, 1, "The readers read four versions of the record.", "The readers graded four versions of the record; their later answers were given on a fifth.")
put(L, 7, "The record was corrected twice after it was read:", "The record was corrected three times after it was read. The first two times:")
L[7] += " The third time (ruling R275) nine sentences changed, all about 7:1/7:2 and 7:8/7:9: six in the entries of M8-Acts-027 and M8-Acts-028 and three in the end-review lists. One outside check (E2, claude-sonnet-5-6) read them beside the records they speak of and found no fault; it grades nothing."
L.append("The find test was run twice, each time by a new finder on the page as it then stood, and its limit of three lookups was not met either time: four lookups in the first (FT1) and four in the second (FT2), after the page was corrected (ruling R275). Both finders reached the hardest passage and said why it was decided so. No third test is made.")
Path(out).write_bytes((json.dumps(c, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("ok", len(c["rules"]), len(L))
