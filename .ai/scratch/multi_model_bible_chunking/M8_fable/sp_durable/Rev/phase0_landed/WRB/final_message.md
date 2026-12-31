# Lane WRB (rev_p0_web_rp_person_wrb_a1#e1): Fable BOSS ruling on lane WR - COMPLETE
Ruling: ACCEPT_WITH_CORRECTIONS. No fix-up round. All 13 landed classes stand; two missed departures are added.
Items: 5 UPHELD, 10 DISMISSED, 1 routed to the end review (and 3 open questions routed: noun number and speaker, wording observations, third text).
Corrections: 14 exact find-and-replace edits to the builder (K1-K14, each find occurs once), then re-run. In one line each:
- K2, K4-K7: carry Rev.20.13 (translation_choice, SBLGNT with RP) and Rev.13.8 (follows_other_greek, SBLGNT with the WEB) as reading-found candidates, slices cut by code.
- K10-K13: the self-test case that never ran is recorded NOT RUN and leaves the pass count; two location-pinned filter fixtures do the work the tautological one could not.
- K1, K8, K9: 'Nothing is guessed' is withdrawn; 7 known misreads are recorded and pinned by self-test cases; LIMIT states the presence-only tests and the unread forms.
- K3: 2:13 joins the recall observations. K14: produced_by names this ruling.
Tested on a copy in OUT: corrected builder sha256 bab5c4c41fc0b16f..., output 0be65bc7176f0e69... (two builds identical), self-test GREEN 42/42 with 1 not run.
Unchanged against the landed output: the 13 candidates, every per-verse signal, the method tables, the zone case, the recall verses.
Accepted departure list: 9 verses. translation_choice 7 (2:27, 5:10, 6:14, 8:7, 16:4, 20:13, 21:7; four of them number concord: 6:14, 8:7, 16:4, 20:13); follows_other_greek 2 (12:8, 13:8).
Open questions: 11:12, the agreement sub-class, the held verses and the unread RP/SBLGNT differences are settled now; none blocks acceptance.
Check lanes: both did what their briefs asked. Gap in the briefs: neither read WR's 133 held verses as a set. Closed by me: all 147 holds read, no departure; every same-stem RP/SBLGNT person or number variant read, and the WEB follows RP at each.
Named for the orchestrator, outside this lane: RP/SBLGNT verse-division differences at 2:27/2:28 (measured) and 17:9 (reported by WRA2) are not in the offset map's zones; speaker changes have no sweep.
Builder runs: 3, all of the corrected copy in OUT\patched; the pinned builder was not re-run by me (the orchestrator and WRA1 reproduced it).
wr_ruling_wrb.json sha256: 6f7259816c4c71f19febf4c6d5bf6d4f523025423c4677f8f1c9c7a8676f5c85
E-19: I ran no listing and no glob, and no existence test. No git, no receipt, no registry write; writes only in OUT.
