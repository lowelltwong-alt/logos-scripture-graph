# Book strategy: Ephesians (lane A, lean process v1)

Task T738. Lane A, book 4. Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-09 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.
Templates: Romans, 2 Corinthians, Galatians (`sp_durable/Rom|2Cor|Gal/`), closed the same day under the same process.

## Inputs (staged by `sp_durable/Eph/stage_eph.py`, read-only on the sources)

- Face: WEB, 155 verse keys. Greek primary: Robinson-Pierpont, 155. Secondary: SBLGNT, 155 (MEASURED). Same verse keys in all three; no numbering zone (MEASURED, `verse_check.json`).
- WEB has no `\wj` in EPH (MEASURED): `wj_or_red_letter_considered` false in every row.
- Note: 1:1 "in Ephesus" is a known variant site; disclose what SBLGNT prints at 1:1 if quoted, decide nothing on it.

## Units (orientation, not a ruling; the writer decides seams from the Greek)

Ephesians is built of very long Greek sentences (1:3-14 is one sentence in most editions; 1:15-23; 2:1-7; 3:1-7/3:14-19; 4:11-16; 6:14-20). **A row must never cut inside one of these Greek sentences**: check RP's punctuation (· and . ) and SBLGNT's, and argue seams at full stops only.

Parent collections (INFERRED; each to be evidenced in rows):

- P01 Opening 1:1-2.
- P02 Blessing and thanksgiving-prayer 1:3-23 (εὐλογητὸς eulogy 1:3-14; thanksgiving and prayer 1:15-23).
- P03 From death to life; Gentiles brought near 2:1-22 (2:1-10; 2:11-22 with the ποτέ/νυνί contrast).
- P04 Paul's ministry and prayer 3:1-21 (3:1 broken off, resumed at 3:14; doxology with Ἀμήν 3:20-21).
- P05 The walk worthy of the calling 4:1-5:20 (unity and gifts 4:1-16; old and new self 4:17-32; imitators of God / light 5:1-14; walking wisely, Spirit-filled 5:15-20).
- P06 Household code 5:21-6:9 (the participle at 5:21 and its link to 5:22, which has no verb in some witnesses; wives/husbands 5:22-33; children/fathers 6:1-4; slaves/masters 6:5-9).
- P07 The armour of God 6:10-20 (Τοῦ λοιποῦ / Τὸ λοιπόν).
- P08 Closing 6:21-24 (Tychicus; benediction).

Known hard seams to argue on both faces: 1:14/15; 1:23/2:1; 2:10/11; 2:22/3:1; 3:13/14; 3:19/20; 3:21/4:1; 4:16/17; 4:32/5:1; 5:2/3; 5:14/15; 5:20/21/22 (5:21 is grammatically tied to 5:18-20 and thematically to 5:22ff; decide on the Greek, argue the rival, and never leave 5:22 without its governing verb if it lacks one); 5:33/6:1; 6:9/10; 6:20/21.

Devices (quote by slicing, never typing): εὐλογητὸς ὁ θεὸς; διὰ τοῦτο; τούτου χάριν (3:1, 3:14); παρακαλῶ οὖν ὑμᾶς (4:1); ποτέ … νυνὶ δέ; περιπατέω "walk" (count by exact forms); Ἀμήν at 3:21 and 6:24; OT citations (4:8, 5:14, 5:31, 6:2-3).

## Conventions fixed before the writer runs (method §5)

Same as earlier lane A books: checks in `check_eph_rows.py` (form, tier words F2, Greek quote fidelity Q1 with must-fail `--selftest`, refs exist R1); `continuation: true` only for a designed mid-sentence end; chapter numbers and WEB paragraphing never license a seam; case/person/mood labels INFERRED. Review lessons so far (Romans, 2 Corinthians, Galatians): every count states exactly which forms were counted; never claim a word group "ends", is "absent" or is "the whole vocabulary" unless every form was checked over the whole range stated; check every "the person/number changes here" claim against all forms on both sides.

## Writer parts

Two Fable writer parts in parallel, cut at a parent seam: W1 1:1-3:21, W2 4:1-6:24.

## Writer model change (owner decision 2026-12-09, 18:58 UTC)

The Fable writer hit its usage limit (resets 2026-12-14 14:00 UTC). The owner chose: **write with Opus (claude-opus-5-5), review and confirm with Sonnet (claude-sonnet-5-5)**. Rows keep `model_id: M8_fable` (the campaign id) and carry `writer_model: claude-opus-5-5`. The next batch audit compares these rows with the Fable-written books for drift.
