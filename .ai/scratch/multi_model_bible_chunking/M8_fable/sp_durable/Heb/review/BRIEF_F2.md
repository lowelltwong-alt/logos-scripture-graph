# Hebrews find test: lane F2 (execution 1)

LANE-MODEL: claude-sonnet-5-5

The book of Hebrews was divided into 63 reading passages. Some of those divisions were hard to decide. A record was kept so that anyone can later find out why a passage was divided as it
was. You are the newcomer who tests that: you know nothing about this work, and you get only the index to the record and one question. Work as a careful person would who wants a true answer.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_F2`. It already exists. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_F2\find_test_F2.json` and working files to `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_F2\work\`. Write nowhere else. Never run git, never write a receipt.
- Every path you may read is in the table under INPUTS. Open each by that exact path. No directory listing, no glob, no search of folders. The index names other files of this project: do not
  open those, and do not use `--full`, which would open them for you. State in your final message that you ran none.
- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_F2

## THE QUESTION

**Of all the places where Hebrews was divided, which one were the people who divided it least sure of? What was the other way to do it, and why was it done as it was? Who decided, and what is still open?**

## How to look

`python -B SP\campaign\decision_index\show_decision.py --index SP\Heb\decision_trail\index\decision_index_Heb.v1.jsonl` reads the index. Run it with `--help` first; that is not counted.
After that, **every time you look something up, by this tool or in any other way, is one step.** Write each one down with the exact command and what it told you. There is no number you should aim for.
Do not look ahead and count less: your commands are compared with the record of this run.

Answer only from what the index shows. If it does not show something the question asks, write that it does not, under `could_not_find`. Do not fill a gap from your own knowledge of Hebrews. If what you
found contradicts itself or is hard to follow for someone new, say so under `hard_to_follow`: that is as useful as the answer.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| path | sha256 |
|---|---|
| `SP\Heb\decision_trail\index\decision_index_Heb.v1.jsonl` | `d48186cecd2196deed21beb8cca798ebdb169d0ff968ef05e29fc73c535d325a` |
| `SP\campaign\decision_index\show_decision.py` | `722caaadfc0f94de0fea93d54df38eda9e24701e5b0296123acc24c83ce4cece` |

What each is for:
- `SP\Heb\decision_trail\index\decision_index_Heb.v1.jsonl`: the index entries of Hebrews, one JSON object per line; read it through the tool
- `SP\campaign\decision_index\show_decision.py`: RUN in place; prints entries of the index

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_rev\lane_F2\find_test_F2.json`

UTF-8, LF line ends, one JSON object:

```
{"schema": "m8_find_test.v1", "book": "Heb", "lane": "F2", "reviewer_model": "claude-sonnet-5-5", "index_sha256": "<of the index file>", "rows_sha256": "0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8", "disputes_sha256": "1ae2d3e0ef9b55180c2b40907f69392fa450a4532ed8c42216cc05ce11e454c0",
 "steps": [{"n": 1, "command": "<exact>", "told_me": "..."}],
 "answer_decision_id": "M8-Heb-NNN", "span": "Heb.C.V-Heb.C.V",
 "answer": "<in your own words, 3 to 8 sentences: what was at stake, the other way, what decided it>",
 "who_decided": "...", "still_open": "...",
 "quotes": ["<the words of the index your answer rests on, exactly>"],
 "could_not_find": [], "hard_to_follow": []}
```

Copy the two hashes given above as they stand. In your notes write a verse as chapter, colon, verse; write a span as `Heb.C.V-Heb.C.V`. Before you finish, check by script that each quote stands in the index.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "F2", "deliverable_sha256": "...", "answer_decision_id": "...", "steps": 0, "could_not_find": ["..."], "hard_to_follow": ["..."], "e19_selfreport": "..."}`.
Say plainly what you did not check.
