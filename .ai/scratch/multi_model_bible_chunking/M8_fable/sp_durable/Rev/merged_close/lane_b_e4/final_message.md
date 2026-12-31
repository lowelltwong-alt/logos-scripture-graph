# MERGED_B4 (lane B, claude-opus-5-5): Revelation merged close, a4 re-check

- Corpus rows_v1_final.jsonl sha256 48d84041839aa4b1... (pinned, unchanged since a3). All 93 pins matched before, during and after.
- Role: blind merged-close lane, one of a Fable and Opus pair (OW-44 point 1). No fallback or downgrade recorded.

## Verdicts
- postcheck: **fit_to_assemble**, blocking []. Residuals: 5 low, all tier or wording (campaign-end review).
- items 20-23: item_20 **true**, item_21 **false**, item_22 **true** (feed c3051840a8d2...), item_23 **true**.
- final_check: **not_fit**. One medium stands, on item 21.

## Why not_fit
- `gen_method_v11.py --check` FAILs: it pins routed_items ee226dca (284 items); the file in force is 53ece958 (298).
- v11 line 16 still says 284 open questions. The receipt preview says 298.
- The shipped method_record_check.v11.json says PASS 13/13; a run now gives 12/13 (generated_deterministically fails).
- RD-1 says every record that pins or counts the routed file was regenerated. That is not true of v11.
- Cure (OW-40): re-pin and regenerate v11 and its check record, or make the dated count name the bytes it counted; then one blind confirmation.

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
