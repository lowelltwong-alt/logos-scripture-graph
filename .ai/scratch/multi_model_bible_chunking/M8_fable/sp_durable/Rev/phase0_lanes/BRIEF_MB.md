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

`SP` below is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. `M8` is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable`. Your output directory, `OUT`, is `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_MB`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_MB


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

| input | sha256 |
|---|---|
| `SP\Rev\review\task_MERGED.md` | `0e9121624bb0f9f555c58c7270baaa6e31af32a916e44052b2fd51243b90dc02` |
| `SP\Rev\review\BRIEF_MERGED_A.md` | `bf94e2e85d7020951913cb9af95a402a1b90dde16893b8837f51c217a03db970` |
| `SP\Rev\review\BRIEF_MERGED_B.md` | `6f1da97ef56e36e50da45641be97c77624604abe0ae6ab1969e1ab602b438e43` |
| `SP\Rev\merged_close\lane_a_e1\final_message.md` | `92104fc34679174a951c8f2879414c40b50a40c66f368b79ec64dfbd5d5855d5` |
| `SP\Rev\merged_close\lane_a_e1\postcheck.json` | `1df6865571372aebfedd00cd2d464f6a1529988dc7b5cddb325a843163a5fa3b` |
| `SP\Rev\merged_close\lane_a_e1\final_check.json` | `bab794868d9ad6834a8c8b03de9a698ce9a3f5af7c8b7e68c733db5017cfdbf5` |
| `SP\Rev\merged_close\lane_a_e1\items_20_23.json` | `a78b4f191416c66beb05614e07d7d24a8a7994269e05b6c5df6024f9f9510d5d` |
| `SP\Rev\merged_close\lane_a_e1\named_questions.json` | `eaeef6b05200922138c49b902dc215a260d6f7028c902dcb2746ed687299224c` |
| `SP\Rev\merged_close\lane_a_e1\lane_meta.json` | `06b7ce7e8798dd87544507ad0b9143c07b1e7d0e5d1dbe7cd3da09757487bf87` |
| `SP\Rev\merged_close\lane_b_e1\final_message.md` | `9a8f06dac770e6b2b90fcbb1c71c1146052cdb8d5007e90576f5cdfd8166b5a6` |
| `SP\Rev\merged_close\lane_b_e1\postcheck.json` | `8797b7ab188032e8326bed1aa0c44615e2134e19d5f49a57c0962b228f7c46bb` |
| `SP\Rev\merged_close\lane_b_e1\final_check.json` | `7220174129fe3186784cc53e40ec99a7fed0e5dc9ff3ffedd284755304b2db4e` |
| `SP\Rev\merged_close\lane_b_e1\items_20_23.json` | `8338d84c9e82b7c82be07b709071dd84ecff921bcfb04aa431edd4d8d44f6cc6` |
| `SP\Rev\merged_close\lane_b_e1\named_questions.json` | `6a2808030f7c60b78cadef48245af2109367826c16b6f93a6951721c64cddedf` |
| `SP\Rev\merged_close\lane_b_e1\lane_meta.json` | `2b6daef9f2c882b3aeed1a21108a32f5f3b12b074bf5fb5fa7493bbac8c0f683` |
| `SP\Rev\review\MERGED_A_result.json` | `81d009d4f9c90521076290f4dbe40d0734344254455b6e64cda8c66e97ae910d` |
| `SP\Rev\review\MERGED_B_result.json` | `a272eed424a459f23416cb23ca5c72b0b5ba7375e836b60ec77755e4b60b53c6` |
| `SP\Rev\merged_close\landing_manifest.v1.json` | `354aaf3ff0577e5da5eed54466d05ec5362ed27480986e6fe429b3aaceb9b022` |
| `SP\Rev\close\merged_params.v1.json` | `7ba3b7ebbb87d4f27920bbcd278f4cee46a334024aa40bc5b3f88e7c5259d8c6` |
| `SP\Rev\close\dry_report_after_merged_lanes\gates.json` | `18d4e92d6d59c4c270982477a3ee02fdf2636ecd0436d634951dde5ad90a1683` |
| `SP\Rev\close\dry_report_after_merged_lanes\dry_report.json` | `66008077d8e34f6817ec68e3449618cf578c6c2ecd1bbff3cc8a39bc9c043cb5` |
| `SP\Rev\close\dry_report_for_merged_lanes\gates.json` | `e684ba8d60cf4c672ee817730db48bb56c15557d8ed46983c2b108902ae9e375` |
| `SP\campaign\_close_book.py` | `0c84ae72c55f7ff1b0e46a406152b854f3395916c022f9126a899754ee2f6f04` |
| `SP\Rev\close\close_params.v1.json` | `cadac1c1d8443a788fea03e33e47312d116a52493682846fc29014bfe0046e46` |
| `SP\Rev\rows_v1_final.jsonl` | `48d84041839aa4b11bfa61e03e057540505ebd15a43790ea0beb38f4ada825e7` |
| `SP\Rev\fable_end_review\routed_items.v1.jsonl` | `ee226dca6da166b386ad0d67324ac1e8b4b115b313dd1009a5a484025ebccda2` |
| `SP\Rev\disputes.json` | `0bc80917429068bd694b7a8f3eabe2f47be8a59097ae3d65ce42ab7a0ae08129` |
| `SP\Rev\deliverables\README.md` | `768fe06efe1318163746eb39b87d8c4e1483fe062ff2dea0d3a920e2fd116baa` |
| `SP\Rev\deliverables\Rev_atlas_dimensions.v1.jsonl` | `469f627f2e7efa280d532d48bc8db3bb501daa6ceccaca79f4583e5aab213bfc` |
| `SP\Rev\deliverables\Rev_atlas_dimensions.v1.jsonl.pre_372f2282bfcb` | `372f2282bfcb52cd1047761e89bca2d2b97dd8ec6142f4b87b69781138a28359` |
| `SP\Rev\deliverables\atlas_candidate_feed_rows.jsonl` | `c0121e8131d89350c28031788814b14d64236cf26405756cfeeed2d3061ee43c` |
| `SP\Rev\sidecar_src_rev.jsonl` | `510a54be26aaea1352521a4e79f57e91de1ff88b9d1e7982fa7c57cfc5edfc81` |
| `SP\Rev\close\close_lane_output_repin.v1.json` | `dd0c04b5fefd6f27ecca8d4e6e1d276310fcb2eb97afc717f4e523bc9fae4133` |
| `SP\Rev\Rev_rp.txt` | `fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319` |
| `SP\Rev\Rev_sbl.txt` | `f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473` |
| `SP\Rev\Rev_web_clean.txt` | `da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

How you may use each input:

- `SP\Rev\review\task_MERGED.md`: READ whole, first. The shared task both lanes worked under.
- `SP\Rev\review\BRIEF_MERGED_A.md`: READ whole. The brief lane A (claude-fable-5-2) worked under.
- `SP\Rev\review\BRIEF_MERGED_B.md`: READ whole. The brief lane B (claude-opus-5-5) worked under.
- `SP\Rev\merged_close\lane_a_e1\final_message.md`: READ whole. Lane A's final message, as landed.
- `SP\Rev\merged_close\lane_a_e1\postcheck.json`: READ, through scripts of yours. Lane A's postcheck, as landed.
- `SP\Rev\merged_close\lane_a_e1\final_check.json`: READ, through scripts of yours. Lane A's final check, as landed.
- `SP\Rev\merged_close\lane_a_e1\items_20_23.json`: READ, through scripts of yours. Lane A's items 20-23, as landed.
- `SP\Rev\merged_close\lane_a_e1\named_questions.json`: READ, through scripts of yours. Lane A's named questions, as landed.
- `SP\Rev\merged_close\lane_a_e1\lane_meta.json`: READ by key. Lane A's lane record, as landed.
- `SP\Rev\merged_close\lane_b_e1\final_message.md`: READ whole. Lane B's final message, as landed.
- `SP\Rev\merged_close\lane_b_e1\postcheck.json`: READ, through scripts of yours. Lane B's postcheck, as landed.
- `SP\Rev\merged_close\lane_b_e1\final_check.json`: READ, through scripts of yours. Lane B's final check, as landed.
- `SP\Rev\merged_close\lane_b_e1\items_20_23.json`: READ, through scripts of yours. Lane B's items 20-23, as landed.
- `SP\Rev\merged_close\lane_b_e1\named_questions.json`: READ, through scripts of yours. Lane B's named questions, as landed.
- `SP\Rev\merged_close\lane_b_e1\lane_meta.json`: READ by key. Lane B's lane record, as landed.
- `SP\Rev\review\MERGED_A_result.json`: READ whole. Lane A's result file.
- `SP\Rev\review\MERGED_B_result.json`: READ whole. Lane B's result file.
- `SP\Rev\merged_close\landing_manifest.v1.json`: READ. The landing manifest of the pair.
- `SP\Rev\close\merged_params.v1.json`: READ by key. The parameters both lanes were built from.
- `SP\Rev\close\dry_report_after_merged_lanes\gates.json`: READ by script. The gates of a dry report run after both lanes landed.
- `SP\Rev\close\dry_report_after_merged_lanes\dry_report.json`: READ by key. That dry report.
- `SP\Rev\close\dry_report_for_merged_lanes\gates.json`: READ by script. The gates of the dry report the lanes were given.
- `SP\campaign\_close_book.py`: READ lines 398-402 and 444-524 only. The close tool's rule on the merged lanes' files.
- `SP\Rev\close\close_params.v1.json`: READ by key: UNMET_TYPES and DUE_AT_CLOSE under constants. The constants that rule reads.
- `SP\Rev\rows_v1_final.jsonl`: READ by script; print short slices only. The 95 final rows.
- `SP\Rev\fable_end_review\routed_items.v1.jsonl`: READ by script. The 284 items routed to the end review.
- `SP\Rev\disputes.json`: READ by script. The book's disputes record.
- `SP\Rev\deliverables\README.md`: READ whole. Lane D2's README, which both lanes found stale.
- `SP\Rev\deliverables\Rev_atlas_dimensions.v1.jsonl`: READ by script. The atlas dimensions file in force.
- `SP\Rev\deliverables\Rev_atlas_dimensions.v1.jsonl.pre_372f2282bfcb`: READ by script. The dimensions file as lane D2 landed it, before the repin.
- `SP\Rev\deliverables\atlas_candidate_feed_rows.jsonl`: READ by script. The item-22 feed (row M8-Rev-057).
- `SP\Rev\sidecar_src_rev.jsonl`: READ by script. The sidecars.
- `SP\Rev\close\close_lane_output_repin.v1.json`: READ whole. The record of the repin of lanes D1 and D2.
- `SP\Rev\Rev_rp.txt`: READ by script; slice verses by code. Primary Greek witness (Robinson-Pierpont).
- `SP\Rev\Rev_sbl.txt`: READ by script; slice verses by code. Secondary Greek witness (SBLGNT).
- `SP\Rev\Rev_web_clean.txt`: READ by script; slice verses by code. English witness (WEB).
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole. The continuation contract the efficiency block names.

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
