# Matthew: check one field of the decision record against the verses it cites, lane FC, run matt_fixconf_FC_a1#e7

LANE-MODEL: claude-sonnet-5-6

Matthew is divided into 202 reading units, and for each unit a record is kept. One of its fields holds notes on the wording: repeated words, counts, places where the editions differ,
and where each statement comes from. You check one such field, of one unit (passage 150, Matthew 23:13-23:15). You did not write it. Judge it only against the lines printed with it. A person who trusts a false
record is worse off than one with no record, so look for what is wrong and say it plainly. If all of it is right, say that just as plainly. Work to the highest standard you have.

## E-19: paths and folders

- `SP` below means `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`.
- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\check_FC_s7_e7`. It already exists, and you need not write anything into it: the verdict is your final message, and a script saves it. The paper is one unit, so there is nothing to save on the way. Write nowhere else. Never run git, never write a receipt.
- Never run an existence check, a listing, a glob or a recursive search. Every path you need is written here; open each by that exact path.
- Everything under SP is READ ONLY.
- If your context is compacted, re-read this whole brief first, then go on.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\check_FC_s7_e7

## Budget: 3 tool calls, two messages

This is a small paper: one field and 30 lines. The launch message names the calls: the digests of this brief and of the part, this brief, and the part, all in your first message. Your second
message is your final message with the verdict. Everything needed for the judgment stands in the part. Open no other file of this project: what you opened is measured.

## How you read (a script measures it when you land)

1. Read this file whole, once, with the Read tool, from its first line to its last:
   1. `SP\Matt\decision_trail\readers\FC\s7\packet\sitting_7_part_1.md`
2. Do not filter, cut, sample or shorten it.
3. When you land, a script counts every line of 25 characters or more of the file in what your tool results showed you. Under 99% the run is refused whole and goes to another reader.

## What the item is

It starts `### <id> | passage <number> | <where>`. NOW is the field as it stands in the record, whole. WITNESS is, taken by script from the editions, every verse the field cites in RP (the
Robinson-Pierpont Byzantine text), SBLGNT and the WEB. `[fn]` in a WEB line stands where the WEB attaches a note. The last three lines list every place in Matthew where two of the Greek words
stand, and how one word is parsed.

Take the field sentence by sentence. For each statement ask: is it true of the text? Check every verse number against what that verse says, every Greek quotation letter by letter
(accents and critical signs included) and every count. `rp:Matt.<chapter>.<verse>` and `sbl:Matt.<chapter>.<verse>` after a quotation name the edition and the verse it is taken from: check that the quoted words stand there. Tags
such as (MEASURED: ...), (EXTRACTED: ...) and (REPORTED: ...) say where the statement before them comes from: counted by a script, taken from the texts, or reported by another source. The tools
named in them are not shown to you: say in `note` what you could not check for that reason, and judge the statement by the lines.

## Verdicts

- `true`: every statement of NOW is borne out by WITNESS, or is an inference WITNESS allows.
- `false`: a statement in NOW is not borne out by WITNESS, or WITNESS contradicts it. Quote the exact words.
- `incomplete`: nothing false, but something in WITNESS that bears on the decision is left out. Say what.
- `cannot_tell`: WITNESS does not settle it. Say what is missing.

Do not ask for a change of taste in the writing. Do not pass a statement you think is wrong because it is small. Make no claim about what any church, tradition or group holds.

## INPUTS (verify the part's sha256 before use; a mismatch is a hard stop)

| input | sha256 |
|---|---|
| `SP\Matt\decision_trail\readers\FC\s7\packet\sitting_7_part_1.md` | `8dbd1a3f2d943bdf2bf47e305865094d561b9c8c6e85466b6569d059872d78a3` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

What each is for (all READ ONLY):

- `SP\Matt\decision_trail\readers\FC\s7\packet\sitting_7_part_1.md`: the field and the lines it cites: read it whole.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: the continuation contract; open it only if your context is compacted.

`SP\..\ERROR_PATTERN_LEDGER.v1.md`: lines 3412-3434 and 4872-4895 hold the grant; the check does not need them. Other sessions append to its end while you work, so it carries no digest here; those lines do not change.

## YOUR FINAL MESSAGE IS THE VERDICT

JSON only, in this form, with nothing before or after it:

```
{"lane": "FC", "sitting": 7, "book": "Matt", "reviewer_model": "claude-sonnet-5-6", "parts_sha256": ["<as verified>"],
 "items": [{"id": "R001", "verdict": "true|false|incomplete|cannot_tell", "words": "<exact words of NOW at fault, or empty>", "why": "<what the lines show, with the verses, statement by statement>"}],
 "verdict": "pass|fail", "note": "<what you did not check, and anything a later reader should know>",
 "e19_selfreport": "<say that you ran no listing and no glob>", "limit": "a check of one field against printed lines, not independent proof"}
```

`verdict` is `pass` only if the item is `true`.

