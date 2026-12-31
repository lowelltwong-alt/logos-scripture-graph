# RULING BRIEF, SECOND SITTING: the question, the two cases and the rows (M8_fable, lean process, OW-49)

LANE-MODEL: {{MODEL}}

Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. This brief continues the first one, whose rules on E-19, exact paths, governance, Python
and tools still bind you. Your `FIRST.json` is frozen: never change it.

The case does not say which division is in use now, who argued for which, or how many did. Do not look for it before your ruling is
written, and do not guess at it in your ruling.

**What is wanted.** One ruling on the seam the case names, on the evidence of the text. A close call is a fair answer: say how close, and
set the confidence to match.

**If your context is compacted:** first re-read the first brief and this one whole, by their exact paths, then the text file, then your
`FIRST.json`, then the case file, then `ANSWERS.json` and the rows file if `ANSWERS.json` is written. Nothing else may be used to rebuild.

**From this sitting on you may also RUN the word lookup** `bash {{SPF}}/Acts/writer_lanes/run_py.sh {{SPF}}/Acts/review/word_lookup.py {{WORDS}}`
with `verse 21:30`, `word G3014`, `parsed` or `rules` (run `rules` once, before your first claim about a word). Its rules bind you: a lexicon
entry is that lexicon's claim; a count belongs to one edition; where the editions are PARSED DIFFERENTLY, cite both and choose neither.
**Never open the data files behind it**; look words up. You may also read the three editions by script and import the loader, as pinned below.

## PINNED INPUTS FOR THIS SITTING

{{PINS}}

## THE SECOND SITTING

4. **Read `RULING_case.md` whole.** It names the seam, gives the case for a cut and the case for none, the facts of the editions, and the
   places the arguments cite. Open the file itself, never a filtered or shortened copy. What your tools showed you is measured, separately
   for the case, the rows and each of the three texts, and a part-read is sent back.
5. **Rule on the seam**, and write `{{OUT}}\ANSWERS.json` as below. The edges the case names are not in dispute.
   - Weigh the signals the text itself gives, as in the first sitting. RP is primary; give the SBLGNT reading where it differs and the
     point rests on it.
   - Let Scripture interpret Scripture: where another verse of Acts shows how a word or a form works, use it, and say how alike the places
     really are.
   - Test each point of each case against its verses before you use it. If a point is false, or cites a place the wrong way, list it in
     `wrong_in_the_arguments`.
   - Say which rule on where a speech's frame and its unit begin you follow.
   - Where the evidence really is even, say so, still choose, and set the confidence to match.
   - If your first division differs from your ruling, say in `decided_by` or `still_open` what moved you.
   - If the text calls for a cut at another verse of the stretch, name it in `other_cuts_seen` with its reason. It is not ruled on here.
   - State no church's, school's or teacher's teaching.
6. **After `ANSWERS.json` is written, open `RULING_rows.md` and read it whole.** Write `{{OUT}}\AFTER_ROWS.json`: `{"ruling_changes": false,
   "why": "<one or two sentences>", "wrong_in_the_rows": [{"where": "<verses and field>", "what": "...", "should_say": "..."}]}`. If the
   rows give you a reason from the text that you had not weighed and it changes your ruling, set `ruling_changes` to true, say what
   changed it, and add `"new_rulings"` in the form of `rulings` below. Do not change `ANSWERS.json`. Both stay in the record.

## FINISH

Write `{{OUT}}\ANSWERS.json`:

```
{"rulings": [{"seam": "<the seam the case names>", "cut": true, "confidence": "high | medium | medium_low | low",
  "ruling_in_plain_words": "<four to eight plain sentences for a reader who is not a specialist: what was at stake, what each side
   said, what decided it. No seam numbers, no process words.>",
  "decided_by": "<the evidence that decided it, for a specialist>", "best_case_against": "<the strongest case for the other side>",
  "why_it_did_not_win": "...", "what_would_change_it": "...", "still_open": "<or: nothing>",
  "evidence": [{"claim": "<what it shows>", "ref": "C:V", "words": "<words copied from that verse in RP, SBL or WEB>"}],
  "wrong_in_the_arguments": [{"where": "<the case and the point's number>", "what": "...", "should_say": "..."}]}],
 "rule_followed": "<the rule on where a speech's frame and its unit begin, and how it applies here>", "other_cuts_seen": [{"seam": "C:V/C:V", "why": "..."}]}
```

Give three or more pieces of evidence. When `AFTER_ROWS.json` is written too, run, as one line with SP written out in full:
`bash {{SPF}}/Acts/writer_lanes/run_py.sh {{SPF}}/Acts/review/assemble_ruling.py --todo {{TODO}} --out-dir {{OUTF}} --model {{MODEL}} --step final`.
It checks the form, that `FIRST.json` is unchanged and that every quoted word stands in its verse, and writes `ruling.json`. If it refuses,
correct the file it names and run it again. Do not write or edit `ruling.json` by hand.

Budget: about {{CALLS}} tool calls for this sitting.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "{{ATTEMPT}}", "sitting": 2, "rulings": [{"seam": "...", "cut": true, "confidence": "...", "one_line": "..."}],
 "first_division_matched_the_ruling": true, "changed_after_the_rows": false, "word_lookups": 0,
 "files_read_whole": {"RULING_case.md": "yes | no", "RULING_rows.md": "yes | no"}, "order_kept": "yes | no, and what was opened early",
 "ruling_sha256": "<sha256 of ruling.json, as the checker printed it>", "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}],
 "not_checked": ["..."], "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "one judge's reading, not independent proof"}
```
