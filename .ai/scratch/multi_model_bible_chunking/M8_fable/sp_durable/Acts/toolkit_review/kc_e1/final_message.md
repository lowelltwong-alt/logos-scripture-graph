Lane KC (acts_toolkit_confirm_kc_a1#e1), claude-opus-5-5 (OW-25 grader_fallback). Blind single confirm lane under OW-40.
Verdict: confirmed. Defects: 0.
All 22 pinned digests match on raw bytes.
Corrections: 11 of 11 confirmed from the pinned bytes or the pinned tool source (K1-D1, K1-D2, K2-D1..D8, K1C-D1).
Tier note (K1C-D2): confirmed. The three word differences reproduce on RP and SBLGNT. measure_a2_acts.py tests words only, so labelling the grammar INFERRED is right.
Diff check: pass. Applying the 11 corrections in file order to the pre-text and inserting the note reproduces TOOLKIT.md byte for byte (sha256 7050113878e8...b9a8).
Generator step: pass. It refuses any find that does not match exactly once (SystemExit) and applies the corrections in file order.
Not verified: check_universals.py, check_web_quotes.py and check_register.py are not pinned (they bear on K1C-D1 and K2-D1). I could not check that the label is queued for Fable.
confirm_kc.json sha256: f829b6c48b4dd124603589dfded41e7e001a9803178fce696b547d5dbb294416
E-19: I ran no listing and no glob.
