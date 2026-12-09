# Task Handoff

## Task

- task_id: T612
- title: Let M8 campaign checkpoint PRs use research CI
- phase: phase_0
- status: in_progress

## Agent

- agent_name: claude
- mode: build
- stage: final
- updated_at: 2026-12-09T16:30:00+00:00
- handoff_id: d77b8e3a4419a816

## Files read

- scripts/validate_all.py (research profile selection, task scope gate selection)
- scripts/validate_task_scope.py, .ai/tasks/T417.task.yaml, .ai/tasks/T423.task.yaml
- docs/architecture/RESEARCH_CI_AND_PROMOTION.md, tests/test_research_ci_profiles.py
- PR #203 changed-path list (M8 John close checkpoint)

## Files changed

- scripts/validate_all.py: new `M8_CAMPAIGN_RECORD` research allowlist pattern; campaign-only diffs scope to T423.
- .ai/tasks/T423.task.yaml: allow `docs/bible-chunking-campaign/`.
- tests/test_research_ci_profiles.py: research/strict cases for M8 records and T423 scope selection.
- docs/architecture/RESEARCH_CI_AND_PROMOTION.md: one paragraph describing the above.
- .ai/tasks/T612.task.yaml, this handoff, handoff ledger row.

## Decisions made

- M8 book-close records are non-authorizing scratch research, so they get the research profile like the existing M7/M8 lane artifacts.
- Paths naming promotion, gold, release or registry stay strict, keeping the existing `M8_fable/promotion_packet.yaml` strict case.
- A diff with no task file that only touches the multi-model scratch tree and the campaign README uses T423 scope instead of falling through to T417.

## Validation run

- command: python -m pytest -q tests/test_research_ci_profiles.py
- result: 34 passed
- failures: none
- command: python scripts/validate_all.py --ci-from <PR #203 base> on PR #203 merged with this change
- result: see PR description

## Known risks

- Widens research CI to every non-promotion M8 file, including scratch tool scripts under sp_durable. They remain outside any promotion path.

## Open questions

- None for this change. Promotion still needs `validate_all.py --require-generated-data`.

## Next agent instruction

After this merges, merge main into scratch/t423-m8-fable (PR #203) and confirm its required `validate` run selects the research profile and passes.
