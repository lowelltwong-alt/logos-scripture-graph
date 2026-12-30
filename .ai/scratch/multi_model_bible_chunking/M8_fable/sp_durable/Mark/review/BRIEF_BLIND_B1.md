# Bare-text division: lane B1 (execution 1)

LANE-MODEL: claude-sonnet-5-5
Attempt `mark_blind_B1_a1`, execution `mark_blind_B1_a1#e1`.

AUTHORIZATION: Lowell, the owner, chose this run through the question tool on 2026-12-21 at 19:48:50 UTC. The option in full: "New reader for Mark: Item 10: one new Sonnet reader divides all of Mark from the bare text. No break changes automatically. If you leave this out, a smaller test of two stretches runs instead."

You divide one New Testament book, a Gospel, into passages, from its bare text and nothing else. Nobody has told you how it was divided before, and you will not be told.
Others have worked on this book. Your division is worth something only because it is your own. Work to the highest standard you have.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\out`. It already exists. Write only there. Never run git, never write a receipt.
- Every path you may read is in the table under INPUTS. Open each by that exact path. No directory listing, no glob, no search of folders, no web.
  Every other file of this campaign would show you somebody's division, so opening one ends the lane. State in your final message that you opened none.
- Never open a session or agent transcript, an `.output` file or a compaction summary, even your own. If your context is
  compacted, re-read this whole brief first, then your own files under OUT, and go on from the last saved file.
- Run Python with `python -B` and with `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` set. Of the inputs you may run only `check_division.py`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\out

## What you are given

The whole book in 12 files, verse by verse, in three texts:

- **RP**: the Greek text of Robinson and Pierpont (Byzantine). It is the primary witness.
- **SBLGNT**: the Greek text of the Society of Biblical Literature, the secondary witness.
- **WEB**: the World English Bible.

The text is bare on purpose:

- The verses are numbered from 1 to the end of the book. The numbers mean nothing beyond that.
- Both Greek texts are in small letters throughout. Paragraph signs, headings, line breaks, footnote marks and the signs of the critical apparatus are taken out. The words and the punctuation are as printed, but where the WEB repeats an opening quotation mark inside a speech that is still going on, the repeat is left out.
- The files are cut by size. That a file begins or ends at a place is no sign of a break there, and each file repeats some verses of the one before it.

## What a passage is

A passage is the smallest stretch that has a beginning which the text itself marks, and after which the scene or the thought is closed, or the place, the time, the people or the subject changes.
There is no right length and no expected number. A break stands between two verses, never inside one.

## HOW YOU WORK: this order

1. For each file from T01 to T12, in order:
   - **Read it whole, with the Read tool,** by its exact path, with no offset and no limit. Read the Greek itself in both editions, and the English. If a tool shows only part of the file, read the rest before you go on.
   - Then save `OUT\marks_T01.json` (T02 and so on), in the form below, with the breaks you see in that file. Mark a place in a repeated stretch again if you see it again.
2. When you have read the whole book, decide. Look at it as one piece of writing: where does the story or the thought turn, and where is it finished? Save `OUT\division.json`. You may differ from your first marks; keep those files as they are, and list each change with its reason.
3. Run `python -B "C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\in\check_division.py" "C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\out\division.json"`. It checks the form and nothing else. Mend the form if it asks.
4. **Then stop.** Nothing else is asked of you.

Judge from the text. What shows a turn: a connective, a change of place, time, person or subject, an arrival or a departure, a question or its answer, a repeated or a new key word, a summary, a closing formula, the end of a scene or of an argument.
Punctuation is an editor's work and is weak evidence by itself.

You may know this book, and the chapters and paragraphs of printed Bibles may come to mind. Don't follow them: draw a break only where you can show it from the words. Say in `remembered` where a printed division came to mind and whether it moved you. An honest answer there is useful, and it counts against nobody.

**Your reading is measured.** When you finish, what your tools returned to you is compared with the files piece by piece, each of the three texts on its own, and every path you opened is listed.
If a text is under 99%, or a file outside the table was opened, the division is not used. A script may count or compare; it never takes the place of reading.

## The form

```json
{"schema": "m8_bare_text_division.v1", "lane": "B1", "reviewer_model": "claude-sonnet-5-5",
 "breaks": [{"after": 901, "before": 902, "how_sure": "clear|likely|close", "words": "<the Greek words that show it, and which verse and edition they are in>", "why": "<your reason, in a sentence or two>", "rival": "<the best other place for this break, or none>"}],
 "unsure": [{"after": 905, "before": 906, "leaning": "break|no break", "why": "<what speaks for it and against it>"}],
 "changed_from_first_marks": ["<the place, and why>"],
 "remembered": "<where a printed division came to mind, and whether it moved you>",
 "remarks": "<anything that a later reader should know>"}
```

The numbers in this example stand for no verse. Put under `breaks` every place where you would divide, and under `unsure` every place that you weighed seriously and did not draw. No place stands in both. `marks_TNN.json` needs only `breaks` and `unsure`.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| path | sha256 |
|---|---|
| `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\in\T01.md` | `796e8cd55dbaa303c6ae94f3c9372a1129ecfc844385e990156ea8ce02ac905b` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\in\T02.md` | `edf8b926e4d161e8724206b79d94617eeff82acd81280ce4f0964225c14a4994` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\in\T03.md` | `06d6e26b339fc27d3664fb8bcfb420e46d3e4c023e706de6592661a0d967dd32` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\in\T04.md` | `f90494e2e03118cb237b9358bb546e0e7b0f74673df23efdc9e699ce3e9d8d39` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\in\T05.md` | `88988453ab9308a5659d040b95652d21248a9c0103d2738b7fe11b28f0d4061d` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\in\T06.md` | `6df2d2d759f4bf41b0ba5b4dd6f10cbe6d5d3bd8fa99caf11e81259a70765cd4` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\in\T07.md` | `4c20eacb3748ad77b4f302915e4fba10df8b3bc914e1795426178b7a6c236e86` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\in\T08.md` | `3ff305dc57e240349f857fad5f5a145b99b4885a156bf9d9482b5951e7c76bbe` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\in\T09.md` | `922c45579a233c5fb72d73e48c35ecc21971ad0c54fc8caabf8039a5fc6bc207` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\in\T10.md` | `bcdb00ea9319cfcd29b66ec5b2b2927af1f6fd890acbf553da713dd06867dc70` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\in\T11.md` | `0125011bb85c7b19e7611b29f324ef5110b4460c990fdefd0f9a705674f15a0d` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\in\T12.md` | `3797f6245927d044710185197e930c27299124f68d935fcb0c9d948c0c19eeb5` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\blind_B1\in\check_division.py` | `d9c1a1c398a348a907021cf6644dcce38fc742db2737993f6ea2f6dc83d6b11d` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

`SP` stands for `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. The contract is the only file there that you may open.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "B1", "deliverable_sha256": "...", "breaks": 0, "unsure": 0, "read_whole": ["T01.md"], "not_read": ["..."], "other_files_opened": ["..."], "e19_selfreport": "..."}`.
Say plainly what you did not read.
