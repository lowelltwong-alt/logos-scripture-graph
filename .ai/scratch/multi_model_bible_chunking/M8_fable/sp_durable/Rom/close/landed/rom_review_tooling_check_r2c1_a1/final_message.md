# R2C1 final message (rom_review_tooling_check_r2c1_a1#e1, claude-opus-5-5, grader_fallback OW-25)
brief BRIEF_R2C1.md sha256 4fa2dd16... MATCH; contract 4577a873... MATCH; 88 unique pinned inputs MATCH (ledger exact, no prefix case); OW-36 grant read at ledger 3412-3434
verdict: fit (no blocking defect); 2 minor defects with exact corrections measured on patched copies in OUT
1 harness: R2's harness on my own mirror (OUT/run/mirror/M8_fable) 126/126 OK, 111.6s, 88 receipt rows; all 72 pre-R2 arm names
  are present and OK; the pre-R2 harness cannot run on the installed builder ("TB_QUESTIONS = []" 0 times), as R2 says
2 my fixtures (not R2's): 25 of 28 refused as wanted; L2 + OW-25 (added, or swapped with the check line moved): refused;
  L2 + real-digest BOSS line (swapped or added), check line twice, check line naming L1: refused; L1/RC/FIXUP + any canonical
  Fable line (added or swapped, real digests): refused; answer c near-miss text, b's bytes, empty: refused; answer c drifted
  after build: refused at launch (E-62 brief pin check DRIFT); TB/PBB(+opus boss line)/PB2 on Opus: refused at load;
  recorder BB / landing PB on Opus, recorder FABLE_CHECK_LANES + RC: refused (E-92)
  NOT refused (probes): (a) "You run on claude-fable-5-2." or "This lane runs on Fable 5.2 (claude-fable-5-2)." added to an
  L1 message passes the model-line and E-62 checks (minor defect D1, pre-existing class); (b) answer c whose text appears
  only among options not chosen is accepted (substring check); (c) answer c drifted BEFORE the build is cited at the drifted digest
3 dry renders L2 W1/W5/W9: claude-fable-5-2, FABLE_CHECK, 0 missing pins; L1 W1: claude-opus-5-5, OPUS. Real mirror builds:
  OW-36 paragraph byte-identical to L1's after the one model sentence is swapped back; E-62 MATCH, pin check MATCH (all four)
  role text: L1 told the other lens runs on claude-fable-5-2, L2 told claude-opus-5-5, both "decorrelated by model and by method"
4 recorder: L1 row (producer "claude-opus-5-5 on grader_fallback, OW-25") and L2 row (model claude-fable-5-2, producer
  "claude-fable-5-2 as a blind CHECKER by the owner's third answer of 2026-12-09") both accepted
D1 append_review_launch_row.py: refuse claude-fable-5-2 anywhere in an OPUS-kind message; sha after 47bd901b...
D2 BRIEF_BB.template.md line 57 still says L1 and L2 "both on claude-opus-5-5" (R2's own finding 2); sha after 2f4a2f57...
   patched copy (both edits): harness 126/126; the rendered BB brief carries the corrected note
R2 findings 1, 2, 4 agreed; 3 agreed for the pin table (the amendment text was not in my inputs)
e19_selfreport: I ran no listing and no glob, and no existence check; every file was opened by its exact path. No git, no receipt, no registry; nothing written under SP.
limit: accountable work summary; not chain of thought and not independent proof
