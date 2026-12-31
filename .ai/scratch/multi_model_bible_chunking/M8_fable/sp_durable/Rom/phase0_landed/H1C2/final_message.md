# H1C2 (rom_review_tooling_check_h1c2_a1#e1, claude-opus-5-5, grader_fallback OW-25): H1 read against BRIEF_H1, by the text
Verdict: not_fit, for one blocking defect with an exact one-line correction. Everything else holds.
Inputs: all 32 pinned digests MATCH. The ledger matched exactly (no prefix case). OW-36 read at lines 3412-3434.
D1 (blocking): the installed harness changed after H1 ran: it is now 91d417a8, and H1 started from a4612793.
  The only difference is one pin: the installed file with build_launch.py's pin dc976db3... put back to fe2786fa...
  hashes to a4612793 exactly. H1's line 168 still pins fe2786fa..., so installing it as landed reverts that pin.
  H1's brief asks for no such change. Fix: that one COPYSET line takes dc976db3... (find count 1).
  Patched copy: OUT/patched/_test_review_tooling_rom.py, sha256 d4fa24bbd7baa5836aa4bfb42549f51bf2bcba661eb83614f5edf0b307293435.
1 Diff (18 hunks against the installed harness): every hunk maps to a point in H1's brief except D1's pin line. The hunks are
  the docstring; three pins (validator, ngram7, V1's test as a new entry); synth_part, apply_on_synth, real_row_arm(s) and
  installed_lex_builder; the PB arms on the installed-slot copy; PBB B, PB2 W1 and chain_rest on synthetic parts; main.
2 Synthetic parts: built from the plan's parents for each part (starts and ends checked for W1..W9). Cal parent starts use the
  declared C1 form, and attribution.greek is read from the inventory and appended once per row. Every write goes through
  wb()->safe() inside the mirror: _synthetic/, the writer-path swap, _real_rows/, lane_out, the lexical fixtures, the builder copy.
3 Real-row arms: one per applier path (PB on W2, PB2 on W1). real_row_arm forces a FAIL unless stage == 'validator', the reason
  says RED and a V1 tag is present, so an earlier refusal for another reason cannot pass.
4 Lexical slot: the fixtures and re-digested pins exist only in the mirror and a builder copy. A new arm runs the installed
  builder and needs 'lexical layer not pinned'. I found no weakening of the lexical check.
5 D2: I applied V1C1's find/replace myself (count 1) and got ac5eb9b7..., byte-equal to H1's D2_exact file. H1's validator
  adds only a 5-line docstring paragraph (lines 62-66), and the paragraph claims nothing the code does not do.
6 H1's findings: 1 yes, 2 cannot_tell, 3 cannot_tell, 4 yes. For Fable: a typed catch-all closure claim at 9:14 and 10:1;
  the pre-V1 validator also emits '(C1)'; the wording of the installed-builder lexical arm.
I ran no harness, no tool under check and no git. I wrote only in OUT. I ran no listing and no glob.
