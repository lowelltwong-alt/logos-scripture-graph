lane R2RA2 (rev_review_tooling_check_r2ra2_a1#e1, claude-opus-5-5, blind Opus checker of fix-up R2R): verdict INSTALL
inputs: brief and contract digests equal; 39/39 pins equal on disk; layer install receipt names the on-disk words, lemmas and manifest digests
harness (my OUT copy, installed layer, --baseline = byte copies of R0's installed tooling at BRIEF_R2R's pins): 24/24 GREEN, all fail fixtures refused; rc=0 secs=1098
extracts: my own script (manifest G1: lexeme_keys + contested_keys) equals R2R's tool on all ten parts, body bytes and header; run 2 byte-equal
  contested-only lemma rows per part: W1 2, W2 3, W3 3, W4 3, W5 1, W6 2, W7 1, W8 2, W9 3, W10 4 = 24; coverage 19,730 words each in one part
diff vs R2: builder +2/-1 (C1 clause), tool +29/-5 (C1), harness +147/-18 (C2, C3, C4 and the disclosed T1 layer switch); templates identical
renders vs R2's builder: L1 10/10, L3 3/3, FIXUP 10/10, RC 10/10 byte-identical; L1F/L2/PB differ in rendered text only
in place: copy under OUT\sp_durable refused rc 3 (full args, --guard-only, 8.3 path, SP_DURABLE); control elsewhere ALLOWED; nothing written
R2A2: F1 yes, F2 yes, F3 prevented (C3), F4 no (no exposure on installed manifest), F5 still crashes W6 (pre-existing R0)
my findings: NOTE N1 T1 outside C1-C4 (needed by test 1); N2 stale '10.8 to 17.7 MB' (real 10.88-17.80); N3 baseline unpinned in my brief; N4 other shared files still pinned
e19: no listing, no glob, no recursive search, no existence test; exact paths only; sentinels I wrote were read back
writes only in OUT; no git, receipt, registry or ledger; nothing under SP\Rom opened; no network
files: check_r2ra2.json, delta_01.json, delta_02.json, work_r2ra2\*.json, extracts\run1|run2, tools\*.py
