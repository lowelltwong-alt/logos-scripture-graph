# R1C1 final message (rom_review_tooling_check_r1c1_a1#e1, claude-opus-5-5, grader_fallback (OW-25))

STATUS: COMPLETED. VERDICT: fit, with one MINOR defect (exact correction given). No hard stop: 84 pinned inputs at their digests, ledger exact.
HARNESS in my mirrors: R1 harness on R1 tooling 103/103 OK; R0 harness on R0 tooling 58/58 OK; all 58 R0 arms OK by name in the R1 run.
ATTACKS (my own fixtures, not R1's): 42/52 held. Every R1-claimed refusal family refused my bad fixture, except:
- DEFECT D1 (minor): nonblank() uses bytes.strip(), so a TB or BB questions file holding only U+3000, U+00A0, or a BOM
  and newline is NOT refused (TB dry build passes with all nine L1 installed). Fix: one line in build_review_launch.py;
  patched copy sha256 6e5f1e5f8922f7f1..., refuses all three, harness on the patched set 103/103 OK.
- 'nahum 1:15' passes E-65 (Nahum is not in OTHER_BOOK). No book name in the strategy or the rows escapes the regex, so
  (f) holds as written; noted for Fable, not a defect.
DRY RENDERS: TB 23 pins, PBB A 26, PBB B 23; 0 missing; 0 unfilled placeholders; all three claude-fable-5-2 / FABLE_BOSS.
  The only pin outside a batch is the labelled edge row file (A: W6 rows, B: W5 rows, edge 9:29/9:30).
  OW-36 paragraph is byte-identical to L1's once the one model sentence is restored (TB, PBB A, PBB B).
CHECKS: E-62 message check and brief pin check MATCH on all 21 briefs and messages I rendered.
EXTRACT: identical bytes on two runs (B, W9); a one-byte unpinned change is refused; a repinned in-scope change changes the digest.
INSTALL --dry-run on an absent landed/: passes, guards Rom/review, 59 named mirror files unchanged (R0's installer refused it).
R1 FINDINGS: all five agreed (receipt 1ae2efa5 vs disk 1702f131 confirmed; R0 dry-run refusal reproduced).
FOR FABLE: E-65 re.I refuses English 'gospel', 'acts', 'job'; a witness-only LEXICAL_PINS change passes (b); a product row
  whose witness differs from its pin's is kept silently; TB/PBB pin COMMON beyond the narrow list.
E-19: I ran no listing and no glob, no recursive search, no existence check. os.stat runs only inside code under test, in
  my mirrors. No git, no receipt, no registry, nothing written under SP.
FILES: check_r1c1.json (this OUT); evidence in attack_result.json, harness_r1.json, harness_r0.json, patch_and_verify.json.
