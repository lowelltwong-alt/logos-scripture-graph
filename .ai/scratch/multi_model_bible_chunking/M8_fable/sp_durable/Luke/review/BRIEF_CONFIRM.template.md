# CONFIRM BRIEF: the one check of Luke's changed rows (M8_fable, lean process, OW-49)

LANE-MODEL: {{MODEL}}

Luke's rows were read by two independent readers, and the changes they asked for were then made in one batch by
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

**If your context is compacted:** first re-read this brief whole by its exact path, then your own files, `{{OUT}}\D{{FIRST}}.json`, `{{OUT}}\A{{FIRST}}.json` and so on, then
go on with the first part that lacks one. Never change a `D` file that is already written. Nothing else may be used to rebuild.

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Every file you write goes under `{{OUT}}`.
- Never run git, never write a receipt, never touch any registry.
- Do not open the two readers' files, the writers' folders, Luke's receipts or its `CYCLE_STATE.md`, any other book's folder,
  or any other model's chunking of Luke. Do not search the web.
- **Python:** run script files only, with `python -B`, `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1`. Never use `python -c` or
  `python -`.
- **The tools you may RUN**, and no others: `SP\Luke\review\check_first.py`, as named under THE CHECK, `SP\Luke\review\assemble_confirm.py`, as named under FINISH, and the word lookup
  `python -B SP\Luke\review\word_lookup.py {{WORDS}}` with `verse 5:12`, `word G3014` or `rules` (run `rules` once, first).

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

{{PINS}}

## THE CHECK

**First**, read `SP\..\BIBLE_CHUNKING_METHOD.v9.md`, lines {{METHOD_LINES}} and no other part: what a chunk is, and what
evidence licenses a boundary. Then read `SP\Luke\book_strategy_Luke.md` §3 and §5 to §7: the witness rules, the parents, the
unit types and the confidence ceilings.

**Then work through your {{N_PARTS}} parts of the packet, {{FIRST}} to {{LAST}}, in order.** The steps for part {{FIRST}}, and the same for each part after it:

1. Read `P{{FIRST}}_text.md` whole. Do not open `P{{FIRST}}_rows.md` yet, nor any later part.
2. Judge the text for yourself and write `{{OUT}}\D{{FIRST}}.json`. The text file ends with a list, "Places to judge". For every verse on it: does the thought turn there, so that something
   new begins with that verse? Answer `yes`, `close` or `no`, with a few words of reason from the text. Some of these verses open a passage in the division you are checking and some do not; the
   list does not say which. If you would divide at a verse that is not on the list, name it under `elsewhere`.
   Run `python -B SP\Luke\review\check_first.py --todo {{TODO}} --file {{OUT}}\D{{FIRST}}.json`; it says whether every place has an answer, and nothing else. Correct the file until it says READY.
3. Only then, in a later step and never in the same one, open `P{{FIRST}}_rows.md` and read it whole. **From that moment never change `D{{FIRST}}.json`.** The order in which you wrote and opened these files is measured from the record of your
   run, and a part whose `D` file came after its rows, or was changed after them, is refused.
4. Judge its rows and its changes, and write `{{OUT}}\A{{FIRST}}.json`. You may come to another view than in your `D` file; the text decides, not your first answer. Where you answered `no` at
   a row's first verse, or at the first verse after it, and you now pass the row, its note says which words of the text changed your mind.
5. Then open the next part.

Open the files themselves, never a filtered or shortened copy. What your tools showed you is measured, separately for the rows and for each of the three texts, and a part-read is sent back.
If a tool cuts a file short, read the rest of it by line range before you judge anything in it. A row stands in one part only; the
verses around it stand in the same part.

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

## LUKE'S FACTS YOU NEED

1. RP (Robinson-Pierpont, Byzantine) is the primary Greek witness. SBLGNT is the second and must be disclosed where the two
   differ and the difference bears on an edge. Verse numbers follow the World English Bible. Paragraph marks of any
   edition inform and never decide. A sign in SBLGNT marks a place where editions vary, not a difference by itself.
2. No edition here prints words at 17:36, so it is not a verse of the book. A row that runs across it need not say so.
   SBLGNT does not print {{ABSENT}}. That alone is no reason for or against a seam.
3. **Words SBLGNT puts in square brackets or between signs** (22:19-20, 22:43-44, 23:34, 24:40, 24:51-52). How to grade a row whose
   case rests on them is the owner's question and is open. Until it is answered, the working rule is that no seam rests on them.
   Rows may say the question is open: that is no fault. The textual standing of a passage is never a reason for a seam, a grade or
   a lower confidence. If you find a seam that does rest on such words, that is a change of kind "fact".
4. A row's reasons argue from Luke's own text. Other uses of a word in the New Testament may stand in `device_notes`, with
   their source; they decide no seam. Let Scripture's own use of a word test what a row says the word means. Never let a disputed
   doctrine move an edge, and never settle one.
5. The tiers in parentheses (EXTRACTED, MEASURED, REPORTED, INFERRED, ASSUMED) say how a thing is known. A wrong tier matters
   only where it makes a claim look better founded than it is.
6. Low confidence, honestly held, is not a fault.

## THE FILES YOU WRITE

Two for each part. First, before the rows are opened, `{{OUT}}\D{{FIRST}}.json` to `{{OUT}}\D{{LAST}}.json`:

```
{"part": 1, "reviewer_model": "{{MODEL}}",
 "places": [{"at": "30:1", "turn": "yes", "why": "..."}, {"at": "30:4", "turn": "close", "why": "..."}, {"at": "30:7", "turn": "no", "why": "..."}],
 "elsewhere": [{"at": "30:9", "why": "..."}]}
```

Then, after the rows, `{{OUT}}\A{{FIRST}}.json` to `{{OUT}}\A{{LAST}}.json`, with that part's rows and items and no others:

```
{"reviewer_model": "{{MODEL}}",
 "rows": [{"decision_id": "M8-Luke-050", "verdict": "pass", "note": ""},
          {"decision_id": "M8-Luke-051", "verdict": "fail", "kind": "fact", "note": "..."}],
 "items": [{"n": 1, "settled": true, "note": ""}, {"n": 2, "settled": false, "note": "..."}],
 "renumbered_table_read": true,
 "open_end_rulings": [{"span": "Luke.C.V-Luke.C.V", "ruling": "accept", "reason": "..."}]}
```

The verses, ids, answers and verdicts above show the form only. {{TABLE_FLAG}} `open_end_rulings` is for these spans, and empty if none: {{OPEN_ENDS}}.

## FINISH

Run `python -B SP\Luke\review\assemble_confirm.py --todo {{TODO}} --first {{FIRSTS}} --answers {{ANSWERS}} --rows {{FINAL}} --model
{{MODEL}} --writer-model claude-opus-5-5 --out {{OUT}}\confirm.json` as one line, with SP written out in full. It checks that
every place, row and item has one answer and writes `confirm.json`. If it refuses an `A` file, correct that file and run it again. If it refuses a `D` file, leave that file as it is
and say so in your final message. Do not
write or edit `confirm.json` by hand.

Budget: about {{CALLS}} tool calls. If you run short, say in your final message where you stopped: a part-check is reported
as a part-check.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "{{ATTEMPT}}", "rows_judged": 0, "verdict": "pass | fail", "boundary_failures": [{"decision_id": "...", "why": "..."}],
 "fact_failures": [{"decision_id": "...", "why": "..."}], "items_not_settled": [{"n": 0, "why": "..."}],
 "word_lookups": 0, "d_files_written_before_the_rows": true, "confirm_sha256": "<sha256 of confirm.json>",
 "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "a summary of results, not independent proof"}
```
