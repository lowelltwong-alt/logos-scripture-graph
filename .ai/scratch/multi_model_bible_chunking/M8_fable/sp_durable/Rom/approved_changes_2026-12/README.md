# Romans: four approved changes after the close

Romans was closed with 84 passages. A later review against the Greek text proposed changes, and the owner approved four of them on 2026-12-30. They leave 83 passages. This folder records them. Everything here stays a candidate: nothing in it is ratified, canonical or authoritative.

**The live file `book_chunks/Rom/chunks.jsonl` holds the 83 passages. The closing receipt `receipts/Rom_completion.json` speaks of the 84, not of these.** The 84-row file is kept unchanged as `sp_durable/Rom/closed_84/chunks.jsonl`. The 83 rows did not go through the closing checks again. `receipts/Rom_approved_changes_2026-12-31.json` says so and gives both digests.

| Before | Now | Retired ids | New ids | Confidence |
|---|---|---|---|---|
| 6:5-10 and 6:11-14 | 6:5-11 and 6:12-14 | M8-Rom-029, M8-Rom-030 | M8-Rom-087, M8-Rom-088 | medium-low |
| 8:9-13 and 8:14-17 | 8:9-11 and 8:12-17 | M8-Rom-038, M8-Rom-039 | M8-Rom-089, M8-Rom-090 | medium-low |
| 11:1-4 and 11:5-10 | 11:1-6 and 11:7-10 | M8-Rom-054, M8-Rom-055 | M8-Rom-091, M8-Rom-092 | low |
| 16:17-19 and 16:20 | 16:17-20 | M8-Rom-082, M8-Rom-083 | M8-Rom-093 | medium |

The other 76 passages kept their verses, ids and texts. From 16:21 on the running number is one lower, because two passages were joined.

## Why

`disputes_added.json` gives for each change what stood, what stands now, the positions taken, the strongest case for the old break, the ruling with its reason, and what would change it. `text_changes.json` gives old text, new text and the reason for every other changed text. `earlier_texts.json` keeps the texts of the retired passages.

## Who wrote and who read

`claude-opus-5-6` wrote the 7 new passages and `claude-sonnet-5-6` read them. **No person has read these rows.** They remain candidates.

## What is weak

- Writer and reader come from the same maker, so they may share the same mistakes.
- 6 of the 7 new passages have low or medium-low confidence. They are close calls; `rows_to_read_first.json` lists them.
- None of the 4 decision entries has an open point, but each names what could change it.
- 4 statements in 3 passages are known to be wrong. M8-Rom-034 (7:7-12) says twice that one Greek text lacks words at 7:9 and 7:10. Both have the words; only the verse division differs, and no break rests on it. M8-Rom-084 (16:21-24) and M8-Rom-093 (16:17-20) say that the speaker changes at 16:21. Paul still speaks there. Both name this among the reasons for the break after 16:20, which stands on the others. `wrong_statements_known.json` gives each correction. The passages were not changed here; that follows in a later repair.
- Two different versions of Romans have used the ids M8-Rom-001 to M8-Rom-066. In records written about the earlier, shorter version (66 passages, now in `sp_durable/Rom/lean_superseded/`) the same number means another passage. `crosswalk.json` covers only the step from 84 to 83.
- Older records of the 84-passage version still name the retired ids. `retired_ids_still_named.json` lists them.

## Files

- `crosswalk.json`: old id and verses, new id and verses
- `disputes_added.json`, `text_changes.json`, `earlier_texts.json`: the decisions and the texts
- `wrong_statements_known.json`: wrong statements that still stand, with corrections
- `rows_to_read_first.json`, `wrote_and_read.json`, `retired_ids_still_named.json`
- `MANIFEST.json`: digests of the files in this folder
