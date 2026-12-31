# Revelation find test: lane WBK (execution rev_find_test_k1_a1#e1)

LANE-MODEL: claude-fable-5-2 (Agent model 'fable'), as a CHECK lane

The book of Revelation was divided into 95 reading passages. Some of those divisions were hard to decide. A record was kept so that anyone can later find out why a passage was divided as it
was. You are the newcomer who tests that: you know nothing about this work, and you get only the index to the record and one question. Work as a careful person would who wants a true answer.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBK`. It already exists. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBK\find_test_WBK.json` and working files to `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBK\work\`. Write nowhere else. Never run git, never write a receipt.
- Every path you may read is in the table under INPUTS. Open each by that exact path. No directory listing, no glob, no search of folders. The index names other files of this project: do not
  open those, and do not use `--full`, which would open them for you. State in your final message that you ran none.
- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBK

## THE QUESTION

**Of all the places where Revelation was divided, which one were the people who divided it least sure of? What was the other way to do it, and why was it done as it was? Who decided, and what is still open?**

## How to look

`python -B SP\campaign\decision_index\show_decision.py --index SP\Rev\decision_trail\index\decision_index_Rev.v1.jsonl` reads the index. Run it with `--help` first; that is not counted.
Checking the sha256 of the inputs, reading the continuation contract and running `--help` are not lookups and are not counted.
Write the tool's output to a file under `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBK\work\` and read it there: the console cuts long output off.
After that, **every time you look something up, by this tool or in any other way, is one step.** Write each one down with the exact command and what it told you. There is no number you should aim for.
Do not look ahead and count less: your commands are compared with the record of this run.

Answer only from what the index shows. If it does not show something the question asks, write that it does not, under `could_not_find`. Do not fill a gap from your own knowledge of Revelation. If what you
found contradicts itself or is hard to follow for someone new, say so under `hard_to_follow`: that is as useful as the answer.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| input | sha256 |
|---|---|
| `SP\campaign\decision_index\show_decision.py` | `0937afa4707af1d2430774ecc9a3f70529979b92ceef7b13641366944fea2561` |
| `SP\Rev\decision_trail\index\decision_index_Rev.v1.jsonl` | `284081f87f7b2171d9cca0e62a29f9fecf7b89bd2210a05220fef76b98d131a0` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

How you may use each input:

- `SP\campaign\decision_index\show_decision.py`: RUN in place, with `--index` as shown above; do not open it as text. The viewer of the index.
- `SP\Rev\decision_trail\index\decision_index_Rev.v1.jsonl`: read through that script; do not print it whole. A script of your own may search it to check your quotes. The index of the decision record.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole. The continuation contract the efficiency block names.

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBK\find_test_WBK.json`

UTF-8, LF line ends, one JSON object:

```
{"schema": "m8_find_test.v1", "book": "Rev", "lane": "WBK", "reviewer_model": "claude-fable-5-2 (Agent model 'fable'), as a CHECK lane", "index_sha256": "<of the index file>", "rows_sha256": "567d58477692f337239eb96ab5864963f365734b03767f16fdc459b9ecf442f7", "disputes_sha256": "1cbf644d84838dd3f5461aec11d3e572f7e61160a27237f3be12b9a59ddf5bf3",
 "steps": [{"n": 1, "command": "<exact>", "told_me": "..."}],
 "answer_decision_id": "W<part>-<number>, as the index writes it", "span": "Rev.C.V-Rev.C.V",
 "answer": "<in your own words, 3 to 8 sentences: what was at stake, the other way, what decided it>",
 "who_decided": "...", "still_open": "...",
 "quotes": ["<the words of the index your answer rests on, exactly>"],
 "could_not_find": [], "hard_to_follow": []}
```

Copy the two hashes given above as they stand. In your notes write a verse as chapter, colon, verse; write a span as `Rev.C.V-Rev.C.V`. Before you finish, check by script that each quote stands in the index.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "WBK", "deliverable_sha256": "...", "answer_decision_id": "...", "steps": 0, "could_not_find": ["..."], "hard_to_follow": ["..."], "e19_selfreport": "..."}`.
Say plainly what you did not check.
