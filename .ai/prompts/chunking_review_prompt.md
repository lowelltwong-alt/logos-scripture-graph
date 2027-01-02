# Chunking Architecture Review Prompt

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

Use this prompt with Claude, GPT, or another review agent.

## Task

Review the Bible chunking architecture in this repo. Do not rewrite everything. Identify architectural errors, missing safeguards, weak assumptions, and implementation risks.

## Required files to read first

1. `AI_FRONT_DOOR.md`
2. `ROADMAP.md`
3. `ROADMAP_STATE.yaml`
4. `docs/architecture/ARCHITECTURE.md`
5. `docs/chunking/CHUNKING_DESIGN.md`
6. `docs/chunking/CHUNKING_RULES.md`
7. `config/chunking/chunking_policy.yaml`
8. `config/agents/agent_roles.yaml`
9. `schemas/chunk.schema.json`
10. `pipelines/chunking/chunker.py`

## Required output

Return a structured review with:

- `critical_findings`
- `recommended_changes`
- `missing_tests`
- `source_language_risks`
- `literary_form_risks`
- `implementation_risks`
- `files_to_modify`
- `proposed_adr_if_needed`

## Review standards

Evaluate whether the chunker:

- preserves source text immutability
- avoids sentence splits
- preserves USFM paragraph, poetry, headings, footnotes, and cross-reference signals
- treats verses as address units, not default meaning units
- supports Hebrew/Greek alignment later
- has provenance and boundary witness metadata
- separates canonical text from derived chunks
- can be validated by tests and reviewer gold sets

Do not expose private chain-of-thought. Provide concise reasoning and evidence-based recommendations.
