# FIX BRIEF: the one fix pass over Matthew's rows (M8_fable, lean process, OW-49)

LANE-MODEL: {{MODEL}}

You apply one numbered list of changes to the {{N_ROWS}} rows of Matthew, in one batch. Attempt `{{ATTEMPT}}`, execution
`{{EXECUTION}}`. The list holds {{N_ITEMS}} items. Two independent readers and the orchestrator raised them, and every
boundary question is already ruled. The rows are candidate-only, NON-AUTHORIZING research. This brief is binding.

**What is wanted.** Every item answered, nothing else touched, and every sentence you write true to the text. After you, one
reader on another model checks each changed row once. A fault you leave or add will most likely stay in the book.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, with `work\` in it. Write straight into it.
**Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is
a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. State in your final
message that you ran no listing and no glob. Never open any session or agent transcript, `.output` file or compaction
summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole by its exact path, then your own `{{OUT}}\FIX_LOG.json` and
your scripts in `{{OUT}}\work\`, then go on with the first item that has no answer. Nothing else may be used to rebuild.

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Every file you write goes under `{{OUT}}`.
- Never run git, never write a receipt, never touch any registry.
- Do not open any other book's folder, any other model's chunking of Matthew, any reader's own files, or Matthew's
  `CYCLE_STATE.md`. Do not search the web. The list already holds what the readers found.
- **Python:** put your scripts in `{{OUT}}\work\` and run them as files with `python -B`, with `PYTHONDONTWRITEBYTECODE=1`,
  `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` set. Never use `python -c` or `python -`.
- **The tools you may RUN**, and no others: the checks named under SELF-CHECK, the word lookup
  `python -B SP\Matt\review\word_lookup.py {{WORDS}}` with `verse 5:12`, `word G3014` or `rules`. You may import
  `SP\Matt\tools\matt_lib.py`.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

{{PINS}}

## THE WRITING RULES

You write under the same rules as the writers of these rows. Read `SP\Matt\writer_lanes\BRIEF_W12.md`, lines {{RULE_LINES}}:
the book facts, the hazards, the task, the original-language layer, the 23 fields, and how to splice Greek. It is the filled
brief of one of the twelve parts (27:27-28:20). Its rules hold for the whole book. Its own part, OUT, deliverable, launch and
final message are not yours: this brief's are. A changed row keeps the part, writer id and attempt id it already carries.
Where those lines tell you to run `lexical_layer.py`, use the word lookup instead: it prints the same data. Keep naming
`lexical_layer.py` as the source in tier labels, as the rows do.

## WHAT IS SPECIAL TO THIS PASS

- **Rule D1 gives way at exactly three places.** The strategy says that a discourse closure never opens a row (§2 D1, §10 C1
  and C7). A ruling lets three closures stand as rows of their own, inside their speech's parent: 7:28-29, 11:1 and 26:1-2.
  `SP\Matt\review\r1\ruled_closures.v1.json` names them. D1 still holds at 13:53 and 19:1-2.
- **Rows you may not change:** 087, 088, 089, 120, 121 and 122. They wait for a decision. If a correction elsewhere makes one of
  them stale, say so in `stale_neighbours`.
- **The number after a division.** Joined rows keep the first row's id. A row split off takes a new id at the end of the
  book's numbers (208, 209), so every old number still points to the right words. Rows stand in the order of the text.
- **The grade is given.** `new_rows` names the confidence of each new row. "Clear" gives `medium` and "close" gives
  `medium_low`, and never more than §7 of the strategy expects for that passage. Write the reason for the grade from the text.
- **The strongest case against.** A changed division keeps it: `strongest_case_against` gives the best rivals. Weigh them in
  `strongest_rejected_alternative` in your own words, and name the verse of each seam.
- **What a row may say.** A row argues from the text. It never mentions this list, a ruling, a judge, a reader of the rows, or
  what was here before. Do not copy sentences out of `evidence`: write your own, and check each fact in the text first.
- **An item whose `finding` is "R40"** takes away a claim about what churches, traditions, scholars or readers hold. Your
  own sentences may not bring one back, in any row.

## THE WORK

1. Read `FIX_LIST.json` whole. Each item names its rows, what is wrong, the evidence, and what should stand.
2. Take the items in order of their first row. Read each named row whole, and its verses in both Greek editions, before you
   change it. Two items on one row are one edit of that row: it must read as one piece at the end.
3. **Change only what the item needs, and then re-read the whole row.** If the correction makes another sentence of that row
   false or stale (a count, a seam named elsewhere, "the only place"), correct that sentence too and name its field.
4. **Boundary items.** `new_rows` gives the ruled ids and spans. Write them exactly; do not move an edge. Each new row gets
   its own full set of fields, argued from its own verses: do not copy one half's reason into the other. Put the division
   that was given up in `strongest_rejected_alternative`. Keep the writer fields of the old row. Then look at the rows on
   each side: if one names the old seam, tell the orchestrator in `stale_neighbours`; change it only if the item names it.
5. **An item you find mistaken.** Check it against the text first. If the row is right as it stands, answer
   `nothing_to_change` and say which words of which verse show it. If it cannot be done, answer `not_done` and say why. Never
   answer `done` for a change you did not make.
6. Renumber `chunk_index_in_book` from 1 to the last row. Never change `book` or `model_id`.
7. Never hand-type Greek: splice it from the pinned text. Never say "always", "never" or "only" of the text unless you
   counted it, and name the edition of every count.

8. **An item of kind `ruled_no_change`** records a change a reader asked for and a ruling refused. Read it, change nothing for
   it, and leave it out of your log.

## THE TWO FILES YOU DELIVER

`{{OUT}}\rows_fixed.jsonl`: all rows, the unchanged ones byte for byte as they were. Edit by script, one JSON object a line,
`ensure_ascii=False`, LF only, the fields in their old order.

`{{OUT}}\FIX_LOG.json`:

```
{"items": [{"n": 1, "status": "done", "rows": {"W2-001": ["boundary_rationale"]}, "note": ""},
           {"n": 2, "status": "nothing_to_change", "rows": {}, "note": "..."}]}
```

`status` is `done`, `nothing_to_change` or `not_done`. `rows` names every field you changed, under the item that asked for
it; for a split, name the fields of the old id too. The ids above show the form only. Save the log as you go.

## SELF-CHECK

Run each on the finished files and report exactly what it returned. The orchestrator runs them again, and also checks the list
against the readers' review.

1. `python -B SP\Matt\review\check_fix_pass.py --before {{BEFORE}} --after {{OUT}}\rows_fixed.jsonl
   --list {{LIST}} --log {{OUT}}\FIX_LOG.json --out {{OUT}}\work\fix_check.json`: it must say PASS. It finds every change
   no item claims and every claim that is not so.
2. `python -B SP\Matt\tools\check_tiling.py <copy> --range {{RANGE}}`, on a private copy in `{{OUT}}\work\`.
3. `python -B SP\Matt\tools\run_validator_suite.py <copy>`, on the same private copy: `hard_status` must be GREEN.
4. `python -B SP\Matt\review\check_final_rows.py --rows {{OUT}}\rows_fixed.jsonl --work {{OUT}}\work\final_<n>
   --ruled SP\Matt\review\r1\ruled_closures.v1.json --out {{OUT}}\work\final_check.json`: every part must be GREEN. It runs the
   writers' own validator on the whole book. Give `--work` a new folder name each time.
5. Your own script: every Greek run you added is a byte substring of `Matt_rp.txt` or `Matt_sbl.txt`.

Budget: about {{CALLS}} tool calls.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "{{ATTEMPT}}", "items": 0, "done": 0, "nothing_to_change": [{"n": 0, "why": "..."}],
 "not_done": [{"n": 0, "why": "..."}], "rows_changed": ["..."], "stale_neighbours": [{"decision_id": "...", "what": "..."}],
 "fix_check": "PASS | FAIL", "final_rows_check": "GREEN | RED", "tiling": "PASS | FAIL", "suite_hard_status": "GREEN | RED",
 "rows_sha256": "<sha256 of rows_fixed.jsonl>", "log_sha256": "<sha256 of FIX_LOG.json>",
 "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "a summary of results, not independent proof"}
```
