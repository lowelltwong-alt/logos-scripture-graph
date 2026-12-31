# REVELATION CLOSE - LANE MB3: THE THIRD BOSS RULING, ON THE LAST PAIR (Fable BOSS, OW-42, OW-44)

Attempt `rev_merged_close_boss_mb3_a1`. Two blind lanes graded the close of Revelation under one task
(`Rev\review\task_MERGED5.md`): MERGED_A5 on claude-fable-5-2 and MERGED_B5 on claude-opus-5-6. An earlier run of B5 was
stopped before it finished; the pair is A5 and B5's second run. Both say `fit_to_close`, and in both items 20 to 23 fit.
Under OW-44 rule 2 a Fable boss rules on each reconciliation and on each accept or reject; the orchestrator applies and
byte-verifies. This is a narrow ruling on three points, not a new check of the book.

**The two lanes differ on three points only.**
1. The class of eight of the sixteen named questions: NQ-2, NQ-3, NQ-4, NQ-6, NQ-8, NQ-9, NQ-13 and NQ-16. The other eight
   classes agree.
2. Which low residuals they list. A5 lists six and B5 nine. Every one is of kind tier or wording.
3. Gate item 1. A5 grades it met. B5 grades it not met, type `DUE_AT_CLOSE_ACT`.

## Your two main inputs

- `Rev\close\mb3_evidence\side_by_side.v1.json`: the two lanes' own words on the three points, copied by script.
- `Rev\close\mb3_evidence\context.v2.json`: the task's text on the points, the gate item's text, the second boss ruling's
  answers on the same eight questions for the a3 pair, the end-review items that may already hold a residual, the rows and
  verses the residuals name, and a few counts. It was copied by script too. Each file lists its sources with their digests.

Read both whole, first. The other pins are for look-ups: use them where the two files do not settle a point.

**What the coordinator measured before this launch. It did not rule on it.**
- `routed_item_candidates` is the coordinator's word search over every field of all 298 end-review items. Each line is a
  candidate: say yourself whether the item really holds that residual.
- The list grew from 284 to 298 items. The 14 added are REV-FE-BOSS-01 to REV-FE-BOSS-14, from the second boss ruling. The
  items REV-FE-ROW-22 to REV-FE-ROW-35 were already among the 284. None of the 284 was lost or changed.
- For all 298 items the named source file exists today with the digest the item gives, the files the lanes could not open
  included. This compares digests only, not an item's words with its source.
- The close tool compares which questions the two lanes answered. It does not read the class words. It does read gate
  item 1: `met: false` with type `DUE_AT_CLOSE_ACT` is allowed, and then the close-evidence file must hold a value with a
  source for that item. That file does not exist yet; it is written at the close act.

## Rule on three points

**1. The eight classes.** The task names four words, `close_blocker`, `disclosed_residual`, `debt_after_close` and `resolved`,
and does not define them. First state in one line each the meaning you apply, and apply the same meanings to all eight.
Then give one class for each question, with your reason and the evidence. A lane's facts matter more than its word: where
the two accounts of a fact differ, say which is right. For NQ-6 say whether an unmet gate that only the close act can fill
is a close blocker. For NQ-9, NQ-13 and NQ-16 say whether a limit that a lane states on its own reading leaves something
unchecked by both lanes. If a true close blocker stands, name it and what would clear it.

**2. The low residuals.** For each of the fifteen entries say whether it stands, and join the ones that are the same thing.
For each that stands, name the end-review item that already holds it, or give a new item in the form asked below. Rules
already in force, which you apply and do not re-rule:
- OW-40: the fix-up rounds are used up. Later wording or tier points go to the end review. A later factual byte error gets
  one orchestrator fix and one blind confirmation. So if you find that a residual is a factual error in a row and not
  a matter of wording or tier, say so plainly, with the witness.
- OW-28: a finding already held by a routed item is not new; name the item.
- Files the lanes landed are write-once. No gate may be weakened.

**3. Gate item 1.** Met now, or due at the close act? Both lanes tested the same ten sampled rows and found ten of ten
supported. Say which grading the gate's own text and the task's rule ask for, and what the close evidence must then hold.

**Then judge the pair.** Did each lane do what its task asked, and does each say what it did not read? Is anything material
checked by neither? A gap you find is yours to close or to name. Give one ruling: `ACCEPT` (the pair may land as it is, with
your answers beside it), `REJECT` (say what must be done again and by whom), or `TO_LOWELL` (say what only the owner can
decide).

Rule by evidence. Where it does not settle a point, measure it yourself with a short script over the pinned files, and say
that you did. Never rule by majority or by which lane sounds surer.

`SP` below is `{{SP}}`. `M8` is `{{M8}}`. Your output directory, `OUT`, is `{{OUT}}`.

{{EFFICIENCY}}

## Your authority, and what is not yours (OW-11, OW-36, OW-42)

You write in `OUT`, and nowhere else. You never:
- commit, push, merge, clean or prune;
- run git;
- write receipts or touch any registry;
- modify, re-serialise, re-generate or run any pinned file in SP.

Nothing in the lanes' files changes, whatever you rule. No row of the book changes through this ruling.

Set `PYTHONUTF8=1` for anything that prints Greek. Your scripts live in `OUT` and run from there with `python -B`. They
open pinned files read-only, by exact path. Never print a whole file of rows; print counts and short slices.

## Budget

About 15 tool calls. Every reply reads everything before it again, so put independent look-ups into one reply. A good
order: the contract and the two main inputs in one reply; the first `final_message.md`; one or two scripts that test the
points you doubt; `ruling.json`; the digests; the final `final_message.md`. If you need more than 20 replies, write the
ruling you have, name what is open under `unresolved_uncertainty`, and stop.

## Pinned inputs

{{PINS}}

## Outputs: write early, rewrite at every stage (E-29), digest after the final write

1. **`OUT\final_message.md`**, at most 24 lines. Write it FIRST and rewrite it at the end. Give the ruling, the eight classes, the
   residuals that stand with their items, and your answer on gate item 1.
2. **`OUT\ruling.json`** with these keys:
   - `attempt_id`, `model`, `inputs_verified` (each pin you opened, with its path and digest as you measured it, and whether
     you read it whole or in part);
   - `class_meanings`: the four words, each with the meaning you applied;
   - `named_questions`: the eight questions, each `{A5, B5, boss, why, evidence, tier}`, where `boss` is one of the four words;
   - `residuals`: one entry per residual after joining, each `{from, row_id, stands, kind, why, held_by}`, where `from` names
     the lanes' entries (for example `A5-3`, `B5-8`, by their order in the side-by-side file), `kind` is `wording`, `tier` or
     `factual`, and `held_by` is an item id or `NEW-1`, `NEW-2` and so on;
   - `end_review_items`: each new item `{key, what, verses, why, decision_ids}`, with `key` as in `held_by`;
   - `item_1`: `{A5, B5, boss, why, close_evidence_must_hold}`;
   - `lanes_judged`: for each lane, what it did as asked and what it left out;
   - `checked_by_neither`: a list, empty if there is nothing;
   - `ruling` (`ACCEPT`, `REJECT` or `TO_LOWELL`), `ruling_reason`;
   - `unresolved_uncertainty` (a list; each item `{what, why_it_matters}`);
   - `what_i_did_not_check`;
   - `e19_selfreport`.

## E-19

Never run any existence check, listing, glob or recursive search. Every path you need is written here: open each by that
exact path. State in your final message that you ran no listing and no glob.
