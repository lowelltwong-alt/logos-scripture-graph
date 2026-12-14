# Task Handoff

## Task

- task_id: T972
- title: M8 desktop lane - chunk Hebrews under the lean process with two blind readers
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude (writer claude-opus-5-5; blind full readers claude-fable-5-2 and claude-sonnet-5-5; confirm and record readers claude-sonnet-5-5)
- mode: build
- stage: final
- updated_at: 2026-12-14T19:16:47+00:00
- handoff_id: 3ace25c433a7894b

## Files read

- `.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`, `data/raw/bible/eng-web/usfm/eng-web_usfm.zip` (read-only)

## Files changed

- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_strategy/Heb.md`, `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/` (527 files, listed with digests in `CARRY_LIST.v1.json`)
- `.ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/Heb/chunks.jsonl` (63 passages), `.ai/scratch/multi_model_bible_chunking/M8_fable/receipts/Heb_lean_close.json`, `marathon_progress.yaml`, `model_manifest.yaml`
- `.ai/tasks/T972.task.yaml`, `.ai/handoffs/T972/handoff.md`, `ROADMAP_STATE.yaml`, `.ai/control/roadmap_events.jsonl`, `.ai/control/PROJECT_STATUS.md`, `.ai/control/handoff_ledger.jsonl`

## Decisions made

- 63 passages over all 303 verses: 3 high confidence, 33 medium, 26 medium-low and 1 low (13:10-13:17).
- Claude Opus 5.5 wrote the book in 8 parts. Claude Fable 5.2 and Claude Sonnet 5.5 each read all of it without seeing each other's work.
- The reviews changed wording and labels in 24 of the 63 rows and one confidence grade. No boundary moved, and neither reader asked to move one.
- Both confirm readers' own verdicts were "fail", for labels and not for boundaries. The joined "pass" means that every changed row and its neighbours were found true in their final form. 13 label points wait for the final Fable review.
- Every hard decision is in `sp_durable/Heb/disputes.json`, and in plain English in `sp_durable/Heb/DISPUTES_Heb.md`.
- 28 words that the two Greek editions parse differently are answered one by one. One boundary question rests on such a word in part: 11:8-11:12, where the Byzantine text makes Sarah the subject at 11:11.
- The owner approved on 2026-12-14 that these files may be published with a local folder path in them.

## Validation run

- command: `lean_close_book.py --book Heb --lane desktop --close`, in a plain copy of `main` at c92deab51e55
- result: 22/22 gates
- a fresh Sonnet reader graded the reason of all 47 hard decisions and a sample of the rest: all real. It found 4 false entries and 8 incomplete ones in the record, and they were corrected, each change tied to its finding
- another reader, given only the index, found the hardest decision and its reason in 3 steps. An earlier try failed because the index ranked decisions wrongly; that was fixed, and both tries are on file
- the decision-trail check (version 1, not on `main` yet) reports no gap
- failures: none

## Known risks

- The questions for the final review are listed in `sp_durable/Heb/NOTES.md` and `DISPUTES_Heb.md`. The closest calls are 13:10-13:17, 11:40/12:1 against 12:3/12:4, and 2:10-2:18 as one passage or two.
- The model that served each worker was not recorded, so the worker list gives the model ordered at launch.
- The Greek and parsing source files are not carried here; the record names them.

## Open questions

- none

## Next agent instruction

Merge this pull request. Luke, Mark, Matthew and Acts follow in the desktop lane; make a new copy of `main` for each close.
