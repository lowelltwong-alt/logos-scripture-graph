LANE NC rev_p0_fix_confirm_nc_a1#e1 - FINAL
OVERALL VERDICT: NOT_CONFIRMED (2 DEFECTs stand, each with an EXACT correction verified on bytes)
FIX 1 ngram7 cure: NOT_CONFIRMED on NC-D2 only. The cure in the base spec and the installed tool is right on every check.
FIX 2 pin guard: NOT_CONFIRMED on NC-D1.
Re-stage: adapter --stage exit 0, residual 0; 14 of 14 staged tools equal their installed pins; ngram7.py byte-equal.
Diffs: base spec 1 hunk (3 SUBS entries); ngram7 3 hunks; generator 2 hunks; TOOLKIT.md 2 lines (229, 233); guard 6 hunks. 0 changes outside the fixes.
W0B text: run-time read, fail closed, exact, case-sensitive, segment break, both lines, matching order - all met.
ngram7 fixtures: 24 fixtures in 26 files, 289 rows; wanted = got on 24 of 24 (cured and pre-cure). 5 gram-set invariants hold. 7 of 7 fail-closed cases error with no status.
Attribution equality: section 3 holds each inventory line once, byte for byte. Section 8 rule 2 is the travel-with-quotation rule.
Guard selftests: fixed 32/32 GREEN, pre-fix 29/29 GREEN. Own vectors: 33; wanted = got on 30; 3 wrong (A20, A21, A23).
NC-D1 (guard, substantive): a FOLDER target OUTSIDE SP (M8, M8/greek_substrate/tools) still reads CLEAR with a file pinned under it.
  Correction: one find/replace at line 234 of SP\campaign\_inflight_pin_guard.py; patched copy: selftest 32/32, my 33 vectors all as wanted.
NC-D2 (generator, minor): need() reads 3 facts; the ngram7 row also states exact, case-sensitive and error-if-absent, which need() does not read.
  Correction: one line for one line in SP\Rev\tools\gen_toolkit_rev.py (line 328); TOOLKIT.md should not change (INFERRED; generator not run).
For Fable end review: a whitespace-only attribution value blinds the gate (measured; needs a changed inventory); error exit code equals RED's.
DEFECT count: 2. Pins: 58 of 58 matched. Tool calls: 29 of about 45.
sha256 fix_confirm_nc.json: 757b58822a54c48eca828aabd6377b70a2221611b112eda9a133eea0a481f030
I ran no listing and no glob (and no recursive search or existence check); every path was opened by its exact path.
