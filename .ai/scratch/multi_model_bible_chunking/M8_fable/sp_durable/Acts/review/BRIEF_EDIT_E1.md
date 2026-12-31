# EDIT CHECK BRIEF: do the corrected texts of the Acts record still read right? (M8_fable, lean process, OW-49)

LANE-MODEL: claude-sonnet-5-6

Acts was divided into passages, and a record says why each hard decision was made. Readers checked that record and gave corrections as old words and new words. A script put those words in, and in some stories it joined two neighbouring sentences with a semicolon. You check that the script did no damage. You wrote none of it.
Attempt `acts_edit_E1_a1`, execution `acts_edit_E1_a1#e1`. This is a check of wording only: you give no grade, and you don't judge whether a passage is divided well. This brief is binding.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_EDIT_E1

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_EDIT_E1` already exists, with `work\` in it. Write straight into it.
**Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is a glob, also in a harmless command such as `wc -c *`.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. The record names other files of this campaign: do not open those.
State in your final message that you ran no listing and no glob. Never open any session or agent transcript, `.output` file or compaction summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole by its exact path, then the packet whole, then go on. Say in your final message that it happened.

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_EDIT_E1`. Never run git, never write a receipt, never touch any registry.
- Run no Python and no network command. The only command you need is `sha256sum` on the files named below.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

| File | sha256 |
|---|---|
| `SP\Acts\review\record_check\edit_v1\packet_E1.md` | `8b2fc4440280c12475dcb323a93cf0f30ba3c78e7b430f1f1d4ac03a4e7cd4fc` |
| `SP\campaign\grader_models.v1.json` | `cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `b68287feee368e80a5066a46d553ba243f6207835fe57ea3f77de197e0402ba2` |

How each pinned file is used:

- `SP\Acts\review\record_check\edit_v1\packet_E1.md`: READ whole, with the Read tool; the 61 changed texts. If the Read tool cuts it short, read the rest by line range before you answer. The shell cuts its output, so never print it there.
- `SP\campaign\grader_models.v1.json`: READ; the grader carrier: the OW-25 fallback model and its statement.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole; the continuation contract the efficiency block names.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 4165-4224 only; the M8 ledger: OW-48, the owner's grant for this book.

## THE CHECK

About four replies are enough: the brief; all the inputs together in one reply; your answer file; your final message.

For each numbered text, read the whole text and ask four questions about the changed places:
1. Is the sentence whole and grammatical? Look for a word doubled, a word missing, a wrong capital letter, or a wrong space or stop.
2. Does each "it", "this", "both" or "he" near the change still point at the right thing?
3. Where two sentences are joined by a new semicolon, do the two belong together, and is the sentence still easy to follow?
4. Does the text now contradict itself, or say the same thing twice, because of the change?
Report only what is wrong. Do not ask for a change of taste or for more detail. A text may quote someone: leave a quotation as it is. Do not check statements about the Greek.

## THE FILE YOU WRITE

`C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_EDIT_E1\edit_check_E1.json`, saved with the Write tool:

```
{"schema": "m8_acts_edit_check.v1", "attempt_id": "acts_edit_E1_a1", "reviewer_model": "claude-sonnet-5-6", "packet_sha256": "<the digest you measured>", "texts_read": 0,
 "faults": [{"n": 0, "decision_id": "<id>", "kind": "broken | points_wrong | bad_join | contradiction | repeat", "text": "<the exact words at fault>", "why": "...", "old": "<exact words as they stand>", "new": "<the words that should stand there>"}]}
```

Leave the marks `<<` and `>>` out of `text`, `old` and `new`. No fault found is a good answer; so is a long list. Budget: about 10 tool calls.

## YOUR FINAL MESSAGE

JSON only: `{"attempt_id": "acts_edit_E1_a1", "texts_read": 0, "faults": 0, "context_compacted": 0, "unresolved_uncertainty": [], "not_checked": [], "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named"}`.
