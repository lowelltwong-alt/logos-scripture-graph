# Everything reviewer 2 wrote on this part. It was written on an earlier wording; judge it against the wording above (2 of 3)

## Reviewer 2, notes on the steps for W5-006
row_id: W5-006
- checks:
  [1]
    step: 1 splices
    result: 8 quoted Greek strings in the row's fields (6 cited rp, 2 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.9.1-Rom.9.5 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part.
  [2]
    step: 2 witness differences
    result: pmarks_Rom.json sign verses in Rom.9.1-Rom.9.5: 9:3; device_notes lists each as a bare location. Difference verses in the span: 9:3; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 0, of which 0 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton).
  [3]
    step: 3 numbering and zones
    result: Span Rom.9.1-Rom.9.5 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 12 witness tokens (10 rp, 2 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py).
  [4]
    step: 4 seam in Greek, both sides
    result: Onset 8:39/9:1: "Ἀλήθειαν λέγω" (rp:Rom.9.1), asyndeton and a change of person; bears the seam. Close 9:5/9:6: 9:5 ends on "Ἀμήν" (rp:Rom.9.5) in RP and "ἀμήν" (sbl:Rom.9.5) in SBLGNT, and 9:6 opens "Οὐχ οἷον δὲ" (rp:Rom.9.6) with the weak adversative particle in both witnesses; the Greek bears the A-graded seam under either reading of 9:5.
  [5]
    step: 5 marks
    result: pmarks_Rom.json over Rom.9.1-Rom.9.5 and the verse after it (9:6): RP pilcrows at none; WEB paragraph starts at 9:1, 9:6. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only.
  [6]
    step: 6 lexical layer
    result: 9:4's first word is parsed as a relative pronoun, nominative plural masculine, by both twins (rom_parsing.v1.jsonl lines 3819 and 10991), which supports the row's reading that 9:4 cannot open a row. 9:1's verb is first person singular (line 3777). The row argues no word link across a seam.
  [7]
    step: 7 tiers on Greek claims
    result: The reception note on 9:5 is ASSUMED with no source staged and decides nothing. The punctuation facts carry EXTRACTED and match the bytes: both witnesses print a comma before the blessing, "πάντων, θεὸς" (rp:Rom.9.5) and "πάντων, θεὸς" (sbl:Rom.9.5); RP then ends "αἰῶνας. Ἀμήν" (rp:Rom.9.5) and SBLGNT "αἰῶνας· ἀμήν" (sbl:Rom.9.5). refs [1] and [3] put readings under EXTRACTED (finding L2-W5-008). The part validator's two C8 warnings on this row come from the full stop inside the 9:5 quotation and are not findings.

## Reviewer 2, notes on the steps for W5-007
row_id: W5-007
- checks:
  [1]
    step: 1 splices
    result: 11 quoted Greek strings in the row's fields (8 cited rp, 3 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.9.6-Rom.9.13 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part.
  [2]
    step: 2 witness differences
    result: pmarks_Rom.json sign verses in Rom.9.6-Rom.9.13: 9:11, 9:13; device_notes lists each as a bare location. Difference verses in the span: 9:11, 9:12; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 0, of which 0 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton). The row's close rests on the citation formula at 9:13, a sign site where the skeletons are equal; a sign site is not a difference.
  [3]
    step: 3 numbering and zones
    result: Span Rom.9.6-Rom.9.13 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 16 witness tokens (13 rp, 3 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py).
  [4]
    step: 4 seam in Greek, both sides
    result: Onset 9:5/9:6: "Οὐχ οἷον δὲ" (rp:Rom.9.6) after the amen; bears the seam. Close 9:13/9:14: 9:14 opens "Τί οὖν ἐροῦμεν" (rp:Rom.9.14) and holds the rejection formula in the same verse, the same in both witnesses on the skeleton; tested first as a conclusion, the inferential particle draws the question from 9:6-9:13, and the citation end at 9:13 with the question formula bears the seam.
  [5]
    step: 5 marks
    result: pmarks_Rom.json over Rom.9.6-Rom.9.13 and the verse after it (9:14): RP pilcrows at 9:14; WEB paragraph starts at 9:6, 9:14. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only.
  [6]
    step: 6 lexical layer
    result: 9:10 holds one verb form, a participle, in both witnesses (rom_parsing.v1.jsonl lines 3934 and 11106), which supports 'no finite verb'. The seed noun stands at 9:7, 9:8, 9:29 (rom_lemma.v1.jsonl lines 3881, 3890, 3909, 4237) and the child noun at 9:7, 9:8 inside P20 (lines 3884, 3895, 3899, 3904), as the row lists. The calling verb also stands at 9:7 (line 3888) and at RP 9:11 (line 3962; SBLGNT prints that word in 9:12, line 11134); the row does not list it, and no seam rests on it.
  [7]
    step: 7 tiers on Greek claims
    result: The verse-division difference at 9:11/9:12 is disclosed with both witnesses' bytes at EXTRACTED; 'no finite verb' at 9:10 is INFERRED from the RP text, which is the right tier; 9:13 is rightly called a sign site and not a difference verse; refs [1] puts 'negated thesis with de' under EXTRACTED (finding L2-W5-008).

## Reviewer 2, notes on the steps for W5-008
row_id: W5-008
- checks:
  [1]
    step: 1 splices
    result: 10 quoted Greek strings in the row's fields (7 cited rp, 3 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.9.14-Rom.9.18 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part.
  [2]
    step: 2 witness differences
    result: pmarks_Rom.json sign verses in Rom.9.14-Rom.9.18: 9:15; device_notes lists each as a bare location. Difference verses in the span: 9:15, 9:16; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 1, of which 1 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton). The close also rests on RP wording at 9:19, the verse after the row and a difference verse, whose three quoted words stand in SBLGNT only in another order; the row gives no SBLGNT reading there (finding L2-W5-001).
  [3]
    step: 3 numbering and zones
    result: Span Rom.9.14-Rom.9.18 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 15 witness tokens (12 rp, 3 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py).
  [4]
    step: 4 seam in Greek, both sides
    result: Onset 9:13/9:14: "Τί οὖν ἐροῦμεν" (rp:Rom.9.14) with the rejection formula; bears the seam, and the C1 closure (the citation end at 9:13) is named. Close 9:18/9:19: RP 9:19 opens "Ἐρεῖς οὖν μοι" (rp:Rom.9.19) and SBLGNT "Ἐρεῖς ⸂μοι οὖν⸃" (sbl:Rom.9.19), a second person singular future with the inferential particle in both, in a different order; tested first as a conclusion, the particle draws the objection from 9:18, which tells against, while the change of person bears the seam; the row records both.
  [5]
    step: 5 marks
    result: pmarks_Rom.json over Rom.9.14-Rom.9.18 and the verse after it (9:19): RP pilcrows at 9:14, 9:19; WEB paragraph starts at 9:14, 9:19. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only.
  [6]
    step: 6 lexical layer
    result: 9:19's first word is second person singular in both twins (rom_parsing.v1.jsonl lines 4053 and 11225). The mercy verb and noun stand at 9:15, 9:16, 9:18, 9:23 (rom_lemma.v1.jsonl lines 3994, 3997, 4013, 4048, 4139), as the row lists; the RP-side and SBLGNT-side outputs give the verb different headwords (SBLGNT lines 11166, 11169, 11185, 11220), a difference of the two editions' lemma conventions and not of the text.
  [7]
    step: 7 tiers on Greek claims
    result: The close rests on RP wording at 9:19, a difference verse and sign site, yet device_notes gives no SBLGNT reading there and says no edge rests on a difference (finding L2-W5-001); the reception note is ASSUMED; refs [4] puts 'addressee change' under EXTRACTED (finding L2-W5-008).

## Reviewer 2, notes on the steps for W5-009
row_id: W5-009
- checks:
  [1]
    step: 1 splices
    result: 13 quoted Greek strings in the row's fields (9 cited rp, 4 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.9.19-Rom.9.24 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part.
  [2]
    step: 2 witness differences
    result: pmarks_Rom.json sign verses in Rom.9.19-Rom.9.24: 9:19, 9:20, 9:23; device_notes lists each as a bare location. Difference verses in the span: 9:19, 9:20; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 2, of which 1 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton). The onset rests on 9:19, where the RP run does not stand in SBLGNT in that order; the row quotes both readings and rests the seam on the verb both print, so the disclosure is made.
  [3]
    step: 3 numbering and zones
    result: Span Rom.9.19-Rom.9.24 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 19 witness tokens (14 rp, 5 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py).
  [4]
    step: 4 seam in Greek, both sides
    result: Onset 9:18/9:19: as under W5-008; this row quotes both readings and rests the seam on the second-person verb both witnesses print. Close 9:24/9:25: 9:25 opens "Ὡς καὶ" (rp:Rom.9.25) in RP and "ὡς καὶ" (sbl:Rom.9.25) in SBLGNT, a particle of comparison that attaches the citation to 9:24; SBLGNT ends 9:24 on "ἐθνῶν;—" (sbl:Rom.9.24) and goes on in lower case; the Greek tells against the seam, which the row holds at medium_low on other grounds (finding L2-W5-004, filed on W5-010).
  [5]
    step: 5 marks
    result: pmarks_Rom.json over Rom.9.19-Rom.9.24 and the verse after it (9:25): RP pilcrows at 9:19; WEB paragraph starts at 9:19. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only.
  [6]
    step: 6 lexical layer
    result: The vessel noun stands at 9:21, 9:22, 9:23 (rom_lemma.v1.jsonl lines 4102, 4124, 4138) and the calling verb at 9:24, 9:25, 9:26 (lines 4146, 4162, 4187), as the row lists; the calling verb also stands earlier in the parent, at 9:7 and RP 9:11 (lines 3888, 3962), which the row's list leaves out without harm to its argument. 9:24's verb is aorist third singular in both twins (rom_parsing.v1.jsonl lines 4146 and 11319).
  [7]
    step: 7 tiers on Greek claims
    result: refs [4] tiers 'the unfinished conditional ends on a question' EXTRACTED, while the rationale tiers the unfinished conditional INFERRED and W5-010 refs [0] tiers the same words INFERRED (finding L2-W5-006); the rival voice extents at 9:19-9:20 are stated and left open at INFERRED, as strategy section 8 rule 4 asks; refs [1] puts 'addressee change' under EXTRACTED (finding L2-W5-008).

## Reviewer 2, notes on the steps for W5-010
row_id: W5-010
- checks:
  [1]
    step: 1 splices
    result: 11 quoted Greek strings in the row's fields (8 cited rp, 3 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.9.25-Rom.9.29 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part.
  [2]
    step: 2 witness differences
    result: pmarks_Rom.json sign verses in Rom.9.25-Rom.9.29: 9:26, 9:27, 9:28; device_notes lists each as a bare location. Difference verses in the span: 9:26, 9:27, 9:28; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 1, of which 0 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton).
  [3]
    step: 3 numbering and zones
    result: Span Rom.9.25-Rom.9.29 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 16 witness tokens (13 rp, 3 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py).
  [4]
    step: 4 seam in Greek, both sides
    result: Onset 9:24/9:25: "Ὡς καὶ" (rp:Rom.9.25); the particle of comparison links back (finding L2-W5-004), and the formula with the strategy's catena rule carries the row. Close 9:29/9:30: 9:30 opens "Τί οὖν ἐροῦμεν" (rp:Rom.9.30), the same in both witnesses on the skeleton; tested first as a conclusion, the inferential particle draws on 9:6-9:29, and the question formula with its first person plural verb bears the C-graded seam; the carried W6-001 row reads the edge the same way.
  [5]
    step: 5 marks
    result: pmarks_Rom.json over Rom.9.25-Rom.9.29 and the verse after it (9:30): RP pilcrows at 9:30; WEB paragraph starts at 9:27, 9:29, 9:30. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only.
  [6]
    step: 6 lexical layer
    result: 9:30's verb is first person plural in both twins (rom_parsing.v1.jsonl lines 4249 and 11417). The seed noun returns at 9:29 (rom_lemma.v1.jsonl line 4237) after 9:7-9:8, as the row says. 9:25's first word carries key G5613 in both witnesses (lines 4156 and 11329) and is labelled an adverb on the RP side and a conjunction on the SBLGNT side (rom_parsing.v1.jsonl lines 4156 and 11329): the schemes differ, and neither label is given here as the parse.
  [7]
    step: 7 tiers on Greek claims
    result: The three difference verses 9:26, 9:27 and 9:28 each carry both readings at EXTRACTED; UNAVAILABLE on the prophets' source wording fits the staged files; refs [0] tiers the 9:24 reading INFERRED, which is the right tier; the both-witness claim for the formulas at 9:25, 9:27 and 9:29 is MEASURED and holds on the skeleton.

## Reviewer 2, target_answers
  [1]
    target: 6-8 (7:7-25; 8:1 plus; 8:26-30 variants; 8:31-39 hymn)
    - rows:
      - W5-001
      - W5-002
      - W5-003
      - W5-004
      - W5-005
    follows_disposition: True
    - evidence:
      - Only the 8:18-8:39 clauses of this target fall in part W5; 7:7-25 and the 8:1 plus belong to other parts and are not judged here.
      - 8:26-30 variants: pmarks_Rom.json gives 8:26 as a difference verse and sign site, 8:27 as a difference verse and no sign site, 8:28 as a difference verse and sign site, 8:29 and 8:30 as neither (work/s2_verify.py section B). W5-002 and W5-003 state exactly that, give the SBLGNT reading at each of 8:26, 8:27 and 8:28 byte-exact, and mark the manuscript readings behind the signs UNAVAILABLE, that is, as metadata.
      - 8:31-39: W5-004 (8:31-8:34) and W5-005 (8:35-8:39) both lie inside P18 and cross no parent seam (check_tiling.py GREEN; the part validator reports no problem). The citation at 8:36 is inside W5-005 and opens nothing; the WEB margin marker before 8:37 is named as translation formatting and excluded (device item G5).
      - Expected low or medium_low at 8:17/8:18: W5-001, the row on that C-graded seam, stands at medium_low; the Greek there, "Λογίζομαι γὰρ" (rp:Rom.8.18), tells against the seam, as the row says.
      - Open points that do not break the disposition: findings L2-W5-002, L2-W5-003, L2-W5-005 and L2-W5-007.
  [2]
    target: 9-11 (9:5 punctuation; 9:6-29; 10:5-8; 11:25-27; 11:33-36)
    - rows:
      - W5-006
      - W5-007
      - W5-008
      - W5-009
      - W5-010
    follows_disposition: True
    - evidence:
      - Only the 9:5 and 9:6-29 clauses fall in part W5; 10:5-8, 11:25-27 and 11:33-36 belong to other parts and are not judged here.
      - 9:5 punctuation: Rom_rp.txt Rom.9.5 ends "αἰῶνας. Ἀμήν" (rp:Rom.9.5) and Rom_sbl.txt Rom.9.5 ends "αἰῶνας· ἀμήν" (sbl:Rom.9.5); both print a comma before the blessing, "πάντων, θεὸς" (rp:Rom.9.5) and "πάντων, θεὸς" (sbl:Rom.9.5). W5-006 quotes both endings byte-exact, reports the two readings of the blessing as divided reception at tier ASSUMED with no source staged, decides neither, and rests the 9:5/9:6 seam on the amen, which both witnesses print.
      - 9:6-29: one parent, P20, held by W5-007 to W5-010 with no row across a parent seam; the rows open at 9:6, 9:14, 9:19 and 9:25, the three row candidates the disposition names. Election readings are reported at ASSUMED in W5-007, W5-008 and W5-009 and none is adjudicated or used for a seam.
      - Open points that do not break the disposition: finding L2-W5-001 (the SBLGNT reading at 9:19 is missing from W5-008), L2-W5-004 (the particle at 9:25) and L2-W5-006 (a tier word in W5-009).

## Reviewer 2, unresolved_uncertainty
  [1]
    what: The writer's scripts w5_sweep.py and gen_w5.py, which the rows name as the source of every MEASURED stem list and both-witness claim, are not inputs of this lane. The lists were re-measured here from Rom_rp.txt, Rom_sbl.txt and the lemma output instead.
    why_it_matters: How the writer's sweep defined each stem, and over which verses each list was meant to be complete, cannot be read; that is why the love-stem omission (L2-W5-005) is a CONCERN with a scoping correction and not a DEFECT.
  [2]
    what: At Rom.8.34 SBLGNT prints "⸀κατακρινῶν" (sbl:Rom.8.34) where RP prints "κατακρίνων" (rp:Rom.8.34); the accents differ, yet rom_parsing.v1.jsonl labels both present active participle (lines 3673 and 10846, REPORTED).
    why_it_matters: Either the SBLGNT-side parse label or the accent is the odd one; no tagged source here can settle it. No row rests a claim on the tense, so no finding is filed, but a later lexical use of line 10846 should not assume the label.
  [3]
    what: The SBLGNT-side lemma rows for the knowledge verb at 8:26, 8:27 and 8:28 (rom_lemma.v1.jsonl lines 10723, 10736, 10748) carry contested_keys G1492 and G6063 and no lexeme key.
    why_it_matters: The word link in L2-W5-003 is REPORTED by lexeme key on the RP side only; on the SBLGNT side it rests on equal skeletons, which is MEASURED identity of form, not a reported lemma.
  [4]
    what: Whether W5-003 should stay at medium while W5-002 holds their shared seam (8:27/8:28) at medium_low.
    why_it_matters: The Greek does not bear that seam (L2-W5-003); the confidence value is a judgment across lenses and is left to the BOSS.
  [5]
    what: The suite's 203 triage flags were not each adjudicated; only the one mark_symmetry flag was traced (W5-005, a denial of a pilcrow at 8:35 that pmarks confirms).
    why_it_matters: Register and universals flags are outside this lens; a flag is a question, and none was treated here as a verdict or as a clearance.
