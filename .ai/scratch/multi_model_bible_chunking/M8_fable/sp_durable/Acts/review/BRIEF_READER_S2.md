# READER BRIEF: blind full read of Acts's candidate rows (M8_fable, lean process, OW-49)

LANE-MODEL: claude-sonnet-5-5

Two readers on two different models read the same candidate rows. You are one of them. Acts is long, so each reader's
work is done in three sittings. **This sitting is the text files T05 to T08: Acts 9:29-20:24.** The other sittings take the
rest, and neighbouring sittings overlap. You will not see the other reader's work or the other sittings' work, and must not look for either. Attempt
`acts_reader_S2_a1`, execution `acts_reader_S2_a1#e1`. The rows were written by claude-opus-5-5. They are candidate-only, NON-AUTHORIZING
research. This brief is binding.

**What is wanted.** A verdict on every row: does it begin and end where the text itself marks a beginning and an end,
and is what it says about the text true? Boundaries come first. One batch of fixes follows your read and the other
reader's, so a real error you pass over will most likely stay in the book, and a change you ask for without evidence
will cost a good row. Work to the highest standard you have. A read that keeps nearly every row is right only if nearly every
row is right: say for each row how close the decision was.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\reader_S2

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\reader_S2` already exists. Write straight into it. **Never run any
existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. State in your final
message that you ran no listing and no glob. Never open any session or agent transcript, `.output` file or compaction
summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole by its exact path, then your own `D*.json` and `R*.json`
files (you know their names: they carry the numbers of the text files and the packets), then go on with the first text file that
has no `D` file, or, once your division is closed, with the first packet that has no `R` file. Nothing else may be used to rebuild.

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\reader_S2`.
- Never run git, never write a receipt, never touch any registry.
- **Stay blind.** Do not open: any other reader's or sitting's folder; Acts's receipts, its `freeze\CYCLE_STATE.md`, its writers'
  folders, its `close\` folder or any list of open questions outside the files pinned below; any other book's folder; any other
  model's chunking of Acts (`M1` to `M7`, `comparison\`, `book_chunks\`). Do not search the web.
- **Python:** put your scripts in `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\reader_S2\work\` and start every script, yours and the tools named below, in this one way, with
  forward slashes: `bash C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/writer_lanes/run_py.sh FILE.py [arguments]`. **Never type `python` in a command
  yourself**: no `python -c`, no `python -`, no pipe into python. If you type one and it ran no code, say so in your final
  message and go on. If it ran code, stop and report it. Put no filler behind a command.
- **Don't state what a church, tradition or school teaches.** Where a reading is disputed, say what in the words is read two ways.
- **The tools you may RUN**, and no others: `SP\Acts\review\close_division.py` (it writes only `S*.json` and
  `division_notes.json` in `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\reader_S2`), `SP\Acts\review\assemble_review.v2.py` (it writes only `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\reader_S2\part_review.json` and
  `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\reader_S2\join_review.json`), and the word lookup described next (it only prints). You may import
  `SP\Acts\tools\acts_lib.py`.

## THE WORD LOOKUP

**Not before your own division is closed (step 2).** Until then look no word up and open no edition of Acts but your text files.

`run_py.sh C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/review/word_lookup.py C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\words_t verse C:V` prints each word of a verse in both editions: form, lemma,
Strong's number and parse. `... word G2316` prints one word's counts, lexicon entries and Hebrew links (`--full` for whole
texts). `... rules` prints the rules of use; run it once, before your first claim about a word. They bind you:
a lexicon entry is that lexicon's claim; a count belongs to one edition; a word marked CONTESTED has no settled number; where
the editions are PARSED DIFFERENTLY, cite both and choose neither. The data files behind it are 186 MB in all.
**Never open one of them**; look words up. The other reader has the same files. Use the lookup whenever a row's reason, its
type or one of its notes rests on a word's form, meaning or count, and when you weigh your own seam against a row in step 4.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

| input | sha256 |
|---|---|
| `SP\Acts\review\r1\texts\T05.md` | `e53963d87b0a8724535743f11e7c36225c74b64bda1e3e9541854c4fe93d652f` |
| `SP\Acts\review\r1\texts\T06.md` | `50d8738b46f246d47772a2e41aa20dad6d645bf5c9dd34b44cc9de9e66740b66` |
| `SP\Acts\review\r1\texts\T07.md` | `48e36c49291d806f9870e9b1b8a307fa2bfbb0eb3d4469245e636fa99f0ae700` |
| `SP\Acts\review\r1\texts\T08.md` | `57596cd317f14c5d4f0ff66bf3671237fd9e29bc2ff4f590d3984a4cee3197c7` |
| `SP\Acts\review\r1\packets\P05_rows.md` | `ec87ce963bc1b7061937f24256357d973905282ba4a2d090fb1c939d08f45538` |
| `SP\Acts\review\r1\packets\P06_rows.md` | `12df91a29dddc34be968872b99d05fd473431a2ab2bb51a23b05716098bc39e2` |
| `SP\Acts\review\r1\packets\P07_rows.md` | `73ebe5942e789f92fa1f04ae1c6ca1c600e8f9a216adf9b3c88a36d230e0806b` |
| `SP\Acts\review\r1\packets\P08_rows.md` | `9fe751570e0a4608b9c3642b2f7da600f3cc45a687b7705767aef9eced71a170` |
| `SP\Acts\review\r1\joins\packets\P92_rows.md` | `75569bb64fca3497fe3e02c6617882eb2a11b1c9c606bb7f5197e7a4168c3762` |
| `SP\Acts\review\r1\joins\packets\packets.json` | `bc0f6bfd0c7358af588948445f1d03718bddf4d15236c62b50ea01ce7087dc22` |
| `SP\Acts\review\r1\joins\reviewed_rows.jsonl` | `b58eae1efe5c8a3fe9de2124fbac6df2715c79c6c1412616f10ede2168767849` |
| `SP\Acts\review\r1\packets\packets.json` | `294f9fdffd343a356365746cbaea5e5ab8343d96c175448a93ec54717870a98b` |
| `SP\Acts\review\r1\texts\texts.json` | `b0d62188b63f858c758b5084c9afb899c0bb7bf4140fe785c27dd73624b10281` |
| `SP\Acts\review\r1\reviewed_rows.jsonl` | `497a55dd3987ad0608ab5e145e8f53c95025390f2aaa866770882885a4ff119d` |
| `SP\Acts\writer_lanes\run_py.sh` | `83181ea144f902a1f11794602be77b8e9a8df217f8bbc968c8f72565b839a598` |
| `SP\Acts\review\word_lookup.py` | `7f81233a308d8632e859c98d4e95227430d1101f944da1d0a76c95ed8364a4b9` |
| `SP\Acts\review\close_division.py` | `ff58077a600ad635f1d7d16963ce6b3c59d31c63fe3217b2338fe4617070f3ea` |
| `SP\Acts\review\assemble_review.v2.py` | `5ecd4a2a05be1cc3ce68a18fb77d24b89abe5f64f25855e1903d9a56d7be4502` |
| `SP\..\BIBLE_CHUNKING_METHOD.v9.md` | `470c4b6af10c3bbf1207d73fe4757a2f25e270dead17a5423ad3dff038f6cf19` |
| `SP\Acts\book_strategy_Acts.md` | `f0d4292802e0bfd5b7ede3e3baf626d7957121bd4fdf8791e3c81ea8ceb5b2dc` |
| `SP\Acts\pmarks_Acts.json` | `17a662367910d67169866f4c7fcacb11a8341e1a37f2f8f1cf04ebf3e28952d3` |
| `SP\Acts\Acts_rp.txt` | `ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82` |
| `SP\Acts\Acts_sbl.txt` | `8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528` |
| `SP\Acts\Acts_web_clean.txt` | `d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d` |
| `SP\Acts\tools\acts_lib.py` | `d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

How you may use each input:

- `SP\Acts\review\r1\texts\T05.md`: READ whole in step 2. Acts 9:29-12:8.
- `SP\Acts\review\r1\texts\T06.md`: READ whole in step 2. Acts 11:23-15:8.
- `SP\Acts\review\r1\texts\T07.md`: READ whole in step 2. Acts 14:25-17:26.
- `SP\Acts\review\r1\texts\T08.md`: READ whole in step 2. Acts 17:13-20:24.
- `SP\Acts\review\r1\packets\P05_rows.md`: READ whole in step 4, and not before. The rows of one packet.
- `SP\Acts\review\r1\packets\P06_rows.md`: READ whole in step 4, and not before. The rows of one packet.
- `SP\Acts\review\r1\packets\P07_rows.md`: READ whole in step 4, and not before. The rows of one packet.
- `SP\Acts\review\r1\packets\P08_rows.md`: READ whole in step 4, and not before. The rows of one packet.
- `SP\Acts\review\r1\joins\packets\P92_rows.md`: READ whole in step 4, and not before. The rows of one packet.
- `SP\Acts\review\r1\joins\packets\packets.json`: for assemble_review.v2.py; never open it. The list of the packets numbered 91 and 92.
- `SP\Acts\review\r1\joins\reviewed_rows.jsonl`: for assemble_review.v2.py; never open it. The rows of packets 91 and 92, as data.
- `SP\Acts\review\r1\packets\packets.json`: for assemble_review.py; never open it. The packet list.
- `SP\Acts\review\r1\texts\texts.json`: for close_division.py; never open it. The list of the text files.
- `SP\Acts\review\r1\reviewed_rows.jsonl`: for assemble_review.py; never open it: the rows files show every row of your sitting. The rows under review, as data.
- `SP\Acts\writer_lanes\run_py.sh`: RUN. The one way to start a script; it refuses everything else.
- `SP\Acts\review\word_lookup.py`: RUN as named above. The word lookup over the extracts listed after this table.
- `SP\Acts\review\close_division.py`: RUN once at the end of step 2. The tool that closes your own division.
- `SP\Acts\review\assemble_review.v2.py`: RUN as named below. The checker that writes your review file.
- `SP\..\BIBLE_CHUNKING_METHOD.v9.md`: READ the named lines only. What a chunk is, and what licenses a boundary.
- `SP\Acts\book_strategy_Acts.md`: READ §3 and §5 to §7 in step 3, and not before. Acts's witness rules, parents, unit types and hard places.
- `SP\Acts\pmarks_Acts.json`: READ by script if needed, in step 4. The editions' paragraph marks and where they differ.
- `SP\Acts\Acts_rp.txt`: READ by script if needed, in step 4. The RP text, verse by verse.
- `SP\Acts\Acts_sbl.txt`: READ by script if needed, in step 4. The SBLGNT text.
- `SP\Acts\Acts_web_clean.txt`: READ by script if needed, in step 4. The World English Bible.
- `SP\Acts\tools\acts_lib.py`: IMPORT if you need it. Loads the three texts.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole. The continuation contract the efficiency block names.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 4165-4224 and 4872-4895 only, if you wish to verify the grant. Other sessions append to its end while you read, so it carries no digest here; those lines do not change.

The word extracts, outside SP. The lookup checks each digest when it opens the file:

| file in `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\words_t` | sha256 |
|---|---|
| `words.json` | `b138c9546ef9d7c804e1b431ba0dabd4fc548fd30a1a7550d2f929098a4d1302` |
| `T05_words.jsonl` | `180a6dc15dbbf165065a3cdf51855866ed97d6337e8662c2e7468b71515abc29` |
| `T06_words.jsonl` | `51b3b879a526072629788999e37b12e4bdf1dfa43624b34734c74f0d140e90c7` |
| `T07_words.jsonl` | `590bdd071a4b84f9937fc3a41d31ef433740b5302bd23ce1f7f4391462f58388` |
| `T08_words.jsonl` | `162433c1c0217f95a1fb63677789a810548369a54af23a8c4ff0e951285a0be9` |

## THE READ

**Read every text file and every rows file whole. What your tools showed you is measured afterwards, for RP, for SBLGNT, for the World English Bible and for the rows, each by itself. Less than 99% of any one of them is a part-read, and a part-read is sent back.**

Each of these files is 22 to 78 KB. Read it in two to four parts by line number, and skip none of it. If a tool
cuts its output short, read the part that was cut.

**Step 1.** Read the two short sections that say what a chunk is and what evidence licenses a boundary:
`SP\..\BIBLE_CHUNKING_METHOD.v9.md`, lines 171-210, and no other part of that file yet.

**Step 2. Your own division, from the text alone.** The files T05 to T08 hold the verses in RP, SBLGNT and the World English
Bible, and nothing else. Both Greek texts are set in small letters throughout, and the WEB has an opening quotation mark only where a speech opens; neither says
anything about the units. **They were cut by size, not by content: a file may begin or end in the middle of a unit, and so may
your sitting.** Neighbouring files overlap. For each file Tnn, in order: read it whole, then write
`C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\reader_S2\Dnn.json`: `{"file": "Tnn", "seams": ["99:4/99:5", "99:9/99:10"], "unsure": ["99:13/99:14"]}`
(chapter 99 stands for the form only; no example in this brief names a place in Acts that you should look at). A seam is the last
verse of one unit and the first verse of the next, both by the numbers that stand in the file, one after the other. `seams` are
the ones you would cut; `unsure` are the places where you could go either way. Both lists must be there; either may be empty. Cut
as often or as seldom as the text asks: nobody has told you how many units there are, and no number is expected. Where two files
overlap, mark a place in each file as you see it there. If the wider view of the second file changes your mind, you may correct
the first `D` file, but only before you close.

When the last `D` file is written, close your division: `run_py.sh C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/review/close_division.py --sitting 2 --out C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_rv/reader_S2`. It checks the form and
writes the `S` files that the last tool reads. If it refuses, correct the `D` file it names and run it again. Don't edit an `S`
file by hand.

**Open no rows file, no strategy file and no other file about Acts, and look no word up, until that tool has printed READY, and change no `D` or `S`
file afterwards.** What you marked is the record of an independent reading, and it is worth nothing if it was touched later.
If anything you met before then told you where a break of the rows lies, name the place in your final message, under `slips`:
that place then doesn't count as your own finding.

**Step 3.** Read `SP\Acts\book_strategy_Acts.md` §3 and §5 to §7: the witness rules, the parents, the unit types and sizes, and
the known hard places.

**Step 4. The rows, packet by packet**, in the order of the table above. Read `Pnn_rows.md` whole: the rows, with their reasons. Give every row a verdict and write
`C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\reader_S2\Rnn.json` (form below). The first and last edge of a packet are edges of rows
like any other. Where a row's edge differs from your own seam, weigh the row's reasons against yours from
the text. Either may be right. Do not defer to the row because it is written down, and do not change it because you cut
elsewhere: say which reading the text supports better.

## WHAT EACH VERDICT MEANS

- **keep**: both edges hold and nothing the row says about the text is wrong.
- **change, kind "boundary"**: the text supports other edges. Give `proposed`: the spans that should replace this row, as a
  list in the form `["Acts.99.1-Acts.99.4", "Acts.99.5-Acts.99.9"]`. When a seam moves between two rows, or two rows should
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
  bear it out or refute it. Test the statement the boundary leans on most. Where that is a count, a parsing or a word's meaning,
  use the word lookup and say in `claim` what it showed. Copy the words as the text file, the packet or the lookup prints them. The
  assembler refuses words that do not stand in that verse, and a row whose every `ref` lies more than one verse outside it. Do
  this while you judge the row, not after.

**For the book:** `end_review` holds the questions only a later reviewer can settle, each with its verse: for example, a word that
the two editions parse differently and a row leans on. An empty list is a good answer.

## ACTS'S FACTS YOU NEED

1. RP (Robinson-Pierpont, Byzantine) is the primary Greek witness. SBLGNT is the second and must be disclosed where the two
   differ and the difference bears on an edge. Verse numbers follow the World English Bible. Paragraph marks of any
   edition inform and never decide. A sign in SBLGNT marks a place where editions vary, not a difference by itself. A single
   sign belongs to the one word after it; paired signs belong to the words between them.
2. Where an edition does not print a verse, the text file says so at that verse. A number that is missing from the files is
   printed by none of the three. No row names a verse that has no words in the World English Bible, and that is no gap; but a row
   that runs across a verse which only RP prints must say where RP's extra words stand, if its reasons use them. None of this alone
   is a reason for or against a seam. In a few places RP and SBLGNT divide the same words between two verses in different ways.
3. The textual standing of a passage is never a reason for a seam, a grade or a lower confidence. If you find a seam that rests
   on words only one edition prints, and the row does not say so, that is a change of kind "fact".
4. A row's reasons argue from the text of Acts. Other uses of a word in the New Testament may stand in `device_notes`, with
   their source; they decide no seam. Let Scripture's own use of a word test what a row says the word means. Never let a disputed
   doctrine move an edge, and never settle one.
5. The tiers in square brackets ([EXTRACTED], [MEASURED], [REPORTED], [INFERRED], [ASSUMED]) say how a thing is known. A wrong
   tier matters only where it makes a claim look better founded than it is.
6. Low confidence, honestly held, is not a fault.
7. The strategy names working rules for long speeches and scenes. A row may depart from one when the text gives a reason and the
   row says so. A departure without a stated reason is worth a note; it is a change only if the text supports another edge.
8. Where the real break falls inside a verse, the row's edge stands at the verse and its prose must say where the break is.

## THE FILE FOR EACH PACKET

```
{"packet": nn,
 "rows": [{"decision_id": "M8-Acts-901", "verdict": "keep", "closeness": "close", "note": "",
           "strongest_rival": "<the other boundary, by verse> - <why it loses>",
           "checked": [{"claim": "<the statement tested, and what you found>", "ref": "C:V", "words": "<its words>"}]},
          {"decision_id": "M8-Acts-902", "verdict": "change", "kind": "boundary", "proposed": ["Acts.C.V-Acts.C.V"],
           "closeness": "...", "strongest_rival": "...", "checked": [...], "note": "..."},
          {"decision_id": "M8-Acts-903", "verdict": "change", "kind": "fact", "closeness": "...", "strongest_rival": "...",
           "checked": [...], "note": "...",
           "claims_wrong": [{"field": "boundary_rationale", "text": "<the exact words at fault>", "why": "...", "fix": "..."}]}],
 "open_end_rulings": [],
 "end_review": [{"verse": "C:V", "what": "..."}],
 "cosmetic": [{"decision_id": "M8-Acts-901", "note": "..."}]}
```

The ids and verdicts above show the form only. `field` is the name in round brackets after a heading of the rows file, or the name
before the colon in the short list above the headings. No row of Acts ends inside an English sentence, so `open_end_rulings` stays empty. Write each file as you finish its packet; they are your
saved progress.

## FINISH

Run `run_py.sh C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/review/assemble_review.v2.py --out C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_rv/reader_S2 --reviewer-model claude-sonnet-5-5 --packets-range 5-8`, and then `run_py.sh C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/review/assemble_review.v2.py --out C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_rv/reader_S2 --reviewer-model claude-sonnet-5-5 --packets C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/review/r1/joins/packets --packets-range 92-92`, with SP written out in full. It checks that every row has one verdict, that every change is usable, and that your kept rows and proposed spans
together cover your verses once and in order, then writes `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\reader_S2\part_review.json`, or `join_review.json` for packet 92. If it refuses, correct the `R` file it names
and run it again. Do not write or edit `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\reader_S2\part_review.json`, or `join_review.json` for packet 92 by hand. If you think the assembler itself is wrong, say so in your final
message and stop there: never drop or bend a true finding to get past a check.

Budget: about 130 tool calls. If you run short, finish the packet you are on and say in your final message where you
stopped: a part-read is reported as a part-read.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "acts_reader_S2_a1", "execution_id": "acts_reader_S2_a1#e1", "packets_read": 0, "rows_judged": 0, "keep": 0, "change_boundary": 0,
 "change_fact": 0, "very_close": 0,
 "boundary_changes": [{"decision_id": "...", "proposed": ["..."], "why": "<one sentence>"}],
 "fact_changes": [{"decision_id": "...", "why": "<one sentence>"}],
 "closest_calls": ["<decision_id and the rival, one line each>"],
 "text_files_read": 0, "division_closed_before_rows": "yes | no, with the files where it was not",
 "review_sha256": {"<each file the assembler wrote>": "<its sha256>"}, "word_lookups": 0, "compactions": 0, "brief_reread_after_each": "yes | no | none happened", "slips": [],
 "strategy_findings": ["<anything wrong in the strategy itself>"],
 "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}], "not_checked": ["..."],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "a summary of results, not independent proof"}
```
