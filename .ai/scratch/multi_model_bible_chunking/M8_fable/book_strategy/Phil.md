# Book strategy: Philippians (lane A, lean process v1)

Task T739. Lane A, book 5. Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-09 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.
Template: Ephesians (`sp_durable/Eph/`), the first lane A book with this model pairing.

**Models (owner decision 2026-12-09 while Fable is at its usage limit until 2026-12-14 14:00 UTC):** writer claude-opus-5-5; independent full read and confirm claude-sonnet-5-5. Rows carry `writer_model: claude-opus-5-5`.

## Inputs (staged by `sp_durable/Phil/stage_phil.py`, read-only on the sources)

- Face: WEB, 104 verse keys. RP 104, SBLGNT 104 (MEASURED). Same keys in all three; no numbering zone (MEASURED, `verse_check.json`).
- WEB has no `\wj` in PHP (MEASURED): `wj_or_red_letter_considered` false in every row.

## Units (orientation, not a ruling; the writer decides seams from the Greek)

Parent collections (INFERRED; each to be evidenced in rows):

- P01 Opening 1:1-2.
- P02 Thanksgiving and prayer 1:3-11 (εὐχαριστῶ 1:3; prayer 1:9-11).
- P03 Paul's circumstances 1:12-26 (γινώσκειν δὲ ὑμᾶς βούλομαι 1:12; to live is Christ 1:21-26).
- P04 Exhortation to unity and humility 1:27-2:18 (μόνον 1:27; the appeal 2:1-4; the Christ hymn 2:5/6-11, which stays whole; work out your salvation 2:12-18).
- P05 Timothy and Epaphroditus 2:19-30.
- P06 Warning and Paul's example 3:1-4:1 (Τὸ λοιπόν 3:1; βλέπετε 3:2; Paul's former gains 3:4-11; pressing on 3:12-16; imitation and citizenship 3:17-21; 4:1 ὥστε as close or onset).
- P07 Exhortations 4:2-9 (Euodia and Syntyche 4:2-3; rejoice 4:4-7; Τὸ λοιπόν 4:8-9).
- P08 Thanks for the gift 4:10-20 (doxology with Ἀμήν 4:20).
- P09 Greetings and benediction 4:21-23.

Known hard seams to argue on both faces: 1:11/12; 1:18 (mid-verse turn: never end a row inside 1:18 without a continuation flag); 1:26/27; 1:30/2:1; 2:4/5; 2:11/12; 2:18/19; 2:30/3:1; 3:1/2 (Τὸ λοιπόν then a fresh warning); 3:16/17; 3:21/4:1/4:2; 4:3/4; 4:7/8; 4:9/10; 4:20/21.

## Conventions fixed before the writer runs (method §5)

Same as Ephesians: checks in `check_phil_rows.py` (form, tier words F2, Greek quote fidelity Q1 with must-fail `--selftest`, refs exist R1); `continuation: true` only for a designed mid-sentence end; chapter numbers and WEB paragraphing never license a seam; case/person/mood labels INFERRED. Review lessons (Romans to Ephesians): every count states exactly which forms were counted over which verses; never claim a word group "ends", is "absent", "only" or "whole" unless every form in the range was checked; check every "the person changes here" claim against all pronoun and verb forms on both sides. Batch audit 1 (AUDIT_REPORT.md §4): keep the lane A field set plus `writer_model` and `observed_substrate_signals`; calibrate confidence honestly (a seam the rationale grades C, or with a live conventional rival, is medium_low).

## Writer parts

Two writer parts in parallel, cut at a parent seam: W1 1:1-2:30, W2 3:1-4:23.
