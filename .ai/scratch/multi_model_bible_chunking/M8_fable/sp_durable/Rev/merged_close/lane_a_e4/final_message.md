# MERGED_A4 (claude-fable-5-2) - Revelation merged close, lane A, last-pair re-check

Continued after one context compaction; no transcript opened; tool results from before it are written from my in-context summary and working files, not re-run (lane_meta continuation_statement). Corpus rows_v1_final.jsonl sha256 48d84041839aa4b11bfa61e03e057540505ebd15a43790ea0beb38f4ada825e7 = the pin = my a3 corpus. 93 pinned inputs, 0 mismatch, before and after. I ran no listing and no glob.

**Verdict 1, postcheck: fit_to_assemble.** No row changed. No factual byte error in any row; five low residuals, all tier or wording, carried from a3.
**Verdict 2, final check: not_fit**, on one ground (item 21). The stage-1 transcript audit is OWED, NOT MET; the campaign-end review is DEFERRED (OW-28).
**Verdict 3:** item 20 fit_to_accept, item 21 NOT fit, item 22 fit_to_accept, item 23 fit_to_accept. Feed sha256 c3051840a8d27833b9aa297edb9dcdaadbc3ba94921da51b37d9f7db855f1dce.

**The one medium residual (a factual byte error, not in the corpus):** the method record BIBLE_CHUNKING_METHOD.v11.md no longer reproduces. `gen_method_v11.py --check` exits 1 ("an input is not the bytes this generator pins": routed_items.v1.jsonl; pin ee226dca..., in force 53ece958...). The copied checker gives 12/13 (generated_deterministically FAIL) and its self-test fails. v11 line 16 prints 284 routed questions; the routed file holds 298. The shipped method_record_check.v11.json still says PASS and MATCH. RD-1's sentence that every record pinning or counting the routed file was generated again is not true of these three files. No gate of the lane view tests this.
Cure: set the generator's ROUTED_SHA to the digest in force, regenerate v11 and its check record, update v11's pins, one blind confirmation. I know of no other ground against fit_to_close.

High residuals: none. Named questions classed close_blocker: none.

Cured since a3, on my own measure: the receipt's weakness statement and fallback block (no fallback recorded for this pair; lanes named A claude-fable-5-2, B claude-opus-5-5; one reader per lane, transcript audit owed and one provider's family all still disclosed); the scholar record (revision-log counts 63 = 63 with no entry differing; 74 of 74 landed ids right; the six L3 findings now carry their WBQ2 rulings; changed lines all in classes 1 to 5); the crosswalk's source digest; the index line of W5-004; README numbers (772 open questions, 280 linkages, all agree).

RD-5: W1-001, W1-004, W1-007, W2-004, W6-006, W8-003 read whole: no factual byte error; three name an undelivered script beside MEASURED (tier or wording; the measures are true on my re-measure).
NQ-10: W5-001 and W5-002 confirmed again, read whole and blind.
Lane view of the dry report: 79 gates kept, 26 left out, 3 unmet (close-evidence pin, PENDING parameters, --next-book).

Limits: 10 rows read whole at a4; the rest of my row reading is a3's on identical bytes, with scripts over all 95 rows now (1886 quotations, 0 fail). 32 of the 84 J2 rows were never read whole by me. NQ-8, NQ-12, NQ-13 carried without a new count. One reader, one model family; the three verdicts share me. Close tool lines and parity tool not read or run. My own slips are in lane_meta e19_selfreport.
