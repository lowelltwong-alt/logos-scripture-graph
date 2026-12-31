# The whole-book judge's papers, issue 4 (built after the three part judges)

Made 2026-12-21 after the part judges of OW-53 had landed. It replaces `../whole_book_issue3/packets/BB2_*`, which hold the earlier rulings on parts 2, 4 and 5.

- `new_W2.json`, `new_W4.json`, `new_W5.json`: each new part judge's own division, its ruling and its comparison, whole (part 2 also its two part-3 files), made by `merge.py` from the judges' saved files.
- `packets/` was built by `../issue4/build_judge2_packets.py OUT --w2 new_W2.json --w4 new_W4.json --w5 new_W5.json`. `../whole_book_issue3/build_judge2_packets.py` gives the same BB2 files byte for byte. Only the nine sheets of parts 2, 4 and 5 differ from issue 3.
- About 245 thousand tokens by a cautious estimate (stage B 223, C 4, D 18); largest file 10,430 of the 10,500 cap.
- `briefs/`: the later-sitting messages; the brief stands as `../../BRIEF_BB2.md`.
- The judge makes no division of its own. Part 5's proposal to remove the break at 9:24/9:25 is in its papers; it goes to Lowell whatever this judge rules.
