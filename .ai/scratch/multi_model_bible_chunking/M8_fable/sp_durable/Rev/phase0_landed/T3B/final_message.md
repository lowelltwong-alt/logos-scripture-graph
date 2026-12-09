# Lane T3B (rev_p0_t3_ruling_t3b_a1#e1) - Fable BOSS ruling on lane T3 (OW-42)
RULING: ACCEPT_WITH_CORRECTIONS. Install after 5 exact find-and-replace corrections to spec_t3.py; no fix-up round for install.
Items: 15. UPHELD 6, DISMISSED 4, ROUTED_TO_END_REVIEW 5. 47 of 47 pinned digests matched.
C1 (T3A2 D1): restore the span-scoped SBL absence vector at 7:5-8, plus my two regression vectors for C5.
C2 (T3A2 D2): the letters_nfc docstring: a run may span U+037E at SBLGNT 15:4 (re-measured); a U+003B copy is a defect, never fixed.
C3a, C3b (T3A2 D3): the two SBL_ABSENT/WEB_EMPTY KEEP reasons say what the test does (no staged byte changes).
C5 (T3A1 D1, a logic change of mine): rule 2 counts a verse number only in prose, outside the span string and the refs tail.
  Measured: on the landed tool rows K05 and S9 pass GREEN and the refs tail alone discloses 1:4 and 1:8; corrected, all are flagged, controls pass.
Corrected copy: spec sha256 ad4355aa4ab04a4d; stage residual 0; selftest 32/32; test 1020/1020 (855 vectors); brief_vs_suite PASS.
Expected staged sha256/16: check_marks e9733871068020da, normalizer c77b97343afc07f8, suite d3c6a7db5e46a091 (unchanged), test ac61092ac44e9f67.
Routed to the end review, each with a writer-brief binding: majuscule/minuscule false RED, narrow denial vocabulary, '3.5' read as 3:5, begins-at-2:1 ambiguity, T3's 5 class items.
I11 (T3A2 J1): a named absence at bare 12:18 or past 22:21 passes, and none of the 10 present suite members flags a bare 12:18 (measured).
  UPHELD with a CONDITIONAL rework before the first writer wave: run suite\j1_deferred_rows.jsonl when citation_sweep lands; a fix-up only if a row passes.
Suite member list: FIT. 11 members; citation_sweep pending, dead and HARD RED until its lane lands (deferred, does not block).
Check lanes: both did what their briefs asked. Gaps: neither saw the refs-tail leak or asked whether another member covers J1 (both closed by me);
  T3A2's 'only J1 lets a wrong claim pass' overreached its method. Named, not closed: other row fields that name a seam verse; K1/K2 must take C5.
Not verified: spec lines 87-391 as raw text (read through effect and T3A2); citation_sweep; real rows; the audit transform.
t3_ruling_t3b.json sha256: 7c262b4ecd9100e44c8f630527ad2c0267d491127fee4c982df2104ca14aefce
E-19: I ran no listing and no glob, no recursive search and no existence check; every path was opened by its exact name.
