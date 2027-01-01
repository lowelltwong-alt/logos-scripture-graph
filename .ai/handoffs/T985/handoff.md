# Task Handoff

## Task

- task_id: T985
- title: M8 older review notes - 95 corrected passages and Proverbs 25:16-17 joined
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2027-01-01T01:41:28Z
- handoff_id: 64c005074d360463

## Files read

- the Proverbs and Isaiah passages, the combined map, the registers, the three older lists, the campaign page and the control files on `main` at c61862793e6f

## Files changed

- `.ai/control/PROJECT_STATUS.md`
- `.ai/control/handoff_ledger.jsonl`
- `.ai/control/roadmap_events.jsonl`
- `.ai/handoffs/T985/handoff.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/atlas_candidate_feed.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Isa/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Prov/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/frontier_escalation_queue.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/low_confidence_register.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/old_review_notes_2026-12-31.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/old_review_notes_2026-12/Isa/text_changes.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/old_review_notes_2026-12/MANIFEST.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/old_review_notes_2026-12/Prov/crosswalk.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/old_review_notes_2026-12/Prov/disputes_added.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/old_review_notes_2026-12/Prov/later_reviews.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/old_review_notes_2026-12/Prov/text_changes.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/old_review_notes_2026-12/README.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/old_review_notes_2026-12/closing_record.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/whole_bible_chunk_map.jsonl`
- `.ai/tasks/T985.task.yaml`
- `ROADMAP_STATE.yaml`
- `docs/bible-chunking-campaign/README.md`

## Decisions made

- The owner approved the 95 text corrections and the join of Proverbs 25:16 and 25:17 on 2026-12-31.
- Proverbs 19:6-7 and Isaiah 33 stay as they are. They are being researched separately.
- The older faults of the combined map for Proverbs are left as listed in the follow-up corrections folder.

## Validation run

- The repository's own checks (`scripts/validate_all.py`, 139 checks) on a full copy of `main` at c61862793e6f, before and after this change: 135 pass in both, and the same four fail in both, in a copy without git and without some record folders. The only difference is that one more handoff file is counted.
- The campaign's checks for Proverbs and Isaiah (15 checks): 3 pass in both and the same 12 fail in both, for older reasons that this change does not touch (a review-packet file that the copy lacks, and the older faults of the combined map). The only differences are line numbers that move by one where two proverbs became one passage.
- The whole test suite (235 test files), before and after: 191 pass in both and the same 44 fail in both, in a copy without git and without generated data. No test fails that passed before.
- The repeated-wording check: Proverbs 0 before and 0 after, Isaiah 25 before and 25 after.
- Not run before the pull request: the automatic checks on GitHub.

## Known risks

- The same three lists also set aside 495 lower-severity findings (267 in the five-book list, 178 for Isaiah, 50 for Proverbs; the five-book list also covers Job, Psalms, Ecclesiastes and Song of Songs). They were not read for this change and stay open.
- No human expert has reviewed the text of the records, and every reader was a model from one company.
- The new passage has been read by one reader only. Two fresh readers are still to come.

## Open questions

- Should Proverbs 19:6-7 be two passages, and should Isaiah 33 be divided? The owner decides after the research.

## Next agent instruction

Merge this pull request once its checks pass.
