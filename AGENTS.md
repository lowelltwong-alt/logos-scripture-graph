# Agent Coordination Guide

This file gives non-Claude agents the same operating contract as `CLAUDE.md`.

## Required entry files

All agents begin at:

1. `AI_FRONT_DOOR.md`
2. `.ai/control/MASTER_CONTEXT.md` (read only — human-gated)
3. `.ai/control/PROJECT_STATUS.md`

## Standard agent outputs

Each agent produces:

```text
.ai/handoffs/<task_id>/handoff.md
```

Updates after tasks:

```text
.ai/control/PROJECT_STATUS.md
.ai/context/agent_work/   (optional session notes)
```

Master context proposals (never direct edits):

```text
.ai/context/recommendations/   via propose_master_context_change.py
```

Each handoff must include:

- task id
- agent name
- mode
- files read
- files changed
- decisions made
- validation performed
- risks introduced
- unresolved questions
- exact next action for the next agent

## Validation gates (required)

```bash
python scripts/validate_all.py
python -m pytest -q
```

## Agent roles

Canonical role definitions live in:

```text
config/agents/agent_roles.yaml
```

## Forced handoff rule

A task is not considered complete unless a handoff exists and validates.

Run:

```bash
python scripts/agent/force_handoff.py --task-id <TASK_ID> --agent <AGENT_NAME> --stage start
python scripts/agent/force_handoff.py --task-id <TASK_ID> --agent <AGENT_NAME> --stage final
python scripts/agent/validate_handoffs.py
```

## M8 execution continuity (owner-directed 2026-10-06)

Superseded for books started after 2026-12-09 by the lean process below.
It still governs any book that was already in flight under it.

For M8 orchestration only, read
`.ai/scratch/multi_model_bible_chunking/M8_fable/OWNER_EXECUTION_EFFICIENCY_2026-10-06.md`
at resume and before constructing new reviewer launches. Run its saved-state
preflight; preserve in-flight pinned inputs and all existing scholarly gates.
This scoped owner direction grants no global, registry, publication or close authority.
Clean reviewers receive only the neutral, pinned reviewer continuation contract,
not orchestration history or other lanes' answers.

## M8 lean per-book process (owner-approved 2026-12-09, T612)

Every M8 book started after 2026-12-09 follows
`.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`:
raw-source check, writer, `checks/lean_quality_check.py`, one independent full-read
review, one fix and confirm pass, then `checks/lean_close_book.py`. It supersedes the
per-book review and close ladder (spot reviews, ruling rounds, boss audits, merged lanes,
hash-pinned brief contracts, `_close_book.py`) for new books. Other reviews are batched
every five books. Restore a second reviewer and owner sign-off when a second contributor joins.
