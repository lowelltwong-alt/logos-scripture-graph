# Lane X1R2A1 (rev_lexical_check_x1r2a1_a1#e1, Fable blind delta check, round 2 of 2): final message

- Verdict: INSTALL_READY. 0 DEFECT, 1 CONCERN (wording, for fable_end_review under OW-40), 7 NOTE.
- Inputs: brief and contract digests equal; 18 of 18 pinned inputs equal disk; 65 of 65 staged files equal their receipt (MEASURED).
- Rebuild: one build of the mirror tool gives words 18be8aac..., lemmas 7fb2192d..., manifest bf17db1a..., each equal to the landed digest. Strict selftest FAIL on the undecoded-code check only (28 checks); declared selftest (HEB, N-NPM-S) PASS (28 checks); the selftests' own builds give the same three digests.
- S1 made as ruled, test holds: 20 items, 19 numbers, 43 rows, per item [1x10, 2x4, 3x2, 4x2, 5, 6]; stored rows equal my own uStrong scan of TBESH in file order for 20 of 20; exactly one dStrong-true row per item; all REPORTED by K_HEB_USTRONG_TBESH with src; 1411 and 20 by key.
- S2 holds: letter_not_in_tbesh 0 bytes in the three products; no_tbesh_row 0; new flag 0.
- S3 holds: 1595 elements, 0 without link; 60 under lettered keys, all INFERRED by K_HEB_LEXINDEX_DIGITS; distinct pairs upper no_aug 17, upper other 4, lower same 17, lower other 19. My recomputation of xref_aug and aug_relation from LexicalIndex.xml differs on 0; no entry dropped (1338 of 1338 keys store exactly my scan's entries).
- S4 holds: manifest keys equal the tool's KEYS; two keys declared with inputs; hebrew_bridge counts equal mine; one scope limit on the digits-only link.
- S5 holds over all 35 rows with a lettered key: 60 LexicalIndex and 60 BDB header lines show INFERRED and aug_relation, 0 name K_HEB_STRONG; 43 uStrong rows show key and the dStrong flag.
- S6 holds (three new checks present and PASS; R14 walk PASS). S7 holds: record's X1R-to-X1R2 name list equals my AST diff (10 changed, 2 added, 0 removed, no import change).
- S8 holds: words byte-equal to X1R's; 938 keys same in order; bytes before and after hebrew equal on 938 of 938 rows; every hebrew difference falls in an ordered class, 0 outside.
- Unordered changes: none found (tool line diff: every hunk sits in a name the record lists and serves S1-S7).
- CONCERN F1: manifest tiers.INFERRED text does not name K_HEB_LEXINDEX_DIGITS (60 elements); same as X1R2's own N1. Each element, the key text and the scope limit do state it.
- NOTES: four latent cases confirmed in code, 0 in Revelation (Romans must measure); whole-cell uStrong match (24 multi-token cells in TBESH, none with these numbers); selftest S6b does not test aug_relation; X1's row tested by proxy only (X1's product was not among my inputs).
- Romans: BOOKS holds the two digests at tier REPORTED, equal to X1R's table; audit hook on build and both selftests: 0 opens under any Rom folder, 0 in the M8 worktree. Staged ROM.csv and 66-Ro-morphgnt.txt are opened from the mirror's lexical_substrate (NT concordance), as before.
- Not checked: X1R manifest diff and X1-to-X1R name list (inputs not given); OW-18 ledger text; the user-level workspace lifecycle files (not read; no git, worktree or cleanup action; only the assigned OUT was created).
- E-19: I ran no listing and no glob, no recursive search and no existence test. No git, no receipt, no registry or ledger write, nothing written outside OUT, no network, nothing under SP\Rom opened.
