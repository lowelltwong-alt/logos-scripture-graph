# Luke find test: lane FT1 (execution luke_find_FT1_a1#e1)

LANE-MODEL: claude-sonnet-5-5

The book of Luke was divided into 148 reading passages. Some of those divisions were hard to decide. A record was kept so that anyone can later find out why a passage was divided as it
was. You are the newcomer who tests that: you know nothing about this work, and you get only the index to the record and one question. Work as a careful person would who wants a true answer.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\find_FT1`. It already exists. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\find_FT1\find_test_FT1.json` and working files to `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\find_FT1\work\`. Write nowhere else. Never run git, never write a receipt.
- Every path you may read is in the table under INPUTS. Open each by that exact path. No directory listing, no glob, no search of folders. The index names other files of this project: do not
  open those, and do not use `--full`, which would open them for you. State in your final message that you ran none.
- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\find_FT1

## THE QUESTION

**Of all the places where Luke was divided, which one were the people who divided it least sure of? What was the other way to do it, and why was it done as it was? Who decided, and what is still open?**

## How to look

`python -B SP\campaign\decision_index\show_decision.py --index SP\Luke\decision_trail\index_trial1\decision_index_Luke.v1.jsonl` reads the index. Run it with `--help` first; that is not counted.
After that, **every time you look something up, by this tool or in any other way, is one step.** Write each one down with the exact command and what it told you. There is no number you should aim for.
Do not look ahead and count less: your commands are compared with the record of this run.

Answer only from what the index shows. If it does not show something the question asks, write that it does not, under `could_not_find`. Do not fill a gap from your own knowledge of Luke. If what you
found contradicts itself or is hard to follow for someone new, say so under `hard_to_follow`: that is as useful as the answer.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| path | sha256 |
|---|---|
| `SP\campaign\decision_index\show_decision.py` | `490e760eb5ecd7b67507fd48d0ea4584ca7ce618ae7bb9eed075a3fd7ce26704` |
| `SP\Luke\decision_trail\index_trial1\decision_index_Luke.v1.jsonl` | `861a5e929c2802eee61fbd2f7d1b5c53cef54e6627dd054aa9306775d5a59f41` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

What each is for:
- `SP\campaign\decision_index\show_decision.py`: RUN in place, with `--index` as shown above; do not open it as text.
- `SP\Luke\decision_trail\index_trial1\decision_index_Luke.v1.jsonl`: the index, read through that script; do not print it whole. A script of your own may search it to check your quotes.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole: the continuation contract the efficiency block names.

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\find_FT1\find_test_FT1.json`

UTF-8, LF line ends, one JSON object:

```
{"schema": "m8_find_test.v1", "book": "Luke", "lane": "FT1", "reviewer_model": "claude-sonnet-5-5", "index_sha256": "<of the index file>", "rows_sha256": "dc0814822d1733c384d513ef6180462c35e685ca7e919522f05181e524c43b75", "disputes_sha256": "none yet",
 "steps": [{"n": 1, "command": "<exact>", "told_me": "..."}],
 "answer_decision_id": "M8-Luke-NNN", "span": "Luke.C.V-Luke.C.V",
 "answer": "<in your own words, 3 to 8 sentences: what was at stake, the other way, what decided it>",
 "who_decided": "...", "still_open": "...",
 "quotes": ["<the words of the index your answer rests on, exactly>"],
 "could_not_find": [], "hard_to_follow": []}
```

Copy the two hashes given above as they stand. In your notes write a verse as chapter, colon, verse; write a span as `Luke.C.V-Luke.C.V`. Before you finish, check by script that each quote stands in the index.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "FT1", "deliverable_sha256": "...", "answer_decision_id": "...", "steps": 0, "could_not_find": ["..."], "hard_to_follow": ["..."], "e19_selfreport": "..."}`.
Say plainly what you did not check.
