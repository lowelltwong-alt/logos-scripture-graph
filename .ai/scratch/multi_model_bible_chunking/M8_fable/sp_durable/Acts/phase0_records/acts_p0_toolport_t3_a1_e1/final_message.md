# Acts Phase 0 lane T3 (acts_p0_toolport_t3_a1#e1, claude-opus-5-5, grader_fallback OW-25)
Inputs: brief sha256 verified; 32 pins verified, hard_stop false. spec_t3.py sha256 66bb17a04505d44d.
Adapter: residual_count 0, all 4 files compile (OUT\stage; 4 of 6 stage runs, one aborted probe counted).
Logic changes (18 spec entries, grouped):
- check_marks: membership asks acts_lib RP_VERSES/WEB_VERSES, never 1..LAST_VERSE; readings() is [] at 8:37/15:34.
- check_marks W1: the neighbour is the next verse on the claim's own face; a WEB claim at 24:7 reads nothing.
- check_marks seams, ranges and 'chapter N' step over empty markers (8:37, 15:34, 24:7).
- check_marks: a mid-verse RP/WEB mark at a row's first verse is interior, not the onset seam (10 RP, 22 WEB).
- check_marks notes: 'no verse on any face' (8:37, 15:34); new 'no verse on the WEB face' (24:7); SBLGNT note names 19:41/24:7/28:29.
- check_marks: named-absence seam keys come from the span pair (a one-verse span at 24:7 or 8:37 no longer crashes); selftest re-pointed at Acts.
- normalizer: WITNESSES adds Acts_web.usfm (refused by path and case-folded name).
- test: WEB-face verse list and neighbours; SBL_GAP over the RP face; zone vectors at 8 zone verses x 3 types; data section rewritten.
Tests: _test_marks_tools_acts.py exit 0, 1898/1898 checks, 1742 vectors (1672 ported, 70 created); --marks3d-selftest exit 0, 31 PASS 0 FAIL.
Suite: RED by D1 (citation_sweep dead, as expected); role_tokens REFUSED on rows with no refs (E-36); the other 9 members each returned one JSON object.
check_brief_vs_suite.py --selftest: PASS (6 cases), against the staged suite.
Broken copies: exit 1, 209 of 1898 checks failed; drop 12:25 -> 0, WEB/RP conflation -> 164, SBL at 28:29 -> 3, NFD accepted -> 31.
  NOT SHOWN: the 12:25 drop failed no check - 13:1's WEB start, conflated into RP by the same copy, met the W1 read; not rerun (5/5 runs used).
  Test gap: with real marks 9 of 100 RP starts have an RP mark at the next verse, so a drop there is also unseen by 'every RP start'.
For Fable end review (OW-28): 8:37 WEB start; SBL span disclosure duty; mid-verse direction grade (24:10);
  a numbering-zone disclosure duty (24:7, 19:41, 28:29); RP claims on the separate-file verse 24:7.
Could not: show role_tokens' JSON (no budget for a rerun with refs); no real Acts rows exist; nothing installed (no --install, no SP write).
Adapter findings: VERSE_COUNT flagged by name; MT_LAST_VERSE invisible to \bLAST_VERSE\b; Hebrew guard class now built with chr() (disclosed).
E-19: I ran no listing and no glob; Grep was used only on exact file paths, with no glob or type filter.
No git, no receipt, no registry write; every write is inside OUT. Details: OUT\report.json.
Slip (disclosed): a stray run_stage.py call with one bad argument died at argv parsing before the adapter ran: no stage run, no write.
