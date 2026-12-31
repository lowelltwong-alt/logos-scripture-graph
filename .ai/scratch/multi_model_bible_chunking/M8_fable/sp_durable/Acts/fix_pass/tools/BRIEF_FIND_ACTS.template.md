<!-- made from Luke/review/BRIEF_FIND.template.md sha256 575e6b0d50999dfabfb2b45faa221a4446501e31e8296d8bd3b1a64e86a11f1c by Acts/fix_pass/tools/port_find.py: 'Luke' became 'Acts' 10 times, nothing else changed -->
# Acts find test: lane {{LANE}} (execution {{EXECUTION}})

LANE-MODEL: {{MODEL}}

The book of Acts was divided into {{N_ROWS}} reading passages. Some of those divisions were hard to decide. A record was kept so that anyone can later find out why a passage was divided as it
was. You are the newcomer who tests that: you know nothing about this work, and you get only the index to the record and one question. Work as a careful person would who wants a true answer.

## E-19: paths and folders

- Your OUT directory is `{{OUT}}`. It already exists. Write your deliverable to `{{OUT}}\find_test_{{LANE}}.json` and working files to `{{OUT}}\work\`. Write nowhere else. Never run git, never write a receipt.
- Every path you may read is in the table under INPUTS. Open each by that exact path. No directory listing, no glob, no search of folders. The index names other files of this project: do not
  open those, and do not use `--full`, which would open them for you. State in your final message that you ran none.
- SP is `{{SP}}`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: {{OUT}}

## THE QUESTION

**Of all the places where Acts was divided, which one were the people who divided it least sure of? What was the other way to do it, and why was it done as it was? Who decided, and what is still open?**

## How to look

`python -B SP\campaign\decision_index\show_decision.py --index {{INDEX}}` reads the index. Run it with `--help` first; that is not counted.
Checking the sha256 of the inputs, reading the continuation contract and running `--help` are not lookups and are not counted.
Write the tool's output to a file under `{{OUT}}\work\` and read it there: the console cuts long output off.
After that, count your steps. A step is one run of the lookup script; reading or searching the file that run saved is part of that run. Opening the README or the glossary isn't a step. Write each one down with the exact command and what it told you. There is no number you should aim for.
Do not look ahead and count less: your commands are compared with the record of this run.

Answer only from what the index shows. If it does not show something the question asks, write that it does not, under `could_not_find`. Do not fill a gap from your own knowledge of Acts. If what you
found contradicts itself or is hard to follow for someone new, say so under `hard_to_follow`: that is as useful as the answer.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

| path | sha256 |
|---|---|
{{PINS}}

What each is for:
{{USES}}

## YOUR DELIVERABLE: `{{OUT}}\find_test_{{LANE}}.json`

UTF-8, LF line ends, one JSON object:

```
{"schema": "m8_find_test.v1", "book": "Acts", "lane": "{{LANE}}", "reviewer_model": "{{MODEL}}", "index_sha256": "<of the index file>", "rows_sha256": "{{ROWS_SHA}}", "disputes_sha256": "{{DISPUTES_SHA}}",
 "steps": [{"n": 1, "command": "<exact>", "told_me": "..."}],
 "answer_decision_id": "M8-Acts-NNN", "span": "Acts.C.V-Acts.C.V",
 "answer": "<in your own words, 3 to 8 sentences: what was at stake, the other way, what decided it>",
 "who_decided": "...", "still_open": "...",
 "quotes": ["<the words of the index your answer rests on, exactly>"],
 "could_not_find": [], "hard_to_follow": []}
```

Copy the two hashes given above as they stand. In your notes write a verse as chapter, colon, verse; write a span as `Acts.C.V-Acts.C.V`. Before you finish, check by script that each quote stands in the index.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "{{LANE}}", "deliverable_sha256": "...", "answer_decision_id": "...", "steps": 0, "could_not_find": ["..."], "hard_to_follow": ["..."], "e19_selfreport": "..."}`.
Say plainly what you did not check.
