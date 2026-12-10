# Book strategy: 1 Peter (lane A, lean process v1)

Task T748. Lane A, book 14 (Hebrews and Revelation are left to the desktop chats, owner decision 2026-12-09). Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-10 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.
Template: James (`sp_durable/Jas/`).

**Models (owner decision 2026-12-09 while Fable is at its usage limit until 2026-12-14 14:00 UTC):** writer claude-opus-5-5; independent full read and confirm claude-sonnet-5-5. Rows carry `writer_model: claude-opus-5-5`.

## Inputs (staged by `sp_durable/1Pet/stage_1pet.py`, read-only on the sources)

- Face: WEB, 105 verse keys. RP 105, SBLGNT 105 (MEASURED). Same keys in all three; no numbering zone (MEASURED, `verse_check.json`).
- WEB has no `\wj` in 1PE (MEASURED): `wj_or_red_letter_considered` false in every row.
- Many Scripture citations, several set as poetry in WEB: 1:16, 1:24-25, 2:6-8, 2:22, 3:10-12, 4:18, 5:5. A citation never leaves its introduction (καθότι / διότι γέγραπται, διότι περιέχει, etc.).
- Long Greek periods: 1:3-12 (one blessing period through 1:12 in many readings), 2:21-25 (relative chain), 3:18-22. Do not cut a period; do not merge two units only because a period runs on.

## Units (orientation, not a ruling; the writer decides seams from the Greek)

- P01 Opening 1:1-2.
- P02 Blessing: new birth, salvation, the prophets 1:3-12.
- P03 Holiness 1:13-25 (Διό 1:13; 1:22-25 love and the word).
- P04 Living stones and chosen people 2:1-10.
- P05 Conduct among the nations 2:11-12; submission to authorities 2:13-17.
- P06 Household code: slaves and Christ's example 2:18-25; wives and husbands 3:1-7.
- P07 Unity, suffering for righteousness 3:8-12, 3:13-17; Christ's suffering and baptism 3:18-22.
- P08 Arm yourselves; the end is near 4:1-6, 4:7-11 (doxology 4:11).
- P09 The fiery trial 4:12-19.
- P10 Elders and the young 5:1-5; humility and the adversary 5:6-11 (doxology 5:11).
- P11 Closing 5:12-14.

Known hard seams to argue on both faces: 1:2/3; 1:12/13; 1:21/22; 1:25/2:1; 2:10/11; 2:12/13; 2:17/18; 2:25/3:1; 3:7/8; 3:12/13; 3:17/18; 3:22/4:1; 4:6/7; 4:11/12; 4:19/5:1; 5:5/6; 5:11/12.

## Conventions fixed before the writer runs (method §5)

Same as James: checks in `check_1pet_rows.py`; `continuation: true` only for a designed mid-sentence end; chapter numbers and WEB paragraphing never license a seam; case/person/mood labels INFERRED. All review lessons in `book_strategy/Titus.md` apply, plus James: when the confidence value is stated in a row's text, it must equal the row's confidence field; a "first X after Y" claim must name exactly which forms were searched. Watch the size band (100-170 median WEB words).

## Writer parts

Two writer parts in parallel, cut at a parent seam: W1 1:1-2:10, W2 2:11-5:14.
