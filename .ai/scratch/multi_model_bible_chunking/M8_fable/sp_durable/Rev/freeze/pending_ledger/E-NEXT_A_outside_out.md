## E-NEXT (2026-12-09) - TWO REVELATION LANES WROTE OUTSIDE THEIR OUT FOLDER (A FOLDER-RELATIVE BACKGROUND JOB AND A /tmp WRITE)

**What happened (REPORTED by each lane, then MEASURED by the orchestrator; `sp_durable/Rev/freeze/CYCLE_STATE.md`, sections 18:04:56Z and
18:23:04Z).** Lane X1R2 (Opus build) wrote two digest files to `/tmp` and removed them. Lane X1R2A2 (Opus check) started
a background selftest job that ran in the shell's current folder, the owner's `03_World_View` checkout, not in its OUT;
the job wrote `run_st_strict.log` and `run_st_declared.log` there, and the lane removed them. The orchestrator checked
that both files were gone and that no other new file had appeared there. Both lanes disclosed the writes themselves.

**Impact.** Observed: none; every stray file was removed and nothing was committed. Counterfactual: medium. A
folder-relative job runs wherever the shell happens to be. In the M8 worktree that is a tree seven live sessions pin
and commit from: a stray file there could overwrite a pinned input or enter a checkpoint commit.

**Root cause.** The briefs said "Never write outside OUT" but did not say how a lane keeps that promise when a tool
runs a background job or writes a temporary file. The lanes relied on the shell's current folder.

**Owner decision.** Asked about prevention, the owner chose "M8 rule only (Recommended)" (AskUserQuestion, about
18:22Z, verbatim), not a global hook.

**Control.** Every Revelation brief generated from block 27 on carries a hard stop: every command uses absolute
paths, and a background job sets its own folder inside the job and never relies on the shell's current folder. From
block 29 on, the hard stop adds: never run a harness or test from its installed folder; copy it into OUT and run the
copy. The review templates gain it in the next review-tooling change (R3). Porting it to the shared brief tail is a
close-time method-change proposal.
