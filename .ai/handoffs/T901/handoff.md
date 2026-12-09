# Task Handoff

## Task

- task_id: T901
- title: Make a plain pytest run pass on a fresh clone and add a README overview and quickstart
- phase: phase_0
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: implement
- stage: start
- updated_at: 2026-12-09T18:49:43+00:00
- handoff_id: 4f4aacab40567833

## Files read

- conftest.py, scripts/run_profiled_pytest.py, scripts/validate_all.py, tests/test_research_ci_profiles.py
- .github/workflows/validate.yml, pyproject.toml, README.md, docs/bible-chunking-campaign/README.md
- PR 214 (T900) task and handoff, and the CI log for main run 48367314350

## Files changed

- conftest.py: a direct pytest run quarantines the blockers from `research_test_blockers` and reports the count in the header
- scripts/run_profiled_pytest.py: sets `LOGOS_PYTEST_PROFILE_MANAGED=1` so conftest leaves the profile to the runner
- tests/test_research_ci_profiles.py: three regression tests for the quarantine and the strict opt-out
- README.md: overview, quickstart and layout table added above the existing content, which is unchanged
- ROADMAP_STATE.yaml, PROJECT_STATUS.md, roadmap_events.jsonl, handoff_ledger.jsonl, T901 task

## Decisions made

- Reproduced on a fresh clone at 75bcf4f0: `python -m pytest -q` stops with 15 collection errors (14 Hosea rematerialization test files import helper scripts under `.ai/scratch/.../M7_sol/reviews/Hos/` that were never committed; one suite needs native Windows). With those files ignored, 240 more tests fail on the archived M7 inputs and Windows cases that `run_profiled_pytest.py` already lists.
- CI did not show this because it runs `run_profiled_pytest.py`, which defers those tests in the research profile. README, CONTRIBUTING and AGENTS all tell people to run `python -m pytest -q`, which had no such handling.
- Fix: conftest.py reuses the runner's exact blocker list and plugin for direct runs. No test was deleted, edited or marked skip in its own file, and a test becomes active again as soon as its prerequisite exists.
- The strict release profile is unchanged in effect. `run_profiled_pytest.py` sets the environment flag in both profiles, so strict still runs every test and still fails on a blocker, as T900 documents.
- README: new material sits above the existing text under a "Project context" heading. Every command in the quickstart was run on a fresh clone and the counts are from that run.

## Validation run

- command: python pipelines/ingest/usfm_importer.py --canonical-66-filter; python -m pytest -q; python scripts/validate_all.py --ci-from <origin/main sha>
- result: see PR description
- failures: see PR description

## Known risks

- A shallow clone (`git clone --depth 1`) still fails three T475 tests and `test_validate_all_suite`, because they look up a historical commit. A normal clone has it.
- Lane A/B book-close PRs append to the same control ledgers; a later merge may need a keep-both conflict resolution.

## Open questions

- None.

## Next agent instruction

None required after merge. If a new test gains a prerequisite that is not in the repository, add it to `research_test_blockers` in `scripts/run_profiled_pytest.py` so both research CI and direct runs handle it.
