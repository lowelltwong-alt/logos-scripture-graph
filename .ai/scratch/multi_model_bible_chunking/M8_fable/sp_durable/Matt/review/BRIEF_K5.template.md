# Matthew record check: lane {{LANE}} (execution {{EXECUTION}})

LANE-MODEL: {{MODEL}}

Matthew was divided into {{N_ROWS}} reading units. For every hard decision ({{N_HARD}} of them) a record was kept: who argued what, what was decided and why, and a short
plain story of it for a reader who was not there. You check part of that record. You did not write the units, review them, rule on them or write the stories. The owner's
words for what is wanted: "make sure those reason are real and easy to find. not thin check the box answers". A person who trusts a false story is worse off than one with
no story, so look for what is wrong and say it plainly. Work to the highest standard you have.

## E-19: paths and folders

- Your OUT directory is `{{OUT}}`. It already exists, and so does `{{OUT}}\work\`. Write your deliverable to `{{OUT}}\record_check_{{LANE}}.json` and working files
  (your notes, your own small scripts) to `{{OUT}}\work\`. Write nowhere else. Never run git, never write a receipt.
- Never run an existence check, a listing, a glob or a recursive search. Every path you need is written here; open each by that exact path.
- If your context is compacted, re-read this whole brief first, then your own files under OUT, and go on from the last saved decision.
- You may run `python -B {{SP}}\Matt\p0_scripts\trail\rc_view.v2.py` with any of its commands, and scripts of your own saved in `{{OUT}}\work\`. Everything else is READ ONLY.
- Budget: about {{CALLS}} tool calls. Save your deliverable after every five decisions, so a stop loses little.

{{EFFICIENCY}}
## Who is who in the records

RS is the first blind reader, a Sonnet model; RF is the second, a Fable model. Each read the whole book without sight of the other, divided it for itself first, and then
read the writer's units. The judge, a Fable model, ruled on the places where the two readers disagreed, after dividing the text for itself first. C1 to C6 are the confirm
readers, Sonnet models, who read the changed units after the fixes; `confirm` is their joined record. The writer is the Opus model that divided the book. ORCH is the session
that ran the work, also Opus: it applied the changes in the change list (`fixlist`, `fixlog`). The stories were written by Opus story writers from a file of facts that a
script drew from these records, and ORCH corrected some sentences by hand or by script; each entry's `story_by` says which. Lowell, the owner, decided the two closing
sentences at 13:53 and 19:1. What is sent on goes to a Fable review at the end of the whole campaign (`endreview`).

The blind readers read the units under older numbers, before some were joined or divided; `rc_view.v2.py readers ID` gives those numbers and prints what was saved under them.
Some breaks had been shown to both blind readers before their own division, by our mistake; the entries of those passages say so in `shown_beforehand`. Check that sentence
too, but do not report the mistake itself again.

## Part 1: {{N_UNITS}} units against both Greek texts (do this first)

{{UNITS}}

For each of these units run `rc_view.v2.py text ID` and `rc_view.v2.py reasons ID`. Check every statement the unit makes about the text, in every field (its reasons, its evidence,
its rival, its notes on devices and on language), against RP, SBLGNT and the WEB: who speaks, to whom, which words stand where, what each edition prints. Report each unit in
`units_checked`, and every statement the texts do not bear in `row_statements_false`, with the words of the text that show it. Part 1 does not grade the unit and does not read
its entry or story; part 2 does that where the unit is listed there.

## Part 2: {{N_DEC}} decisions, in this order

{{DECISIONS}}

{{SAMPLE_NOTE}}

For each decision, in this order, so that you form your own view before the story gives you one:

**A. Are the reasons real?**
1. `rc_view.v2.py text ID`: read the verses in RP, the primary witness, and in SBLGNT and the WEB. What happens at each seam?
2. `rc_view.v2.py reasons ID`: the unit's own reasons. Grade them against the text:
   - **real**: they could only be about this passage. They name the words or the event at the actual seam, name the rival boundary by verse, give the rival's
     best argument and say what defeats it. If the confidence is not high, they say what the doubt is.
   - **thin**: nothing false, but one of those is missing or the reason could be pasted onto another passage. "No shared word" alone is thin.
   - **false**: a statement the reason rests on is not true of the text.
   Copy the words at the seam that you judged by, exactly as they stand in the text, into `seam_words`.

**B. Is the entry true to the records?** (hard decisions only)
3. `rc_view.v2.py readers ID`, `rc_view.v2.py changes ID` and `rc_view.v2.py endreview ID`: what each reader, the judge, the confirm readers and the change list say, and what was sent on.
4. `rc_view.v2.py entry ID`: the filed entry. Is each position given as its owner gave it? Is anything that bears on the decision left out: an objection, a rival, a question
   sent on, a change? Is the ruling's reason a reason, and did the named people decide it? Is the escalation true?

**C. Is the story true to the records?** (hard decisions only)
5. `rc_view.v2.py story ID`: each sentence with the files and places it rests on. Take it one statement at a time. Who said it, where, and did they say that? "Called it close"
   and "very close" are different words in the records: check which. Is the other side's case given at its real strength? Does it say what truly decided it?
   `still_open` should name everything the records leave open and nothing that is settled. A fault there is a story fault.
6. A story about where to divide the text should say what was at stake, who argued what, the other side's best case, what decided it and what is still open. A story about
   wording only should say what was wrong and that the boundary was kept. If something a later reader would need is missing, the verdict is `incomplete`.

**Absence needs a search.** When an entry or a story says or implies that only one reader said a thing, that nobody asked, that no question was sent on, or that there was
no objection, run `rc_view.v2.py search` over all the records, on the verse in both its forms (as 13:17 and as 13.17) and on the words, before you accept it. Do the same before
you write such a claim yourself.

Do not ask for a change of taste in the writing. Do not pass a statement you think is wrong because it is small.

{{MISSING_PART}}
{{WORDS_PART}}
If you find a statement in a unit itself that is false of the text, put it in `row_statements_false`. If the text itself shows a boundary to be wrong, and not only open to
another reading, put it in `boundary_wrong` with the verse that shows it. Neither is yours to settle: both go to the coordinating session first.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

{{PINS}}

## YOUR DELIVERABLE: `{{OUT}}\record_check_{{LANE}}.json`

```
{"lane": "{{LANE}}", "book": "Matt", "reviewer_model": "{{MODEL}}", "disputes_sha256": "<as verified>", "rows_sha256": "<as verified>",
 "decisions": [{"decision_id": "...", "seam_words": ["<exact words from RP, SBLGNT or the WEB>"], "grade": "real|thin|false", "grade_why": "<what makes it so, with the verse>",
    "entry": "true|false|incomplete", "entry_faults": [], "story": "true|false|incomplete", "story_faults": [], "statements_checked": 0, "note": "..."}],
 "units_checked": [{"decision_id": "...", "statements_checked": 0, "false": 0, "note": "<what you checked it against>"}],
 "words": [{"n": 1, "verse": "Matt.C.V", "word": "<RP word as printed>", "verdict": "true|false", "why": "<what shows it>"}],
 "decisions_missing": [{"decision_id": "...", "why": "<which part of the rule, and the record that shows it>"}],
 "front_faults": [],
 "row_statements_false": [{"decision_id": "...", "field": "...", "text": "<exact words>", "why": "...", "verse": "C:V"}],
 "boundary_wrong": [{"decision_id": "...", "verse": "C:V", "why": "..."}],
 "verdict": "pass|fail",
 "note": "<what you did not check, and anything a later reader should know>"}
```

- One object in `units_checked` for each of the {{N_UNITS}} units of part 1, and one object in `decisions` for each of the {{N_DEC}} decisions of part 2, in the order given. For the sample units, `entry` and `story` are `"none"`.
- A fault is `{"kind": "false|missing", "text": "<exact words of the entry or story; for missing, the sentence it belongs beside, or empty>", "record": "<RS|RF|judge|confirm|fixlist|fixlog|endreview|rows|text, and the place>", "why": "<what the record says>"}`.
- `statements_checked`: how many statements of the entry and story you checked against a record.
- `words` has the words of your share in the order printed (empty if your share has none). `decisions_missing` is empty unless your share has part D.
- `verdict` is `pass` only if no grade is false, every entry, story and word is true, and `decisions_missing`, `row_statements_false` and `boundary_wrong` are empty.
  Thin grades are reported and do not by themselves fail the check.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "{{LANE}}", "deliverable_sha256": "...", "verdict": "pass|fail", "grades": {"real": 0, "thin": 0, "false": 0}, "stories_false": ["..."], "stories_incomplete": ["..."],
"entries_false": ["..."], "entries_incomplete": ["..."], "words_false": ["..."], "decisions_missing": ["..."], "units_checked": 0, "row_statements_false": ["..."], "boundary_wrong": ["..."], "not_checked": ["..."],
"e19_selfreport": "<say that you ran no listing and no glob>", "limit": "a summary of results, not independent proof"}`
