# TASK-SCOPE-FALLBACK handoff

## Problem

`scripts/validate_all.py` picks the task-scope gate (`task_scope_gates`) and the parallel-safety gate (`parallel_execution_safety_gates`) from the task files a pull request changes. When none changed, `set(task_ids) <= {"T417", "T420"}` held vacuously, so the run used T417's scope (and T420 for parallel safety). M8 campaign pull requests change only `M8_fable/` paths and the public campaign README. They therefore failed with "T417.task.yaml does not allow changed path(s)" (for example CI run 38622910542, 2026-10-14).

## Change

- Both selectors now require a non-empty task set before choosing T417 or T420. A diff with no task file falls through to the existing current-focus default.
- `.ai/tasks/M8-CAMPAIGN.task.yaml` gives M8 pull requests an explicit scope. Each M8 pull request updates `last_checkpoint` there, so the gate selects M8-CAMPAIGN (see `.ai/handoffs/M8-CAMPAIGN/handoff.md`).
- `tests/test_validate_all_task_scope_selection.py` covers the selection rules and the M8-CAMPAIGN scope.

- Following the RESEARCH-CI precedent for #201 and #202, `RESEARCH_CI_PATHS` lists this change's non-authorizing task, handoff and test files, plus the M8-CAMPAIGN task and handoff. A diff made only of these paths and other allowlisted paths runs the research profile.

## Not changed

- No other profile selection rule changed. M8 pull requests that touch `M8_fable/` files outside `RESEARCH_LANE_ARTIFACT` still run the strict profile, which reports the T464 and J-001-GEN promotion blockers until M7 and M8 are complete.
