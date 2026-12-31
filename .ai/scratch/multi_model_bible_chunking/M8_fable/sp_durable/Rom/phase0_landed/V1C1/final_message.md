# Check lane V1C1 (rom_review_tooling_check_v1c1_a1#e1, claude-opus-5-5, grader_fallback OW-25): V1 by running
Verdict: NOT_FIT (one blocking defect, one minor). Inputs: 75 pinned digests all OK (ledger exact, no prefix case).
Step 1: V1 validator test in my mirror 95/95 PASS. The pre-V1 test file run against the V1 validator fails 19 of 69 old
cases; every failure traces to V1's stated fixture changes (row() default DECL_RAT, baseline 16:20 row, the 11:7 split),
so "5 old cases changed" understates how many old cases depend on changed fixtures (held, disclosed).
Step 2: my own fixtures (W1 1:10/1:13, W9 16:16/16:20, other fields): C1 neither/nor, C1-R5 (two phrasings), S6-C
(16:16 greeting), S6-E (16:20 retyped), R-5 (two fields/phrasings), A-1 (near copy; once in two fields) all caught with
TB's tag. Clean baseline GREEN; adding the English line or Greek plus the exact line once raises nothing new: GREEN, 0 new.
EVASIONS: "doesn't end on a doxology, amen, ..." passes C1 (GREEN); so do "Nothing like a doxology ..." and R-5's
"ascribed to its tradition".
Step 3: my counts equal measure.json part by part, tag by tag and row id by row id (0 differences; totals equal).
Step 4: ngram7 24 -> 16; the 8 gone grams all lie inside the attribution text; none new; no kept gram changed count.
Step 5 (BLOCKING, D1): reproduced the stop at line 1028. V1's finding is incomplete: a diagnostic copy shows 115 arms
before the stop with 6 FAIL, 4 of them earlier ("apply_part_ruling.py (unchanged) accepts PBB's ruling on W6..W9",
validator RED). My W1 correction (TB's A sweep + R-3 in the FIXUP fixture; after sha256 ed2d9fbb0e466b299d3c35e83fa8b2c877010a084c41fff2605d75f0931b27a0) clears the W1
arms, and the harness then stops at chain_rest "apply PB W2 failed" (C1). W2, W7 and W9 need writer or span changes
(C1-R1 statements, S6-C/S6-E cuts) that no deterministic sweep makes, so no correction confined to the rulings' sweeps
keeps those arms honest: exact_correction null. Order: install V1 only with the post-FIXUP rows pinned in the harness.
D2 (minor): NEGATOR misses n't; exact one-line fix measured: V1 test 95/95, real-row output unchanged on W1..W9.
No git, no receipt, no registry, no write outside OUT. I ran no listing and no glob.
