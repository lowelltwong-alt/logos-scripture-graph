# Task Handoff

## Task

- task_id: T900
- title: Make main CI green by running 66-book release gates as prefinal checks in everyday CI
- phase: phase_0
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: implement
- stage: start
- updated_at: 2026-12-09T18:14:35+00:00
- handoff_id: 8fd17b4c4ed3cedd

## Files read

- .github/workflows/validate.yml, scripts/validate_all.py, scripts/run_profiled_pytest.py
- scripts/validate_t464_multi_model_decision_docket.py, scripts/validate_whole_bible_candidate_workflow.py
- docs/architecture/RESEARCH_CI_AND_PROMOTION.md, tests/test_research_ci_profiles.py
- .ai/scratch/multi_model_bible_chunking/M8_fable/checks/lean_close_book.py, model_manifest.yaml, marathon_progress.yaml
- CI logs for main runs 48367314350 (75bcf4f0) and 48360159392 (f20cb9eb)

## Files changed

- scripts/validate_all.py: `ci_allows_research` picks strict only for promotion-sensitive paths
- tests/test_research_ci_profiles.py: profile-selection cases updated and extended
- M8_fable/checks/lean_close_book.py: `refresh_progress` also syncs model_manifest books_completed
- tests/test_m8_lean_process.py: regression test for the sync
- M8_fable/model_manifest.yaml: books_completed 29 -> 32 (matches marathon_progress after Romans, 2 Corinthians and Hosea)
- docs/architecture/RESEARCH_CI_AND_PROMOTION.md, ROADMAP_STATE.yaml, PROJECT_STATUS.md, roadmap_events.jsonl, T900 task

## Decisions made

- Root cause 1: main pushes and PRs that touch control-plane files (ROADMAP_STATE, PROJECT_STATUS, tasks, handoffs, AGENTS/CLAUDE.md) fell outside the research allowlist, so validate_all ran the strict profile. Strict makes `validate_t464_multi_model_decision_docket.py` and `validate_whole_bible_candidate_workflow.py` require complete 66-book M7 and M8 lanes, which cannot hold until the marathon ends. Strict pytest likewise fails on archived M7 Hosea helpers.
- Fix (owner pattern of 2026-12-09, as for the governance V3 doctrine check): everyday CI is prefinal; strict is the release gate (manual workflow run or `--require-generated-data`) and still applies automatically to diffs naming promotion, gold, release or registry, or touching data/canonical/ or eval/chunking_gold/.
- No validator was removed or loosened. Both profiles run the same gates; prefinal reports the 66-book prerequisites as PROMOTION BLOCKER lines and still fails on digest drift, invalid records and inconsistent lane state.
- Root cause 2: the Romans close (PR 211) moved marathon_progress to 30 but left model_manifest at 29, which fails the docket even in prefinal mode. lean_close_book.py now rewrites only the top-level `books_completed:` line of model_manifest.yaml.

## Validation run

- command: python scripts/validate_all.py --ci-from <origin/main sha>; python scripts/run_profiled_pytest.py (VALIDATION_BASE=origin/main); targeted pytest
- result: see PR description
- failures: strict `validate_all.py` still fails the two release gates by design

## Known risks

- Lane A/B book-close PRs opened before this merges carry the old lean_close_book.py. After merging main they must run `lean_close_book.py --refresh-progress` so model_manifest and marathon_progress agree, or the docket fails.
- M8 book_strategy reports 1Sam missing although 1Sam is closed; reported as a promotion blocker, not fixed here.
- `config/chunking/form_registry.yaml` matches "registry", so edits to it still run strict and stay blocked until release.

## Open questions

- None.

## Next agent instruction

After merge, lane threads should merge main into open book-close branches and run `python .ai/scratch/multi_model_bible_chunking/M8_fable/checks/lean_close_book.py --refresh-progress` before pushing.
