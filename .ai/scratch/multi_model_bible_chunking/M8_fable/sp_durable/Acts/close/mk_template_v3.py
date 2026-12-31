"""Acts' NOTES template v3 from v2: each change below replaces text that must stand exactly once.
usage: mk_template_v3.py NOTES.template.v2.md OUT.md   (OUT must not exist)"""
import sys
t = open(sys.argv[1], encoding="utf-8", newline="").read()
def r(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:70]); t = t.replace(a, b)
r("""**One check is not met.** A new reader, given only the index and the lookup script, must find one of the three hardest decisions, and why it was made so, in three lookups or fewer. Two readers tried, one after the other. Both found the right passage (7:1-8) and explained it, and both used four lookups. The limit was not changed, no third reader was sent, and the check stands as not met.
""", """**One check is NOT MET.** A new reader, given only the index and the lookup script, must find one of the three hardest decisions, and why it was made so, in three lookups or fewer. Two readers tried, one after the other. Both found the right passage (7:1-8) and explained it, and both used four lookups. What failed is the number of lookups, not the finding. Both attempts are kept whole in `decision_trail/find_tests/`. The limit was not changed and no third reader was sent.
Lowell, the owner of the project, authorized Acts to close with this one check recorded as NOT MET. The full words, and what the permission depends on, are in `fable_end_review/routed_items.find_test.v1.jsonl`. It covers this check and this book only; every other requirement still had to be met. No exception was built into any script. The closing script doesn't ask about this check, so its own receipt is silent about it: read `close/receipt_sidecar.v1.json` with it. The end review looks at the check again (`Acts-FIND-TEST`, campaign candidate 168).
""")
r("""Two readers, each working alone, read all 154 rows. After that, 128 rows were changed, and fresh readers checked 129 rows against the change list. Those last readers judged the wording. They were not asked about the boundaries.
""", """Two readers, each working alone, read all 154 rows. After that, 128 rows were changed. The closing script asks that each changed row, and the row on either side of it, was checked in its final form: 150 rows. No one reader checked them all. A script joined it from three kinds of reading, and its record, `close/confirm.final.v2.json`, says for each row which kind it had:
- **129 rows**, the 128 changed ones and 24:10-21's kind of neighbour, @@S024@@: four fresh readers checked them against the change list. They judged the wording and were not asked about the boundaries.
- **2 unchanged neighbours, @@S035@@ and @@S083@@**: a fifth fresh reader checked every statement and both edges of each.
- **19 unchanged neighbours**: no confirm reader tested them. They rest on the two full readers, who had read these same rows and kept each one, and on a further reader who read three fields of each.
The joined verdict is "pass", and it covers that one thing. It does not mean that no fault was found. @@NFALSE@@ statements that a reader called false still stand in @@PFALSE@@ rows, two of them in @@S083@@, where the fifth confirm reader had called nothing false. Two points of wording were left for the end review (13:20, and one in @@S052@@). All 27 readers who checked the reasons gave the write-up the verdict "fail"; its faults were then corrected or answered (see below).
""")
r("four fresh readers, two of them with a second sitting | 129 rows checked, 5 sentences flagged.", "four fresh readers, two of them with a second sitting; later a fifth (claude-sonnet-5-6) for two unchanged neighbours | The four checked 129 rows and flagged 5 sentences.")
r("The fifth, a question of wording, also went to the end review |", "The last, a question of wording, also went to the end review. The fifth reader found 89 statements true and none false, was unsure of 2, and found all four edges right |")
r("(three entries later by claude-opus-5-6)", "(four entries later by claude-opus-5-6)")
r("| 140 hard decisions. **Every", "| 141 passages written up. **Every")
r("| **Not met**: four", "| **NOT MET**: four")
r("| 9 Close | not run | [at the close: the closer's result and its receipt] |", """| 9 Checks before the close | scripts | Validator suite on a copy of the rows: GREEN. Trail check: one item not met, the find test, and no other. Closing script, dry run: 22 of 22 gates met |
| 10 Close | not run | [at the close: the closer's result and its receipt] |""")
r("The hard decisions, each with a short story, are in `disputes.json`.", "The hard decisions, each with a short story, are in `disputes.json`; `DISPUTES_Acts.md` is the same on one page, hardest first.")
r("worker_runs.v3.jsonl` (101 runs)", "worker_runs.v4.jsonl` (@@RUNS@@ runs)")
r("(202 lines; 3 of them were settled by the fix pass and say so)", "(@@LINES@@ lines; 3 of them were settled by the fix pass and say so)")
r("14 passages have no entry among the hard decisions", "13 passages have no entry among the hard decisions")
r("## Twenty statements in the rows that a reader called false\n\nThey stand in 17 rows.", "## Twenty-two statements in the rows that a reader called false\n\nThey stand in @@PFALSE2@@ rows.")
r("row_statements_called_false.v3.json", "row_statements_called_false.v4.json")
r("None of the readers asked for a different break because of them.", "None of the readers asked for a different break because of them. Readers can differ: of the two in @@S083@@, the fifth confirm reader was unsure of the first and called the sentence with the second true.")
r("- 25 readers graded the reasons of 142 passages", "- @@GRADERS@@ readers graded the reasons of @@GRADED@@ passages")
r("the 140 with an entry, and two without (1:12-14 and 10:34-43). 122 were real, 9 thin and 11 false at first. Together with P1 and four readers of the prose they made 321 findings; 33 were not followed, each with its reason (`decision_trail/trail_reader_test.v1.json`, which also lists ten changes that came from rulings or from us).",
  "the 141 with an entry, and two without (1:12-14 and 10:34-43). @@REAL@@ were real, @@THIN@@ thin and @@FALSEG@@ false at first. Together with P1 and four readers of the prose they made @@FINDINGS@@ findings; @@NOTF@@ were not followed, each with its reason (`decision_trail/trail_reader_test.v1.json`, which also lists @@OURS@@ changes that came from rulings or from us).")
r("- After the corrections, 15 of the same readers looked again at 19 of the 20 thin or false ones. 18 are now called real. One, 24:10-21, is still thin and is on the end-review list. The last of the 20, 2:42-47, was settled by following its reader's own words.",
  "- After the corrections, @@AGAIN_R@@ of the same readers looked again at @@AGAIN_P@@ of the @@TF@@ thin or false ones. @@NOWREAL@@ are now called real. One, 24:10-21, is still thin and is on the end-review list. The last of the @@TF2@@, 2:42-47, was settled by following its reader's own words.")
r("## Known limits\n\n", "## Known limits\n\n- **These notes were read by one other reader, in their first draft only** (claude-sonnet-5-6; 8 faults, all corrected). The lines changed since then, among them the two paragraphs at the top about the unmet check and about \"confirmed\", were written by claude-opus-5-6; most of their figures were put in or checked by script, and nobody else has read them. The same holds for the opening paragraphs of `DISPUTES_Acts.md`.\n")
r("129 rows**, the 128 changed ones and 24:10-21's kind of neighbour, @@S024@@: four", "129 rows**, the 128 changed ones and one unchanged neighbour, @@S024@@: four")
open(sys.argv[2], "x", encoding="utf-8", newline="").write(t); print(len(t.encode()), "bytes")
