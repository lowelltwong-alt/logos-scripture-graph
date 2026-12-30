# RULING BRIEF: two disputed divisions in Mark (M8_fable, lean process, OW-49)

LANE-MODEL: {{MODEL}}

Two places in Mark can be divided in two ways. You are the judge who decides both. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. The
rows are candidate-only, NON-AUTHORIZING research. This brief is binding.

The packet does not say which division is in use now, who argued for which, or how many did. Do not look for it, and do not guess at
it in your ruling.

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
- Do not open any file or folder under `SP\Mark` that is not pinned below, any other book's folder, or any other model's chunking of
  Mark. Do not search the web.
- **Python:** run script files only, with `python -B`, `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1`. Never use `python -c` or
  `python -`.
- **The tools you may RUN**, and no others: `SP\Mark\review\assemble_ruling.py`, as named under FINISH, and the word lookup
  `python -B SP\Mark\review\word_lookup.py {{WORDS}}` with `verse 4:12`, `word G3466` or `rules` (run `rules` once, first).

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

{{PINS}}

## THE RULING

1. Read `SP\..\BIBLE_CHUNKING_METHOD.v9.md`, lines {{METHOD_LINES}} and no other part: what a chunk is, and what evidence licenses a
   boundary. Then read `RULING_rules.md` whole: this book's rules for witnesses, unit types and confidence. Do not open the book's
   strategy itself: other parts of it speak of these places.
2. **Read `RULING_text.md` whole, every verse in all three texts, and divide both stretches yourself, before you open the case.** Write
   `{{OUT}}\FIRST.json`: `{"stretches": [{"q": 1, "seams": ["C:V/C:V"]}, {"q": 2, "seams": ["C:V/C:V"]}]}`. A seam is the last verse before a cut
   and the first verse after it. Do not change this file later.
3. **Then read `RULING_case.md` whole.** It gives both divisions of each place, the case for each, what is not in dispute, and how the
   book divides three places that both cases cite. Open the files themselves, never a filtered or shortened copy. What your tools
   showed you is measured, separately for the case and for each of the three texts, and a part-read is sent back.
4. Rule. You are free to take Division 1, Division 2, or a third division of the same verses. The outer edges are not in dispute: your
   spans must cover the window exactly once, in order.
   - Weigh signals the text itself gives: time, place, cast, action, speech frames, repeated words, and what each part needs from the
     other to be understood. RP is primary; give the SBLGNT reading where it differs and the point rests on it.
   - Test each point of each case against its verses before you use it. A parallel counts only as far as the places are really alike.
   - Where the evidence really is even, say so, still choose, and set the confidence to match.
   - State no church's, school's or teacher's teaching.
5. If a point in either case is false, or cites a parallel the wrong way, list it in `wrong_in_the_arguments`.

## FINISH

Write `{{OUT}}\ANSWERS.json`:

```
{"rulings": [{"q": 1, "spans": ["Mark.C.V-Mark.C.V"], "confidence": {"Mark.C.V-Mark.C.V": "high | medium | medium_low | low"},
  "ruling_in_plain_words": "<four to eight plain sentences for a reader who is not a specialist: what was at stake, what each side
   said, what decided it. No division numbers, no process words.>",
  "decided_by": "<the evidence that decided it, for a specialist>", "best_case_against": "<the strongest case for the other side>",
  "why_it_did_not_win": "...", "what_would_change_it": "...", "still_open": "<or: nothing>",
  "evidence": [{"claim": "<what it shows>", "ref": "C:V", "words": "<words copied from that verse in RP, SBL or WEB>"}],
  "wrong_in_the_arguments": [{"where": "<Division 1 or 2, and the point's number>", "what": "...", "should_say": "..."}]}]}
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
