# MERGED_A: John merged-verdict close, lane A (claude-opus-5-5, grader_fallback OW-25)

Verdicts:
- postcheck: fit_to_assemble. No blocking rows; 6 low residuals.
- final check: fit_to_close on the evidence I read. The stage-1 transcript audit is OWED, NOT MET (0 of 107 attempts have a transcript); the campaign-end architect review is DEFERRED (OW-28).
- items 20-23: all fit_to_accept, with reservations.

High or medium residuals: none.
Named questions classed close_blocker: none.

J1: 2 of 16 sampled LF-supported rows of John's rows_v1_final.jsonl defective (both low, neither touching the boundary), 0 LF-attributable.
J2: FIXUP-7 bytes match its 3 manifest changes exactly; final differs from fixup7 only by change_rule (459 diffs). Verdict match.
J3: 9 rows reviewed. W2-001, W2-004 and W3-002 changed and sound; 2 low defects (W2-002 wording, W3-001 referent tagged EXTRACTED).
Corpus sha256 4687702e3be91dc59265a7aab0dcfa11eba021d08b5451b4a5784845675478d6 matches the pin; 78/78 pins unchanged at lane end.

Low findings the owner should know:
- Scholar record prints e1's RETURN at 6 entries with no nearby supersession note (only in section 2).
- 38 quoted lines call WEB public domain; no pinned John file says so. Confirm WEB terms before publication.
- The carrier limit text and README still say close/feed appends are the owner's act (stale against OW-29/OW-37 point 3).
- The completion receipt preview is silent on OW-36 authority ending at this receipt.
- PR-11's list misses W8-002[0] and W8-014[0] of the same pilcrow class.
- The receipts file changed after the landing manifest was frozen (dry report).

Limits: one reader carries all three verdicts; all lanes are one model family (one voice). Items 2-12 were assessed from dry-report gates only. 1Cor shared-log bytes and PA.csv are unavailable.
E-19: I ran no directory listing and no shell glob. Disclosed slips: one Grep with a filename glob on my own OUT\work\dry; os.path.exists/isfile and makedirs inside OUT. I read no receipts and no transcript, and wrote only under OUT.
I was continued after a context compaction, from OUT\work\progress.json.
