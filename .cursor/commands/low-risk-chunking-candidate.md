# Low-Risk Chunking Candidate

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

Use Cursor Plan mode unless a Codex-reviewed task already gives exact write paths.

Input required:

- exact candidate id;
- exact parent span;
- owner or Codex instruction that supplied the target.

Check `.ai/control/cursor_low_risk_chunking_handoff.yaml` and the T402 queue. Continue only if the
candidate status is `ready_for_review_packet` and no stop condition applies.

Stop immediately if Cursor would need to choose the target, add child spans, change chunk output,
change route/evaluator behavior, touch raw/canonical/processed/derived/eval-gold data, run
embeddings, build indexes, generate graph edges, import boundary material, choose a backend, promote
a retrieval profile, add source rows, or make theology authority claims.
