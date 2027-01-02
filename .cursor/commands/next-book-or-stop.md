# Next Book Or Stop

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

Use this checkpoint after each book in a Cursor T410/T411+ batch.

## Continue To Next Book If

- all required files are read or explicitly listed as not read
- per-book ledger is complete
- `cursor_notes_to_codex.md` is current
- `source_size_manifest.jsonl` has the book/source rows
- `confidence_register.jsonl` has confidence for all claims
- `audit_log.jsonl` records commands/actions and results
- `claim_traceability_matrix.md` links claims to evidence
- escalation packets exist for hard, low-confidence, or blocked issues
- no prohibited authority or output work occurred
- all records remain non-authorizing

## Stop And Report If

- Cursor would need to choose a target
- evidence is missing for a claim that controls the boundary
- source metadata would become boundary authority
- a textual variant, source tradition, WJ/speaker boundary, apocalyptic symbol, doxology, or
  doctrinal pressure controls the decision
- validation fails
- output, reviewed gold, child spans, route/evaluator changes, graph/retrieval/vector work,
  source rows, canon changes, or theology authority would be required

## Report Shape

State one of:

- `continue_next_book`
- `continue_next_book_with_escalation_packet`
- `stop_for_codex_review`
- `stop_for_owner_gate`
- `stop_for_frontier_review`
- `defer_to_phase_two_or_later`
