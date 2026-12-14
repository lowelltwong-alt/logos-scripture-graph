# Nahum book strategy (lean v1, lane B)

Task T856. Process: `LEAN_BOOK_PROCESS.v1.md` (seventh lane B book). Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written by claude-opus-5-5 as the lane B orchestrator. Planning record only: the writer decides every boundary.

## Inputs (MEASURED, `sp_durable/Nah/_build_inputs_nah.py`)

- WEB: `data/raw/bible/eng-web/usfm/eng-web_usfm.zip`, file `35-NAMeng-web.usfm` (read-only). 3 chapters, **47 verses**.
- MT: OSHB/WLC 4.20, `Nah.xml`. 47 verses.
- WEB layout: no poetry markers at all in this file; 11 `\p` paragraphs, before WEB 1:1, 1:12, 1:14, 1:15, 2:1, 2:2, 2:3, 3:1, 3:8, 3:14, 3:18.
  WEB paragraphing is therefore the only English layout signal; the Hebrew is poetry throughout, so colon integrity must be checked on the MT.
- MT paragraph marks after 3 verses (WEB numbering): 1:11 (setuma), 1:14 (petuha), 2:13 (MT 2:14, setuma). Weighed, not obeyed (method §6).

## Versification zones

| WEB | MT |
|---|---|
| 1:1-14 | same |
| 1:15 | 2:1 |
| 2:1-13 | 2:2-14 |
| 3:1-19 | same |

The 1:15 shift sits on a candidate seam: does WEB 1:15 ("Behold, on the mountains the feet of him who brings good news") close the Judah oracles of chapter 1 or open the assault on Nineveh (MT places it at 2:1)?

## Units (orientation, not a tiling)

1. Superscription 1:1; theophany hymn 1:2-8 (partial acrostic, alef to kaf); disputation and alternating words to Nineveh and Judah 1:9-15.
2. The assault on Nineveh 2:1-10 (attacker, defenders, fall, plunder); the lions' den taunt 2:11-12; "Behold, I am against you" 2:13.
3. Woe on the city of blood 3:1-7; comparison with Thebes 3:8-13; ironic call to prepare for siege 3:14-17; dirge for the king of Assyria 3:18-19.

## Known hard seams

- 1:1/1:2, 1:8/1:9 (end of acrostic), the alternating addressees 1:11-14, 1:14/1:15 and the WEB/MT 1:15 shift, 1:15/2:1, 2:2 (restoration of Jacob inside the assault).
- 2:10/2:11, 2:12/2:13, 2:13/3:1 (two "I am against you" formulas, 2:13 and 3:5).
- 3:7/3:8, 3:13/3:14, 3:17/3:18.

## Rules carried

- No chunk may end inside an English sentence or Hebrew colon unless flagged as a continuation.
- Every claim carries a provenance tier (method §18). Verify every quotation and every "only/every/no" claim (Micah's review caught an "only woe" overstatement).
- Row fields follow lane A's format as aligned at Obadiah (`continuation`, `writer_model` present).
- Calibrate confidence conservatively (batch audit 1): "high" only with strong signals and no serious rival.
