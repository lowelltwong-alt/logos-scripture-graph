# LX1 (rom_lexical_check_lx1_a1#e1, claude-opus-5-5, grader_fallback OW-25): verdict NOT_FIT, one blocking defect, one minor

- Inputs: 27/27 pinned digests match. Ledger exact. OW-36 verified at lines 3412-3434.
- Rebuild: my three product digests equal the pins. Selftest bare: FAIL 25/26 (check 14: HEB, 7 tokens). With --accept-undecoded HEB: PASS 26/26.
- Adapter: rerun gives 4/4 pinned digests, --check MATCH. All 4 bad fixtures were REFUSED; the control was not.
- Own join script: 14265/14265 parsing+lemma unions are exact; 2176/2176 concordance (part,key) rows are exact, with 0 duplicates and 0 missing.
- Extracts from a filled builder copy: W1 3539 rows, W9 2496, A 18109, B 12597. No refusals.
- LX1-D1 (blocking): the rules paragraph says the table's tier is the commonest tier of the output's fields. That is false
  for parsing (MEASURED 28548 > REPORTED 28527) and for concordance (REPORTED 33500, pin INFERRED). PBB's table has no tier
  column. Fix: 3 anchored edits, sha256 after all = 9265b93cbeb46a7ecf5d6ed4fa48c4cc313600b6be3b6fcf41c91eaf401ddd0b.
- LX1-D2 (minor): the paragraph omits ambiguous_by_letter (430 items) and other_letter (29 elements). After all = 4149a0f60a5a30d3f3b91d4b41d15484395eeec4105c838de81e4bd93ceabaad.
- For Fable: sbl lacks 14:24-26 and 16:25-27 but carries 16:24, which equals rp 16:24 key for key. Check the staging.
  H3068G sits in a multi-token uStrong cell, so that latent case is nonzero in Romans. No Rom alignment digest is pinned.
- Measured: HEB 7 (all rp), contested_keys 61 (all sbl), alternative_parses 1 (rp:Rom.8.28:7), case/gender/number twin
  disagreements 15, UNRESOLVED lemma rows 200, unused lemma rows 3 (G1-guarded contested sbl keys), N2 i-iii 0/0/2846-of-2846.
- E-19: I ran no listing, no glob, no recursive search and no existence check. Every path was opened by its exact name.
- I wrote only in OUT. I ran no git and wrote no receipt or registry entry. Files: check_lx1.json, final_message.md, delta_01..03.
