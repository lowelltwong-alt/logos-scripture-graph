# FIND TEST BRIEF: can a newcomer find out why the hardest place in Mark was divided as it was? (M8_fable)

LANE-MODEL: claude-sonnet-5-5

The Gospel of Mark was divided into 121 reading passages. Some of those divisions were hard to decide. A record was kept so that anyone can later find out why a passage was divided as it was. You are the newcomer who tests that: you know nothing about
this work, and you get only the index to the record and one question. Work as a careful person would who wants a true answer. Attempt `mark_find_F1_a1`, execution `mark_find_F1_a1#e1`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\find_F1

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\find_F1`. It already exists, with `work\` in it. Write your deliverable to `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\find_F1\find_test_F1.json`. Write nowhere else. Never run git, never write a receipt.
- Every path you may read is in the table under INPUTS. Open each by that exact path. No directory listing, no glob, no search of folders. The index names other files of this project: do not open those, and do not use `--full`, which would open them for you. State in your final message that you ran none.
- Never open any session or agent transcript, `.output` file or compaction summary path, even if your context names one.
- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. Run Python with `python -B`, with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1` set, and only as named here or from a script file under your `work\` folder, never as inline code.

## THE QUESTION

**Of all the places where Mark was divided, which one were the people who divided it least sure of? What was the other way to do it, and why was it done as it was? Who decided, and what is still open?**

## HOW TO LOOK

`python -B SP\campaign\decision_index\show_decision.py --index SP\Mark\decision_trail\index\decision_index_Mark.v1.jsonl` reads the index. Run it with `--help` first; that is not counted.
The `README.md` beside it says how the index is asked. It was written for the books that are finished, so it says that Mark is not in the index: Mark has an index of its own, the one named here. Reading the README is one step. After that, **every time you look something up, by this tool or in any other way, is one step.** Write each one down with
the exact command and what it told you. There is no number you should aim for. Do not look ahead and count less: your commands are compared with the record of this run.

Answer only from what the index shows. If it does not show something the question asks, write that under `could_not_find`. Do not fill a gap from your own knowledge of Mark. If what you found contradicts itself or is hard to follow for someone new, say so under
`hard_to_follow`: that is as useful as the answer.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| input | sha256 |
|---|---|
| `SP\Mark\decision_trail\index\decision_index_Mark.v1.jsonl` | `d66d789f9a40405a122e36f8451c60d705648ac134816b56622840ecf1e4864b` |
| `SP\campaign\decision_index\README.md` | `a2013091a4e7e066f42099556f174dc4a89489c7483e0a6668a373427c3366eb` |
| `SP\campaign\decision_index\show_decision.py` | `800e5d5c164411d5f5f9d89ffdf6227e3af594165a0fcdd63fbe7f39c932680c` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

How you may use each input:

- `SP\Mark\decision_trail\index\decision_index_Mark.v1.jsonl`: READ through the tool. The index entries of Mark, one JSON object per line.
- `SP\campaign\decision_index\README.md`: READ if you want to. How the index is asked, written for the other books.
- `SP\campaign\decision_index\show_decision.py`: RUN in place. Prints entries of the index.
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole. The continuation contract the efficiency block names.
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ lines 4165-4224 and 4872-4895 only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change.

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\find_F1\find_test_F1.json`

UTF-8, LF line ends, one JSON object:

```
{"schema": "m8_find_test.v1", "book": "Mark", "lane": "F1", "attempt_id": "mark_find_F1_a1", "reviewer_model": "claude-sonnet-5-5", "index_sha256": "d66d789f9a40405a122e36f8451c60d705648ac134816b56622840ecf1e4864b", "rows_sha256": "4464980a9ae3d984f9157cdb17241e9232332b8c7e9d2cc55a191b02056aa540", "disputes_sha256": "6983e29e7fe1009689cc750081b8edb7448b29eb89998e0c0c091b7f9e72f4de",
 "steps": [{"n": 1, "command": "<exact>", "told_me": "..."}],
 "answer_decision_id": "...", "span": "Mark.C.V-Mark.C.V",
 "answer": "<in your own words, 3 to 8 sentences: what was at stake, the other way, what decided it>",
 "who_decided": "...", "still_open": "...",
 "quotes": ["<the words of the index your answer rests on, exactly>"],
 "could_not_find": [], "hard_to_follow": []}
```

Copy the three digests as they stand. In your notes write a verse as chapter, colon, verse. Before you finish, check by a script file that each quote stands in the index.

## YOUR FINAL MESSAGE

JSON only: `{"attempt_id": "mark_find_F1_a1", "deliverable_sha256": "...", "answer_decision_id": "...", "steps": 0, "could_not_find": ["..."], "hard_to_follow": ["..."], "not_checked": ["..."], "e19_selfreport": "..."}`.
