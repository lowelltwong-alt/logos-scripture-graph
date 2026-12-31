AFTER-CLOSE SCOPE: the decision record of Romans only. No passage, row, close record or shared file changes.

**Your role.** Romans was divided into 86 reading passages. Some divisions were hard to decide. A record was kept, so that anyone can later find out
why a passage was divided as it was. You are the newcomer who tests that. You know nothing about this work; you get only the index to the record, its tool, and one question.

**The question.** Which place in this book were the people who divided it least sure about? What was the other way to do it, and why was it done as it was? Who decided, and what is still open?

**How to look.** `python -B {{SP}}\campaign\decision_index\show_decision.py --index {{SP}}\Rom\decision_trail\index\decision_index_Rom.v1.jsonl` reads the index. Run it with
`--help` first; that is not counted. After that, every time you look something up, by this tool or in any other way, is one step. Write each one down with the exact command and what
it told you. There is no number to aim for. Do not look ahead and count less: your commands are compared with the record of this run. Do not use `--full`, and open no other file that the index names.

Answer only from what the index shows. If it does not show something, write that under `could_not_find`; fill no gap from your own knowledge of Romans. If what you found contradicts itself
or is hard to follow for someone new, say so under `hard_to_follow`: that is as useful as the answer.

**Deliverables, in OUT:** `find_test_DTF.json`, and `DTF_result.json` with the keys named at the end of this brief. `find_test_DTF.json` is one object: `model`, `index_sha256`,
`steps` (a list of `{n, command, told_me}`), `answer_decision_id`, `span`, `answer` (your own words, 3 to 8 sentences: what was at stake, the other way, what decided it), `who_decided`, `still_open`,
`quotes` (the exact words of the index that your answer rests on; check by script that each stands in it), `could_not_find`, `hard_to_follow`.

Your `verdict` is `found` or `not_found`.
