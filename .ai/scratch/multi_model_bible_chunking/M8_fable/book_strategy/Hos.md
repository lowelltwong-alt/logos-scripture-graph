# Hosea book strategy (lean v1, lane B)

Task T850. Process: `LEAN_BOOK_PROCESS.v1.md` (first lane B book). Method: `BIBLE_CHUNKING_METHOD.v8.md`.
Written by claude-opus-5-5 as the lane B orchestrator. Planning record only: it writes no rows and
fixes no boundary. The writer decides every boundary against the text.

## Inputs (MEASURED, `sp_durable/Hos/_build_inputs_hos.py`)

- WEB: `data/raw/bible/eng-web/usfm/eng-web_usfm.zip`, file `29-HOSeng-web.usfm` (read-only). 14 chapters, **197 verses**.
- MT: OSHB/WLC 4.20, `data/candidate/.../openscriptures_oshb/files/Hos.xml`. 197 verses.
- Working view: `sp_durable/Hos/Hos_work.txt`, one block per WEB verse: WEB layout marks before the verse
  (`¶p` paragraph, `¶q1` poetry line, `¶b` stanza break, `[chapter n]`), WEB text with footnotes as `[fn ...]`,
  the MT reference, the Hebrew text, and a `<<PETUHA פ>>` / `<<SETUMA ס>>` mark where the MT has one after the verse.
- WEB layout: 22 `\p` paragraph lines, 25 `\b` stanza breaks; almost all of 2:2-14:9 is set as poetry (`\q1`/`\q2`).
- MT has 20 paragraph marks (6 petuha, 14 setuma). Per method §6 these are a received layer, weighed, not obeyed.

## Versification zones (WEB spans are the row keys; MT refs go in evidence as `oshb:Hos.c.v`)

| WEB | MT |
|---|---|
| 1:1-9 | 1:1-9 |
| 1:10-11 | 2:1-2 |
| 2:1-23 | 2:3-25 |
| 3:1-11:11 | same |
| 11:12 | 12:1 |
| 12:1-14 | 12:2-15 |
| 13:1-15 | same |
| 13:16 | 14:1 |
| 14:1-9 | 14:2-10 |

Three of these shifts sit on candidate seams (1:9/1:10, 11:11/11:12, 13:15/13:16). A WEB chapter break is not
evidence; neither is an MT chapter break. Argue each from the text.

## Units (orientation, not a tiling)

1. Superscription 1:1.
2. Marriage and children narrative, 1:2-9 (prose); the reversal promise 1:10-2:1 (WEB) / 2:1-3 (MT).
3. Lawsuit against the mother 2:2-13 and the wilderness restoration 2:14-23, with "in that day" formulas (2:16, 2:18, 2:21).
4. Second sign-act, first-person report, 3:1-5 (prose).
5. Oracle collection 4:1-11:11: lawsuit 4:1-3; priests and cult 4:4-19; 5:1-7; the alarm 5:8 onward (5:8-15, 6:1-3 penitential song, the divine reply 6:4-);
   7:1-16; 8:1-14; 9:1-9; 9:10-17; 10:1-8; 10:9-15; 11:1-11.
6. Second collection 11:12-14:9: Jacob tradition 11:12-12:14; Ephraim's death 13:1-16; call to return and reply 14:1-8;
   wisdom colophon 14:9.

## Known hard seams for the writer and reviewer

- 1:9/1:10 and 2:1/2:2: where the reversal promise attaches (forward to 2:2 or back to 1:9).
- 2:13/2:14 ("Therefore, behold") and the "in that day" sub-units inside 2:14-23.
- 4:19/5:1, 5:7/5:8 (MT setuma after 5:7; the trumpet alarm opens), 5:15/6:1 (divine withdrawal answered by "Come, let's return").
- 6:11/7:1: WEB 6:11 ends "...when I restore the fortunes of my people" and 7:1 opens "When I would heal Israel";
  check for an open sentence end and a split clause.
- 7:16/8:1, 9:9/9:10 (MT setuma after 9:9), 10:8/10:9, 11:11/11:12 (MT chapter break), 13:16/14:1, 14:8/14:9.
- Speaker shifts between the prophet and Yahweh in the first person are frequent and are not by themselves boundaries.

## Rules carried

- No chunk may end inside an English sentence or a Hebrew poetic colon unless the row flags it as a continuation
  (`continuation` field plus the reason). `checks/lean_quality_check.py` reports open sentence ends.
- Every claim carries a provenance tier (method §18: EXTRACTED / MEASURED / INFERRED).
- Expected low-confidence regions: 5:8-6:6, 6:11-7:2, 11:12-12:14 (dense, abrupt transitions).
