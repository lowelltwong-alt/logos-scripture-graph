# LXB: Hebrews lexical tool copy - verdict `not_fit` (two text corrections away from fit)
Candidate 577ecdb697cf82ce24db3c060dcc211d377ce478cb2d64b4f77e7247234625be. Execution heb_lexical_check_lxb_a1#e1, claude-opus-5-5.
DEFECTs by item: item 5: 1 (LXB-D1); item 6: 1 (LXB-D2); items 1, 2, 3, 4, 7, 8, 9: 0.
- LXB-D1: the manifest pairs this copy's digest with Revelation's attempt rev_lexical_revise_x1r2_a1#e1 and never says a generator wrote it and added ROW and LINK. Exact correction given.
- LXB-D2: the manifest says unlinked set B words are counted under their own lemma. 33 lemmas (59 tokens) are counted nowhere, so Melchizedek shows "NT set B total 0" beside 8 SBLGNT uses in Hebrews. Exact correction given.
What passed: two identical builds (9,922 word rows, 1,054 lemma rows); every token has its row; all 1,044 Abbott-Smith links carry the right tier (1,039 REPORTED, 5 INFERRED); 61 of 61 sampled rows trace to source; all Hebrews counts match under the tool's rules; every recounted manifest figure is Hebrews' own.
Strict selftest: exit 1. 26 of 27 checks pass; the failure is the three undecoded codes.
- HEB (9:4, 13:21, 13:25): declare. TEGMC line 8363 does name it ("HEB, KJV") but decodes nothing.
- COND-K (12:20): declare. No line, and the suffix rule has no peer codes.
- N-APN-S (12:16): declare. No line, and the suffix rule has no peer codes.
All 5 rows are null and UNRESOLVED. The install receipt needs Hebrews' own declaration of all three; D1 is a Revelation ruling.
Not verified: New Testament counts outside Hebrews; values against the raw TBESG, TBESH, LSJ, BDB, LexicalIndex and README files.
lexical_review_lxb.json sha256: 3fa6ef20e3a107a7b0ed004b0eafecb923b789fa9480978562b88ee00615c430
I ran no listing and no glob.
