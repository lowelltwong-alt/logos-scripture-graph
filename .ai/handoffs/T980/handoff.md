# Task Handoff

## Task

- task_id: T980
- title: M8 repair of 32 published books after the language review of December 2026
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude (rows written by Claude Opus, read by Claude Sonnet)
- mode: build
- stage: final
- updated_at: 2026-12-31T01:33:08+00:00
- handoff_id: c5f2d8736d668dd2

## Files read

- the 32 rows files on `main` at a1c42d04e3ff, the map and the three registers, `data/raw/bible/eng-web/usfm/eng-web_usfm.zip` (read-only)

## Files changed

- 32 files `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/<Book>/chunks.jsonl`: Gen, Lev, Num, Deut, Josh, Judg, 1Sam, 2Sam, 1Kgs, 2Kgs, 1Chr, 2Chr, Ezra, Neh, Esth, Job, Ps, Prov, Eccl, Song, Isa, Jer, Lam, Ezek, Dan, Hos, Joel, Mark, John, 1Cor, 2Cor, Jas
- `.ai/scratch/multi_model_bible_chunking/M8_fable/whole_bible_chunk_map.jsonl`, `.ai/scratch/multi_model_bible_chunking/M8_fable/low_confidence_register.jsonl`, `.ai/scratch/multi_model_bible_chunking/M8_fable/frontier_escalation_queue.jsonl`, `.ai/scratch/multi_model_bible_chunking/M8_fable/atlas_candidate_feed.jsonl`
- 25 files under `.ai/scratch/multi_model_bible_chunking/M8_fable/reviews/`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/language_review_2026-12/` (new), `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/language_review_repair_2026-12-30.json` (new)
- `.ai/tasks/T980.task.yaml`, `.ai/handoffs/T980/handoff.md`, `ROADMAP_STATE.yaml`, `.ai/control/roadmap_events.jsonl`, `.ai/control/PROJECT_STATUS.md`, `.ai/control/handoff_ledger.jsonl`

## Decisions made

- A row that kept its verses keeps its id. A row whose verses changed gets a new id, and the old id is never used again.
- Shared files were changed only in the lines of retired, new and changed rows. Their older faults were listed, not mended.
- Older receipts and close records say what was true on their day and were not changed. A new receipt and the crosswalk carry the change.
- The older review packets of retired passages were moved whole to the record folder. Packets whose passage changed only its running number got the new fingerprint, with the old one beside it. No review packet was written for a new passage, because no such review was made.
- 109 kept rows in Nehemiah, Esther and Job had a checksum that did not fit the row; the finished rows hold the right one, and each is listed.
- 34 books have no lines in the map and the registers; none were added.

## Validation run

- command: the checks of the repair tool, on the built files against `main` at a1c42d04e3ff
- result: passed; every changed line belongs to a listed row, and the verses of all 32 books are complete
- Run on a full copy of `main` at a1c42d04e3ff with these files in place, before and after:
- Repository gates: 135 of 139 pass, the same as on `main`. Repository tests that apply: 4 of 4 pass, the same as on `main`.
- Verse coverage: passes for all 32 books, as on `main`.
- Older packet check (`validate_book_review_coverage.py`): passed for 8 of these books on `main` (Gen, Lev, 1Sam, 2Sam, 1Kgs, 2Kgs, 1Chr, 2Chr) and now passes for none. The new and reworded passages have no packet of the older kind, and none was written to make the check pass.
- Repeated-phrase check (`anti_batch`), run with the Bible text it needs: passes for the same 13 books as on `main`. Run without that text it also stops at 2Chr, because the Bible's own words "years old when he began to reign" occur in ten decisions.
- Chunk map and book quality checks: fail for every one of these books on `main` and still fail.
- A separate source check, written by a second model that did not build this change: accepted the files, and refused all 53 copies with a planted fault.
- The builder's own tests: 51 of 51 bad inputs refused, 36 of 36 planted faults caught.
- Two second-model reviews read the change; the two small faults of the last one are corrected here.
- Not checked by a person who reads Hebrew, Aramaic or Greek. All readers and reviewers were Claude models.

## Known risks

- No person has read these rows. A model (Claude Opus) wrote them and a second model (Claude Sonnet) read them. Both come from the same maker, so they may share the same mistakes.
- Of the 246 new passages, 18 have high confidence, 141 medium, 77 medium-low and 10 low. The 87 on the last two levels are close calls; they are listed in `rows_to_read_first.json`.
- 57 of the 180 decision entries still have something open. Each says what.
- 6 new passages in 2 Corinthians, James, Mark and Psalms still carry the name of the model that wrote the row they came from, because part of that row was kept.
- None of the 246 new passages has a review packet of the older kind. 15 of the books had such packets; there, 107 new passages have none, 61 kept passages have a packet for their earlier wording, and 60 packets did not fit their row before this repair and 1 belonged to no row. 12 more that did not fit belong to passages now retired. The older packet check therefore does not pass for 15 books: Genesis, Leviticus, Numbers, Deuteronomy, Joshua, Judges, 1 Samuel, 2 Samuel, 1 Kings, 2 Kings, 1 Chronicles, 2 Chronicles, Ezra, Nehemiah and Esther. 7 of them did not pass before either: Numbers, Deuteronomy, Joshua, Judges, Ezra, Nehemiah and Esther. Run with `--require-final-artifacts`, the same check also reports for all 15 books that their closing check (`post_resolution_check_v2.json`) speaks of the earlier packets and does not list every present row. None of the 15 had those two reports before this repair. No packet was written to make it pass, and no closing check, because nobody has made those reviews. `<Book>/later_reviews.json` says who did read the new passages.

## Open questions

- Whether to have the new and the reworded passages reviewed in the form of the older review packets. Until then the packet check does not pass for 15 books.
- Whether to rebuild the whole-Bible map from the rows files. That would mend 702 older faults and add the books it lacks.
- Whether to refresh `docs/bible-chunking-campaign/README.md`, which shows the counts from before.

## Next agent instruction

Use `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/language_review_2026-12/<Book>/crosswalk.json` whenever an older file names an id that is no longer in the rows. Read `rows_to_read_first.json` first if a person is going to review the new passages.
