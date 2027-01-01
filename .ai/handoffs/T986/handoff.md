# Task Handoff

## Task

- task_id: T986
- title: M8 notes on Proverbs 19:6-7 and Isaiah 33 after three-way research
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2027-01-01T02:39:26Z
- handoff_id: 5b0f2e1fe30e1aec

## Files read

- the Proverbs and Isaiah passages, the combined map, the registers, the record folder, the campaign page and the control files as the T985 pull request leaves them
- the evidence record and the two note texts

## Files changed

- `.ai/control/PROJECT_STATUS.md`
- `.ai/control/handoff_ledger.jsonl`
- `.ai/control/roadmap_events.jsonl`
- `.ai/handoffs/T986/handoff.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/atlas_candidate_feed.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Isa/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Prov/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/frontier_escalation_queue.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/low_confidence_register.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/prov19_isa33_decision_2027-01-01.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/old_review_notes_2026-12/MANIFEST.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/old_review_notes_2026-12/README.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/old_review_notes_2026-12/evidence_prov19_isa33.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/whole_bible_chunk_map.jsonl`
- `.ai/tasks/T986.task.yaml`
- `ROADMAP_STATE.yaml`
- `docs/bible-chunking-campaign/README.md`

## Decisions made

- Three AI assistants from three companies researched the two questions separately from one neutral prompt.
- Two fact checks by a second model followed. The fact checks came from the same company as one researcher.
- The project owner decided on 2027-01-01T01:21:51Z to keep Proverbs 19:6-7 and Isaiah 33:1-24 each as one passage.
- Notes were added to both records.
- Proverbs 19:6-7 confidence went from medium_low to medium, so it left the three registers. Isaiah 33 stays medium_low.
- Manuscript pictures and the full reports are kept locally and are not published.
- No human expert has reviewed the text.
- Everything stays a candidate; nothing is ratified.

## Validation run

- The repository's own checks (`scripts/validate_all.py`, 139 checks) on a full copy of `main` at 461628ebdf05, before and after this change: 135 pass in both, and the same four fail in both, in a copy without git and without some record folders. The only difference is that one more handoff file is counted.
- The campaign's checks for Proverbs and Isaiah (15 checks): 3 pass in both and the same 12 fail in both, for older reasons that this change does not touch (a review-packet file that the copy lacks, older registers without two fields, and the older faults of the combined map). The only differences are line numbers that move up by one where the Proverbs row left the registers.
- The whole test suite (235 test files), before and after: 191 pass in both and the same 44 fail in both, in a copy without git and without generated data. No test fails that passed before.
- The repeated-wording count (runs of seven words shared by ten or more decisions, all fields): none is new in Proverbs or Isaiah.
- Not run before the pull request: the automatic checks on GitHub.

## Known risks

- No human expert has reviewed the text.
- The fact checks came from the same company as one researcher.
- The manuscript pictures and the full reports are kept locally and are not published.

## Open questions

- None from this task.

## Next agent instruction

Merge this pull request once its checks pass.
