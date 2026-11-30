# Task Handoff

## Task

- task_id: RESEARCH-CI
- phase: phase_0
- status: in_progress

## Agent

- agent_name: Codex-root
- mode: build
- stage: final
- updated_at: 2026-11-30

## Files read

- Required CI workflow, aggregate validators, T464 comparison validator, and the Whole-Bible campaign validator.
- M7 and M8 manifest, progress, and replay input metadata on the base commit.

## Files changed

- CI profile selection and two whole-Bible research validators.
- Targeted regression checks, integration test invocation, exact test-prerequisite reporting, and documentation.

## Decisions made

- The strict validator commands remain the default and retain all promotion and campaign launch gates.
- Research CI reports exactly identified archival and missing-evidence blockers and validates the current non-authorizing comparison.
- Only known research and documentation changes qualify for the research profile.

## Validation run

- Focused tests cover research inventory, strict validation, digest rejection, and selection for promotion paths.
- Read the required GitHub Actions run for full repository validation.

## Risks and unresolved questions

- The archived M7 manifest mismatch and missing observation evidence still require reconciliation for replay or promotion.
- M7 and M8 are excluded from the completed comparison until their evidence is complete.

## Next agent instruction

Verify the required CI run on the final head and review this PR before integrating it. Update PR 201 from main after this validation change lands and recheck its required CI run.
