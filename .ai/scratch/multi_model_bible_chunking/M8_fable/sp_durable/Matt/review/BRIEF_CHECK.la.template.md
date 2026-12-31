# Matthew: were {{N_ITEMS}} open questions really answered, lane {{LANE}}, run {{EXECUTION}}

LANE-MODEL: {{MODEL}}

Matthew is divided into reading units (now {{N_ROWS}}). While the division was being tested, blind readers wrote questions for a later review. Afterwards a round of corrections moved some of
the breaks. For {{N_ITEMS}} of those questions a script has now written a later answer into the record and changed the status from "open" to "settled_in_the_fix_pass". You did not write that
script. You read old and new for each and say whether the division as it stands now really answers the question that was asked. A question wrongly called settled is lost: nobody will look at
it again. A question that stays open only costs the later review a minute. So look for what is still unanswered and say it plainly. If a question is fully answered, say that just as plainly.
Work to the highest standard you have.

## E-19: paths and folders

- `SP` below means `{{SP}}`.
- Your OUT directory is `{{OUT}}`. It already exists, and so does `{{OUT}}\work\`. Write your deliverable to `{{OUT}}\check_{{LANE}}_s{{SITTING}}.json`. Write nowhere else. Never run git, never write a receipt.
- Never run an existence check, a listing, a glob or a recursive search. Every path you need is written here; open each by that exact path.
- Everything under SP is READ ONLY.
- If your context is compacted, re-read this whole brief first, then go on.

{{EFFICIENCY}}
## Budget: {{CALLS}} tool calls, one pass

Use one call to verify the digests of the parts, one to read each part whole (send these in the same message), one to write the deliverable and one to take its digest. Everything needed for
the judgment stands in the parts. Open no other file of this project: what you opened is measured.

## How you read (a script measures it when you land)

1. Read these files whole, once each, with the Read tool, from the first line to the last:
{{PARTS}}
2. Do not filter, cut, sample or shorten them.
3. When you land, a script counts every line of 25 characters or more of the files in what your tool results showed you. Under 99% the run is refused whole and goes to another reader.

## What an item is

It starts `### <id> | <question id> | asked at <verse>`. QUESTION is the reader's own text, whole. DIVISION THEN and DIVISION NOW are the units over the same verses, before and after the
corrections. CORRECTION is the change that was made, with its reason and the strongest case against it. OLD RECORD and NEW RECORD show the two things that differ. After them stand the verses.

For each item answer two things, apart from each other.

**A. Is every statement of the new later answer true?** Check each break it says was removed or made, each passage it says stands there now, the batch and item it names, and what it says about
the question itself, against DIVISION THEN, DIVISION NOW, CORRECTION and QUESTION.

**B. Does the division as it stands now answer the question that was asked?** First write down everything the question asks or puts forward; some ask more than one thing. Then say for each
whether it is settled by the change.
- `yes`: the change decides everything the question asks. It need not decide it the way the reader proposed: a question of the form "one unit or two?" is answered once the units have been
  changed on that very point.
- `only_in_part`: the change decides some of it, and something the question asks is still undecided. Say exactly what is left.
- `no`: the change does not decide what is asked.

Whether you would have divided the text that way yourself is not asked. A remark that is only background to the question, and not a thing it asks, is not something left over; say so where you
meet one. Make no claim about what any church, tradition or group holds.

## INPUTS (verify each part's sha256 before use; a mismatch is a hard stop)

{{PINS}}

## YOUR DELIVERABLE: `{{OUT}}\check_{{LANE}}_s{{SITTING}}.json`

One entry for every item, {{FIRST_ID}} to {{LAST_ID}}, in order:

```
{"lane": "{{LANE}}", "sitting": {{SITTING}}, "book": "Matt", "reviewer_model": "{{MODEL}}", "parts_sha256": ["<as verified>"],
 "items": [{"id": "{{FIRST_ID}}", "question_id": "<as printed>", "asked": ["<each thing the question asks, in a few words>"], "facts": "true|false", "words": "<exact words of the later answer at fault, or empty>",
            "answered": "yes|only_in_part|no", "left": "<what is still undecided, or empty>", "why": "<what the paper shows, with the verses>"}],
 "note": "<what you did not check, and anything a later reader should know>"}
```

## YOUR FINAL MESSAGE

JSON only: `{"lane": "{{LANE}}", "sitting": {{SITTING}}, "deliverable_sha256": "...", "counts": {"yes": 0, "only_in_part": 0, "no": 0, "facts_false": 0},
"only_in_part": ["<ids>"], "no": ["<ids>"], "facts_false": ["<ids>"], "e19_selfreport": "<say that you ran no listing and no glob>", "limit": "a summary of results, not independent proof"}`
