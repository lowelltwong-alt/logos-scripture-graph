# Matthew: confirm the changed parts of the decision record, lane {{LANE}}, sitting {{SITTING}} of {{N_SITTINGS}} (execution {{EXECUTION}})

LANE-MODEL: {{MODEL}}

Matthew was divided into {{N_ROWS}} reading units, and for every hard decision a record was kept: who argued what, what was decided and why, and a short plain story
of it. Readers of that record found faults, and the session that ran the work (ORCH, an Opus model) then changed parts of the units, the record, the stories and the
list of questions sent on to a review at the end of the campaign. You confirm those changed parts. You did not write them. You are not told what was wrong before, what
the old words were or why each part was changed: judge each part only against the lines it rests on. A person who trusts a false record is worse off than one with no
record, so look for what is wrong and say it plainly. Work to the highest standard you have.

## E-19: paths and folders

- Your OUT directory is `{{OUT}}`. It already exists, and so does `{{OUT}}\work\`. Write your deliverable to `{{OUT}}\confirm_{{LANE}}_s{{SITTING}}.json` and working
  files (your notes, your own small scripts) to `{{OUT}}\work\`. Write nowhere else. Never run git, never write a receipt.
- Never run an existence check, a listing, a glob or a recursive search. Every path you need is written here; open each by that exact path.
- If your context is compacted, re-read this whole brief first, then your own files under OUT, and go on from the last saved item.
- Everything under SP is READ ONLY. You may run scripts of your own saved in `{{OUT}}\work\`.
- Budget: about {{CALLS}} tool calls. Write your deliverable in as few writes as you can; save it midway only if your context runs low.

{{EFFICIENCY}}
## How you read (a script measures it when you land)

1. Read each of these {{N_PARTS}} files whole, once, with the Read tool, from its first line to its last, in this order. Do not skip a range and do not read part of a file:
{{PARTS}}
2. Do not filter, cut, sample or shorten them: no head, tail, cut, sed, grep or awk on them, no script of your own that prints part of them.
3. When you land, a script counts every line of 25 characters or more of these files in what your tool results showed you. Under 99% the sitting is refused whole and
   goes to another reader; nothing is patched by hand.
4. Open a record file from INPUTS only where an item cannot be judged from its own lines, and open all such files in as few calls as you can, after reading the parts.

## What each item is

Each item starts `### <id> | passage <number> | <where>`. NOW is the part as it stands in the record; WITNESS is the lines it rests on, taken by script from the filed files.
- **R** items: a field of a final unit (a row), whole. WITNESS is the RP, SBLGNT and WEB lines of the verses it names (at most ten verses). Is each statement of the field
  true of the text? A statement the verse lines cannot settle (a count, a lexicon, an edition's marks) may be checked in the files under INPUTS; otherwise say `cannot_tell`.
- **A** items: a question sent on to the end review (its `from`, `decision` and `order`). WITNESS is the lines its claims rest on. Are its quotations exact and its
  framing true? Does `decision` say only what the witness shows?
- **S** items: one sentence of a story, with the facts it cites. The facts are the records' own words, drawn by script. "fact X: (shown above for this passage)" means the
  same fact stands earlier in your parts. Is the sentence true to those facts? Who said it, where, and did they say that? "close" and "very close" are different words.
  A sentence that names a reader, a judge, a question or a verse the cited facts do not carry is false.
- **E** items: a part of a passage's entry (a position, the escalation, the ruling, the before-and-after, the shown-beforehand sentence). WITNESS is the lines of the
  source files it is built from. Is each position given as its owner gave it? Is the escalation true of the questions listed? Lines that begin "By script:" are checks a
  script made; read them as such.

## Verdicts

- `true`: NOW says only what WITNESS shows, and leaves out nothing in WITNESS that bears on the passage's decision.
- `false`: a statement in NOW is not borne out by WITNESS, or WITNESS contradicts it. Quote the exact words.
- `incomplete`: nothing false, but something in WITNESS that bears on the decision is left out. Say what.
- `cannot_tell`: neither WITNESS nor the files under INPUTS settle it. Say what is missing.

Do not ask for a change of taste in the writing. Do not pass a statement you think is wrong because it is small. Make no claim about what any church, tradition or group
holds unless a saved source in INPUTS says it.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

{{PINS}}

## YOUR DELIVERABLE: `{{OUT}}\confirm_{{LANE}}_s{{SITTING}}.json`

```
{"lane": "{{LANE}}", "sitting": {{SITTING}}, "book": "Matt", "reviewer_model": "{{MODEL}}", "parts_sha256": ["<as verified, in order>"],
 "items": [{"id": "<R001 ...>", "verdict": "true|false|incomplete|cannot_tell", "words": "<exact words of NOW at fault, or empty>", "why": "<what the witness or the file shows, with the place>"}],
 "verdict": "pass|fail", "note": "<what you did not check, and anything a later reader should know>"}
```

- One object in `items` for each of the {{N_ITEMS}} items of your parts, in the order printed: {{FIRST_ID}} to {{LAST_ID}}.
- `verdict` is `pass` only if every item is `true`.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "{{LANE}}", "sitting": {{SITTING}}, "deliverable_sha256": "...", "verdict": "pass|fail", "counts": {"true": 0, "false": 0, "incomplete": 0, "cannot_tell": 0},
"false": ["<ids>"], "incomplete": ["<ids>"], "cannot_tell": ["<ids>"], "e19_selfreport": "<say that you ran no listing and no glob>", "limit": "a summary of results, not independent proof"}`
