# FIND TEST BRIEF: can a newcomer find out why the hardest place in Mark was divided as it was? (M8_fable)

LANE-MODEL: {{MODEL}}

The Gospel of Mark was divided into {{N_ROWS}} reading passages. Some of those divisions were hard to decide. A record was kept so that anyone can later find out why a passage was divided as it was. You are the newcomer who tests that: you know nothing about
this work, and you get only the index to the record and one question. Work as a careful person would who wants a true answer. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`.

{{EFFICIENCY}}
## E-19: paths and folders

- Your OUT directory is `{{OUT}}`. It already exists, with `work\` in it. Write your deliverable to `{{OUT}}\find_test_{{LANE}}.json`. Write nowhere else. Never run git, never write a receipt.
- Every path you may read is in the table under INPUTS. Open each by that exact path. No directory listing, no glob, no search of folders. The index names other files of this project: do not open those, and do not use `--full`, which would open them for you. State in your final message that you ran none.
- Never open any session or agent transcript, `.output` file or compaction summary path, even if your context names one.
- SP is `{{SP}}`. Run Python with `python -B`, with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONUTF8=1` set, and only as named here or from a script file under your `work\` folder, never as inline code.

## THE QUESTION

**Of all the places where Mark was divided, which one were the people who divided it least sure of? What was the other way to do it, and why was it done as it was? Who decided, and what is still open?**

## HOW TO LOOK

`python -B SP\campaign\decision_index\show_decision.py --index {{INDEX}}` reads the index. Run it with `--help` first; that is not counted. After that, **every time you look something up, by this tool or in any other way, is one step.** Write each one down with
the exact command and what it told you. There is no number you should aim for. Do not look ahead and count less: your commands are compared with the record of this run.

Answer only from what the index shows. If it does not show something the question asks, write that under `could_not_find`. Do not fill a gap from your own knowledge of Mark. If what you found contradicts itself or is hard to follow for someone new, say so under
`hard_to_follow`: that is as useful as the answer.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

{{PINS}}

## YOUR DELIVERABLE: `{{OUT}}\find_test_{{LANE}}.json`

UTF-8, LF line ends, one JSON object:

```
{"schema": "m8_find_test.v1", "book": "Mark", "lane": "{{LANE}}", "attempt_id": "{{ATTEMPT}}", "reviewer_model": "{{MODEL}}", "index_sha256": "{{INDEX_SHA}}", "rows_sha256": "{{ROWS_SHA}}", "disputes_sha256": "{{DISPUTES_SHA}}",
 "steps": [{"n": 1, "command": "<exact>", "told_me": "..."}],
 "answer_decision_id": "...", "span": "Mark.C.V-Mark.C.V",
 "answer": "<in your own words, 3 to 8 sentences: what was at stake, the other way, what decided it>",
 "who_decided": "...", "still_open": "...",
 "quotes": ["<the words of the index your answer rests on, exactly>"],
 "could_not_find": [], "hard_to_follow": []}
```

Copy the three digests as they stand. In your notes write a verse as chapter, colon, verse. Before you finish, check by a script file that each quote stands in the index.

## YOUR FINAL MESSAGE

JSON only: `{"attempt_id": "{{ATTEMPT}}", "deliverable_sha256": "...", "answer_decision_id": "...", "steps": 0, "could_not_find": ["..."], "hard_to_follow": ["..."], "not_checked": ["..."], "e19_selfreport": "..."}`.
