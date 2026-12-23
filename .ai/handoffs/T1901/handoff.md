# Task Handoff

## Task

- task_id: T1901
- title: Archive one-off July 2026 validation gates so CI runs them only when touched
- phase: phase_0
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: implement
- stage: start
- updated_at: 2026-12-09T19:24:18+00:00
- handoff_id: b922122daa15fda5

## Files read

- scripts/validate_all.py, scripts/validate_validation_gate_lifecycle.py, .ai/control/validation_gate_lifecycle.yaml
- every archived validator script (path literals and local imports extracted to build trigger paths)
- /mnt/project-files/validator-review-2026-12-09/validator_review.md (the grouping the owner approved)

## Files changed

- .ai/control/validation_gate_lifecycle.yaml: 68 `archived` records (owner_decision, trigger_paths)
- scripts/validate_validation_gate_lifecycle.py: `archived` status, requires owner_decision and trigger paths that include its own command
- scripts/validate_all.py: `archived_gate_triggers`, `select_archived_gates`; research `--ci-from` runs skip untouched archived gates; duplicate T411 entry removed
- tests/test_archived_validation_gates.py
- docs/architecture/RESEARCH_CI_AND_PROMOTION.md, ROADMAP_STATE.yaml, PROJECT_STATUS.md, roadmap_events.jsonl, T1901 task

## Decisions made

- Owner chose "Archive them (run only when touched)" on 2026-12-09.
- Of the 71 one-off gates in the review list, 3 (apocalyptic intertext dossier queue, build_t433, build_t439) are already lifecycle-tracked generated-data gates and stay active, so 68 are archived.
- Hub files (ROADMAP_STATE.yaml, README.md, AI_FRONT_DOOR.md, AI_TABLE_OF_CONTENTS.md, AGENTS.md, CLAUDE.md, PROJECT_STATUS.md, roadmap events, handoff ledger, MASTER_CONTEXT.md) are not trigger paths, since every PR touches some of them.
- No validator, test or packet deleted.

## Validation run

- command: python scripts/validate_all.py; python scripts/validate_all.py --ci-from origin/main; python scripts/run_profiled_pytest.py
- result: see PR description
- failures: none expected

## Known risks

- An edit to a hub file can break an archived gate without CI noticing; local full `validate_all.py` (required by CLAUDE.md before stopping) and manual workflow runs still catch it.

## Open questions

- 13 gates flagged "look closer" in the review list are still active and unreviewed.

## Next agent instruction

To reactivate a gate, delete its `archived` record from validation_gate_lifecycle.yaml.

## Integration follow-up · Codex · 2026-12-23

Preserve the existing T901 and assign the archive proposal to T1901. Keep all 68 proposed archive triggers and the intervening library and manuscript gates. GitHub Actions will validate this revision. Check the run for its exact commit before merging. The owner retains the merge decision.
