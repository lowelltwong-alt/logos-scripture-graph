# Matthew: check one field of the decision record against the verses it cites, lane {{LANE}}, run {{EXECUTION}}

LANE-MODEL: {{MODEL}}

Matthew is divided into {{N_ROWS}} reading units, and for each unit a record is kept. One of its fields says which other division was argued for most strongly and why it lost. You
check one such field, of one unit (passage 093, Matthew 14:13-14:21). You did not write it. Judge it only against the lines printed with it. A person who trusts a false
record is worse off than one with no record, so look for what is wrong and say it plainly. If all of it is right, say that just as plainly. Work to the highest standard you have.

## E-19: paths and folders

- `SP` below means `{{SP}}`.
- Your OUT directory is `{{OUT}}`. It already exists, and so does `{{OUT}}\work\`. Write your deliverable to `{{OUT}}\check_{{LANE}}_s{{SITTING}}.json`. Write nowhere else. Never run git, never write a receipt.
- Never run an existence check, a listing, a glob or a recursive search. Every path you need is written here; open each by that exact path.
- Everything under SP is READ ONLY.
- If your context is compacted, re-read this whole brief first, then go on.

{{EFFICIENCY}}
## Budget: {{CALLS}} tool calls, one pass

This is a small paper: one field and {{N_LINES}} lines. Use one call to verify the digest of the part, one to read it whole (send both in the same message), one to write the deliverable and one
to take its digest. Everything needed for the judgment stands in the part. Open no other file of this project: what you opened is measured.

## How you read (a script measures it when you land)

1. Read this file whole, once, with the Read tool, from its first line to its last:
{{PARTS}}
2. Do not filter, cut, sample or shorten it.
3. When you land, a script counts every line of 25 characters or more of the file in what your tool results showed you. Under 99% the run is refused whole and goes to another reader.

## What the item is

It starts `### <id> | passage <number> | <where>`. NOW is the field as it stands in the record, whole. WITNESS is, taken by script from the editions, every verse the field cites in RP (the
Robinson-Pierpont Byzantine text), SBLGNT and the WEB, and where the WEB begins its paragraphs around the opening.

Take the field sentence by sentence. For each statement ask: is it true of the text? Check every verse number against what that verse says, every Greek quotation letter by letter
(accents and critical signs included) and every claim about who does what, where and when. Tags such as (EXTRACTED) and (INFERRED) say what kind of statement stands before them: taken from the
text, or reasoned from it. An inference is false only if the lines contradict it.

## Verdicts

- `true`: every statement of NOW is borne out by WITNESS, or is an inference WITNESS allows.
- `false`: a statement in NOW is not borne out by WITNESS, or WITNESS contradicts it. Quote the exact words.
- `incomplete`: nothing false, but something in WITNESS that bears on the decision is left out. Say what.
- `cannot_tell`: WITNESS does not settle it. Say what is missing.

Do not ask for a change of taste in the writing. Do not pass a statement you think is wrong because it is small. Make no claim about what any church, tradition or group holds.

## INPUTS (verify the part's sha256 before use; a mismatch is a hard stop)

{{PINS}}

## YOUR DELIVERABLE: `{{OUT}}\check_{{LANE}}_s{{SITTING}}.json`

```
{"lane": "{{LANE}}", "sitting": {{SITTING}}, "book": "Matt", "reviewer_model": "{{MODEL}}", "parts_sha256": ["<as verified>"],
 "items": [{"id": "{{FIRST_ID}}", "verdict": "true|false|incomplete|cannot_tell", "words": "<exact words of NOW at fault, or empty>", "why": "<what the lines show, with the verses, statement by statement>"}],
 "verdict": "pass|fail", "note": "<what you did not check, and anything a later reader should know>"}
```

`verdict` is `pass` only if the item is `true`.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "{{LANE}}", "sitting": {{SITTING}}, "deliverable_sha256": "...", "verdict": "pass|fail", "counts": {"true": 0, "false": 0, "incomplete": 0, "cannot_tell": 0},
"false": ["<ids>"], "incomplete": ["<ids>"], "cannot_tell": ["<ids>"], "e19_selfreport": "<say that you ran no listing and no glob>", "limit": "a summary of results, not independent proof"}`
