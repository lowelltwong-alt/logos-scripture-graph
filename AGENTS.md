# Agent Coordination Guide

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

This file gives non-Claude agents the same operating contract as `CLAUDE.md`.

## Required entry files

All agents begin at:

1. `AI_FRONT_DOOR.md`
2. `.ai/control/MASTER_CONTEXT.md` (read only — human-gated)
3. `.ai/control/PROJECT_STATUS.md`

## Owner decisions of 2026-12-09 (read before any work)

Read `docs/decisions/OWNER_DECISIONS_2026-12-09.md` first. It records the owner's
2026-12-09 decisions across all six Logos-family repos: solo mode, handoff and
commit conventions, task-ID collisions, the lean M8 process and its two lanes, M9 as
a layer above M8, the WEB licence confirmation, source-intake rules, and the
theological anthropology baseline (Scripture first, Nicene core, no default tradition).

## Scripture is true (owner rule of 2027-01-01, read before writing about any passage)

Read `docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULES.md`. No wording, label, note or
data field of ours may say or hint that Scripture is untrue, legend, myth or
exaggerated. Record every case you find in
`docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md` as a major issue, and fix the
source it came from as well.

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

## Cross-tool handoff (all agents, including Codex and Cursor)

Write your handoff to `.ai/handoffs/<task_id>/handoff.md` in this repo, never
only to a chat, a tool-specific scratch folder, or a PR description. Any agent
in any tool must be able to resume your work from that file alone. If you have
no task id, create one from `.ai/tasks/_TEMPLATE.task.yaml` before you start.

## Marking which agent made a change

Every commit is authored under the owner's GitHub identity, so the author field
cannot tell agents apart. Mark the agent in two places:

1. **Branch name:** `<agent>/<task_id>-<short-slug>`, lower case, for example
   `codex/t620-handoff-convention`, `claude/t620-...`, `cursor/t620-...`.
   Human-only work keeps the plain `feat/`, `fix/`, `docs/`, `chore/` prefixes.
2. **Commit trailer:** end every agent commit message with
   `Agent: <agent>` (and the model when known), plus `Task: <task_id>`:

   ```text
   Add T620 handoff convention

   Agent: codex (gpt-6.2-sol)
   Task: T620
   ```

Find an agent's commits with `git log --grep='^Agent: codex'`.
Delete your branch once its PR is merged.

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

## M8 lean per-book process (owner-approved 2026-12-09, T680)

Every M8 book started after 2026-12-09 follows
`.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`:
raw-source check, writer, `checks/lean_quality_check.py`, one independent full-read
review, one fix and confirm pass, then `checks/lean_close_book.py`. It supersedes the
per-book review and close ladder (spot reviews, ruling rounds, boss audits, merged lanes,
hash-pinned brief contracts, `_close_book.py`) for new books. Other reviews are batched
every five books. Restore a second reviewer and owner sign-off when a second contributor joins.
Two lanes run in parallel (A: Greek letters and Revelation; B: Minor Prophets, then
Gospels and Acts), one book per lane at a time, per the "Two parallel lanes" section.
