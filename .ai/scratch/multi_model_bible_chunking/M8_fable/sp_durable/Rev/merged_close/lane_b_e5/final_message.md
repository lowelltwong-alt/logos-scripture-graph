Lane B's verdicts have two readers: claude-opus-5-5 for everything graded at a4, and claude-opus-5-6 for item 21 alone and what follows from it.

# MERGED_B5 (lane B, claude-opus-5-6 on item 21): Revelation merged close, a5 narrow re-check

- Corpus rows_v1_final.jsonl sha256 48d84041839aa4b1... (pinned, unchanged since a3). All 93 pins matched before, during and after.
- Role: blind merged-close lane, one of a Fable and Opus pair (OW-44 point 1). No fallback or downgrade recorded.

## Verdicts
- postcheck: **fit_to_assemble**, blocking []. Residuals: 5 low, all tier or wording (campaign-end review).
- items 20-23: item_20 **true**, item_21 **true** (a5), item_22 **true** (feed c3051840a8d2...), item_23 **true**.
- final_check: **fit_to_close** (a5): fit on the evidence read, with the transcript audit owed and the campaign-end review deferred. No high or medium residual stands. One named question, NQ-6, is classed close_blocker (a4): the close-evidence pin and the next book, inputs of the close act and no defect.

## Item 21 at a5
- `gen_method_v11.py --check`: MATCH. Checker on a copy: 13/13, equal to the shipped record. Selftest: PASS, 6 of 6 tampers caught.
- The cure: one line of the generator now names the kept list v11 was written from (284 items). v11 is byte-unchanged. Its 284 is true as dated; 298 are in force. Two low residuals.
- The seven changes, if run, would have prevented or caught earlier what this book shows, except Rev-P06, which mostly describes. All are untried, and Rev-P07 needs a measure nobody has defined yet.
- The checker cannot tell a false figure from a true one: with one planted in the pinned adjudication record it still gave 13/13.
- Limits: only item 21 was read again. Outside this section, the title and the item_21 and final_check lines, the text below and above is a4's and speaks of a4.
- a5 ran no listing and no glob; its self-report and disclosures are in MERGED_B5_result.json.

## Cured since a3
- Scholar record: revision counts 95/95 (63 = 63), landed ids 72/72, WBQ2 notes on all 6 L3 findings; gen IDENTICAL, checker 20/20.
- Receipt: carrier v5 statements (digests equal), no one-fallback text, lane A fable-5-2 / lane B opus-5-5.
- Crosswalk source = joined file (063cd23d); 95/95 resolve.

## Checks
- 1886 quotations, 0 flags. Marks and references 0 flags. Tiling contiguous. Edge warrants 0 off.
- Last rung rebuilt 95/95. 157/157 changes in the final rows.
- Atlas: gen MATCH, checker PASS (24/16 tampers), selftest PASS. Proposals: gen MATCH, 7 adopted texts in v11 byte for byte, log before/after shas match.
- Lane-view dry report: 79 kept, 26 left out, 3 unmet. All 3 are the close-evidence pin (items 1, 14, 16, 18, 19, 25) or --next-book, i.e. close-act inputs.
- NQ-10: W5-001 confirmed; W5-002 confirmed.

## Standing
- Transcript audit: **OWED, NOT MET** (171 attempts, 0 transcripts, 0 bytes audited, reconcile NOT_RUN).
- Campaign-end Fable review: **DEFERRED** (OW-28; packet e093e7cb, 298 routed items).

## Self-report (E-19)
- I ran no listing and no glob. Every path I opened was an exact path. I opened no transcript or .output file. I wrote only in OUT; no git, receipt or registry.
- Disclosed: three Python calls without a script file (an empty here-document, `-` with /dev/null, `-c ""`). No code ran and nothing was written.
- Not run: the parity tool (path not in brief) and the validator suite (report read). The 14 boss-sourced routed items were not read (blindness).
