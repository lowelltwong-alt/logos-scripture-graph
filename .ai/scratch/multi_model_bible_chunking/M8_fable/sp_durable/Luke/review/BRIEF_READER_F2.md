# READER BRIEF: blind full read of Luke's candidate rows (M8_fable, lean process, OW-49)

LANE-MODEL: claude-fable-5-2

Two readers on two different models read the same 148 candidate rows. You are one of them. Luke is long, so each reader's
work is done in three sittings. **This sitting is packets 05 to 08: Luke 9:1-18:30, 56 rows, and one short extra packet, 92: Luke 18:15-18:43, 4 rows.** The other sittings
take the rest. Packet 92 overlaps your last packet and runs on into the next sitting's verses. Two of its rows are also in packet 08: judge them again there, with the wider view, and let the two verdicts differ if they do. You will not see the other reader's work or the other sittings' work, and must not look for either. Attempt
`luke_reader_F2_a1`, execution `luke_reader_F2_a1#e1`. The rows were written by claude-opus-5-5. They are candidate-only, NON-AUTHORIZING
research. This brief is binding.

**What is wanted.** A verdict on every row: does it begin and end where the text itself marks a beginning and an end,
and is what it says about the text true? Boundaries come first. One batch of fixes follows your read and the other
reader's, so a real error you pass over will most likely stay in the book, and a change you ask for without evidence
will cost a good row. Work to the highest standard you have. A read that keeps nearly every row is right only if nearly every
row is right: say for each row how close the decision was.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\reader_F2

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\reader_F2` already exists. Write straight into it. **Never run any
existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. State in your final
message that you ran no listing and no glob. Never open any session or agent transcript, `.output` file or compaction
summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole by its exact path, then your own `S*.json` and `R*.json`
files, then go on with the first packet that has no `R` file. Nothing else may be used to rebuild.

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\reader_F2`.
- Never run git, never write a receipt, never touch any registry.
- **Stay blind.** Do not open: any other reader's or sitting's folder; Luke's receipts, its `freeze\CYCLE_STATE.md`, its writers'
  folders, its `close\` folder or any list of open questions outside the files pinned below; any other book's folder; any other
  model's chunking of Luke (`M1` to `M7`, `comparison\`, `book_chunks\`). Do not search the web.
- **Python:** put your scripts in `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\reader_F2\work\` and run them as files with `python -B`, with
  `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1` set. Never use `python -c` or `python -`.
- **The tools you may RUN**, and no others: `SP\Luke\review\assemble_review.v2.py` (it writes only
  `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\reader_F2\part_review.json` and `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\reader_F2\join_review.json`), and the word lookup described next (it only prints). You may import
  `SP\Luke\tools\luke_lib.py`.

## THE WORD LOOKUP

`python -B SP\Luke\review\word_lookup.py C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\words verse 4:12` prints each word of a verse in both editions: form, lemma,
Strong's number and parse. `... word G5503` prints one word's counts, lexicon entries and Hebrew links (`--full` for whole
texts). `... rules` prints the rules of use; run it once, before your first claim about a word. They bind you:
a lexicon entry is that lexicon's claim; a count belongs to one edition; a word marked CONTESTED has no settled number; where
the editions are PARSED DIFFERENTLY, cite both and choose neither. The data files behind it are 166 MB in all.
**Never open one of them**; look words up. The other reader has the same files. Use the lookup whenever a row's reason, its
type or one of its notes rests on a word's form, meaning or count, and when your own seam does.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

| input | sha256 |
|---|---|
| `SP\Luke\review\r1\packets\P05_text.md` | `a599ef04245d7ceac3f793ed06e85b9b25610ab8b1c7a18d54d2aa4f4d78fbe6` |
| `SP\Luke\review\r1\packets\P06_text.md` | `903f2f038dc5dfec2499dba1b2ffe319da5816ba6829c28791f660dc8e99b109` |
| `SP\Luke\review\r1\packets\P07_text.md` | `6fb80263b505750af808a55b24c98aaa42ae4d004cfc140e41bcd838999808c1` |
| `SP\Luke\review\r1\packets\P08_text.md` | `2fdcf20f1a3350cd4eb67dfcdadbddc1b31bf3528a7a0a885878830b1d3443da` |
| `SP\Luke\review\r1\joins\packets\P92_text.md` | `e358e31fc1facf2439016a130f8fae6c4b6ec7dddcf3485d44d70a44b451dc63` |
| `SP\Luke\review\r1\packets\P05_rows.md` | `4c231cd9e941c4c17341f46a82121230b845dcc036e6ec927a81f74d73c7ee87` |
| `SP\Luke\review\r1\packets\P06_rows.md` | `aa0d47c466b6fa6841d8e5e57866dd081f8dd563a4382b7e054bbe0e62b745a2` |
| `SP\Luke\review\r1\packets\P07_rows.md` | `bf9f3907c738c45ebf5a8f2fe7c533f8462c182a44d640dd69e51d125640194d` |
| `SP\Luke\review\r1\packets\P08_rows.md` | `ef65e842eb43bee5bca5ecbdfd2a31a22376e73fbef1f0bc341ce8f88b8a1d3a` |
| `SP\Luke\review\r1\joins\packets\P92_rows.md` | `4e51305db897c94900e052b0c2f63a125c5df81ba3adb35c7dfdacdde91219ff` |
| `SP\Luke\review\r1\joins\packets\packets.json` | `ac26ad7ca84f9a38370c9e9297fa606d67123beb2a648b552215fce26600d4d4` |
| `SP\Luke\review\r1\joins\reviewed_rows.jsonl` | `d7cc385c7385c19a68e57f0e25dd28fe0d6b8cafc45e5aa2f8eef3a0e8177174` |
| `SP\Luke\review\r1\packets\packets.json` | `09735f34dea2232f6371e7c6aae9b7a6499db27fbcf192af072e9eca131dbcaf` |
| `SP\Luke\review\r1\reviewed_rows.jsonl` | `dc0814822d1733c384d513ef6180462c35e685ca7e919522f05181e524c43b75` |
| `SP\Luke\review\word_lookup.py` | `092bcda4d4a894ca0e79b89526788ae19569b5378cbe2c70820d475f39c93dff` |
| `SP\Luke\review\assemble_review.v2.py` | `854281841a495a6bd64002de7023f62816389aca8389c604da973bfc32d1c615` |
| `SP\..\BIBLE_CHUNKING_METHOD.v9.md` | `470c4b6af10c3bbf1207d73fe4757a2f25e270dead17a5423ad3dff038f6cf19` |
| `SP\Luke\book_strategy_Luke.md` | `e7f90d0c3d1445fa2ddec530b15cf38baec8f3f012b40f1a710d6af7dc9205e9` |
| `SP\Luke\pmarks_Luke.json` | `5f08897e8f956d7255f063fb88e39323cd626ca1f4dc630a72f5ace62861f70c` |
| `SP\Luke\Luke_rp.txt` | `a3c100e6fd5b5943dec6747e034e5a4be1897294909c3b5f979d235d90b79e11` |
| `SP\Luke\Luke_sbl.txt` | `0ed7034cb5ad446b4c96c22f3207300b9a72b2a2112212109a292f0f6f26511c` |
| `SP\Luke\Luke_web_clean.txt` | `e1360db7d07b703ec9882c42b5ccbb267a351dbafac490fc288f338df1b11791` |
| `SP\Luke\tools\luke_lib.py` | `900f63ddf0482886d948de2cb4ce5e9e29258c4ef8198a2d854d9c6e7a2a0fc7` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

How you may use each input:

- `SP\Luke\review\r1\packets\P05_text.md`: READ whole in step 2. Luke 9:1-10:42, 16 rows.
- `SP\Luke\review\r1\packets\P06_text.md`: READ whole in step 2. Luke 11:1-13:9, 17 rows.
- `SP\Luke\review\r1\packets\P07_text.md`: READ whole in step 2. Luke 13:10-14:35, 9 rows.
- `SP\Luke\review\r1\packets\P08_text.md`: READ whole in step 2. Luke 15:1-18:30, 14 rows.
- `SP\Luke\review\r1\joins\packets\P92_text.md`: READ whole in step 2. Luke 18:15-18:43, 4 rows.
- `SP\Luke\review\r1\packets\P05_rows.md`: READ whole in step 4, and not before. Luke 9:1-10:42, 16 rows.
- `SP\Luke\review\r1\packets\P06_rows.md`: READ whole in step 4, and not before. Luke 11:1-13:9, 17 rows.
- `SP\Luke\review\r1\packets\P07_rows.md`: READ whole in step 4, and not before. Luke 13:10-14:35, 9 rows.
- `SP\Luke\review\r1\packets\P08_rows.md`: READ whole in step 4, and not before. Luke 15:1-18:30, 14 rows.
- `SP\Luke\review\r1\joins\packets\P92_rows.md`: READ whole in step 4, and not before. Luke 18:15-18:43, 4 rows.
- `SP\Luke\review\r1\joins\packets\packets.json`: for assemble_review.v2.py. The list of the packets numbered 91 and 92.
- `SP\Luke\review\r1\joins\reviewed_rows.jsonl`: for assemble_review.v2.py; never open it. The rows of packets 91 and 92, as data.
- `SP\Luke\review\r1\packets\packets.json`: for assemble_review.py. The packet list.
- `SP\Luke\review\r1\reviewed_rows.jsonl`: for assemble_review.py; never open it, the packets show every row of your sitting. The rows under review, as data.
- `SP\Luke\review\word_lookup.py`: RUN as named above. The word lookup over the extracts listed after this table.
- `SP\Luke\review\assemble_review.v2.py`: RUN as named below. The checker that writes your review file.
- `SP\..\BIBLE_CHUNKING_METHOD.v9.md`: READ the named lines only. What a chunk is, and what licenses a boundary.
- `SP\Luke\book_strategy_Luke.md`: READ §3 and §5 to §7 in step 3, and not before. Luke's witness rules, parents, unit types and hard places.
- `SP\Luke\pmarks_Luke.json`: READ by script if needed, in step 4. The editions' paragraph marks and where they differ.
- `SP\Luke\Luke_rp.txt`: READ by script if needed. The RP text, verse by verse.
- `SP\Luke\Luke_sbl.txt`: READ by script if needed. The SBLGNT text.
- `SP\Luke\Luke_web_clean.txt`: READ by script if needed. The World English Bible.
- `SP\Luke\tools\luke_lib.py`: IMPORT if you need it. Loads the three texts.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole. The continuation contract the efficiency block names.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 4165-4224 and 4872-4895 only, if you wish to verify the grant. Other sessions append to its end while you read, so it carries no digest here; those lines do not change.

The word extracts, outside SP. The lookup checks each digest when it opens the file:

| file in `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\words` | sha256 |
|---|---|
| `words.json` | `940939cf11ac79c39c345a7db837e7ba1ff9615b07833643e48126b07ddd678c` |
| `P05_words.jsonl` | `56c1772f6cb91eb0fbfa9403dccb8ed1f4505c8df6b7e65fb16c1189541fc120` |
| `P06_words.jsonl` | `d2e7a730db346ba536f7b1ea4818a8e62295a5092eb1606b44862915468fc9d7` |
| `P07_words.jsonl` | `c28f28505e5515cf2f3ed4b226b29d591178e2f2c641f3f6a2895037835cc168` |
| `P08_words.jsonl` | `96da03b04eebd6a74503b29e29c1d834c48e9d36fd6dec91507717783d317e88` |
| `P09_words.jsonl` | `e0bfa1d2575af3ab1e67b182ab6144a944ef092b9ebd7dc8d2dc215f0ad7ef7f` |

## THE READ

**Read every packet file whole. What your tools showed you is measured, and a part-read is sent back.**

Each packet file is 17 to 83 KB. Read it in two or three parts by line number, and skip none of it.

**Step 1.** Read the two short sections that say what a chunk is and what evidence licenses a boundary:
`SP\..\BIBLE_CHUNKING_METHOD.v9.md`, lines 171-210, and no other part of that file yet.

**Step 2. Your own division, from the text alone, for every packet of this sitting.** For each packet nn, from 05 to 08, and then 92:
read `Pnn_text.md` whole: the verses in RP, SBLGNT and the World English Bible. It shows nothing of the rows. Then write
`C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\reader_F2\Snn.json`: `{"packet": nn, "seams": ["7:30/7:31", "8:9/8:10"], "unsure": ["8:13/8:14"]}`. A seam is the last verse of one
unit and the first verse of the next. `seams` are the ones you would cut; `unsure` are the places where you could go either
way. Mark a seam at the packet's first or last edge too, if you would cut there: a packet's edge is where the files were
divided, not a finding. Both lists must be there; either may be empty.

**Open no `rows` file and no strategy file until the last `Snn.json` of this sitting is written, and change none of them
afterwards.** What you marked is the record of an independent reading, and it is worth nothing if it was touched later.

**Step 3.** Read `SP\Luke\book_strategy_Luke.md` §3 and §5 to §7: the witness rules, the parents, the unit types and sizes, and
the known hard places.

**Step 4. The rows, packet by packet.** Read `Pnn_rows.md` whole: the rows, with their reasons. Give every row a verdict and write
`C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\reader_F2\Rnn.json` (form below). Where a row's edge differs from your own seam, weigh the row's reasons against yours from
the text. Either may be right. Do not defer to the row because it is written down, and do not change it because you cut
elsewhere: say which reading the text supports better.

## WHAT EACH VERDICT MEANS

- **keep**: both edges hold and nothing the row says about the text is wrong.
- **change, kind "boundary"**: the text supports other edges. Give `proposed`: the spans that should replace this row, as a
  list in the form `["Luke.8.14-Luke.8.17", "Luke.8.18-Luke.8.21"]`. When a seam moves between two rows, or two rows should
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
  use the word lookup and say in `claim` what it showed. Copy the words as the packet or the lookup prints them. The
  assembler refuses words that do not stand in that verse, and a row whose every `ref` lies more than one verse outside it. Do
  this while you judge the row, not after.

**For the book:** `end_review` holds the questions only a later reviewer can settle, each with its verse: for example, a word that
the two editions parse differently and a row leans on. An empty list is a good answer.

## LUKE'S FACTS YOU NEED

1. RP (Robinson-Pierpont, Byzantine) is the primary Greek witness. SBLGNT is the second and must be disclosed where the two
   differ and the difference bears on an edge. Verse numbers follow the World English Bible. Paragraph marks of any
   edition inform and never decide. A sign in SBLGNT marks a place where editions vary, not a difference by itself.
2. No edition here prints words at 17:36, so it is not a verse of the book. A row that runs across it need not say so.
   SBLGNT does not print 23:17. That alone is no reason for or against a seam.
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
7. **Already on the fix list, so do not report them:** eight rows without the line that credits the English Bible; stock opening
   words in the lists of paragraph marks and signs; the value of `wj_or_red_letter_considered`; rows that describe the verse
   before them without quoting it.

## THE FILE FOR EACH PACKET

```
{"packet": 5,
 "rows": [{"decision_id": "M8-Luke-050", "verdict": "keep", "closeness": "close", "note": "",
           "strongest_rival": "<the other boundary, by verse> - <why it loses>",
           "checked": [{"claim": "<the statement tested, and what you found>", "ref": "C:V", "words": "<its words>"}]},
          {"decision_id": "M8-Luke-051", "verdict": "change", "kind": "boundary", "proposed": ["Luke.C.V-Luke.C.V"],
           "closeness": "...", "strongest_rival": "...", "checked": [...], "note": "..."},
          {"decision_id": "M8-Luke-052", "verdict": "change", "kind": "fact", "closeness": "...", "strongest_rival": "...",
           "checked": [...], "note": "...",
           "claims_wrong": [{"field": "boundary_rationale", "text": "<the exact words at fault>", "why": "...", "fix": "..."}]}],
 "open_end_rulings": [],
 "end_review": [{"verse": "C:V", "what": "..."}],
 "cosmetic": [{"decision_id": "M8-Luke-050", "note": "..."}]}
```

The ids and verdicts above show the form only. `field` is the name in round brackets after a heading of the rows file, or the name
before the colon in the short list above the headings. No row of Luke ends inside an English sentence, so `open_end_rulings` stays empty. Write each file as you finish its packet; they are your
saved progress.

## FINISH

Run `python -B SP\Luke\review\assemble_review.v2.py --out C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\reader_F2 --reviewer-model claude-fable-5-2 --packets-range 5-8`, and then `python -B SP\Luke\review\assemble_review.v2.py --out C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\reader_F2 --reviewer-model claude-fable-5-2 --packets SP\Luke\review\r1\joins\packets --packets-range 92-92`, with SP written out in full. It checks that every row has one verdict, that every change is usable, and that your kept rows and proposed spans
together cover your verses once and in order, then writes `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\reader_F2\part_review.json`, or `join_review.json` for packet 92. If it refuses, correct the `R` file it names
and run it again. Do not write or edit `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\reader_F2\part_review.json`, or `join_review.json` for packet 92 by hand. If you think the assembler itself is wrong, say so in your final
message and stop there: never drop or bend a true finding to get past a check.

Budget: about 130 tool calls. If you run short, finish the packet you are on and say in your final message where you
stopped: a part-read is reported as a part-read.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "luke_reader_F2_a1", "execution_id": "luke_reader_F2_a1#e1", "packets_read": 0, "rows_judged": 0, "keep": 0, "change_boundary": 0,
 "change_fact": 0, "very_close": 0,
 "boundary_changes": [{"decision_id": "...", "proposed": ["..."], "why": "<one sentence>"}],
 "fact_changes": [{"decision_id": "...", "why": "<one sentence>"}],
 "closest_calls": ["<decision_id and the rival, one line each>"],
 "seams_marked_before_rows": "yes | no, with the packets where you did not",
 "review_sha256": {"<each file the assembler wrote>": "<its sha256>"}, "word_lookups": 0,
 "strategy_findings": ["<anything wrong in the strategy itself>"],
 "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}], "not_checked": ["..."],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "a summary of results, not independent proof"}
```
