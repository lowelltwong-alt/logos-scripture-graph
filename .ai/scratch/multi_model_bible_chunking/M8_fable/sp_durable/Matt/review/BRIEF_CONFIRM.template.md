# CONFIRM BRIEF: the one check of Matthew's changed rows (M8_fable, lean process, OW-49)

LANE-MODEL: {{MODEL}}

Matthew's rows were read by two independent readers. The changes they asked for, and corrections of wording and fact that a later check
asked for, were then made in several batches by claude-opus-5-5. You are the last check before the book closes. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You did
not write these rows, and you are not one of the two readers. The rows are candidate-only, NON-AUTHORIZING research. This
brief is binding.

{{SITTING}}**What is wanted.** For the changed rows, their neighbours and any where a change was refused: do both edges hold, and is what the row says
about the text true? For the changes that were asked for: is each one settled? Nobody reads these rows again before they are
published, so a pass you give without checking is an error that stays.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, with `work\` in it. Write straight into it.
**Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is
a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. State in your final
message that you ran no listing and no glob. Never open any session or agent transcript, `.output` file or compaction
summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole by its exact path, then your own files, `{{OUT}}\E{{FIRST}}.json`, `{{OUT}}\A{{FIRST}}.json` and so on, then
go on with the first step that is missing. Nothing else may be used to rebuild.

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Every file you write goes under `{{OUT}}`.
- Never run git, never write a receipt, never touch any registry.
- Do not open the two readers' files, the writers' folders, Matthew's receipts or its `CYCLE_STATE.md`, any other book's folder,
  or any other model's chunking of Matthew. Do not search the web.
- **Python:** run script files only, with `python -B`, `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1`. Never use `python -c` or
  `python -`.
- **The tools you may RUN**, and no others: `SP\Matt\review\open_part.py`, as named under THE CHECK and FINISH, `SP\Matt\review\assemble_confirm.py`, as named under FINISH, and the word lookup
  `python -B SP\Matt\review\word_lookup.py {{WORDS}}` with `verse C:V` (chapter and verse), `word G0000` (the word's number) or `rules` (run `rules` once, before your first lookup).

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

{{PINS}}

## THE CHECK

**First**, read `SP\..\BIBLE_CHUNKING_METHOD.v9.md`, lines {{METHOD_LINES}} and no other part: what a chunk is, and what
evidence licenses a boundary.

**Then divide all your texts, before anything else.** Your {{N_PARTS}} parts of the packet are {{FIRST}} to {{LAST}}. Steps 1 and 2 for part {{FIRST}}, and the same
for each part after it, in order. Until all your divisions are saved, open neither the files that hold a whole edition (`Matt_rp.txt`, `Matt_sbl.txt`, `Matt_web_clean.txt`) nor the plan nor any rows, and look no word up.

1. **Read `P{{FIRST}}_text.md` whole.** It holds passages of Matthew in RP, SBLGNT and the WEB. Nothing in it shows how we divide the book; a passage may begin or end in the middle of a unit.
2. **Divide the passages yourself**, and save your division as `{{OUT}}\E{{FIRST}}.json`: every verse where the text begins a new unit, whether
   that is clear or close, and why; and the verses where you doubt. A verse stands once in a passage: as a start (then "close" says that you were unsure) or as a doubt, never as both. In these files both Greek texts are set in small letters, and the WEB has an opening quotation mark only where a speech opens; neither says anything about the units. Judge every passage from its own words. Do it before you know our rows:
   once you have seen them, a judgement of your own is no longer possible.

**Only when all {{N_PARTS}} divisions are saved**, read §3 of `SP\Matt\book_strategy_Matt.md`, the witness rules, and no other part of it: it says how our rows treat a few
of these places, so it comes after your own division. Then steps 3 to 5 for part {{FIRST}}, and the same for each part after it, in order:

3. **Open the rows** with `python -B SP\Matt\review\open_part.py open --todo {{TODO}} --out {{OUT}} --part {{FIRST_N}}`. It checks your file, seals it,
   writes `{{OUT}}\P{{FIRST}}_rows.md` and lists every place where your division and the rows differ. It refuses if your division is not saved. Never change
   `E{{FIRST}}.json` after that, and never open a rows file by another way.
4. **Read `{{OUT}}\P{{FIRST}}_rows.md` whole**, judge its rows and changes as set out below, and answer every listed difference in `edges`: does the row's
   edge stand, or yours? Go back to the verses for each one. That you drew it otherwise is no reason, and that it stands in the row is none either.
   If you keep your own, the row there fails with kind `boundary`.
5. **Write `{{OUT}}\A{{FIRST}}.json`.** Only then open the rows of the next part.

Open the files themselves, never a filtered or shortened copy. What your tools showed you is measured, separately for the rows and for each of the
three texts, and a part-read is sent back. If a tool cuts a file short, read the rest of it by line range before you judge anything in it. The
order of your steps is measured too. A row stands in one part only; the verses around it stand in the same part.

For every row marked CHANGED:

1. Read its verses in RP, SBLGNT and the WEB. Do both edges fall where the text itself begins and ends something?
2. Read the field's BEFORE, and the same field in the whole row below it. Is the fault gone, and is every new sentence true of the verses it cites? Open each verse
   a new sentence names. Look up each new count, parsing or word meaning; do not take it from the row.
3. Read the whole row as it stands. Does any part of it still say the old thing, or contradict the new sentence?

For every neighbour: does it still meet the changed row at the right seam, and does it say anything the change made false?
For every item under a rows file's first heading, "The changes that were asked for in these rows": is it settled? Where a change was asked for and not made, whether the writer or a ruling refused it,
check that refusal against the text. If it holds, answer `settled: true` with a note saying which words of which verse bear it
out; if not, `settled: false`, with what should stand. The changed rows may also show a change that should not have been made.
{{TABLE}}

**Verdicts.** `pass`: both edges hold and nothing the row says about the text is wrong. `fail`, kind `boundary`: the text
supports other edges. `fail`, kind `fact`: a statement is false about the text, or a tier makes a claim look better founded
than it is. Style is never a fail. A fail needs a note a fixer can act on: the verse, the words, and what should stand.
Do not fail a row only because you would have cut elsewhere: say which reading the text supports better, and why.

## MATTHEW'S FACTS YOU NEED

1. RP (Robinson-Pierpont, Byzantine) is the primary Greek witness. SBLGNT is the second and must be disclosed where the two
   differ and the difference bears on an edge. Verse numbers follow the World English Bible. Paragraph marks of any
   edition inform and never decide. A sign in SBLGNT marks a place where editions vary, not a difference by itself.
2. SBLGNT does not print {{ABSENT}}. That alone is no reason for or against a seam. At one place in chapter 23 the verse numbers of SBLGNT do not
   match its words; §3 of the plan, which you read after your own division, says where and how. The praise at the end of 6:13 stands in RP and the WEB and not in SBLGNT.
3. What the rows say about particular places stands at the head of each rows file.
4. A row's reasons argue from Matthew's own text. Other uses of a word in the New Testament may stand in `device_notes`, with
   their source; they decide no seam. Let Scripture's own use of a word test what a row says the word means. Never let a disputed
   doctrine move an edge, and never settle one.
5. The tiers in parentheses (EXTRACTED, MEASURED, REPORTED, INFERRED, ASSUMED) say how a thing is known. A wrong tier matters
   only where it makes a claim look better founded than it is.
6. Low confidence, honestly held, is not a fault.

## THE FILES YOU WRITE

For each part, first your own division, `{{OUT}}\E{{FIRST}}.json` to `{{OUT}}\E{{LAST}}.json`, with exactly the passages of the text file, in order:

```
{"part": {{FIRST_N}},
 "passages": [{"from": "C:V", "to": "C:V",
   "starts": [{"at": "C:V", "sure": "clear", "why": "..."}, {"at": "C:V", "sure": "close", "why": "..."}],
   "doubts": [{"at": "C:V", "why": "..."}], "none": ""}]}
```

A start is a verse where a new unit begins; do not list the first verse of a passage, since you cannot see what stands before it. If no unit begins inside a passage,
leave `starts` empty and say why in `none`. Then, after the rows:

One for each part, `{{OUT}}\A{{FIRST}}.json` to `{{OUT}}\A{{LAST}}.json`, with that part's rows and items and no others:

```
{"reviewer_model": "{{MODEL}}",
 "edges": [{"at": "C:V", "keep": "row", "why": "..."}, {"at": "C:V", "keep": "mine", "why": "..."}],
 "rows": [{"decision_id": "M8-Matt-050", "verdict": "pass", "note": ""},
          {"decision_id": "M8-Matt-051", "verdict": "fail", "kind": "fact", "note": "..."}],
 "items": [{"n": 1, "settled": true, "note": ""}, {"n": 2, "settled": false, "note": "..."}],
 "renumbered_table_read": true,
 "open_end_rulings": [{"span": "Matt.C.V-Matt.C.V", "ruling": "accept", "reason": "..."}]}
```

The ids and verdicts above show the form only. {{TABLE_FLAG}} `open_end_rulings` is for these spans, and empty if none: {{OPEN_ENDS}}.

## FINISH

Run `python -B SP\Matt\review\open_part.py finish --todo {{TODO}} --out {{OUT}}`. It checks the order of your files and that every difference has an answer,
and writes `own_first.json`. Then run `python -B SP\Matt\review\assemble_confirm.py --todo {{TODO}} --answers {{ANSWERS}} --rows {{FINAL}} --model
{{MODEL}} --writer-model claude-opus-5-5 --own-first {{OUT}}\own_first.json --out {{OUT}}\confirm.json` as one line, with SP written out in full. It checks that
every row and item has one answer and writes `confirm.json`. If it refuses, correct the answer file it names and run it again. Do not
write or edit `confirm.json` by hand.

Budget: about {{CALLS}} tool calls. If you run short, say in your final message where you stopped: a part-check is reported
as a part-check.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "{{ATTEMPT}}", "rows_judged": 0, "verdict": "pass | fail", "boundary_failures": [{"decision_id": "...", "why": "..."}],
 "fact_failures": [{"decision_id": "...", "why": "..."}], "items_not_settled": [{"n": 0, "why": "..."}],
 "differences_from_your_own_division": 0, "of_these_you_kept_your_own": 0,
 "word_lookups": 0, "own_first_sha256": "<sha256 of own_first.json>", "confirm_sha256": "<sha256 of confirm.json>",
 "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "a summary of results, not independent proof"}
```
