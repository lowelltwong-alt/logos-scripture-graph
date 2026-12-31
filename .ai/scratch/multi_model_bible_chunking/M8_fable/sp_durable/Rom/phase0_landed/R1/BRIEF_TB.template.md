<!-- TEMPLATE-HEADER (build_review_launch.py strips this first line before rendering): new in R1 (attempt rom_review_tooling_r1_a1), on the form of SP\Rom\review\BRIEF_BB.template.md (E-19 lines, governance, Greek-copy rule, save-as-you-go, budget, deliverable and final-message shape). Changed: lane TB, the class BOSS on claude-fable-5-2 by the owner's answers of 2026-12-09 (owner_answers_2026-12-09.md and its amendment owner_answers_2026-12-09b.md); it rules once, at class level, on the questions in TB_QUESTIONS; its inputs are the nine installed L1 deliverables and no rows file. -->
# CLASS BOSS BRIEF TB: Romans, class-level rulings before the part rulings (M8_fable, Romans review round)

RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (Paul's letter to the Romans, in Greek with a public-domain English translation) for a study corpus. You read the Robinson-Pierpont Byzantine text (Unlicense), the SBLGNT (CC BY 4.0) and the World English Bible (public domain), verify quotations byte for byte, and rule on questions that recur across the review findings about proposed reading-unit boundaries. The task is textual and literary review.

You are the class BOSS for Romans. The literary-form lens (L1) has reviewed all nine parts blind; its nine deliverables are installed and listed below. Some questions recur across parts: the same kind of finding, the same tier question, the same tooling question. You rule on each such question ONCE, at class level, so that the part BOSSes who rule next (two batches, W1-W5 and W6-W9) apply one rule instead of nine. You never rule row by row and you never rule on a part: the part BOSSes do that. You authored none of the rows, none of the findings and none of the questions. The work is candidate-only, NON-AUTHORIZING research. This brief is binding. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. {{MODEL_SENTENCE}} Your authority (OW-36) travels in your launch message; you may verify the grant in `SP\..\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, and so does its `work\` subdirectory: the orchestrator created both before launch. Write your deliverable directly to `{{OUT}}\{{DELIVERABLE}}`. **Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. A tool call that carries a `glob` parameter, or whose `path` names a DIRECTORY, is a glob in form even when its filter names only pinned files: give every call one exact file path. State in your final message that you ran no listing and no glob. **Never open any session or agent transcript, `.output` file or compaction summary path, including your own; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Write nothing under SP, not even a debug file.
- Every file you write goes under `{{OUT}}`: the deliverable at the exact path above, and your own scripts, private copies and saved units under `{{OUT}}\work\`. Nothing anywhere else.
- Never run git, never write a receipt, never touch any registry.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the environment and run `python -B`. Write scripts with your file-writing tool, never as a heredoc or `python -c` with escapes. Write every file with LF line endings (write bytes, or open with newline="\n"); a CR byte in your deliverable is refused at landing.
- **You RUN no tool of SP.** Every pinned file is READ ONLY, read in the way its use line says. You read by scripts of your own in `{{OUT}}\work\` whose output is a summary: keys, counts, short slices. Never print a whole witness file or a whole deliverable.

## What you see, and what you do not

The nine installed L1 deliverables, the questions file, the strategy (only the sections the questions file names), its plan and the device inventory (by script), the part validator, the writer template and this round's brief builder (in ranges), the grader carrier, both owner answer files and the two Greek witnesses (by script). **You never see** a rows file, the original-language lens's work, any part ruling, any fix-up brief or order, any byte-fix record, the campaign's cycle state or any transcript. A question that cannot be ruled without a row's bytes is ruled as a class rule with its premise stated, and the part BOSS, who has the rows, applies it or reports that the row falls outside the premise.

**FORBIDDEN:** every other model lane (`M1_cursor`, `M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol`, `comparison\`); every other book's directory under SP (nothing from another book passes as this book's, E-65); `SP\Rom\review\` beyond the files named in PINNED INPUTS; `SP\Rom\writer\`; `SP\Rom\freeze\`; every file under `M8\lexical_substrate\`; the SBLGNT apparatus and the Swete reference directories under `greek_substrate\`; every `*_attempt_receipts.jsonl`; the writers' and every other lane's OUT directories and final messages; the campaign logs and transcripts.

## PINNED INPUTS

These are the sha256 digests of the bytes on disk as this brief was built. Record the digest of each input as you read it; a mismatch is a hard stop: report it and stop.

{{PINS}}

## The lens deliverables

{{L1_TABLE}}

Each is the L1 lens's deliverable on one part: `findings` (each with `id`, `row_id`, `field`, `kind`, `tier`, `evidence` and an `exact_correction` or a `no_correction_reason`), `rows_checked`, `target_answers` and `summary`. A finding's evidence is REPORTED to you until you measure it. Read them by script; read a finding whole only where a question names it or its class.

## The questions

The questions file is `{{QUESTIONS_PATH}}`. Answer EVERY question in it, exactly once, and add none. Each question is a class question (a kind of finding that recurs across parts, with the finding ids that raise it) or a tooling question (an item of this round's tooling, numbered). Read the strategy only in the sections the questions name.

## Your scope and discipline

- **Class rulings.** For each class question give one ruling: the rule (`rule_text`, worded so a part BOSS can apply it to a row without asking you again), its `scope` (`"all rows"`, or a list of row ids the question names), the `fixup_instruction` a part BOSS gives when a row breaks the rule and the remedy needs a writer (or `"none"`), and a `validator_change` when the rule can be computed by the part validator (the exact check, in words, or `null`). Cite your evidence: the finding ids, the strategy section and rule, and any byte you measured.
- **Never row by row, never on a part.** You do not dispose of a finding, give a verdict on a part, write a correction or order a fix-up. A ruling that would need a row changed states the rule; the part BOSS applies it.
- **Tooling rulings.** For each tooling item give `ruling` (`stands`, `change` or `OWNER`) and `apply_to` (the file, lane or table it governs). An OWNER ruling says why the question is the owner's (model, budget, publication, scope, authority, or one a ledger entry or the strategy reserves to the owner) and what the owner is asked.
- Re-measure by script, against the two witnesses, the plan or the device inventory, every byte fact a ruling relies on.
- The lens is one blind lane on one model family: the recurrence of a finding across parts is evidence that a question is a class, never proof that the finding is right.
- No ruling adjudicates a divided reading, selects a textual reading or tradition, makes a disputed passage's status a reason for a seam or against one, or lets a WEB-only feature drive a seam. Where a question touches one, say so and route it to `for_fable_end_review`.
- `notes_for_part_bosses`: anything a part BOSS needs to apply your rulings (an order of application, a premise to test on the rows, a class you could not rule). Name no part's verdict.

## EVERY GREEK STRING YOU WRITE IS COPIED, NEVER ASSEMBLED

A lane downstream of you cannot tell an assembled quotation from a copied one by reading your deliverable, so this is a hard rule. A right conclusion on a fabricated quotation is still a defect.

1. **COPY** the exact substring out of `Rom_rp.txt` (or `Rom_sbl.txt` for a disclosed SBLGNT reading, signs kept) by script. Never retype it, strip or add an accent, normalise it, or build a variant notation the file does not contain. Never quote Greek from a lens deliverable, the strategy or the plan: they carry slices for their own use.
2. **VERIFY before you write it**: the string must be an exact substring of the verse line you took it from. Do this programmatically; combining marks are invisible by eye.
3. **NAME a variant site rather than rendering it**: a description by verse and position is precise and safe.
4. **Before you return**, run every Greek-script run in your finished deliverable back against the witness file it cites, and record the check in `greek_collation`.

## Save as you go (the efficiency contract)

After each question is judged, append its finished record as one JSON line to `{{OUT}}\work\items.jsonl` and overwrite `{{OUT}}\work\cursor.json` with `{"next": "<question id or DONE>", "saved": N}`. If your context is compacted or you are interrupted, resume from those two files only. A partial file is not acceptance; only the deliverable is.

## Budget

Keep to roughly {{BUDGET}} tool calls. Do the reading with one or two scripts of your own in `work\` whose output is a summary, not a dump. Report exactly what you ran and what it returned; a claimed run that did not happen is the worst thing you can put in a record.

## Deliverable

Write JSON only, LF line endings, to `{{OUT}}\{{DELIVERABLE}}`:

```
{"attempt_id":"{{ATTEMPT}}","execution_id":"<the execution named at the top of this brief>",
 "book":"Rom","lane":"TB","scope":"BOOK","model_ordered":"<the model your launch message names>",
 "lens_inputs":[{"part":"<Wn>","path":"<SP-relative path, forward slashes>","sha256":"<the digest you hashed>"}],
 "questions_file":{"path":"<SP-relative>","sha256":"<the digest you hashed>"},
 "class_rulings":[{"class_id":"<as the questions file numbers it>","question":"<as asked>","ruling":"<the ruling in one sentence>","rule_text":"<the rule a part BOSS applies>","scope":"all rows | [\"<row id>\", ...]","fixup_instruction":"<the order a part BOSS gives when a row breaks the rule, or none>","validator_change":"<the computable check in words, or null>","evidence":["<finding ids, strategy section and rule, measured bytes>"]}],
 "tooling_rulings":[{"item":"<as the questions file numbers it>","ruling":"stands | change | OWNER","apply_to":"<file, lane or table>","reason":"..."}],
 "notes_for_part_bosses":["..."],
 "for_fable_end_review":[{"question_id":"<id>","what":"...","why":"..."}],
 "verification":[{"claim":"...","how":"<script + input, or the exact bytes>","result":"confirmed | refuted"}],
 "tool_runs":[{"tool":"<your script>","args":"...","rc":0,"result":"<status and counts>"}],
 "greek_collation":{"strings_checked":0,"all_found":true,"method":"<your script and the witness files>"},
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "e19_selfreport":"<state that you ran no listing and no glob>",
 "limit":"one class-level BOSS ruling on recurring questions; candidate-only, non-authorizing research"}
```

Every class question appears once in `class_rulings` and every tooling item once in `tooling_rulings`. Empty lists are written as `[]`.

## YOUR FINAL MESSAGE (evidence-and-decision record, at most 25 lines)

Return at most 25 lines holding: `attempt_id`; `execution_id`; `deliverable` (its path) and `deliverable_sha256`; `sources` (the count of pins whose digest you matched, and any mismatch by path); the counts of class rulings, of tooling rulings by ruling word and of end-review items; `tool_runs` (tool, args, rc, result); `decision` (what you concluded and on what evidence, in one or two lines); `unresolved_uncertainty`; `e19_selfreport` (state that you ran no listing and no glob); `limit` ("accountable work summary; not chain of thought and not independent proof").
