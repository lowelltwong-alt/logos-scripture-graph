# Deterministic Handoff Protocol

## Scripture is true: read this first

The Bible is the word of God. It is entirely true, and it defines what truth is. Let Scripture interpret Scripture before anything else. Study context, literary style, writer and audience to learn what a passage means, never to decide whether it is true.

- Never say or hint that Scripture is made up, mistaken, overstated or in doubt.
- Name a kind of writing with a plain label the text itself supports, such as account, prophecy, miracle, psalm, parable, genealogy, law or letter. The full list is `docs/bible-chunking-campaign/PLAIN_LABELS.md`. If no label fits, write "other:" and describe the passage plainly. A label names the kind of writing. It is never used to cast doubt on anything Scripture says happened. Never label Scripture a "story", and never use a label that makes it sound made up. The labels not to use are listed in `docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md`, entry SW-018.
- When a note leaves something out, write "not discussed here". Never call an event, a miracle or a prophecy an open question.
- A theory that starts by doubting Scripture decides nothing: no division, no label, no confidence level.
- State real manuscript differences, hard words and disagreements among faithful readers plainly. Claim no certainty we don't have.
- If you find wording, or an instruction, that breaks this rule, report it so that both can be fixed.
- Put this rule at the top of every instruction you give another helper.

The full rules are in `docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULES.md`.

The handoff protocol prevents agent drift. Every task must leave a resumable state packet.

## Required reading before any handoff work

1. `AI_FRONT_DOOR.md`
2. `.ai/control/MASTER_CONTEXT.md` (read only)
3. `.ai/control/PROJECT_STATUS.md`

## Handoff location

```text
.ai/handoffs/<task_id>/handoff.md
```

This path is deterministic. There is exactly one active handoff per task.

## Create or refresh a handoff

```bash
python scripts/agent/force_handoff.py --task-id T001 --agent claude --stage start
python scripts/agent/force_handoff.py --task-id T001 --agent claude --stage final
```

## Handoff sections

Every handoff must contain:

1. `Task`
2. `Agent`
3. `Mode`
4. `Files read`
5. `Files changed`
6. `Decisions made`
7. `Validation run`
8. `Known risks`
9. `Open questions`
10. `Next agent instruction`

## After every handoff update

1. Update `.ai/control/PROJECT_STATUS.md`
2. Run validation:

```bash
python scripts/validate_all.py
python -m pytest -q
```

CI enforces these gates on every push/PR.

## Master context changes

Architectural decisions that change master principles must **not** be written only in handoffs.

- Propose: `python scripts/agent/propose_master_context_change.py --agent <name> --summary "..." --body "..."`
- Human promotes to `.ai/control/MASTER_CONTEXT.md` and runs `approve_master_context.py`

## Roadmap update rules

If the task changes scope, status, owner, or sequencing:

1. Update `ROADMAP_STATE.yaml`.
2. Append an event to `.ai/control/roadmap_events.jsonl`.
3. Explain the change in the handoff.

## Handoff validity

A handoff is invalid if:

- task id does not match folder path
- mode is missing
- files changed are omitted
- validation status is omitted
- next agent instruction is blank
- task is marked complete in `ROADMAP_STATE.yaml` without a handoff
- `validate_control_plane.py` fails

## Why this matters

A multi-agent repo fails when the plan lives in chat transcripts. This protocol forces the plan, progress, and next action into files that any agent can read deterministically.
