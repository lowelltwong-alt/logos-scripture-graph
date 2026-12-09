# TASK-SCOPE-FALLBACK handoff

## Problem

`scripts/validate_all.py` picks the task-scope gate (`task_scope_gates`) and the parallel-safety gate (`parallel_execution_safety_gates`) from the task files a diff changes. When none changed, `set(task_ids) <= {"T417", "T420"}` held vacuously, so the run used T417's scope (and T420 for parallel safety). M8 pull requests failed this way, for example CI run 38622910542 on PR 200.

T650 (#208) added a T423 rule for task-less diffs entirely under the campaign folders. It left the vacuous T417/T420 fallback in place for every other task-less diff, and for parallel safety.

## Change

- Both selectors now require a non-empty task set before choosing T417 or T420. Any other task-less diff falls through to the existing current-focus default. The T423 campaign rule from T650 runs first and is unchanged.
- `tests/test_validate_all_task_scope_selection.py` covers the selection rules.
- `RESEARCH_CI_PATHS` lists this change's non-authorizing task, handoff and test files, as T650 and RESEARCH-CI did for theirs.

## Superseded

An earlier revision added an `M8-CAMPAIGN` task file that M8 pull requests would update at each close. T650 solved the M8 case with the T423 rule and per-book task files, so that file was dropped before merge.
