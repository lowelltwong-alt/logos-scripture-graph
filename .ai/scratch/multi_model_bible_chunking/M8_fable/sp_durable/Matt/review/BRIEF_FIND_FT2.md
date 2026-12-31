# Matthew find test: lane FT2 (execution matt_find_FT2_a1#e1)

LANE-MODEL: claude-sonnet-5-6

The book of Matthew was divided into 202 reading passages. Some of those divisions were hard to decide. A record was kept so that anyone can later find out why a passage was divided as it
was. You are the newcomer who tests that: you know nothing about this work, and you get only the index to the record and one question. Work as a careful person would who wants a true answer.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\find_FT2`. It already exists. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\find_FT2\find_test_FT2.json` and working files to `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\find_FT2\work\`. Write nowhere else. Never run git, never write a receipt.
- Every path you may read is in the table under INPUTS. Open each by that exact path. No directory listing, no glob, no search of folders. The index names other files of this project: do not
  open those, and do not use `--full`, which would open them for you. State in your final message that you ran none.
- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\find_FT2


## THE QUESTION

**Of all the places where Matthew was divided, which one were the people who divided it least sure of? What was the other way to do it, and why was it done as it was? Who decided, and what is still open?**

## How to look

`python -B SP\campaign\decision_index\show_decision.py --index SP\Matt\decision_trail\index\decision_index_Matt.v1.jsonl` reads the index. Run it with `--help` first; that is not counted.
Checking the sha256 of the inputs, reading the continuation contract and running `--help` are not lookups and are not counted.
Write the tool's output to a file under `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\find_FT2\work\` and read it there: the console cuts long output off.
After that, **every time you look something up, by this tool or in any other way, is one step.** A step is one run of the lookup script; reading or searching the file that run saved is part of that run. Opening the README or the glossary isn't a step. Write each one down with the exact command and what it told you. There is no number you should aim for.
Do not look ahead and count less: your commands are compared with the record of this run.

Answer only from what the index shows. If it does not show something the question asks, write that it does not, under `could_not_find`. Do not fill a gap from your own knowledge of Matthew. If what you
found contradicts itself or is hard to follow for someone new, say so under `hard_to_follow`: that is as useful as the answer.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| path | sha256 |
|---|---|
| `SP\campaign\decision_index\show_decision.py` | `bfd439f9065ac0800a74a7218d8e3f6c221c40933613a4c07a85c05da5a2d9da` |
| `SP\Matt\decision_trail\index\decision_index_Matt.v1.jsonl` | `ed6be8d7b3763c67cac2d6eee526667f33410ae00384d1775f2ac0d1a44c0faa` |
| `SP\campaign\decision_index\GLOSSARY.v1.md` | `15957972b11889216f734333e4feec39c066bd9ea1737f00446dab1df85a1b13` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

What each is for:
- `SP\campaign\decision_index\show_decision.py`: RUN in place, with `--index` as shown above; do not open it as text.
- `SP\Matt\decision_trail\index\decision_index_Matt.v1.jsonl`: the index, read through that script; do not print it whole. A script of your own may search it to check your quotes.
- `SP\campaign\decision_index\GLOSSARY.v1.md`: READ whole: what the words and columns of the lookup script mean.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole: the continuation contract the efficiency block names.

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\find_FT2\find_test_FT2.json`

UTF-8, LF line ends, one JSON object:

```
{"schema": "m8_find_test.v1", "book": "Matt", "lane": "FT2", "reviewer_model": "claude-sonnet-5-6", "index_sha256": "<of the index file>", "rows_sha256": "03ee831704b5696e5798655cf9415e542697be14ae184e3a4d5c3b8e06ce964a", "disputes_sha256": "c7352fc0fe2a13b6ba08f77fb09eebfe30efe7b841b4fd159b8a593a1c22a0ec",
 "steps": [{"n": 1, "command": "<exact>", "told_me": "..."}],
 "answer_decision_id": "M8-Matt-NNN", "span": "Matt.C.V-Matt.C.V",
 "answer": "<in your own words, 3 to 8 sentences: what was at stake, the other way, what decided it>",
 "who_decided": "...", "still_open": "...",
 "quotes": ["<the words of the index your answer rests on, exactly>"],
 "could_not_find": [], "hard_to_follow": []}
```

Copy the two hashes given above as they stand. In your notes write a verse as chapter, colon, verse; write a span as `Matt.C.V-Matt.C.V`. Before you finish, check by script that each quote stands in the index.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "FT2", "deliverable_sha256": "...", "answer_decision_id": "...", "steps": 0, "could_not_find": ["..."], "hard_to_follow": ["..."], "e19_selfreport": "..."}`.
Say plainly what you did not check.
