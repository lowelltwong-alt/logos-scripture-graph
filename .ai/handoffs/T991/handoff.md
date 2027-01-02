# Task Handoff

## Task

- task_id: T991
- title: M8 changes of January 2027 at hard passages in 37 published books
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude (texts written by Claude Opus, read by Claude Sonnet)
- mode: build
- stage: final
- updated_at: 2027-01-02T00:43:01Z
- handoff_id: 93744d4b6bc0b99c

## Files read

- the 37 rows files on `main` at 4d19777c4ffc, the map and the three registers, `data/raw/bible/eng-web/usfm/eng-web_usfm.zip` (read-only)

## Files changed

- 37 files `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/<Book>/chunks.jsonl`: Gen, Exod, Lev, Num, Deut, Josh, Judg, 1Sam, 1Kgs, Ezra, Job, Ps, Prov, Song, Isa, Jer, Lam, Ezek, Dan, Hab, Hag, Zech, Mark, John, Acts, Rom, 1Cor, 2Cor, Eph, 1Tim, 2Tim, Heb, Jas, 1Pet, 2Pet, Jude, Rev
- `.ai/scratch/multi_model_bible_chunking/M8_fable/whole_bible_chunk_map.jsonl`, `.ai/scratch/multi_model_bible_chunking/M8_fable/low_confidence_register.jsonl`, `.ai/scratch/multi_model_bible_chunking/M8_fable/frontier_escalation_queue.jsonl`, `.ai/scratch/multi_model_bible_chunking/M8_fable/atlas_candidate_feed.jsonl`, `.ai/scratch/multi_model_bible_chunking/M8_fable/checks/scripture_wording_places.json`
- 10 files under `.ai/scratch/multi_model_bible_chunking/M8_fable/reviews/`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/hard_passages_2027-01/` (new), `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/language_review_repair_2027-01-01_hard_passages.json` (new)
- `docs/bible-chunking-campaign/README.md`: only the counted figures, by its own script
- `.ai/tasks/T991.task.yaml`, `.ai/handoffs/T991/handoff.md`, `ROADMAP_STATE.yaml`, `.ai/control/roadmap_events.jsonl`, `.ai/control/PROJECT_STATUS.md`, `.ai/control/handoff_ledger.jsonl`

## Decisions made

- A row that kept its verses keeps its id. A row whose verses changed gets a new id, and the old id is never used again.
- A break that falls inside a verse is stored with whole verses, and the divided verse is counted once, with the later passage. span_note in each of the two rows says which words are its own.
- Shared files were changed only in the lines of retired, new and changed rows. Their older faults were listed, not mended.
- Older receipts, close records and the records of the earlier repairs were not changed. A new receipt and a new crosswalk carry the change.
- A live pointer to a retired id was led through the crosswalk. A record of the past keeps the old id. Every place is listed in `retired_ids_still_named.json`.
- The older review packets of retired passages were moved whole to the record folder. No review packet was written for a new passage, because no such review was made.
- 35 books have no lines in the map and the registers; none were added.
- 37 kept rows had a stored checksum that did not fit the row; the finished rows hold the right one, and each is listed.

## Validation run

- command: the checks of the repair tool, on the built files against `main` at 4d19777c4ffc
- result: passed; every changed line belongs to a listed row. Every verse is covered, in order, except for a fault that was there before in Romans, listed in `older_faults_left.json`. In the changed books, 10 passages begin or end inside a verse (`W2-011`, `W2-012`, `M8-John-169`, `M8-John-170`, `M8-Acts-155`, `M8-Acts-156`, `M8-2Pet-010`, `M8-2Pet-011`, `M8-Rev-097`, `M8-Rev-098`). The `span` field holds whole verses, each counted once; `span_note` in each row says which words are its own.
- The automatic wording check, on a full copy of `main` at 4d19777c4ffc with this change: 251 files and 610,462 values read, no doubtful wording found outside the 164 listed places.
- The repository's own checks (134 run one by one): 130 pass before and after. The same four fail in both, in a copy without git and without some record folders.
- The campaign's checks for all books (260 checks, run with the Bible text): 56 pass before and after. The same 204 fail in both, for older reasons. In fourteen of the books some of these older messages now name new or changed passages too, for example where a book never had a list of its lower-rated passages, or where an older review paper was made for an earlier text of a passage.
- The whole test suite: 236 test files. 190 pass before and after. The same 46 fail in both, in a copy without git and without generated data. No test fails that passed before.
- Faults planted on purpose: 41 tests, 40 of them caught or passed as they should, none failed. One could not be tried, because this change has no case of that kind.
- The campaign's check for repeated wording passes for Genesis, the book with the most new passages. In the two fields that give our reasons, three runs of seven words now stand in ten or more passages of a book and did not before: two are the Bible's own words "this is the history of the generations of", and one is the label of a source in Isaiah.

## Known risks

- No person has read these rows. One model (Claude Opus) wrote the texts and a second model (Claude Sonnet) read them. Both come from the same maker, so they may share the same mistakes.
- Two readers who worked apart from each other, and a judge where they differed, read each of these places in the original language before the change. The finished new passages have not yet had their own reading by two such readers. That is planned for after January 4, 2027.
- Of the 93 new passages, 0 have high confidence, 60 medium, 32 medium-low and 1 low. Those on the last two levels are close calls; they are listed in `rows_to_read_first.json`.
- 19 new passages have a higher confidence than any passage they replace. The rating is about where the passage begins and ends. Those limits are new, and the rating follows what the two readers and the judge found there.
- The record of approval in the rows is about the changes of verses. The owner also approved adding the notes, from a list of the places, and has not read their finished wording. A few sentences in neighbouring passages were corrected because an approved change had made them untrue. At 70 places the judge favoured another division, at six of them strongly, and the owner kept ours; the note at each place says so. `<Book>/text_changes.json` gives the old and the new text of each, without a reason for each.
- 10 of the changed books have review packets of an older kind. A packet names the row it judged by a fingerprint. In these books, 34 new passages have no packet, and 8 kept passages have packets for the wording before this change. By the packets, the older packet check cannot pass for any of these 10 books, and it could not pass for any of them before this change either. No packet was written to make it pass, because nobody has made those reviews.
- 2 notes on how passages relate (`decision_relations.jsonl`) now point to the passage that stands there today. The words of the note were left, and describe the older passage.

## Open questions

- The two-reader review of the new passages, planned for after January 4, 2027. The older packet check could not pass for these 10 books before this change, and reviews of the new passages alone will not change that.
- Whether to rebuild the whole-Bible map from the rows files. That would mend 655 older faults and add the books it lacks.

## Next agent instruction

When an older file names an id that is no longer in the rows, follow it in the order that `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/hard_passages_2027-01/README.md` gives under "Following an old id". Read `rows_to_read_first.json` first if a person is going to review the new passages.
