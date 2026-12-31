"""The settings of the reader test after the fourth correction (083 only, ruling R288): the settings of version 3 plus record versions 6 and 7, the fourth answers file, worker list 4,
the list of statements called false 4, K35's later answer and the rules R9-01 to R9-03.
usage (from sp_durable): mkcfg6.py OUT.json WORKER_RUNS_FILE"""
import json, sys
from pathlib import Path
out, wr = sys.argv[1:3]
c = json.loads(Path("Acts/fix_pass/corrections/third/reader_test_settings.v3.json").read_text(encoding="utf-8")); U = ["M8-Acts-083"]
for n in (6, 7): p = "Acts/decision_trail/disputes.as_read.v%d.json" % n; assert Path(p).is_file(); c["versions"].append(p); c["version_paths"].append(p)
a = "Acts/decision_trail/record_answers.v4.json"; c["answers"].append({"file": a, "path": a, "step": 7}); c["worker_runs"] = wr
s = "Acts/fix_pass/row_statements_called_false.v4.json"; c["row_statements"] = {"file": s, "path": s}; F = json.loads(Path(s).read_text(encoding="utf-8"))
k = "Acts/decision_trail/readers/K35/later_answer_K35.json"; assert Path(k).is_file()
c["later_answers"][k] = {"file": k, "note": c["later_answers"]["Acts/decision_trail/readers/K34/later_answer_K34.json"]["note"] + ". The reader adds that the reason itself does not spell out the doubt behind the medium confidence, but that the same entry does, under still_open and would_change_it; and that the writer's words under positions still carry the two faulted phrases, but stand there as a record of what the writer said"}
c["rules"] += [
 {"id": "R9-01", "step": 6, "only": U, "fields": ".*", "by": "the orchestrating session, which wrote the entry (claude-opus-5-6)", "where": "the whole entry of M8-Acts-083",
  "why": "Confirm reader CR5 could not decide on one statement of this row, and ruling R285 (point 4) sent it to the end review. That makes the passage a hard decision, and a hard decision must have an entry. It had none before."},
 {"id": "R9-02", "step": 7, "only": U, "fields": "ruling/reason_written_by", "by": "the orchestrating session, as it put record reader K35's words into the reason", "where": "ruling/reason_written_by",
  "why": "A reason that now holds a reader's own words must say so. The field names K35 and its findings, and says that the sentences on which reasons remain were added by the orchestrating session, as ruling R288 (point 2) asks."},
 {"id": "R9-03", "step": 7, "only": U, "fields": "end_review_items(/.*)?|listed_because(/.*)?|still_open|ruling/reason", "by": "the coordinating session's ruling R288 (points 1 to 3), carried out by the orchestrating session", "where": "end_review_items, listed_because, still_open and ruling/reason",
  "why": "K35 called two statements of the row false. The row was not changed. The entry says so, says which reasons for the end of the passage remain without the first of them, and carries the end-review item with both readings in the readers' words."}]


def put(where, i, a, b):
    s = where[i]; assert s.count(a) == 1, (i, a, s.count(a)); where[i] = s.replace(a, b)


put(c, "read_version_note", "Version 5 is the one that the readers' later answers and the first find test were given.", "Version 5 is the one that the readers' later answers and the first find test were given. Version 6 is the one that the second find test was given. K35 read version 7, which adds the entry of M8-Acts-083, and gave its later answer on the version after it.")
L = c["limits"]; put(L, 1, "The readers graded four versions of the record; their later answers were given on a fifth.", "The readers up to K34 graded four versions of the record, and their later answers were given on a fifth. K35 graded one passage, M8-Acts-083, on version 7, and its later answer was given on the record in force.")
m, st, ps = F["marks"], F["statements"], F["passages"]  # counted by the list maker
put(L, 5, "The readers put 22 marks on 19 statements in the closed rows, in 16 passages, calling them false. The rows were not changed (ruling R253, point 2);", "The readers put %d marks on %d statements in the closed rows, in %d passages, calling them false. The rows were not changed (ruling R253, point 2, and ruling R288 for M8-Acts-083);" % (m, st, ps))
put(L, 7, "The record was corrected three times after it was read.", "The record was corrected four times after it was read.")
L[7] += " The fourth time (ruling R288) only the entry of M8-Acts-083 changed, in K35's own words where K35 gave them. K35 then graded its reason real; no other reader has read the entry as it now stands."
Path(out).write_bytes((json.dumps(c, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("ok", len(c["rules"]), len(L), len(c["later_answers"]))
