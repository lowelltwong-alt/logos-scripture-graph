<!-- TEMPLATE-HEADER (build_review_launch.py strips this first line before rendering): ported 2026-12-09 by lane rom_review_tooling_r0_a1 from SP\Rev\review\BRIEF_L1.template.md. Changed: Romans witnesses, strategy sections (§3, §5 part rows, §6, §8, §10, §11) and conventions C1-C10; neighbour rows on every outer edge; no other book's lane or seam; Romans §2 device-onset rule and §6 granularity drive the steps. R2 (attempt rom_review_tooling_r2_a1, under the owner's third answer of 2026-12-09, owner_answers_2026-12-09c.md, which puts lens L2 on claude-fable-5-2): the §11 staffing note names each lens's model and the answers that put the BOSS and lens L2 on claude-fable-5-2; the binding-sections heading says the owner's answers. -->
# LENS BRIEF {{LANE}}, literary form: Romans part {{PART}} (M8_fable, Romans review round)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (Paul's letter to the Romans, in Greek with a public-domain English translation) for a study corpus. You read the Robinson-Pierpont Byzantine text (Unlicense), the SBLGNT (CC BY 4.0) and the World English Bible (public domain), verify quotations byte for byte, and review proposed reading-unit boundaries. The task is textual and literary review.

You are lane {{LANE}} on part {{PART}}, one blind lens of the Romans review round. The work is candidate-only, NON-AUTHORIZING research. This brief is binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. {{MODEL_SENTENCE}} Your authority (OW-36) travels in your launch message; you may verify the grant in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434.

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

## BLINDNESS: this is the point of the whole round

You see the rows at their digest, the strategy, its plan, TOOLKIT.md, the witness, mark and inventory files, the tools, the writer template's row contract and, on each outer edge of this part that borders another part, the one neighbour row carried below. **You never see** any other review lane's work on any part, any BOSS ruling, any fix-up brief or order, any byte-fix record, the campaign's cycle state or any transcript. Another blind lane reviews these same rows under another lens, and the value of the round is that neither of you saw the other.

**FORBIDDEN:** every other model lane (`M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol`, `comparison\`); every other book's directory under SP (nothing from another book passes as this book's, E-65); `SP\Rom\review\` beyond the files named in PINNED INPUTS; `SP\Rom\freeze\`; every file under `M8\lexical_substrate\` that PINNED INPUTS does not name; the SBLGNT apparatus and the Swete reference directories under `greek_substrate\`; every `*_attempt_receipts.jsonl`; the writers' and every other lane's OUT directories and final messages; the campaign logs and transcripts.

## PINNED INPUTS

These are the sha256 digests of the bytes on disk as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

{{PINS}}

## The rows, your part and its edges

The rows are `{{ROWS_PATH}}` at `{{ROWS_SHA}}`: {{ROWS_N}} rows of part {{PART}}, `{{ROW_IDS}}`. **Review every row. There is no sampling.** Copy the file into `work\` and read it by script; run every tool on the copy. The rows' 23 fields are those of the writer template's OUTPUT section; the `span` field is `Rom.C.V-Rom.C.V` on the WEB face.

{{PART_FACTS}}

{{SEAM_CONTEXT}}

## Questions you are given, and must answer

These are the strategy plan's scrutiny targets that name this part, each with its own disposition, copied by script. Give one `target_answers` entry for each: does each row the target touches follow the disposition, and on what evidence? They are asked, not ruled: no reading or tradition is selected by a question.

{{TARGETS}}

## THE STRATEGY'S BINDING SECTIONS (copied by script from the pinned strategy; where this brief's own words and these differ, these win, and the difference is a finding against this brief, with one exception: the model of every lane follows the owner's answers of 2026-12-09, which post-date the strategy)

### §3: the two attribution lines

{{STRAT3}}

### §5: the seam grades, and the rows of this part's parents and of the parent after them

{{STRAT5}}

### §6, whole

{{STRAT6}}

### §8, whole

{{STRAT8}}

Note on §8 rule 2, outside the copy: in the rows the `span` field is written `Rom.C.V-Rom.C.V`, the schema form the writer template sets and the part validator enforces; rule 2's `C:V-C:V` names the same WEB-face span in prose. The field's notation is therefore not a finding.

### §10, whole

{{STRAT10}}

### §11, whole

{{STRAT11}}

Note on §11, outside the copy: this round staffs the floor of two blind lanes on every part, a literary-form lens (L1) on claude-opus-5-5 and an original-language lens (L2) on claude-fable-5-2. §11's conditional third lane is not staffed: a third claude-opus-5-5 lane would be one correlated voice, so by §11's own condition the count falls to the floor of two, and the original-language order is L2's. §11's last sentence (every role on claude-opus-5-5) predates the owner's answers of 2026-12-09, which put the BOSS and lens L2 on claude-fable-5-2; neither difference is a finding against this brief.

## Your lens: literary form (devices, argument moves and scenes first)

Read in this order: the strategy sections copied above (§8, then the §10 conventions C1, C2, C3, C4, C6, C7 and C10), §2 of the strategy itself (the device matrix, its rulings on interaction and the device-onset decision), TOOLKIT.md's DEVICE SPINE, then your rows in book order. For every row:

1. **The seam from both sides (OW-3).** What closes the unit before and what opens this one: a device onset at the head of its verse with a closure on the near side (C1; the device-onset decision of §2: the device alone never decides), a question kept with its answer (C2; §2 ruling 1: a question never closes a row), an inferential transition tested first as a conclusion of the row before, a change of addressee, voice or subject. Report what each side says; an onset-only argument is incomplete.
2. **Devices.** Every device the row names, against `rom_device_inventory.json` and the RP bytes, by script: a named device that is not there, or is there and misdescribed, is a finding; so is a device in the row's verses that bears on its seam and goes unweighed. Texture signals (OU_MONON_DE, the verse-final 'our Lord' phrase, TRAVEL, ME_GENOITO) open nothing (§2).
3. **Voice extent (§8 rule 4; C3).** The interlocutor's, the objector's and the 'I''s words, and a quotation's or catena's end, are decided without WEB quotation marks or paragraphing; where the extent is contested the row states the rival extents and decides nothing it cannot measure.
4. **Citations and catenae (§2 ruling 2; §6; C4).** A citation stays in the row of the argument it serves; a catena is never split from its introducing formula verse; no seam falls strictly inside a catena of C4 unless a row names the resumption of the argument's voice.
5. **Parents, typing, granularity and confidence (§5, §6; §8 rule 1; C10).** No row straddles a parent seam; `unit_type` from §6's closed list; granularity against §6's named over- and under-split risks; a row on a C-graded parent seam not above medium; a confidence stronger than its stated evidence is a finding.
6. **Disputed passages and reception (§8 rules 6 and 7; C6, C7).** The doxology rows (14:24-26) carry their disclosure and stay inside P32; nothing names 16:25; each divided reading is reported neutrally, attributed to its tradition, and moves no seam.
7. **Quotations, tiers and unquoted runs (§8 rules 5, 8 and 9; C5, C8, C9).** Every WEB quotation verbatim, sliced by script, with its attribution line; every tier word in the one annotation form and against what the row's own evidence can bear; no run of four or more consecutive witness words unquoted.

Your findings concern form, argument moves, devices, voice extent, citations, typing, confidence, register, quotation and tiers. A Greek byte claim you record only where a form claim depends on it: the original-language lens owns the Greek.

## EVERY GREEK STRING YOU WRITE IS COPIED, NEVER ASSEMBLED

A lane downstream of you cannot tell an assembled quotation from a copied one by reading your deliverable, so this is a hard rule. A right conclusion on a fabricated quotation is still a defect.

1. **COPY** the exact substring out of `Rom_rp.txt` (or `Rom_sbl.txt` for a disclosed SBLGNT reading, signs kept) by script. Never retype it, strip or add an accent, normalise it, or build a variant notation the file does not contain. Never quote Greek from TOOLKIT.md, the strategy or a lexical output: they carry slices for their own use.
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
 "book":"Rom","lane":"{{LANE}}","part":"{{PART}}","model_ordered":"<the model your launch message names>",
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
- `tier`: `byte`, a quotation, ref, mark, count or offset that the witness or mark bytes contradict, MEASURED by your script; `row`, a seam, span, parent, unit_type, confidence, voice-extent or disclosure claim that the row's own evidence and the binding strategy do not support; `tier`, a tier word (§8 rule 8) stronger than, or other than, its evidence; `wording`, register, hygiene or phrasing that changes no fact.
- `evidence`: at least one entry, each byte-cited (the witness file, the `Rom.C.V` ref and the exact bytes, or your script with its input and output).
- `exact_correction`: `{field, old, new}`, where `old` occurs exactly once in the row's current value of `field` (a string field) or equals the whole current JSON value (any other field), and `new` replaces it; the smallest change that installs the fact. Where the remedy splits or merges rows, moves a span, or needs prose you cannot ground in the bytes, set `exact_correction` to `null` and say why in `no_correction_reason` (present exactly when the correction is null).
- One `rows_checked` entry per row, with one `checks` entry per numbered step of your lens, each naming the verse and the fact found; a check that says only "ok" or "consistent" counts as missing. `summary` equals the counts recomputed over `findings`. `target_answers` carries one entry per target listed above (`[]` when none).
- The validator and the suite prove form, never judgment: a suite flag is a question, never a verdict, and a row with no flag has not been found clean.

**A finding names the FACT and the VERSE.** Do not soften a defect to make the part look clean, and do not manufacture one to look thorough.

## YOUR FINAL MESSAGE (evidence-and-decision record, at most 25 lines)

Return at most 25 lines holding: `attempt_id`; `execution_id`; `deliverable` (its path) and `deliverable_sha256`; `sources` (the count of pins whose digest you matched, and any mismatch by path); `rows_reviewed` (the count); `summary` (defects, concerns, by tier); `tool_runs` (tool, args, rc, result); `decision` (what you concluded and on what evidence, in one or two lines); `unresolved_uncertainty`; `e19_selfreport` (state that you ran no listing and no glob); `limit` ("accountable work summary; not chain of thought and not independent proof").
