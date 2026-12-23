# Task Handoff

## Task

- task_id: T974
- title: M8 desktop lane - chunk Mark under the lean process with two full readers
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude (writer claude-opus-5-5; blind full readers claude-fable-5-2 and claude-sonnet-5-5; judge claude-fable-5-2; confirm, record, find-test and bare-text readers claude-sonnet-5-5)
- mode: build
- stage: final
- updated_at: 2026-12-23T19:50:44+00:00
- handoff_id: 897a15f34f728a77

## Files read

- `.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`, `data/raw/bible/eng-web/usfm/eng-web_usfm.zip` (read-only)

## Files changed

- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Mark.md`, `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Mark/` (597 files, listed with digests in `CARRY_LIST.v1.json`)
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Mark/chunks.jsonl` (121 passages), `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/Mark_lean_close.json`, `marathon_progress.yaml`, `model_manifest.yaml`
- `.ai/tasks/T974.task.yaml`, `.ai/handoffs/T974/handoff.md`, `ROADMAP_STATE.yaml`, `.ai/control/roadmap_events.jsonl`, `.ai/control/PROJECT_STATUS.md`, `.ai/control/handoff_ledger.jsonl`

## Decisions made

- 121 passages over all 678 WEB verses: 29 high confidence, 64 medium, 27 medium-low and 1 low (6:30).
- Claude Opus 5.5 wrote the book in 11 parts. Claude Fable 5.2 and Claude Sonnet 5.5 each read all of it without seeing each other's work.
- They differed on two boundaries. The Fable judge joined 11:1-7 and 11:8-11 and divided 13:1-4 after 13:2. No other boundary moved.
- 16:9-20 is graded on boundary evidence like any other row, with its bracket note, and kept as one parent section, as Lowell decided on 2026-12-14.
- Every hard decision is in `sp_durable/Mark/disputes.json`, and in plain English in `sp_durable/Mark/DISPUTES_Mark.md`.
- The grammatical parsing quoted from MorphGNT carries its CC BY-SA credit in `sp_durable/Mark/NOTES.md`, as Lowell decided on 2026-12-21.
- Many of the files hold the local Windows account name in folder paths. Lowell agreed to that on 2026-12-22.

## Validation run

- command: `lean_close_book.py --book Mark --lane desktop --close`, in a plain copy of `main` at 106ffe8d5ccd
- result: 22/22 gates
- the closer met 22 of 22 gates in a plain copy of `main` plus these files
- two fresh readers passed all 92 rows they were given: the 64 that were changed, their neighbours, and any row where a change was refused
- four fresh Sonnet readers read the decision record in two rounds. All four gave the write-up the verdict "fail", and none called a boundary wrong. The 61 faults of round one were corrected. Of the 59 findings of round two, 12 were followed and 47 were not, each with its reason in `decision_trail/trail_reader_test.v1.json`
- two newcomers were given only the index and asked for the hardest decision (6:30). The first needed four steps, one more than allowed, because its brief gave it one file more. The second needed three. Both tries are on file
- a new reader divided the whole book from bare text (no chapters, no capitals, no plan, none of our rows). It drew 89 of our 120 breaks, leaned against 9 and did not draw 22. No row changed
- the decision-trail check, a script that is not on `main` yet, reports no gap
- Mark's checking scripts were run in a copy of `main` plus these files: `mark_lib.py` (32 checks), `_test_marks_tools_mark.py` (1,561), `_test_tools_mark.py`, `citation_sweep.py` and `run_validator_suite.py` pass
- `check_marks.py` stops on two rows, 13:24-27 and 16:19-20. Both were read against the paragraph marks, and what they say is right. Four further scripts don't run from the repository alone; `NOTES.md` names them and says why
- failures: none

## Known risks

- Agreement at breaks that the two full readers had been shown is not independent: 76 of our 120 breaks had been named to one or both of them before they marked that part. Counting the bare-text reader, 99 of 120 breaks were drawn by a reader whose papers had not named them. The other 21 rest on our own reasons; `NOTES.md` lists them.
- Every writer, reader and judge is a Claude model, and the bare-text reader is the same model as one of the two full readers.
- The Sonnet full reader asked for no factual change and left most rows without a note, so it is weak evidence on facts. `NOTES.md` says what answers for the gap.
- The word files built from the lexicons and the reading packets are not carried here; `CARRY_LIST.v1.json` names them and says why.

## Open questions

- The questions for the final review are in `sp_durable/Mark/fable_end_review/open_questions.v1.md` (points A to N) and `bare_text_reader.v1.md`: the 31 breaks the bare-text reader did not draw, and whether 8:10-8:13 should end at 8:12. They do not block this merge.

## Next agent instruction

Merge this pull request. Luke, Matthew and Acts follow in the desktop lane; make a new copy of `main` for each close.
