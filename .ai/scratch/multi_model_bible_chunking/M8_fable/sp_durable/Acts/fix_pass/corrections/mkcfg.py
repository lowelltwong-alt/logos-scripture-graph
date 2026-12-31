"""Copy the three versions of the record that readers read, byte for byte, and write the settings of gen_reader_test_acts.py. usage (from sp_durable): mkcfg.py CORR_DIR"""
import hashlib, json, sys
from pathlib import Path
W = Path(sys.argv[1]); O = W / "out"; sha = lambda b: hashlib.sha256(b).hexdigest()
LF = Path(sys.argv[2]) if len(sys.argv) > 2 else None  # a folder of later_answer_K<n>.json files, once the readers have been asked again
LATER = {} if LF is None else {"Acts/decision_trail/readers/%s/%s" % (p.stem.split("_")[-1], p.name): {"file": p.as_posix(), "note": "the reader's one later answer, asked for after the entry was corrected; the question, the message as sent and the whole reply are in the record"} for p in sorted(LF.glob("later_answer_K*.json"), key=lambda p: int(p.stem.split("_K")[1]))}
SRC = [("6516988e8fa0", "Acts/fix_pass/applied/two_row/disputes.pre_6516988e8fa0.json"), ("40bb93870d48", "Acts/disputes.json.pre_40bb93870d48"), ("547a80cc4373", "Acts/disputes.json.pre_547a80cc4373" if Path("Acts/disputes.json.pre_547a80cc4373").exists() else "Acts/disputes.json")]
vers = []; RS = json.loads((O / "row_statements_called_false.v1.json").read_text(encoding="utf-8"))
for i, (d, p) in enumerate(SRC, 1):
    b = Path(p).read_bytes()
    if sha(b)[:12] != d or b"\r" in b: sys.exit("REFUSED: %s is not %s, or holds CR" % (p, d))
    q = O / ("disputes.as_read.v%d.json" % i); q.write_bytes(b); vers.append(q.as_posix())
cfg = {"versions": vers, "version_paths": ["Acts/decision_trail/disputes.as_read.v%d.json" % i for i in (1, 2, 3)], "final": (O / "disputes.json").as_posix(),
 "answers": (O / "answers.json").as_posix(), "answers_path": "Acts/decision_trail/record_answers.v1.json", "worker_runs": (O / "worker_runs.v2.jsonl").as_posix(),
 "rows": "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl", "readers_dir": "Acts/decision_trail/readers", "later_answers": LATER, "find_test": None, "list_answers": {"K33/missing_from_list/M8-Acts-109": "The entry was written after this reader had finished (ruling R255, point 1). It stands in the record this file is about."},
 "row_statements": {"file": (O / "row_statements_called_false.v1.json").as_posix(), "path": "Acts/fix_pass/row_statements_called_false.v1.json"},
 "order_faults": {"P1": "it was shown the records of its part before its grades were saved (review receipts, launch row and landing row of RECORD_P1)", "K1": "in part 1 it opened Q01_records.md before it saved G01.json (review receipts, landing row of RECORD_K1_e2)"},
 "earlier_readers": {"P1": "The pilot reader read record version 1. Its four passages (001, 002, 004 and 005) were graded again by K4, a reader in force, on record version 2 (ruling R209). Its marks and findings stay on file, and every finding is answered here."},
 "rules": [
  {"id": "R1-01", "step": 1, "fields": r"end_review_items(/.*)?", "by": "the coordinating session's rulings R209 and R212 point 2, carried out by the orchestrating session", "where": "end_review_items",
   "why": "An item sent to the end review that is about the edge between two passages must stand under both. The items were added under the second row by script, and nothing else in these entries changed."},
  {"id": "R2-01", "step": 2, "only": ["M8-Acts-048"], "fields": r".*", "by": "the coordinating session's rulings R212 point 1 and R243 point 5, carried out by the orchestrating session", "where": "the whole entry",
   "why": "M8-Acts-048 joined the list of hard decisions after the first readers had read the record, so its entry was written then. One quotation in it was corrected a few minutes later, before any reader read it."},
  {"id": "R3-01", "step": 3, "only": ["M8-Acts-114"], "fields": r".*", "by": "the orchestrating session, because a reader graded this passage's reason false (finding K23-01)", "where": "the whole entry",
   "why": "M8-Acts-114 was graded as one of the sample passages that have no entry. Its grade was false, and a correction needs an entry to stand in."},
  {"id": "R4-01", "step": 3, "fields": r"ruling/reason_written_by", "by": "the orchestrating session, as it put the readers' words into the reasons", "where": "ruling/reason_written_by",
   "why": "A reason that now holds a reader's own words must say so. This field names the reader and the finding whose words were put in; the change to the reason itself is listed under that finding."},
  {"id": "R5-01", "step": 3, "only": ["M8-Acts-" + n for n in "022 045 046 075 077 084 099 100 111 112 126 130 131 135 137 139 142 143 146 148 149 151 154".split()], "fields": r"end_review_items(/.*)?|listed_because(/.*)?|still_open", "by": "the coordinating session's rulings R253 (points 2, 4 and 5) and R209 (point 3), carried out by the orchestrating session", "where": "end_review_items, listed_because and still_open",
   "why": "The readers called statements in 16 closed rows false, and the writer had left questions for the end review that no item carried. Each now has an item on the end-review list, so the entry shows it, names it among its reasons for listing, and no longer says that nothing was sent. No reason, story or break changed under this rule."},
  {"id": "R6-01", "step": 3, "only": ["M8-Acts-109"], "fields": r".*", "by": "the coordinating session's ruling R255 (point 1), carried out by the orchestrating session", "where": "the whole entry",
   "why": "The last reader (K33) found that M8-Acts-109 should have been on the list of hard decisions: at its closing edge, 20:16/20:17, one sitting of the Sonnet reader marked the place unsure. Its entry was written after that."},
  {"id": "R6-02", "step": 3, "only": ["M8-Acts-053", "M8-Acts-110"], "fields": r"listed_because(/.*)?", "by": "the coordinating session's ruling R255 (point 1), carried out by the orchestrating session", "where": "listed_because",
   "why": "One sitting of the Sonnet reader marked an edge of this passage unsure while another drew the break there. The list named the break and not the doubt; now it names both."}],
 "own_rule_fields": ["ruling/reason_written_by"],
 "read_version_note": "Record version 1 is the version the first readers (P1, K1, K2 and K3) read. K4, K5 and K6 read version 2, and K8 and K17 on read version 3. Each reader below names the version it read. What changed after version 1, and why, stands under changed_since_read.",
 "readers_note": "The readers in force share the work: each was given its own parts of the record, and each names the version it read. Some parts were read twice; where two readers in force graded a passage, the lowest grade counts here and every mark stays under marks. All of them were shown every given file whole (measured, under each reader).",
 "limits": ["All the readers are Claude Sonnet models (claude-sonnet-5-5 or claude-sonnet-5-6), so their agreement is not that of independent model families.",
  "The readers read three versions of the record. No reader graded every passage on one version.",
  "K1 and P1 did not keep the order of work in one part each; it is said under each of them.",
  "K4, K5, K6 and K8 were cut short by their own context limit in some parts. Those parts are marked as not standing, and a later reader read them again.",
  "The readers called %d statements in the closed rows false, in %d passages. The rows were not changed (ruling R253, point 2); each passage has an item on the end-review list with the reader's words, and the statements are listed in the file named under row_statements_called_false." % (RS["statements"], RS["passages"]),
  "K25 opened the saved output of a background command of its own, against its brief. K29 searched a saved result of one of its own lookups, saw 4 of the 14 lines of its lookup rules before it answered and the other 10 after, and read some of its background papers only after it had written its answers. Both are in the landing receipts, with what each had seen, and the coordinating session ruled that both stand (R253, point 7, and R255, point 2)."]
  + ([] if Path("Acts/decision_trail/readers/K33").exists() else ["M8-Acts-048 has not been graded yet: its reader, K33, has not run."]) + ["M8-Acts-109 has not been graded yet: its entry was written after the last reader had finished.", "No find test has been run yet."]}
(W / "cfg.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print("cfg written")
