# Task Handoff

## Task

- task_id: T620
- title: Cross-tool handoff location and agent commit attribution convention
- phase: phase_0
- status: complete_pending_merge

## Agent

- agent_name: claude
- mode: implement
- stage: final
- updated_at: 2026-12-09T16:06:56+00:00
- handoff_id: 390d68718af516a1

## Files read

- AI_FRONT_DOOR.md, CLAUDE.md, AGENTS.md, CONTRIBUTING.md, HANDOFF_PROTOCOL.md
- ROADMAP_STATE.yaml, .ai/tasks/_TEMPLATE.task.yaml, .ai/tasks/T610.task.yaml, config/agents/agent_roles.yaml

## Files changed

- AGENTS.md: cross-tool handoff rule and agent branch/commit-trailer convention
- CONTRIBUTING.md, CLAUDE.md: short pointer to the convention
- ROADMAP_STATE.yaml, .ai/control/roadmap_events.jsonl, .ai/control/PROJECT_STATUS.md, .ai/control/handoff_ledger.jsonl
- .ai/tasks/T620.task.yaml, .ai/handoffs/T620/handoff.md

## Decisions made

- Agent identity is marked by branch prefix `<agent>/<task_id>-<slug>` and `Agent:` / `Task:` commit trailers, because all commits share the owner's GitHub author identity.
- Documentation-only convention; no commit-msg hook or CI enforcement yet, to keep the change small.

## Validation run

- command: python scripts/validate_all.py; python -m pytest -q
- result: see PR description
- failures: validate_t464_multi_model_decision_docket.py and validate_whole_bible_candidate_workflow.py also fail on unmodified main in a fresh clone (missing gitignored M7/M8 scratch data); not caused by this change.

## Known risks

- Convention is advisory until a CI check enforces the trailer.

## Open questions

- Should CI reject agent-branch commits that lack an `Agent:` trailer?

## Next agent instruction

Owner reviews and merges the PR. Optional follow-up: add a CI check that commits on codex/, claude/ and cursor/ branches carry an `Agent:` trailer, and mirror the AGENTS.md section in the sibling repos.

## Handoff refresh: final

- agent_name: claude
- mode: implement
- updated_at: 2026-12-09T16:08:22+00:00
- handoff_id: 0729c9729e02fdbe
