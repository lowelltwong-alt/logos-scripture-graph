# Check lane H1C1 (rom_review_tooling_check_h1c1_a1#e1, claude-opus-5-5, grader_fallback OW-25): H1 by running
Verdict: NOT_FIT. There is one blocking defect, with a one-line correction measured, and one minor defect. Inputs: 87 pinned digests OK, ledger exact.
D1 (blocking, drift since H1's brief): H1's harness pins Rom/phase0_lanes/build_launch.py at fe2786fa..., which was H1's brief-time pin.
  The current pin is dc976db3..., and the installed harness 91d417a8 already carries it. On my mirror H1's harness as delivered
  stops at setup: "HARNESS STOP: copy-set file Rom/phase0_lanes/build_launch.py is not at its pin" (rc 1, 2.6 s).
  With that one line corrected (find count 1, after sha256 d4fa24bbd7baa5836aa4bfb42549f51bf2bcba661eb83614f5edf0b307293435), it gives 139/139 in my mirror.
Step 1: V1's test against H1's validator 7a2c3e8c... gives CASES 95 FAILED 0. Synthetic part digests equal H1's report.json, all 9.
Step 2: my own D2 has find count 1 and its bytes equal D2_exact. Its sha256 ac5eb9b7... equals V1C1's. D2_exact -> H1 is +5 lines
  in the module docstring only, and the code AST is equal with the docstring removed.
Step 3 (mutations, each in a copy; OUT/var/<name>):
  - synthetic part made RED (plain rationale at cal parent starts): arm "synthetic part W2 ... GREEN" FAILs, then HARNESS STOP;
  - validator says GREEN on the real W2 rows (PB path): the PB real-row arm FAILs, and so does the nothing-accepted arm;
  - the same on the real W1 rows (PB2 path): the PB2 real-row arm FAILs, and so does the nothing-accepted arm;
  - a file written to accepted/W1 in the second mirror: the nothing-accepted arm FAILs;
  - the lexical digest test removed from the builder copy: the lexical arm FAILs.
D2 (minor): with the "is missing" branch of lexical_block removed, the lexical arm still PASSES. The fixture products stand at
  the pinned paths, so the arm guards only the digest test, but its name says the products are not in the mirror.
  The correction is a rename (after D1, sha256 a76ce504effd76bd905a2b1546fc8a489847d55b0074cc2a30b2acd3dbc14d6a).
Concern for Fable: with the attribution line removed, all 9 synthetic parts stay GREEN. The synthetic rows carry no Greek, so A-1 is vacuous on them.
Step 4: after the full run every Rom/writer/W1..W9 rows file equals its pin, in both the main mirror and the second mirror.
  The accepted W2..W9 rows are the synthetic parts, and the accepted W1 rows are the PB2-corrected synthetic W1; none of them is real rows.
  All 87 SP pins are unchanged after the runs. Every harness write goes through safe() or into tools whose cwd is the mirror.
Step 5: the six renamed arms keep want PASS with rc==0, as before. None accepts what the old arm refused. The two point-6 arms keep their needles.
No git, receipt or registry. Nothing was written outside OUT. I ran no listing and no glob.
