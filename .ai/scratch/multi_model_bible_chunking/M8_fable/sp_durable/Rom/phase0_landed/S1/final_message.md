# S1 final message (rom_review_tooling_s1_a1#e1, claude-opus-5-5, grader_fallback OW-25)

Inputs: brief and contract digests MATCH; 86/86 pinned inputs at their digests (ledger exact). Nothing written under SP; no git, no receipts, no registry.

Built in OUT\mirror\M8\sp_durable\Rom\review\:
- B1 apply_part_ruling.py: supplements (exact-name chain k=1.., gap probe, install row per file, refusals for file-without-row / row-without-file / gap), one validator run on final bytes; --digest-only --supplement FILE.
- B2 install_supplement.py (new): create-only install with one receipt row; schema, next k, chain digests by the imported apply(), amendment author landing+ruling-install check, sweep authority = installed TB digest, --expect-before, pin guard CLEAR for every book with receipts (found from disk).
- B3 make_class_sweeps.py (new): class A (eight measured forms -> inventory lines) and class N (N-1 swap on the measured tag vocabulary), proved by apply(), idempotence self-check.
- B4 BRIEF_FIXUP.template.md self-check 2 (one line). build_review_launch.py does not pin template text: unchanged.
- B5 harness: 162/162 arms OK (all prior arms plus the S1 arms); S1_PINS pins the four S1 files.

Real rows (mirror): GAP file reproduced exactly for W2, W4-W8. After ruling + sweep: W4 GREEN, W2 GREEN; W5-W8 carry exactly the GAP's (C8)/(C1) problems, no (A-1). No-supplement output byte-identical to the installed applier on all 9 parts (18/18 runs).

For the orchestrator / checkers:
- N-1 swaps every onset tag and every rival tag in W1-W4 (118 swaps); close tags and W5's parentheticals already follow N-1. Confirm the measured sense before installing (S1-F3).
- Eight attribution forms, not seven (S1-F1).
- English rows get attribution.english + '. ' + attribution.greek (S1-F4).
- E-19: one Grep was scoped to a mirror folder inside OUT (S1-F7); otherwise no listing or glob. Two input copies made without a copy use line were deleted (S1-F8).

Details: report.json, diff_summary.json, work\measure.json, work\harness_result.json.
