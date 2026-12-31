# S1C1 final message (rom_review_tooling_check_s1c1_a1#e1, claude-opus-5-5, grader_fallback OW-25)

Verdict: FIT. No blocking defect. Four minor concerns go to for_fable_end_review (none has byte evidence of harm).
Inputs: brief and contract digests MATCH; 95/95 pinned inputs at their digests (ledger exact, no prefix case). Grant OW-36 read at ledger 3412-3434.
Mirror: OUT/mirror/M8 (byte-exact copies); tool_inst = installed tooling, tool_s1 = installed + S1 overlay.
1 Harness: S1 harness 162/162 OK (452 s). Installed harness 139/139 OK; all 139 prior arm names present in S1's run and OK; 23 new arms.
2 Breaks: 11 guards removed one at a time in COPIES (each refusal call replaced by a no-op); every target arm then FAILED (11/11 killed); control 23/23 OK.
  author_landing is killed only by its needle: with it removed the install-row check (did not rule W2) still refuses, so the two checks overlap.
3 No supplement: installed and S1 applier --digest-only gave equal rc, stdout and stderr on all nine rulings (W1/W3/W9 FIXUP refused alike).
4 Real rows: ruling results equal expected and GAP digests for W2,W4-W8; GAP validator results reproduced exactly.
  After sweep: W2 GREEN, W4 GREEN (21 warnings); W5-W8 RED with no (A-1) and exactly GAP's (C8)/(C1) problems. Final digests equal S1's report for all 9 parts.
5 Sweeps: second run NO_CORRECTION on all 9 parts. Class A: every changed device_notes keeps its prefix, ends with attribution.greek once, tail is AG or AE+'. '+AG; no other field changed.
  Class N: 10 swapped and 10 unswapped tags decided by hand from N-1 against the row span: 20/20 agree with the sweep.
6 Write sites: applier -> Rom/review/accepted/ (pending O_EXCL, os.replace); install_supplement -> landed/supplement_*.json(.tmp), receipts .lock/.tmp_append/rollback; make_class_sweeps -> --out only.
S1 findings: agree with S1-F1,F3-F6,F8,F9; S1-F2 partly wrong (its text says W4 GREEN with 27 warnings; measured 21, as its own measurement table says); S1-F7 cannot_tell.
E-19: I ran no listing and no glob. Every file was opened by its exact path. The harness's pin guard and install_supplement's book scan list directories inside the mirrors, as B2 requires.
I made no receipts copy: real rows ran through --digest-only and direct validator calls.
Details: check_s1c1.json; work/summary.json, work/mutation_results.json, work/real_rows.json, work/n_sample.json.
