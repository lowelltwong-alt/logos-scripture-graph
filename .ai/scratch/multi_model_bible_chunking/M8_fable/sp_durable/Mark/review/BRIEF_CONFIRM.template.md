# CONFIRM BRIEF: the one check of Mark's changed rows (M8_fable, lean process, OW-49)

LANE-MODEL: {{MODEL}}

Mark's rows were read by two independent readers, and the changes they asked for were then made in one batch by
claude-opus-5-5. You are the last check before the book closes. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. You did
not write these rows, and you are not one of the two readers. The rows are candidate-only, NON-AUTHORIZING research. This
brief is binding.

{{SITTING}}**What is wanted.** For {{N_JUDGE}} rows, the changed ones, their neighbours and any where a change was refused: do both edges hold, and is what the row says
about the text true? For {{N_ITEMS}} asked changes: is each one settled? Nobody reads these rows again before they are
published, so a pass you give without checking is an error that stays.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, with `work\` in it. Write straight into it.
**Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is
a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. State in your final
message that you ran no listing and no glob. Never open any session or agent transcript, `.output` file or compaction
summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole by its exact path, then your own files, `{{OUT}}\D{{FIRST}}.json`, `{{OUT}}\A{{FIRST}}.json` and
so on, then go on with the first part that lacks one: a part with a D file and no A file has its rows file read again. Nothing else may be used to
rebuild. Say in your final message that it happened.

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Every file you write goes under `{{OUT}}`.
- Never run git, never write a receipt, never touch any registry.
- Do not open the two readers' files, the writers' folders, Mark's receipts or its `CYCLE_STATE.md`, any other book's folder,
  or any other model's chunking of Mark. Do not search the web.
- **Python:** run script files only, with `python -B`, `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1`. Never use `python -c` or
  `python -`.
- **The tools you may RUN**, and no others: `SP\Mark\review\assemble_confirm.py`, as named under FINISH, and the word lookup
  `python -B SP\Mark\review\word_lookup.py {{WORDS}}` with `verse 4:12`, `word G3466` or `rules` (run `rules` once, first).

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

{{PINS}}

## THE CHECK

**First**, read `SP\..\BIBLE_CHUNKING_METHOD.v9.md`, lines {{METHOD_LINES}} and no other part: what a chunk is, and what
evidence licenses a boundary. Then read `SP\Mark\book_strategy_Mark.md` §3 and §5 to §7: the witness rules, the parents, the
unit types and the confidence ceilings.

**Then work through your {{N_PARTS}} parts, {{FIRST}} to {{LAST}}, in order. Each part has three steps, and their order is checked from the record:**

1. **The text alone.** Read `P{{FIRST}}_text.md` whole, and do not open its rows file yet. From the text, decide where one passage ends and the
   next begins, and write `{{OUT}}\D{{FIRST}}.json` (its form is below). Weigh the two Greek texts and the WEB, the time, the place, the people, the
   subject and the way the speech or the story opens and closes. A place that could go either way goes in as unsure; that is an honest answer.
2. **The rows.** Only when `D{{FIRST}}.json` is saved, read `P{{FIRST}}_rows.md` whole. Do not change `D{{FIRST}}.json` afterwards.
3. **The verdicts.** Judge its rows and its changes and write `{{OUT}}\A{{FIRST}}.json`. Where a row's edge and your own list differ, say in that
   row's note what your list had, and which reading the text supports better and why. A difference is not a fail by itself.

Only then open the next part. Open the files themselves, never a filtered or shortened
copy. What your tools showed you is measured, separately for the rows and for each of the three texts, and a part-read is sent back.
If a tool cuts a file short, read the rest of it by line range before you judge anything in it. A row stands in one part only; the
verses around it stand in the same part.

For every row marked CHANGED:

1. Read its verses in RP, SBLGNT and the WEB. Do both edges fall where the text itself begins and ends something?
2. Read the field's BEFORE, and the same field in the whole row below it. Is the fault gone, and is every new sentence true of the verses it cites? Open each verse
   a new sentence names. Look up each new count, parsing or word meaning; do not take it from the row. When a row says that a word or a
   phrase stands in certain verses only, look for every form of it (case, number, person, tense and spelling), in both editions.
3. Read the whole row as it stands. Does any part of it still say the old thing, or contradict the new sentence?

For every neighbour: does it still meet the changed row at the right seam, and does it say anything the change made false?
For every item under a rows file's first heading, "Part 1. The changes that were asked for in these rows": is it settled? Where a change was asked for and not made, whether the writer or a ruling refused it,
check that refusal against the text. If it holds, answer `settled: true` with a note saying which words of which verse bear it
out; if not, `settled: false`, with what should stand. The changed rows may also show a change that should not have been made.
{{TABLE}}

**Verdicts.** `pass`: both edges hold and nothing the row says about the text is wrong. `fail`, kind `boundary`: the text
supports other edges. `fail`, kind `fact`: a statement is false about the text, or a tier makes a claim look better founded
than it is. Style is never a fail. A fail needs a note a fixer can act on: the verse, the words, and what should stand.
Do not fail a row only because you would have cut elsewhere: say which reading the text supports better, and why.

## MARK'S FACTS YOU NEED

1. RP (Robinson-Pierpont, Byzantine) is the primary Greek witness. SBLGNT is the second and must be disclosed where the two
   differ and the difference bears on an edge. Verse numbers follow the World English Bible. Paragraph marks inform and
   never decide.
2. The editions divide a verse at different words in at least two places: 6:27/6:28 and 7:21/7:22. A row that quotes RP there
   by RP's own numbering is not wrong. SBLGNT does not print {{ABSENT}}; that alone is no reason for or against a seam.
3. **16:9-20, decided by the owner (2026-12-14):** these rows are graded on boundary evidence like any other row, with a note
   of SBLGNT's double brackets, and 16:9-20 is one parent. The passage's textual standing is never a reason for a seam, a
   grade or a lower confidence.
4. Where the editions parse a word differently, a row must cite both and choose neither.
5. Low confidence, honestly held, is not a fault.

## THE FILES YOU WRITE

Two for each part. First, before you open the part's rows, `{{OUT}}\D{{FIRST}}.json` to `{{OUT}}\D{{LAST}}.json`:

```
{"part": {{FIRST_N}}, "reviewer_model": "{{MODEL}}",
 "edges": [{"after": "Mark.C.V", "before": "Mark.C.V", "why": "a few words from the text"}],
 "unsure": [{"after": "Mark.C.V", "before": "Mark.C.V", "why": "..."}]}
```

`edges` holds every place in the part where you would end one passage and begin the next, the first and the last verse not marked (context)
included where the context lets you judge them. `unsure` holds the places that could go either way; a place stands in one list only.

Then `{{OUT}}\A{{FIRST}}.json` to `{{OUT}}\A{{LAST}}.json`, with that part's rows and items and no others:

```
{"reviewer_model": "{{MODEL}}",
 "rows": [{"decision_id": "W5-001", "verdict": "pass", "note": ""},
          {"decision_id": "W5-002", "verdict": "fail", "kind": "fact", "note": "..."}],
 "items": [{"n": 1, "settled": true, "note": ""}, {"n": 2, "settled": false, "note": "..."}],
 "renumbered_table_read": true,
 "open_end_rulings": [{"span": "Mark.C.V-Mark.C.V", "ruling": "accept", "reason": "..."}]}
```

The ids and verdicts above show the form only. {{TABLE_FLAG}} `open_end_rulings` is for these spans, and empty if none: {{OPEN_ENDS}}.

## FINISH

Run `python -B SP\Mark\review\assemble_confirm.py --todo {{TODO}} --answers {{ANSWERS}} --rows {{FINAL}} --model
{{MODEL}} --writer-model claude-opus-5-5 --out {{OUT}}\confirm.json` as one line, with SP written out in full. It checks that
every row and item has one answer and writes `confirm.json`. If it refuses, correct the answer file it names and run it again. Do not
write or edit `confirm.json` by hand.

Budget: about {{CALLS}} tool calls. If you run short, say in your final message where you stopped: a part-check is reported
as a part-check.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "{{ATTEMPT}}", "rows_judged": 0, "own_edges_saved_before_rows": "every part | all but parts ...", "verdict": "pass | fail", "boundary_failures": [{"decision_id": "...", "why": "..."}],
 "fact_failures": [{"decision_id": "...", "why": "..."}], "items_not_settled": [{"n": 0, "why": "..."}],
 "word_lookups": 0, "confirm_sha256": "<sha256 of confirm.json>",
 "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "a summary of results, not independent proof"}
```
