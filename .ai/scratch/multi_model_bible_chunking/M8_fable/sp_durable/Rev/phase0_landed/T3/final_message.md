T3 rev_p0_toolport_t3_a1#e1 - claude-opus-5-5, Opus build lane under OW-42 (Fable checks it) - book Rev
Result: OUT\spec_t3.py (sha256 c7a7b9fe3ee28762) staged four tools; adapter run 3 of 6: residual_count 0, all four compile (True).
Staged sha256/16: check_marks.py fdd509962183ae57, normalize_greek_in_json.py 0f4badd98db624cb, run_validator_suite.py d3c6a7db5e46a091, _test_marks_tools_rev.py a477122910e0de13 (RENAME from _test_marks_tools_rom.py).
Inputs: 32/32 pinned digests matched (adapter and base spec equal their pins); no hard stop hit.
Tests on the staged copies in OUT\mirror\M8 (byte-equal to OUT\stage): check_marks --marks3d-selftest 32/32 passed;
  _test_marks_tools_rev.py 1016/1016 checks, 852 vectors (757 ported); check_brief_vs_suite --selftest PASS;
  suite on 2 synthetic rows: hard RED only from the dead member citation_sweep (pending its lane; no stub written).
rev_lib parity (own AST scan): every rev_lib name used exists; no staged tool uses SBL_ABSENT or WEB_EMPTY.
check_marks logic changes: mid-verse RP/WEB marks read at their own verse (W1 next-verse reaches starts only; interior, never a seam;
  2:1 and 3:1 carry no start); sbl:Rev.12.18 is SBLGNT's real verse, bare/web:/rp: 12:18 and numbers past a last verse flag
  with their own notes; span_pairs drops verses WEB does not print (crash guard); selah, special-letter and fab-seg arms now
  pass a denial (as the docstring said). Normalizer and suite: no logic change (Revelation prose; language_zones out of scope).
Fixtures: every Greek run sliced by code from Rev_rp.txt / Rev_sbl.txt; every site chosen by code from pmarks_Rev.json and rev_lib.
For Fable end review (7): SBL span disclosure duty not carried; bare-12:18 absence passes vacuously; chapter scope misses
  SBL 12:18; the denial fix is predecessor-wide; ngram7 unmeasured (T2); pmarks mid-verse offsets count the start pilcrow
  (INFERRED); mid-verse keying is a new rule.
Not run: --install, rev_lib selftest, greek_lib load_*, any git, real campaign rows; citation_sweep pending.
E-19: I ran no listing and no glob (no recursive search, no existence check); every path was opened by its exact name.
Outputs (LF): OUT\final_message.md, OUT\report.json (written last), OUT\adapter_report.json, OUT\spec_t3.py, OUT\stage\, OUT\work\.
