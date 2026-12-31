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

## RE-CHECK a4: the last pair

This text takes the place of the section "RE-CHECK (boss ruling `rev_merged_close_boss_mb_a1`)" of the a3 task. Everything else of the task and of your brief stands.

This is a re-check of your own grading of this close at attempt a3. It is not a new grading from nothing. Your six a3 files are pinned to you, read-only, at `{{OWN_EARLIER_DIR}}`. You see no file of the other lane, and nothing of any boss ruling beyond this text. Write six new files of the same names in OUT. A verdict you keep, you keep on evidence you hold now. A verdict or an answer you change, you list in `lane_meta.json` under `changed_since_a3`, each with its cause (R184). This pair is the last one. If the book is right, say so; if it is not, say so, and the close tool will refuse. You owe the book neither.

**RD-1. What changed since you wrote.** No row changed: confirm that by the corpus digest. The orchestrator changed derived records and the wording of the completion receipt. You are not told which values changed or what the right values are. Your measures are the one blind confirmation of these changes (OW-40).

- The scholar record was generated again after changes to its generator and its checker. The record you graded at a3 is pinned, read-only, at `{{OLD_SCHOLAR_RECORD}}`.
- `fable_end_review\routed_items.v1.jsonl` gained items. Every record that pins or counts it was generated again: the end-review packet, the atlas dimensions, feed, sidecars and README, the decision index, and the scholar record.
- `close\row_id_crosswalk.v1.json` was generated again.
- The receipt's wording now comes from a carrier for this book, `{{CARRIER_REV}}`, pinned with the close tool lines that read it (`{{CLOSE_TOOL_LINES}}`).
- A new dry report was made after all of that: `{{NEW_DRY_DIR}}`. You are given a lane view of its files. The lane view leaves out every gate about this pair's own files and every entry that carries a lane's verdict, and says how many it left out. Those gates are about form and about the pair; they are not findings and not yours to grade. Grade on this report.

**RD-2. The scholar record (item 20).** Do a to d from the sources, by script, before you open the record you graded at a3.

- a. Run both tools with `--check`.
- b. The revision logs. For every change in `review\landed\fixup_W3_changes.json` and `review\landed\fixup_W5_changes.json`, decide which final entry it belongs to: by the change's own `span` where it has one, otherwise by its log's `id_map` from the change's `row_id`. Count the changes of each final entry. Compare your counts with every line "Recorded changes to this entry in the revision logs: N" of the record, with the lines of section 4 that count each log's changes and passages, and with the total in section 2. Give the sums, and every entry where the record and your count differ.
- c. Landed ids. Find every place where the record says "landed id" or "landed ids". The landed rows are the rows of `{{LANDED_ROWS}}`. For each mention, say which passage the record prints after those words and whether a landed row held exactly that passage; where the mention stands beside an entry's own passage, say whether that landed row is the one the `id_map` ties to the entry. Give the counts: mentions, right, wrong.
- d. Findings and their rulings. The record may say of a finding that no ruling on it stands in the reports the record reads. List every such sentence outside the record's own list of its fixed wording. For each finding of `review\landed\lens_L3_A.json` and `review\landed\lens_L3_B.json`, search the rulings pinned to you for the finding's id, and say whether what the record prints about that finding agrees with what those rulings say of it.
- e. Only then compare the new record with the one you graded, by script. Put every changed line in one of these classes: (1) a per-entry count line; (2) a section 4 count; (3) a passage after "landed id"; (4) what the record says about a ruling on a finding; (5) a line that follows from the routed file (section 6, the per-entry lines that list open questions of section 6, counts of open questions, digests in the tables of inputs); (6) anything else. Report every line of class 6.
- f. In each of your unit ranges of a3 ({{ITEM20_UNITS}}), read in place the lines that e shows changed.

Then grade item 20 on the record as it now stands. If a defect that you or anyone named is cured on your own measure, drop it with its cause. If it is not, keep it.

**RD-3. The completion receipt (NQ-5, NQ-7).** In the lane view of the receipt preview read `ow26_merged_verdict_close` (`shape`, `weakness_statement`, `transcript_audit`), `grader_fallback`, `merged_lane_models`, `full_mesh_disclosure` and `fable_end_review`. Test every sentence of `weakness_statement` and of `grader_fallback` against the carrier's `book_close_lane_models.Rev`, the ledger lines pinned to you and your own LANE-MODEL line. For each sentence say: true, untrue, or cannot be told from the files pinned to you, with its tier. Then answer: does the receipt still disclose that one reader carries three verdicts in each lane, that the transcript audit is owed, and that both lanes' models are one provider's family? Does any sentence record a fallback or a downgrade for this pair? Does the receipt name each lane's model as your brief does?

**RD-4. Numbers again (item 22, NQ-15, NQ-16).**

- Audit every number in `deliverables\README.md` again, by script, against `Rev_atlas_dimensions.v1.jsonl`, and run the atlas tools as the task orders. Record `feed_sha256` from the feed bytes now on disk.
- NQ-16: count the routed file again. Are the ids unique? Is every item open? For each item whose source names a file pinned to you, does the source digest equal your hash? A source that is not pinned to you is UNAVAILABLE, and that is not a finding. J4 holds for a new item as for an old one: it is a question for the campaign-end review, not a hold and not evidence.
- NQ-15: hash `close\reviewed_book_joined.v1.jsonl` and compare with the source digest the crosswalk records. Do all 95 entries still resolve?

**RD-5. Rows not yet read whole at this close.** Read whole these rows, which no lane of this close has read whole: {{READ_ROWS}}. Test each as Verdict 1 orders, by script extract of its span from the witnesses, and give each its own line in `rows_read`: what you tested on that row and what you found on it. Say of each finding whether it is a factual byte error (a quotation that is not in its witness, a wrong verse reference, a wrong count) or a matter of tier or wording.

**RD-6. The close tool's rule on your files.** It is a rule of form. It never tells you what to find.

- In `close_gate_assessment` every entry has `met` `true` or `false`. An entry with `met: false` carries in `type` exactly one of three strings and nothing more:
  - `DEFERRED_OW28_FABLE_END_REVIEW`: the campaign-end architect review that OW-28 deferred;
  - `OWED_TRANSCRIPT_AUDIT`: the stage-1 transcript audit;
  - `DUE_AT_CLOSE_ACT`: allowed only on items 1, 14, 16, 18, 19 and 25, and only where what is missing is what the orchestrator supplies at the close act.
  Each of the first two strings must stand on at least one unmet entry, and never on a met one. Say what is missing in `evidence`, in your own words.
- {{ITEM_FORM}}
- If on your evidence some OTHER item is not met, record it `met: false` with a `type` in your own words. The close tool will then refuse, and that is the correct result. Never bend a finding to fit a string.
- Two things are not entries to grade unmet: the tool's own run condition (it writes only when every gate is met), and the owner's choices `--acf` and `--next-book`.
- In `named_questions.json` use exactly the sixteen keys of the a3 task, each a JSON object with a non-empty string `answer` at its top level, and `evidence`, `tier`, `class`. No other key begins with `NQ`.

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

- `NQ-5`: answer from RD-3. `NQ-6`: answer on the lane view of the new dry report, and say how many gates it left out. `NQ-2`: read the scholar record's passage on licences by line (`{{SCHOLAR_LICENCE_LINES}}`) and quote what it says of each of the three source texts. `NQ-10`: one string that gives your answer for each of the two rows; the detail goes under `rows`.

**RD-7. What a finding does at this stage (OW-40).** The owner's rule, word for word: "After round 2, tier/wording issues go to the end-of-book review. A factual byte error is fixed by me, measured, and confirmed by one blind lane, instead of the 3-lane ruling-fix-recheck cycle." For every residual and every new finding, say which it is: a factual byte error, or a matter of tier or wording. Grade its severity as the task orders, by what a reader of the row or record would be misled about. A matter of tier or wording that misleads no reader about a fact is recorded with its class and goes to the campaign-end review, which is deferred and not dropped; it is not by itself a reason for `not_fit`. A factual byte error that still stands is.

**RD-8. What stays.** Carry forward each residual and each process finding of a3 that still stands, once each, unchanged in substance; drop one only with its reason. The stage-1 transcript audit stays OWED, NOT MET, and the campaign-end review stays DEFERRED: neither may be recorded as met.

## A5 NARROW RE-CHECK (item 21 only; this section governs where it differs from anything above)

**Who graded what in lane B.** Lane B's a4 files were graded on claude-opus-5-5. You run on claude-opus-5-6 and are the first lane of this book on that model; the sentence above that Revelation's lanes ran on two models speaks of the lanes before you. Where this brief says "your a4 run" or "your own a4 file", it means lane B's. An earlier run of this attempt stopped at its model check and graded nothing. The coordinating session ruled on 2026-12-22 (its ruling R209) that lane B may run on claude-opus-5-6 for this re-check, once. If you are not claude-opus-5-6, or cannot tell, stop before any grading (J0's last hard stop).

Since your a4 run one input of item 21 changed, and no other input of it did: `gen_method_v11.py` now reads the routed list as it stood when v11 was written, `Rev/fable_end_review/routed_items.v1.jsonl.pre_ee226dca6da1`, which is kept and must never be moved. `BIBLE_CHUNKING_METHOD.v11.md` is byte-unchanged.

Other pinned files also moved after your a4 run; none of them is an input of item 21. The decision record `Rev/disputes.json` now has 65 entries instead of 62, and in five of the 62 a sentence saying who made a correction was put right (in the outcome, the story, or the lists of what is still open or was sent on); no ruling, decision, position or boundary changed in an entry that both versions hold. The version you read is kept as `Rev/disputes.json.pre_0bc809174290`. Its index, the closer `_close_book.py`, the close parameters, the end-review packet and the error ledger were renewed too. What your a4 files say about these files is about the versions you read then: copy it unchanged, and do not check it again.

1. Re-grade item 21 only. Run, from the M8 folder named in the pins, `gen_method_v11.py --check`, `check_method_record.py` and `check_method_record.py --selftest`, and judge item 21 on their output and on v11's text exactly as item 21 asks. `check_method_record.py` writes its own record beside v11: run it on a copy in your OUT (copy v1 to v11 and the tools there, as your a4 run did) so that you write nothing outside OUT.
2. For every other item, entry, residual, row reading, named question and count, copy your own a4 file in OWN_EARLIER_DIR byte for byte. Do not re-read rows, re-run any other tool, or re-grade anything else; a5 adds no new finding outside item 21.
3. Write the same six files. Each may differ from your a4 file only in: the item 21 entries; a verdict, a close-gate entry or a residual that follows from item 21 alone; the attempt and execution ids; and the statements of the model that point 6 asks for. In lane_meta.json add `a5_changes`: every JSON path you changed or added, with its before and after value and the reason.
4. If anything other than item 21 now reads differently to you, do not change it: name it in unresolved_uncertainty.
5. Budget: this is a narrow pass. Stop when the six files are written; do not read files the steps above do not need.
6. Say which model graded what, in every file, so that nobody can take a copied verdict for yours.
   - `model` in final_check.json and lane_meta.json is `claude-opus-5-6`, the model you run on.
   - At the top level of each of the five JSON files add the key `grades_by_model`, an object with two keys. `claude-opus-5-6` lists the JSON paths in that file that you graded, changed or added in this run (`[]` if there are none besides this key). `claude-opus-5-5` says in one sentence that every other field of the file was graded on claude-opus-5-5 at attempt a4 and is copied unchanged.
   - `shared_reader_statement` in lane_meta.json says that lane B's verdicts have two readers: claude-opus-5-5 for everything graded at a4, and claude-opus-5-6 for item 21 alone and what follows from it.
   - final_message.md begins with one sentence that says the same. The 40-line limit does not count it.
   - Leave every other copied sentence as it is, also where it names claude-opus-5-5: it speaks of a4.
7. Two pinned files still name claude-opus-5-5 for lane B, as they did when a4 ran: the carrier `SP\Rev\close\grader_models_rev.v5.json` and, through it, the close parameters. `SP\Rev\close\grader_models_rev.v6.json` beside it names both models by attempt, and is put in force after your files land. None of these is an input of item 21: do not grade them, and do not record the difference as a residual.
8. Open no file of lane A at any attempt, and no file of the run that stopped.
