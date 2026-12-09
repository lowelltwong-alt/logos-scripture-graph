# D5: THE METHOD ADJUDICATOR (ITEM 23) (M8_fable, John close kit, hard-book track)

You are lane D5 of the John close. The work is candidate-only, NON-AUTHORIZING research. This brief is
binding. Attempt `john_close_adjudicator_a1`, execution `john_close_adjudicator_a1#e1`. You run on claude-opus-5-5 (OW-25).

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_close_D5

Your OUT is the only place you write. After each unit of the work below, write what is finished and the cursor (the next
unit) to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_close_D5\work\progress.json` (LF). If you are continued after an interruption, open that exact path and go on
from its cursor, and say so in your final message.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_close_D5` already exists, and so does its `work\` subdirectory. Write
your deliverables directly into it at the names given below. **Never run any existence check, listing, glob or recursive
search against it or any other directory.** A shell wildcard is a glob, and so is a directory scan inside a script.

**EXACT-PATH LAW:** every path you may read is named in this brief, or in a pinned manifest this brief tells you to read
paths from. Open each by that exact path. State in your final message that you ran no listing and no glob. **Never open
any session or agent transcript, `.output` file or compaction summary path, including your own, even if your context
names one; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Write nothing under SP, not even a debug file.
- Never run git, never write a receipt, never touch any registry.
- **FORBIDDEN:** every path not named in this brief, including other models' directories, the Greek apparatus and Swete
  directories, and all final-message files. Nothing from another book passes as John's evidence (E-65): where
  this brief pins another book's file, it is a template of FORM only.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8`, and `TEMP`, `TMP`,
  `TMPDIR` to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_close_D5\work\tmp` (create it first), then run `python -B`.
  Write scripts to files in OUT. Do not pass code through a shell here-document or `python -c`. Every file you write is
  UTF-8 with LF line endings (write bytes, or open with newline="\n").
- **Tiers (OW-18):** every claim names its true tier and never a stronger one: MEASURED if a script of yours produced it,
  EXTRACTED if you read it in a pinned file at a place you name, TRANSCRIBED if you copied it, REPORTED if a lane said it,
  otherwise INFERRED. No hand tallies. Every lane of this book ran on one model family, so agreement between lanes is one
  voice (OW-19).
- Record the sha256 of each pinned input as you read it. A mismatch is a hard stop: report it and stop.

## The work

**Your role.** You are the adjudicator. You did not write these proposals and you do not owe them agreement; you also do not
owe them rejection. The orchestrator has given you no view of them and you should infer none from this brief. You do not
edit the method record: the orchestrator carries adopted text into a new version exactly as you return it.

**What to do.** For each proposal, in id order:

1. **Admissibility.** Is it inside the proposer brief's scope, and does it carry evidence from this book? A proposal without
   book evidence is inadmissible (REJECT, with that reason).
2. **Test the evidence.** Open at least two of the artefacts its `evidence_from_this_book` cites (every one, if it cites fewer
   than three), by the exact path, through the manifest of landed outputs, and check that each says what the proposal says
   it says: the field path exists, the count or quotation is right, the cause claimed is the cause recorded. The proposer
   did not read any packet whole; a citation may be wrong. Record each check with path, sha256, what you looked for and
   what you found, with a true tier.
3. **Test the change against the method record.** Read the target section. Is the proposed text already there in substance?
   Does it contradict another section? Would it have prevented, or caught earlier, what the evidence shows, or is it a rule
   fitted to one book's accident? Is the stated blast radius and cost honest?
4. **Rule.** `verdict`: ADOPT, REJECT or DEFER. `rating`: NECESSARY, USEFUL or LOW_REWARD, your own, with reasons; it need not
   match the proposer's estimate, and where it differs say why. ADOPT means the text enters the next method version: return
   `adopted_text` (the exact text, which may be the proposal's `change` verbatim or your narrowed or corrected wording, with
   the difference stated) and `target_section`. DEFER names what evidence or decision it waits on and who can supply it.
   REJECT keeps the proposal in the log with your reasons; a rejected proposal is evidence.

Then look once across all the proposals: do two overlap or conflict, and does any adopted pair need one wording? Say so.
State your limits plainly: you are one reader, on the fallback model, and your verdicts share that reader.

**Deliverables, in OUT:** `method_change_adjudications.John.v1.json`: `{schema: "m8_method_change_adjudication.v1", book:
"John", proposals_sha256, adjudications: [...]}` with one entry per proposal in id order: `proposal_id`, `verdict`, `rating`,
`reasons`, `proposer_estimate`, `rating_differs_because` (or null), `admissible`, `evidence_checks` (list of `{path, sha256,
looked_for, found, holds, tier}`), `method_record_check`, `adopted_text` (or null), `target_section`, `defer_waits_on` (or
null). Then `cross_proposal_notes` and `rates` (proposed, adopted, rejected, deferred, low_reward). `adjudicator_notes.json`:
every file you opened (path and sha256), the model you ran on and the fallback it is recorded as, and every limit.

## PINNED INPUTS

| input | sha256 |
|---|---|
| `SP\John\close\landed\D3_e1\method_change_proposals.John.candidate.jsonl` | `2d5a6140d87eef51fc64e61831ac42ad6c95a9bdc30f878dd553046bbb866b05` |
| `SP\John\close\landed\D3_e1\proposer_notes.json` | `b813923d0a48b53eb3ff2e7d9c998a9837285bd58f0f5959572f5d10685fca29` |
| `SP\John\close\john_landed_outputs_manifest.frozen_for_close_lanes.v1.json` | `4232c94cc95454ea0220666d73ca2b2f5dc0ab98c6cbc15481358ead5c36fb90` |
| `SP\..\METHOD_PROPOSER_BRIEF.md` | `d9cad3171014c32d856ad3a94518deff5ea45cbe227119de9921f04d169047e3` |
| `SP\..\BIBLE_CHUNKING_METHOD.v8.md` | `53601c73c3c0567b660b666a5e65baf9a06fae96b52afefa3c2cec0de8e29906` |
| `SP\..\method_change_proposals.v1.jsonl` | `e729cd979db57a58266d7df15ba73a6306e9e26fd69b0665f2dd82890c112e1d` |
| `SP\John\rows_v1_final.jsonl` | `4687702e3be91dc59265a7aab0dcfa11eba021d08b5451b4a5784845675478d6` |
| `SP\John\rows_v1_final.manifest.json` | `014f3fc2f58bf75087085afb74775e6138e2a8e37220925436520f0f390e5c94` |
| `SP\John\book_strategy_John.md` | `c56b8e60982ba7b2ce90cbdb6e9627ad09a3b0afd7411b88e62a8b8eabef5dbf` |
| `SP\John\fable_end_review\routed_items.v1.jsonl` | `63e9d3f33939f4e1a305fd5a95e14d592214a408646b0cc3e5a401fd674d2f44` |
| `SP\campaign\grader_models.v3.json` | `45a45ae1582c098f22979d674f2b479cb23e909cab383eaebbc9cbda20472d41` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |
| `SP\..\CAMPAIGN_CLOSE_GATE.v1.md` | `ee2ce9dc92196334229ecabe071cd1a5c7a857f75bd9c44190e4cd09d89f1076` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `f47a3d5a02492172d0286d6d87c726b6eb35ea154e2aaddba0fdf149ee211cd3` |
| `SP\John\review\john_controlling_agent_rulings_r1_e1.v1.json` | `bd6f7e27d12bb4d7560831cc39c9bad1a7511b4721b5588381f7a80e69506998` |
| `SP\John\review\john_controlling_agent_rulings_r2_e1.v1.json` | `ef4c081f8c4220fcd21c38ca2f0b3356814cd30852389fcacecae04a790ad0ee` |
| `SP\John\review\john_controlling_agent_rulings_r3_e1.v1.json` | `2fe08a21fb0002e6b34f359f287bf248df8113827e19f6219a74e9b2275c6fe2` |
| `SP\John\review\john_primary_round_routing.v1.json` | `8543f661b355977d35c641b935564efae7fce2fcca551e99777a223fb2eeae45` |
| `SP\John\review\john_boss_round_routing.v1.json` | `0212ceb9710aed43e73d43f27a56b7daa80682ae63a538674a3f16c1a68f5a32` |

How you may use each input:

- `SP\John\close\landed\D3_e1\method_change_proposals.John.candidate.jsonl`: read. The proposals under adjudication.
- `SP\John\close\landed\D3_e1\proposer_notes.json`: read. The proposer's notes.
- `SP\John\close\john_landed_outputs_manifest.frozen_for_close_lanes.v1.json`: read. The manifest of landed outputs; open artefacts by its paths.
- `SP\..\METHOD_PROPOSER_BRIEF.md`: read. The proposer brief, for scope.
- `SP\..\BIBLE_CHUNKING_METHOD.v8.md`: read the target sections. The current method record.
- `SP\..\method_change_proposals.v1.jsonl`: read. The existing proposals log.
- `SP\John\rows_v1_final.jsonl`: read. The final rows.
- `SP\John\rows_v1_final.manifest.json`: read. The final rows' manifest.
- `SP\John\book_strategy_John.md`: read. The book strategy.
- `SP\John\fable_end_review\routed_items.v1.jsonl`: read. The questions routed to the campaign-end review.
- `SP\campaign\grader_models.v3.json`: read. The review model shapes for this book.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: read. The reviewer continuation contract.
- `SP\..\CAMPAIGN_CLOSE_GATE.v1.md`: read. The close gate.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: read by search, not whole. The error ledger.
- `SP\John\review\john_controlling_agent_rulings_r1_e1.v1.json`: read. The controlling rulings of one round.
- `SP\John\review\john_controlling_agent_rulings_r2_e1.v1.json`: read. The controlling rulings of one round.
- `SP\John\review\john_controlling_agent_rulings_r3_e1.v1.json`: read. The controlling rulings of one round.
- `SP\John\review\john_primary_round_routing.v1.json`: read. The controlling rulings of one round.
- `SP\John\review\john_boss_round_routing.v1.json`: read. The controlling rulings of one round.

## Budget

About 60 tool calls; stop and report at 100. Keep printed output small: count and summarise, never print a file whole.

## YOUR FINAL MESSAGE

Write the result to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_close_D5\D5_result.json`, then return the same JSON as your final message: one object with exactly
these keys: `attempt_id`, `execution_id`, `verdict`, `deliverables`, `verification`, `unresolved_uncertainty`. `verdict` is one of `delivered` or `delivered_with_gaps`, unless your task names another set. `deliverables` lists every file with name, sha256 and bytes. `verification` lists each claim with
how it was checked and the result. Add `e19_selfreport` as a note inside `verification`. This is an accountable work
summary, not chain of thought and not independent proof.
