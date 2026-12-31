X1R2C (claude-opus-5-5, blind confirmation lane), attempt rev_lexical_confirm_x1r2c_a1, execution #e1. VERDICT: CONFIRMED.
Inputs: the brief, the contract and all 12 pinned inputs match on disk; the staged LexicalIndex.xml matches its receipt row (size 1782592, sha256 8f7a605c...).
Tool: the round-2 and fixed tools differ in exactly two line hunks (94, 1043). Each B1/B2 old text occurs once in round 2 and zero times in the fixed tool, and each new text the reverse. Replacing each once in the round-2 bytes gives the fixed bytes exactly (+118 B = 55 + 63).
Builds (OUT copy, sha256 152665...): build1 and build2 are byte-equal. Words and lemmas are byte-equal to round 2. The manifest is byte-equal to the pinned X1R2F manifest (307139...).
Manifest vs round 2, 3 JSON paths: $.built_by.tool_sha256 (the tool changed), $.keys.K_HEB_LEXINDEX_DIGITS (B1 span only) and $.scope_limits[11] (B2 span only).
Selftests: strict FAILs, 27/28 checks pass. Its one failed check is the set A undecoded-codes check (HEB, N-NPM-S; 18 tokens). The declared run (with those two codes accepted) PASSes 28/28.
Census, 10221 xref elements: 922 have no strong attribute. Of the strong values, 9291 are digits only, 8 letters only (single letters), 0 digits with letters and 0 other. 1157 xref elements carry aug, all of them with digits-only strong values.
The old texts were false: 8 strong values are letters. The new B1 and B2 texts are true of the file and of the code. Line 445 indexes only str.isdigit() values, and lines 713-714 join only isdigit values equal to the number. No value is a non-ASCII digit. Lines 443 and 445 read the same 10221 xref elements as a full XML parse.
Sibling audit: neither the fixed tool nor the new manifest still contains "holds digits only" or "holds no letter". Line 92 ("equals n (digits only)") states the join condition, not a universal about the file.
Inferred, not executed: the strict FAIL is a property of the data, not of B1/B2, because the fixes change only two string constants and the products are byte-equal to round 2. I did not run the round-2 tool.
Not verified by me: the set-F receipt and its files (not pinned in the brief). The tool checked them itself (selftest check 0: 65 files, 0 bad).
E-19: I ran no listing, no glob, no existence check and no directory-path Grep or Read. Every call used one exact file path. I never created the --home folder.
Wrote only in OUT; no git, receipt, registry, ledger, network or SP\Rom access. Details: confirm_x1r2c.json, tool_diff.json, compare.json, census.json, selftests_summary.json, delta_01/02.
