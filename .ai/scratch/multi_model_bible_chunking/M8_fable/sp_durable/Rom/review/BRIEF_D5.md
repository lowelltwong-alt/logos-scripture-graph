# D5: THE METHOD ADJUDICATOR (ITEM 23) (M8_fable, Romans close kit)

You are lane D5 of the Romans close. The work is candidate-only, NON-AUTHORIZING research. This brief is
binding. Attempt `rom_close_adjudicator_a1`, execution `rom_close_adjudicator_a1#e1`. You run on claude-opus-5-5 (OW-25).

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_D5

Your OUT is the only place you write. After each unit of the work below, write what is finished and the cursor (the next
unit) to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_D5\work\progress.json` (LF). If you are continued after an interruption, open that exact path and go on
from its cursor, and say so in your final message.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_D5` already exists, and so does its `work\` subdirectory. Write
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
  directories, and all final-message files. Nothing from another book passes as evidence for Romans (E-65): where
  this brief pins another book's file, it is a template of FORM only.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8`, and `TEMP`, `TMP`,
  `TMPDIR` to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_D5\work\tmp` (create it first), then run `python -B`.
  Write scripts to files in OUT. Do not pass code through a shell here-document or `python -c`. Every file you write is
  UTF-8 with LF line endings (write bytes, or open with newline="\n").
- **Tiers (OW-18):** every claim names its true tier and never a stronger one: MEASURED if a script of yours produced it,
  EXTRACTED if you read it in a pinned file at a place you name, TRANSCRIBED if you copied it, REPORTED if a lane said it,
  otherwise INFERRED. No hand tallies. Every lane of this book ran on one provider's model family (claude-opus-5-5 and
  claude-fable-5-2), so agreement between lanes is one voice (OW-19).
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

**Deliverables, in OUT:** `method_change_adjudications.Rom.v1.json`: `{schema: "m8_method_change_adjudication.v1", book:
"Rom", proposals_sha256, adjudications: [...]}` with one entry per proposal in id order: `proposal_id`, `verdict`, `rating`,
`reasons`, `proposer_estimate`, `rating_differs_because` (or null), `admissible`, `evidence_checks` (list of `{path, sha256,
looked_for, found, holds, tier}`), `method_record_check`, `adopted_text` (or null), `target_section`, `defer_waits_on` (or
null). Then `cross_proposal_notes` and `rates` (proposed, adopted, rejected, deferred, low_reward). `adjudicator_notes.json`:
every file you opened (path and sha256), the model you ran on and the fallback it is recorded as, and every limit.

## PINNED INPUTS

| input | sha256 |
|---|---|
| `SP\Rom\close\landed\D3_e1\method_change_proposals.Rom.candidate.jsonl` | `f962da5fb651cbe5d5036ae0fe0406dbe1c7cab7aaab0bf0a55d4fd7b2c959c3` |
| `SP\Rom\close\landed\D3_e1\proposer_notes.json` | `2b1f587b7e58fb272acedf4911486a06d3aed8b3e271df5c7c3ad694318e19b2` |
| `SP\Rom\close\rom_landed_outputs_manifest.frozen_for_close_lanes.v1.json` | `1916651617ebddb348bcc92eeb53acab5c86813ea034218e040086e2c4f1059f` |
| `SP\..\METHOD_PROPOSER_BRIEF.md` | `d9cad3171014c32d856ad3a94518deff5ea45cbe227119de9921f04d169047e3` |
| `SP\..\BIBLE_CHUNKING_METHOD.v9.md` | `470c4b6af10c3bbf1207d73fe4757a2f25e270dead17a5423ad3dff038f6cf19` |
| `SP\..\method_change_proposals.v1.jsonl` | `ba61b90bc00ab50006bf2600f9792ef42178cdd9fa2e61d874b5b832daa02a1c` |
| `SP\Rom\rows_v1_final.jsonl` | `07660ca836d6f7f5ea463a5720445a74b813d3ab4504331c70f015aeb1a12ba6` |
| `SP\Rom\rows_v1_final.manifest.json` | `33a0a1817603481a443fae79bc190e6c33712a666d45d613304d99e1689127c7` |
| `SP\Rom\book_strategy_Rom.md` | `abd1e8f4d10ae0c2a83b20f390ced7e290a97316e869dc959cd91d5b423baba4` |
| `SP\Rom\fable_end_review\routed_items.v1.jsonl` | `1915e88d0f23bf7bace7363f9cbf371a5bbea83652a15dafb8267d5de076f2e2` |
| `SP\campaign\grader_models.v3.json` | `45a45ae1582c098f22979d674f2b479cb23e909cab383eaebbc9cbda20472d41` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |
| `SP\..\CAMPAIGN_CLOSE_GATE.v1.md` | `ee2ce9dc92196334229ecabe071cd1a5c7a857f75bd9c44190e4cd09d89f1076` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `6ce57c251fcb0a14f6fc44c172782933efa0e48250039229c83f2a6a83e5bb3b` |
| `SP\Rom\review\landed\ruling_PB2_W1.json` | `37f0611fa139da89ecbea8586f302dff2ceaa8a5da69dd7ea7dc4617a0fac003` |
| `SP\Rom\review\landed\ruling_PB_W2.json` | `5f8b3277e4d9e32df7a25cd55c3944d27540f058e02dc57646c9902c5f1dd872` |
| `SP\Rom\review\landed\ruling_PB2_W3.json` | `c9367d29c2dcf120225dd8fe57ed089080f8109aceb80fac9656015913d526b7` |
| `SP\Rom\review\landed\ruling_PB_W4.json` | `13eacbdd8dc3ff4e6ed4ac32e1e37428b5ed95546371962e898c2e22a48f7250` |
| `SP\Rom\review\landed\ruling_PB_W5.json` | `3fe8f4dc20aca676910705a294abd944e4d0c782807af8de999b6f8fc6f3a72c` |
| `SP\Rom\review\landed\ruling_PB_W6.json` | `eda5232b59d0d9a72d779f7ed149789090246cb86c633071a30c17bd0cc99d24` |
| `SP\Rom\review\landed\ruling_PB_W7.json` | `6e9ff0230caf7025c0db61d440595da4ff77c1ce4010f94d1fc1b314d224af5d` |
| `SP\Rom\review\landed\ruling_PB_W8.json` | `e8380c0a9e32bf9bad3c980cf8d212791f9a6b44dec672ce014d8142501fe376` |
| `SP\Rom\review\landed\ruling_PB2_W9.json` | `fbdce521335e70cf7469a204c90abb57e5dac54e9ff993cc758611212719c498` |
| `SP\Rom\review\landed\ruling_TB_BOOK.json` | `f204142fba4e8d6fa5291af4c15b1725e16431b7154a694c61fada679724e979` |
| `SP\Rom\review\landed\ruling_TB_BOOK_N3_amendment.json` | `2622a16f75b135355c61f9b48d216fabf638bcf0206bebbab43f9626f0396fe4` |
| `SP\Rom\review\landed\ruling_TB_BOOK_NG2_amendment.json` | `f9819acbdedfcadfd730bdaade2ea0d3ca7841a2c3a2a9595d689e4c48588351` |
| `SP\Rom\review\landed\ruling_BB_BOOK.json` | `11da512765594b4c5b582ae3571cb206637aa6885bcd953a49b938636ff5bd75` |
| `SP\Rom\review\landed\ruling_BB_BOOK_BQ6_amendment.json` | `116294aa9a6583eced41ef34d5fa712c5ddb26439dc32469219b8c3c15d63651` |

How you may use each input:

- `SP\Rom\close\landed\D3_e1\method_change_proposals.Rom.candidate.jsonl`: read. The proposals under adjudication.
- `SP\Rom\close\landed\D3_e1\proposer_notes.json`: read. The proposer's notes.
- `SP\Rom\close\rom_landed_outputs_manifest.frozen_for_close_lanes.v1.json`: read. The manifest of landed outputs; open artefacts by its paths.
- `SP\..\METHOD_PROPOSER_BRIEF.md`: read. The proposer brief, for scope.
- `SP\..\BIBLE_CHUNKING_METHOD.v9.md`: read the target sections. The current method record.
- `SP\..\method_change_proposals.v1.jsonl`: read. The existing proposals log.
- `SP\Rom\rows_v1_final.jsonl`: read. The final rows.
- `SP\Rom\rows_v1_final.manifest.json`: read. The final rows' manifest.
- `SP\Rom\book_strategy_Rom.md`: read. The book strategy.
- `SP\Rom\fable_end_review\routed_items.v1.jsonl`: read. The questions routed to the campaign-end review.
- `SP\campaign\grader_models.v3.json`: read. The review model shapes for this book.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: read. The reviewer continuation contract.
- `SP\..\CAMPAIGN_CLOSE_GATE.v1.md`: read. The close gate.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: read by search, not whole. The error ledger.
- `SP\Rom\review\landed\ruling_PB2_W1.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB_W2.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB2_W3.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB_W4.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB_W5.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB_W6.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB_W7.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB_W8.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_PB2_W9.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_TB_BOOK.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_TB_BOOK_N3_amendment.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_TB_BOOK_NG2_amendment.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_BB_BOOK.json`: read. The controlling rulings of one round.
- `SP\Rom\review\landed\ruling_BB_BOOK_BQ6_amendment.json`: read. The controlling rulings of one round.

## Budget

About 60 tool calls; stop and report at 100. Keep printed output small: count and summarise, never print a file whole.

## YOUR FINAL MESSAGE

Write the result to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_D5\D5_result.json`, then return the same JSON as your final message: one object with exactly
these keys: `attempt_id`, `execution_id`, `verdict`, `deliverables`, `verification`, `unresolved_uncertainty`. `verdict` is one of `delivered` or `delivered_with_gaps`, unless your task names another set. `deliverables` lists every file with name, sha256 and bytes. `verification` lists each claim with
how it was checked and the result. Add `e19_selfreport` as a note inside `verification`. This is an accountable work
summary, not chain of thought and not independent proof.
