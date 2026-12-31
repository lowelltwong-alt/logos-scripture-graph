# The whole-book judge's packet, issue 3: prepared, not launched

Made 2026-12-21 at the coordinating session's request. **No model has been run and no closed file is changed.** The launch waits for Lowell's own yes.

- **This folder replaces only the whole-book part (BB2) of `../`.** The files there stay as they were, so its `BRIEF_BB2.draft.md`, `message_BB2_*` and `packets/BB2_*` are the older issue: don't use them. The material for parts 2, 4 and 5 is unchanged and is used from `../`.
- **What is new:** one sheet, `packets/BB2_C_word_table_01.md`. It gives every place in 11:16-11:24 where root, branch, olive and graft words stand, counted in both Greek editions, and the two passages there. A note beside W6-010 says that its own list is incomplete. The sheet doesn't say what the places speak for.

## Order of the sittings

| Sitting | Shown | Saved |
|---|---|---|
| 1 | stage B, 24 files: the passages at the joins, all part rulings, the doubts | nothing; it reads only |
| 2 | nothing new | `ruling.json` |
| 3 | stage C: the word table | `word_table.json` |
| 4 | stage D: the earlier whole-book ruling | `differences.json` |

`check_packet_read.py` refuses the word table if it was shown before `ruling.json` was saved, and the earlier ruling before `word_table.json`. Its self-test passes 11 cases here, and 86 on all four packets together.

**A limit to know:** this judge makes no division of its own; it rules on what the parts did. Its first packet already asks whether 11:16-24 should be one passage (a reviewer's doubt, L1-W6-U4) and holds W6-010 with the incomplete list and no note. So its first ruling on that place may rest on the incomplete list. The second one, with the whole table, is the one that counts.

**Size:** about 216 thousand tokens by a cautious estimate, 4 thousand more than before. It still fits.

**Still a draft:** stage B holds the earlier rulings on parts 2, 4 and 5. It is built again with the new ones (`build_judge2_packets.py OUT --w2 F --w4 F --w5 F`) before any launch.
