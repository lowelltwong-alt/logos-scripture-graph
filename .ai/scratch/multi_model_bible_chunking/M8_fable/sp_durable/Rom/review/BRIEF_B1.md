# Bare-text division: lane B1, execution `rom_bare_text_b1_a1#e1`

LANE-MODEL: claude-sonnet-5-5

You divide one New Testament letter into passages, from its bare text and nothing else. Nobody has told you how it was divided before, and you will not be told.
Others have worked on this letter. Your division is worth something only because it is your own. Work to the highest standard you have.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_bare_B1\out`. It already exists. Write only there. Never run git, never write a receipt.
- Every path you may read is in the table under INPUTS. Open each by that exact path. No directory listing, no glob, no search of folders, no web.
  Every other file of this campaign would show you somebody's division, so opening one ends the lane. State in your final message that you opened none.
- Never open a session or agent transcript, an `.output` file or a compaction summary, even your own. If your context is
  compacted, re-read this whole brief first, then your own files under OUT, and go on from the last saved file.
- Run Python with `python -B` and with `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` set. Of the inputs you may run only `check_division.py`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_bare_B1\out

## What you are given

The whole letter in nine files, verse by verse, in three texts:

- **RP**: the Greek text of Robinson and Pierpont (Byzantine). It is the primary witness.
- **SBLGNT**: the Greek text of the Society of Biblical Literature, the secondary witness.
- **WEB**: the World English Bible.

The text is bare on purpose:

- The verses are numbered from 1 to the end of the letter. The numbers mean nothing beyond that.
- Both Greek texts are in small letters throughout. Paragraph signs, headings, line breaks, footnote marks and the signs of the critical apparatus are taken out. The words and the punctuation are as printed.
- The files are cut by size. The place where a file begins or ends is no sign of a break, and each file repeats some verses of the one before it.

AFTER-CLOSE SCOPE: a reader's own division only. This lane changes no passage, row, close record or shared file.

## What a passage is

A passage is the smallest stretch that has a beginning which the text itself marks, and after which the thought is closed, or the voice, the people addressed or the subject changes.
A quotation stays with the argument it serves. A single verse standing alone is rare and needs a strong reason. A break stands between two verses, never inside one.

## HOW YOU WORK: this order

1. For each file from T01 to T09, in order:
   - **Read it whole, with the Read tool,** by its exact path, with no offset and no limit. Read the Greek itself in both editions, and the English. If a tool shows only part of the file, read the rest before you go on.
   - Then save `OUT\marks_T01.json` (T02 and so on), in the form below, with the breaks you see in that file. Mark a place in a repeated stretch again if you see it again.
2. When you have read the whole letter, decide. Look at it as one piece of writing: where does the thought turn, and where is it finished? Save `OUT\division.json`. You may differ from your first marks; keep those files as they are, and list each change with its reason.
3. Run `python -B "C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_bare_B1\in\check_division.py" "C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_bare_B1\out\division.json"`. It checks the form and nothing else. Mend the form if it asks.
4. **Then stop.** Nothing else is asked of you.

Judge from the text. What shows a turn: a connective, an address, a change of person, mood or subject, a question or its answer, a repeated or a new key word, a quotation and what is drawn from it, a closing formula, the end of an argument.
Punctuation is an editor's work and is weak evidence by itself.

You may know this letter, and the chapters and paragraphs of printed Bibles may come to mind. Don't follow them: draw a break only where you can show it from the words. Say in `remembered` where a printed division came to mind and whether it moved you. An honest answer there is useful, and it counts against nobody.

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
| `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_bare_B1\in\T01.md` | `4379c4f524008f99bba02133c2e772b49c4630a2fed7f1bf1f5630a1b3dc7532` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_bare_B1\in\T02.md` | `2df1a8be3ee9c9b3bcd9ec94bd8b934a856ad4372365efa999a41883ed2a3ad6` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_bare_B1\in\T03.md` | `3205b1865ffb7599ec31d35469ea9fe52391021f19e4153c541f9b9be1b05486` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_bare_B1\in\T04.md` | `aba145b7037655a294c8a637d23a1ed320f13ff26640bda0fd5142632843be31` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_bare_B1\in\T05.md` | `3e59445fef113b6f64f453b4ed8b7a399692aef96c0e7095352e9c487e2f2486` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_bare_B1\in\T06.md` | `23561b9c309d1f83180dd8992240f956b84a8d5decc2538f308b7cbf8bd60e89` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_bare_B1\in\T07.md` | `f36f4623dcf56da64767e89e2d3a81f940ed380a8468b0caf9454769e84a8e7a` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_bare_B1\in\T08.md` | `f051ddc49109cb9a98b88e0a1520a2c34573747e2b24e264adcc768a7b48a6e0` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_bare_B1\in\T09.md` | `9849567fcdac41915ce2f4120892e6812cd511909c36bf36d0e0f8528a29a76b` |
| `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_bare_B1\in\check_division.py` | `5681554ab81a21b928a525ec677bface07bbdb74132065bd1a4f0f7f0183d612` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

`SP` stands for `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. The contract is the only file there that you may open, apart from this brief and the ledger lines your launch message names.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "B1", "deliverable_sha256": "...", "breaks": 0, "unsure": 0, "read_whole": ["T01.md"], "not_read": ["..."], "other_files_opened": ["..."], "e19_selfreport": "..."}`.
Say plainly what you did not read.
