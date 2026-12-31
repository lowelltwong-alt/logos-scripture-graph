# Luke: close plan

Written 2026-12-14, before any writer has started. `LEAN_BOOK_PROCESS.v1.md` on main governs where it and this plan differ.

## What the two readers' brief must ask for
- A verdict on every row, from two blind readers: Fable and Sonnet. Fable's part needs Lowell's own word in Luke's chat.
- For every objection: the verses, what is wrong, the evidence, and the boundary the reader would draw instead.
- **Words the two Greek editions parse differently.** Luke has 30 such pairs (MEASURED). `Luke/reader_extract/make_reader_extract.v2.py`
  lists them at the head of each extract and, with `compare`, beside each row. For each one in a row's verses the reader
  says whether the boundary rests on it. Neither reader chooses between the parsings as if the layer settled it.
- The extract is large (W01: about 12.7 MB), so readers look words up by script and never read it whole.

## Decision trail (Lowell, 2026-12-14; mandatory for every book)
The rule: `M8_DECISION_TRAIL_RULE.md` in the M8 parent session's notes folder.

1. **Both readers' records are kept whole and untouched**, each with its model and role, under `Luke/reader_records/`, along
   with their return messages and scripts (`Luke/p0_scripts/keep_lane_records_luke.py`). The merged review never replaces them.
2. **Where the two readers disagree about a boundary**, keep the question sent to Fable, the ruling, and the reasons,
   including why each objection was dismissed. If no one ruled, write that.
3. **The fix pass leaves a change record**: each changed row before and after, old and new verses, and the finding behind it.
4. **A disputes record in plain English**, `Luke/close/DISPUTES.v1.md`, hardest first. For each hard decision, in order: what
   the writer decided and why; each objection, with model, role and evidence; each word the editions or the readers read
   differently (verse, both words, both parsings, both sources, whether the boundary rests on it); how it was escalated and
   what was asked; who ruled, what, and why; what changed; what is still open. It quotes the records above and says
   UNAVAILABLE where a step was not recorded. No reason is ever reconstructed afterward.
5. **A short plain story for every hard decision** (Lowell, 2026-12-14: "yes that length is good, do it for every book"; parent's
   ruling R5). The form and the approved example are in the rule file: four to eight sentences on what was at stake, who argued
   what, the other side's best case, what decided it and what is still open, with no unit ids, lane names or tier words. Hard
   means a low or medium_low row, a boundary the readers disagree on or call very close, a moved boundary, or an escalation.
   An entry that only corrects wording or a label may take one to three sentences. In `disputes.json` each entry carries
   `story`, `story_by` (model) and `story_date`. It rests only on recorded steps, and a fresh reader checks it against them.
6. **A record of every worker run** (ruling R6): role, the model it really ran on (UNAVAILABLE where the tool did not say), the
   brief and the launch message, with digests. The receipts give these; the briefs and messages are saved in `writer_lanes/`,
   `phase0_lanes/` and `phase0_records/launch_messages/`. Check at the close that every digest in the receipts has its file.
7. **Labels** wait for the frozen campaign list (v1). Luke invents none and does not use the draft.
8. **The closer's gate G8** (ruling R4) must be on main before Luke closes.
9. **The campaign index.** Session m8-decision-index builds it and the closing check in `SP/campaign/decision_index/`. Luke
   adds its entry there and builds neither.

## Already kept for Phase 0
- `Luke/phase0_records/`: the findings, return messages and scripts of the Phase 0 lanes (201 files) and the orchestrator
  scripts that the log cites (`orchestrator/`), each with a manifest. The manifests list what was not kept and why.
- `Luke/strategy_candidate/`, `Luke/toolkit_review/`, `Luke/phase0_lanes/`: briefs, reviews, rulings and fixes.
- `Luke/freeze/CYCLE_STATE.md`: what was decided, in order. `Luke/fable_end_review/routed_items.v1.jsonl`: 15 open items.
- The disputes record covers Phase 0 too: the strategy's boundary disputes (C1, C2, CF, CF2) belong in it.

## Other steps owed at the close
- The scoped workspace validator in a quiet window, before any git work.
- Check that the lean checker's 1,151 verses for Luke do not trip on 17:36, an empty verse marker.
- Commit only after Revelation settles the branch divergence and Lowell approves the repin. Ask before any README refresh.
