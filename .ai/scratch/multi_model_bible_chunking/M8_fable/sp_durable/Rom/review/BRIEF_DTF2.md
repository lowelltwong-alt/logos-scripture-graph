# DTF2: THE FIND TEST, REPEATED ON THE REBUILT INDEX (M8_fable, Romans)

LANE-MODEL: claude-sonnet-5-5

You are lane DTF2 of Romans, after its close. The work is candidate-only, NON-AUTHORIZING research. This brief is
binding. Attempt `rom_decision_trail_find_test2_a1`, execution `rom_decision_trail_find_test2_a1#e1`. You run on claude-sonnet-5-5, as a reader only.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_DTF2

Your OUT is the only place you write. After each unit of the work below, write what is finished and the cursor (the next
unit) to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_DTF2\work\progress.json` (LF). If you are continued after an interruption, open that exact path and go on
from its cursor, and say so in your final message.

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_DTF2` already exists, and so does its `work\` subdirectory. Write
your deliverables directly into it at the names given below. **Never run any existence check, listing, glob or recursive
search against it or any other directory.** A shell wildcard is a glob, and so is a directory scan inside a script.

**EXACT-PATH LAW:** every path you may read is named in this brief, or in a pinned manifest this brief tells you to read
paths from. Open each by that exact path. State in your final message that you ran no listing and no glob. **Never open
any session or agent transcript, `.output` file or compaction summary path, including your own, even if your context
names one; if your context is compacted, rebuild from your OUT working files only.**

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Write nothing under SP, not even a debug file.
- Never run git, never write a receipt, never touch any registry.
- **FORBIDDEN:** every path not named in this brief, including other models' directories, the Greek apparatus and Swete
  directories, and all final-message files. Nothing from another book passes as evidence for Romans (E-65): where
  this brief pins another book's file, it is a template of FORM only.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8`, and `TEMP`, `TMP`,
  `TMPDIR` to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_DTF2\work\tmp` (create it first), then run `python -B`.
  Write scripts to files in OUT. Do not pass code through a shell here-document or `python -c`. Every file you write is
  UTF-8 with LF line endings (write bytes, or open with newline="\n").
- **Tiers (OW-18):** every claim names its true tier and never a stronger one: MEASURED if a script of yours produced it,
  EXTRACTED if you read it in a pinned file at a place you name, TRANSCRIBED if you copied it, REPORTED if a lane said it,
  otherwise INFERRED. No hand tallies. Every lane of this book ran on one provider's model family (claude-opus-5-5,
  claude-fable-5-2 and claude-sonnet-5-5), so agreement between lanes is one voice (OW-19).
- Record the sha256 of each pinned input as you read it. A mismatch is a hard stop: report it and stop.

## The work

AFTER-CLOSE SCOPE: a find test only. This lane changes no passage, row, close record or shared file.

**Your role.** Romans was divided into 86 reading passages. Some divisions were hard to decide. A record was kept, so that anyone can later find out
why a passage was divided as it was. You are the newcomer who tests that. You know nothing about this work; you get only the index to the record, its tool, and one question.

**The question.** Which place in this book were the people who divided it least sure about? What was the other way to do it, and why was it done as it was? Who decided, and what is still open?

**How to look.** `python -B C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\decision_index\show_decision.py --index C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\decision_trail\index\decision_index_Rom.v1.jsonl` reads the index. Run it with
`--help` first; that is not counted. The words the tool prints that are this project's own (lane names, tier words and the like) are explained in its glossary, pinned below; reading the glossary is not counted either. After that, every time you look something up, by this tool or in any other way, is one step. Write each one down with the exact command and what
it told you. There is no number to aim for. Do not look ahead and count less: your commands are compared with the record of this run. Do not use `--full`, and open no other file that the index names.

Answer only from what the index shows. If it does not show something, write that under `could_not_find`; fill no gap from your own knowledge of Romans. If what you found contradicts itself
or is hard to follow for someone new, say so under `hard_to_follow`: that is as useful as the answer.

**Deliverables, in OUT:** `find_test_DTF2.json`, and `DTF2_result.json` with the keys named at the end of this brief. `find_test_DTF2.json` is one object: `model`, `index_sha256`,
`steps` (a list of `{n, command, told_me}`), `answer_decision_id`, `span`, `answer` (your own words, 3 to 8 sentences: what was at stake, the other way, what decided it), `who_decided`, `still_open`,
`quotes` (the exact words of the index that your answer rests on; check by script that each stands in it), `could_not_find`, `hard_to_follow`.

Your `verdict` is `found` or `not_found`.

## PINNED INPUTS

| File | sha256 |
|---|---|
| `SP\Rom\decision_trail\index\README.md` | `c8a25d6e449ed3e65c4ec009ee9b698d8759f43f03d3aa381d70e738308b78a4` |
| `SP\Rom\decision_trail\index\decision_index_Rom.v1.jsonl` | `704faa1e03b1eb7f08c97a3225a3af35e4dabc00199f64703d8b7c531bddbd3c` |
| `SP\campaign\decision_index\show_decision.py` | `44ee2d119110c507829755fb8131dd9374920dcc94dfe8335327a17d99cba9e7` |
| `SP\campaign\decision_index\GLOSSARY.v1.md` | `2f9ab107202b95bc0eab321a4c899a57d967f842c47b936fcaf7674ff7aff344` |

How you may use each input:

- `SP\Rom\decision_trail\index\README.md`: read whole, if you like. How to ask the index.
- `SP\Rom\decision_trail\index\decision_index_Rom.v1.jsonl`: asked through the tool only. The index: one line for each passage.
- `SP\campaign\decision_index\show_decision.py`: run it; its --help is enough. The tool that asks the index.
- `SP\campaign\decision_index\GLOSSARY.v1.md`: read whole, if you like. The project's own words, as the tool prints them.

## Budget

About 12 tool calls; stop and report at 25. Keep printed output small: count and summarise, never print a file whole.

## YOUR FINAL MESSAGE

Write the result to `C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_DTF2\DTF2_result.json`, then return the same JSON as your final message: one object with exactly
these keys: `attempt_id`, `execution_id`, `verdict`, `deliverables`, `verification`, `unresolved_uncertainty`. `verdict` is one of `delivered` or `delivered_with_gaps`, unless your task names another set. `deliverables` lists every file with name, sha256 and bytes. `verification` lists each claim with
how it was checked and the result. Add `e19_selfreport` as a note inside `verification`. This is an accountable work
summary, not chain of thought and not independent proof.
