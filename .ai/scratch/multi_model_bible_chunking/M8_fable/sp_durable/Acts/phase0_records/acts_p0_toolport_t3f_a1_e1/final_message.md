# Acts T3F (fix-up round 1) - acts_p0_toolport_t3f_a1#e1, claude-opus-5-5, grader_fallback (OW-25)
Residual: baseline stage0 0 (stage 1/4); T3F stage 0, all four files compile (stage 2/4). Not installed.
Added: 2 exact SUBS on _test_marks_tools_acts.py (created vectors only; logic_changes empty; 3 tools byte-identical to baseline).
  (a) loaded-set checks: build_marks fed each pmarks list ALONE (RP starts 100, RP mid 10, WEB starts 271, WEB mid 22,
      SBL 677), entry by entry and type-pure; the module's own load path per type both ways; MIDVERSE RP/WEB; types only RP/WEB/SBL.
  (b) adjacent RP starts measured by script: 9 (6:7, 8:25, 12:24, 15:6, 15:12, 20:17, 22:2, 23:11, 28:16); one exact-verse absence vector each (no span, no 'after':
      reads N alone, W1 out of play). 12:25 is not adjacent (its next, 13:1, carries no RP mark).
Test (mirror): exit 0, 1919/1919 checks (was 1898/1898), 1751 vectors.
Broken copies (each one fault, each run with --tools-dir): all 13 fail.
  cm_drop_rp_start_12_25: 3 failed, e.g. check_marks t3cm_049 [every RP start] Acts.12.25: paragraph_mark_claim silent; Acts T3F loaded set, RP verse-start pilcrows: build_marks reads each of the 100 rp_paragraph_starts entries as RP and not
  cm_conflate_web_rp: 178 failed, e.g. check_marks t3cm_004 [typed claims] Acts.1.1: paragraph_mark_claim fires; check_marks t3cm_005 [typed claims] Acts.1.1: paragraph_mark_claim fires
  cm_accept_sbl_28_29: 5 failed, e.g. check_marks t3cm_1645 [SBL sign at a non-site] Acts.28.29: paragraph_mark_claim fires; check_marks t3cm_1651 [SBLGNT does not print the verse] Acts.28.29: paragraph_mark_claim fires
  norm_accept_nfd_only: 31 failed, e.g. normalizer n03 [Acts_rp.txt 1:1, NFD]: ok == 0; normalizer n03 [Acts_rp.txt 1:1, NFD]: fixed == 1
  9 adjacent copies (main() drops only that start): each fails exactly its own exact-verse vector (t3cm_1275..t3cm_1283), nothing else.
Suite (2 synthetic rows with boundary_evidence_refs): every member but the dead citation_sweep returned one JSON object;
  role_tokens GREEN, entries_read 3; mark_symmetry FLAGS (synthetic rows); suite exit 1 (dead member is HARD, by design).
Could not / did not: run check_brief_vs_suite --selftest; read the OW-48 ledger range (digest verified only); claim-path
  exact-verse vectors for WEB/SBL (loader-level only); a 24:10 start dropped in main() is unobservable (its mid-verse key is identical).
Finding: the test's --manifest and the suite's report use write_text without newline='\n' -> CRLF on Windows (measured). Not changed.
