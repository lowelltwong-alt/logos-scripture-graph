# RULING BRIEF: how the last speech of Luke 21 is divided (M8_fable, lean process, OW-49)

LANE-MODEL: {{MODEL}}

The speech of Luke 21:10-21:36 can be divided in more than one way. You are the judge who decides two seams in it, 21:19/21:20 and
21:33/21:34, together. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. The rows are candidate-only, NON-AUTHORIZING research. This brief is
binding.

The packet does not say which division is in use now, who argued for which, or how many did. Do not look for it before your ruling is
written, and do not guess at it in your ruling.

**What is wanted.** One ruling on both seams, on the evidence of the text. A close call is a fair answer: say how close, and set the
confidence to match.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, with `work\` in it. Write straight into it.
**Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is
a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. State in your final
message that you ran no listing and no glob. Never open any session or agent transcript, `.output` file or compaction
summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole by its exact path, then the text file, then your own
`{{OUT}}\FIRST.json`, then the case file if `FIRST.json` is written, then the
rows file if `ANSWERS.json` is written. Nothing else may be used to rebuild.

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Every file you write goes under `{{OUT}}`.
- Never run git, never write a receipt, never touch any registry.
- Do not open any file or folder under `SP\Luke` that is not pinned below, any other book's folder, or any other model's chunking of
  Luke. Do not search the web.
- **Python:** run script files only, with `python -B`, `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1`. Never use `python -c` or
  `python -`.
- **The tools you may RUN**, and no others: `SP\Luke\review\assemble_ruling.py`, as named under FINISH, and the word lookup
  `python -B SP\Luke\review\word_lookup.py {{WORDS}}` with `verse 5:12`, `word G3014` or `rules` (run `rules` once, first).

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

{{PINS}}

## THE RULING

1. Read `SP\..\BIBLE_CHUNKING_METHOD.v9.md`, lines {{METHOD_LINES}} and no other part: what a chunk is, and what evidence licenses a
   boundary. Then read `RULING_rules.md` whole: this book's rules for witnesses, seams inside a speech, unit types and size. Do not
   open the book's strategy itself: other parts of it speak of these verses.
2. **Read `RULING_text.md` whole, every verse in all three texts, and divide 21:5-21:38 yourself, before you open the case.** Write
   `{{OUT}}\FIRST.json`: `{"seams": ["C:V/C:V"], "why": {"C:V/C:V": "<one sentence>"}}`. A seam is the last verse before a cut and the
   first verse after it. Do not change this file later.
3. **Then read `RULING_case.md` whole.** For each of the two seams it gives the case for a cut and the case for none, the facts of the
   editions, and the places the arguments cite. Open the files themselves, never a filtered or shortened copy. What your tools showed
   you is measured, separately for the case, the rows and each of the three texts, and a part-read is sent back.
4. **Rule on both seams together**, and write `ANSWERS.json` as below. The outer edges and the seam at 21:28/21:29 are not in dispute.
   - Weigh signals the text itself gives: speech frames, form, address, subject, repeated words, and what each part needs from the
     other to be understood. RP is primary; give the SBLGNT reading where it differs and the point rests on it.
   - Let Scripture interpret Scripture: where another verse of Luke shows how a word or a form works, use it, and say how alike the
     places really are.
   - Test each point of each case against its verses before you use it.
   - Say which rule on cuts inside a speech you follow, and follow the same rule at both seams. If you cut at one and not at the other,
     name the difference between the two places that decides it.
   - Where the evidence really is even, say so, still choose, and set the confidence to match.
   - If the text calls for a cut at another verse of 21:10-21:36, name it in `other_cuts_seen` with its reason. It is not ruled on here.
   - State no church's, school's or teacher's teaching.
5. If a point in either case is false, or cites a place the wrong way, list it in `wrong_in_the_arguments`.
6. **After `ANSWERS.json` is written, open `RULING_rows.md` and read it whole.** Write `{{OUT}}\AFTER_ROWS.json`: `{"ruling_changes": false,
   "why": "<one or two sentences>", "wrong_in_the_rows": [{"where": "<verses and field>", "what": "...", "should_say": "..."}]}`. If the
   rows give you a reason from the text that you had not weighed and it changes your ruling, set `ruling_changes` to true, say what
   changed it, and add `"new_rulings"` in the form of `rulings` below. Do not change `ANSWERS.json`. Both stay in the record.

## FINISH

Write `{{OUT}}\ANSWERS.json`:

```
{"rulings": [{"seam": "21:19/21:20", "cut": true, "confidence": "high | medium | medium_low | low",
  "ruling_in_plain_words": "<four to eight plain sentences for a reader who is not a specialist: what was at stake, what each side
   said, what decided it. No seam numbers, no process words.>",
  "decided_by": "<the evidence that decided it, for a specialist>", "best_case_against": "<the strongest case for the other side>",
  "why_it_did_not_win": "...", "what_would_change_it": "...", "still_open": "<or: nothing>",
  "evidence": [{"claim": "<what it shows>", "ref": "C:V", "words": "<words copied from that verse in RP, SBL or WEB>"}],
  "wrong_in_the_arguments": [{"where": "<the case and the point's number>", "what": "...", "should_say": "..."}]},
  {"seam": "21:33/21:34", "...": "the same fields"}],
 "rule_followed": "<the rule on cuts inside a speech, and how it applies at each seam>",
 "are_the_two_places_alike": "<yes or no, and in what>", "other_cuts_seen": [{"seam": "C:V/C:V", "why": "..."}]}
```

Give three or more pieces of evidence for each seam. When `AFTER_ROWS.json` is written too, run, as one line with SP written out in full:
`python -B SP\Luke\review\assemble_ruling.py --todo {{TODO}} --out-dir {{OUT}} --model {{MODEL}}`.
It checks the form and that every quoted word stands in its verse, and writes `ruling.json`. If it refuses, correct the file it names and
run it again; `FIRST.json` stays as it was. Do not write or edit `ruling.json` by hand.

Budget: about {{CALLS}} tool calls.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "{{ATTEMPT}}", "rulings": [{"seam": "21:19/21:20", "cut": true, "confidence": "...", "one_line": "..."}, {"seam": "21:33/21:34", "cut": true, "confidence": "...", "one_line": "..."}],
 "first_division_matched_the_ruling": {"21:19/21:20": true, "21:33/21:34": true}, "changed_after_the_rows": false, "word_lookups": 0,
 "ruling_sha256": "<sha256 of ruling.json>", "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "a summary of results, not independent proof"}
```
