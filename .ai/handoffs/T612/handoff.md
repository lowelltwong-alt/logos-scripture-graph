# Task Handoff

## Task

- task_id: T612
- title: Refresh project status and triage campaign loose ends
- phase: phase_0
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2026-12-09T16:30:00+00:00

## Files read

- AI_FRONT_DOOR.md, CLAUDE.md, .ai/control/PROJECT_STATUS.md, ROADMAP_STATE.yaml
- docs/bible-chunking-campaign/README.md and refresh_campaign_status.py
- docs/architecture/M9_BOOK_INDEX.md
- M8_fable: CURRENT_STATE.v1.json, receipts/Job_completion.json, receipts/OW2_repairs_Job.v1.json,
  book_chunks/Job/chunks.jsonl, SOURCE_TEXT_ATTRIBUTION.md, orchestration learning log L-0017
- data/raw/bible/eng-web/source_manifest.yaml (read only)
- PR 203 head (read only): receipts/John_completion.json, sp_durable/John close notes

## Files changed

- .ai/control/PROJECT_STATUS.md (header + dated T612 entry)
- docs/bible-chunking-campaign/refresh_campaign_status.py (post-close repair receipts)
- tests/test_refresh_campaign_status_repair.py (new)
- ROADMAP_STATE.yaml, .ai/control/roadmap_events.jsonl, .ai/tasks/T612.task.yaml, this handoff

## Decisions made

- Job 193 vs 194 is a reporting artifact: the OW-2 repair retired M8-Job-093 after close.
  The historical completion receipt stays unmodified; the refresher now trusts a repair
  receipt only when its post_sha256 pins the current chunk file.
- docs/bible-chunking-campaign/README.md was NOT regenerated because PR 203 edits it;
  regenerate after PR 203 merges.
- No file under .ai/scratch/ touched (M8 orchestration lane owns it).

## Validation run

- command: python scripts/validate_all.py (strict) and --research-ci
- result: fails only on validate_t464_multi_model_decision_docket.py (strict) and
  validate_whole_bible_candidate_workflow.py (stale M7 model_manifest digest); both fail
  identically on clean origin/main 10ec003e, so they are pre-existing.
- command: python -m pytest -q tests/test_refresh_campaign_status_repair.py -> 3 passed.
  Unprofiled full pytest cannot collect in this container (archived Hosea inputs and
  Windows-only fixtures absent); CI runs scripts/run_profiled_pytest.py.

## Known risks

- The two pre-existing validator failures may block CI on this PR as on main.

## Open questions (owner)

- Run a transcript census for John on the orchestration workstation, or waive the audit.
- Confirm WEB terms (public domain + eBible.org trademark notice) for publication.

## Next agent instruction

After PR 203 merges, run `python -B docs/bible-chunking-campaign/refresh_campaign_status.py`,
check that it reports 0 warnings and 29/66, and commit the README status block.

---

## Handoff refresh: final

- agent_name: claude
- mode: 
- updated_at: 2026-12-09T16:02:20+00:00
- handoff_id: 1d4e4a7308eaec29
