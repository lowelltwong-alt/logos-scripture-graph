# RA1 final message: rom_review_tooling_check_ra1_a1#e1 (claude-opus-5-5, grader_fallback OW-25, blind checker by running)
brief BRIEF_RA1.md sha256 3accd384... verified; contract 4577a873... verified; 62 pins verified on disk (ledger EXACT).
verdict: fit, with 2 minor defects (exact corrections measured on patched copies in OUT\tooling_ra1\patched).
harness: R0's harness UNCHANGED stops at setup on my copy set (owner_words_2026-12-09.md is not in my pinned set);
  it would also stop on build_launch.py, now c7395a0b, pinned in its COPYSET at bae3d709 (defect RA1-D1).
  My variant (that pin swapped; the two inputs my brief does not pin dropped): 57/57 arms OK in OUT\h_ra1.
own bad fixtures (not R0's): 41 run, 31 held; not held: B6 (concern) and G1-G9, the E-65 refusal: Lamentations, Job, Ephesians, Mark,
  Acts, HEBREWS, 2Cor, Philippians and Luke pass the builder outside a verbatim block (RA1-D2); Revelation's is refused.
  Held: L2 empty (real build)/two kinds/three lemma/bad tier/no producer/drift on disk; BB empty (real)/cycle-only/
  two questions/drift/cycle without use; L2 or BB moved in LENS_MODEL; PB, PB2, BB messages with the OW-25 sentence
  and L2 messages with a Fable line (or both) refused by the launch recorder; second FIXUP via the recorder (#e2),
  after landing, and by execution_id only; 7 forms of another lane's OUT or attempt id refused (blindness).
renders: 37 real builds in my mirror (all lanes on W1, W5, W9, others L1/L2/PB, BB on BOOK): message check MATCH 37/37,
  brief pin check MATCH 37/37, 0 unfilled placeholders, 0 other-book names outside verbatim, E-19 in every message;
  L1/L2/FIXUP/RC on claude-opus-5-5, PB/PB2/BB on claude-fable-5-2; edge rows carried read-only and labelled
  (W1: W2 only; W5: W4 and W6; W9: W8 only), line digests re-measured equal; RC and BB carry none.
applier on W5: FIXUP refused (OW-40); ACCEPT gives the landed bytes feb7693b; ACCEPT_WITH_CORRECTIONS (W5-003
  confidence medium->medium_low) gives 48d9efe2, equal to my own computation; validator GREEN on copies of all three.
  Corrections on decision_id, chunk_index_in_book and book were applied by the matcher and stopped by the validator.
R0 findings: agree F1, F2, F3, F5, F6 (Romans side); DISAGREE F7 (0 of 9 outcomes start with a quote mark);
  cannot tell F4 (64 side), F8, F9.
concerns for Fable: an empty questions file passes BB's gate; OTHER_BOOK is case-sensitive; the message check is
  lane-blind (the recorder carries the model-line rule).
hard stops: none. Synthetic stand-ins in my mirror: ledger, grader_models, contract, suite members, BRIEF_W1/W5/W9.
e19_selfreport: I ran no listing and no glob, and no existence check; every file was opened by its exact path.
