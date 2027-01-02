# Review Packet Batch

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

Use this Cursor command only after the owner or Codex supplies exact candidates or spans. This is
review-packet prep only; it is not reviewed gold and not chunk output.

## Required Preflight

Read:

- `.ai/control/parallel_chunking_research_program.yaml`
- `.ai/control/cursor_to_codex_transparency_contract.yaml`
- `.ai/control/frontier_chunking_escalation_policy.yaml`
- `.ai/control/bible_book_literature_prompt_hints.yaml`
- `.ai/control/whole_bible_low_complexity_chunking_candidate_queue.yaml`
- prior relevant review packets and owner decisions

Before packet prep:

- run `git status --short --branch`
- run `python scripts/validate_parallel_execution_safety.py --task-id <TASK_ID> --require-task-branch`
- confirm no merge, rebase, cherry-pick, or bisect state is active
- stop if untracked artifacts from another task id are present
- use one task id, one branch, and one worktree
- record the preflight result in `.ai/context/agent_work/<TASK_ID>/audit_log.jsonl`

Cursor may write only `.ai/context/agent_work/<TASK_ID>/` and `.ai/handoffs/<TASK_ID>/`.
Shared control-plane edits are serialized through a Codex integrator.

## Allowed Work

- summarize source evidence
- record marker and Strong's metadata as evidence only
- identify confidence and limitations
- prepare Codex-readable packet notes
- create escalation packets for hard issues

## Disallowed Work

Stop before any of the following:

- choosing candidates
- promoting reviewed gold
- adding child spans
- changing chunk output
- changing route/evaluator behavior
- creating graph/retrieval/vector truth
- deciding theology
- treating source metadata as boundary authority
- dirty files outside allowed paths
- artifacts from another task id in the same worktree

## Deliverable

Produce `cursor_notes_to_codex.md` and the required T410 machine logs. Mark the packet
non-authorizing and include exact next action:
Codex review, owner options, frontier escalation, or defer.
