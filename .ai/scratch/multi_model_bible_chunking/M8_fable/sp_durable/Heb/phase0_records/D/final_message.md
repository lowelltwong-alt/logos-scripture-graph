# Hebrews Phase 0, lane D: device inventory (heb_p0_device_inventory_a1#e1; claude-opus-5-5, grader_fallback OW-25)
Status: builder and inventory written in OUT\build. 31/31 self-assertions hold, selftest 9/9, and two runs are byte-identical (sha256 acd73b676f69ab2d). All 15 pinned digests matched at the start and at the end. Run only against OUT\mirror. Not a segmentation and not a ruling.
Numbering: identity confirmed. WEB, RP and SBLGNT each have 303 verses, the same refs, 13 chapters. RP/SBLGNT skeletons differ in 119 verses. The pmarks facts (23 RP pilcrows; 83 WEB starts plus 3 mid-verse; 115 sign sites; 11 footnotes) are confirmed.
Family verse counts, RP/SBLGNT: CITATION 30/29; HORTATORY 13/12; ECHONTES_OUN 2/2; INFERENTIAL 21/21; NYNI_DE 1/2; VOCATIVE 5/5; PISTEI 18/18; WARNING 6/6; APPEAL 1/1; TRAVEL 2/2; GREETING 1/1; GRACE_BENEDICTION 1/1; PEACE_BENEDICTION 1/1; DOXOLOGY 1/1; DOXOLOGY_AMEN 2/1.
Disagreements: CITATION 10:30 (λέγει κύριος, RP only), at formula level 7:17 (RP μαρτυρεῖ, SBLGNT μαρτυρεῖται); HORTATORY 6:3 (RP ποιήσωμεν, SBLGNT future); NYNI_DE 9:26 (SBLGNT νυνί, RP νῦν); DOXOLOGY_AMEN 13:25 (RP only); Μελχισέδεκ 7:21 (RP only). Seam cases: 0.
citation_sweep constants. The face is WEB, equal to RP and SBLGNT in every verse (identity). Pairs come from RP, SBLGNT-only hits are listed apart, and DEVICE_NO_ONSET = [] (no Hebrews ruling).
  CITATION: 1:5 1:6 1:7 1:13 2:6 2:12 3:7 3:15 4:3 4:4 4:7 5:5 5:6 6:14 7:17 7:21 8:8 8:9 8:10 8:11 9:20 10:5 10:8 10:9 10:15 10:16 10:30 12:21 12:26 13:5
  HORTATORY: 4:1 4:11 4:14 4:16 6:1 6:3 10:22 10:23 10:24 12:1 12:28 13:13 13:15; ECHONTES_OUN: 4:14 10:19
  INFERENTIAL: 1:9 2:1 2:17 3:1 3:7 3:10 6:1 7:25 8:1 8:3 9:15 9:18 10:5 11:12 11:16 11:19 12:1 12:12 12:28 13:12 13:13; NYNI_DE: 8:6 | SBL-only 9:26
  VOCATIVE: 3:1 3:12 6:9 10:19 13:22; PISTEI: 11:3 11:4 11:5 11:7 11:8 11:9 11:11 11:17 11:20 11:21 11:22 11:23 11:24 11:27 11:28 11:29 11:30 11:31
  WARNING: 2:3 3:12 6:4 10:4 10:25 12:25; APPEAL: 13:22; TRAVEL: 13:19 13:23; GREETING: 13:24; GRACE: 13:25; PEACE: 13:20; DOXOLOGY: 13:21; AMEN: 13:21 13:25
  Claim-arm candidates measured clean (the port lane decides): ECHONTES_OUN, PISTEI, APPEAL, TRAVEL, GREETING, GRACE_BENEDICTION, PEACE_BENEDICTION, DOXOLOGY
G1: the WEB has '|m and again,' in 1:5, and ¶ lines with text in 2:8 and 10:16. 7 formulae change overlap if the three are not paragraph starts (cit_legei, cit_eipen, cit_legei_kyrios, lex_semeron, lex_diatheke, subj1pl_all_forms, nyn_de); counted both ways, not ruled.
G3 (all 302 seams, exhaustive): 3 allocation seams. 1:1|1:2 (9 words), 3:9|3:10 (ἔτη, plus τεσσαράκοντα/τεσσεράκοντα), 12:22|12:23 (πανηγύρει, SBLGNT left). The heuristic missed two. 7:21|7:22 is an alignment tie and is not counted.
G4: no double brackets and no sign outside U+2E00/2E02/2E03. 18 editorial punctuation characters (RP: 12 hyphen-minus dashes; SBLGNT: 3 pairs of parentheses), none inside a word. Deleting the signs changes 0 skeletons.
Reading candidates: absent_both_witnesses 1, present_both_witnesses 183, present_rp_only 4, present_sbl_only 1; 63 off-list hits classified. Listed but not in both: melchisedek 7.21 present_rp_only; warning 10.26 absent_both_witnesses; amen 13.25 present_rp_only.
For Fable (end review): G1 mid-verse breaks; the boundary at the 3 allocation seams; claim arms; the hortatory governor heuristic and 6:3; citation verbs inside quotations (λέγει κύριος at 8:8-10, 10:16, 10:30); families with RP/SBLGNT splits; whether the substrate sigla scan should name parentheses and dashes.
Pinned change proposed (report.json pinned_change_proposals): heb_lib's docstring says no seam other than 1:1|1:2; measured 3.
Could not do: no quotation-end mapping (not mine); hortatory class is a heuristic; English triggers are measured keywords, not renderings; USFM source of the WEB not read (not pinned); Romans builder read in ranges only.
Self-caught before delivery: my first build counted 7:21|7:22 (alignment tie) as a seam, and claim-arm disagreements were per formula, not per family. Both fixed and re-verified.
E-19: I ran no listing, no glob and no directory search. Every path was opened by its exact path.
