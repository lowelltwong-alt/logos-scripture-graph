# Book strategy: James (lane A, lean process v1)

Task T747. Lane A, book 13 (Hebrews and Revelation are left to the desktop chats, owner decision 2026-12-09). Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-10 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.
Template: 2 Timothy and Titus (`sp_durable/2Tim/`, `sp_durable/Titus/`).

**Models (owner decision 2026-12-09 while Fable is at its usage limit until 2026-12-14 14:00 UTC):** writer claude-opus-5-5; independent full read and confirm claude-sonnet-5-5. Rows carry `writer_model: claude-opus-5-5`.

## Inputs (staged by `sp_durable/Jas/stage_jas.py`, read-only on the sources)

- Face: WEB, 108 verse keys. RP 108, SBLGNT 108 (MEASURED). Same keys in all three; no numbering zone (MEASURED, `verse_check.json`).
- WEB has no `\wj` in JAS (MEASURED): `wj_or_red_letter_considered` false in every row.
- Direct speech and an imagined interlocutor (2:3, 2:16, 2:18-19; 4:13, 4:15) and Scripture citations (2:8, 2:11, 2:23, 4:5-6) must never be cut from their introductions.

## Form note

James is paraenesis with loosely linked sections; catchwords (e.g. χαίρειν 1:1 / χαρά 1:2, λειπόμενοι 1:4 / λείπεται 1:5) often join units across seams. A catchword link alone does not join two units, and a topic shift alone, without a grammatical or rhetorical marker (vocative ἀδελφοί μου, ἄγε νῦν, imperative turn), is a weak seam. Grade honestly.

## Units (orientation, not a ruling; the writer decides seams from the Greek)

- P01 Address 1:1.
- P02 Trials, wisdom, the lowly and the rich 1:2-11.
- P03 Testing and temptation, every good gift 1:12-18.
- P04 Hearing and doing 1:19-27.
- P05 Partiality 2:1-13.
- P06 Faith and works 2:14-26.
- P07 The tongue 3:1-12.
- P08 Wisdom from above 3:13-18.
- P09 Conflicts, friendship with the world, humility 4:1-10; judging 4:11-12.
- P10 Boasting about tomorrow 4:13-17; the rich 5:1-6.
- P11 Patience 5:7-11; oaths 5:12; prayer and restoring the wanderer 5:13-20.

Known hard seams to argue on both faces: 1:1/2; 1:8/9; 1:11/12; 1:18/19; 1:27/2:1; 2:13/14; 2:26/3:1; 3:12/13; 3:18/4:1; 4:10/11; 4:12/13; 4:17/5:1; 5:6/7; 5:11/12; 5:12/13; 5:18/19.

## Conventions fixed before the writer runs (method §5)

Same as Titus: checks in `check_jas_rows.py`; `continuation: true` only for a designed mid-sentence end; chapter numbers and WEB paragraphing never license a seam; case/person/mood labels INFERRED. All review lessons in `book_strategy/Titus.md` apply (counts, place lists with per-verse counts, stem labels match keys, only/none/absent only when checked, every SBLGNT difference in a quoted span disclosed, size never warrants a seam, honest confidence with no more than half high). Watch the size band (100-170 median WEB words); short rows only when the unit is short.

## Writer parts

Two writer parts in parallel, cut at a parent seam: W1 1:1-2:26, W2 3:1-5:20.
