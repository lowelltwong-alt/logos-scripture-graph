# The four judge runs after the close, issue 4

Made 2026-12-21, after Lowell's yes to item 4 (OW-53). It replaces the papers in `../` and in `../whole_book_issue3/`, which stay as they were.

**What is new against the earlier issues**

- Before a judge has saved its own division it is shown **no Greek capital** in either edition. The rules sheet says so in one line.
- The stretch of part 2 ends at 4:14 instead of 4:12, because 4:12/4:13 is one of our breaks. No file begins or ends at a break of ours.
- The brief says that an earlier division exists and that the judge gets it only after its own is saved. Before, it said only that the judge wasn't told of one.
- The files are pinned in a table, so that the launch check can test them.

**Order of a part judge's sittings:** A the bare text, `division.json`; B1 reads the passages, all findings and rules; B2 `ruling.json`; C the earlier ruling, `differences.json`. Part 2 then also takes five findings on part 3: D `part3.json`, E `part3_differences.json`. `check_packet_read.py` measures the stored run before every later sitting (86 of 86 test cases).

**The whole-book judge (BB2)** runs last. Its packet here still holds the old rulings on parts 2, 4 and 5; it is built again with the new ones first. It makes no division of its own.

Runs are recorded by `../../append_judge_row.py` from `judge_lanes.v1.json`.
