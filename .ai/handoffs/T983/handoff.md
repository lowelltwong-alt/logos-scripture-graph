# Task Handoff

## Task

- task_id: T983
- title: M8 follow-up corrections to 65 published books of December 2026
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude (texts written by Claude Opus, read by Claude Sonnet)
- mode: build
- stage: final
- updated_at: 2026-12-31T23:11:39Z
- handoff_id: b1c527cf691b9cb7

## Files read

- the 65 rows files on `main` at f0cc7a570294, the map and the three registers, `data/raw/bible/eng-web/usfm/eng-web_usfm.zip` (read-only)

## Files changed

- 65 files `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/<Book>/chunks.jsonl`: Gen, Exod, Lev, Num, Deut, Josh, Judg, Ruth, 1Sam, 2Sam, 1Kgs, 2Kgs, 1Chr, 2Chr, Ezra, Neh, Esth, Job, Ps, Prov, Eccl, Song, Isa, Jer, Lam, Ezek, Dan, Hos, Joel, Amos, Obad, Jonah, Mic, Hab, Zeph, Hag, Zech, Mal, Matt, Mark, Luke, John, Acts, Rom, 1Cor, 2Cor, Gal, Eph, Phil, Col, 1Thess, 2Thess, 1Tim, 2Tim, Titus, Phlm, Heb, Jas, 1Pet, 2Pet, 1John, 2John, 3John, Jude, Rev
- `.ai/scratch/multi_model_bible_chunking/M8_fable/whole_bible_chunk_map.jsonl`, `.ai/scratch/multi_model_bible_chunking/M8_fable/low_confidence_register.jsonl`, `.ai/scratch/multi_model_bible_chunking/M8_fable/frontier_escalation_queue.jsonl`, `.ai/scratch/multi_model_bible_chunking/M8_fable/atlas_candidate_feed.jsonl`
- 9 files under `.ai/scratch/multi_model_bible_chunking/M8_fable/reviews/`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/follow_up_corrections_2026-12/` (new), `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/language_review_repair_2026-12-31.json` (new)
- `docs/bible-chunking-campaign/README.md`: only the counted figures, by its own script
- `.ai/tasks/T983.task.yaml`, `.ai/handoffs/T983/handoff.md`, `ROADMAP_STATE.yaml`, `.ai/control/roadmap_events.jsonl`, `.ai/control/PROJECT_STATUS.md`, `.ai/control/handoff_ledger.jsonl`

## Decisions made

- A row that kept its verses keeps its id. A row whose verses changed gets a new id, and the old id is never used again.
- Shared files were changed only in the lines of retired, new and changed rows. Their older faults were listed, not mended.
- Older receipts, close records and the record of the first repair were not changed. A new receipt and a second crosswalk carry the change.
- A live pointer to a retired id was led through the crosswalk. A record of the past keeps the old id. Every place is listed in `retired_ids_still_named.json`.
- The older review packets of retired passages were moved whole to the record folder. No review packet was written for a new passage, because no such review was made.
- 35 books have no lines in the map and the registers; none were added.

## Validation run

- command: the checks of the repair tool, on the built files against `main` at f0cc7a570294
- result: passed; every changed line belongs to a listed row. Every verse is covered, in order, except for a fault that was there before in Romans, listed in `older_faults_left.json`. The break inside 1 Chronicles (`M8-1Chr-152` and `M8-1Chr-153`) falls within a verse. The `span` field holds whole verses, each counted once; `span_note` in each row says which words are its own.
- Repository checks (validate_all), run one by one on a plain copy of main and on the same copy with these corrections laid on: 135 of 139 pass in both. The same four fail in both. Two need a Git folder, which the copy is not (validate_dad_transport_contract, validate_parallel_execution_safety). Two need files that are not in the copy (validate_t464_multi_model_decision_docket, validate_whole_bible_candidate_workflow).
- M8's own checks: 97 of 456 pass on main and 93 pass with the corrections. The four that newly fail are the review coverage checks for Exodus and Ruth. Their old review packets no longer match the corrected text. The other checks that fail here also fail on main.
- Test files (pytest): the 117 that concern the changed files were run on main and with the corrections. 75 pass and the same 42 fail in both. With the corrections the other 118 were run too, and 115 pass. Two of the other three also fail on main (test_dad_transport_contract.py, test_whole_bible_replay_evidence_v2.py). The third, test_whole_bible_b01_controller_r8.py, does not use these records and depends on the clock: it fails when two steps fall in different seconds. It passed on main, and passed three more times on each copy.
- The program that builds this change was tested with planted faults: 35 tests ran and all passed. One test was skipped, because the case it needs (one verse stored in two passages) no longer occurs.
- A separate checking program, which shares no code with the program that builds this change, read the finished files and reported no faults. In each of the 65 changed books, every verse that has words in the World English Bible is in exactly one passage. Romans 16:25 is in none, because that translation prints those words at 14:24-26 and leaves 16:25 empty.
- Another script compared every field of every kept passage with main. Every changed text is listed in text_changes.json. The only changes not listed are running numbers and stored checksums. 3,328 kept passages are unchanged to the byte.
- A second model read the corrected texts and its findings were judged, and those that held were fixed. Texts written after that reading were then read again by the same second model: 44 items, 14 findings, all fixed, and the 13 passages reworded for those findings were read once more with no findings. One sentence in 11 Deuteronomy notes was then shortened, because M8's own check for repeated wording failed on it. The same model read those 11 sentences with no findings.
- Limits of that reading: counts taken over a whole book, accents, paragraph marks, written-and-read variants and dictionary numbers were mostly not rechecked, and outside sources named in the notes were not opened.
- Not checked: whether each correction would convince a scholar outside this project. No person has read them all.

## Known risks

- No person has read these rows. One model (Claude Opus) wrote the texts and a second model (Claude Sonnet) read them. Both come from the same maker, so they may share the same mistakes.
- The project's review by two readers who work apart from each other has not been made for the new passages. It is planned for after January 4, 2027.
- Of the 31 new passages, 5 have high confidence, 21 medium, 4 medium-low and 1 low. Those on the last two levels are close calls; they are listed in `rows_to_read_first.json`.
- The record of approval in the rows is about the changes of verses. The corrected statements, references and notes carry no approval of their own. `<Book>/text_changes.json` gives the old and the new text of each, without a reason for each.
- 48 sentences in the registers still repeat a wording that was corrected in the row. The row is right. They are listed in `older_faults_left.json`.
- 17 of the changed books have review packets of an older kind. A packet names the row it judged by a fingerprint. In these books, 15 new passages have no packet, and 904 kept passages have packets for the wording before this change. By the packets, the older packet check cannot pass for 17 books; for 15 of them it could not before either. New among them: Exodus and Ruth. No packet was written to make it pass, because nobody has made those reviews.
- 2 notes on how passages relate (`decision_relations.jsonl`) now point to the passage that stands there today. The words of the note were left, and describe the older passage.

## Open questions

- The two-reader review of the new passages, planned for after January 4, 2027. Until such reviews exist, the older packet check cannot pass for 17 books.
- Whether to rebuild the whole-Bible map from the rows files. That would mend 690 older faults and add the books it lacks.

## Next agent instruction

When an older file names an id that is no longer in the rows, use `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/language_review_2026-12/<Book>/crosswalk.json` first and then `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/campaign/follow_up_corrections_2026-12/<Book>/crosswalk.json`. Read `rows_to_read_first.json` first if a person is going to review the new passages.
