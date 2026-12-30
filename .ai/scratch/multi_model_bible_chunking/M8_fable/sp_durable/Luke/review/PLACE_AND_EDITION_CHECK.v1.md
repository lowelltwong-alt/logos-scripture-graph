# Lists of places, counts, and statements about the two Greek editions: the check of all 148 rows (R55, 2026-12-21)

Rows checked: close/rows_final.v1.jsonl dc0814822d17, every field but the ids. Text and words: lexical/luke_words.v1.jsonl (RP and SBLGNT apart).
Scripts: check_place_lists.py, check_place_lists_rest.py, check_edition_claims.py, places.py (one word's places), check_mark_claims.py (earlier).
Who read: the orchestrator (Opus), beside the measured places. Tier: MEASURED where a script compared; the choice of what a sentence claims is a reading.

| Group | Statements | How settled | Wrong |
|---|---|---|---|
| Word named by Strong's number | 251 | 148 by rule, 103 read beside the measured places | 0 false; 077 loose |
| Greek quoted | 69 | read beside the places of the words in both editions | 0 |
| Named in English only | 397 | all read; most place an event and make no claim about a word; those that do were looked up | 2 false (062, 123); 005 incomplete |
| Comparison of the two editions | 240 | 11 by rule, 229 read beside the word-by-word difference | 0 |
| Greek quoted as RP's or SBLGNT's | every quotation in the 730 sentences that name an edition | by script | 0 |
| Claims that a paragraph mark or sign does not stand, or which is next, outside 9:1-18:30 | 85 | read against pmarks_Luke.json | 0 (the 33 inside 9:1-18:30 were read on 2026-12-14) |

## Wrong or incomplete, and what each argues for
1. **M8-Luke-123 (21:29-36), strongest_rejected_alternative. FALSE.** Says the command to take care stands at 12:1, 17:3 and 21:34. G4337 stands at 12:1, 17:3, 20:46 and 21:34 in
   both editions. BOUNDARY: used AGAINST a cut at 21:33/21:34. At 12:1 and at 20:46 the command opens a speech the narrator has just introduced; at 17:3 it falls inside one. The row names
   only 17:3 of these. (The pair "take care ... to yourselves" does stand at 12:1, 17:3 and 21:34 only.)
2. **M8-Luke-062 (10:17-20), boundary_rationale. FALSE.** Says both verses share the word for joy. 10:17 has G5479, 10:20 has G5463 twice. BOUNDARY: used FOR ending the unit at 10:20
   (the answer takes up the report). What is left true: G5293, being subject, stands at both; the joy words are cognates.
3. **M8-Luke-005 (1:39-45), strongest_rejected_alternative. INCOMPLETE.** Says Elizabeth's name stands "at 1:41 and not again before 1:57". It also stands at 1:40, and twice at 1:41.
   BOUNDARY: used FOR the rival (1:39-56 whole): 1:56 needs the name from before the song. 1:40 changes nothing in that. First noted by Sonnet, sitting 1, inside a checked claim.
4. **M8-Luke-077 (12:35-40), strongest_rejected_alternative. LOOSE.** "The unknown hour (G5610) belongs to both" sides of 12:38/12:39. The word G5610 stands at 12:39 and 12:40 only; 12:38 has
   the watch (φυλακῇ). BOUNDARY: used AGAINST a cut inside the unit. The thought holds, the number does not show it.
