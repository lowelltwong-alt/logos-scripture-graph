# RULING BRIEF: two disputed divisions in Mark (M8_fable, lean process, OW-49)

LANE-MODEL: {{MODEL}}

Mark's 121 candidate rows were read by two independent readers. They agree on every division except at two places. Lowell ruled
that Fable decides where the readers disagree on a boundary. You are that judge. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You
did not write these rows and you are not one of the readers. The rows are candidate-only, NON-AUTHORIZING research. This brief is
binding.

**What is wanted.** Two rulings, each on its own evidence: how is 11:1-11:11 divided, and how is 13:1-13:4 divided? Your ruling is applied
as you give it. A close call is a fair answer: say how close, and set the confidence to match.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, with `work\` in it. Write straight into it.
**Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is
a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. State in your final
message that you ran no listing and no glob. Never open any session or agent transcript, `.output` file or compaction
summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole by its exact path, then the text file, then your own
`{{OUT}}\FIRST.json`, then the case file if `FIRST.json` is written. Nothing else may be used to rebuild.

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Every file you write goes under `{{OUT}}`.
- Never run git, never write a receipt, never touch any registry.
- Do not open the two readers' files, the writers' folders, Mark's receipts or its `CYCLE_STATE.md`, any other book's folder,
  or any other model's chunking of Mark. Do not search the web.
- **Python:** run script files only, with `python -B`, `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1`. Never use `python -c` or
  `python -`.
- **The tools you may RUN**, and no others: `SP\Mark\review\assemble_ruling.py`, as named under FINISH, and the word lookup
  `python -B SP\Mark\review\word_lookup.py {{WORDS}}` with `verse 4:12`, `word G3466` or `rules` (run `rules` once, first).

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

{{PINS}}

## THE RULING

1. Read `SP\..\BIBLE_CHUNKING_METHOD.v9.md`, lines {{METHOD_LINES}} and no other part: what a chunk is, and what evidence licenses a
   boundary. Then read `SP\Mark\book_strategy_Mark.md` §3 and §5 to §7: the witness rules, the parents, the unit types and the
   confidence ceilings.
2. **Read `RULING_text.md` whole and divide both stretches yourself, before you open the case.** Write `{{OUT}}\FIRST.json`:
   `{"stretches": [{"q": 1, "seams": ["C:V/C:V"]}, {"q": 2, "seams": ["C:V/C:V"]}]}`. A seam is the last verse before a cut and the first
   verse after it. Do not change this file later.
3. **Then read `RULING_case.md` whole.** It gives the rows as they stand, both positions in their holders' own words, what each reader
   had marked before seeing any row, the editions' paragraphs, and how the book is divided elsewhere. Open the files themselves,
   never a filtered or shortened copy. What your tools showed you is measured, and a part-read is sent back.
4. Rule. You are free to take Position A, Position B, or a third division of the same verses. The outer edges are not in dispute: your
   spans must cover the window exactly once, in order.
   - Weigh signals the text itself gives: time, place, cast, action, speech frames, repeated words, and what each part needs from the
     other to be understood. RP is primary; give the SBLGNT reading where it differs and the point rests on it.
   - Test each argument against its verses before you use it. A parallel counts only as far as the places are really alike.
   - Which readers marked what, who holds which position, and how many, are not reasons. A division stands on its evidence.
   - Where the evidence really is even, say so and prefer what the method's lines say to do in a tie. If they say nothing, keep the rows
     as they stand.
   - State no church's, school's or teacher's teaching.
5. If a ruling shows that a sentence in a row is false or cites a parallel the wrong way, list it in `wrong_in_the_arguments`.

## FINISH

Write `{{OUT}}\ANSWERS.json`:

```
{"rulings": [{"q": 1, "spans": ["Mark.C.V-Mark.C.V"], "confidence": {"Mark.C.V-Mark.C.V": "high | medium | medium_low | low"},
  "ruling_in_plain_words": "<four to eight plain sentences for a reader who is not a specialist: what was at stake, what each side
   said, what decided it. No row ids, no process words.>",
  "decided_by": "<the evidence that decided it, for a specialist>", "best_case_against": "<the strongest case for the other side>",
  "why_it_did_not_win": "...", "what_would_change_it": "...", "still_open": "<or: nothing>",
  "evidence": [{"claim": "<what it shows>", "ref": "C:V", "words": "<words copied from that verse in RP, SBL or WEB>"}],
  "wrong_in_the_arguments": [{"where": "<row id, or Position A or B>", "what": "...", "should_say": "..."}]}]}
```

Give three or more pieces of evidence for each question. Then run, as one line with SP written out in full:
`python -B SP\Mark\review\assemble_ruling.py --todo {{TODO}} --first {{OUT}}\FIRST.json --answers {{OUT}}\ANSWERS.json --model {{MODEL}} --out {{OUT}}\ruling.json`.
It checks the form and that every quoted word stands in its verse. If it refuses, correct `ANSWERS.json` and run it again. Do not write or
edit `ruling.json` by hand.

Budget: about {{CALLS}} tool calls.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "{{ATTEMPT}}", "rulings": [{"q": 1, "spans": ["..."], "confidence": {}, "one_line": "..."}],
 "first_division_matched_the_ruling": {"1": true, "2": true}, "word_lookups": 0, "ruling_sha256": "<sha256 of ruling.json>",
 "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "a summary of results, not independent proof"}
```
