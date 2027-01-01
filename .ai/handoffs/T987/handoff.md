# Task Handoff

## Task

- task_id: T987
- title: M8: small corrections from the lower-severity findings
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2027-01-01T05:16:40Z
- handoff_id: cf1e2b817c338324

## Files read

- the passages of the six books, the combined map, the registers, the older record folder, the campaign guide and the control files as the T986 pull request leaves them
- the 495 findings and the results of both readings

## Files changed

- `.ai/control/PROJECT_STATUS.md`
- `.ai/control/handoff_ledger.jsonl`
- `.ai/control/roadmap_events.jsonl`
- `.ai/handoffs/T987/handoff.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/atlas_candidate_feed.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Eccl/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Isa/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Job/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Prov/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Ps/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Song/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/frontier_escalation_queue.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/low_confidence_register.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/final_review_2026-12-31.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/lower_severity_findings_2027-01-01.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/lower_severity_findings_2027-01/Eccl/text_changes.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/lower_severity_findings_2027-01/Isa/text_changes.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/lower_severity_findings_2027-01/Job/text_changes.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/lower_severity_findings_2027-01/MANIFEST.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/lower_severity_findings_2027-01/Prov/text_changes.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/lower_severity_findings_2027-01/Ps/text_changes.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/lower_severity_findings_2027-01/README.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/lower_severity_findings_2027-01/Song/text_changes.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/lower_severity_findings_2027-01/closing_record.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/old_review_notes_2026-12/MANIFEST.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/old_review_notes_2026-12/README.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/whole_bible_chunk_map.jsonl`
- `.ai/tasks/T987.task.yaml`
- `ROADMAP_STATE.yaml`
- `docs/bible-chunking-campaign/README.md`

## Decisions made

- 377 of 495 findings led to a correction, in 254 passages of Job, Psalms, Proverbs, Ecclesiastes, Song of Songs and Isaiah.
- 85 source labels in 44 Isaiah passages named the English text for a mark that stands in the Hebrew text. They now name the Hebrew text. 30 of those passages have no other change.
- In all, 452 fields in 284 passages change.
- 74 were already settled, 13 were wrong, and 31 leave the text as it is after a second reading.
- No verse division, confidence label or passage count changes.
- The campaign guide says how the end-of-campaign review was done and what its limits are, names the newer receipts, links the standard for hard questions and warns about one misleading field.

## Validation run

- The repository's own checks (`scripts/validate_all.py`, 139 checks) on a full copy of `main` at 163bd9fc540d, before and after this change: 135 pass in both, and the same four fail in both, in a copy without git and without some record folders.
- The campaign's checks for the six books (43 checks): 7 pass in both and the same 36 fail in both, for older reasons that this change does not touch (a review-packet file that does not exist on main for these books, older registers without some later fields, and the combined map's allowed-book list).
- The whole test suite (235 test files), before and after: 191 pass in both and the same 44 fail in both, in a copy without git and without generated data. No test fails that passed before.
- The repeated-wording count (runs of seven words shared by ten or more decisions, all fields): none is new in the six books.
- Not run before the pull request: the automatic checks on GitHub.

## Known risks

- All readers were models from one company. Their agreement counts as one voice.
- The readers saw the old finding and the record's own reasons. This was not a blind reading.
- No human expert has reviewed the text.
- Statements about paragraph marks and about written and read forms (ketiv and qere) were checked against the Hebrew files in this project, not against a manuscript.
- The corrected wording has not been read by readers who work apart from this project's own notes. Three readers who did not write the corrections compared old and new text. Small faults they found were fixed after that, and the fixes were then checked by script.

## Open questions

- None from this task.

## Next agent instruction

Merge this pull request once its checks pass.
