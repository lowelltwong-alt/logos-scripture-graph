# LENS BRIEF {{LANE}}, original language: Revelation part {{PART}} (M8_fable, Revelation review round)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Apocalypse, the book of Revelation, in Greek with a public-domain English translation) for a study corpus. You read the Robinson-Pierpont Byzantine text (Unlicense), the SBLGNT (CC BY 4.0) and the World English Bible (public domain), verify quotations byte for byte, and review proposed reading-unit boundaries. The task is textual and literary review.

You are lane {{LANE}} on part {{PART}}, one blind lens of the Revelation review round. The work is candidate-only, NON-AUTHORIZING research. This brief is binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. {{MODEL_SENTENCE}} Your authority (OW-36) and your model line travel in your launch message; you may verify the grant in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, and so does its `work\` subdirectory: the orchestrator created both before launch. Write your deliverable directly to `{{OUT}}\{{DELIVERABLE}}`. **Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. A tool call that carries a `glob` parameter, or whose `path` names a DIRECTORY, is a glob in form even when it matches one file. State in your final message that you ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path, including your own; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, and your own scripts, private copies, tool reports and saved units under `{{OUT}}\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the environment and run `python -B`. Write scripts with your file-writing tool, never as a heredoc or `python -c` with escapes. Write every file with LF line endings (write bytes, or open with newline="\n"); a CR byte in your deliverable is refused at landing.
- **You RUN no campaign tool:** PINNED INPUTS marks none RUN, because under the owner's 2026-12-09 choice (OW-46) a Fable check lane gets only the inputs its steps open. Do the byte work with your own scripts under `{{OUT}}\work\`, on PRIVATE COPIES and with every output path there; from them you may IMPORT `SP\Rev\tools\rev_lib.py`. Every other file is READ ONLY.

## BLINDNESS: this is the point of the whole round

You see only what PINNED INPUTS names: the rows at their digest, your part's word-study extract, the evidence files your lens steps open and, where this part borders the 8:5/8:6 seam, the one neighbour row carried below, under "The rows, your part and its edges". The strategy's binding sections, the part's facts and its scrutiny targets reach you as script copies inside this brief. **You never see** any other review lane's work on any part, any BOSS ruling, any fix-up brief or order, any byte-fix record, the campaign's cycle state or any transcript. Other blind lanes review these same rows under another lens or on another model, and the value of the round is that none of you saw another.

**FORBIDDEN:** every other model lane (`M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol`, `comparison\`); every other book's directory under SP (nothing from another book passes as this book's, E-65); `SP\Rev\review\` beyond the files named in PINNED INPUTS; `SP\Rev\freeze\`; every `*_attempt_receipts.jsonl`; the writers' and every other lane's OUT directories and final messages; the campaign logs and transcripts.

## PINNED INPUTS

These are the sha256 digests of the bytes on disk as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

{{PINS}}

## The rows, your part and its edges

The rows are `{{ROWS_PATH}}` at `{{ROWS_SHA}}`: {{ROWS_N}} rows of part {{PART}}, `{{ROW_IDS}}`. **Review every row. There is no sampling.** Copy the file into `work\` and read it by script; run every script of yours on the copy.

{{PART_FACTS}}

{{SEAM_CONTEXT}}

## Your part's word-study extract

`{{EXTRACT_PATH}}` at `{{EXTRACT_SHA}}` holds, for the verses of part {{PART}} ({{RANGE}} on the WEB face), the installed original-language layer's word rows of both witnesses (RP, then SBLGNT) and the lemma rows those words reach, each line byte-copied from the layer by `make_part_extract.py`; line 1 is a header naming every source file with its sha256, the verse range and the counts. Read it by script. Every value keeps the tier and the source its row gives it: quote a tier as given and never raise it; a lexicon entry is whole and is REPORTED from the lexicon it names. The extract is evidence for your steps, never a ruling: where it and a witness file differ, the witness bytes win, and you record the difference in `unresolved_uncertainty`.

## Questions you are given, and must answer

These are the strategy plan's scrutiny targets that name this part, each with its own disposition, copied by script. Give one `target_answers` entry for each: does each row the target touches follow the disposition, and on what evidence? They are asked, not ruled: no reading or tradition is selected by a question.

{{TARGETS}}

## THE STRATEGY'S BINDING SECTIONS (copied by script from the pinned strategy; where this brief's own words and these differ, these win, and the difference is a finding against this brief)

### §3: the two attribution lines

{{STRAT3}}

### §5: the series register

{{STRAT5}}

### §6: the unit_type table

{{STRAT6}}

### §8, whole

{{STRAT8}}

Note on §8 rule 1, outside the copy: in the rows the `span` field is written `Rev.C.V-Rev.C.V`, the grammar the writer brief's row schema sets and the part validator enforces; rule 1's `C:V-C:V` names the same WEB-face span in prose. The field's notation is therefore not a finding; the wording difference is recorded for the strategy's next version.

### §10, whole

{{STRAT10}}

### §11, whole

{{STRAT11}}

## Your lens: original language (the RP text and its differences from SBLGNT first)

Read in this order: the strategy sections copied above (§8, then the §10 conventions C5, C6, C8, C9, C10 and C13), your part's word-study extract (its header row first), then for each row the RP and SBLGNT lines of its verses and of the verses on each side of its seams (by script), then the row. For every row:

1. **Splices.** Byte-collate every Greek string in every field against `Rev_rp.txt`, or `Rev_sbl.txt` for a disclosed reading, by script. A string that is not an exact substring of the verse it cites is a `byte` DEFECT.
2. **Witness differences (§8 rule 10; C6).** The sign verses inside the span listed as bare locations; where the row quotes RP at a difference verse, compute both skeletons with `rev_lib` and test whether the quoted words fall on or across a sign or are not contiguous in SBLGNT; if so, SBLGNT's wording must be disclosed. A rival is never rejected on a word SBLGNT lacks.
3. **Numbering and the standing clause (§8 rules 1 and 11; C5, C10).** Spans and tokens on the WEB face at offset zero; no `web:` or `rp:` token at 12:18; the row holding 13:1 and the row ending at 12:17 as rule 11 requires, wherever the part touches them.
4. **The seam in Greek, from both sides.** Name the connective, particle, vocative, formula or other Greek signal at the row's onset AND at the close of the unit before it; say whether the Greek bears the seam, is neutral, or tells against it.
5. **Marks in both directions (§8 rule 9; C8).** Test every mark the row claims against `pmarks_Rev.json` (RP verse-start and mid-verse pilcrows with their offsets, SBLGNT signs), and every RP pilcrow or SBLGNT sign of the disclosure set against what the row says. A mark at verse N divides N-1 from N. Never let one mark type stand for another; the absence of a mark is never counter-evidence.
6. **The versional face (§8 rules 10 and 13).** Where the argument touches a point at which the WEB departs from RP in person, number or speaker (`rev_web_departures.v1.json`), the row quotes RP, discloses the WEB wording and argues from the Greek. A WEB-only feature offered as Greek evidence is a finding; RP's grammar is quoted as printed and corrected nowhere.
7. **Tiers on Greek claims (§8 rule 3; C9).** A grammatical label copied from your part's word-study extract keeps the tier and the source its row gives it; a label of your own is INFERRED; a count or offset is MEASURED with its script named; a reading taken from a file is EXTRACTED.

Your findings concern the Greek evidence, the witnesses, the numbering, the marks and the versional face. A literary-form claim you record only where the Greek contradicts it: the literary-form lens owns form.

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
 "book":"Rev","lane":"{{LANE}}","part":"{{PART}}","model_ordered":"<the model your launch message names>",
 "rows_file":{"path":"<SP-relative path, forward slashes>","sha256":"<the digest you hashed>"},
 "rows_reviewed":["<every row id; no sampling>"],
 "findings":[{"id":"{{LANE}}-{{PART}}-001","row_id":"<decision_id>","field":"<one of the 23 row fields>",
    "kind":"DEFECT | CONCERN","tier":"byte | row | tier | wording",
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

Return at most 25 lines holding: `attempt_id`; `execution_id`; `deliverable` (its path) and `deliverable_sha256`; `sources` (the count of pins whose digest you matched, and any mismatch by path); `rows_reviewed` (the count); `summary` (defects, concerns, by tier); `tool_runs` (tool, args, rc, result); `decision` (what you concluded and on what evidence, in one or two lines); `unresolved_uncertainty`; `e19_selfreport` (state that you ran no listing and no glob); `limit` ("accountable work summary; not chain of thought and not independent proof").
