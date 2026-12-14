# Book strategy: Colossians (lane A, lean process v1)

Task T740. Lane A, book 6. Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-09 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.
Template: Philippians (`sp_durable/Phil/`).

**Models (owner decision 2026-12-09 while Fable is at its usage limit until 2026-12-14 14:00 UTC):** writer claude-opus-5-5; independent full read and confirm claude-sonnet-5-5. Rows carry `writer_model: claude-opus-5-5`.

## Inputs (staged by `sp_durable/Col/stage_col.py`, read-only on the sources)

- Face: WEB, 95 verse keys. RP 95, SBLGNT 95 (MEASURED). Same keys in all three; no numbering zone (MEASURED, `verse_check.json`).
- WEB has no `\wj` in COL (MEASURED): `wj_or_red_letter_considered` false in every row.

## Units (orientation, not a ruling; the writer decides seams from the Greek)

Parent collections (INFERRED; each to be evidenced in rows):

- P01 Opening 1:1-2.
- P02 Thanksgiving 1:3-8 and prayer 1:9-14 (one long Greek period from 1:9; 1:12-14 participial and relative continuation).
- P03 The Christ hymn 1:15-20 (opens on the relative ὅς; must not be cut inside; its tie to 1:13-14 is a hard seam).
- P04 Reconciliation applied 1:21-23.
- P05 Paul's ministry 1:24-2:5.
- P06 Warning against the philosophy 2:6-23 (ὡς οὖν 2:6-7; βλέπετε 2:8-15; μὴ οὖν 2:16-19; εἰ ἀπεθάνετε 2:20-23).
- P07 Life raised with Christ 3:1-17 (εἰ οὖν 3:1-4; vices 3:5-11; virtues 3:12-17).
- P08 Household code 3:18-4:1.
- P09 Closing exhortations 4:2-6.
- P10 Personal notes, greetings and signature 4:7-18.

Known hard seams to argue on both faces: 1:8/9; 1:14/15 (relative onset of the hymn); 1:20/21; 1:23/24; 2:5/6; 2:7/8; 2:15/16; 2:19/20; 2:23/3:1; 3:4/5; 3:11/12; 3:17/18; 4:1/2; 4:6/7; 4:9/10; 4:17/18.

## Conventions fixed before the writer runs (method §5)

Same as Philippians: checks in `check_col_rows.py` (form, tier words F2, Greek quote fidelity Q1 with must-fail `--selftest`, refs exist R1); `continuation: true` only for a designed mid-sentence end; chapter numbers and WEB paragraphing never license a seam; case/person/mood labels INFERRED. Review lessons (Romans to Philippians): every count states exactly which forms were counted over which verses; never claim a word group "ends", is "absent", "only" or "whole" unless every form in the range was checked; check every "the person changes here" claim against all pronoun and verb forms on both sides. Batch audit 1 (AUDIT_REPORT.md §4): keep the Philippians field set; calibrate confidence honestly (a seam graded C, or a row whose onset or close is shared with a row already rated medium_low, or with a live conventional rival, is medium_low). Watch the size band (100-170 median WEB words).

## Writer parts

Two writer parts in parallel, cut at a parent seam: W1 1:1-2:5, W2 2:6-4:18.
