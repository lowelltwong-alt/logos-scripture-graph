# BOSS RULING BRIEF {{LANE}}: Revelation half {{PART}}, parts {{HALF_PARTS}} (M8_fable, Revelation review round)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Apocalypse, the book of Revelation, in Greek with a public-domain English translation) for a study corpus. You read the Robinson-Pierpont Byzantine text (Unlicense), the SBLGNT (CC BY 4.0) and the World English Bible (public domain), verify quotations byte for byte, and rule on review findings about proposed reading-unit boundaries. The task is textual and literary review.

You are the BOSS for half {{PART}} of the writer parts, parts {{HALF_PARTS}}: for each part in turn you rule on the blind lenses' findings on that part and decide that part's verdict. The owner chose on 2026-12-09 (OW-46) that the round-1 BOSS rulings run in two batches, W1 to W5 and W6 to W10; each part is still ruled on its own rows, its own lens findings and the bytes, exactly as a ruling on that part alone would be. You authored none of the rows and none of the findings. The work is candidate-only, NON-AUTHORIZING research. This brief is binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. {{MODEL_SENTENCE}} Your authority (OW-36) and your model line travel in your launch message; you may verify the grant in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, and so does its `work\` subdirectory: the orchestrator created both before launch. Write your deliverable directly to `{{OUT}}\{{DELIVERABLE}}`. **Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. A tool call that carries a `glob` parameter, or whose `path` names a DIRECTORY, is a glob in form even when it matches one file. State in your final message that you ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path, including your own; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, and your own scripts, private copies, tool reports and saved units under `{{OUT}}\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the environment and run `python -B`. Write scripts with your file-writing tool, never as a heredoc or `python -c` with escapes. Write every file with LF line endings (write bytes, or open with newline="\n"); a CR byte in your deliverable is refused at landing.
- **The tools you may RUN** are exactly those the PINNED INPUTS mark RUN, each on PRIVATE COPIES under `{{OUT}}\work\` and with every output path there. The one exception is the ruling applier `SP\Rev\review\apply_part_ruling.py`: RUN it in place and only with `--digest-only`, because it reads the part's rows from its own location under SP; so run, it writes nothing. From your own scripts you may IMPORT `SP\Rev\tools\rev_lib.py`. Every other file is READ ONLY. Never pass `--write` to any tool.

## What you see

Each part's rows at their digest, each part's lens deliverables listed below (installed by receipt), the strategy, its plan, TOOLKIT.md, the witness, mark and inventory files and the tools. You never see the reviews of any part outside this half, the cross-book lens, any byte-fix record, the campaign's cycle state or any transcript.

**FORBIDDEN:** every other model lane (`M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol`, `comparison\`); every other book's directory under SP (nothing from another book passes as this book's, E-65); `SP\Rev\review\` beyond the files named in PINNED INPUTS; `SP\Rev\freeze\`; every `*_attempt_receipts.jsonl`; the writers' and every other lane's OUT directories and final messages; the campaign logs and transcripts.

## PINNED INPUTS

These are the sha256 digests of the bytes on disk as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

{{PINS}}

## Your round

{{ROUND}}

## The parts of this half: rows, edges, questions and lens deliverables

Rule the parts one at a time, in this order. A part's ruling rests only on its own rows, its own lens findings and the bytes; a finding on one part never moves another part's verdict. **Review every row of every part. There is no sampling.** Copy each rows file into `work\` and read it by script; run every tool on the copy. Each part's questions are the strategy plan's scrutiny targets that name that part, each with its own disposition, copied by script: give one `target_answers` entry for each in that part's section. They are asked, not ruled: no reading or tradition is selected by a question.

{{PART_BLOCKS}}

## Round-1 orders

{{ORDERS}}

## THE STRATEGY'S BINDING SECTIONS (copied by script from the pinned strategy; where this brief's own words and these differ, these win, and the difference is a finding against this brief)

### §8, whole

{{STRAT8}}

Note on §8 rule 1, outside the copy: in the rows the `span` field is written `Rev.C.V-Rev.C.V`, the grammar the writer brief's row schema sets and the part validator enforces; rule 1's `C:V-C:V` names the same WEB-face span in prose. The field's notation is therefore not a finding; the wording difference is recorded for the strategy's next version.

### §10, whole

{{STRAT10}}

### §11, whole

{{STRAT11}}

## Ruling discipline

- In each part's section, rule on EVERY finding id listed above for that part, exactly once, in `rulings`. You may add an id only for a defect you find in the bytes yourself, prefixed `PB-`.
- Re-measure by script, against the witness and mark files, every byte fact a ruling relies on: a lens's evidence is REPORTED to you until you measure it.
- The lenses are decorrelated voices (OW-44), not a vote: a split between them is decided on the bytes and the binding strategy, never by count (strategy §11).
- Byte, row and tier findings are ruled: a correction, a FIXUP order (round 1 only), or a dismissal. A tier word stronger than, or other than, its evidence (§8 rule 3, OW-18) is corrected when the exact correction is one you have re-measured; where you cannot correct it exactly, it goes to `for_fable_end_review` with the reason. Wording findings that change no fact go to `for_fable_end_review` (OW-40), never to a correction or an order.
- Each dismissal carries its reason, naming the bytes or the strategy rule it rests on.
- No ruling adjudicates a divided reading, selects a textual reading or tradition, identifies a figure (§8 rule 5) or moves a seam on an allusion (§8 rule 8). Where a finding touches one, say so and route it to `for_fable_end_review`.
- A correction is exact: (`row_id`, `field`, `old`, `new`), where `old` occurs exactly once in the row's current value of `field` (a string field) or equals the whole current JSON value (any other field). Corrections apply in your order, each to the result of those before it. A correction never splits or merges rows and never changes `span`: the applier refuses a `span` correction, because moving a seam needs a writer (a FIXUP order in round 1, otherwise `for_fable_end_review`).
- A FIXUP order (round 1 only) is for a remedy that needs a writer: moving a seam, splitting or merging rows, or rewriting a rationale from the bytes. Each order names the row, the field or fields, the exact span(s) to change or the seam, the fact to install and the verse it rests on. The order set must be complete, because the part gets one fix-up execution (OW-40).
- `expected_rows_sha256_after`: for ACCEPT, the rows' digest above; for ACCEPT_WITH_CORRECTIONS, the digest of the rows after your corrections, computed by RUNNING `SP\Rev\review\apply_part_ruling.py --part <the section's part> --ruling <that section saved alone as a draft under work\> --digest-only` (it writes nothing); for FIXUP, null. The applier rewrites only a corrected row's line, as `json.dumps(row, ensure_ascii=False)`, and keeps every other line's bytes.

## Verdicts, one per part: {{VERDICTS}}

- ACCEPT: no correction and no order.
- ACCEPT_WITH_CORRECTIONS: at least one correction and no order.
- FIXUP: at least one order and no correction (fold any exact correction into the orders).

## EVERY GREEK STRING YOU WRITE IS COPIED, NEVER ASSEMBLED

A lane downstream of you cannot tell an assembled quotation from a copied one by reading your deliverable, so this is a hard rule. A right conclusion on a fabricated quotation is still a defect.

1. **COPY** the exact substring out of `Rev_rp.txt` (or `Rev_sbl.txt` for a disclosed SBLGNT reading, signs kept) by script. Never retype it, strip or add an accent, normalise it, or build a variant notation the file does not contain.
2. **VERIFY before you write it**: the string must be an exact substring of the verse line you took it from. Do this programmatically; combining marks are invisible by eye.
3. **NAME a variant site rather than rendering it**: a description by verse and position is precise and safe.
4. **Before you return**, run every Greek-script run in your finished deliverable back against the witness file it cites, and record the check in `greek_collation`.

## Save as you go (the efficiency contract)

After each finding is judged, append its finished record as one JSON line to `{{OUT}}\work\items.jsonl` and, when a part's section is complete, save it alone as `{{OUT}}\work\section_<part>.json`; overwrite `{{OUT}}\work\cursor.json` with `{"next": "<id or DONE>", "saved": N}`. If your context is compacted or you are interrupted, resume from those two files only. A partial file is not acceptance; only the deliverable is.

## Budget

Keep to roughly {{BUDGET}} tool calls. Do the byte work with one or two scripts of your own in `work\` whose output is a summary, not a dump. Report exactly what you ran and what it returned; a claimed run that did not happen is the worst thing you can put in a record.

## Deliverable

Write JSON only, LF line endings, to `{{OUT}}\{{DELIVERABLE}}`: one object holding one section per part, in the order above. Each section is exactly the per-part BOSS ruling schema below; the orchestrator's splitter writes each section alone, unchanged, as that part's ruling file, and the applier reads it there. A section with a missing or an extra key is refused at the split (the only optional key is `target_answers`).

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"<the execution named at the top of this brief>",
 "book":"Rev","lane":"{{LANE}}","half":"{{PART}}","parts":{{HALF_PARTS_JSON}},
 "sections":[
   ,
   "<one section per part, in the order of parts>"],
 "e19_selfreport":"<state that you ran no listing and no glob>",
 "limit":"one batched BOSS ruling on one half, one section per part; candidate-only, non-authorizing research"}
```

Each section's `attempt_id` and `execution_id` are this lane's. In each section, every finding id of that part appears once in `rulings`; each `dismissed` and `for_fable_end_review` entry has its `rulings` entry too. For ACCEPT both lists of changes are empty; the applier refuses a ruling whose corrections do not each match exactly once in order, or whose result is not at `expected_rows_sha256_after`.

## YOUR FINAL MESSAGE (evidence-and-decision record, at most 25 lines)

Return at most 25 lines holding: `attempt_id`; `execution_id`; `deliverable` (its path) and `deliverable_sha256`; `sources` (the count of pins whose digest you matched, and any mismatch by path); per part: `verdict`, the counts of corrections, orders, dismissals and end-review items, and `expected_rows_sha256_after`; `tool_runs` (tool, args, rc, result); `decision` (what you concluded and on what evidence, in one or two lines); `unresolved_uncertainty`; `e19_selfreport` (state that you ran no listing and no glob); `limit` ("accountable work summary; not chain of thought and not independent proof").
