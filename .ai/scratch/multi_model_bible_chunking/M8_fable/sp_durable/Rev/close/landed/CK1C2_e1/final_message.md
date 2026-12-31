# CK1C2 (rev_close_kit_check_ck1c2_a1, claude-opus-5-5): blind check of the CK1 close-kit port

- Inputs: 85/85 pins matched; brief and contract digests verified. Changed since CK1 ran: _close_book.py, _test_close_book_gates.py, build_launch.py, rev_phase0_attempt_receipts.jsonl.
- Overall: accept_with_fixes. 4 medium and 6 low findings; no high finding.
- F1 (medium): the close recorder's completion row drops tool_uses and tokens_notification_unit. land_merged_lanes.py line 93 reads both, so INSTALL_PLAN step 12 stops with a KeyError. MEASURED on the mirror with a real launch and completion.
- F2 (medium): the E-65 check in build_close_launch_rev.py misses Acts, Job, Mark and Ruth (Romans' list caught Job, Acts and Mark). MEASURED: a D3 brief naming any of them builds MATCH; one naming Hebrews is refused.
- F3 (medium): INSTALL_PLAN step 16 is stale. The installed closer already reads a per-lane carrier map ("grader_models.v4.json"), but the Revelation spec still names v3, which has no map. The step must be a spec change of CARRIER_REL, CARRIER_GEN_REL and CARRIER_FACTS.
- F4 (medium): J0 does not set aside task_MERGED.md lines 15 and 52-54 ("grader_role is grader_fallback (OW-25)"), so lane A gets contradictory orders.
- Low: D5 brief says "on the fallback model" (F5); a FORBIDDEN example was dropped (F6); Romans is named outside paths in two docstrings (F7); some model claims are not borne out by the receipts I read (F8); J1 hard-codes the 47-row frame (F9); SCR is a session scratchpad (F10).
- Lane models: as ruled in every file CK1 wrote. Dry briefs: D1 and D2 on claude-opus-5-5, D3 and D5 on claude-fable-5-2; each LANE-MODEL line and message sentence names its own model.
- Mirror: every generator byte-identical on a second run. set_spec_text gives CK1's spec (a42964288a73). Closer dry run: 68 gates, 27 unmet, the same 27 as CK1. The only unmet gate with no step is WEB quote fidelity (FLAGS, 5), as CK1 reported.
- Refusals: 9 cases refused as expected, plus 2 positive controls. Separately, 4 E-65 cases were not refused (F2).
- Authority quotes: all 6 match the ledger lines (3985, 3988, 3990, 4089, 4141, 4142); none is carried across from Romans.
- E-19: no listing, no glob, no directory given to any tool. One incidental absence result is disclosed in check.json. Wrote only in OUT; no git, no receipt, no registry, nothing deleted.
- Files: OUT/check.json, OUT/final_message.md, OUT/work/ (diffs, run logs, refusals.json, continuity.v1.json), OUT/mirror, OUT/dry, OUT/dry_close.
