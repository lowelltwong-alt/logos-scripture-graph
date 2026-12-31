# How the files of Revelation's decision record were built

Run from this folder. Each builder reads the project's files and writes only the files you name.

| builder | what it makes | inputs beside it |
|---|---|---|
| `gen_disputes_rev.py SP ROWS hard_final2.json stories.v3.json OUT PACKETS` | `Rev/disputes.json`: one entry for each hard decision, with every reviewer's position and every ruling, taken from the filed reviews and rulings | the list of hard passages; the stories, written by the coordinator |
| `mk_greek.py ROWS OUT` | `Rev/decision_trail/greek_disagreements.v1.json`: every place where the two parsings of the Greek differ in a way that could matter | the drafted reading of each place |
| `worker_register.py`, then `gen_worker_runs_rev.py REGISTER OUT MANIFEST` | `Rev/decision_trail/worker_runs.v1.jsonl`: every run, its model, its instructions, its message and its outputs | the receipts and the saved messages |
| `../shown_rev.py OUT` | `Rev/decision_trail/breaks_shown_first.v1.json`: which breaks stood in the papers before anyone divided | none |

`SP` is the folder `sp_durable`; `ROWS` is `Rev/rows_v1_final.jsonl`. The stories are the only part written by hand. Everything else is copied by script, and the source of each piece is named in the entry.
