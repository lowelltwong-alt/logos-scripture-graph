# Chunking Rules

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

## Rule 1: Preserve source identity

Every chunk must identify its source text, source artifact, and OSIS span.

## Rule 2: Do not split sentences

A chunk may not end inside an English sentence unless:

- the source sentence exceeds emergency budget, and
- the split is marked `continuation: true`, and
- the following chunk points back to the previous chunk.

## Rule 3: Treat verses as addresses

A verse boundary alone is insufficient as a chunk boundary. Verse boundaries help cite; they do not always define meaning.

## Rule 4: Preserve USFM structure

The importer must preserve:

- `\id` book id
- `\c` chapter
- `\v` verse
- headings such as `\s`, `\ms`, `\mt`
- paragraphs such as `\p`, `\m`, `\q*`
- poetry lines such as `\q1`, `\q2`
- notes and cross-reference markers where present

## Rule 5: Preserve poetry

Poetry should be chunked by whole psalm, stanza, or poetic unit. Do not flatten poetry into prose paragraphs.

## Rule 6: Preserve direct speech

Do not split a speaker's utterance unless the speech is long and internal paragraph/sentence boundaries support it.

## Rule 7: Respect genre policy

Use book/corpus genre policy before token budget.

## Rule 8: Context packets are required for fragile chunks

A chunk requires a context packet when it depends on prior/following argument, speaker, quotation source, or literary structure.

## Rule 9: Source-language witnesses can override English convenience

When Hebrew/Greek/LXX boundary evidence is available, it should become a boundary witness and may adjust chunk policy after review.

## Rule 10: All chunk boundaries are reviewable claims

Chunk boundaries must be auditable. Store boundary source, confidence, policy version, and rationale.
