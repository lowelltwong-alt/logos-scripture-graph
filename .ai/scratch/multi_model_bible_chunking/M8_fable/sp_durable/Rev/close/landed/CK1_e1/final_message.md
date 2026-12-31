# CK1 (rev_close_kit_build_ck1_a1#e1, claude-opus-5-5): Revelation close kit port

- Inputs: 54/54 pins matched; brief and contract digests verified.
- Built in OUT/install (10 files): close table seed, lane_params with lane_models, revised close spec, close builder,
  close recorder and template (each lane's own model), support-sample, close-evidence and merged-params generators, merged addendum.
- Models: D1, D2, MERGED_B claude-opus-5-5; D3, D5, MERGED_A claude-fable-5-2. Dry briefs D1, D2, D3, D5 each name their model;
  brief pin check MATCH and launch-message check MATCH (with --lane-model) on all four.
- Every generator run twice: byte-identical (10 of 10).
- Refusals: 8 of 8 cases refused as expected, plus a positive control.
- Closer dry run on the mirror: 68 gates, 27 unmet; each has its step in report.json, and the two lane-A model gates are listed
  for step 16 (the orchestrator's per-lane model change).
- BLOCKING: the pinned suite report says web_quotes FLAGS (5); no step of the kit meets 'WEB quote fidelity GREEN'.
- Shared tool: additive patch to make_merged_lanes.py (lane roles per lane); Romans output identical old vs new; Revelation rows
  name their own models. _close_book.py and the carrier were not touched.
- Close spec: 'one model family: one voice (OW-19)' replaced per OW-44 point 1; LANES filled. The orchestrator decides.
- Decisions waiting: 12 (report.json). Not checked: 7 items (report.json).
- E-19: no listing, no glob, no directory given to any tool. Wrote only in OUT; no git, no receipt, no registry, nothing deleted.
- Files: OUT/INSTALL_PLAN.md, OUT/report.json, OUT/install/..., OUT/shared_tool_patches/..., OUT/work/proof_results.json.
