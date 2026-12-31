lane R2B2 (rev_review_tooling_boss_r2b2_a1#e1, Fable BOSS): ruling INSTALL, no byte fixes, no second fix-up round
inputs: brief and contract digests equal; 43/43 pins equal on disk, 0 CR bytes; installed SP\Rev\review is still lane R0's 13 files
my harness run (R2R's files copied to OUT, installed layer): 24/24 arms GREEN, every fail fixture refused, rc 0, 513 subprocess runs
my own rows (from the manifest's definitions, no R2R code): ten extract bodies byte-equal to R2R's tool, to R2RA1's and to R2RA2's; second make byte-equal
  layer: 19,730 word rows, 62 SBLGNT rows with contested_keys; 24 contested-only lemma rows (2,3,3,3,1,2,1,2,3,4); 0 keys without a lemma row; every word in one part
  R2R's ten real-plan digests rebuilt exactly by swapping the plan digest in the mirror headers (10/10): closes the checkers' one open limit
diff R2 -> R2R, read whole: builder one clause (C1); tool C1 only; harness C2, C3, C4 plus disclosed test support T1; three templates identical
findings ruled, 17: R2A2 F1 and F2 upheld and fixed (C1, A24); F3, F4, F5 upheld as notes, no byte change
  R2RA1 N1-N5, N7 upheld (notes); N6 and N8 dismissed; R2RA2 N1-N4 upheld (notes; T1 accepted as test support)
  no true disagreement between the lanes: FIXUP and RC differences come from fresh versus post-harness mirror state
install procedure, nine steps: preconditions (plan e343203b..., no in-flight lane pins the six replaced files); shared-check digest 6bee41d9...;
  keep lane R0's eleven baseline files BEFORE overwriting (the harness needs --baseline and refuses to run in place); copy seven files, verify digests;
  --guard-only in place must exit 3; make ten extracts (WRITTEN, then NOOP) at the ten digests in ruling_r2b2.json; one builder dry run per extract lane
later changes: layer, plan, witness or tool each make all ten extracts stale (header names every digest); the builder then refuses L2, PB, PB2, L1F until re-made
for the orchestrator: record F3's provenance and T1; pin the baseline and plan in later briefs; stale "10.8 to 17.7 MB" and a see_also sentence wait for the next builder change
open, not ruled: L1F lanes launched before this install ran without the extract
not checked: real plan file not opened (digest REPORTED by R2R, confirmed by the rebuild); FIXUP/RC renders and extra guard variants not re-measured; pins checked once
e19: I ran no listing and no glob, no recursive search, no existence test; wait loops grepped my own harness output file by exact path
writes only in OUT; no git, receipt, registry or ledger; nothing under SP\Rom opened; no network; lifecycle files not read (no git or worktree action)
files: final_message.md, ruling_r2b2.json, delta_01.json, inputs_verified.json, setup_report.json, boss_expected.json, boss_post.json, diffs\, scripts
