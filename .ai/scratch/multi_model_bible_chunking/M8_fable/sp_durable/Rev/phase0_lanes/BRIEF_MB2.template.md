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

`SP` below is `{{SP}}`. `M8` is `{{M8}}`. Your output directory, `OUT`, is `{{OUT}}`.

{{EFFICIENCY}}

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

{{PINS}}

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
