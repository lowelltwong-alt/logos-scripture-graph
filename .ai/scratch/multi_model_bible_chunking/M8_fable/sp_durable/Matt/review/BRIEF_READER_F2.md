# READER BRIEF: blind full read of Matthew's candidate rows (M8_fable, lean process, OW-49)

LANE-MODEL: claude-fable-5-2

Two readers on two different models read the same 207 candidate rows. You are one of them. Matthew is long, so each reader's
work is done in three sittings. **This sitting is packets 05 to 08: Matthew 12:22-22:14, 71 rows, and one short extra packet, 92: Matthew 22:1-22:33, 4 rows.** The other sittings
take the rest. Packet 92 overlaps your last packet and runs on into the next sitting's verses. Two of its rows are also in packet 08: judge them again there, with the wider view, and let the two verdicts differ if they do. You will not see the other reader's work or the other sittings' work, and must not look for either. Attempt
`matt_reader_F2_a1`, execution `matt_reader_F2_a1#e1`. The rows were written by claude-opus-5-5. They are candidate-only, NON-AUTHORIZING
research. This brief is binding.

**What is wanted.** A verdict on every row: does it begin and end where the text itself marks a beginning and an end,
and is what it says about the text true? Boundaries come first. One batch of fixes follows your read and the other
reader's, so a real error you pass over will most likely stay in the book, and a change you ask for without evidence
will cost a good row. Work to the highest standard you have. A read that keeps nearly every row is right only if nearly every
row is right: say for each row how close the decision was.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\reader_F2

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\reader_F2` already exists. Write straight into it. **Never run any
existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. State in your final
message that you ran no listing and no glob. Never open any session or agent transcript, `.output` file or compaction
summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole by its exact path, then your own `S*.json` and `R*.json`
files, then go on with the first packet that has no `R` file. Nothing else may be used to rebuild.

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\reader_F2`.
- Never run git, never write a receipt, never touch any registry.
- **Stay blind.** Do not open: any other reader's or sitting's folder; Matthew's receipts, its `freeze\CYCLE_STATE.md`, its writers'
  folders, its `decision_trail\` folder or any list of open questions outside the files pinned below; any other book's folder; any other
  model's chunking of Matthew (`M1` to `M7`, `comparison\`, `book_chunks\`). Do not search the web.
- **Python:** put your scripts in `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\reader_F2\work\` and run them as files with `python -B`, with
  `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1` set. Never use `python -c` or `python -`.
- **The tools you may RUN**, and no others: `SP\Matt\review\assemble_review.py` (it writes only
  `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\reader_F2\part_review.json` and `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\reader_F2\join_review.json`), and the word lookup described next (it only prints). You may import
  `SP\Matt\tools\matt_lib.py`.

## THE WORD LOOKUP

`python -B SP\Matt\review\word_lookup.py C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\words verse C:V` prints each word of a verse in both editions: form, lemma,
Strong's number and parse. `... word Gnnnn` prints one word's counts, lexicon entries and Hebrew links (`--full` for whole
texts). `... parsed` lists the words the two editions parse differently in case, gender, number, person or mood, with both parsings (tense and voice are
not compared): run it once, and where a row leans on such a word, say so in `end_review`. `... rules` prints the rules of use; run it once, before your first claim about a word. They bind you:
a lexicon entry is that lexicon's claim; a count belongs to one edition; a word marked CONTESTED has no settled number; where
the editions are PARSED DIFFERENTLY, cite both and choose neither. The data file behind it is 67 MB unpacked.
**Never open it**; look words up. The other reader has the same file. Use the lookup whenever a row's reason, its
type or one of its notes rests on a word's form, meaning or count, and when your own seam does.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

| input | sha256 |
|---|---|
| `SP\Matt\review\r1\packets\P05_text.md` | `a9c1795acdb9290b6b936daacff303788326c247e3c2be1d5f64bedfe0e48e9a` |
| `SP\Matt\review\r1\packets\P06_text.md` | `a2f3141901e7897c579b46ea914b5a8e35499e87391a9989f5766238014382af` |
| `SP\Matt\review\r1\packets\P07_text.md` | `65e63d93d8f0ec41eb33a842cc1c895ac0b2c447301e8d9ac9c9a15bed0dffb2` |
| `SP\Matt\review\r1\packets\P08_text.md` | `53e94439d1b20fac2c3a79e4b08b7f8f4cca1e32c0ac2f360ac5d014cb9a9332` |
| `SP\Matt\review\r1\joins\packets\P92_text.md` | `3c028fed271c84c2235046267ae12ef42a93ee76c016fdbdfe0c486cf83e8af3` |
| `SP\Matt\review\r1\packets\P05_rows.md` | `0489b904d582ca7cf89ea90e9d2f2c5a408d592fbcbea6b9b380a5ee497a7d9f` |
| `SP\Matt\review\r1\packets\P06_rows.md` | `ad96134a832d764c38b10019d3bd0d8d11dbcba5594cbb83a5262e79a1688e39` |
| `SP\Matt\review\r1\packets\P07_rows.md` | `86a69bf7dc351b2c986b6814ec38f420444dc28f84d50d5aa7a59eb36eca08c0` |
| `SP\Matt\review\r1\packets\P08_rows.md` | `37ec62608c29120c01de6dfc3e27d97572f86a6db515eb353e80fed9e6bb8026` |
| `SP\Matt\review\r1\joins\packets\P92_rows.md` | `d4fbc407d5aa2e6698141e5a9bedf054163b51cc1fc7c4b3dceb3b8b8dceed2c` |
| `SP\Matt\review\r1\joins\packets\packets.json` | `e9ca7625497ac4af3e1b14404bb0bd9825fd5035a3717b9a131e2a1d975be3f1` |
| `SP\Matt\review\r1\joins\reviewed_rows.jsonl` | `830cacc4dd9a50a68322d0f11f76770b1e85156fe758b529eebc42aadb17da22` |
| `SP\Matt\review\r1\packets\packets.json` | `7b0f9358bfd462698aa8972e95cf66b4587a9ab38aedd6273f65c9cbe0eb2ea9` |
| `SP\Matt\review\r1\reviewed_rows.jsonl` | `312a6d599ca4555ff491f4e19b506eb2030c3c3a47daf580374d71b996cc7862` |
| `SP\Matt\review\word_lookup.py` | `e75ba1bd519b03a170c384cb9d9b152da97dc803a92c0704fdb507674dd918e8` |
| `SP\Matt\review\assemble_review.py` | `b4e29eb48870d0e7351d110454c6f99ba90905ed0c46d046bef4763e632ea15f` |
| `SP\..\BIBLE_CHUNKING_METHOD.v9.md` | `470c4b6af10c3bbf1207d73fe4757a2f25e270dead17a5423ad3dff038f6cf19` |
| `SP\Matt\book_strategy_Matt.md` | `bda261753bd490d85032cec99f92f971d37c88402b391421cd4f5a54cd521718` |
| `SP\Matt\pmarks_Matt.json` | `726fe68dd45ff6569276e5eb84cd8d33f555a4150a39f8db7e3c64641a2340fa` |
| `SP\Matt\Matt_rp.txt` | `50e87dd71b1e57f8e75d31f8371ef3f80abb5f06b8f6963627389da3aef058d5` |
| `SP\Matt\Matt_sbl.txt` | `b51e48969a81c1a56ffb3941f942077cae97a7df7b32dd5401782df4bdbea3ba` |
| `SP\Matt\Matt_web_clean.txt` | `0db80bcfa610432c6faa481e7a4d909b142597fb60ef10ce78bc7dc3d998059d` |
| `SP\Matt\tools\matt_lib.py` | `4fff785fcce646028331958c594b5715251d9d2b449eb72ea0cdb538cbc9358b` |
| `SP\..\greek_substrate\tools\greek_lib.py` | `a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

How you may use each input:

- `SP\Matt\review\r1\packets\P05_text.md`: READ whole in step 2. Matt 12:22-13:58, 17 rows.
- `SP\Matt\review\r1\packets\P06_text.md`: READ whole in step 2. Matt 14:1-16:28, 20 rows.
- `SP\Matt\review\r1\packets\P07_text.md`: READ whole in step 2. Matt 17:1-19:15, 15 rows.
- `SP\Matt\review\r1\packets\P08_text.md`: READ whole in step 2. Matt 19:16-22:14, 19 rows.
- `SP\Matt\review\r1\joins\packets\P92_text.md`: READ whole in step 2. Matt 22:1-22:33, 4 rows.
- `SP\Matt\review\r1\packets\P05_rows.md`: READ whole in step 4, and not before. Matt 12:22-13:58, 17 rows.
- `SP\Matt\review\r1\packets\P06_rows.md`: READ whole in step 4, and not before. Matt 14:1-16:28, 20 rows.
- `SP\Matt\review\r1\packets\P07_rows.md`: READ whole in step 4, and not before. Matt 17:1-19:15, 15 rows.
- `SP\Matt\review\r1\packets\P08_rows.md`: READ whole in step 4, and not before. Matt 19:16-22:14, 19 rows.
- `SP\Matt\review\r1\joins\packets\P92_rows.md`: READ whole in step 4, and not before. Matt 22:1-22:33, 4 rows.
- `SP\Matt\review\r1\joins\packets\packets.json`: for assemble_review.py. The list of the packets numbered 91 and 92.
- `SP\Matt\review\r1\joins\reviewed_rows.jsonl`: for assemble_review.py; never open it. The rows of packets 91 and 92, as data.
- `SP\Matt\review\r1\packets\packets.json`: for assemble_review.py. The packet list.
- `SP\Matt\review\r1\reviewed_rows.jsonl`: for assemble_review.py; never open it, the packets show every row of your sitting. The rows under review, as data.
- `SP\Matt\review\word_lookup.py`: RUN as named above. The word lookup over the extracts listed after this table.
- `SP\Matt\review\assemble_review.py`: RUN as named below. The checker that writes your review file.
- `SP\..\BIBLE_CHUNKING_METHOD.v9.md`: READ the named lines only. What a chunk is, and what licenses a boundary.
- `SP\Matt\book_strategy_Matt.md`: READ §3 and §5 to §7 in step 3, and not before. Matt's witness rules, parents, unit types and hard places.
- `SP\Matt\pmarks_Matt.json`: READ by script if needed, in step 4. Where RP prints a pilcrow (`rp_paragraph_starts`, `rp_paragraph_midverse`), where the WEB starts a paragraph (`web_paragraph_starts`, `web_paragraph_midverse`), and where SBLGNT prints a sign (`sbl_variant_sites`): the source for every claim a row makes about a mark.
- `SP\Matt\Matt_rp.txt`: READ by script if needed. The RP text, verse by verse.
- `SP\Matt\Matt_sbl.txt`: READ by script if needed. The SBLGNT text.
- `SP\Matt\Matt_web_clean.txt`: READ by script if needed. The World English Bible.
- `SP\Matt\tools\matt_lib.py`: IMPORT if you need it. Loads the three texts.
- `SP\..\greek_substrate\tools\greek_lib.py`: used by matt_lib; do not open. Greek helpers.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole. The continuation contract the efficiency block names.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 and 4872-4895 only, if you wish to verify the grant. Other sessions append to its end while you read, so it carries no digest here; those lines do not change.

The word extract, outside SP. The lookup checks its digest when it opens the file:

| file in `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\words` | sha256 |
|---|---|
| `words.json` | `6e5888a326c017b03229f2e93da9e897d1db46ce9e42727d04fec21ec1b31be2` |
| `ALL_words.jsonl.xz` | `5037601f3b7929ea5153c9e9a1e218fa6112aa5f97c488ccb1afe0b2e5e80291` |

## THE READ

Each packet file is 18 to 127 KB. Read it in as many parts as you need, by line number, and skip none of it: open the packet file
itself with the Read tool, and never judge a row from a filtered or shortened copy. How much of each packet your tools showed you is measured
from the record afterwards, and a sitting that did not see every line of its packets is sent back.

**Step 1.** Read the two short sections that say what a chunk is and what evidence licenses a boundary:
`SP\..\BIBLE_CHUNKING_METHOD.v9.md`, lines 171-210, and no other part of that file yet.

**Step 2. Your own division, from the text alone, for every packet of this sitting.** For each packet nn, from 05 to 08, and then 92:
read `Pnn_text.md` whole: the verses in RP, SBLGNT and the World English Bible. It shows nothing of the rows. Then write
`C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\reader_F2\Snn.json`: `{"packet": nn, "seams": ["C:V/C:V", "C:V/C:V"], "unsure": ["C:V/C:V"]}`, with real numbers, such as `9:99/10:1`. A seam is the last verse of one
unit and the first verse of the next. `seams` are the ones you would cut; `unsure` are the places where you could go either
way. Mark a seam at the packet's first or last edge too, if you would cut there: a packet's edge is where the files were
divided, not a finding. Put every place you doubted on `unsure`, also when you cut there: each one is counted. Both lists must be there; either may be empty.

**Open no `rows` file and no strategy file until the last `Snn.json` of this sitting is written, and change none of them
afterwards.** What you marked is the record of an independent reading, and it is worth nothing if it was touched later.

**Step 3.** Read `SP\Matt\book_strategy_Matt.md` §3 and §5 to §7: the witness rules, the parents, the unit types and sizes, and
the known hard places.

**Step 4. The rows, packet by packet.** Read `Pnn_rows.md` whole: the rows, with their reasons. Give every row a verdict and write
`C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\reader_F2\Rnn.json` (form below). Where a row's edge differs from your own seam, weigh the row's reasons against yours from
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
2. SBLGNT does not print 17:21, 18:11 and 23:14. That alone is no reason for or against a seam. **At 23:13 the two editions print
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

Run `python -B SP\Matt\review\assemble_review.py --out C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\reader_F2 --reviewer-model claude-fable-5-2 --packets-range 5-8`, and then `python -B SP\Matt\review\assemble_review.py --out C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\reader_F2 --reviewer-model claude-fable-5-2 --packets SP\Matt\review\r1\joins\packets --packets-range 92-92`, with SP written out in full. It checks that every row has one verdict, that every change is usable, and that your kept rows and proposed spans
together cover your verses once and in order, then writes `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\reader_F2\part_review.json`, or `join_review.json` for packet 92. If it refuses, correct the `R` file it names
and run it again. Do not write or edit `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\reader_F2\part_review.json`, or `join_review.json` for packet 92 by hand. If you think the assembler itself is wrong, say so in your final
message and stop there: never drop or bend a true finding to get past a check.

Budget: about 150 tool calls. If you run short, finish the packet you are on and say in your final message where you
stopped: a part-read is reported as a part-read.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "matt_reader_F2_a1", "execution_id": "matt_reader_F2_a1#e1", "packets_read": 0, "rows_judged": 0, "keep": 0, "change_boundary": 0,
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
