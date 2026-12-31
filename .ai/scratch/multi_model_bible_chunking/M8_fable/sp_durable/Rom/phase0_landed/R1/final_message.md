# R1 final message (rom_review_tooling_r1_a1#e1, claude-opus-5-5, grader_fallback (OW-25))

STATUS: COMPLETED. No hard stop: all 71 pinned inputs at their digests (ledger exact, no prefix case); no pinned file modified.
DELIVERED in OUT: build_review_launch.py, append_review_launch_row.py, append_review_landing_row.py, install_review_output.py,
_test_review_tooling_rom.py (changed); BRIEF_TB.template.md, BRIEF_PBB.template.md, make_lexical_extract.py (new);
diff_summary.json; report.json. apply_part_ruling.py UNCHANGED: it checks a ruling's install row by path and digest only, and
PBB writes the PB schema at PB's path ruling_PB_<P>.json, so its four PBB rulings applied unchanged in the mirror.
PROOF: full harness in the mirror OUT\work\h\mirror\M8_fable: 103/103 arms OK, including all 58 R0 arms by name (R0 baseline
on the R0 tooling: 58/58). TB, PBB A and PBB B: dry and real builds, E-62 message check MATCH, brief pin check MATCH.
make_lexical_extract.py run twice: identical bytes (A and W1). PBB B: 4 rulings installed by ONE receipt append.
Harness pin of Rom/phase0_lanes/build_launch.py is b3a03246..., equal to the brief's pin; it already was, unchanged.
FINDINGS for the orchestrator:
- review_tooling_install_receipt.v1.json records installed_sha256 1ae2efa5... for _test_review_tooling_rom.py, but the brief's
  pin and the disk copy are 1702f131...: the receipt contradicts disk (not touched; no receipt written by me).
- PBB pins also COMMON, both owner answer files and apply_part_ruling.py (digest-only), beyond the brief's narrow list.
- PBB carries the strategy sections and plan facts VERBATIM; book_strategy_Rom.md and strategy_plan_Rom.json are not pinned.
- BB does not see the TB ruling, and a PB single-part re-rule does not get it: flagged for Fable.
- E-65 is now case-insensitive with one exemption: the lowercase English word "mark" (every R0 template uses it).
- The two owner answer files were copied into the mirror at their pins (needed by the R0 harness COPYSET too).
E-19: I ran no listing and no glob, no existence check on SP; every path was opened by its exact name (the installer's
os.stat walk and the harness's dir_absent are code under test, run only in the mirror). No git, no receipt, no registry.
