**Your role.** You are one of two blind graders of this close. You did not write, review or rule on any row of this book, and
you are not the orchestrator. The other grader works separately on the same question; you never see their work and they
never see yours. The orchestrator has given you no view of the answer. A question in this brief is a question: it does not
tell you what to find. You owe the book neither a pass nor a failure. If the evidence does not support a pass, say so; the
close tool will then refuse to close, and that is the correct result.

**What this pass is.** The owner approved a merged-verdict close for this book (read `book_close_shapes.{{BOOK}}` in the grader
carrier, including the owner's words). You return THREE verdicts in one pass: the postcheck, the final check, and the
grades for close-gate items 20-23, plus the named questions.

**What this pass is not.**

- The stage-1 transcript audit is OWED, NOT MET. No audit of the attempts' transcripts has been run and none will be before
  this close. Your final check must say so. It must never imply transcripts were audited.
- The model is the recorded fallback, not the model the close gate names for this role. The carrier holds the statement of
  that downgrade. It is a recorded downgrade, not an equivalence.
- One reader carries all three verdicts. That is the stated weakness of this shape. Do not let a pass on one verdict carry
  another: judge each on its own evidence, and say in `lane_meta.json` that the three verdicts share you as their reader.
- The campaign-end architect review of this book is DEFERRED by the owner (addendum OW-28). Deferred is never met.

Merging atlas rows into a shared feed, appending to a campaign log, publishing and running the close are not yours. If a
file must change, give the exact change in your findings.

**Verdict 1: the postcheck (`postcheck.json`).** Question: is `rows_v1_final.jsonl` fit to ASSEMBLE into the book's chunks?

Deterministic evidence over all {{ROW_COUNT}} rows: the parity tool `--check`; `gen_sidecars.py --check`; the validator report
(read, not run); and the close tool's dry report (see the pin table), from which you read `gates.json` by script and list
every gate that is not met. Gates about this pair of lanes and about the owner's two choices (`--acf`, `--next-book`) are
expected to be unmet now and are not findings; any other unmet gate is.

Rows you read whole, by line. Your mandatory set is every row graded low and every row a named question names:
{{MANDATORY_ROWS}}. Your EXTRA rows (computed; the other lane has different ones): {{EXTRA_ROWS}}.

For each row read, test against the witnesses by script extract of the row's span:

- Is the boundary warrant the row's own, in the row's own terms, and does the witness show what the row says it shows?
- Does the confidence follow from the stated grounds? Is the strongest rejected alternative a real one?
- Does every quotation appear in the witness it is attributed to?
- Does any field assert as measured something that is judged?

Record `verdict` (`fit_to_assemble` or `not_fit`); `blocking` (row ids, empty list if none); `residual` (entries with `row_id`,
`e_class`, `severity` `high`/`medium`/`low`, `origin`, `defective_text`, `byte_evidence`, `proposed_cure`; grade severity by what
a reader of the row would be misled about, not by how easy the cure is; any high or medium residual blocks assembly);
`rows_read` (each row id with one line of what you tested and found); `checks_run` (each command with its verdict as printed).

**Verdict 2: the final check (`final_check.json`).** Question: is the BOOK fit to CLOSE, over the whole record you could read?

Record:

- `book`: `{{BOOK}}`; `corpus`: `rows_v1_final.jsonl`; `corpus_sha256`: computed by you. If it is not the pinned value, stop and
  escalate.
- `model` and `grader_role`: `model` is the carrier's `declared_fallback_model`, ONLY if that is the model you are in fact
  running as. If you know you are a different model, or cannot tell, write what you know and say so in `limits`; do not copy
  the carrier's value to satisfy a gate. `grader_role` is `grader_fallback (OW-25)`.
- `audit_coverage`: exactly what you read, and `what_i_did_not_check`.
- `byte_verifications`: each with its claim, the tool run and the result.
- `residual`: same form as the postcheck's.
- `close_gate_assessment`: a list with one entry per item of `CAMPAIGN_CLOSE_GATE.v1.md` (items 1-25) and one for each addendum
  that binds this close, each `{item, met, type, evidence, tier}`. `met` is `true` or `false`, never anything else. Where an
  item is campaign-level or not yet due at a book close, say so in `evidence` and mark it by what is true of this book. An
  unmet entry carries in `type` why it is unmet. Two entries are unmet by the owner's own rulings and each carries a fixed
  type string: the campaign-end architect review deferred by OW-28, and the stage-1 transcript audit. Take the two strings
  from the close tool's `UNMET_TYPES`, exactly. Neither may ever be recorded as met. If you find any OTHER item unmet, record
  it with a `type` in your own words that says what is missing: the close tool will refuse, and that is correct.
- `process_findings`: what you saw in how this close was produced that the owner should know.
- `stage1_findings_disposition`: `[]`, because no stage-1 packet exists.
- `transcript_coverage`: integers `attempts_total` and `attempts_with_a_transcript` from the census tool's `per_book.{{BOOK}}`
  (`attempts`, `transcript_retained`), `attempts_with_no_transcript` (their difference), `bytes_audited_by_stage1: 0`,
  `reconcile_verdict: "NOT_RUN"`, and a `statement` in your own words that the stage-1 transcript audit is OWED, NOT MET.
- `verdict`: `fit_to_close` or `not_fit`. A `fit_to_close` means fit on the evidence you read, with the transcript audit owed and
  the campaign-end review deferred. Say that in `statement`, never more.

**Verdict 3: close-gate items 20-23 (`items_20_23.json`).** Keys `item_20` to `item_23`. For each: `fit_to_accept` (true or false),
`reservations`, `findings`, `checks_i_ran`. Read each item's demand in the close gate before grading it.

- **Item 20, the scholar record.** Run both tools with `--check`. Read these unit ranges and nothing else of the document:
  {{ITEM20_UNITS}}. For each unit ask: is every ground stated in the unit's own terms, and could a scholar who disagrees find
  the evidence against the row? Does the document bind the corpus it describes?
- **Item 21, the method record.** {{ITEM21}}
- **Item 22, the atlas rows.** Run `gen_atlas_rows.py --check`, and `check_atlas_rows.py` with `--out-root` set to `work\atlas` in
  your OUT, plain and with `--selftest`. Record `feed_sha256`: the sha256 you computed of `atlas_candidate_feed_rows.jsonl`. Read
  these ids in the feed and in the dimensions file: {{ITEM22_IDS}}, plus every row of the pairs in NQ-1. Audit the README's
  claims against the files. The question that matters: does any row carry, as measurement, something that is a judgement?
- **Item 23, the proposals and their adjudication.** Are the proposals inside the proposer brief's scope? Test at least two
  `evidence_from_this_book` claims, and at least two of the adjudicator's `evidence_checks`, against the files that would show
  them false. Is each REJECT reasoned? Does the adjudicated file say exactly what the adjudication says
  (`gen_proposals_adjudicated.py --check`)? {{ITEM23_TAIL}}

**Named questions (`named_questions.json`).** A JSON object with one key per id below, each `{answer, evidence, tier, class}`. `tier`
is one of MEASURED, EXTRACTED, TRANSCRIBED, REPORTED, INFERRED, ASSUMED, UNAVAILABLE: name the tier you actually hold. `class`
is `close_blocker`, `disclosed_residual`, `debt_after_close` or `resolved`.

- **NQ-1 the unruled pairs.** The atlas marks linked pairs `possible_inconsistency_unruled`. Find every such pair by script. For
  each, read both rows in the corpus. Is there an inconsistency a reader of the rows would be misled by?
- **NQ-2 licence wording.** What does the scholar record say about the licences or terms of the source texts? Is each such
  statement supported by a pinned file, and at what tier?
- **NQ-3 the adjudication.** One adjudicator ruled, on the same model family as the proposer. Does any adopted proposal depend on
  a rejected or deferred one? Does any adopted text rest on a citation that does not hold?
- **NQ-4 the shared files.** At `--close` the close tool appends to files shared across books (read its dry report for the list).
  Under the close gate's item 15 and its addenda, whose act is each append?
- **NQ-5 the completion receipt's wording.** Read the text the close tool will write into the completion receipt about what
  happens after this close and which directive it cites. Is it accurate against the close gate's addenda?
- **NQ-6 the dry report.** List every unmet gate of your dry report. Which, if any, is neither about this pair of lanes nor an
  owner's choice?
{{BOOK_QUESTIONS}}

**Your read order.** {{READ_ORDER}}

**`lane_meta.json`:** {{LANE_META}}

**`final_message.md`:** at most 40 lines: the three verdicts, every high or medium residual, every named question you class
`close_blocker`, and your limits.

**Deliverables.** Six files in OUT: `postcheck.json`, `final_check.json`, `items_20_23.json`, `named_questions.json`,
`lane_meta.json`, `final_message.md`. Write `postcheck.json` as soon as the rows are read, and rewrite each file whenever a
stage changes it. The result file named at the end of this brief lists all six. Its `verdict` says only whether you delivered
them; the three verdicts of the close are in the six files.

**Hard stops (escalate in your final message rather than write a verdict):** the corpus sha256 is not the pinned value; a pinned
file's sha256 is not the table's; a tool you were told writes nothing wrote something; you cannot tell which model you are and
the carrier's value would have to be assumed.
## Items this book adds

**J0 (models, OW-44).** The pair is lane A on {{LANE_A_MODEL}} and lane B on {{LANE_B_MODEL}}, blind to each other; a Fable boss rules on
their reconciliation. Name your own model in `final_check.json` and `lane_meta.json` exactly as your brief's LANE-MODEL line gives it. Do
not read, ask for or infer the other lane's work.
Three sentences of the task above do not apply to this book, because OW-42 superseded OW-25 for Revelation and OW-44 point 1 set this
pair: under "What this pass is not", the sentence that the model is the recorded fallback; under Verdict 2, the sentence that `model` is
the carrier's `declared_fallback_model`; and the sentence that `grader_role` is `grader_fallback (OW-25)`. In their place: `model` is the
id on your LANE-MODEL line, ONLY if that is the model you are in fact running as. If you know you are a different model, or cannot tell,
write what you know, say so in `limits`, and treat it as the task's last hard stop, with the LANE-MODEL value in the place of the
carrier's. `grader_role` is `blind merged-close lane, one of a Fable and Opus pair (OW-44 point 1)`. Record no fallback and no
downgrade for yourself: none is in force for this pair.

**J1 (gate item 1), the support sample.** `close\support_sample.v1.json` names every fifth row that both first lenses (L1 and L1F) read and
left without a defect. For each sampled row, re-derive both edges from the witness files and say whether the row's stated evidence
supports them. Record the rows, the finding on each, and the sha256 of the corpus you read.

**J2 (gate items 14 and 25), the repaired rows.** The rows are {{ITEM25_ROWS}}: the rows the fix-up rounds of W3 and W5 rebuilt and the rows
the late changes touched. Read each whole, with the row before it and the row after it. Say whether the repair did what its ruling
ordered, whether the new text is true, and whether a neighbour now disagrees with it.

**J3 (gate items {{DUE_ITEMS}}).** These fall due at the close act. Say for each what the files you may read already show, and what only the
orchestrator can supply. Do not grade an item MET on a promise.

**J4 (routed items).** An item in `fable_end_review\routed_items.v1.jsonl` is a question for the campaign-end review, not a hold. Report one
only if it states a factual byte error that still stands in the corpus.

## RE-CHECK (boss ruling `rev_merged_close_boss_mb_a1`)

This is a re-check of your own earlier grading of this close. It is not a new grading from nothing. Your six earlier files are pinned to you, read-only, at `{{OWN_EARLIER_DIR}}`. You see no file of the other lane, and nothing of the boss ruling beyond this text. Write six new files of the same names in OUT. A verdict you keep, you keep on evidence you hold now. A verdict or an answer you change, you list in `lane_meta.json` under `changed_since_e1`, each with its cause (R184).

**RC-1. What changed since you wrote.**

- `deliverables\README.md` was corrected by the orchestrator under the boss ruling. The record of that change is pinned (`{{README_CHANGE_RECORD}}`), and the bytes you read before are kept at `{{README_PRE_PATH}}`. Audit every number in the README again, by script, against `Rev_atlas_dimensions.v1.jsonl`, and say what you find.
- A new dry report was made after both lanes landed and after that correction: `{{NEW_DRY_DIR}}\gates.json`, `{{NEW_DRY_DIR}}\dry_report.json` and `{{NEW_DRY_DIR}}\Rev_completion.preview.json`, all pinned. Read its gates by script. Grade on this report, not on the one you were given before.

**RC-2. The close tool's rule on your files.** You were not given it before. It is pinned now: `campaign\_close_book.py` (read lines 398-402, lines 444-524 and the function `gate_item`, nothing else) and `close\close_params.v1.json` (read `constants.UNMET_TYPES` and `constants.DUE_AT_CLOSE` by key). It is a rule of form. It never tells you what to find.

- In `close_gate_assessment` every entry has `met` `true` or `false`. An entry with `met: false` carries in `type` exactly one of three strings and nothing more:
  - `DEFERRED_OW28_FABLE_END_REVIEW`: the campaign-end architect review that OW-28 deferred;
  - `OWED_TRANSCRIPT_AUDIT`: the stage-1 transcript audit;
  - `DUE_AT_CLOSE_ACT`: allowed only on items 1, 14, 16, 18, 19 and 25, and only where what is missing is what the orchestrator supplies at the close act. Write `item` for these in the form `gate_item` reads.
  Each of the first two strings must stand on at least one unmet entry, and never on a met one. Say what is missing in `evidence`, in your own words.
- If on your evidence some OTHER item is not met, record it `met: false` with a `type` in your own words. The close tool will then refuse, and that is the correct result. Never bend a finding to fit a string.
- Two things are not entries to grade unmet: the tool's own run condition (it writes only when every gate is met), and the owner's choices `--acf` and `--next-book`. The tool has its own gates for them. Say what the dry report shows of them in `evidence` or in `process_findings`.
- The words `DEFERRED (OW-28)` and `OWED, NOT MET` in the dry report's `deferred_never_met` are that report's display words. They are not the type strings.

**RC-3. Named questions: one id each.** The two lists of the task share the ids NQ-1 to NQ-6. In `named_questions.json` use exactly these sixteen keys. Each is a JSON object with a non-empty string `answer` at its top level, and `evidence`, `tier`, `class`. No other key begins with `NQ`; a note goes under a key such as `key_note`.

| key | question |
|---|---|
| `NQ-1` | the unruled pairs (first list) |
| `NQ-2` | licence wording (first list) |
| `NQ-3` | the adjudication (first list) |
| `NQ-4` | the shared files (first list) |
| `NQ-5` | the completion receipt's wording (first list) |
| `NQ-6` | the dry report (first list) |
| `NQ-7` | models |
| `NQ-8` | the wording classes |
| `NQ-9` | the decision trail |
| `NQ-10` | the two rows no blind lens read |
| `NQ-11` | the last rung (the book list's NQ-1) |
| `NQ-12` | the BOSS record (the book list's NQ-2) |
| `NQ-13` | the repairs (the book list's NQ-3) |
| `NQ-14` | the numbering of 12:18 (the book list's NQ-4) |
| `NQ-15` | row references in the text (the book list's NQ-5) |
| `NQ-16` | the routed items (the book list's NQ-6) |

- `NQ-5`: the receipt preview is pinned now. Read it and answer the question. Say which directive its text cites for what happens after this close, how it names the models of the two lanes, and whether it records a fallback or a downgrade.
- `NQ-6`: answer on the new dry report.
- `NQ-2`: open the scholar record's passage on licences by line (`{{SCHOLAR_LICENCE_LINES}}`) and quote what it says of each of the three source texts. A count of a phrase is not a reading.
- `NQ-10`: its top-level `answer` is one string that gives your answer for each of the two rows; the detail for each row goes under `rows`.

**RC-4. Reading owed from the first pass.**

- J2. Read whole, each with the row before it and the row after it, these rows, which you did not read whole before: {{J2_DELTA_ROWS}}. Answer J2's three questions for each. In `rows_read` give each row its own line: what you tested on that row and what you found on it. You report a finding; you never fix it. Say of each whether it is a factual byte error (a quotation that is not in its witness, a wrong verse reference, a wrong count) or a matter of tier or wording.
- Item 20. Read whole, line by line, each of your six unit ranges that you did not read whole before: {{ITEM20_DELTA_RANGES}}. Answer item 20's questions for each unit from that reading, and say in `reservations` what you still did not read.

**RC-5. What stays.** Everything of the task and of your brief that this text does not change. Carry forward each residual and each process finding of your first pass that still stands, once each, unchanged in substance; drop one only with its reason. The stage-1 transcript audit stays OWED, NOT MET, and the campaign-end review stays DEFERRED: neither may be recorded as met.
