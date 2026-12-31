# The second round of corrections to the Acts decision record

The record before: `Acts/disputes.json.pre_86eb0397d3a8` (also kept as `Acts/decision_trail/disputes.as_read.v4.json`).
The record after: digest starts 26bc55159f2a. The answers: `Acts/decision_trail/record_answers.v2.json`.

What went in:

1. 69 findings of the last record reader (K34) and the four prose readers (V1 to V4), each in the reader's own words.
   The findings of V1 and V2 in parts 3 and 4 are left out: those parts were set aside (ruling R268, point 3) and read again by V3 and V4.
2. 13 joins of two sentences into one, in 11 stories. A reader's fix had split a sentence there and the story went over the limit of 8 sentences.
3. One standard line in `listed_because` in seven entries (ruling R268, point 1): 012, 036, 048, 050, 051, 053 and 152.
4. Six wordings of the outside wording check (E1, `Acts/review/record_check/edit_v1/E1/`). In these six places the text is no longer only the
   prose reader's wording: E1's words stand on top of it. The answers file names both.

In 046 and 131, as in 028, the wording of an end-review item was changed in the entry only. The routed files keep the older wording.

Files: `findings.json` (the 69 findings), `plan2.json` (joins, the wording check, the seven entries), `apply_second.py` (makes the record and the
answers), `verify2.py` (an independent word-by-word check), `mk_edit_check.py`, `mk_edit_brief.py` and `land_edit_check.py` (the wording check),
`who.py` (which finding touched a text), and the three outputs `ap_E1.txt`, `verify2_E1.txt` and `staged_E1.txt`.
No row and no passage break changed.
