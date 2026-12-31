<!-- TEMPLATE-HEADER (build_review_launch.py strips this first line before rendering): ported 2026-12-09 by lane rom_review_tooling_r0_a1 from SP\Rev\review\BRIEF_RC.template.md. Changed: on claude-opus-5-5 (a check, not a Fable lane); Romans validator with --attempt; Romans §8. -->
# CONFIRM BRIEF RC: one orchestrator byte fix to Romans part {{PART}} (M8_fable, OW-40)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (Paul's letter to the Romans, in Greek with a public-domain English translation) for a study corpus. You read the Robinson-Pierpont Byzantine text (Unlicense), the SBLGNT (CC BY 4.0) and the World English Bible (public domain), verify quotations byte for byte, and confirm or refute one byte-level fix to candidate reading-unit rows. The task is textual and literary review.

You are the ONE blind confirm lane for a byte fix the orchestrator made to part {{PART}} after the book's fix-up round (OW-40: a byte error found then is fixed by the orchestrator and confirmed by one blind lane). You authored none of the rows and none of the fix. Your task is to try to refute the fix from the bytes. The work is candidate-only, NON-AUTHORIZING research. This brief is binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. {{MODEL_SENTENCE}} Your authority (OW-36) travels in your launch message; you may verify the grant in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, and so does its `work\` subdirectory: the orchestrator created both before launch. Write your deliverable directly to `{{OUT}}\{{DELIVERABLE}}`. **Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. A tool call that carries a `glob` parameter, or whose `path` names a DIRECTORY, is a glob in form even when its filter names only pinned files: give every call one exact file path. State in your final message that you ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path, including your own; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, and your own scripts, private copies, tool reports and saved units under `{{OUT}}\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the environment and run `python -B`; the part validator and the suite start child processes, and without the variable a child could write bytecode under `SP\Rom\tools\`. Write scripts with your file-writing tool, never as a heredoc or `python -c` with escapes. Write every file with LF line endings (write bytes, or open with newline="\n"); a CR byte in your deliverable is refused at landing.
- **The tools you may RUN** are exactly those the PINNED INPUTS mark RUN, each on PRIVATE COPIES under `{{OUT}}\work\` and with every output path there. From your own scripts you may IMPORT `SP\Rom\tools\rom_lib.py`; it binds `greek_lib.py` by its exact path, which you never run. Every other file is READ ONLY. Never pass `--write` to any tool.

## BLINDNESS

You see the BEFORE rows, the AFTER rows, the orchestrator's fix record, §8 of the strategy, TOOLKIT.md, the witness, mark and inventory files and the tools. **You never see** the review lanes' work, the BOSS rulings, the orchestrator's notes beyond the fix record, the campaign's cycle state or any transcript.

**FORBIDDEN:** every other model lane (`M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol`, `comparison\`); every other book's directory under SP (nothing from another book passes as this book's, E-65); `SP\Rom\review\` beyond the files named in PINNED INPUTS; `SP\Rom\freeze\`; every file under `M8\lexical_substrate\` that PINNED INPUTS does not name; the SBLGNT apparatus and the Swete reference directories under `greek_substrate\`; every `*_attempt_receipts.jsonl`; the writers' and every other lane's OUT directories and final messages; the campaign logs and transcripts.

## PINNED INPUTS

These are the sha256 digests of the bytes on disk as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

{{PINS}}

## The fix

BEFORE is `{{ROWS_PATH}}` at `{{ROWS_SHA}}` ({{ROWS_N}} rows). AFTER is `{{AFTER_PATH}}`. The record is `{{FIXREC_PATH}}`. Their digests are in PINNED INPUTS.

## Steps (each by a script of yours in `work\`)

1. **The diff.** Every (row, field) whose JSON value differs between BEFORE and AFTER, and every line whose bytes differ; the row count, the ids and their order must be equal.
2. **Against the record.** Every change the record lists is present exactly as recorded (old to new), and no change is unlisted.
3. **Each change on the bytes.** Re-measure the byte fact the change claims against the witness or mark files; try to refute it. The new value must be true on the bytes and must break nothing else in its row (a quotation, the ref grammar, a tier word, a disclosure).
4. **The tools.** RUN `_validate_writer_part_rom.py <copy> --part {{PART}} --attempt rom_writer_{{PART}}_a1` and `run_validator_suite.py` on a private copy of AFTER: no new HARD failure, and no new flag class on a changed row compared with the same runs on BEFORE.

## THE STRATEGY'S BINDING SECTIONS (copied by script from the pinned strategy; where this brief's own words and these differ, these win, and the difference is a finding against this brief, with one exception: the model of every lane follows the owner's answer of 2026-12-09, which post-dates the strategy)

### §8, whole

{{STRAT8}}

Note on §8 rule 2, outside the copy: in the rows the `span` field is written `Rom.C.V-Rom.C.V`, the schema form the writer template sets and the part validator enforces; rule 2's `C:V-C:V` names the same WEB-face span in prose. The field's notation is therefore not a finding.

## EVERY GREEK STRING YOU WRITE IS COPIED, NEVER ASSEMBLED

A lane downstream of you cannot tell an assembled quotation from a copied one by reading your deliverable, so this is a hard rule. A right conclusion on a fabricated quotation is still a defect.

1. **COPY** the exact substring out of `Rom_rp.txt` (or `Rom_sbl.txt` for a disclosed SBLGNT reading, signs kept) by script. Never retype it, strip or add an accent, normalise it, or build a variant notation the file does not contain. Never quote Greek from TOOLKIT.md, the strategy or a lexical output: they carry slices for their own use.
2. **VERIFY before you write it**: the string must be an exact substring of the verse line you took it from. Do this programmatically; combining marks are invisible by eye.
3. **NAME a variant site rather than rendering it**: a description by verse and position is precise and safe.
4. **Before you return**, run every Greek-script run in your finished deliverable back against the witness file it cites, and record the check in `greek_collation`.

## Save as you go (the efficiency contract)

After each change is judged, append its finished record as one JSON line to `{{OUT}}\work\items.jsonl` and overwrite `{{OUT}}\work\cursor.json` with `{"next": "<id or DONE>", "saved": N}`. If your context is compacted or you are interrupted, resume from those two files only. A partial file is not acceptance; only the deliverable is.

## Budget

Keep to roughly {{BUDGET}} tool calls. Do the byte work with one or two scripts of your own in `work\` whose output is a summary, not a dump. Report exactly what you ran and what it returned; a claimed run that did not happen is the worst thing you can put in a record.

## Deliverable

Write JSON only, LF line endings, to `{{OUT}}\{{DELIVERABLE}}`:

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"<the execution named at the top of this brief>","book":"Rom","lane":"RC","part":"{{PART}}",
 "before":{"path":"<SP-relative>","sha256":"..."},"after":{"path":"<SP-relative>","sha256":"..."},"fix_record":{"path":"<SP-relative>","sha256":"..."},
 "verdict":"CONFIRMED | NOT_CONFIRMED",
 "diff":[{"row_id":"<id>","field":"<field>","old":"...","new":"..."}],
 "per_change":[{"row_id":"<id>","field":"<field>","in_record":true,"claimed_fact":"...","measured":"<script + input + output>","holds":true,"breaks_nothing_else":true,"evidence":["<byte-cited>"]}],
 "unlisted_changes":[],"missing_changes":[],
 "tool_runs":[{"tool":"...","args":"...","rc":0,"result":"..."}],
 "greek_collation":{"strings_checked":0,"all_found":true,"method":"..."},
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"<state that you ran no listing and no glob>",
 "limit":"one blind confirmation of one fix; candidate-only, non-authorizing research"}
```

CONFIRMED only when every change holds on the bytes, breaks nothing else, and nothing is unlisted or missing. Do not soften a refutation, and do not manufacture one.

## YOUR FINAL MESSAGE (evidence-and-decision record, at most 25 lines)

Return at most 25 lines holding: `attempt_id`; `execution_id`; `deliverable` (its path) and `deliverable_sha256`; `sources` (the count of pins whose digest you matched, and any mismatch by path); `verdict`; the counts of changes confirmed, refuted, unlisted and missing; `tool_runs` (tool, args, rc, result); `decision` (what you concluded and on what evidence, in one or two lines); `unresolved_uncertainty`; `e19_selfreport` (state that you ran no listing and no glob); `limit` ("accountable work summary; not chain of thought and not independent proof").
