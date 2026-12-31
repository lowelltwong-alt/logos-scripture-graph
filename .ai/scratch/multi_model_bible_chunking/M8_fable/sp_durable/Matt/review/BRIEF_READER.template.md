# READER BRIEF: blind full read of Matthew's candidate rows (M8_fable, lean process, OW-49)

LANE-MODEL: {{MODEL}}

Two readers on two different models read the same {{N_ROWS}} candidate rows. You are one of them. Matthew is long, so each reader's
work is done in three sittings. {{SITTING}} You will not see the other reader's work or the other sittings' work, and must not look for either. Attempt
`{{ATTEMPT}}`, execution `{{EXECUTION}}`. The rows were written by claude-opus-5-5. They are candidate-only, NON-AUTHORIZING
research. This brief is binding.

**What is wanted.** A verdict on every row: does it begin and end where the text itself marks a beginning and an end,
and is what it says about the text true? Boundaries come first. One batch of fixes follows your read and the other
reader's, so a real error you pass over will most likely stay in the book, and a change you ask for without evidence
will cost a good row. Work to the highest standard you have. A read that keeps nearly every row is right only if nearly every
row is right: say for each row how close the decision was.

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
- **Stay blind.** Do not open: any other reader's or sitting's folder; Matthew's receipts, its `freeze\CYCLE_STATE.md`, its writers'
  folders, its `decision_trail\` folder or any list of open questions outside the files pinned below; any other book's folder; any other
  model's chunking of Matthew (`M1` to `M7`, `comparison\`, `book_chunks\`). Do not search the web.
- **Python:** put your scripts in `{{OUT}}\work\` and run them as files with `python -B`, with
  `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1` set. Never use `python -c` or `python -`.
- **The tools you may RUN**, and no others: `SP\Matt\review\assemble_review.py` (it writes only
  `{{OUT}}\part_review.json` and `{{OUT}}\join_review.json`), and the word lookup described next (it only prints). You may import
  `SP\Matt\tools\matt_lib.py`.

## THE WORD LOOKUP

`python -B SP\Matt\review\word_lookup.py {{WORDS}} verse C:V` prints each word of a verse in both editions: form, lemma,
Strong's number and parse. `... word Gnnnn` prints one word's counts, lexicon entries and Hebrew links (`--full` for whole
texts). `... parsed` lists the words the two editions parse differently in case, gender, number, person or mood, with both parsings (tense and voice are
not compared): run it once, and where a row leans on such a word, say so in `end_review`. `... rules` prints the rules of use; run it once, before your first claim about a word. They bind you:
a lexicon entry is that lexicon's claim; a count belongs to one edition; a word marked CONTESTED has no settled number; where
the editions are PARSED DIFFERENTLY, cite both and choose neither. The data file behind it is {{WORDS_MB}} MB unpacked.
**Never open it**; look words up. The other reader has the same file. Use the lookup whenever a row's reason, its
type or one of its notes rests on a word's form, meaning or count, and when your own seam does.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

{{PINS}}

## THE READ

Each packet file is {{KB}} KB. Read it in as many parts as you need, by line number, and skip none of it: open the packet file
itself with the Read tool, and never judge a row from a filtered or shortened copy. How much of each packet your tools showed you is measured
from the record afterwards, and a sitting that did not see every line of its packets is sent back.

**Step 1.** Read the two short sections that say what a chunk is and what evidence licenses a boundary:
`SP\..\BIBLE_CHUNKING_METHOD.v9.md`, lines {{METHOD_LINES}}, and no other part of that file yet.

**Step 2. Your own division, from the text alone, for every packet of this sitting.** For each packet nn, {{EACH}}:
read `Pnn_text.md` whole: the verses in RP, SBLGNT and the World English Bible. It shows nothing of the rows. Then write
`{{OUT}}\Snn.json`: `{"packet": nn, "seams": ["C:V/C:V", "C:V/C:V"], "unsure": ["C:V/C:V"]}`, with real numbers, such as `9:99/10:1`. A seam is the last verse of one
unit and the first verse of the next. `seams` are the ones you would cut; `unsure` are the places where you could go either
way. Mark a seam at the packet's first or last edge too, if you would cut there: a packet's edge is where the files were
divided, not a finding. Put every place you doubted on `unsure`, also when you cut there: each one is counted. Both lists must be there; either may be empty.

**Open no `rows` file and no strategy file until the last `Snn.json` of this sitting is written, and change none of them
afterwards.** What you marked is the record of an independent reading, and it is worth nothing if it was touched later.

**Step 3.** Read `SP\Matt\book_strategy_Matt.md` §3 and §5 to §7: the witness rules, the parents, the unit types and sizes, and
the known hard places.

**Step 4. The rows, packet by packet.** Read `Pnn_rows.md` whole: the rows, with their reasons. Give every row a verdict and write
`{{OUT}}\Rnn.json` (form below). Where a row's edge differs from your own seam, weigh the row's reasons against yours from
the text. Either may be right. Do not defer to the row because it is written down, and do not change it because you cut
elsewhere: say which reading the text supports better.

## WHAT EACH VERDICT MEANS

- **keep**: both edges hold and nothing the row says about the text is wrong.
- **change, kind "boundary"**: the text supports other edges. Give `proposed`: the spans that should replace this row, as a
  list in the form `["Matt.C.V-Matt.C.V", "Matt.C.V-Matt.C.V"]`. When a seam moves between two rows, or two rows should
  be one, give BOTH rows the verdict change and the SAME `proposed` list, covering the verses of both. At the first or last
  edge of your sitting, `proposed` may run on into the next sitting's verses.
- **change, kind "fact"**: the edges hold, but a statement is false about the text or breaks a rule that bears on it.
  Examples: a quotation that is not in the verse cited; a wrong speaker, place or subject; a wrong count or parsing; an
  edge argued from RP wording that SBLGNT lacks, with no word of that; a confidence that does not match how strong the rival
  is; a unit type that the scene plainly is not. Leave `proposed` out, and quote the exact words at fault in `claims_wrong`.
- **Cosmetic matters are not changes.** Style, file names inside labels, or a reason you would have phrased otherwise go in
  `cosmetic`, in one line each, or nowhere.

Every change needs a `note` a fixer can act on without asking you: what is wrong, the verse and words that show it, and
what should stand instead. Check a claim before you call it false: open the verse, or look the word up. "The row does not say
this" is itself a claim: search every field of the row before you make it.

**On every row, keep or change:**
- `closeness`: how close the boundary decision is, whatever the verdict. `clear`: no rival is a serious one. `close`: a real
  rival, and you can say why it loses. `very close`: you could have gone the other way. Judge it yourself; do not copy the row's
  confidence.
- `strongest_rival`: the best other boundary, by verse, and why it loses or wins. It may be one the row does not mention.
- `checked`: one entry or more, each naming a statement the row makes, the verse you opened to test it, and the words there that
  bear it out or refute it. Test the statement the boundary leans on most, and write in `claim` what the row says and what you found, in your own words, never a stock phrase
  added by script. Where that is a count, a parsing or a word's meaning,
  use the word lookup and say in `claim` what it showed. Where it is a paragraph mark or a sign, test it by script in `SP\Matt\pmarks_Matt.json`. Copy the words as the packet or the lookup prints them. The
  assembler refuses words that do not stand in that verse, and a row whose every `ref` lies more than one verse outside it. Do
  this while you judge the row, not after.

**For the book:** `end_review` holds the questions only a later reviewer can settle, each with its verse: for example, a word that
the two editions parse differently and a row leans on. An empty list is a good answer.

## MATTHEW'S FACTS YOU NEED

1. RP (Robinson-Pierpont, Byzantine) is the primary Greek witness. SBLGNT is the second and must be disclosed where the two
   differ and the difference bears on an edge. Verse numbers follow the World English Bible. Paragraph marks of any
   edition inform and never decide. A sign in SBLGNT marks a place where editions vary, not a difference by itself.
2. SBLGNT does not print {{ABSENT}}. That alone is no reason for or against a seam. **At 23:13 the two editions print
   different words under one number:** RP and the WEB have the woe on widows' houses at 23:13 and the woe on shutting the Kingdom at
   23:14; SBLGNT has the woe on shutting the Kingdom at 23:13 and no 23:14. A row that cites each edition by its own number is right.
3. The textual standing of a passage is never a reason for a seam, a grade or a lower confidence.
4. A row's reasons argue from Matthew's own text. Other uses of a word in Scripture may stand in a row's notes, with their
   source; they decide no seam. Let Scripture's own use of a word test what a row says the word means. Never let a disputed
   doctrine move an edge, and never settle one.
5. The tiers in parentheses (EXTRACTED, MEASURED, REPORTED, INFERRED, ASSUMED, UNAVAILABLE) say how a thing is known. A wrong tier
   matters where it makes a claim look better founded than it is.
6. Low confidence, honestly held, is not a fault.

## THE FILE FOR EACH PACKET

```
{"packet": nn,
 "rows": [{"decision_id": "M8-Matt-nnn", "verdict": "keep", "closeness": "close", "note": "",
           "strongest_rival": "<the other boundary, by verse> - <why it loses>",
           "checked": [{"claim": "<the statement tested, and what you found>", "ref": "C:V", "words": "<its words>"}]},
          {"decision_id": "M8-Matt-nnn", "verdict": "change", "kind": "boundary", "proposed": ["Matt.C.V-Matt.C.V"],
           "closeness": "...", "strongest_rival": "...", "checked": [...], "note": "..."},
          {"decision_id": "M8-Matt-nnn", "verdict": "change", "kind": "fact", "closeness": "...", "strongest_rival": "...",
           "checked": [...], "note": "...",
           "claims_wrong": [{"field": "boundary_rationale", "text": "<the exact words at fault>", "why": "...", "fix": "..."}]}],
 "open_end_rulings": [],
 "end_review": [{"verse": "C:V", "what": "..."}],
 "cosmetic": [{"decision_id": "M8-Matt-nnn", "note": "..."}]}
```

The ids and verdicts above show the form only. `field` is the name in round brackets after a heading of the rows file, or the name
before the colon in the short list above the headings. Where a row's heading is followed by OPEN SENTENCE END, that packet's
`open_end_rulings` needs one entry for it: `{"span": "Matt.C.V-Matt.C.V", "ruling": "accept", "reason": "..."}`, or `"fix"`. Otherwise it stays
empty. Write each file as you finish its packet; they are your
saved progress.

## FINISH

{{RUN}}, with SP written out in full. It checks that every row has one verdict, that every change is usable, and that your kept rows and proposed spans
together cover your verses once and in order, then writes {{WRITES}}. If it refuses, correct the `R` file it names
and run it again. Do not write or edit {{WRITES}} by hand. If you think the assembler itself is wrong, say so in your final
message and stop there: never drop or bend a true finding to get past a check.

Budget: about {{CALLS}} tool calls. If you run short, finish the packet you are on and say in your final message where you
stopped: a part-read is reported as a part-read.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "{{ATTEMPT}}", "execution_id": "{{EXECUTION}}", "packets_read": 0, "rows_judged": 0, "keep": 0, "change_boundary": 0,
 "change_fact": 0, "very_close": 0,
 "boundary_changes": [{"decision_id": "...", "proposed": ["..."], "why": "<one sentence>"}],
 "fact_changes": [{"decision_id": "...", "why": "<one sentence>"}],
 "closest_calls": ["<decision_id and the rival, one line each>"],
 "seams_marked_before_rows": "yes | no, with the packets where you did not",
 "rows_files_read_whole": "yes | no, with the packets where you did not",
 "review_sha256": {"<each file the assembler wrote>": "<its sha256>"}, "word_lookups": 0,
 "strategy_findings": ["<anything wrong in the strategy itself>"],
 "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}], "not_checked": ["..."],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "a summary of results, not independent proof"}
```
