# Romans: corrections about 'blind' and about agreement, for item 4

**DRAFT. NOTHING IN IT HAS BEEN APPLIED. IT WAITS FOR LOWELL'S YES TO ITEM 4.** No second reader has read the new wordings. No boundary and no grade changes.

Made 2026-12-21 against `rows_v1_final.jsonl` e575a241384a and `disputes.json` d669e023e794.

## What I searched, and what I found

82 files of the closed record, every field of every record, for `blind`, `independent` and a list of phrases for agreeing or not objecting. I then read the matches. A sentence that uses none of these phrases could be missed.

- **The dispute record never calls the 18 reviewers blind.** It says already that they were given the passages. Its one 'blind' is the plan's second checker (ROM-CW-12).
- **'Blind' for the 18 reviewers** stands in the scholar record (in a quotation), the feed files, two method proposals and the closing evidence (ROM-CW-17 to 25).
- **No sentence counts the reviewers' agreement as proof of a break.** Two come close and are reworded (ROM-CW-14, 15). 43 more say only that a reviewer didn't object. They're true and stay; ROM-CW-12 and 13 say what such silence means. List: `sentences_left_as_they_are.v1.json`.

## 1. Old and new wording

### ROM-CW-12: The one real division, with its counts, in place of 'blind division'; and what a reviewer's silence means

- **Where:** `disputes.json`
- **Old:** A blind division of the whole book does exist. The plan's second checker made it before seeing the plan; it stands in c2_independent_reading.json, with 61 boundaries.
- **New:** A reviewer who raised nothing about a boundary had been shown it, so that silence is a check and not a second finding of the same boundary. One division of the whole book was made without our passages: the plan's second checker divided it before seeing the plan. It stands in c2_independent_reading.json, with 61 boundaries; 55 of our 85 are among them. It was not free of hints: its instructions showed 10 of our boundaries as edges of verse ranges, and the Byzantine edition's paragraph marks stood beside the text. Without those 10 it has 47 of 75. Of the 45 for which it had been shown nothing, it has 21.
- **How:** through gen_disputes_rom.py: add a new correction to record_corrections.v1.json. The earlier entry (DTR-09) stays, as history.
- **The old words also stand in:** `decision_trail/record_corrections.v1.json` (history, left as it is)

### ROM-CW-13: The same limit for readers of the dispute report

- **Where:** `deliverables/disputes/ROMANS_DISPUTES.v1.md`
- **Old:** All of these models come from one provider. When they agree, that is one voice and not several independent witnesses.
- **New:** All of these models come from one provider. When they agree, that is one voice and not several independent witnesses. The two reviewers were given the writer's passages and asked for objections. They did not divide the text themselves. Where an entry says that a reviewer raised nothing, the boundary passed a check; it was not found a second time.
- **How:** through render_disputes.py.
- **The old words also stand in:** `deliverables/disputes/render_disputes.py` (the generator, changed first)

### ROM-CW-14: 9:5/9:6 (which had been shown to every reader): 'agreed' reads as support for the break

- **Where:** `disputes.json`; `deliverables/disputes/disputes_data.v1.jsonl`; `deliverables/disputes/ROMANS_DISPUTES.v1.md`
- **Old:** Both reviewers looked at this place and agreed with that handling; neither objected to the boundary.
- **New:** Both reviewers were given this boundary and checked how the amen is handled; neither objected to either.
- **How:** through the authored text and both generators.

### ROM-CW-15: 11:1-11:4: 'neither reviewer objected' stands as a reason for not sending the question up

- **Where:** `disputes.json`
- **Old:** and neither reviewer objected. On the start,
- **New:** and neither reviewer, given the passage and asked for objections, raised one. On the start,
- **How:** as ROM-CW-12.
- **The old words also stand in:** `decision_trail/record_corrections.v1.json`, `decision_trail/index/decision_index_Rom.v1.jsonl` (history, left as it is; the index is built again)

### ROM-CW-16: Scholar record: the one division

- **Where:** `scholar_record/book_params.v1.json`; `scholar_record/ROM_SCHOLAR_RECORD.v1.md`
- **Old:** one whole blind division of the letter; it is named here and not quoted
- **New:** one division of the whole letter, made before its maker saw the plan, though its instructions and an edition's paragraph marks had shown it some of the boundaries; it is named here and not quoted
- **How:** change the parameter, then run gen_scholar_record.py.

### ROM-CW-17: Scholar record: what 'blind' means in the instructions it quotes. The quotation stays as it is

- **Where:** `scholar_record/ROM_SCHOLAR_RECORD.v1.md` (2 times); `scholar_record/gen_scholar_record.py`
- **Old:** How the two readings were told to differ is stated in the instructions given to them:
- **New:** Both readings were given the drafted passages and asked for objections; neither divided the text itself. Where the instructions say blind, they mean that neither reading saw the other. How the two readings were told to differ is stated in the instructions given to them:
- **How:** in gen_scholar_record.py, then run it.

### ROM-CW-18: Feed files: what 'blind lane' means there

- **Where:** `deliverables/README.md`
- **Old:** means that exactly one blind lane raised a defect on the unit.
- **New:** means that exactly one of the two review lanes raised a defect on the unit. Both were given the passages; where a field or note calls them blind, it means that neither saw the other's work.
- **How:** by hand: the file has no generator.

### ROM-CW-19: Feed files, the note on 86 records

- **Where:** `deliverables/Rom_atlas_dimensions.v1.jsonl` (86 times)
- **Old:** the blind lanes write findings (a defect or a concern), not a verdict per row; both lanes read every row of a part, so no finding means read and not questioned
- **New:** the review lanes write findings (a defect or a concern), not a verdict per row; both were given every row of a part, so no finding means read and not questioned, never found a second time
- **How:** in gen_atlas_rows.py, then run it.

### ROM-CW-20: Feed files, a second note on the same 86 records

- **Where:** `deliverables/Rom_atlas_dimensions.v1.jsonl` (86 times); `deliverables/gen_atlas_rows.py`
- **Old:** findings of either blind lane that the first part ruling did not dismiss
- **New:** findings of either review lane that the first part ruling did not dismiss
- **How:** in gen_atlas_rows.py, then run it.

### ROM-CW-21: Sidecar rule on 52 records

- **Where:** `deliverables/Rom_sidecar_derivation.v1.jsonl` (52 times); `deliverables/gen_sidecars.py`
- **Old:** where one blind lane alone raised a defect
- **New:** where one review lane alone raised a defect
- **How:** in gen_sidecars.py, then run it.

### ROM-CW-22: Three sidecar records: 8:26-27, 8:31-34, 9:19-24

- **Where:** `sidecar_src_rom.jsonl` (3 times); `fable_end_review/Rom_fable_end_packet.v1.json` (3 times); `decision_trail/index/decision_index_Rom.v1.jsonl` (3 times)
- **Old:** the two blind lanes
- **New:** the two review lanes
- **How:** in the sidecar source; the packet and the index are then built again.
- **The old words also stand in:** `deliverables/gen_sidecars.py` (the generator, changed first)

### ROM-CW-23: Method proposal: when recurring questions are gathered

- **Where:** `deliverables/method_change_proposals.Rom.adjudicated.jsonl`
- **Old:** When the blind lanes have landed
- **New:** When the two review lanes have landed
- **How:** through gen_proposals_adjudicated.py.

### ROM-CW-24: Method proposal: who had the word layer

- **Where:** `deliverables/method_change_proposals.Rom.adjudicated.jsonl`
- **Old:** given to one of two blind lenses
- **New:** given to one of the two reviewers
- **How:** through gen_proposals_adjudicated.py.

### ROM-CW-25: Closing evidence, item 25

- **Where:** `close/close_evidence.v1.json`; `close/gen_close_evidence_rom.py`
- **Old:** two blind lenses read every part before the BOSS ruled
- **New:** two reviewers, neither of whom saw the other's work, were given every part's passages and checked them before the BOSS ruled
- **How:** in gen_close_evidence_rom.py, then run it.

## 2. The one real division

The plan's second checker, before it saw the plan: 61 breaks.

| Our breaks | It drew |
|---|---|
| all 85 | 55 (65%) |
| the 75 not shown to it as the edge of a range | 47 (63%) |
| the 45 for which it had been shown nothing | 21 (47%) |

These counts go in through ROM-CW-12.

## 3. Breaks drawn only by those who had been shown them

For the end review, as proposed item ROM-FE-LATE-19 (`shown_only_breaks.v1.json`). Question: does the text by itself carry each of them? Being shown doesn't make a break wrong.

| Break | Passage it opens | Grade | Shown in | Printed there as |
|---|---|---|---|---|
| 1:25/1:26 | W1-006 | medium | the plan | 1:26-27 |
| 1:27/1:28 | W1-007 | medium | the plan | 1:26-27 |
| 2:11/2:12 | W1-009 | medium_low | the plan | 2:12-2:24 |
| 2:24/2:25 | W2-002 | medium | the plan | 2:12-2:24, 2:17-24 |
| 5:14/5:15 | W3-009 | medium_low | the plan | 5:13-14 |
| 5:17/5:18 | W3-010 | medium_low | the plan | 5:13-17, 5:12-5:17 |
| 6:10/6:11 | W3-013 | medium_low | the plan | 6:11-6:15 |
| 7:6/7:7 | W4-004 | medium | the checker's instructions | 7:7-25 |
| 7:25/8:1 | W4-007 | medium_low | the checker's instructions | 7:7-25 |
| 8:25/8:26 | W5-002 | medium_low | the plan | 8:26-30 |
| 8:27/8:28 | W5-003 | medium | the plan | 8:28-30 |
| 9:5/9:6 | W5-007 | high | the checker's instructions | 9:6-29 |
| 9:24/9:25 | W5-010 | medium_low | the plan | 9:25-29, 9:19-9:24, 9:22-24 |
| 9:29/9:30 | W6-001 | medium_low | the checker's instructions | 9:6-29 |
| 10:17/10:18 | W6-005 | medium | the plan | 10:18-21, 10:18-10:21 |
| 11:27/11:28 | W6-012 | medium | the plan | 11:25-27 |
| 12:21/13:1 | W7-007 | medium | the checker's instructions | 13:1-7 |
| 13:7/13:8 | W7-008 | medium_low | the checker's instructions | 13:1-7 |
| 14:4/14:5 | W8-002 | medium_low | the plan | 14:5-6 |
| 14:9/14:10 | W8-003 | medium_low | the plan | 14:10-12 |
| 14:23/14:24 | W8-006 | high | the checker's instructions | 14:24-26 |
| 14:26/15:1 | W8-007 | medium_low | the checker's instructions | 14:24-26 |
| 16:19/16:20 | W9-006 | medium | the plan | 16:20-24, 16:17-19 |

The 8 marked "the checker's instructions" are part seams of the plan, whose author had been shown them too. The other 15 were in the plan the writers worked from. 16:20 was cut by the judge of part 9 after a reviewer named it.

## Left as it is

- Process records: launch receipts, run lists, manifests, briefs and landed reports. There 'blind' is the name of the setup when it ran, and history isn't rewritten.
- Field names such as `contested_between_blind_lanes`, because other books use the same names. ROM-CW-18 explains them where a reader meets them.
- One method proposal says that two blind lanes checked the plan. Those are the two checkers of the plan, not the 18 reviewers.
- Quotations from the instructions inside the scholar record. ROM-CW-17 explains the word next to the first.

## If Lowell says yes

1. One fresh reader sees the new wordings, with the 11 in `CORRECTIONS_WAITING.md`.
2. The generators are changed first, then run; generated files aren't edited by hand.
3. The index is built again and the trail check run.
4. The 23 go into a new version of the end-review list.
5. Ask the coordinating session whether one bare-text reader for Romans should be part of it.
