## E-NEXT (2026-12-09) - ORCHESTRATOR WRITES NOT GATED ON WHAT THEY TOUCH: AN UNREAD GUARD VERDICT AND A TEST RUN IN PLACE

**What happened (MEASURED; `sp_durable/Rev/freeze/CYCLE_STATE.md`, sections 18:46:59Z and 19:09:54Z).**
- **Ungated install.** The command that installed the original-language layer at `sp_durable/Rev/lexical/` printed the
  pin guard's verdicts through an inline parser that turned every result into GUARD_ERROR (28 of 28 runs) and did not
  gate the install on them. The install ran with no CLEAR verdict read. Afterwards the guard read CLEAR for all seven
  live books on all five installed files (35 runs); every write had been create-only into a new folder.
- **A test that writes.** After each tooling install, the orchestrator ran the installed review harness
  `sp_durable/Rev/review/_test_review_tooling_rev.py` in place as a routine test. The harness takes its working root
  from its own folder, so it created `sp_durable/Rev/work/` and `sp_durable/Rev/mirror/` (164 files, untracked and not
  ignored) and rewrote the installed `harness_result.json` at 18:37:40Z while lane R2 had that file pinned. Lane R2A2
  found the digest drift (its finding F3); the orchestrator traced it.

**Impact.** Observed: none found. R2 verified its pins at its start and reported no mismatch; no lane result rests on
the rewritten file's content (INFERRED from the lanes' reports); the stray folders were moved out before any commit.
Counterfactual: medium-high. The same patterns on an existing shared file would replace a file an in-flight lane of
another book pins, which is the exact harm the pin guard exists to stop, and a stray folder could enter a commit.

**Root cause.** Two forms of one habit: the orchestrator guarded only the files it meant to change, and treated a
printed verdict or a test as harmless. It never read where the test writes, and the guard's verdict was shown, not
enforced.

**Controls (MEASURED; orchestrator scratch rev_p0).**
- `guard_all.py` runs the pin guard for every live book and every target and exits 2 unless every run parses and reads
  CLEAR. Its tests: an unparseable guard exits 2, a PINNED verdict exits 2, the real install targets and a new target
  exit 0. Every shared write is chained `guard_all.py TARGETS && write`.
- The installed review harness runs only from a fresh scratch copy (first used at block 29: all arms passed, nothing
  written under SP).
- Lane R2R (fix-up round 1 of the word-study extract) makes the harness refuse to run from under `sp_durable`, with a
  test arm.
- Containment: the two stray folders were moved to scratch evidence with a 164-line digest listing.
