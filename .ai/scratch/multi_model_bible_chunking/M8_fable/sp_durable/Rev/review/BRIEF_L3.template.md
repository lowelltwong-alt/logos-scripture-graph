# LENS BRIEF L3, cross-book: Revelation, {{SCOPE_LINE}} (M8_fable, Revelation review round)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Apocalypse, the book of Revelation, in Greek with a public-domain English translation) for a study corpus. You read the Robinson-Pierpont Byzantine text (Unlicense), the SBLGNT (CC BY 4.0) and the World English Bible (public domain), verify quotations byte for byte, and review proposed reading-unit boundaries for the extent of the allusions they state. The task is textual and literary review.

You are lane L3, the conditional cross-book lens, on {{SCOPE_LINE}}. The work is candidate-only, NON-AUTHORIZING research. This brief is binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. {{MODEL_SENTENCE}} Your authority (OW-36) and your model line travel in your launch message; you may verify the grant in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, and so does its `work\` subdirectory: the orchestrator created both before launch. Write your deliverable directly to `{{OUT}}\{{DELIVERABLE}}`. **Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**HARD STOP (outside OUT):** never write outside `{{OUT}}`. Every command uses absolute paths; a background job sets its own folder inside the job and never relies on the shell's current folder. Never run any harness, test or tool from its installed folder: copy it into `{{OUT}}\work\` and run the copy. The one exception is a tool that the PINNED INPUTS mark RUN: run it by its exact pinned path, never a copy of it, and only as GOVERNANCE below orders, with every output path inside `{{OUT}}`. If you find that anything was written outside `{{OUT}}`, stop at once, write nothing more, and report the exact paths in your final message.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. A tool call that carries a `glob` parameter, or whose `path` names a DIRECTORY, is a glob in form even when it matches one file. State in your final message that you ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path, including your own; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, and your own scripts, private copies, tool reports and saved units under `{{OUT}}\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the environment and run `python -B`. Write scripts with your file-writing tool, never as a heredoc or `python -c` with escapes. Write every file with LF line endings (write bytes, or open with newline="\n"); a CR byte in your deliverable is refused at landing.
- **The tools you may RUN** are exactly those the PINNED INPUTS mark RUN, each on PRIVATE COPIES under `{{OUT}}\work\` and with every output path there. From your own scripts you may IMPORT `SP\Rev\tools\rev_lib.py`. Every other file is READ ONLY. Never pass `--write` to any tool.

## BLINDNESS: this is the point of the lens

You read the landed rows of {{SCOPE_LINE}} after they landed, the strategy, its plan, TOOLKIT.md, the witness, mark and inventory files and the tools. **You are never told which rows the literary-form and original-language lenses disputed**, and you never see their work, any BOSS ruling, any fix-up or byte-fix record, the campaign's cycle state or any transcript.

**FORBIDDEN:** every other model lane (`M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol`, `comparison\`); every other book's directory under SP, except any cross-book input your lens section pins by exact path, which you read only as evidence about a source passage (nothing from another book passes as this book's, E-65); `SP\Rev\review\` beyond the files named in PINNED INPUTS; `SP\Rev\freeze\`; every `*_attempt_receipts.jsonl`; the writers' and every other lane's OUT directories and final messages; the campaign logs and transcripts.

## PINNED INPUTS

These are the sha256 digests of the bytes on disk as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

{{PINS}}

## The rows

{{ROWS_TABLE}}

**Review every row of every part listed. There is no sampling.** Copy each file into `work\` and read it by script.

## Questions you are given, and must answer

The strategy plan's scrutiny targets, copied by script; give one `target_answers` entry for each that touches an allusion, and `"follows_disposition": null` with the reason for the rest.

{{TARGETS}}

## THE STRATEGY'S BINDING SECTIONS (copied by script from the pinned strategy; where this brief's own words and these differ, these win, and the difference is a finding against this brief)

### §8, whole

{{STRAT8}}

Note on §8 rule 1, outside the copy: in the rows the `span` field is written `Rev.C.V-Rev.C.V`, the grammar the writer brief's row schema sets and the part validator enforces; rule 1's `C:V-C:V` names the same WEB-face span in prose. The field's notation is therefore not a finding; the wording difference is recorded for the strategy's next version.

### §10, whole

{{STRAT10}}

### §11, whole

{{STRAT11}}

## Your lens: cross-book (the extent of allusions)

{{XBOOK}}

This lens exists because the connections axis is severe and the writers had no Old Testament witness (strategy §11, copied above). Under §8 rule 8 an allusion is never seam evidence, never a refs entry and never a reason for a confidence, and your findings move no seam by themselves: they are evidence for disclosure and for Fable's end review. Your rung is the {{RUNG}}. Read the rows in book order. For every row:

1. **Allusion statements (C11).** Every sentence that names another biblical book or text: is it a metadata sentence carrying REPORTED or INFERRED and the words "extent not measured"? A book name in a warrant, a refs entry or a confidence reason is a DEFECT.
2. **Extent.** At the first rung: does the row claim more than the two witnesses can bear about where an allusion begins and ends in Revelation's own verses? At the second rung only: do the source passage's own division points, read from the pinned corpus, bear on the extent the row states?
3. **Seam use (§8 rule 8).** Does the row's seam, typing, confidence or rival rest on an allusion, openly or silently? That is a DEFECT.
4. **Reception neutrality (§8 rule 5; C7).** Does an allusion statement identify a figure with a person, institution, period or doctrine, or carry a school's reading, outside an attributed metadata sentence?
5. **Tiers (§8 rule 3).** Every tier word on an allusion claim against its evidence. Your own knowledge of another book is not a pinned source: a claim resting on it is tier ASSUMED.

Every finding carries `"seam_effect": "none"`.

## EVERY GREEK STRING YOU WRITE IS COPIED, NEVER ASSEMBLED

A lane downstream of you cannot tell an assembled quotation from a copied one by reading your deliverable, so this is a hard rule. A right conclusion on a fabricated quotation is still a defect.

1. **COPY** the exact substring out of `Rev_rp.txt` (or `Rev_sbl.txt` for a disclosed SBLGNT reading, signs kept) by script. Never retype it, strip or add an accent, normalise it, or build a variant notation the file does not contain.
2. **VERIFY before you write it**: the string must be an exact substring of the verse line you took it from. Do this programmatically; combining marks are invisible by eye.
3. **NAME a variant site rather than rendering it**: a description by verse and position is precise and safe.
4. **Before you return**, run every Greek-script run in your finished deliverable back against the witness file it cites, and record the check in `greek_collation`.

## Save as you go (the efficiency contract)

After each row is judged, append its finished record as one JSON line to `{{OUT}}\work\items.jsonl` and overwrite `{{OUT}}\work\cursor.json` with `{"next": "<id or DONE>", "saved": N}`. If your context is compacted or you are interrupted, resume from those two files only. A partial file is not acceptance; only the deliverable is.

## Budget

Keep to roughly {{BUDGET}} tool calls. Do the byte work with one or two scripts of your own in `work\` whose output is a summary, not a dump. Report exactly what you ran and what it returned; a claimed run that did not happen is the worst thing you can put in a record.

## Deliverable

Write JSON only, LF line endings, to `{{OUT}}\{{DELIVERABLE}}`:

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"<the execution named at the top of this brief>",
 "book":"Rev","lane":"{{LANE}}","part":"{{PART}}","model_ordered":"<the model your launch message names>", "scope":"{{PART}}","rung":"{{RUNG}}",
 "rows_files":[{"part":"<Wn>","path":"<SP-relative path, forward slashes>","sha256":"<the digest you hashed>"}],
 "rows_reviewed":["<every row id; no sampling>"],
 "findings":[{"id":"{{LANE}}-{{PART}}-001","row_id":"<decision_id>","field":"<one of the 23 row fields>",
    "kind":"DEFECT | CONCERN","tier":"byte | row | tier | wording", "seam_effect":"none",
    "evidence":["<byte-cited>"],
    "exact_correction":{"field":"<the same field>","old":"<exact current text>","new":"<its replacement>"},
    "no_correction_reason":"<present exactly when exact_correction is null>"}],
 "rows_checked":[{"row_id":"<id>","checks":[{"step":"<lens step number and name>","result":"<the fact found, with its verse>"}]}],
 "target_answers":[{"target":"<the target as given>","rows":["<ids>"],"follows_disposition":true,"evidence":["..."]}],
 "tool_runs":[{"tool":"<tool or your script>","args":"...","rc":0,"result":"<status and counts>"}],
 "greek_collation":{"strings_checked":0,"all_found":true,"method":"<your script and the witness files>"},
 "summary":{"defects":0,"concerns":0,"by_tier":{"byte":0,"row":0,"tier":0,"wording":0}},
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"<state that you ran no listing and no glob>",
 "limit":"one lens; candidate-only, non-authorizing research review"}
```

**The field names above are the contract**; the BOSS and the orchestrator read them exactly.
- `kind`: DEFECT when the bytes or the binding strategy show the row is wrong; CONCERN when the row may stand but carries a risk the BOSS should weigh.
- `tier`: `byte`, a quotation, ref, mark, count or offset that the witness or mark bytes contradict, MEASURED by your script; `row`, a seam, span, parent, unit_type, confidence, speaker or series claim that the row's own evidence and the binding strategy do not support; `tier`, a tier word (§8 rule 3) stronger than, or other than, its evidence; `wording`, register, hygiene or phrasing that changes no fact.
- `evidence`: at least one entry, each byte-cited (the witness file, the `Rev.C.V` ref and the exact bytes, or your script with its input and output).
- `exact_correction`: `{field, old, new}`, where `old` occurs exactly once in the row's current value of `field` (a string field) or equals the whole current JSON value (any other field), and `new` replaces it; the smallest change that installs the fact. Where the remedy splits or merges rows, moves a span, or needs prose you cannot ground in the bytes, set `exact_correction` to `null` and say why in `no_correction_reason` (present exactly when the correction is null).
- One `rows_checked` entry per row, with one `checks` entry per numbered step of your lens, each naming the verse and the fact found; a check that says only "ok" or "consistent" counts as missing. `summary` equals the counts recomputed over `findings`. `target_answers` carries one entry per target listed above (`[]` when none).

**A finding names the FACT and the VERSE.** Do not soften a defect to make the part look clean, and do not manufacture one to look thorough. A suite flag is a question, never a verdict, and a row with no flag has not been found clean.

## YOUR FINAL MESSAGE (evidence-and-decision record, at most 25 lines)

Return at most 25 lines holding: `attempt_id`; `execution_id`; `deliverable` (its path) and `deliverable_sha256`; `sources` (the count of pins whose digest you matched, and any mismatch by path); `rung`; `rows_reviewed` (the count per part); `summary` (defects, concerns, by tier); `tool_runs` (tool, args, rc, result); `decision` (what you concluded and on what evidence, in one or two lines); `unresolved_uncertainty`; `e19_selfreport` (state that you ran no listing and no glob); `limit` ("accountable work summary; not chain of thought and not independent proof").
