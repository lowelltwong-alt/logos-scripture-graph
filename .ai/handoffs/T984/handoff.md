# Task Handoff

## Task

- task_id: T984
- title: M8 campaign page - corrections made, and the standard for hard questions
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2027-01-01T00:11:40Z
- handoff_id: 228a78f5bacae268

## Files read

- the campaign page and the control files on `main` at 7675535b92cd

## Files changed

- `docs/bible-chunking-campaign/README.md` (two sentences), `docs/bible-chunking-campaign/HARD_QUESTION_STANDARD.md` (new)
- `.ai/tasks/T984.task.yaml`, `.ai/handoffs/T984/handoff.md`, `ROADMAP_STATE.yaml`, `.ai/control/roadmap_events.jsonl`, `.ai/control/PROJECT_STATUS.md`, `.ai/control/handoff_ledger.jsonl`

## Decisions made

- The owner approved both changes on 2026-12-31.
- The owner accepted the whole-campaign reading of 2026-12-30 and 2026-12-31 as the end-of-campaign review, with two limits: its readers could see the campaign's own reasons, and every reader was a model from one company. The page's own paragraph about that review is unchanged.
- The public copy of the standard says "the project owner" and leaves out where else it was sent.

## Validation run

- `scripts/validate_all.py --research-ci` on a full copy of `main` at 7675535b92cd, before and after this change: the output is the same except that one more handoff file is counted (192 instead of 191). The same four checks fail in both, in a copy without git and without some record folders: validate_dad_transport_contract, validate_parallel_execution_safety, validate_t464_multi_model_decision_docket, validate_whole_bible_candidate_workflow.
- `scripts/generate_data_map.py --check`: current, before and after.
- `tests/test_refresh_campaign_status_repair.py`: 3 passed, before and after.
- Not run before the pull request: the automatic checks on GitHub, the whole test suite, and the checks that need generated data or git.

## Known risks

- No human expert has reviewed the text of the records.
- Two fresh readers have not yet read the passages made new in the two repairs.
- The campaign page does not link to the new standard, because only two sentences of it were approved for change.

## Open questions

- None.

## Next agent instruction

Merge this pull request once its checks pass.
