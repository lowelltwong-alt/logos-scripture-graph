# M8 batch audit 1 (five lean books), 2026-12-09

Task T690. Process: `LEAN_BOOK_PROCESS.v1.md`, section "Batched every five books".
Judge: claude-opus-5-5. The writer of every row audited here is Fable (claude-fable-5-2).

**Independence caveat.** The per-book full-read reviewer for all five lean books was also
claude-opus-5-5, so this audit is independent of the writer but not of the reviewer's model.
The next batch audit should use a judge that is neither the writer nor the reviewer (see "Watch list").

## Books in this batch

Five books were closed under the lean process when the audit ran: Romans, 2 Corinthians and
Galatians (lane A) and Hosea and Joel (lane B). Amos was not yet closed, so it is not in this batch.

## Results at a glance

| Item | Result |
|---|---|
| Rolling sample of the five lean books | 37 of 189 rows (20%): every medium_low/low row (17) and 20 random rows. **0 boundary defects.** No lean book goes back through steps 4-6. |
| Lean-book open sentence ends | 0 (no lean row ends mid-sentence in WEB) |
| 41 unflagged open ends in the 29 earlier books | **30 flagged** as justified continuations, **7 boundaries moved**, **4 rows merged** (4 decision ids retired). |
| Extra find | 1 more open end (Job 29:6) passed the check only because its rationale contains the word "continues". Flagged. |
| Hosea 8 and 12 splits | **Kept** (reasons below) |
| Chunk total | 4870 to 4866 (Josh 158 to 157, Prov 559 to 556) |
| `lean_quality_check.py` after fixes | 34 books, exact coverage, **0 unflagged open ends** |

## 1. The 41 open ends

Full rulings with the reason for each row: `open_end_rulings.json`. Applied by
`apply_open_end_rulings.py` (spans, `continuation` / `continuation_note`, `audit_revisions`,
renumbered `chunk_index_in_book`, recomputed `final_sha256` on changed rows only).

Rule used: a cut where the English runs on is a **justified continuation** when the row ends on a
speech, document, list or poem introduction and the next row is that content; when Hebrew starts a new
clause and only WEB punctuation runs on; when the verse division forces it; or when the source text
itself breaks off. The boundary is **moved** when the next row opened with a clause that depends on the
last verse (apodosis, relative clause, purpose clause, pronoun back-reference) and a nearby cut avoids
the split.

### Boundaries moved (7)

| Rows | Old | New | Why |
|---|---|---|---|
| Deut-011/012 | 2:9-16 / 2:17-23 | 2:9-15 / 2:16-23 | "When all the men of war were consumed" (2:16) has its main clause in 2:17. |
| Neh-050/051 | 9:16-18 / 9:19-21 | 9:16-17 / 9:18-21 | "Even when they made a calf" (9:18) is the concessive clause of "yet you did not forsake them" (9:19). |
| Ps-243/244 | 78:40-42 / 78:43-51 | 78:40-41 / 78:42-51 | 78:43 is a relative clause hanging on "the day when he redeemed them" (78:42). |
| Prov-026/027 | 6:20-23 / 6:24-29 | 6:20-24 / 6:25-29 | "To keep you from the immoral woman" (6:24) is the purpose of the lamp and light in 6:23. |
| Jer-201/202 | 42:7-14 / 42:15-18 | 42:7-12 / 42:13-18 | "But if you say" (42:13-14) has its "now therefore hear" in 42:15. |
| Ezek-038/039 | 16:20-23 / 16:24-34 | 16:20-22 / 16:23-34 | "It happened after all your wickedness" (16:23) has its main clause in 16:24. |
| Ezek-080/081 | 29:1-9 / 29:10-16 | 29:1-8 / 29:9-16 | 29:9b "because he said" pairs with 29:10 "therefore". The closest call in this audit: 29:9a's recognition formula now opens the next row (disclosed, confidence stays medium_low). |

### Rows merged (4)

| Kept | Retired | New span | Why |
|---|---|---|---|
| Josh-102 | Josh-103 | 16:5-9 | 16:9 is a verbless noun phrase that extends 16:8. |
| Prov-003 | Prov-004 | 1:10-19 | "If they say" (1:11) has its apodosis "my son, don't walk with them" in 1:15. |
| Prov-431 | Prov-432 | 25:9-10 | 25:10 "lest one who hears it shame you" cannot stand alone. |
| Prov-483 | Prov-484 | 27:15-16 | 27:16 "restraining her" refers back to the wife of 27:15. |

Each retired row's text is kept inside the surviving row (`retired_into_this_row`), and git keeps
the old bytes.

### Flagged as continuations (30 + 1)

Speech or document frames (Num 6:23, Deut 1:5, 5:5, 27:14, Judg 5:1, Job 3:2, 4:16, Ps 39:3,
Neh 7:5, Jer 29:3, Eccl 1:1), list headings (Josh 12:8, Ezra 2:2, Neh 7:7, 10:29), a list
subgroup closed by its own tally (Josh 19:6), verse-division cases (Num 21:18, Ezra 7:12), Hebrew
clause boundaries where only WEB runs on (Deut 29:17, Neh 1:4, 9:14, 9:28, Esth 9:1, Ps 105:11,
Jer 37:16, Job 29:6), a sentence that breaks off in the Hebrew itself (Job 31:34), and the
Psalm 136 litany (four rows).

**What this says about the 29 earlier books.** 11 of 41 suspect rows were real boundary errors.
These rows were pre-selected as suspicious, so 27% is not a defect rate for those books. All 11 were
the same kind of error: the next row opened with a clause that depends on the last verse. The
check only sees WEB sentence ends, so it cannot find this error where WEB puts a full stop. A scan
for rows that open with a lower-case word in WEB found only one (Job 29:7), already settled above.

## 2. Hosea chapters 8 and 12

Neither chapter has a Masoretic paragraph mark inside it (8:1-14 has none; 11:12-12:14 has none
after the setuma before 11:12). WEB has stanza breaks only before 12:7 and 12:9. So these cuts rest
on wording.

- **8:1-6 / 8:7-10 / 8:11-14: keep.** The calf closes 8:4-6 ("calf" in 8:5 and 8:6). "Swallow"
  ties the last line of 8:7 to 8:8. "Multiplied" frames 8:11-14 (altars in 8:11, fortified cities
  in 8:14). The opening "For" of 8:7 argues the other way; the row already says so and is held at
  medium_low. NIV and ESV give chapter 8 one heading; at this project's retrieval size (about five
  verses) the three sub-units are defensible.
- **12:7-10 / 12:11-14: keep.** 12:11 changes to third person and opens with no connective. The
  strongest rival is the "prophets" link from 12:10 to 12:13. The row names that rival and rejects
  it in writing. Held at medium_low, which fits.

Neither cut is a defect. Both stay in the low-confidence set.

## 3. The two lanes compared with each other and the 29 earlier books

Numbers: `lane_stats.json` (WEB words per chunk, verses per chunk, share ending at a WEB paragraph
break, confidence mix).

| Group | Median words / chunk | Verses / chunk | High confidence | medium_low + low |
|---|---|---|---|---|
| Lane A: Rom, 2Cor, Gal | 131, 136, 130 | 6.6, 5.6, 6.8 | 32% | 8% |
| Earlier NT: 1Cor, John | 131, 147 | 6.2, 5.7 | 9% | 25% |
| Lane B: Hos, Joel | 108, 115 | 4.8, 5.2 | 27% | 11% |
| Earlier prophets: Isa, Jer, Lam, Ezek, Dan | 116-246 (Isa 136, Jer 132) | 4.8-9.2 | 20% | 38% |
| All 29 earlier books | median of medians 117 | | 39% | 13% |

- **Size: no drift.** Lane A matches 1 Corinthians almost exactly. Lane B runs a little smaller
  than Isaiah and Jeremiah, close to Lamentations, which fits short prophetic sayings.
- **Boundary style.** Lane A ends 85-91% of chunks at a WEB paragraph break (1Cor 88%). Lane B ends
  only 38-57% at one, because WEB has few paragraph marks in the Minor Prophets (Joel has 6). Lane B
  leans on Masoretic marks instead, which is right for Hebrew.
- **Confidence: the lean books rate themselves higher.** Romans has no medium_low row at all, though
  it has hard seams (7:1-6, 9:1-5, 11:25-36); 2 Corinthians and Galatians have 14-17%. The earlier
  books' long review ladders pushed confidence down. Lean review cannot do that. Watch this.
- **Review moved almost nothing.** The lean reviewer changed one boundary in 190 rows (Hosea 13).
  Under the old ladder, independent full reads replaced 3-21% of draft spans (Isaiah 6/225, Jeremiah
  13/276, Ezekiel 31/146). Either Fable's drafts got better or a single review is too light. This
  audit's sample found no missed boundary errors, which points to the first, but the same model did
  both the review and this audit.
- **Schema drift between lanes.** Lane A rows carry `continuation` and `writer_model` but dropped
  `observed_substrate_signals` and `strong_or_hebrew_tags_used`. Lane B kept the John-era fields.
  `review_status` used three spellings. Romans still read `draft` (its NOTES asked for a fix at this
  audit). This audit set Romans to lane A's own later wording.
- **Method version.** `LEAN_BOOK_PROCESS.v1.md` names `BIBLE_CHUNKING_METHOD.v8.md`. v9 (written at
  John's close) also exists, and its §19 forbids single-lens review, which the owner-approved lean
  process replaced. Recommendation: keep v8 for lean books and say so in the next process revision.

## 4. Watch list for the first Opus-written books

Fable is out until 2026-12-14. Lane A now has Opus writing and Sonnet reviewing; lane B's choice is
pending. Check these at the close of the first Opus book in each lane (Ephesians for lane A):

1. **Size.** Lane A Fable median was 130-136 WEB words and about 6 verses per chunk. Below about 100
   or above about 170 in Ephesians or Philippians means the writer is splitting finer or coarser.
2. **Long Greek sentences.** Ephesians 1:3-14 is one Greek sentence, 2:1-7 another, and 3:1 breaks
   off and resumes at 3:14. Any cut inside them must carry `continuation: true` with a
   `continuation_note`. A cut there with no flag is the drift this audit fixed in older books.
3. **The first word of the next row.** The check sees only the end of a row. Every cut where the
   next row opens with a dependent word ("that", "who", "because", "lest", a participle, "therefore"
   answering an earlier "because") needs a look by the reviewer.
4. **Confidence spread.** Fable's lane A gave 20-44% high and up to 17% medium_low. An Opus book with
   no medium_low row, or more than half high, should be challenged.
5. **Fields.** Keep exactly the lane A row fields, with `writer_model: claude-opus-5-5`, and restore
   `observed_substrate_signals`. Use one `review_status` wording for both lanes.
6. **Evidence tags.** Fable tags claims EXTRACTED, INFERRED or MEASURED and quotes the Greek it
   relies on. Check that Opus keeps the tags and that every quoted Greek or Hebrew string is in the
   source.
7. **Reviewer independence.** Opus writes, so Opus must not review those books. Sonnet reviewing is
   fine. The next batch audit's judge should be neither Opus nor the reviewer: Fable once it is back,
   or a second Sonnet pass blind to the first.
8. **Review change rate.** If the reviewer changes no boundary in two Opus books in a row, sample
   10 rows from each before the next close.

## 5. Recommendations not applied here

- Tighten `lean_quality_check.py` so that only the `continuation` field counts (not the word
  "continuation" in prose), and add the "next row opens with a dependent clause" warning. Every book
  now carries explicit flags, so this is safe, but it changes a tool both lanes use mid-book, so it
  should land between books.
- The low-confidence register, atlas and transparency record were not refreshed for the lean books
  in this task. The lean rows' medium_low list is in `sample_rows.json`.

## Files

- `open_end_rulings.json`: every ruling and its reason
- `apply_open_end_rulings.py`: applies the rulings
- `sample_rows.json`: the 37 sampled lean rows and why each was picked
- `lane_stats.json`: per-book size, boundary-style and confidence numbers for all 34 books
