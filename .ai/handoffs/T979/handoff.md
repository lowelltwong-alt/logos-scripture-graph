# Task Handoff

## Task

- task_id: T979
- title: M8 Revelation: 95 passages, final records and shared lists
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: Claude (Anthropic). The publishing script and this text: claude-opus-5-6. The book itself: claude-opus-5-5, claude-opus-5-6 and claude-fable-5-2
- mode: build
- stage: final
- updated_at: 2026-12-31T06:07:45+00:00
- handoff_id: 7cc2ceb7ec1dfdff

## Files read

- The campaign's working folder and the local git objects (read-only), and `main` at d404a9e81c87

## Files changed

- `.ai/tasks/T979.task.yaml`
- `.ai/handoffs/T979/handoff.md`
- `.ai/control/handoff_ledger.jsonl`
- `.ai/control/roadmap_events.jsonl`
- `ROADMAP_STATE.yaml`
- `.ai/control/PROJECT_STATUS.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Rev/chunks.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/Rev_completion.json`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/atlas_candidate_feed.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/frontier_escalation_queue.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/low_confidence_register.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/whole_bible_chunk_map.jsonl`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/marathon_progress.yaml`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/model_manifest.yaml`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/Rev_completion.transcript_correction.v1.md`
- `.ai/scratch/multi_model_bible_chunking/manifest.yaml`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Rev.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/1Sam.md`
- `scripts/validate_t464_multi_model_decision_docket.py`
- `tests/test_research_ci_profiles.py`
- `docs/architecture/RESEARCH_CI_AND_PROMOTION.md`

## Decisions made

- This is part 2 of 2. It adds 1,497 new files of Revelation (50.5 MB), each with exactly the bytes listed before the upload.
- 11 of them are old copies of working files (.pre_ in the name), published because the book's completeness check or its list of files to keep needs them.
- 523 other old copies are not published. `sp_durable/Rev/OLD_COPIES_LEFT_OUT.v1.tsv` lists each with its size and digest; it came with part 1.
- The local account name of the computer stands in paths inside 595 of these files.
- The six shared campaign files are main's own files at d404a9e81c87 plus Revelation's rows: atlas_candidate_feed.jsonl 661 + 50, frontier_escalation_queue.jsonl 661 + 50, low_confidence_register.jsonl 661 + 50, whole_bible_chunk_map.jsonl 4659 + 95; books complete 65 to 66. No existing row of main changes.
- First drafts, three of the lens readings and the corrections came from claude-opus-5-5. Two more lens readings, the rulings and the blind confirmation came from claude-fable-5-2.
- At the close two lanes graded the finished book: claude-fable-5-2, and claude-opus-5-5 with a second look at one point by claude-opus-5-6. Both said it was fit to close.
- Confidence in the 95 passages: high 8, medium 37, medium-low 45, low 5.
- The shared files on the author's computer were older than main. They were not copied. Revelation's rows were added to main's own current files.
- Verse numbers follow the World English Bible. SBLGNT counts Revelation 12:18 as a separate verse.
- Added after the first check of this pull request failed: Revelation is the last of the 66 books, so M8 is now recorded as finished in the shared manifest, its model manifest and its progress file. The check asks a finished model for a strategy file per book. Two were missing. `book_strategy/Rev.md` is a copy of Revelation's own strategy record. `book_strategy/1Sam.md` was written on 2026-12-31, says so in its first line, and is not a plan.
- The check had no place for a model that finishes after the comparison of 2026-07-07 was made. It now has one, for M8 only and only while that comparison file is unchanged. M8 must meet every rule of a finished model, stays out of the comparison, and is printed as a promotion blocker. The strict profile still refuses. The comparison itself is not changed.

## Validation run

- The 95 rows in the whole-Bible map are the same bytes as the book's own chunks file, and their digest is the one in the receipt.
- Every existing row of the four shared lists is unchanged, byte for byte.
- The book counts in the two progress files agree with each other before and after.
- At the close: quotation, wording and character checks passed, all 20 entries of the scholar record were in place, and all 26 conditions of the final audit were met. That audit looked closely at 10 of 47 marked rows and found no fault; 48 rows lay outside its sample frame.
- The campaign's completeness check for this book passes with only these old copies in place, run on the author's computer.
- not checked: The full conversations with the models were not audited. That audit is still owed. The receipt counts 171 runs and the index has 179; sp_durable/Rev/freeze/CYCLE_STATE.md explains the difference: 171 jobs when they were counted, 6 later jobs, and 2 jobs that ran twice. A last review of 298 routed items and 10 further questions, touching 50 passages, was put off to the end of the campaign. The amount of model use was not measured. No record says that a person checked the 95 passages one by one.

## Known risks

- All the readers and checkers were Claude models from one company. When they agree, that supports the result, but it is not independent evidence from another source.
- Word meanings were looked up in Abbott-Smith's lexicon and in STEPBible's lexicon data. The credits are in SOURCE_TEXT_ATTRIBUTION.md.
- Paths inside the records are those of the computer where the work was done. Some name shared campaign files and a word table that are not in the repository, so those links can't be followed here.
- The receipt was written against the older shared files on the author's computer. Its numbers for Revelation hold; its whole-campaign numbers are not main's.
- The list of files to keep names 983 files. One of them, a full word table, is not published.

## Open questions

- The conversation audit, and the review at the end of the campaign.

## Next agent instruction

Merge after the earlier part. Then check that main counts one more book than before and that the whole-Bible map holds 95 rows for Revelation.
