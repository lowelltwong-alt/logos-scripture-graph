# Cover note for the Revelation end-review packet

Written by the orchestrator (claude-opus-5-6), 2026-12-22, and brought up to date 2026-12-23 after the third boss ruling and 2026-12-29 after the close. Read this before `Rev_fable_end_packet.v1.json`. It names the
questions that joined the packet after the close, and what the two last checking lanes said they did not do.

## 1. Ten questions that joined the packet after the close

The end review has 308 questions from Revelation, and since 2026-12-29 this packet holds all of them. At the close it held 298. The
other ten stood in two files beside the main list, five in `routed_items.addendum_1.jsonl` and five in `routed_items.addendum_2.jsonl`. They are now
the last ten lines of `routed_items.v1.jsonl`, word for word. Do not count the two files a second time. The ten are:

| Id | Verses | Where it came from |
| --- | --- | --- |
| REV-FE-R6C-01 | 1:12-16 | the last reader of the decision record (R6c) |
| REV-FE-R6C-02 | 1:12-16 | the same reader |
| REV-FE-R6C-05 | 13:11-18 | the same reader |
| REV-FE-R6C-06 | 13:11-18 | the same reader |
| REV-FE-ORCH-18 | 6:9-11, 6:12-17, 8:1, 8:2-5, 11:15-19, 21:5-8 | the orchestrator |
| REV-FE-BOSS-15 | none (method record) | the third boss ruling (`merged_close/boss_mb3_e1/ruling.json`), NEW-1 |
| REV-FE-BOSS-16 | 2:1-7, 2:24-29, 3:1-6, 3:14-22, 13:11-18 | the same ruling, NEW-2 |
| REV-FE-BOSS-17 | whole book (scholar record) | the same ruling, NEW-3 |
| REV-FE-BOSS-18 | none (method record) | the same ruling, NEW-4 |
| REV-FE-BOSS-19 | 2:1-7, 2:12-17, 6:3-4, 6:9-11, 16:12-16, 20:4-6, 21:9-14 | the same ruling, NEW-5 |

They stood beside the main list until the close because the list of map entries that both last lanes graded
(`deliverables/atlas_candidate_feed_rows.jsonl`) prints how many questions each passage has open, and a longer list would have changed those
graded bytes. That file was not built again: its counts are those of the 298, so a passage in the table above has more questions open than
the map entry says. The records of the close (the completion receipt, the close parameters, the decision index, the scholar record) also
name the list and the packet as they stood at the close. Both are kept here: `routed_items.v1.jsonl.pre_53ece9587047` and
`Rev_fable_end_packet.v1.json.pre_7e3735d4d174`. `after_close_join_rev.py --prove` shows that nothing was lost, repeated, changed or added.

The fourth residual of the merged lanes of attempt a4, on row W6-007, was at first kept outside every list by the coordinator's ruling R193. It now
has a question of its own, REV-FE-BOSS-16.

## 2. Which models checked the close

- Lane A ran on claude-fable-5-2.
- Lane B's full grading (attempt a4) ran on claude-opus-5-5. Its re-check of item 21 alone (attempt a5, second execution) ran on
  claude-opus-5-6. The first execution of a5 stopped at once because its brief named 5-5; it graded nothing and stays on record.
- Lane A's files say that lane B ran on claude-opus-5-5. That was what lane A's brief told it, and it is out of date.
- Fable bosses ruled on the pairs a1, a3 and a5. The third ruling accepts the pair a5 as it is, on claude-fable-5-2. The lanes of a5 agree
  on both verdicts and on items 20 to 23. They differ in how they class some named questions, in which low residuals they list, and in
  whether they call item 1 met before its close evidence is pinned. Where they differ, the third ruling gives its own answer; read that one.

## 3. What rests on older readings

In attempt a5 both lanes re-graded item 21 only, as ordered. For everything else their grades rest on what they read at a4. Neither
lane re-read these files, which changed after a4: `disputes.json`, the decision index, `_close_book.py`, the close parameters, this
packet, and the error ledger. What changed in each, measured, is in `../close/mb3_evidence/mb3_conditions.v1.json`. The decision index, the
close parameters and this packet were built again once more when the pair landed on 2026-12-23.

Seven passages that late corrections touched were read whole by neither lane at a4 or a5. They are the subject of REV-FE-BOSS-19: please read them whole.

Some sentences in lane A's files were copied from a4 and are out of date: the last sentence of NQ-6; the third reservation of item 23
(method record v11 was not generated again, so its condition never arose); and `j4_routed_items`, which still calls the method
record's count stale.

## 4. The method record, v11

- Line 16 says 284 questions are carried open. The list held 298 at the close and holds 308 now. Both lanes graded this low, and
  REV-FE-BOSS-15 asks about it.
- All seven changes in v11 are untried. That they would have helped is an inference.
- Change Rev-P07 cannot be run until its measure is defined.
- v11 does not say whether Revelation ran the five controls that v10 called untried (REV-FE-BOSS-18; reported by lane B alone).
- v11 was written while the list held 284. Boss ruling DF-5 (`merged_close/boss_mb2_e1/ruling.json`) then added 14 questions. It orders
  every record that counts the list rebuilt and names the records; v11 is not among them. The coordinator installed the generator pinned
  to the old list, so v11 stands as written (`ORCHESTRATOR_RULINGS.md`, R190). R190 is in neither lane's brief. Please say whether v11 should
  be written again from the list in force.
