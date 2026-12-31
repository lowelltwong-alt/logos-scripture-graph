# REVELATION CLOSE - LANE MB: THE BOSS RULING ON THE TWO BLIND MERGED-CLOSE LANES (Fable BOSS, OW-42, OW-44)

Attempt `rev_merged_close_boss_mb_a1`. Two blind lanes graded the close of Revelation on the same task, and neither saw
the other: MERGED_A on Fable (claude-fable-5-2) and MERGED_B on Opus (claude-opus-5-5), as OW-44 rule 1 requires. Each
read the 95 final rows, ran the postcheck and the final check, answered close-gate items 20 to 23 and the book's named
questions, and wrote six files. Both lanes' six files are pinned below, as landed under `Rev/merged_close/lane_a_e1/` and
`Rev/merged_close/lane_b_e1/`, with the landing manifest, the briefs each lane worked under and the shared task.

Under OW-42 and OW-44 rule 2 you are the BOSS. The orchestrator does not rule. It applies what you rule and byte-verifies
the result. The close tool merges the two lanes' verdicts by its own rule (OW-26); your ruling decides each point where
the lanes differ, and what happens to every finding either lane raised.

**The close tool's gates on these files.** A dry report run after both lanes landed is pinned
(`close\dry_report_after_merged_lanes\`). It lists 11 unmet gates. Some are steps still to come (close evidence,
`--next-book`). Others are the close tool refusing the lanes' files as written:
- every unmet close-gate entry must carry one of the close tool's own type strings;
- every named question must sit under a key of the exact form `NQ-<number>` with an `answer`;
- lane B's final check is `not_fit`, and it judged item 22 not fit.
The close tool's rule is pinned (`campaign\_close_book.py`, lines 398-402 and 444-524 only) with the constants it reads
(`close\close_params.v1.json`: `UNMET_TYPES` and `DUE_AT_CLOSE`). Neither lane was given those files. Landed files are
write-once, and no gate may be weakened. Rule, for each such gate, whether the lane's answer is right in substance and
only its form fails, or whether its substance fails. Then say whether the pair must be issued again (a re-check where each
lane sees only its own earlier files and is given the close tool's rule). If so, give the exact text that re-check's task
must add.

## Rules already in force: apply them, do not re-rule them

- **OW-40** (the option text the owner selected, the orchestrator's words, ledger line 3776, quoted word for word):
  "After round 2, tier/wording issues go to the end-of-book review. A factual byte error is fixed by me, measured, and
  confirmed by one blind lane, instead of the 3-lane ruling-fix-recheck cycle. Applies to John's current one-word fix
  too." The "me" is the orchestrator. Revelation is past round 2. So an
  upheld finding about a tier or the wording of a row is routed to the end-of-book review, not fixed now. An upheld
  finding that a row's bytes are factually wrong (a quotation that does not match its witness, a wrong verse reference,
  a wrong count) is fixed by the orchestrator, measured, and confirmed by one blind lane.
- **OW-28**: the campaign-end Fable review is deferred, not dropped. The routed items (`routed_items.v1.jsonl`) are its
  questions. A finding that is already a routed item is not a new finding; say which item holds it.
- **R184** (the coordinator's rule for trails): every change to a row or a derived record names its cause.

## Your method: adjudication by evidence

1. List every finding either lane raised and every point where they disagree: a verdict, an item 20 to 23 answer, a
   named-question answer, or a postcheck or final-check result. Also list what one lane found and the other did not.
   Rule each UPHELD or DISMISSED, with your reason. Where the evidence does not settle it, measure it yourself with a
   short script over the pinned files, and say that you did. Never rule by majority or by which lane sounds surer.
2. For each UPHELD finding, give its route:
   - `BYTE_FIX`: name the row (decision id), the field, the exact current text and the exact correct text, and the
     witness line that proves it;
   - `END_REVIEW`: a tier or wording question, written as one routed item (`what`, `verses`, `why`), unless an existing
     routed item already holds it (then name that item's id);
   - `GATE`: a close-gate item whose verdict you rule, with that verdict.
3. Give your verdict for each close-gate item the lanes graded (20, 21, 22, 23) and for each named question, where the two
   lanes differ; where they agree, say so in one line.
4. Judge the two lanes (OW-42 makes Fable check its subagents). Did each do what its brief asked, and read what it says it
   read? Is anything material checked by neither? A gap you find is yours to close or to name.
5. Give one ruling for the pair: `CLOSE_MAY_PROCEED`, `CLOSE_MAY_PROCEED_AFTER_BYTE_FIXES`, `REISSUE_THE_PAIR` or
   `NOT_YET`, with the reason.

`SP` below is `{{SP}}`. `M8` is `{{M8}}`. Your output directory, `OUT`, is `{{OUT}}`.

{{EFFICIENCY}}

## Your authority, and what is not yours (OW-11, OW-36, OW-42)

You write in `OUT`, and nowhere else. You never:
- commit, push, merge, clean or prune;
- run git;
- write receipts or touch any registry;
- modify, re-serialise, re-generate or run any pinned file in SP.

Set `PYTHONUTF8=1` for anything that prints Greek. Your scripts live in `OUT` and run from there with `python -B`. They
open pinned files read-only, by exact path. Never print a whole file of rows; print counts and short slices.

## Budget

About 50 tool calls.

## Pinned inputs

{{PINS}}

## Outputs: write early, rewrite at every stage (E-29), digest after the final write

1. **`OUT\final_message.md`**, at most 20 lines. Write it FIRST and rewrite it at the end. Give the ruling, the counts of
   findings upheld and dismissed, and the count on each route.
2. **`OUT\ruling.json`** with these keys:
   - `attempt_id`, `model`, `inputs_verified` (each pin's path and digest as you measured it);
   - `findings`: one entry per finding, keyed by lane and id, each with `ruled` (UPHELD or DISMISSED), `why`, `measured`
     (what you ran, if anything) and `route` (`BYTE_FIX`, `END_REVIEW` or `GATE`, for an upheld finding);
   - `disagreements`: each point where the lanes differ, and how you ruled it;
   - `byte_fixes`: each `{decision_id, field, find, replace, witness, why}`, where `find` is unique in that field;
   - `end_review_items`: each `{what, verses, why}`, or `{existing_item_id}`;
   - `gate_verdicts`: items 20 to 23 and the named questions, each with both lanes' answers and yours;
   - `close_tool_gates`: each unmet gate of the pinned post-landing dry report that concerns the lanes' files, with
     `substance` (RIGHT or WRONG), `form` (PASSES or FAILS) and why;
   - `reissue`: `{needed, why, task_addendum_text}`, where `task_addendum_text` is empty if no re-check is needed;
   - `lanes_judged`;
   - `ruling`;
   - `unresolved_uncertainty` (a list; each item `{what, why_it_matters}`);
   - `what_i_did_not_check`.

## E-19

Never run any existence check, listing, glob or recursive search. Every path you need is written here: open each by that
exact path. State in your final message that you ran no listing and no glob.
