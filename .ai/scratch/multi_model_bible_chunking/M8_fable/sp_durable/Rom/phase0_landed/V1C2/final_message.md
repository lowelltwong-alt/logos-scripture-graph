# V1C2 (rom_review_tooling_check_v1c2_a1#e1, claude-opus-5-5, grader_fallback OW-25): V1 read against TB, by the text
Verdict: fit. I found no byte defect against TB's validator_change text. The concerns below go to for_fable_end_review.
Inputs: 19 pinned digests OK. The ledger matched exactly (no prefix case). OW-36 was read at lines 3412-3434.
Q1 by class: C1 (1)-(4), S6 (1)-(3), T, R (1)-(2) and A (1)-(3) are implemented with TB's conditions and severities.
  The tags are C1-PLAN-SEAM, C1-ROW-NO-CLOSURE, C8-READING-TIER and S6-F. N is not implemented, as TB's own "once the tag vocabulary is confirmed" allows.
Q2: NEGATOR equals TB's 9 words, and the clause unit is the existing CLAUSE split, as TB names it. A negated closure word CAN still count:
  - a semicolon list ("No listed closure kind stands before 11:7: doxology; amen; benediction") leaves 'amen;' un-negated;
  - negators TB does not list (doesn't, lacking, nothing) are not caught.
  Both come from TB's own design (probe.py), so they are for Fable.
Q3: the lines are read from the inventory (validator line 280, ngram7 attribution_lines, test ATTR/ATTR_EN), and none is typed.
  inventory greek == TB A-1 and english == TB A-3, byte-equal. ATTR_KEYS survives only in docstring words.
Q4: the installed->landed diffs map one-to-one onto diff_summary.json. V1 went past TB's words in four places, all disclosed or minor:
  - C1-R5 exempts any clause holding a negator ("plan's own seam, not a device onset" escapes);
  - T skips all-capital hits;
  - device_notes that hold only the licence line need no tier word (consistent with A-2);
  - C1 (2) is applied only at cal_no_onset parent starts.
Q5: the harness copy differs in exactly lines 134 and 148, each set to the landed digest. Nothing else differs.
Q6: V1 reads TB right. Under N-1 an onset tag 'near' that cites the row's own span is exactly TB's problem case.
  No pinned file defines the tags: WARRANT, onset:near and close:far get 0 hits in the strategy, the plan, both validators, both tests and the harness.
  BRIEF_W.template.md (sha 2a88cecd..., equal to the harness pin at its COPYSET) also has 0 hits. Its line 171-172 contract gives only "ref (disclosure) (TIER)".
  Its line 120 and strategy line 163 use 'far side' in the row-relative sense, and strategy line 57 uses the seam sense. The vocabulary is NOT confirmed.
Install note: harness line 1023 needs the real W1 rows to be GREEN, and V1 makes them RED (A-1). So the A sweep (or a harness lane) must precede install. I read this from the text only.
I ran no V1 or installed tool. measure.json counts are REPORTED, because the rows are not pinned to this lane.
No write outside OUT. No git, receipt or registry. I ran no listing and no glob.
