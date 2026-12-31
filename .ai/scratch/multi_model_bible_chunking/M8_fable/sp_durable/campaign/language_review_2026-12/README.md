# Language review of December 2026: what changed in 32 published books

In December 2026 the passages were reviewed against the Hebrew, Aramaic and Greek text. Where the review found that a passage began or ended in the wrong place, or that a reason was wrong about the original text, a change was proposed. The owner approved the changes on 2026-12-30. This folder records them. Approved changes to Matthew and Romans are not in it. Romans follows with its own pull request, Matthew with a later repair. Everything here stays a candidate: nothing in it is ratified, canonical or authoritative.

## The counts

353 passages were retired and 246 new ones took their place: 109 by joining, 125 by moving a break and 12 by splitting. 141 other texts were changed, in 104 passages that kept their verses. The 32 books had 4,740 passages and now have 4,633. They still cover every verse once, in order.

| Book | Passages before | Passages now | Retired | New | Other rows with changed text |
|---|---|---|---|---|---|
| Genesis | 117 | 118 | 9 | 10 | 2 |
| Leviticus | 185 | 184 | 2 | 1 | 1 |
| Numbers | 256 | 249 | 17 | 10 | 7 |
| Deuteronomy | 246 | 239 | 14 | 7 | 4 |
| Joshua | 157 | 151 | 11 | 5 | 4 |
| Judges | 173 | 166 | 22 | 15 | 8 |
| 1 Samuel | 185 | 178 | 31 | 24 | 7 |
| 2 Samuel | 147 | 145 | 4 | 2 | 2 |
| 1 Kings | 105 | 106 | 1 | 2 | 1 |
| 2 Kings | 97 | 97 | 2 | 2 | 0 |
| 1 Chronicles | 146 | 145 | 6 | 5 | 3 |
| 2 Chronicles | 170 | 162 | 20 | 12 | 11 |
| Ezra | 60 | 55 | 9 | 4 | 2 |
| Nehemiah | 88 | 85 | 6 | 3 | 9 |
| Esther | 43 | 40 | 8 | 5 | 3 |
| Job | 193 | 186 | 17 | 10 | 5 |
| Psalms | 492 | 491 | 43 | 42 | 5 |
| Proverbs | 556 | 549 | 13 | 6 | 3 |
| Ecclesiastes | 86 | 78 | 21 | 13 | 8 |
| Song of Songs | 38 | 37 | 2 | 1 | 0 |
| Isaiah | 223 | 217 | 18 | 12 | 2 |
| Jeremiah | 275 | 266 | 31 | 22 | 5 |
| Lamentations | 26 | 25 | 6 | 5 | 1 |
| Ezekiel | 138 | 138 | 2 | 2 | 1 |
| Daniel | 75 | 74 | 4 | 3 | 1 |
| Hosea | 41 | 40 | 2 | 1 | 1 |
| Joel | 14 | 14 | 2 | 2 | 1 |
| Mark | 121 | 120 | 2 | 1 | 0 |
| John | 153 | 146 | 22 | 15 | 3 |
| 1 Corinthians | 70 | 69 | 2 | 1 | 0 |
| 2 Corinthians | 46 | 45 | 2 | 1 | 1 |
| James | 18 | 18 | 2 | 2 | 3 |
| **All 32** | **4,740** | **4,633** | **353** | **246** | **104** |

13 approved changes were not made, because the wanted break falls inside a verse and passages here end with whole verses. They are only recorded as wanted (Deuteronomy, 1 Samuel, 1 Chronicles, Ezra, Nehemiah, Psalms, Isaiah, Ezekiel, Mark, John (2), 1 Corinthians, 2 Corinthians), in `wanted_inside_a_verse.json`.

2,761 more rows changed only in their running number in the book (and the checksum that depends on it), because passages before them were joined or split.

## Why

`<Book>/disputes_added.json` gives, for each change of a break, what stood, what stands now, the positions taken, the strongest case for the old break, the ruling with its reason, and what would change it. `<Book>/text_changes.json` gives old text, new text and the reason for every other change. It also lists the labels that were rewritten for new passages.

## Who wrote and who read

Two models (Claude Opus and Claude Sonnet) each divided a book from the original language, without seeing the passages that stand here. A third (Claude Fable) compared their breaks with the published ones and proposed changes. Opus and Sonnet then each answered the question on every place where a change was proposed. They were not told what Fable had answered. Ezra, James and 1 Samuel differ in parts from this. `<Book>/later_reviews.json` has it book by book.

After the owner's approval Claude Opus wrote the new rows, and Claude Sonnet read every one of them. `wrote_and_read.json` says which model did what for each book. **No person has read the rows.**

## What is weak

- No person has read these rows. A model (Claude Opus) wrote them and a second model (Claude Sonnet) read them. Both come from the same maker, so they may share the same mistakes.
- Of the 246 new passages, 18 have high confidence, 141 medium, 77 medium-low and 10 low. The 87 on the last two levels are close calls; they are listed in `rows_to_read_first.json`.
- 57 of the 180 decision entries still have something open. Each says what.
- 6 new passages in 2 Corinthians, James, Mark and Psalms still carry the name of the model that wrote the row they came from, because part of that row was kept.
- None of the 246 new passages has a review packet of the older kind. 15 of the books had such packets; there, 107 new passages have none, 61 kept passages have a packet for their earlier wording, and 60 packets did not fit their row before this repair and 1 belonged to no row. 12 more that did not fit belong to passages now retired. The older packet check therefore does not pass for 15 books: Genesis, Leviticus, Numbers, Deuteronomy, Joshua, Judges, 1 Samuel, 2 Samuel, 1 Kings, 2 Kings, 1 Chronicles, 2 Chronicles, Ezra, Nehemiah and Esther. 7 of them did not pass before either: Numbers, Deuteronomy, Joshua, Judges, Ezra, Nehemiah and Esther. Run with `--require-final-artifacts`, the same check also reports for all 15 books that their closing check (`post_resolution_check_v2.json`) speaks of the earlier packets and does not list every present row. None of the 15 had those two reports before this repair. No packet was written to make it pass, and no closing check, because nobody has made those reviews. `<Book>/later_reviews.json` says who did read the new passages.

## The files

- `<Book>/crosswalk.json`: old id and verses, new id and verses. A retired id is never used again. Files that describe an earlier date still name the old ids; this list carries them over.
- `<Book>/disputes_added.json`, `text_changes.json`, `earlier_texts.json`: the decisions, the changed texts, and the texts of the retired rows field by field.
- `rows_to_read_first.json`: the new passages of low and medium-low confidence.
- `<Book>/later_reviews.json`: who read the new passages, what each reader saw, and what is missing for a review packet. It is not a review packet.
- `<Book>/retired_review_packets.jsonl`, `retired_relation_notes.jsonl`: the older reviews of retired passages, whole, with the ids that came after them.
- `<Book>/review_file_changes.json`: every packet whose fingerprint was brought up to date, and every packet that does not fit its row.
- `checksum_corrections.json`: 109 kept rows (Nehemiah 74, Esther 35) whose stored checksum on main did not fit the row. They now hold the right one. In 29 of them nothing else changed.
- `wanted_inside_a_verse.json`: approved changes that were not made, because the break falls inside a verse.
- `retired_ids_still_named.json`: where an old id is still named, and why.
- `wrong_statements_known.json`: 22 statements in 10 books that a check against the source texts found to be wrong (Leviticus, Numbers, Judges, Job, Proverbs, Isaiah, Jeremiah, Ezekiel, 2 Chronicles, James). No break rests on one. Each is listed with a correction in `wrong_statements_known.json`; none was changed here.
- `older_faults_left.json`: faults the shared files had before. They were left as they are.
- `MANIFEST.json`: digests of the files in this folder.

## Reading the records

- Paths that begin with `S/` or `N/`, and file names that begin with `language_review_2026-12-29/`, are the project's local working files. They are not published.
- "Passage 10" in the title of an approved change uses the numbering of the page the owner was shown, before the changes. Go by the verse references instead.
- A verse reference such as `oshb:1Chr.6.34 (MT)` uses the Hebrew numbering, which differs from the English in places.

## Shared files

The whole-Bible map and the three registers of low-confidence rows were changed only in the lines of retired, new and changed passages. These books have no lines there, before or after: Hosea, Joel, Amos, Obadiah, Jonah, Micah, Nahum, Habakkuk, Zephaniah, Haggai, Zechariah, Malachi, Mark, Luke, Romans, 2 Corinthians, Galatians, Ephesians, Philippians, Colossians, 1 Thessalonians, 2 Thessalonians, 1 Timothy, 2 Timothy, Titus, Philemon, Hebrews, James, 1 Peter, 2 Peter, 1 John, 2 John, 3 John, Jude. That gap is older than this repair. It leaves 6 of the new low-confidence passages out of the registers; `rows_to_read_first.json` has them all.

The map still had M8-Josh-103 (Josh.16.9-Josh.16.9), a line left from an earlier version of Joshua that no row of the book stood behind. The new passage M8-Josh-166 now holds its verses, so the line was taken out. The map's Proverbs still has other leftover lines from an earlier version. Its lines are numbered by their place in the map, as before, so 546 of them have another number than the row has in the book.

## Review packets

15 of these books have older review packets. A packet names the row it judged by a fingerprint.

| Book | Packets before | Moved to the record | Fingerprint brought up to date | Untouched, still fit | Wording changed since | Did not fit before | For no row before | Packets now | New passages with none |
|---|---|---|---|---|---|---|---|---|---|
| Genesis | 117 | 9 | 4 | 102 | 2 | 0 | 0 | 108 | 10 |
| Leviticus | 185 | 2 | 55 | 127 | 1 | 0 | 0 | 183 | 1 |
| Numbers | 256 | 17 | 209 | 22 | 7 | 1 | 0 | 239 | 10 |
| Deuteronomy | 246 | 14 | 203 | 19 | 4 | 6 | 0 | 232 | 7 |
| Joshua | 158 | 11 | 88 | 13 | 2 | 43 | 1 | 147 | 5 |
| Judges | 173 | 22 | 85 | 57 | 8 | 1 | 0 | 151 | 15 |
| 1 Samuel | 185 | 31 | 124 | 23 | 7 | 0 | 0 | 154 | 24 |
| 2 Samuel | 147 | 4 | 119 | 22 | 2 | 0 | 0 | 143 | 2 |
| 1 Kings | 105 | 1 | 13 | 90 | 1 | 0 | 0 | 104 | 2 |
| 2 Kings | 97 | 2 | 0 | 95 | 0 | 0 | 0 | 95 | 2 |
| 1 Chronicles | 146 | 6 | 8 | 129 | 3 | 0 | 0 | 140 | 5 |
| 2 Chronicles | 170 | 20 | 125 | 14 | 11 | 0 | 0 | 150 | 12 |
| Ezra | 60 | 9 | 46 | 2 | 2 | 1 | 0 | 51 | 4 |
| Nehemiah | 88 | 6 | 66 | 0 | 8 | 8 | 0 | 82 | 3 |
| Esther | 43 | 8 | 32 | 0 | 3 | 0 | 0 | 35 | 5 |

- **Moved to the record:** the packet of a retired passage. It stands whole in this folder.
- **Fingerprint brought up to date:** nothing the packet judged has changed. In 1079 rows only the running number of the passage changed, in 69 the number and a stored checksum that was wrong on main, and in 29 only such a checksum. The packet got the new fingerprint and a note that says which of these it was, with the old fingerprint. That is no new review.
- **Wording changed since:** the packet judged the earlier wording. It was left alone, so the check reports it.
- **Did not fit before:** the packet did not fit its row on main either. It was left alone.
- **For no row before:** the packet names an id that has no row on main; in Joshua it is 16:9, which now stands inside 16:5-10. It was left alone.
- 32 notes on how passages relate were moved to the record because they name a retired passage.

The older receipts were not changed. They name the digest that the packet files had on their day. `receipts/language_review_repair_2026-12-30.json` gives the old and new count and digest of every book. The campaign page `docs/bible-chunking-campaign/README.md` still shows the counts from before.
