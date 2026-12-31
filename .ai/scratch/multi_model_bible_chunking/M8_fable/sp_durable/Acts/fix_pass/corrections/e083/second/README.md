# The correction of the record entry for Acts 15:36-41 (M8-Acts-083)

Written 2026-12-30T00:53:17Z. Ruling R288 allows it (its six points answer the note Acts_2026-12-30T0035Z_K35_two_row_statements.md).

Record reader K35 (claude-sonnet-5-6) graded the reason of this entry false and called two statements of the row false. The row and its break stay as they are. The entry is corrected in K35's own words; the end-review item carries both readings in the readers' words and settles neither.

| file | what it is |
|---|---|
| gen_item083_v2.py | makes the end-review item and the list of statements called false (version 4); every quotation is copied from the row or from a reader's report, and the counts come from the script |
| words083.v2.json | the few words that are the orchestrator's own: which reasons for the end of the passage remain, what is still open, and the joins in the story |
| apply_k35.py | makes the corrected record (record version 8) and the answers file (version 4); it refuses if any other entry changes |
| staged_trail_check.out | the trail check on the files before they were installed: six items not met, five of them because the reader-test file did not yet hold K35, and the find test |

Count of statements in the rows that a reader called false, by script: 24 marks; 21 statements in 17 passages stand in the reports' own lists; with the one that stands only in a finding, 22 statements in 18 passages.

After K35's one later answer (grade "real"; `Acts/decision_trail/readers/K35/later_answer_K35.json`):

- `port_wr4.py` made `Acts/fix_pass/tools/gen_worker_runs_v4.py` from version 3. That script wrote `Acts/decision_trail/worker_runs.v4.jsonl` (104 runs; the new ones are N1, CR5 and K35).
- `mkcfg6.py` made `reader_test_settings.v4.json` from the settings of version 3. With them `../../third/gen_reader_test_acts_v4.py` wrote `Acts/decision_trail/trail_reader_test.v1.json`. The file it replaced is kept beside it, with `.pre_808cf9492c7e` at the end of its name.
