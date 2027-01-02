# T465 Mark 16 Frontier Specialist Review Prompt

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

You are Claude/frontier reviewing a non-authorizing Mark 16 specialist packet for Logos Scripture Graph.

Read first:

- `AI_FRONT_DOOR.md`
- `.ai/control/MASTER_CONTEXT.md` as read-only
- `.ai/control/t465_multi_model_reconciliation_gate.yaml`
- `.ai/context/agent_work/T465/mark16_specialist_packet.md`
- `.ai/scratch/multi_model_bible_chunking/comparison/frontier_review_queue.jsonl`
- `.ai/control/textual_variant_source_tradition_dossier_queue.yaml`
- `eval/chunking_gold/review_packets/mark16_9_20_textual_variant_review.md`

Scope:

- Review `Mark.16.1-Mark.16.20` and `Mark.16.9-Mark.16.20` as a textual-critical, codex-layout, and downstream-chunking risk case.
- Do not make a chunk-output task.
- Do not select a preferred reading, source tradition, canon status, or inspiration status.
- Do not promote reviewed gold, create child spans, alter route/evaluator behavior, create graph/retrieval/vector truth, run embeddings, or build indexes.

Questions:

1. Does the packet correctly separate repo evidence from research-needed fields?
2. What exact evidence must be gathered for Codex Vaticanus blank-space/layout claims, including letters-per-line, letters-per-column, and column-capacity arguments?
3. What exact evidence must be gathered for Codex Sinaiticus ending evidence, corrections, hands, or scribal context?
4. Which other manuscript, versional, lectionary, and patristic witnesses should a later source-catalog task include?
5. How should downstream chunking represent variant status transparently without deciding inspiration, canon, or preferred reading?
6. Does WJ/red-letter or speaker/discourse metadata introduce any additional boundary risk?
7. Are there P0/P1/P2 findings in the T465 packet or control policy?

Return:

- approve / approve-with-edits / reject
- P0/P1/P2 findings
- required edits before any owner-gated review-packet strengthening
- recommended specialist evidence fields and citations to collect later
- confirmation that no chunk output, reviewed gold, source-tradition choice, canon change, or theology authority is authorized
