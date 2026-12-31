# NOTES CHECK BRIEF: do the notes for Acts say only what the record bears out? (M8_fable, lean process, OW-49)

LANE-MODEL: claude-sonnet-5-6

Acts was divided into 154 passages. Its notes tell later readers how that was done, what was checked, what failed and what is still open. You check those notes against the records they speak of. You wrote none of it.
Attempt `acts_notes_N1_a1`, execution `acts_notes_N1_a1#e1`. This is a check of the notes only: you give no grade, and you don't judge whether a passage is divided well. This brief is binding.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_NOTES_N1

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_NOTES_N1` already exists, with `work\` in it. Write straight into it.
**Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob, also in a harmless command such as `wc -c *`.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. The record names other files of this campaign: do not open those.
State in your final message that you ran no listing and no glob. Never open any session or agent transcript, `.output` file or compaction summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole by its exact path, then both packet files whole, then go on. Say in your final message that it happened.

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_NOTES_N1`. Never run git, never write a receipt, never touch any registry.
- Run no Python and no network command. The only command you need is `sha256sum` on the files named below.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

| File | sha256 |
|---|---|
| `SP\Acts\review\record_check\notes_v1\packet_N1_1.md` | `03c74b07174c33f0abfe863e4cadfc0cf98f4a169cb65145567d54d63fb0878a` |
| `SP\Acts\review\record_check\notes_v1\packet_N1_2.md` | `ea0fc1d144c3485a501c36560788bb280f3151dc59428e169cbf6f6355f1d9aa` |
| `SP\campaign\grader_models.v1.json` | `cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `b68287feee368e80a5066a46d553ba243f6207835fe57ea3f77de197e0402ba2` |

How each pinned file is used:

- `SP\Acts\review\record_check\notes_v1\packet_N1_1.md`: READ whole, with the Read tool; the notes, line by line, and the records A to D.
- `SP\Acts\review\record_check\notes_v1\packet_N1_2.md`: READ whole, with the Read tool; the records E to Q.
  Each packet file is about 51,000 bytes. If the Read tool cuts one short, read the rest by line range until you have seen its last line, before you answer. The shell cuts its output, so never print them there.
- `SP\campaign\grader_models.v1.json`: READ; the grader carrier: the OW-25 fallback model and its statement.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole; the continuation contract the efficiency block names.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 4165-4224 only; the M8 ledger: OW-48, the owner's grant for this book.

## THE CHECK

About five replies are enough: the brief; all the inputs together in one reply; the rest of any file that was cut short; your answer file; your final message.

Go through Part 1, the notes, line by line, and ask of each statement:
1. Is it true by the records? Check every number, verse, passage, name, model and "both", "all", "none" or "only" that a record in Part 2 speaks of. Check that a list and its count agree.
2. Does it say more than the record says, or leave out something that makes it read better than it was? The notes must not make a check look passed that was not passed.
3. Would someone who has never seen this project read it wrongly?
4. Do two places in the notes contradict each other?
5. Is a word used that a later reader could not know and that the notes do not explain?
A line in square brackets that begins with "at the close" is filled in later; leave it. What the records given to you do not cover goes under `not_covered`, with the line number: do not guess, and do not call it false. Report only what is wrong. Do not ask for a change of taste.

## THE FILE YOU WRITE

`C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_NOTES_N1\notes_check_N1.json`, saved with the Write tool:

```
{"schema": "m8_acts_notes_check.v1", "attempt_id": "acts_notes_N1_a1", "reviewer_model": "claude-sonnet-5-6", "packet_sha256": ["<the digest you measured of packet_N1_1.md>", "<of packet_N1_2.md>"], "last_line_read": ["<the last line of packet_N1_1.md, its first 60 characters>", "<of packet_N1_2.md>"],
 "checked": ["<one line for each section of the notes: its heading, and the letters of Part 2 that bear it out>"],
 "faults": [{"n": 1, "line": 0, "kind": "not_true | says_too_much | leaves_out | misleading | unclear | contradiction", "text": "<the exact words at fault>", "why": "<what the record says, with its letter>", "new": "<the words that should stand there>"}],
 "not_covered": [{"line": 0, "text": "<the statement>"}]}
```

No fault found is a good answer; so is a list of them. Budget: about 10 tool calls.

## YOUR FINAL MESSAGE

JSON only: `{"attempt_id": "acts_notes_N1_a1", "faults": 0, "not_covered": 0, "context_compacted": 0, "unresolved_uncertainty": [], "not_checked": [], "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named"}`.
