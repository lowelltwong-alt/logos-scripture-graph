# Lane X1RB (rev_lexical_boss_x1rb_a1#e1, Fable boss): final message

- Install ruling: REVISE_ROUND_2. Nothing is installed at SP\Rev\lexical\ from the X1R bytes yet. One narrow revision lane (the last allowed, OW-40) makes changes S1 to S8 of ruling_x1rb.json; they touch only the Hebrew bridge of the lemmas product, the manifest and the tool.
- Inputs: brief digest equal; all 23 pinned inputs equal disk; staged TBESH and TBESG equal their receipt size and raw sha256 (MEASURED).
- R1 to R16: UPHELD as made, on two independent blind lanes that agree on every figure and both rebuilt the three products byte for byte (REPORTED x2; I did not re-run the tool).
- The two checkers disagree only on the Hebrew bridge. I measured it myself (measure1.py, measure2.py):
  - F1 UPHELD as DEFECT. All 20 upper-case lettered numbers (19 distinct, all named by TBESG's uStrong column) equal the uStrong cell of 1 to 6 TBESH rows (43 in all) and the dStrong identifier of exactly 1 row; 0 equal an eStrong. The product flags all 20 letter_not_in_tbesh and stores 0 TBESH rows; X1 stored a row for 18. The flag is false as worded, and X1R's record sentence about dStrong is wrong.
  - F2 UPHELD as DEFECT. The same 20 items are RESOLVED, REPORTED, K_HEB_STRONG while their only stored entries are reached by digits only: the same tier defect class X1B ruled in B-03 and B-17.
  - X1RA1-01 UPHELD as DEFECT (only the Fable lane saw it). Under 17 lower-case lettered keys sit 19 LexicalIndex entries (with 19 BDB entries) whose own aug attribute names another letter, unmarked; 4 more under 2 upper-case keys; 18 lemma rows hold one.
- Fix ordered: an exact key on TBESH's uStrong column for the 20 (no case mapping, every row kept, the dStrong row marked); every LexicalIndex link under a lettered key labelled INFERRED with the aug value copied and its relation to the key's letter stated; no entry dropped; the false flag removed.
- Meanwhile the review lenses may read the X1R products by their pinned digests for every Greek-side field (R1 to R11, R14 hold), and the Hebrew field except the 36 lettered keys (19 upper-case, 17 lower-case).
- Notes upheld with no change: the 7 unlinked-lemma rows rightly carry link_tier REPORTED; 9110 entry objects (not the predicted 8318); unlisted constants and coverage(); two tool inputs outside the pinned table; the set B per-book count differs from the row's own SBLGNT count on 48 rows.
- Owner questions: X1B's two stay open (the SBLGNT licence; Robinson's parsing key). None new.
- Cost choice noted, not re-ruled: Fable checks get narrow inputs; per-part boss rulings run in two batches (W1 to W5, W6 to W10).
- Not done: tool not run by me; revision_record, report, selftest results, receipt A-E and the three final messages were read by script or in part, not whole (listed in not_checked).
- E-19: I ran no listing and no glob, no recursive search and no existence test. No git, no receipt, no ledger or registry write, nothing written outside OUT, no network, nothing under SP\Rom opened.
