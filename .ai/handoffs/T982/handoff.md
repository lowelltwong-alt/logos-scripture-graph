# Task Handoff

## Task

- task_id: T982
- title: M8 desktop lane - refresh the Bible chunking campaign page
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2026-12-31T19:08:19+00:00
- handoff_id: 9978ff4c8d4b89cc

## Files read

- the campaign page, its script and the campaign's state files, rows and receipts on `main` at 831097769607

## Files changed

- `docs/bible-chunking-campaign/README.md`, `docs/bible-chunking-campaign/refresh_campaign_status.py`
- `.ai/tasks/T982.task.yaml`, `.ai/handoffs/T982/handoff.md`, `ROADMAP_STATE.yaml`, `.ai/control/roadmap_events.jsonl`, `.ai/control/PROJECT_STATUS.md`, `.ai/control/handoff_ledger.jsonl`

## Decisions made

- Refresh the page once (owner-approved).
- The page's counts come from the script. It reads each book's own rows file, because the whole-Bible map covers only 31 books.
- The page no longer calls `CURRENT_STATE.v1.json` live state: that file was generated on 2026-12-08.

## Validation run

- The script was run on a copy of `main` at 831097769607 with this change: 66/66 books, 5,929 rows, 0 warnings, and the page did not change.
- Planted faults (a wrong book count on the page, and a wrong count in the progress file) were put right or reported.
- `scripts/validate_all.py --research-ci` on that copy and on the same copy without this change printed the same error lines. The same four checks fail in both, in a copy without git and without some record folders: validate_dad_transport_contract, validate_parallel_execution_safety, validate_t464_multi_model_decision_docket, validate_whole_bible_candidate_workflow.
- The changed-file rule passed for the eight changed files.
- `tests/test_refresh_campaign_status_repair.py`: 3 passed.
- Not run: the automatic checks on GitHub, the whole test suite, and the checks that need generated data.


## Known risks

- No human expert has reviewed the text.
- 120 rows of Mark still carry `review_status: pending`, though the book has a lean close receipt. The page says so.
- The text outside the generated block is written by hand and can go out of date.
- A correction pull request is planned to follow; the counts may change with it.

## Open questions

- None.

## Next agent instruction

Merge this pull request once its checks pass. After a later change to the records, run the script again and reread the text outside the generated block.
