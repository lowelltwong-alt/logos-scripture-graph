# Malachi book strategy (lean v1, lane B)

Task T861. Process: `LEAN_BOOK_PROCESS.v1.md` (twelfth and last lane B book). Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written by claude-opus-5-5 as the lane B orchestrator. Planning record only: the writer decides every boundary.
Owner direction 2026-12-14: Opus writes, Sonnet reviews; lane B stops after Malachi; every book gets a disputes record before close.

## Inputs (MEASURED, `sp_durable/Mal/_build_inputs_mal.py`)

- WEB: `data/raw/bible/eng-web/usfm/eng-web_usfm.zip`, file `40-MALeng-web.usfm` (read-only). 4 chapters, **55 verses**.
- MT: OSHB/WLC 4.20, `Mal.xml` (3 chapters). 55 verses.
- WEB layout: prose; 21 `\p` paragraphs, starting at WEB 1:1, 1:2, 1:5, 1:6, 1:9, 1:10, 1:14, 2:1, 2:13, 2:17, 3:1, 3:5, 3:6, 3:8, 3:13, 3:16, 4:1, 4:4, 4:5 (two more inside verses: check).
- MT paragraph marks after 7 verses: 1:13 (S), 2:9 (P), 2:12 (P), 2:16 (S), 3:12 (S), 3:18 (S), 4:3 = MT 3:21 (P). Weighed, not obeyed.

## Versification zones

| WEB | MT |
|---|---|
| 1:1-3:18 | same |
| 4:1-6 | 3:19-24 |

The WEB chapter 4 break has no MT counterpart: the MT chapter runs on from 3:18 (setuma) into 3:19.

## Direct quotations

- The book is a series of disputations: Yahweh's claim, the hearers' quoted objection ("You say, 'How...?'"), and the answer. WEB opens and closes double quotations across verses many times (see `Mal_work.txt`; footnote quotation marks are not text). Check every seam; flag any seam inside an open quotation with a continuation reason.

## Units (orientation, not a tiling)

Title 1:1; disputation 1 (love for Jacob, Edom) 1:2-5; 2 (priests despise the name) 1:6-2:9 (often 1:6-14 and 2:1-9); 3 (faithlessness, divorce) 2:10-16; 4 (where is the God of justice? messenger) 2:17-3:5; 5 (return; robbing God) 3:6-12; 6 (harsh words; book of remembrance; the day) 3:13-4:3; closing appendices 4:4 (Moses) and 4:5-6 (Elijah).

## Known hard seams

- 1:1/1:2, 1:5/1:6, 1:14/2:1, 2:9/2:10, 2:16/2:17, 2:17/3:1 (2:17 belongs to what follows?), 3:5/3:6, 3:12/3:13, 3:18/4:1 (WEB chapter break, no MT break), 4:3/4:4, 4:4/4:5.

## Rules carried

- No chunk may end inside an English sentence, Hebrew clause or direct quotation unless flagged as a continuation with reason.
- Every claim carries a provenance tier. Verify every quotation and every "only/every/no/first" claim by lemma across the book without hiding related forms; pair Hebrew excerpts with exactly the WEB words that render them in every field; count tokens from 1 and say so.
- Calibrate confidence honestly in both directions.
- Check the first words of every next row for a dependent opening.
- Write each row so that a later disputes record can quote it: name the rival boundary, the evidence on each side, and what would change the decision.
