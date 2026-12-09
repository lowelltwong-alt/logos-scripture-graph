# Task Handoff: T790 (legacy notes from governance)

- task_id: T790 (unify the Logos repos into one cohesive project)
- agent: claude (claude-opus-5-5)
- owner decision: 2026-12-09 "Yes, in small PRs" (move legacy governance content to its inventoried homes)
- status: complete_pending_merge
- branch: claude/project-thread-szc46g

## What changed

- `docs/legacy-from-governance/` holds 22 governance notes copied verbatim (no relative
  links needed rewriting): scripture, original-languages, manuscripts, translations
  (LCOI-006) and primary-sources, with a README stating their legacy, non-canonical status.
- Task file `.ai/tasks/T790.task.yaml`; handoff ledger start entry.

## Not changed

No data, chunks, canonical records, roadmap state or PROJECT_STATUS (the two M8 lanes
own those today). MASTER_CONTEXT untouched.

## Validation

See PR. `validate_all.py --ci-from origin/main` and the profiled pytest.

## Next agent

Governance replaces each old file with a redirect stub and records the move in a
migration log. The papyrus/manuscript-photo thread was told about these paths.
