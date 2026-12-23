# Task Handoff

## Task

- task_id: T970
- title: M8 - move Heb, Rev, Matt, Mark, Luke and Acts from the cloud lanes to the desktop track
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2026-12-09T20:41:12+00:00
- handoff_id: f8ceb7516827ad3b

## Files read

- `.ai/scratch/multi_model_bible_chunking/M8_fable/checks/lean_close_book.py` (LANES, refresh_progress)
- `.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md` ("Two parallel lanes")
- `.ai/scratch/multi_model_bible_chunking/M8_fable/marathon_progress.yaml`
- `docs/decisions/OWNER_DECISIONS_2026-12-09.md`
- `.ai/handoffs/README.md`, `.ai/tasks/T851.task.yaml` (conventions)

## Files changed

- `.ai/scratch/multi_model_bible_chunking/M8_fable/checks/lean_close_book.py`: LANES drops Heb and Rev (lane A) and Matt, Mark, Luke and Acts (lane B). New `DESKTOP_TRACK` list names the six books.
- `.ai/scratch/multi_model_bible_chunking/M8_fable/marathon_progress.yaml`: lane lists match the new LANES.
- `.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`: lane section now names the desktop track.
- `docs/decisions/OWNER_DECISIONS_2026-12-09.md`: section 5 records the decision.
- `.ai/tasks/T970.task.yaml`, `.ai/handoffs/T970/handoff.md`, `.ai/control/handoff_ledger.jsonl`.

## Decisions made

- The owner said yes in the project chat on 2026-12-09 at 20:36 UTC to the reconciliation plan. Desktop M8 sessions keep Heb, Rev, Matt, Mark, Luke and Acts. The desktop Romans run was stopped because Romans closed on `main` in PR #211.
- The unpushed desktop Revelation Phase 0 commit `9e4075ad` is backed up on GitHub as `claude/t970-m8-rev-local-checkpoint`. That branch is a backup and is not meant to be merged.
- Audit finding: the remote `scratch/t423-m8-fable` branch (`25f6deac`) has nothing that isn't already on `main`. The only two files that differ are `marathon_progress.yaml` and `model_manifest.yaml`, and `main` holds the newer versions of both.

## Validation run

- command: `python checks/lean_close_book.py --refresh-progress` (in a temporary clone of `main`)
- result: The lane lists it wrote were byte-for-byte the same as the hand-edited ones, once line endings were normalised.
- failures: none. See Known risks for the line-ending issue.

## Known risks

- On Windows, `refresh_progress` and `sync_manifest_count` write their files with `Path.write_text` and no `newline=""`, so they produce CRLF line endings. The LF file was put back for this PR. A follow-up should pass `newline="\n"` in those writes.
- The desktop books still use the older process. Each one needs its own port PR, cut from `main`, that brings only `book_chunks/<Book>/` and `sp_durable/<Book>/`. Transcripts, shell_outputs, orchestrator_scratch and greek_substrate must stay out.

## Open questions

- none

## Next agent instruction

When a desktop book (Heb, Rev, Matt, Mark, Luke, Acts) closes in `C:/wt/logos-t423-m8-fable`, open a `claude/t9xx-m8-<book>-port` branch from `main`. Copy only that book's chunks and book folder, rerun `lean_close_book.py --refresh-progress`, normalise line endings to LF, and open one PR for that book. Lanes A and B must not start a book in `DESKTOP_TRACK`.
