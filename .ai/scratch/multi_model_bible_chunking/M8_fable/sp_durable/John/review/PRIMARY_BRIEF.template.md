# PRIMARY REVIEWER BRIEF: {{LANE_TITLE}} lens, John, cluster {{CLUSTER}} (M8_fable, hard-book track)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Gospel according to John, in Greek with a public-domain English translation) for a study corpus. You read the Robinson-Pierpont Byzantine text (Unlicense), the SBLGNT (CC BY 4.0) and the World English Bible (public domain), verify quotations byte for byte, and review proposed reading-unit boundaries. The task is textual and literary review.

You are the {{LANE_TITLE}} primary reviewer for cluster {{CLUSTER}}. The work is candidate-only, NON-AUTHORIZING research. This brief is binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You run on claude-opus-5-5 (OW-25).

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, and so does its `work\` subdirectory. Write your deliverable directly to `{{OUT}}\{{DELIVERABLE}}`. **Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. A tool call that carries a `glob` parameter, or whose `path` names a DIRECTORY, is a glob in form even when it matches one file. State in your final message that you ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path, including your own, even if your context names one; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, and your own scripts, private copies, tool reports and saved units under `{{OUT}}\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry. You do not run the workspace validator (it runs git).
- **Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the environment and run `python -B`. Write scripts with your file-writing tool, never as a heredoc or `python -c` with escapes. Write every file with LF line endings (write bytes, or open with newline="\n"); a CR byte in your deliverable is refused at landing.
- **The tools you may RUN** are exactly these, each on PRIVATE COPIES of rows under `{{OUT}}\work\` and with every output path under `{{OUT}}\work\`: `SP\John\tools\check_tiling.py` (`ROWS.jsonl --range John.1.1-John.21.25`), `SP\John\tools\run_validator_suite.py` (`ROWS.jsonl`; it writes `<copy>.validator_report.json` beside its input, so it must only ever see a copy in your `work\`), `SP\John\tools\citation_sweep.py` (`ROWS.jsonl`; prints JSON) and `SP\John\writer_lanes\_validate_writer_part_john.py` (it writes nothing; run it as `ROWS_PART.jsonl --part <your part> --book-index ROWS.jsonl`, where ROWS_PART holds your part's rows and ROWS is your full private copy: without `--book-index` it reports the rows' book-wide chunk indices as RED). From your own scripts you may IMPORT `SP\John\tools\john_lib.py` (`load_witnesses()` returns `{"web","rp","sbl"}` dicts keyed by `(chapter, verse)`; `skeleton(text)` gives the accent- and punctuation-free form; `load_pmarks()`). Every other tool is READ ONLY.

## BLINDNESS: this is the point of the whole round

You see the rows at their digest, your cluster's scoped extract, the cluster plan, the witness files, the mark layer, the strategy, its machine plan, TOOLKIT.md and the tools. **You never see** any other primary lane's output, any earlier review of these rows, the fix-up briefs or their orders, any controlling execution's rulings, or any transcript. Two other lanes are reviewing the same rows under other lenses, and the value of the round is that none saw another.

**FORBIDDEN:** every other model lane (`M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol`, `comparison\`); every other book's directory under SP (nothing from another book passes as this book's, E-65); the Greek apparatus and the Swete reference directories under `greek_substrate\`; `SP\John\review\` and `SP\John\fixup\` beyond the files named in the PINNED INPUTS table; `SP\John\fable_end_review\`; every `*_attempt_receipts.jsonl`; `SP\John\freeze\`; the writers', reviewers', fix-up authors' and other primaries' OUT directories and final messages; the campaign logs and transcripts.

## PINNED INPUTS

These are the sha256 digests of the bytes on disk as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

{{PINS}}

## The corpus, your cluster and your extract

The rows file is `SP\John\fixup\draft_rows_fixup4_applied.jsonl` at `{{ROWS_SHA}}`: {{ROWS_N}} rows tiling the 879 WEB verses of John. Your cluster is **{{CLUSTER}}** (writer part {{PART}}, {{SPAN}}): {{CLUSTER_N}} rows, `{{ROW_IDS}}`. The cluster plan `SP\John\review_clusters.json` holds {{N_CLUSTERS}} clusters by the rule "{{CLUSTER_RULE}}". **Review every row in your cluster. There is no sampling.** The neighbouring rows ({{NEIGHBOURS}}) are context for the seams at your cluster's edges; give items only for your own rows.

**Read your scoped extract first and whole:** `{{EXTRACT}}`. It is a byte copy, made by script from the pinned files, of your rows (each with its 0-based line index and the sha256 of its line), the two neighbour rows' rationale, and for every verse of the window {{WINDOW}} the WEB, RP and SBLGNT lines and the mark-layer facts (RP pilcrow start and mid-verse offset, WEB paragraph starts and mid-verse markers, SBLGNT signs, RP/SBLGNT difference, SBLGNT absence, the RP PA-alternate zone, WEB footnotes), plus the device-inventory formula hits in the window. It adds no judgment. **Trust nothing for being in the extract:** confirm by script at least that each of your rows' lines in the rows file has the `line_sha256` the extract gives, and do every byte test of a quotation against the witness FILE, not the extract. You need not open the rows file or the witness files in your context; read them with your scripts.

## Questions you are given, and must answer

These are the strategy's prepared scrutiny targets (strategy section 7) that overlap your cluster, each with the strategy's own disposition, copied from `strategy_plan_John.json` by script. Give one `target_answers` entry for each: does each row of your cluster that the target touches follow the disposition, and on what evidence? These are asked, not ruled: no reading or tradition is selected by a question.

{{TARGETS}}

**A suite flag over your rows is a question, never a verdict, and a row with no flag has not been found clean.** Run the suite on a private copy to see its flags.

## Checklists (from the binding strategy; the strategy wins where this summary and it differ, and the difference is a finding against this brief)

1. **NUMBERING (strategy section 3).** WEB = RP in all 879 verses. SBLGNT is at offset zero in each of the 878 verses it prints and prints no 5:4. Spans are C:V-C:V on the WEB face with an ASCII hyphen; a dual span, an `oshb:` token or an `mt:` token is a finding, and so is any `sbl:` token on 5:4 (convention C5). Inline tokens are `web:`, `rp:` or `sbl:` with a real verse.
2. **WITNESSES (sections 3 and 8 item 5; C4).** Greek is quoted from RP, sliced by script. SBLGNT is quoted only to disclose a differing reading on which the row's argument rests. A row resting on wording at a verse in `rp_sbl_differences` names the SBLGNT reading. The PA (7:53-8:11) and 5:4 are disclosed in every row that contains them (section 8 item 6, C5, C6). Both attribution lines travel with any Greek quotation.
3. **MARKS (section 4; three types, never conflated).** An RP pilcrow is edition paragraphing: it informs and never decides. WEB paragraph markers, footnotes and quotation marks are translation formatting and never drive or corroborate. An SBLGNT sign marks a variant site only. Test every claimed mark in BOTH directions against `pmarks_John.json`: a claimed mark that is not there, and a mark at or inside the row that is there and misdescribed. Absence of a mark is never counter-evidence.
4. **TIER WORDS (section 8 item 8; OW-18).** Every count and claim carries its true tier and names the layer or script that holds it. A stronger word than the evidence is a defect; a weaker one is not. Implication is assertion.
5. **QUOTATIONS.** English is quoted only from the WEB, sliced by script, verbatim, under the quotation contract in TOOLKIT.md. Row prose must not reproduce an unquoted witness run (C9).
6. **REGISTER (section 8 items 6 and 7).** Descriptive, third person, plain prose; no devotional or polemical voice; a divided reading is reported neutrally, attributed, never preferred and never moving a seam; cross-tradition material is metadata in prose only; on 'the Jews', the text's referent in its scene (crowd, authorities, Judeans) is described without importing a later reception, and never generalised.
7. **BOTH SIDES (OW-3).** Every seam is assessed from both sides: an onset-only diagnosis is incomplete until the adjacent unit's close is weighed.

**A finding names the FACT and the VERSE to install, never a sentence to paste.** If every reviewer proposes wording, the wording converges and the seven-word gate fails.

## Your lens: {{LANE_TITLE}}

{{LENS}}

## EVERY GREEK STRING YOU WRITE IS COPIED, NEVER ASSEMBLED

A lane downstream of you cannot detect an assembled quotation from your packet alone, so this is a hard rule. A right conclusion on a fabricated quotation is still a defect.

1. **COPY** the exact substring out of `John_rp.txt` (or `John_sbl.txt` for a disclosed SBLGNT reading, signs kept). Never retype it, strip or add an accent, or construct a variant notation the file does not itself contain.
2. **VERIFY before you write it**: the string must be findable as an exact substring of the line you took it from. Do this programmatically; combining marks are invisible by eye.
3. **NAME a variant site rather than rendering it.** A description by verse and position is precise and safe.
4. **Before you return**, run every Greek-script run in your finished deliverable back against the witness file it cites, confirm each is present, and record the check in `greek_collation`. The landing tool repeats the test.

## Save as you go (the efficiency contract)

After each row is judged, append its finished item as one JSON line to `{{OUT}}\work\items.jsonl` and overwrite `{{OUT}}\work\cursor.json` with `{"next_row": "<id or DONE>", "items_saved": N}`. If your context is compacted or you are interrupted, resume from those two files only. A partial file is not acceptance; only the deliverable below is.

## Deliverable

Write JSON only, LF line endings, to `{{OUT}}\{{DELIVERABLE}}`:

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"<the execution named at the top of this brief>",
 "book":"John","role":"primary_{{LANE}}","cluster":"{{CLUSTER}}",
 "model_ordered":"claude-opus-5-5 (grader_fallback, OW-25)",
 "rows_file":{"path":"John/fixup/draft_rows_fixup4_applied.jsonl","sha256":"<the digest you hashed>"},
 "extract":{"path":"<the extract path>","sha256":"<the digest you hashed>","row_line_sha256_confirmed":true},
 "artifacts_reviewed":[{"path":"SP\\...","artifact_sha256_at_review":"<digest>"}],
 "rows_reviewed":["<every row id in your cluster; no sampling>"],
 "items":[{"row_id":"W1-001",
    "verdict":"support | challenge",
    "severity":"high | medium | low   (present EXACTLY when verdict is challenge, and absent on a support)",
    "claim":"the fact, stated by content, with its verse",
    "tier":"MEASURED | EXTRACTED | TRANSCRIBED | REPORTED | INFERRED | ASSUMED   (the true tier of YOUR claim)",
    "decision":"keep | cut at <exact verse> | confidence stands | confidence moves to <level> | reword <field>",
    "both_sides":"what the evidence on EACH side of the row's opening seam says (required on every item)",
    "checks":[{"check":"<your lens step number and name>","result":"<what you found, with the verse>"}],
    "suggested_fix":{"fact":"the fact to install","verse":"the verse it rests on"},
    "evidence":["<exact ref or byte quote>"]}],
 "target_answers":[{"target":"<the target string as given>","rows":["..."],"follows_disposition":true,"evidence":["..."]}],
 "tool_runs":[{"tool":"<tool or your script>","args":"...","rc":0,"result":"<status and counts>"}],
 "greek_collation":{"strings_checked":0,"all_found":true,"method":"<your script and the witness files>"},
 "summary":{"supports":0,"challenges":0,"by_severity":{"high":0,"medium":0,"low":0}},
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"<state that you ran no listing and no glob>",
 "limit":"one lens on one cluster; candidate-only, non-authorizing research review"}
```

**THE FIELD NAMES ABOVE ARE THE CONTRACT AND THE LANDING TOOL ENFORCES THEM EXACTLY.** `role` is the string `primary_{{LANE}}`; items are keyed `row_id`; the fact field is `claim`; `summary` uses `supports`, `challenges` and `by_severity`. `severity` takes `high`, `medium` or `low` and is present exactly when `verdict` is `challenge`. `attempt_id`, `execution_id` and `cluster` must equal this brief's exactly. One item per row in your cluster, no more and no fewer, each with a non-empty `claim`, a `tier` from the list, a non-empty `both_sides`, a non-empty `evidence` and **a `checks` list with one entry for every numbered step of your lens**. A row with several findings carries its gravest as the item and the rest inside `evidence`, each named. `summary` must equal the counts recomputed over `items`. `target_answers` carries exactly one entry for each target listed above (an empty list when none is listed). `tool_runs` names at least the validator suite run on your private copy and your own byte-collation script. `rows_file.sha256` must be `{{ROWS_SHA}}`.

**THIN WORK IS REFUSED AT LANDING.** A support is a finding too: it states what you tested and what the bytes showed, by verse. A `checks` entry that only says "ok", "fine", "consistent" or the like, without the verse and the fact found, counts as missing. The landing tool measures this, re-collates every Greek run, and recounts.

## Budget

Keep to roughly {{BUDGET}} tool calls. Do the byte work with one or two scripts of your own in `work\` whose output is a summary, not a dump. Report exactly what you ran and what it returned; a claimed run that did not happen is the worst thing you can put in a record.

## YOUR FINAL MESSAGE (OW-8 evidence-and-decision record)

Return JSON only: `attempt_id`, `execution_id`, `cluster`, `sources` (exact paths with the digest you took), `deliverable`, `deliverable_sha256`, `rows_reviewed`, `summary`, `changes_made_or_no_change`, `verification_evidence`, `unresolved_uncertainty`, `e19_selfreport`, `limit` ("accountable work summary; not chain of thought and not independent proof").

**Do not soften a challenge to make the round look clean, and do not manufacture one to look thorough.** A row that is right is supported with its reason.
