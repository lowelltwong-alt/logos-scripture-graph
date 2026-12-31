# Lane WRA1 (rev_p0_web_rp_person_wra1_a1#e1): blind Fable check of lane WR by re-run and re-measurement - COMPLETE
Verdict: not_fit. One DEFECT stands (D1, a missed verse); everything else in lane WR's work held.
Inputs: 19/19 pinned digests MATCH; mirror copies byte-exact under OUT\mirror\M8.
Re-run on --root SP\Rev: sha256 9339aa12c52b188b7aba4c5c338bb3bbd2188353d9dcc2da642ccd518f4dcfa1; matches the landed output: True.
Self-test: GREEN 32/32, selftest.json byte-identical to the landed result. Case 27 is vacuous (no token reaches its rule); 31 cases carry a test.
DEFECT count: 1. Classes: I agree with 12 of 13. The 13th is 21:26 (mine translation_choice, WR false_positive): a judgement for the BOSS, not a defect.
Departure the sweep did not raise: Rev.20.13 (RP and SBLGNT plural possessive, WEB singular; the pattern WR raised at 6:14). T3b is presence-only and the verse's other plural pronouns mask it.
Not misses, for the BOSS: 2:13 and 21:5 (a first-person pronoun where WEB sides with SBLGNT against RP; no person changes).
Standing clause: WR is right (RP 13:1 head first singular, SBLGNT 12:18 third singular, WEB follows RP).
11:12: RP first singular, SBLGNT third plural, WEB with RP; not a candidate, and absent from WR's RP/SBLGNT list as WR says. 18:4 (RP 2sg, SBLGNT 2pl imperative) is absent too.
Report claims: 13 of 14 checked agree; model, tool-call count and E-19 self-report are not reachable.
My rules raised 22 verses: 6 landed, 13 my own false positives, 1 miss, 2 observations. They did not raise 21:7, which WR's rule caught.
Builder runs used: 2 of 4. Tier INFERRED throughout (no morphology staged).
wr_check_wra1.json sha256: 3931dd842040eb62ecdab53a2795e75cd3f55e9fa69c0101ece0aae878bd44c1
E-19: I ran no listing and no glob, and no existence test. No git, no receipt, no registry write; writes only in OUT.
