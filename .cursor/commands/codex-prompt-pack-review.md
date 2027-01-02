# Codex Prompt Pack Review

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

Use this command when Cursor has completed a T410/T411+ non-authorizing research or review-prep
batch and Codex needs to review it.

## Read First

- Cursor handoff
- `cursor_notes_to_codex.md`
- `source_size_manifest.jsonl`
- `confidence_register.jsonl`
- `audit_log.jsonl`
- `claim_traceability_matrix.md`
- escalation packets
- `.ai/control/parallel_chunking_research_program.yaml`
- `.ai/control/cursor_to_codex_transparency_contract.yaml`
- `.ai/control/frontier_chunking_escalation_policy.yaml`
- `.ai/control/chunking_phase_completion_plan.yaml`

## Review Questions

- Did Cursor Stop before any authority or output change?
- Did Cursor expose source sizes, hashes, limitations, confidence, and claim traceability?
- Did Cursor avoid target selection, output, reviewed gold, child spans, route/evaluator changes,
  graph/retrieval/vector work, and theology authority?
- Are hard cases escalated?
- Can the next prompt pack be enriched from this work?
- Is the work ready for owner options, frontier review, edits, or deferral?

## Output

Codex should return approve, approve-with-edits, or reject for each deliverable, then identify the
next exact task gate.
