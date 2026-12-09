# LANE DA2 final message (rev_p0_d_accept_da2_a1#e1, blind code CHECKER)
verdict: not_fit (4 DEFECTs of form; no count, pair or constant found wrong)
contract clauses: 33 listed; 30 met, 3 partial, 0 not met
DEFECT count: 4
- D1 (exact correction): assertion 'every count equals the length of its verse list' (line 967) cannot fail.
- D2 (judgement): seven more self-assertions cannot fail (lines 1039, 1044, 1079, 1123, 1127, 1180, 1199).
- D3 (exact correction): logic_changes says STOPS are written as escapes; lines 51-52 hold literal characters.
- D4 (exact correction): logic_changes says U+E000 is written as an escape; line 55 holds the literal character.
D1, D3 and D4 corrected in a copy give a byte-identical inventory (d8bd8e18...).
checks: 23 self-assertions, 8 cannot fail; 13 selftest cases, all can fail (2 are weak).
hard rules (final sigma, signs, pilcrow offsets, zones, word bounds, zero-score formulae): all sound on the bytes.
runs: pinned builder from SP/Rev reproduces the landed inventory byte for byte; selftest 13/13; one patched-copy run.
latent, for the BOSS: an SBLGNT-wording-only clause hit would sit in neither _PAIRS nor _SBL_ONLY_PAIRS.
not verified: the Romans crosswalk side, OW-42 (outside my ledger range), lane D's final_message.md.
d_check_da2.json sha256: 548f680761ac0f71660727d3f927932a8139c0005a8888ffd9a6f6d55ebce8bb
I ran no listing and no glob, and no existence check.
