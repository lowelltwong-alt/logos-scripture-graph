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

`SP` below is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. `M8` is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable`. Your output directory, `OUT`, is `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_MB3`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_MB3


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

| input | sha256 |
|---|---|
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |
| `SP\Rev\close\mb3_evidence\side_by_side.v1.json` | `1fa26807f62b2b10c2c628d959a263cfc981e824f9f4cae1c887d97eb1c4bc05` |
| `SP\Rev\close\mb3_evidence\context.v2.json` | `6d72a608ea63614bc3591807a0cbf27184c911567bd0fe7cf948e860b9a8dedb` |
| `SP\Rev\review\task_MERGED5.md` | `c59b0f0c93def9f2c45a5fad9f772ebc3782b30cd89b5065e95a2352e35b637f` |
| `SP\Rev\review\landed_a5\MERGED_A5\final_check.json` | `d9f254f32e1abc5e866e4ad8156ca34ce397b464a0ea9c1226b2ac683dc7045b` |
| `SP\Rev\review\landed_a5\MERGED_A5\final_message.md` | `47ee3db8db90f3ea7e4783d4a5df72e417a2f2afc90bf084896cec2a47bbe860` |
| `SP\Rev\review\landed_a5\MERGED_A5\items_20_23.json` | `a569c98e0876a2c296a706f25b9bb7a54d10c204ebf6e358db575f1b9c9ac2c0` |
| `SP\Rev\review\landed_a5\MERGED_A5\lane_meta.json` | `5d5624580f801622c37b8c74f15f7be7be9e10ca9057e6f86ae48175a00dfa02` |
| `SP\Rev\review\landed_a5\MERGED_A5\named_questions.json` | `aab356c2750d11e8d3bb949909a4ecdf8b12906e3ed39c690aa6a11c76cd2313` |
| `SP\Rev\review\landed_a5\MERGED_A5\postcheck.json` | `7a545bda47b35bb713c6aa164926737899f84fc3ed297e9c0108547196ac6fa9` |
| `SP\Rev\review\landed_a5\MERGED_B5\final_check.json` | `b53dc01c4d0f9a4d3e60855bca6220e41e8af4f127017248c436b131d9869284` |
| `SP\Rev\review\landed_a5\MERGED_B5\final_message.md` | `82c44161bbdaf045ff35f75bc603c09eb6f6dfbb6e914fc2414d6ebb16603492` |
| `SP\Rev\review\landed_a5\MERGED_B5\items_20_23.json` | `c3944ffbdf518733aa11439c859eccc6a3ad0234a36638ffa351ac3ceb75c2a2` |
| `SP\Rev\review\landed_a5\MERGED_B5\lane_meta.json` | `ca1758753b2fd68f6779ed422b405e59ef3d9d685ca9ced6b7c18cc171ab6399` |
| `SP\Rev\review\landed_a5\MERGED_B5\named_questions.json` | `83241a19108c56ed180f93de6dec8f7dcaa5165a463b08791112ea838d482b8b` |
| `SP\Rev\review\landed_a5\MERGED_B5\postcheck.json` | `b469869959d65839d831d53df90aab8c801c23ba5e709bd7443153aa34e41885` |
| `SP\Rev\review\MERGED_A5_result.json` | `77aa5ea8bc31caa3abd7d76ac138dcd36f3bf2176fcd3579d995929ce4a6fa55` |
| `SP\Rev\review\MERGED_B5_result.json` | `c0a4b41260e940bf66f4e100dca790dfee1175f755773bb9f8997540ae20bf28` |
| `SP\Rev\merged_close\boss_mb2_e1\ruling.json` | `3547bcd23915e337cf6e0b62b0e30ac75eeb90ce1b8ef7e298701fe64574b736` |
| `SP\Rev\fable_end_review\routed_items.v1.jsonl` | `53ece9587047bcea31c945449a9c967453788e76402391fea4435894fda24c9f` |
| `SP\Rev\fable_end_review\routed_items.v1.jsonl.pre_ee226dca6da1` | `ee226dca6da166b386ad0d67324ac1e8b4b115b313dd1009a5a484025ebccda2` |
| `SP\Rev\scholar_record\REV_SCHOLAR_RECORD.v1.md` | `5b5f950bcd4512c1a6aca5656c0bc81f85a7bfab48f39f5a60965c8dff3e9b22` |
| `SP\..\BIBLE_CHUNKING_METHOD.v11.md` | `842929c86f82d3c604e5c6855b876760c5fd03d33dd87a63b6f7f57262a8f93a` |
| `SP\..\CAMPAIGN_CLOSE_GATE.v1.md` | `ee2ce9dc92196334229ecabe071cd1a5c7a857f75bd9c44190e4cd09d89f1076` |
| `SP\Rev\close\lane_views_a4\gates.lane_view.json` | `63b0014f7b647f57eb88a1e6253c6b5ae33a4a96674c51d6bbf5e596a4a9c8f5` |
| `SP\Rev\close\support_sample.v1.json` | `1119e4c6046dcd171a351495bbf9baf035bd1e01ba031301247d55ec5acf8cfa` |
| `SP\Rev\rows_v1_final.jsonl` | `48d84041839aa4b11bfa61e03e057540505ebd15a43790ea0beb38f4ada825e7` |
| `SP\Rev\Rev_rp.txt` | `fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319` |
| `SP\Rev\book_strategy_Rev.md` | `7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf` |

How you may use each input:

- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole. The continuation contract the efficiency block names.
- `SP\Rev\close\mb3_evidence\side_by_side.v1.json`: READ whole, first. The two lanes' own words on the three points, copied by script.
- `SP\Rev\close\mb3_evidence\context.v2.json`: READ whole, first. The task text, the gate item, the second boss ruling's answers, the end-review items, rows, verses and counts for the three points, copied by script.
- `SP\Rev\review\task_MERGED5.md`: LOOK UP only where the two main inputs do not settle a point. The shared task both lanes worked under.
- `SP\Rev\review\landed_a5\MERGED_A5\final_check.json`: LOOK UP only where the two main inputs do not settle a point. Lane A5 (claude-fable-5-2): its landed final_check.json.
- `SP\Rev\review\landed_a5\MERGED_A5\final_message.md`: LOOK UP only where the two main inputs do not settle a point. Lane A5 (claude-fable-5-2): its landed final_message.md.
- `SP\Rev\review\landed_a5\MERGED_A5\items_20_23.json`: LOOK UP only where the two main inputs do not settle a point. Lane A5 (claude-fable-5-2): its landed items_20_23.json.
- `SP\Rev\review\landed_a5\MERGED_A5\lane_meta.json`: LOOK UP only where the two main inputs do not settle a point. Lane A5 (claude-fable-5-2): its landed lane_meta.json.
- `SP\Rev\review\landed_a5\MERGED_A5\named_questions.json`: LOOK UP only where the two main inputs do not settle a point. Lane A5 (claude-fable-5-2): its landed named_questions.json.
- `SP\Rev\review\landed_a5\MERGED_A5\postcheck.json`: LOOK UP only where the two main inputs do not settle a point. Lane A5 (claude-fable-5-2): its landed postcheck.json.
- `SP\Rev\review\landed_a5\MERGED_B5\final_check.json`: LOOK UP only where the two main inputs do not settle a point. Lane B5 (claude-opus-5-6, second run): its landed final_check.json.
- `SP\Rev\review\landed_a5\MERGED_B5\final_message.md`: LOOK UP only where the two main inputs do not settle a point. Lane B5 (claude-opus-5-6, second run): its landed final_message.md.
- `SP\Rev\review\landed_a5\MERGED_B5\items_20_23.json`: LOOK UP only where the two main inputs do not settle a point. Lane B5 (claude-opus-5-6, second run): its landed items_20_23.json.
- `SP\Rev\review\landed_a5\MERGED_B5\lane_meta.json`: LOOK UP only where the two main inputs do not settle a point. Lane B5 (claude-opus-5-6, second run): its landed lane_meta.json.
- `SP\Rev\review\landed_a5\MERGED_B5\named_questions.json`: LOOK UP only where the two main inputs do not settle a point. Lane B5 (claude-opus-5-6, second run): its landed named_questions.json.
- `SP\Rev\review\landed_a5\MERGED_B5\postcheck.json`: LOOK UP only where the two main inputs do not settle a point. Lane B5 (claude-opus-5-6, second run): its landed postcheck.json.
- `SP\Rev\review\MERGED_A5_result.json`: LOOK UP only where the two main inputs do not settle a point. Lane A5's gradings of the gate items.
- `SP\Rev\review\MERGED_B5_result.json`: LOOK UP only where the two main inputs do not settle a point. Lane B5's gradings of the gate items.
- `SP\Rev\merged_close\boss_mb2_e1\ruling.json`: LOOK UP only where the two main inputs do not settle a point; READ by key, never whole. The second boss ruling (rev_merged_close_boss_mb2_a1), on the a3 pair.
- `SP\Rev\fable_end_review\routed_items.v1.jsonl`: LOOK UP only where the two main inputs do not settle a point; through a script, single items. The end-review list as it stands, 298 items.
- `SP\Rev\fable_end_review\routed_items.v1.jsonl.pre_ee226dca6da1`: LOOK UP only where the two main inputs do not settle a point; through a script, single items. The end-review list before the 14 items were added, 284 items.
- `SP\Rev\scholar_record\REV_SCHOLAR_RECORD.v1.md`: LOOK UP only where the two main inputs do not settle a point; line ranges or counts through a script, never whole. The scholar record two residuals speak of.
- `SP\..\BIBLE_CHUNKING_METHOD.v11.md`: LOOK UP only where the two main inputs do not settle a point; line ranges, never whole. The method record two residuals speak of.
- `SP\..\CAMPAIGN_CLOSE_GATE.v1.md`: LOOK UP only where the two main inputs do not settle a point; line ranges, never whole. The campaign's close gate.
- `SP\Rev\close\lane_views_a4\gates.lane_view.json`: LOOK UP only where the two main inputs do not settle a point. The close tool's gates as both lanes saw them.
- `SP\Rev\close\support_sample.v1.json`: LOOK UP only where the two main inputs do not settle a point. The ten sampled rows of gate item 1.
- `SP\Rev\rows_v1_final.jsonl`: LOOK UP only where the two main inputs do not settle a point; through a script, single rows. The final rows of the book.
- `SP\Rev\Rev_rp.txt`: LOOK UP only where the two main inputs do not settle a point; through a script, single verses. The primary Greek witness, one verse a line.
- `SP\Rev\book_strategy_Rev.md`: LOOK UP only where the two main inputs do not settle a point; line ranges, never whole. The book's strategy file.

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
