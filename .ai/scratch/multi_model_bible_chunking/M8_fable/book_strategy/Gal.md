# Book strategy: Galatians (lane A, lean process v1)

Task T737. Lane A, book 3. Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written 2026-12-09 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.
Templates: Romans and 2 Corinthians (`sp_durable/Rom/`, `sp_durable/2Cor/`), closed the same day under the same process.

## Inputs (staged by `sp_durable/Gal/stage_gal.py`, read-only on the sources)

- Face: WEB, 149 verse keys. Greek primary: Robinson-Pierpont, 149 verses. Secondary: SBLGNT, 149 verses (MEASURED, stage_gal.py). The three witnesses print the same verse keys; no numbering zone (MEASURED, `verse_check.json` lists none).
- `Gal_web.txt`, `Gal_rp.txt`, `Gal_sbl.txt` (ref TAB text), `Gal_web_paras.txt` (WEB paragraphing, orientation only).
- WEB has no `\wj` in GAL (MEASURED): `wj_or_red_letter_considered` is false in every row.

## Units (orientation, not a ruling; the writer decides seams from the Greek)

Parent collections (INFERRED from the letter's markers; each to be evidenced in rows):

- P01 Opening 1:1-5 (prescript with doxology and Ἀμήν).
- P02 Rebuke and thesis 1:6-10 (θαυμάζω, no thanksgiving; the double anathema).
- P03 Autobiographical defence 1:11-2:21 (disclosure formula 1:11-12; former life and call 1:13-17; first Jerusalem visit 1:18-24; second visit 2:1-10; Antioch 2:11-14; the speech 2:15-21, whose end point is a known hard question).
- P04 The argument from Scripture and experience 3:1-4:31 (ὦ ἀνόητοι Γαλάται 3:1-5; Abraham 3:6-14; covenant and law 3:15-22; under the law / sons 3:23-4:7; appeal 4:8-11; personal appeal 4:12-20; Hagar and Sarah 4:21-31).
- P05 Freedom and the Spirit 5:1-6:10 (5:1 hinge; circumcision warning 5:2-12; love fulfils the law 5:13-15; flesh and Spirit 5:16-26 with the vice and virtue lists; bearing burdens and sowing 6:1-10).
- P06 Autograph close 6:11-18 (large letters; the circumcision party; the καινὴ κτίσις canon; benediction and Ἀμήν).

Known hard seams to argue on both faces: 1:5/6; 1:10/11; 1:12/13; 2:10/11; 2:14/15 (where Paul's words to Peter end is not marked by the text: do not claim a quotation close the text does not mark); 2:21/3:1; 3:5/6; 3:14/15; 3:22/23; 3:29/4:1; 4:7/8; 4:11/12; 4:20/21; 4:31/5:1/5:2 (5:1 can close 4:21-31 or open chapter 5); 5:12/13; 5:15/16; 5:26/6:1 (5:26 can go either way); 6:10/11.

Devices to census from RP (quoted by slicing, never typed): the vocative ἀδελφοί and its count by verse (state exactly which form you counted); ἀνάθεμα ἔστω; γνωρίζω δὲ ὑμῖν; ἔπειτα (1:18, 1:21, 2:1); citation formulae γέγραπται / καθὼς γέγραπται; the vice and virtue catalogues (5:19-23), which stay whole; the doxology/benediction Ἀμήν at 1:5 and 6:18.

## Conventions fixed before the writer runs (method §5)

Same as Romans and 2 Corinthians: row schema and checks in `check_gal_rows.py` (form, tier words F2, Greek quote fidelity Q1 with a must-fail `--selftest`, refs exist R1); `continuation: true` only for a designed mid-sentence end; chapter numbers and WEB paragraphing never license a seam; grammatical labels that carry a seam are INFERRED. Lessons from the first two reviews, given to the writer: every count states the exact form counted; never write "X is absent" or "the first person begins here" unless every form was checked; case and person labels are INFERRED.

## Writer parts

Two Fable writer parts in parallel, cut at a parent seam: W1 1:1-2:21, W2 3:1-6:18.
