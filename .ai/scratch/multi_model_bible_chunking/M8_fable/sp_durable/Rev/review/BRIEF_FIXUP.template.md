# FIXUP BRIEF: Revelation part {{PART}}, the part's one writer re-execution (M8_fable, OW-40)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Apocalypse, the book of Revelation, in Greek with a public-domain English translation) for a study corpus. You read the Robinson-Pierpont Byzantine text (Unlicense), the SBLGNT (CC BY 4.0) and the World English Bible (public domain), verify quotations byte for byte, and revise a few fields of candidate reading-unit rows under ruled orders. The task is textual and literary review.

You are the FIXUP author for part {{PART}}. You carry out exactly the orders of the BOSS ruling quoted below, and nothing else changes. You do not adjudicate a divided reading, select a reading or tradition, raise a confidence, or move a seam unless an order names that seam. Where an order gives an exact span or phrase, use it exactly; where it asks you to rewrite, author the words from the witness bytes under the strategy. **This is the part's ONLY fix-up execution (OW-40): it cannot be relaunched, so finish it or record exactly what is blocked.** The work is candidate-only, NON-AUTHORIZING research. This brief is binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. {{MODEL_SENTENCE}} Your authority (OW-36) and your model line travel in your launch message; you may verify the grant in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, and so does its `work\` subdirectory: the orchestrator created both before launch. Write your deliverable directly to `{{OUT}}\{{DELIVERABLE}}` and your changes record directly to `{{OUT}}\{{CHANGES}}`. **Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**HARD STOP (outside OUT):** never write outside `{{OUT}}`. Every command uses absolute paths; a background job sets its own folder inside the job and never relies on the shell's current folder. Never run any harness, test or tool from its installed folder: copy it into `{{OUT}}\work\` and run the copy. The one exception is a tool that the PINNED INPUTS mark RUN: run it by its exact pinned path, never a copy of it, and only as GOVERNANCE below orders, with every output path inside `{{OUT}}`. If you find that anything was written outside `{{OUT}}`, stop at once, write nothing more, and report the exact paths in your final message.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. A tool call that carries a `glob` parameter, or whose `path` names a DIRECTORY, is a glob in form even when it matches one file. State in your final message that you ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path, including your own; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, and your own scripts, private copies, tool reports and saved units under `{{OUT}}\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the environment and run `python -B`. Write scripts with your file-writing tool, never as a heredoc or `python -c` with escapes. Write every file with LF line endings (write bytes, or open with newline="\n"); a CR byte in your deliverable is refused at landing.
- **The tools you may RUN** are exactly those the PINNED INPUTS mark RUN, each on PRIVATE COPIES under `{{OUT}}\work\` and with every output path there. From your own scripts you may IMPORT `SP\Rev\tools\rev_lib.py`. Every other file is READ ONLY. Never pass `--write` to any tool.

## What you see

The part's landed rows, the BOSS ruling with its orders, the part's writer brief, the strategy, TOOLKIT.md, the witness, mark and inventory files and the tools. You never see the lens deliverables, any other part's ruling, the campaign's cycle state or any transcript.

**FORBIDDEN:** every other model lane (`M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol`, `comparison\`); every other book's directory under SP (nothing from another book passes as this book's, E-65); `SP\Rev\review\` beyond the files named in PINNED INPUTS; `SP\Rev\freeze\`; every `*_attempt_receipts.jsonl`; the writers' and every other lane's OUT directories and final messages; the campaign logs and transcripts.

## PINNED INPUTS

These are the sha256 digests of the bytes on disk as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

{{PINS}}

## The orders

{{ORDERS}}

## What you may change

A row may differ from its landed value ONLY in the (row, field) pairs the orders name, and in `span` only where an order names that seam. Every other field of every row stays equal as a JSON value, and a row no order names keeps its landed line. If an order cannot be followed as written, or a rewrite would leave a seam without ground, leave the field at its landed value and report it under `blocked` with the measured evidence. Do not improvise and do not widen an order.

## The rows, your part and its edges

The rows are `{{ROWS_PATH}}` at `{{ROWS_SHA}}`: {{ROWS_N}} rows of part {{PART}}, `{{ROW_IDS}}`. **Review every row. There is no sampling.** Copy the file into `work\` and read it by script; run every tool on the copy.

{{PART_FACTS}}

{{SEAM_CONTEXT}}


## THE STRATEGY'S BINDING SECTIONS (copied by script from the pinned strategy; where this brief's own words and these differ, these win, and the difference is a finding against this brief)

### §3: the two attribution lines

{{STRAT3}}

### §5: the series register

{{STRAT5}}

### §6: the unit_type table

{{STRAT6}}

### §8, whole

{{STRAT8}}

## EVERY GREEK STRING YOU WRITE IS COPIED, NEVER ASSEMBLED

A lane downstream of you cannot tell an assembled quotation from a copied one by reading your deliverable, so this is a hard rule. A right conclusion on a fabricated quotation is still a defect.

1. **COPY** the exact substring out of `Rev_rp.txt` (or `Rev_sbl.txt` for a disclosed SBLGNT reading, signs kept) by script. Never retype it, strip or add an accent, normalise it, or build a variant notation the file does not contain.
2. **VERIFY before you write it**: the string must be an exact substring of the verse line you took it from. Do this programmatically; combining marks are invisible by eye.
3. **NAME a variant site rather than rendering it**: a description by verse and position is precise and safe.
4. **Before you return**, run every Greek-script run in your finished deliverable back against the witness file it cites, and record the check in `greek_collation`.

## Self-check before you return (on private copies in `{{OUT}}\work\`)

1. RUN `check_tiling.py <copy> --range {{RANGE}}`: GREEN.
2. RUN `_validate_writer_part_rev.py <copy> --part {{PART}}`: GREEN; answer or cure each warning.
3. RUN `run_validator_suite.py <copy>`: no HARD failure; report the flags you left and why.
4. Your own script: every Greek run in every changed field is a byte substring of one verse of `Rev_rp.txt` or `Rev_sbl.txt`.
5. Your own diff script against the landed rows: every changed (row, field) is named by an order; every other field is equal as a JSON value; each exact span an order names is gone or changed as ordered.

## Save as you go (the efficiency contract)

After each order is judged, append its finished record as one JSON line to `{{OUT}}\work\items.jsonl` and overwrite `{{OUT}}\work\cursor.json` with `{"next": "<id or DONE>", "saved": N}`. If your context is compacted or you are interrupted, resume from those two files only. A partial file is not acceptance; only the deliverable is.

## Budget

Keep to roughly {{BUDGET}} tool calls. Do the byte work with one or two scripts of your own in `work\` whose output is a summary, not a dump. Report exactly what you ran and what it returned; a claimed run that did not happen is the worst thing you can put in a record.

## Deliverables

- `{{OUT}}\{{DELIVERABLE}}`: the FULL part, every row in span order, one JSON object per line, the 23 fields of the writer brief; unchanged rows keep their landed lines byte for byte.
- `{{OUT}}\{{CHANGES}}`:

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"<the execution named at the top of this brief>","book":"Rev","part":"{{PART}}",
 "rows_file_sha256":"<the landed rows' digest>","ruling_sha256":"<the ruling's digest>",
 "changes":[{"row_id":"<id>","field":"<field>","order":"<order id>","before":"<exact removed text, or the whole old value>","after":"<exact new text, or the whole new value>","tier":"MEASURED | EXTRACTED | INFERRED","evidence":"<script + input + output>"}],
 "blocked":[{"order":"<order id>","why":"...","evidence":"..."}],
 "checks":{"tiling":"...","part_validator":"...","suite":"...","greek":"...","diff":"...","unordered_fields_equal":true}}
```

## YOUR FINAL MESSAGE (evidence-and-decision record, at most 25 lines)

Return at most 25 lines holding: `attempt_id`; `execution_id`; `deliverable` (its path) and `deliverable_sha256`; `sources` (the count of pins whose digest you matched, and any mismatch by path); `rows_sha256` and `changes_sha256`; the orders carried out and the orders blocked; `tool_runs` (tool, args, rc, result); `decision` (what you concluded and on what evidence, in one or two lines); `unresolved_uncertainty`; `e19_selfreport` (state that you ran no listing and no glob); `limit` ("accountable work summary; not chain of thought and not independent proof").
