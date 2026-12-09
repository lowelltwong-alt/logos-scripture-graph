# Book strategy: Romans (lane A, lean process v1)

Task T720. Lane A, book 1. Process: `LEAN_BOOK_PROCESS.v1.md`. Method: `BIBLE_CHUNKING_METHOD.v8.md` (the lean process names v8 for both lanes).
Written 2026-12-09 by the orchestrator (claude-opus-5-5) before any row exists. Tier words follow method §18.

## Inputs (staged by `sp_durable/Rom/stage_rom.py`, read-only on the sources)

- Face: WEB (`data/raw/bible/eng-web/usfm/eng-web_usfm.zip`), 434 verse keys, one of them empty (MEASURED, stage_rom.py).
- Greek primary: Robinson-Pierpont Byzantine (`greek_substrate/byzantine_rp_PRIMARY`), 433 verses. Secondary: SBLGNT (`greek_substrate/sblgnt_SECONDARY`), 430 verses (MEASURED). Argument runs on RP; SBLGNT is quoted only to disclose (method §7 witness-pair rules).
- `Rom_web.txt`, `Rom_rp.txt`, `Rom_sbl.txt` (ref TAB text), `Rom_web_paras.txt` (WEB with its paragraph marks, for orientation only: translation layout never licenses a seam, method §4).

## Versification zone (the one hard numbering fact)

- WEB and RP both print the closing doxology at **14:24-26** (EXTRACTED, Rom_web.txt / Rom_rp.txt). WEB 16:25 exists as a key with no text and a footnote saying TR places 14:24-26 at the end as 16:25-27 (EXTRACTED, WEB USFM).
- The staged SBLGNT file has no 14:24-26 and no 16:25-27; its 16:24 carries critical-sign brackets (EXTRACTED, Rom_sbl.txt; verse_check.json). The doxology's SBLGNT wording is UNAVAILABLE from the staged substrate.
- Convention: rows use WEB keys (identical to RP keys in this book). The doxology is its own row, `Rom.14.24-Rom.14.26`, and its rationale discloses the placement question as a known transmission problem (INFERRED from the WEB footnote; no apparatus staged). The empty WEB key 16:25 falls inside the book's last row; the last row says so.

## Units (orientation for the writer, not a ruling; writer decides row seams from the Greek)

Parent collections (INFERRED from the letter's argument markers; each to be evidenced in rows):

- P01 Letter opening 1:1-15 (prescript 1:1-7; thanksgiving and travel wish 1:8-15).
- P02 Thesis 1:16-17.
- P03 Wrath on all 1:18-3:20.
- P04 Righteousness of God through faith 3:21-4:25 (3:21-31; Abraham, ch. 4).
- P05 Peace, Adam and Christ 5:1-21.
- P06 Sin, law and the Spirit 6:1-8:39 (questions at 6:1, 6:15, 7:7, 7:13; 8:1 "no condemnation"; 8:31-39 climax).
- P07 Israel and the promise 9:1-11:36 (lament 9:1-5; 9:6-29; 9:30-10:21; 11:1-32; doxology 11:33-36).
- P08 Exhortation 12:1-13:14.
- P09 The weak and the strong 14:1-15:13, with the doxology 14:24-26 in this witness pair's placement.
- P10 Travel plans and greetings 15:14-16:24/25.

Known hard seams to argue on both faces: 1:15/1:16/1:17/1:18; 2:16/2:17; 3:20/3:21; 3:31/4:1; 4:25/5:1; 5:11/5:12; 7:6/7:7; 7:25/8:1; 8:30/8:31; 10:21/11:1; 11:32/11:33; 13:7/13:8; 13:10/13:11; 14:23/14:24; 15:13/15:14; 16:16/16:17; 16:20/16:21; 16:23/16:24.

Devices to census from RP (writer quotes them by slicing, never by typing): μὴ γένοιτο after a rhetorical question; τί οὖν ἐροῦμεν; vocative ἀδελφοί; παρακαλῶ οὖν; οὐ θέλω δὲ ὑμᾶς ἀγνοεῖν; ἀσπάσασθε greeting chains; doxologies and Ἀμήν closes (1:25, 9:5, 11:36, 14:26 [RP], 15:33, 16:24); OT citation formulae (καθὼς γέγραπται). Long scriptural catenas (3:10-18; 9:25-29; 10:18-21; 15:9-12) must not be split.

## Conventions fixed before the writer runs (method §5)

1. Row schema: the fields in `check_rom_rows.py` REQUIRED, plus `continuation` (bool) when a row ends mid-sentence by design.
2. Tier words: `boundary_rationale` and `strongest_rejected_alternative` each carry at least one tier word. Checked by `check_rom_rows.py` F2.
3. Greek quotes are copied from `Rom_rp.txt` / `Rom_sbl.txt` and placed after their `rp:Rom.C.V` token. Checked by Q1 (must-fail fixture passes: `--selftest`).
4. A grammatical label carrying a seam is marked INFERRED (method §18).
5. Chapter numbers and WEB paragraphing never license a seam. A chunk never ends on a WEB verse that is mid-sentence unless the row sets `continuation: true` and says why (lean_quality_check).
6. `wj_or_red_letter_considered` is false: Romans has no words-of-Jesus markup (EXTRACTED, WEB USFM has no `\wj` in ROM).

## Writer parts

Four Fable writer parts in parallel, cut at parent seams so no part boundary falls inside a unit: W1 1:1-4:25, W2 5:1-8:39, W3 9:1-11:36, W4 12:1-16:25.
