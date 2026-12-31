# The second judging of Romans parts 2, 4 and 5, and of the whole book: prepared, not launched

Prepared 2026-12-21 at the coordinating session's request. **No model has been run and no closed file is changed.** A launch waits for Lowell's own yes, filed and entered in the launch check.

## Why

The one judge of parts 2, 4 and 5 was shown 42% to 60% of their passages, and the whole-book judge 9% to 32% of the part rulings (`../coverage/README.md`). A judgment made on a partial reading is given again (R48).

## The four runs

| run | rules on | first sitting | ruling sitting | last sitting |
|---|---|---|---|---|
| J2_W2 | part 2 (8 passages); when that is finished, five findings on part 3 that no judge saw whole | text of a wider stretch, general rules | 11 files | earlier ruling |
| J2_W4 | part 4 (9 passages) | same | 11 files | earlier ruling |
| J2_W5 | part 5 (10 passages) | same | 11 files | earlier ruling |
| BB2 | the parts against each other | none | 24 files, every part ruling whole | earlier whole-book ruling |

A part judge gets about 121 to 126 thousand tokens of material by a cautious estimate, the whole-book judge about 212 thousand (two earlier runs came to 0.7 of the estimate). Earlier judges of this book ran out of room at about 343 to 356 thousand, counting their own writing and about 60 thousand of fixed text at the start. No part had to be split.

## How a run goes

1. **It divides the text itself first.** It gets the bare text in two Greek editions and English, over a stretch wider than the part, so that even the part's own edges are not given away. The rules sheet and the brief name no verse, no dispute and no finding; a script checks that. It saves `division.json`.
2. **The passages, reviews and rules arrive in a separate message.** It reads first and rules only after the gate has measured that every line was shown. It saves `ruling.json`.
3. **Only then does it get the earlier ruling**, and it explains every difference in `differences.json`.

Only J2_W2 goes on: in two further sittings it gets the five findings on part 3 with their passages whole, saves `part3.json`, and only then sees what was ruled on them earlier (`part3_differences.json`).

`check_packet_read.py` is the gate before each step. It reads the stored record of the run and refuses when a file was not shown whole, when a later file was shown early, when the saved result of the step before is missing, or when the run's memory was shortened in between. `--selftest` covers 80 cases, right and wrong ones, on the real packets.

## What a judge can still infer

- The second sitting holds the rulings on general questions that bind all nine parts. They came from another judge, who read everything it was given, and some name places in these parts.
- The final passages carry the changes that the earlier judge ordered. The present wording shows its result, though not its reasons.
- Names of models are replaced by a general word. Reviewers are "reviewer 1" and "reviewer 2".
- These judges come from the same maker as all the others. Their agreement is not independent evidence.

## New since the first report

The doubts that **reviewer 1** wrote down were not shown whole to the judge of parts 6 to 9 either, not only those of reviewer 2: 0 of 38 for both together. The second judge of part 9 saw 6 of its 10. `unseen_doubts.v1.json` has every one with its measured share. Eleven of the 38 touch a boundary or the grade beside one. The two that ask for another division are **11:21/11:22** (should 11:16-24 be one passage?) and **12:16/12:17** (should the two passages be one?). All 38 stand in the whole-book packet, the eleven first.

## Files

- `packets/`: all packet files, with `MANIFEST.v1.jsonl` (name, step, size, sha256)
- `briefs/`: the first-sitting briefs and the messages for the later sittings. `BRIEF_BB2.draft.md` is a draft: its packet still holds the earlier rulings on parts 2, 4 and 5, and is built again with the new ones.
- `templates/`, `build_judge2_packets.py`, `build_judge2_briefs.py`: how they were made
- `check_packet_read.py`: the gate
- `who_saw_what.md`, `who_saw_what.v1.jsonl`, `build_who_saw_what.py`: proposed wording for the decision record, passage by passage. Not installed.
- `unseen_doubts.py`, `unseen_doubts.v1.json`

## Before a launch

Lowell's words filed; an entry in the launch check for these four runs, which does not exist yet; the launch message built with that authority; usage read; the prelaunch gate last. A boundary that a judge wants to move goes to the coordinating session and then to Lowell before any passage changes.
