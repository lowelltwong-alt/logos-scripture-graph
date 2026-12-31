# JUDGE'S BRIEF: disputed divisions in Matthew (M8_fable, lean process, OW-49)

LANE-MODEL: claude-fable-5-2

Some stretches of Matthew can be divided in more than one way. You are the judge who decides them. Attempt `matt_judge_a1`, execution
`matt_judge_a1#e1`. The rows are candidate-only, NON-AUTHORIZING research. This brief is binding.

**What is wanted.** For each place, the division the text itself supports best, with reasons taken from the text. You work in three
steps, and each step's file is closed before the next step's packet is opened: first your own division from the verses alone, then a
first ruling after reading the arguments, then your ruling after reading the rows. A close call is a fair answer: say how close it is.
A place where every division has a real case still needs one ruling. Your ruling is recorded as you give it. Work to the highest standard you have.

The arguments do not say who wrote them, how many hold them, or which division is in use. Do not look for it. The rows of step 3
show the division in use, which has no better claim for being in use.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\judge

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\judge` already exists, with `work\` in it. Write straight into it. **Never run any
existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. State in your final
message that you ran no listing and no glob. Never open any session or agent transcript, `.output` file or compaction
summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole by its exact path, then your own `FIRST.json`, `DRAFT.json` and
`RULING.json` as far as they exist, then the packet of the step you were in, whole. Nothing else may be used to rebuild.

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\judge`.
- Never run git, never write a receipt, never touch any registry.
- Do not open any file or folder under `SP\Matt` that is not pinned below, any other book's folder, or any other model's chunking of
  Matthew. Do not search the web.
- **Python:** put your scripts in `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\judge\work\` and run them as files with `python -B`, with `PYTHONDONTWRITEBYTECODE=1` and
  `PYTHONUTF8=1` set. Never use `python -c` or `python -`.
- **The tools you may RUN**, and no others: `SP\Matt\review\judge\judge_check.py`, as named in each step, and the word lookup described
  next (it only prints). You may import `SP\Matt\tools\matt_lib.py`.

## THE WORD LOOKUP

`python -B SP\Matt\review\word_lookup.py C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\words verse C:V` prints each word of a verse in both editions: form, lemma, Strong's number
and parse. `... word Gnnnn` prints one word's counts, lexicon entries and Hebrew links (`--full` for whole texts). `... parsed` lists the
words the two editions parse differently: use it from step 2 on. `... rules` prints the rules of use; run it once, before your first claim about a word. They
bind you: a lexicon entry is that lexicon's claim; a count belongs to one edition; a word marked CONTESTED has no settled number; where
the editions are PARSED DIFFERENTLY, cite both and choose neither. **Never open the data file behind it**; look words up. Use it whenever
a reason of yours rests on a word's form, meaning or count.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

| input | sha256 |
|---|---|
| `SP\Matt\review\judge\J1_text.md` | `30f14711aede7f06e8c6bc456f148c5a1d92612cbcd3f86c533401c0f3b6d859` |
| `SP\Matt\review\judge\J2_arguments.md` | `9aaaf06b5a4c66d7556b927627ad62d9f49868eb078a8bf9587b0203182761cf` |
| `SP\Matt\review\judge\J3_rows.md` | `674134e18720054658c69ab899bee41ebc4e49d80addaaf9bbec09909b9c8e8e` |
| `SP\Matt\review\judge\judge_check.py` | `e3d3fd9fc02cc7fc029d14d947fb665be0a8846c00af83e72d9d675a5dd66b37` |
| `SP\Matt\review\judge\files.json` | `1bd8974928167132d791a2944ad6b470a636a7c98cbdcad714d076f7dbf8e10d` |
| `SP\Matt\review\word_lookup.py` | `e75ba1bd519b03a170c384cb9d9b152da97dc803a92c0704fdb507674dd918e8` |
| `SP\..\BIBLE_CHUNKING_METHOD.v9.md` | `470c4b6af10c3bbf1207d73fe4757a2f25e270dead17a5423ad3dff038f6cf19` |
| `SP\Matt\Matt_rp.txt` | `50e87dd71b1e57f8e75d31f8371ef3f80abb5f06b8f6963627389da3aef058d5` |
| `SP\Matt\Matt_sbl.txt` | `b51e48969a81c1a56ffb3941f942077cae97a7df7b32dd5401782df4bdbea3ba` |
| `SP\Matt\Matt_web_clean.txt` | `0db80bcfa610432c6faa481e7a4d909b142597fb60ef10ce78bc7dc3d998059d` |
| `SP\Matt\tools\matt_lib.py` | `4fff785fcce646028331958c594b5715251d9d2b449eb72ea0cdb538cbc9358b` |
| `SP\..\greek_substrate\tools\greek_lib.py` | `a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

How you may use each input:

- `SP\Matt\review\judge\J1_text.md`: READ whole in step 1. The passages: verses only.
- `SP\Matt\review\judge\J2_arguments.md`: READ whole in step 2, and not before FIRST.json has passed. The arguments.
- `SP\Matt\review\judge\J3_rows.md`: READ whole in step 3, and not before DRAFT.json has passed. The rows as they stand.
- `SP\Matt\review\judge\judge_check.py`: RUN as named in each step; do not open it. The checker.
- `SP\Matt\review\judge\files.json`: for judge_check.py; never open it. For the checker.
- `SP\Matt\review\word_lookup.py`: RUN as named above. The word lookup over the extracts listed after this table.
- `SP\..\BIBLE_CHUNKING_METHOD.v9.md`: READ the named lines only. What a unit is, and what licenses a boundary.
- `SP\Matt\Matt_rp.txt`: READ by script if needed, from step 1 on. The RP text, verse by verse.
- `SP\Matt\Matt_sbl.txt`: READ by script if needed. The SBLGNT text.
- `SP\Matt\Matt_web_clean.txt`: READ by script if needed. The World English Bible.
- `SP\Matt\tools\matt_lib.py`: IMPORT if you need it. Loads the three texts.
- `SP\..\greek_substrate\tools\greek_lib.py`: used by matt_lib; do not open. Greek helpers.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole. The continuation contract the efficiency block names.

The word extract, outside SP. The lookup checks its digest when it opens the file:

| file in `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\words` | sha256 |
|---|---|
| `words.json` | `6e5888a326c017b03229f2e93da9e897d1db46ce9e42727d04fec21ec1b31be2` |
| `ALL_words.jsonl.xz` | `5037601f3b7929ea5153c9e9a1e218fa6112aa5f97c488ccb1afe0b2e5e80291` |

## THE WORK

Read every packet whole, with the Read tool, in as many parts as you need, by line number, and skip none of it. How much of each packet, and of
each of the three Bible texts in it, your tools showed you is measured from the record afterwards. A ruling whose judge did not see every line
is sent back.

**Step 1. Your own division, from the text alone.** Read `SP\..\BIBLE_CHUNKING_METHOD.v9.md`, lines 171-210, and no other part of that
file: what a unit is, and what evidence licenses a boundary. Then read `J1_text.md` whole: twelve passages in RP, SBLGNT and the World
English Bible. Divide every one of them from its first verse to its last. Write `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\judge\FIRST.json`:

```
{"passages": {"A": {"seams": [{"seam": "C:V/C:V", "why": "<the signs in the text on both sides>"}], "unsure": ["C:V/C:V"]}, "B": {...}, ... "L": {...}}}
```

A seam is the last verse of one unit and the first verse of the next. `seams` are the ones you would cut; `unsure` holds every place where you
could go either way, also when you cut there. Then run `python -B SP\Matt\review\judge\judge_check.py --out C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\judge --step first`, with SP written
out in full. When it passes, the file is closed: never change it. **Open neither of the other two packets before that.**

**Step 2. The arguments.** Read `J2_arguments.md` whole. It names the places to be ruled on, says which of them make one question, gives the arguments, and
gives the form of your file. Test each argument against the verses before you use it. Write `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\judge\DRAFT.json` in that form and run the checker with `--step draft`. When it passes, that file is closed too.
**Do not open the rows before that.**

**Step 3. The rows.** Read `J3_rows.md` whole: how the book stands now, with each row's own reasons. Weigh whether anything there changes your
first ruling. Write `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\judge\RULING.json`, in the same form, and run the checker with `--step final`. Where a ruling differs from DRAFT.json, say
in `changed_after_rows` what in the rows moved you. If the final step passes and you then see a mistake, correct `RULING.json` and run it again.

## HOW TO WEIGH

1. The text decides: its formulas, its changes of speaker, place, time and hearers, its repeated words, its syntax. A boundary needs evidence on
   both of its sides.
2. This book's own plan is quoted in `J2_arguments.md` and labelled as ours. It is one argument. It does not decide the text, and you may rule against it.
3. Length and working size never license a seam and never forbid one. Paragraph marks of any edition inform and do not decide.
4. RP (Robinson-Pierpont, Byzantine) is the primary Greek witness. Where SBLGNT differs and the difference bears on an edge, say so. The textual
   standing of a passage is never a reason for a seam.
5. Let Scripture interpret Scripture: where a word or formula bears on a seam, weigh how Matthew uses it elsewhere, and then the rest of Scripture.
   Never let a disputed doctrine move an edge, and never settle one.
6. The number of arguments under a division, and their length, say nothing about its strength.

## FINISH

Budget: about 90 tool calls. If you run short, finish the step you are in and say in your final message where you stopped.

## YOUR FINAL MESSAGE

Return JSON only:

```
{"attempt_id": "matt_judge_a1", "execution_id": "matt_judge_a1#e1", "steps_passed": ["first", "draft", "final"],
 "rulings": [{"place": "A", "division": ["..."], "closeness": "...", "why": "<one sentence>"}],
 "part_1_rule": "<one sentence>", "changed_after_arguments": ["<place, one line>"], "changed_after_rows": ["<place, one line>"],
 "packets_read_whole": {"J1_text.md": "yes | no", "J2_arguments.md": "yes | no", "J3_rows.md": "yes | no"},
 "order_kept": "yes | no, and what was opened early", "ruling_checked_sha256": "<as the checker printed it>", "word_lookups": 0,
 "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}], "not_checked": ["..."],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "one judge's reading, not independent proof"}
```
