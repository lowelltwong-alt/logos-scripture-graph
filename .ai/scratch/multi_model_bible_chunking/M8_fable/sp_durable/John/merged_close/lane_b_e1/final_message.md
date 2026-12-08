# MERGED_B - John merged-verdict close (john_merged_close_lane_b_a1#e1), claude-opus-5-5 as grader_fallback (OW-25)

Verdict 1, postcheck: fit_to_assemble. Blocking: none. Residuals: 4, all low (W8-002 and W8-014 pilcrow-as-agent signals not named by PR-11; W4-010/011 silent on WEB; W2-002 'frame').
Verdict 2, final check: fit_to_close over corpus sha 4687702e3be91dc59265a7aab0dcfa11eba021d08b5451b4a5784845675478d6, on the evidence this lane read. The stage-1 transcript audit is OWED, NOT MET (0 of 107 attempts retained a transcript). The campaign-end Fable review is DEFERRED (OW-28). This is not a Fable final check.
Verdict 3, items 20-23: all fit_to_accept true with reservations. Item 20: WEB terms unstated, and the 'outside the tree' note is stale. Item 21: the new controls are untried. Item 22: feed sha 002a5308df7f38c20645f641771785cc1257d05786ff8dcd2908a17d6cd6ca55, and 15 pairs are unruled (read per pair in NQ-1; none misleading). Item 23: a single same-family adjudicator.

J1, item 1: 0 of 16 sampled LF-supported rows defective, 0 LF-attributable (frame 79; tool --check MATCH).
J2, item 14: match. FIXUP-7 changed exactly 3 stated fields; final vs FIXUP-7 differs only in the change_rule fields (459 = 153 x 3).
J3, item 25: 9 rows reviewed, 0 defects. The changed rows W2-001, W2-004 and W3-002 are true on the witnesses, and their seams hold.
Close-gate assessment:
- DUE_AT_CLOSE_ACT: items 1, 14, 16, 18, 19, 25.
- DEFERRED_OW28_FABLE_END_REVIEW: items 10, 11, 12, 17 and addendum OW-28.
- OWED_TRANSCRIPT_AUDIT: item 13.
- No other unmet item.

High or medium residuals: none.
Named questions classed close_blocker: none.
debt_after_close: NQ-2. Lane quotes say 'World English Bible (public domain)', but no pinned file states WEB terms; settle before publication (owner's act).
Low or process notes:
- NQ-4: carrier/OW-28 append wording is stale against OW-37 point 3.
- NQ-5: the receipt is silent on post-close duties.
- NQ-12: 33 outputs have no bytes; the strategy-check and toolkit-review cures are unverifiable.
- NQ-11: stale e2 statement.
- Atlas: concern_type is labelled MEASURED, and a licence sentence sits in the M8-John-033 reason.

Limits:
- 39 of 153 rows read whole.
- One reader carries all three verdicts.
- Every lane is one model family (OW-19).
- METHOD_PROPOSER_BRIEF not read.
- The 5-hour-limit condition is not visible to me.
- READ_RECORD is PENDING; if it requires all rows read whole, this lane would not meet it.

E-19: I ran no listing and no glob, no existence check, and opened no receipts file or transcript. I wrote only under OUT.
Deviations:
- I opened the 1Cor adjudicated proposals file (named in the act record, not the brief) for the NQ-13 byte identity only.
- I used python -B -c for small inspections.
- I read back harness-persisted outputs of my own commands.
- I deleted one of my own scratch files.
