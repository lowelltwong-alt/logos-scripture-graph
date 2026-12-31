# REVELATION CLOSE - LANE MB2: THE SECOND BOSS RULING, ON THE RE-CHECK PAIR (Fable BOSS, OW-42, OW-44)

Attempt `rev_merged_close_boss_mb2_a1`. Your first ruling (`rev_merged_close_boss_mb_a1`, pinned) ordered the pair
issued again as a re-check. The orchestrator corrected the README and issued the pair as attempt a3. a2 was built but
never launched: it would have told the lanes which README numbers changed, and the coordinator made the re-check's README
audit OW-40's one blind confirmation on condition that they were not told. Both a3 lanes have finished:
MERGED_A3 on Fable (claude-fable-5-2) and MERGED_B3 on Opus (claude-opus-5-5). Each worked blind, under the shared task
with your re-check text. Their six files each are pinned as filed under `Rev\review\landed_a3\MERGED_A3\` and
`...\MERGED_B3\`, with their result files and briefs. The close tool has not landed them yet: its landing tool writes
fixed names and refuses a reissue, and the coordinator will install a suffix-aware one.

**The two lanes differ.**
- MERGED_A3: final check `fit_to_close`; items 20 to 23 fit with reservations.
- MERGED_B3: final check `not_fit` on two medium residuals; item 20 not fit.
  1. The completion receipt preview's `grader_fallback` block and its OW-26 `weakness_statement` say both lanes ran on
     "the one fallback model family (OW-25)". Lane A3 raised the same point as a medium process finding.
  2. The scholar record's per-entry revision counts and its "landed id" labels are wrong.
Step 4 of your first ruling brings you back when the lanes differ. Under OW-44 rule 2 you rule; the orchestrator applies
and byte-verifies.

**What the orchestrator measured before this launch (pinned: `close\mb2_evidence\`).** It did not rule on it.
- B3's scholar-record claim is confirmed in substance. Every change in the two revision logs is keyed by its row's
  LANDED id. The generator places changes through the new id space. So 16 entries print wrong counts (57 placed,
  against 63 changes), and every "landed id" label in the pattern measured (56 occurrences, 11 distinct pairs) names the
  passage that id string has now, not the landed row's passage. The scripts and the full table are pinned.
- The receipt wording comes from the shared carrier (`campaign\grader_models.v4.json`):
  - the `weakness_statement` from `book_close_shapes.Rev`, gated against its recorded digest;
  - the `grader_fallback` block from the carrier's global `declared_fallback_model`, `ow13_grader_model` and
    `downgrade_statement`, gated against `CARRIER_FACTS` (close tool, lines 845-856 and 905-912).
  The close tool has no book-level override. The coordinator will install a Revelation-only carrier, chosen through
  Revelation's own close parameters, with a close-tool patch that leaves every other book's output byte-identical.
  **You give the exact texts.**

## The coordinator's terms for this ruling (by message, 2026-12-22)

- Settle EVERY known item in this one ruling: each finding of A3 and of B3, each point where they differ, the two
  residuals above, and each process finding either lane raised. That includes A3's points on the crosswalk's source
  digest, the decision index line for W5-004, the scholar record's line 19837, and the README's line 5. Leave nothing to
  a later ruling.
- Then say exactly what the next pair, a4, must grade. **a4 is the last pair on the coordinator's authority.**
  - Anything a4 raises that is a matter of tier or wording goes to the end review under OW-40. Only a factual byte error
    is fixed.
  - If a4 still cannot meet the close tool's gates, the book goes to Lowell, not to an a5.
  - Write a4's task so that a fair, careful lane can meet the gates if the book is right, and cannot if it is not.

## Rules already in force: apply them, do not re-rule them

- **OW-40** (ledger line 3776, the option text the owner selected, quoted word for word): "After round 2, tier/wording
  issues go to the end-of-book review. A factual byte error is fixed by me, measured, and confirmed by one blind lane,
  instead of the 3-lane ruling-fix-recheck cycle. Applies to John's current one-word fix too." The "me" is the
  orchestrator. The a4 pair is the one blind confirmation of every byte fix made before it.
- **OW-28**: the campaign-end Fable review is deferred, not dropped. A finding already held by a routed item is not new;
  name the item.
- **R184**: every change to a row or a derived record names its cause.
- Landed files are write-once, and no gate of the close tool may be weakened.

## Your method: adjudication by evidence

1. List every finding of A3 and B3, and every point where they differ: a verdict, an item 20 to 23 answer, a named
   question, a postcheck or final-check result. List also what one lane found and the other did not. Rule each UPHELD or
   DISMISSED, with your reason. Where the evidence does not settle it, measure it yourself with a short script over the
   pinned files, and say that you did. Never rule by majority or by which lane sounds surer.
2. For each UPHELD finding, give its route:
   - `BYTE_FIX`: a row's bytes (decision id, field, exact find, exact replace, witness);
   - `DERIVED_FIX`: a derived record or its generator, with the exact change to the generator's rule and what the
     regenerated record must then show (counts, labels), measured;
   - `CARRIER_TEXT`: the receipt wording, with the exact text;
   - `END_REVIEW`: a tier or wording question (`what`, `verses`, `why`), or the existing routed item that holds it;
   - `GATE`: a close-gate item whose verdict you rule.
3. For the receipt, give the exact replacement for Revelation of:
   - (a) the OW-26 `weakness_statement`;
   - (b) the `grader_fallback` block (`model`, `replaces`, `statement`), or the exact statement that no fallback is in
     force for this book and why.
   Each sentence must be true of this book's record: name the models and the directives that set them. Do not weaken
   what the statement must disclose (the merged-verdict shape, the owed transcript audit, one provider's family).
4. Give your verdict for items 20 to 23 and each named question where the lanes differ; where they agree, one line.
5. Judge the two lanes. Did each do what its brief asked, and read what it says it read? Is anything material checked by
   neither? A gap you find is yours to close or to name.
6. Give one ruling: `A4_AFTER_FIXES` (the orchestrator applies your fixes, the coordinator installs the carrier text and
   the landing tool, then the a4 pair), `NOT_YET` (say what blocks it) or `TO_LOWELL` (say why).

`SP` below is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. `M8` is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable`. Your output directory, `OUT`, is `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_MB2`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_MB2


## Your authority, and what is not yours (OW-11, OW-36, OW-42)

You write in `OUT`, and nowhere else. You never:
- commit, push, merge, clean or prune;
- run git;
- write receipts or touch any registry;
- modify, re-serialise, re-generate or run any pinned file in SP. You may import `gen_scholar_record.py` read-only from a
  script in OUT to measure, as the orchestrator's pinned scripts do. Never call its `main`, and never write its output.

Set `PYTHONUTF8=1` for anything that prints Greek. Your scripts live in `OUT` and run from there with `python -B`. They
open pinned files read-only, by exact path. Never print a whole file of rows; print counts and short slices.

## Budget

About 60 tool calls.

## Pinned inputs

| input | sha256 |
|---|---|
| `SP\Rev\merged_close\boss_mb_e1\ruling.json` | `17529281b6d8f1a6585549a33089b0ddc23615da05ce7162172d52102657e9fc` |
| `SP\Rev\review\task_MERGED3.md` | `c13496beeb2df5bff14c8b6f6a775115b27995f28d6923a266961109a93c68ff` |
| `SP\Rev\review\BRIEF_MERGED_A3.md` | `d03b3d9416d73b957dc6db86c1904d14fa1f5bb2621be59a3b410184fb98f73a` |
| `SP\Rev\review\BRIEF_MERGED_B3.md` | `7a27f9cd90f7d61330c3f70519803222b02f256db7c420014137d9082c282ee8` |
| `SP\Rev\review\landed_a3\MERGED_A3\final_message.md` | `3083a7db067db5dd2103d9840b862726ac253ecfba63a4fd1e89cac49938b1bd` |
| `SP\Rev\review\landed_a3\MERGED_A3\postcheck.json` | `504f00937175d2339680dbee9bbc8165603b98471dfb5426cf6f08d255c031ea` |
| `SP\Rev\review\landed_a3\MERGED_A3\final_check.json` | `9690920db5942560b3143ab7196e757ccbfcb52fbdb478d7884268f39614e59a` |
| `SP\Rev\review\landed_a3\MERGED_A3\items_20_23.json` | `c92d06e5db4111abf791aa33e337859b9c0e4c14a671e47f5c86721df40971c1` |
| `SP\Rev\review\landed_a3\MERGED_A3\named_questions.json` | `216274502740bd45464fea5f5746d90a3bd196489f924ce5b05ec40e9aad4e55` |
| `SP\Rev\review\landed_a3\MERGED_A3\lane_meta.json` | `fbc4ad2333de1048d27ca652219f05344ed9ccca0b05e85a8ee76b494bf257ba` |
| `SP\Rev\review\landed_a3\MERGED_B3\final_message.md` | `e528a3f6b9863b63a192b016d95ddf7a302d4871b6782986546ecefbe0f085b5` |
| `SP\Rev\review\landed_a3\MERGED_B3\postcheck.json` | `170f3b9d01b8798650c5905d85b51eee1182d04681cf3ad020d2f86be91b0dc9` |
| `SP\Rev\review\landed_a3\MERGED_B3\final_check.json` | `86a88d9042111dbb6268b78a95599bd8bd42a31fee41a5ce8c5f4ee14f5eb9a7` |
| `SP\Rev\review\landed_a3\MERGED_B3\items_20_23.json` | `e89779aedbaae6c9a34b3d90768818bade716d3b83bf38ead96a34494e006f4b` |
| `SP\Rev\review\landed_a3\MERGED_B3\named_questions.json` | `f6c0f843c332ffc2013ce9f5ef027a3c04a4c34c6c6cd4fe59cb59a5a7884db4` |
| `SP\Rev\review\landed_a3\MERGED_B3\lane_meta.json` | `df2e859756a6eb2aef07346ab11f933db3e36eccab09a935e734a16ecdc075c2` |
| `SP\Rev\review\MERGED_A3_result.json` | `885ad964b6df7e852997815b41cdf3f97f7a0abdc823c0508a456959b829e644` |
| `SP\Rev\review\MERGED_B3_result.json` | `0e51a68dcf1fb8ffbb4409f22513146c8a8e460d221278df0d5d6bc3ad7df800` |
| `SP\Rev\close\mb2_evidence\scholar_record_claim_measure.v1.json` | `994e85d5f547ad0200fbde48bf290be3a541fdf423ec0e4139b8200931a51af6` |
| `SP\Rev\close\mb2_evidence\correct_counts.py` | `f7e85063eb49a93addf256117a8aefc62df732a019dce56aaaf993051f818f2f` |
| `SP\Rev\close\mb2_evidence\measure_sr_changes.py` | `5e6c9f02875110f0a2542b2f8a310721e445ac5d65b40b7f15534cdd6984c3db` |
| `SP\Rev\scholar_record\REV_SCHOLAR_RECORD.v1.md` | `d47124951aa1e7ae3fcb00019348228099339357e652ac3d55bb1df85b4f5e8f` |
| `SP\Rev\scholar_record\gen_scholar_record.py` | `6ac8f4d3bb62a7a6ec6fa74df1fcba12396564a313fcacc25c7c193411bbd5be` |
| `SP\Rev\scholar_record\book_params.v1.json` | `0ee15342dd82b76dc101e5d8ea4e076bc528b1613f97e366abc5b48bf1b700bd` |
| `SP\Rev\review\landed\fixup_W3_changes.json` | `87c55c81fd92933afe3e54a9158f5cc16c52ddee5135ce12a716d72f38ef8508` |
| `SP\Rev\review\landed\fixup_W5_changes.json` | `12c6404b490f18d92589feede2006df67fc8d1afdc226a512124afa5d7a310ee` |
| `SP\campaign\_close_book.py` | `0c84ae72c55f7ff1b0e46a406152b854f3395916c022f9126a899754ee2f6f04` |
| `SP\campaign\grader_models.v4.json` | `0213047adbfd30215817d0fba4e106944d6cf91ded147edcb900079d2ab69435` |
| `SP\Rev\close\close_params.v1.json` | `5c5417403877280693a20f1be25aaaed1c67b6761a530bf23d83c42ede43e134` |
| `SP\Rev\close\dry_report_after_readme_fix\gates.json` | `e267ae181cbb08801906d795f62cbccd70966848570f47bb3ab0ae2b5e627d57` |
| `SP\Rev\close\dry_report_after_readme_fix\Rev_completion.preview.json` | `5346e4f83242c817ad8ab7df064bcf98f1e75d3943bdfa725e28c62c570a620e` |
| `SP\Rev\close\merged_params.v3.json` | `c444cf5ba6c52e85b1da417578a14423933c3b386afb08971409e3e0ee23caee` |
| `SP\Rev\close\row_id_crosswalk.v1.json` | `144957f26f249c5f749355ca46a70e1e9cd08b424768cec9b453a9ae3c1894bf` |
| `SP\Rev\decision_trail\index\decision_index_Rev.v1.jsonl` | `07fbb21b229e249bd57894166a9a25f14fa3c862d7a744e59bd432d717052559` |
| `SP\Rev\rows_v1_final.jsonl` | `48d84041839aa4b11bfa61e03e057540505ebd15a43790ea0beb38f4ada825e7` |
| `SP\Rev\fable_end_review\routed_items.v1.jsonl` | `ee226dca6da166b386ad0d67324ac1e8b4b115b313dd1009a5a484025ebccda2` |
| `SP\Rev\deliverables\README.md` | `fe244719019bb962abee82e1669b6d33a8edd92366ad3e785f69019e973ccb20` |
| `SP\Rev\deliverables\Rev_atlas_dimensions.v1.jsonl` | `469f627f2e7efa280d532d48bc8db3bb501daa6ceccaca79f4583e5aab213bfc` |
| `SP\Rev\Rev_rp.txt` | `fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319` |
| `SP\Rev\Rev_sbl.txt` | `f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473` |
| `SP\Rev\Rev_web_clean.txt` | `da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

How you may use each input:

- `SP\Rev\merged_close\boss_mb_e1\ruling.json`: READ by key. Your first ruling (rev_merged_close_boss_mb_a1).
- `SP\Rev\review\task_MERGED3.md`: READ whole, first. The shared task of the a3 pair, with your re-check text as amended for the blind README confirmation.
- `SP\Rev\review\BRIEF_MERGED_A3.md`: READ whole. The brief lane A3 (claude-fable-5-2) worked under.
- `SP\Rev\review\BRIEF_MERGED_B3.md`: READ whole. The brief lane B3 (claude-opus-5-5) worked under.
- `SP\Rev\review\landed_a3\MERGED_A3\final_message.md`: READ whole. Lane A3's final message.
- `SP\Rev\review\landed_a3\MERGED_A3\postcheck.json`: READ, through scripts of yours. Lane A3's postcheck.
- `SP\Rev\review\landed_a3\MERGED_A3\final_check.json`: READ, through scripts of yours. Lane A3's final check.
- `SP\Rev\review\landed_a3\MERGED_A3\items_20_23.json`: READ, through scripts of yours. Lane A3's items 20-23.
- `SP\Rev\review\landed_a3\MERGED_A3\named_questions.json`: READ, through scripts of yours. Lane A3's named questions.
- `SP\Rev\review\landed_a3\MERGED_A3\lane_meta.json`: READ by key. Lane A3's lane record.
- `SP\Rev\review\landed_a3\MERGED_B3\final_message.md`: READ whole. Lane B3's final message.
- `SP\Rev\review\landed_a3\MERGED_B3\postcheck.json`: READ, through scripts of yours. Lane B3's postcheck.
- `SP\Rev\review\landed_a3\MERGED_B3\final_check.json`: READ, through scripts of yours. Lane B3's final check.
- `SP\Rev\review\landed_a3\MERGED_B3\items_20_23.json`: READ, through scripts of yours. Lane B3's items 20-23.
- `SP\Rev\review\landed_a3\MERGED_B3\named_questions.json`: READ, through scripts of yours. Lane B3's named questions.
- `SP\Rev\review\landed_a3\MERGED_B3\lane_meta.json`: READ by key. Lane B3's lane record.
- `SP\Rev\review\MERGED_A3_result.json`: READ whole. Lane A3's result file.
- `SP\Rev\review\MERGED_B3_result.json`: READ whole. Lane B3's result file.
- `SP\Rev\close\mb2_evidence\scholar_record_claim_measure.v1.json`: READ whole. The orchestrator's measure of lane B3's scholar-record claim.
- `SP\Rev\close\mb2_evidence\correct_counts.py`: READ whole; you may run a copy in OUT. The script that computed the correct counts.
- `SP\Rev\close\mb2_evidence\measure_sr_changes.py`: READ whole; you may run a copy in OUT. The script that compared placements.
- `SP\Rev\scholar_record\REV_SCHOLAR_RECORD.v1.md`: READ by line ranges and by script; never whole. The scholar record.
- `SP\Rev\scholar_record\gen_scholar_record.py`: READ lines 170-246, 370-440 and 700-760; import read-only. The scholar record's generator.
- `SP\Rev\scholar_record\book_params.v1.json`: READ by key. The generator's parameters.
- `SP\Rev\review\landed\fixup_W3_changes.json`: READ by script. Revision log of part 3.
- `SP\Rev\review\landed\fixup_W5_changes.json`: READ by script. Revision log of part 5.
- `SP\campaign\_close_book.py`: READ lines 355-390, 444-524 and 840-915 only. The close tool: carrier, lane gates and the receipt's fallback and weakness texts.
- `SP\campaign\grader_models.v4.json`: READ by key: book_close_shapes.Rev, book_close_lane_models.Rev, declared_fallback_model, ow13_grader_model, downgrade_statement. The shared grader carrier.
- `SP\Rev\close\close_params.v1.json`: READ by key. Revelation's close parameters (CARRIER_REL, CARRIER_FACTS, LANES, UNMET_TYPES, DUE_AT_CLOSE).
- `SP\Rev\close\dry_report_after_readme_fix\gates.json`: READ by script. The gates of the dry report both a3 lanes graded on.
- `SP\Rev\close\dry_report_after_readme_fix\Rev_completion.preview.json`: READ by key. That dry report's preview of the completion receipt.
- `SP\Rev\close\merged_params.v3.json`: READ by key. The parameters the a3 pair was built from.
- `SP\Rev\close\row_id_crosswalk.v1.json`: READ by key. The row-id crosswalk lane A3 questioned.
- `SP\Rev\decision_trail\index\decision_index_Rev.v1.jsonl`: READ by script; print short slices only. The decision index lane A3 questioned (W5-004).
- `SP\Rev\rows_v1_final.jsonl`: READ by script; print short slices only. The 95 final rows.
- `SP\Rev\fable_end_review\routed_items.v1.jsonl`: READ by script. The 284 items routed to the end review.
- `SP\Rev\deliverables\README.md`: READ whole. The corrected README.
- `SP\Rev\deliverables\Rev_atlas_dimensions.v1.jsonl`: READ by script. The atlas dimensions file in force.
- `SP\Rev\Rev_rp.txt`: READ by script; slice verses by code. Primary Greek witness (Robinson-Pierpont).
- `SP\Rev\Rev_sbl.txt`: READ by script; slice verses by code. Secondary Greek witness (SBLGNT).
- `SP\Rev\Rev_web_clean.txt`: READ by script; slice verses by code. English witness (WEB).
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole. The continuation contract the efficiency block names.

## Outputs: write early, rewrite at every stage (E-29), digest after the final write

1. **`OUT\final_message.md`**, at most 24 lines. Write it FIRST and rewrite it at the end. Give the ruling, the counts of
   findings upheld and dismissed, and the count on each route.
2. **`OUT\ruling.json`** with these keys:
   - `attempt_id`, `model`, `inputs_verified` (each pin's path and digest as you measured it);
   - `findings`: one entry per finding, keyed by lane and id, each with `ruled`, `why`, `measured` and `route`;
   - `disagreements`;
   - `byte_fixes`: each `{decision_id, field, find, replace, witness, why}`, where `find` is unique in that field;
   - `derived_fixes`: each `{record, generator, rule_change, must_show_after, why}`;
   - `carrier_texts`: `{weakness_statement, grader_fallback: {model, replaces, statement} or {no_fallback_statement}, why}`;
   - `end_review_items`: each `{what, verses, why}` or `{existing_item_id}`;
   - `gate_verdicts`: items 20 to 23 and the named questions, each with both lanes' answers and yours;
   - `a4`: `{must_grade, task_addendum_text, per_lane_fill, pins_the_new_briefs_must_add, what_a4_must_not_be_told}`.
     `task_addendum_text` is the exact text a4's task adds. It may use the placeholder OWN_EARLIER_DIR (written in
     double curly braces, as your first ruling's text did) and the per-lane fill keys you define in the same form.
     Keep the sixteen question keys NQ-1 to NQ-16 of the a3 task;
   - `lanes_judged`, `ruling`, `ruling_reason`;
   - `unresolved_uncertainty` (a list; each item `{what, why_it_matters}`);
   - `what_i_did_not_check`.
3. **`OUT\task_addendum_a4.md`**: the same `a4.task_addendum_text`, as a file.

## E-19

Never run any existence check, listing, glob or recursive search. Every path you need is written here: open each by that
exact path. State in your final message that you ran no listing and no glob.
