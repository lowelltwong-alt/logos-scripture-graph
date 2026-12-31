attempt_id: rev_review_tooling_boss_r3b_a1; execution_id: rev_review_tooling_boss_r3b_a1#e1; model claude-fable-5-2 (Fable BOSS on checks R3A1 and R3A2)
inputs: brief f97b0e2a and contract 4577a873 equal; 74/74 pins equal on disk, 0 CR bytes, at the start and again on resume (2026-12-14)
interrupted: stopped on the weekly Fable usage limit while my harness run was in flight; resumed 2026-12-14, same execution, nothing restarted
   before: U01 pins, U02 whole reads, U03 measures and byte fixes, U04 harness launched (it finished 2026-12-10T01:10Z); after: re-hash, U04 read, U05 ruling
checks: both say INSTALL_AFTER_FIXES and both find C1..C6 built as specified, with figures equal to lane R3's
RULING: INSTALL_WITH_BYTE_FIXES: R3's fourteen files, two boss byte fixes (ten exact replacements in seven files), harness_result.json from my run
F1 upheld at R3A1's scope (a DEFECT of the text BRIEF_R3 ordered, not of R3's build): every lane pins RUN tools at SP paths, not PB only;
   a lone copy of the writer-part validator fails rc 1 (MEASURED). Fix 1: one exception sentence inside the hard-stop paragraph, six templates + harness
R3A1 F3 upheld (OW-18): the LAYER RULES intro gave both rules to the owner; BRIEF_R3 ties only the parse rule to his answer. Fix 2: one sentence
R3A1 F2 / R3A2 F3 upheld as a NOTE only: 9,374 twin pairs give 18 with case, gender or number differing, 3 in Rev 5:6 (MEASURED); the extract suffices
other findings upheld as notes, no byte change: owner's two answers to a ledger entry; budgets; test limits; L1F rules; the strategy's morphology sentence
harness on the FIXED bytes (OUT\h\review, baseline = byte copies of the 14 installed files): rc 0, all_ok true, 33/33 arms, 682 runs, 97 refusing, 42.4 min
expected digests, all 14 in ruling_r3b.json: harness bf0cad00, L1 38ede92b, L2 56549f0a, PB 3ad1f336, FIXUP 70bc4199, RC 208968cb, L3 85631316, result 1d576473
procedure: 11 steps (baseline copy kept first; no extract re-made; round state read from receipts before any render; guard proof in place)
first L2/L2O launch: a one-part pilot; six things it must show before the other nine parts (briefs, launch, deliverables, end_review counts, tools, budget)
owner question (only if a part's round-1 ruling already landed on the old tooling): run round 1 again for it (recommended) or send it to PB2
not checked: R3's harness diff whole; the harness on the unfixed bytes (3 GREEN runs REPORTED); unit_02's file; round state; my two fix sentences by a second lane
e19_selfreport: I ran no listing and no glob, no recursive search and no existence test; every call named one exact file path; writes only in OUT
tool calls: 45 (budget about 40; 11 went to waiting on the 42-minute harness run, 3 to the resume check); deliverable: ruling_r3b.json beside this file
limit: accountable work summary; not chain of thought and not independent proof
