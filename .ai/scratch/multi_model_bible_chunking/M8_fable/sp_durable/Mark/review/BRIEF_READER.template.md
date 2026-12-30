# READER BRIEF: blind full read of Mark's candidate rows (M8_fable, lean process, OW-49)

LANE-MODEL: {{MODEL}}

You are one of TWO readers of the same {{N_ROWS}} candidate rows. The other reader runs on a different model. You will
not see its work and must not look for it. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. The rows were written by
claude-opus-5-5. They are candidate-only, NON-AUTHORIZING research. This brief is binding.

**What is wanted.** A verdict on every row: does it begin and end where the text itself marks a beginning and an end,
and is what it says about the text true? Boundaries come first. One batch of fixes follows your read and the other
reader's, so a real error you pass over will most likely stay in the book, and a change you ask for without evidence
will cost a good row.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists. Write straight into it. **Never run any
existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. State in your final
message that you ran no listing and no glob. Never open any session or agent transcript, `.output` file or compaction
summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole by its exact path, then your own `S*.json` and `R*.json`
files, then go on with the first packet that has no `R` file. Nothing else may be used to rebuild.

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Every file you write goes under `{{OUT}}`.
- Never run git, never write a receipt, never touch any registry.
- **Stay blind.** Do not open: any other reader's folder; Mark's receipts, its `CYCLE_STATE.md`, its writers' folders or
  any list of open questions; any other file or folder under `SP\Mark` that is not pinned below; any other book's folder; any other model's chunking of Mark
  (`M1` to `M7`, `comparison\`, `book_chunks\`). Do not search the web.
- **Python:** put your scripts in `{{OUT}}\work\` and run them as files with `python -B`, with
  `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1` set. Never use `python -c` or `python -`.
- **The tools you may RUN**, and no others: `SP\Mark\review\assemble_review.py` (it writes only
  `{{OUT}}\review.json`), and the word lookup described next (it only prints). You may import
  `SP\Mark\tools\mark_lib.py`.

## THE WORD LOOKUP

`python -B SP\Mark\review\word_lookup.py {{WORDS}} verse 4:12` prints each word of a verse in both editions: form, lemma,
Strong's number and parse. `... word G3466` prints one word's counts, lexicon entries and Hebrew links (`--full` for whole
texts). `... rules` prints the rules of use; run it once, before your first claim about a word. They bind you:
a lexicon entry is that lexicon's claim; a count belongs to one edition; a word marked CONTESTED has no settled number; where
the editions are PARSED DIFFERENTLY, cite both and choose neither. The data files behind it are {{WORDS_MB}} MB in all.
**Never open one of them**; look words up. The other reader has the same files. Use the lookup when a row's reason, its
type or one of its notes rests on a word's form, meaning or count, and when your own seam does.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

{{PINS}}

## THE READ

**First**, read the two short sections that say what a chunk is and what evidence licenses a boundary:
`SP\..\BIBLE_CHUNKING_METHOD.v9.md`, lines {{METHOD_LINES}}, and no other part of that file yet.

**Then take the packets in order, 01 to {{LAST}}.** For each packet nn:

1. Read `Pnn_text.md` whole: the verses in RP, SBLGNT and the World English Bible. It shows nothing of the rows.
2. Mark your own seams, from the text alone. Write them to `{{OUT}}\Snn.json` before you open the rows:
   `{"packet": nn, "seams": ["7:30/7:31", "8:9/8:10"], "unsure": ["8:13/8:14"]}`. A seam is the last verse of one unit and
   the first verse of the next. `seams` are the ones you would cut; `unsure` are the places where you could go either way.
3. Read `Pnn_rows.md` whole: the rows, with their reasons.
4. Give every row a verdict and write `{{OUT}}\Rnn.json` (form below). Where a row's edge differs from your own seam, weigh
   the row's reasons against yours from the text. Either may be right. Do not defer to the row because it is written
   down, and do not change it because you cut elsewhere: say which reading the text supports better.

Before the first `Rnn.json`, and after `S01.json`, read `SP\Mark\book_strategy_Mark.md` §3 and §5 to §7: the witness
rules, the parents, the unit types and sizes, the confidence ceilings, and the known hard places. Read it after your first
seams, because it names candidate seams. For later packets you will know it already; keep marking what the text shows.

## WHAT EACH VERDICT MEANS

- **keep**: both edges hold and nothing the row says about the text is wrong.
- **change, kind "boundary"**: the text supports other edges. Give `proposed`: the spans that should replace this row, as a
  list in the form `["Mark.8.14-Mark.8.17", "Mark.8.18-Mark.8.21"]`. When a seam moves between two rows, or two rows should
  be one, give BOTH rows the verdict change and the SAME `proposed` list, covering the verses of both.
- **change, kind "fact"**: the edges hold, but a statement is false about the text or breaks a rule that bears on it.
  Examples: a quotation that is not in the verse cited; a wrong speaker, place or subject; a wrong count or parsing; an
  edge argued from RP wording that SBLGNT lacks, with no word of that; a confidence above the ceiling of §6; a unit type
  that the scene plainly is not. Leave `proposed` out.
- **Cosmetic matters are not changes.** Style, file names inside labels, or a reason you would have phrased otherwise go in
  `cosmetic`, in one line each, or nowhere.

Every change needs a `note` a fixer can act on without asking you: what is wrong, the verse and words that show it, and
what should stand instead. A keep may carry a short note where it was close. Check a claim before you call it false:
open the verse, or look the word up.
{{SOURCE_CHECK}}
**Open sentence ends.** Where a row is marked OPEN SENTENCE END, the World English Bible's sentence runs on past the row.
Rule on it: `accept` with a reason (for example, the Greek closes there and the English joins the two), or `fix`.

## MARK'S FACTS YOU NEED

1. RP (Robinson-Pierpont, Byzantine) is the primary Greek witness. SBLGNT is the second and must be disclosed where the two
   differ and the difference bears on an edge. Verse numbers follow the World English Bible. Paragraph marks of any
   edition inform and never decide.
   The editions divide a verse at different words in at least two places: 6:27/6:28 (RP opens 6:28 at the beheading) and
   7:21/7:22 (the list of vices). A row that quotes RP there by RP's own numbering is not wrong.
2. SBLGNT does not print {{ABSENT}}. That alone is no reason for or against a seam.
3. **16:9-20, decided by the owner (2026-12-14):** these rows are graded on boundary evidence like any other row, with a note
   of SBLGNT's double brackets, and 16:9-20 is one parent. No row holds both 16:8 and 16:9. The passage's textual
   standing is never a reason for a seam, a grade or a lower confidence. Do not raise it as an error.
4. A row's reasons argue from Mark's own text. Other uses of a word in the New Testament may stand in `device_notes`, with
   their source; they decide no seam. The tiers in parentheses (EXTRACTED, MEASURED, REPORTED, INFERRED, ASSUMED) say how a
   thing is known. A wrong tier matters only where it makes a claim look better founded than it is.
5. Low confidence, honestly held, is not a fault.

## THE FILE FOR EACH PACKET

```
{"packet": 5,
 "rows": [{"decision_id": "W5-001", "verdict": "keep", "note": ""{{CHECK_KEY}}},
          {"decision_id": "W5-002", "verdict": "change", "kind": "boundary", "proposed": ["Mark.C.V-Mark.C.V"], "note": "..."},
          {"decision_id": "W5-003", "verdict": "change", "kind": "fact", "note": "..."}],
 "open_end_rulings": [{"span": "Mark.C.V-Mark.C.V", "ruling": "accept", "reason": "..."}],
 "cosmetic": [{"decision_id": "W5-001", "note": "..."}]}
```

The ids and verdicts above show the form only. Write each file as you finish its packet; they are your saved progress.

## FINISH

Run `python -B SP\Mark\review\assemble_review.py --out {{OUT}} --reviewer-model {{MODEL}}{{ASSEMBLE_FLAG}}`, with SP written out in full. It
checks that every row has one verdict, that every change is usable, and that your kept rows and proposed spans together
still cover Mark once and in order, then writes `{{OUT}}\review.json`. If it refuses, correct the `R` file it names and run it
again. Do not write or edit `review.json` by hand.

Budget: about {{CALLS}} tool calls. If you run short, finish the packet you are on and say in your final message where you
stopped: a part-read is reported as a part-read.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "{{ATTEMPT}}", "packets_read": 0, "rows_judged": 0, "keep": 0, "change_boundary": 0, "change_fact": 0,
 "open_ends_ruled": 0, "boundary_changes": [{"decision_id": "...", "proposed": ["..."], "why": "<one sentence>"}],
 "fact_changes": [{"decision_id": "...", "why": "<one sentence>"}],
 "seams_marked_before_rows": "yes | no, with the packets where you did not",
 "review_sha256": "<sha256 of review.json>", "strategy_findings": ["<anything wrong in the strategy itself>"],
 "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "a summary of results, not independent proof"}
```
