# CK1C1 (rev_close_kit_check_ck1c1_a1, claude-fable-5-2): blind check of the Revelation close-kit port

- Overall: **accept_with_fixes**. 85 of 85 pinned inputs matched; brief and contract digests verified.
- F1 high: `append_close_row_rev.py` completion row lacks `tool_uses` and `tokens_notification_unit`; the shared
  `land_merged_lanes.py` line 93 reads both, so step 12 stops with a KeyError on a create-only receipts row (MEASURED in the mirror).
- F2 medium: the builder's own other-book list leaves out Mark, Acts, Job and Ruth; a brief naming them is not refused (MEASURED).
- F3 medium: shared `task_MERGED.md` lines 52-54 tell both merged lanes `grader_role` is `grader_fallback (OW-25)`; the
  Revelation addendum does not replace it, so lane A (Fable) would record a role OW-42 superseded.
- F4 medium: INSTALL_PLAN names no step that files `Rev/review/MERGED_<L>_result.json`, which step 12's tool reads.
- F5 medium: INSTALL_PLAN step 16 is out of date. The closer on disk (0c84ae72) already reads a per-lane model map; the
  close spec still points at `grader_models.v3.json`, which has none, so lane A's two model gates would stay unmet.
- Low: F6 template drops "other models' directories"; F7 three sentences name another book (E-65); F8 D3's launch
  sentence is hand-composed (OW-43 1a, disclosed by CK1); F9 no decision-trail question; F10 `--method-version <N>`
  unspecified; F11 model ids as literals in two generators' texts.
- Per file: accept 5 (close table, lane params, close spec, evidence and merged generators) and the shared patch;
  fix 5 (template, builder, recorder, addendum, support-sample wording) and INSTALL_PLAN.
- Lane models as found equal the ruling: D1, D2, MERGED_B claude-opus-5-5; D3, D5, MERGED_A claude-fable-5-2.
- Mirror: every generator twice byte-identical; four dry briefs MATCH on pins and launch check, each on its own model;
  closer dry run 68 gates, 27 unmet, the same 27 the closer gave CK1 (its other two were inferred, not emitted).
- Refusals: 14 of 14 refused as expected; 4 positive controls accepted (two of them real recorder writes, mirror only).
- Authority quotes: 6 of 6 match their ledger lines; none is carried into an install file.
- Not checked: MERGED briefs, the patched make_merged_lanes run, the non-dry builder path, the end packet (check.json).
- E-19: I ran no listing and no glob; every Read and Grep named one exact file. Wrote only in OUT; no git, no receipt
  on SP, no registry, nothing deleted.
