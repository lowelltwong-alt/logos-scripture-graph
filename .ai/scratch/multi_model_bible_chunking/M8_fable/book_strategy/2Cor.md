# Book strategy: 2 Corinthians (lane A, lean process v1)

Task T736. Lane A, book 2. Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-09 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.
Template: Romans (`sp_durable/Rom/`, closed the same day under the same process).

## Inputs (staged by `sp_durable/2Cor/stage_2cor.py`, read-only on the sources)

- Face: WEB, 257 verse keys (MEASURED). Greek primary: Robinson-Pierpont, 257 verses. Secondary: SBLGNT, 256 verses (MEASURED). Argument runs on RP; SBLGNT is quoted only to disclose.
- `2Cor_web.txt`, `2Cor_rp.txt`, `2Cor_sbl.txt` (ref TAB text), `2Cor_web_paras.txt` (WEB paragraphing, orientation only).

## Numbering zone (hard rule)

- WEB and RP number the close 13:11, 13:12 (holy kiss), 13:13 (all the saints greet you), 13:14 (grace benediction). SBLGNT joins the kiss and the saints' greeting as its 13:12 and numbers the benediction 13:13 (EXTRACTED, `2Cor_sbl.txt`, `verse_check.json`).
- So `sbl:2Cor.13.12` = WEB 13:12-13 and `sbl:2Cor.13.13` = WEB 13:14. Any row prose that cites SBLGNT in 13:12-14 gives both numbers ("sbl:2Cor.13.13 (= WEB 13:14)"). Rows use WEB keys for spans.

## Units (orientation, not a ruling; the writer decides seams from the Greek)

Parent collections (INFERRED from the letter's markers; each to be evidenced in rows):

- P01 Opening 1:1-11 (prescript 1:1-2; blessing of God and the Asian affliction 1:3-11).
- P02 Travel changes and the tearful letter 1:12-2:13 (2:13 breaks off at Macedonia).
- P03 The apostolic ministry 2:14-7:4 (triumph and aroma 2:14-17; letters and the new covenant 3:1-18; treasure in clay jars 4:1-18; the heavenly dwelling 5:1-10; reconciliation 5:11-6:2; hardship list 6:3-10; appeal for open hearts 6:11-13 and 7:2-4 with the inset 6:14-7:1).
- P04 Titus's arrival from Macedonia 7:5-16 (resumes 2:13).
- P05 The collection 8:1-9:15 (Macedonian example; Titus and the brothers 8:16-24; readiness 9:1-5; sowing and thanksgiving 9:6-15).
- P06 Defence against rival apostles 10:1-13:10 (10:1 αὐτὸς δὲ ἐγὼ Παῦλος; the fool's speech 11:1-12:13 with the boasting catalogue 11:21b-33 and the vision 12:1-10; third visit 12:14-13:10).
- P07 Closing 13:11-14.

Known hard seams to argue on both faces: 1:11/12; 2:4/5; 2:11/12; 2:13/14 and 7:4/5 (the travel narrative broken and resumed); 3:18/4:1; 4:6/7; 4:18/5:1; 5:10/11; 5:21/6:1; 6:2/3; 6:10/11; 6:13/14 and 7:1/2 (the inset); 7:16/8:1; 8:24/9:1; 9:15/10:1; 10:18/11:1; 11:15/16; 11:21 (the WEB verse holds both the close of the preface and the start of the boast: do not end a row inside it without a continuation flag); 12:10/11; 12:13/14; 13:10/11.

Devices to census from RP (quoted by slicing, never typed): εὐλογητὸς ὁ θεὸς; παρακαλῶ (δὲ / οὖν) ὑμᾶς; γνωρίζομεν δὲ ὑμῖν, ἀδελφοί; the boast/fool vocabulary (καυχ-, ἀφρ-); hardship catalogues (4:8-9, 6:4-10, 11:23-29); OT citations (6:2, 6:16-18, 8:15, 9:9, 10:17, 13:1); the oath formulae (1:23, 11:31). Catalogues and citation chains stay whole.

## Conventions fixed before the writer runs (method §5)

Same as Romans: row schema and checks in `check_2cor_rows.py` (form, tier words F2, Greek quote fidelity Q1 with a must-fail `--selftest`, refs exist R1); `continuation: true` only for a designed mid-sentence end; chapter numbers and WEB paragraphing never license a seam; grammatical labels that carry a seam are INFERRED; `wj_or_red_letter_considered`: WEB marks one words-of-the-Lord quotation with `\wj` in 2CO, at 12:9 (MEASURED, one line carries the marker). The row holding 12:9 sets it true and keeps the quotation and its frame whole; every other row sets it false.

## Writer parts

Three Fable writer parts in parallel, cut at parent seams: W1 1:1-5:21 (W1 includes 1:12-2:13 and 2:14-5:21), W2 6:1-9:15, W3 10:1-13:14.
