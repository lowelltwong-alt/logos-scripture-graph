# The four reviewers' whole-part notes that name 6:1-6:17 or its rows

## L1, rows_reviewed
W4-001

## L1, rows_reviewed
W4-002

## L1, rows_reviewed
W4-003

## L1, rows_reviewed
W4-004

## L1, rows_reviewed
W4-005

## L1, rows_reviewed
W4-006

## L1, target_answers
target: 6:1-8:1 seals with the 7:1-17 interlude and the 8:1 seventh seal
rows:
  - W4-001
  - W4-002
  - W4-003
  - W4-004
  - W4-005
  - W4-006
  - W4-007
  - W4-008
  - W4-009
  - W4-010
  - W4-011
follows_disposition: true
evidence:
  - P13 6:1-6:17 holds W4-001 to W4-006, P14 7:1-7:17 holds W4-007 to W4-009, P15 8:1-8:5 holds W4-010 and W4-011; no row straddles 6:17/7:1 or 7:17/8:1 (check_tiling.py GREEN 39/39; _validate_writer_part_rev.py EXACT)
  - the seventh seal's membership is carried by the register: W4-010 cites §5 and gives τὴν ἑβδόμην (rp:Rev.8.1)
  - where 8:1 faces: W4-010 is the one-verse row and names the three recorded rivals (with the six, alone, toward 8:2-8:5) for Fable; the ground it gives against grouping is a concern (L1-W4-001, L1-W4-002)
  - P15 confidences: W4-010 medium_low, W4-011 low, as the disposition expects

## L1, unresolved_uncertainty
what: Whether the first four seals take one row or four (6:1-6:8) stays open; the rows follow the §6 default and route it to Fable.
why_it_matters: It moves four rows and their confidences in P13.

## L1F, rows_reviewed
W4-001

## L1F, rows_reviewed
W4-002

## L1F, rows_reviewed
W4-003

## L1F, rows_reviewed
W4-004

## L1F, rows_reviewed
W4-005

## L1F, rows_reviewed
W4-006

## L1F, target_answers
target: 6:1-8:1 seals with the 7:1-17 interlude and the 8:1 seventh seal
rows:
  - W4-001
  - W4-002
  - W4-003
  - W4-004
  - W4-005
  - W4-006
  - W4-007
  - W4-008
  - W4-009
  - W4-010
  - W4-011
follows_disposition: true
evidence:
  - check_tiling.py --range Rev.6.1-Rev.8.5: 39 of 39 verses covered by 11 rows, GREEN; _validate_writer_part_rev.py --part W4: tiling EXACT, verdict GREEN. By span, W4-001 to W4-006 lie in P13 (6:1-6:17), W4-007 to W4-009 in P14 (7:1-7:17), W4-010 and W4-011 in P15 (8:1-8:5); row ends fall at 6:17 and 7:17, so no row straddles 6:17/7:1 or 7:17/8:1.
  - Membership by register: the seven SEAL_PAIRS verses 6:1 6:3 6:5 6:7 6:9 6:12 8:1 each open a septet_member row (W4-001 to W4-006, W4-010) whose device_notes cites the section 5 register and quotes the text's own numeral; the rows of 7:1-7:17 are typed vision_report, throne_scene and interpretation, claim no membership, and never use 'interlude' (s4_verify.py lexicon scan).
  - Where 8:1 faces: W4-010 holds 8:1 alone and records the three rivals (8:1 alone; 8:1-8:2; 8:1-8:5) plus the parent-level rival that keeps the seventh seal with the six, and leaves the facing to end review.
  - Confidence in P15: W4-010 medium_low, W4-011 low, as the disposition expects. One finding bears on this target without breaking the disposition: W4-010's paragraph-extent sentence (L1F-W4-007).

## L1F, unresolved_uncertainty
what: Which near/far convention governs row prose: the strategy's section 5 header (near = the close of the unit before) or the role tokens (near = the row's own verse).
why_it_matters: All 11 rows of this part use the first in prose and the second in refs; the seam-context row of W5 uses the second in both, so the campaign's rows disagree across parts (finding L1F-W4-001).

## L1F, unresolved_uncertainty
what: Whether the writer brief orders the WEB-departure disclosure line to be copied verbatim with no tier word and no file name. The writer brief is not pinned to this lane.
why_it_matters: If it does, finding L1F-W4-004 is a brief-level question and not a row fault; the seam-context row W5-001 carries its own departure line in the same untiered form.

## L1F, unresolved_uncertainty
what: W4-008 at high (finding L1F-W4-006) and the grain question of 6:1-6:8 (four rows or one) are judgement calls this lens reports and does not settle.
why_it_matters: Both are confidence and grain questions for the BOSS and the end review.

## L2, rows_reviewed
W4-001

## L2, rows_reviewed
W4-002

## L2, rows_reviewed
W4-003

## L2, rows_reviewed
W4-004

## L2, rows_reviewed
W4-005

## L2, rows_reviewed
W4-006

## L2, target_answers
target: 6:1-8:1 seals with the 7:1-17 interlude and the 8:1 seventh seal
rows:
  - W4-001
  - W4-002
  - W4-003
  - W4-004
  - W4-005
  - W4-006
  - W4-007
  - W4-008
  - W4-009
  - W4-010
  - W4-011
follows_disposition: true
evidence:
  - check_tiling.py --range Rev.6.1-Rev.8.5 on the private copy: 39 of 39 verses covered by 11 rows, no problem; _validate_writer_part_rev.py --part W4: tiling EXACT, verdict GREEN. Row spans end at 6:17, 7:17 and 8:5 and start at 7:1 and 8:1, so no row straddles 6:17/7:1 or 7:17/8:1; parent_collection reads P13 for W4-001 to W4-006, P14 for W4-007 to W4-009 and P15 for W4-010 and W4-011.
  - The seven SEAL verses of the register (6:1 6:3 6:5 6:7 6:9 6:12 8:1; rev_device_inventory.json SEAL_PAIRS agrees) are the first verses of the seven septet_member rows; each row's device_notes cite the register and give the ordinal in the text's own form (layer lemma rows for the seven ordinal tokens: REPORTED; the first is the cardinal of 6:1, which the row quotes as the text gives it).
  - W4-010 holds 8:1 alone at medium_low and names the three ways it may face: toward the six seals (the parent-level rival, left to Fable), alone (the row), and toward what follows (rivals 8:1-8:2 and 8:1-8:5). W4-011 holds 8:2-8:5 at low. Both are within 'medium_low or low expected in P15'.
  - Greek on the facing of 8:1, for the BOSS: rp Rev.8.1 opens Καὶ ὅτε ἤνοιξεν with no written subject (nominatives of the verse in the layer: ['rp:Rev.8.1:8 N-NSF']), so the verb leans on the Lamb of rp Rev.6.1; rp Rev.8.2 opens with the bare vision verb. Findings L2-W4-008 (tier, W4-009) and L2-W4-009 (DEFECT, the mark sentence of W4-010) touch how this is argued and do not move a span.

## L2, unresolved_uncertainty
what: Whether RP's spelling at rp Rev.6.4 word 4 is a by-form of the adjective SBLGNT prints. The layer's one parse of it is the genitive of the noun for fire (REPORTED, A:REV.csv), with no alternative parse recorded and no W1 twin.
why_it_matters: It decides whether 'the red horse' in W4-002 is a fair gloss of RP or only of SBLGNT and the WEB (finding L2-W4-002). No seam depends on it.

## L2, unresolved_uncertainty
what: Twin pairs of one form whose decoded case, gender or number differ only because one scheme gives none: 15 indeclinable numerals (RP code A-NUI against a cased SBLGNT code: the seven at 6:1 and 8:2 twice, the twelve of 7:5-7:8 twelve times) and the vocative at rp Rev.7.14 word 3 (SBLGNT's case element is the layer's ASSUMED case-V element). They are not listed in end_review; the pair at 7:11 (noun against preposition) is.
why_it_matters: If the end review counts one-sided decodes as disagreements, these 16 pairs belong on its list too; s5_build.py and s3_explore.py reproduce them.

## L2, unresolved_uncertainty
what: Claims about 5:14 (W4-001) and 8:6 (W4-011) concern verses outside this part's word-study extract (6:1-8:5); their layer verdict is UNAVAILABLE and nothing was filled from memory. The layer has no syntax, so 'new subject' and object claims are UNAVAILABLE from it as well.
why_it_matters: Those claims were checked against the witness bytes only.

## L2O, rows_reviewed
W4-001

## L2O, rows_reviewed
W4-002

## L2O, rows_reviewed
W4-003

## L2O, rows_reviewed
W4-004

## L2O, rows_reviewed
W4-005

## L2O, rows_reviewed
W4-006

## L2O, target_answers
target: 6:1-8:1 seals with the 7:1-17 interlude and the 8:1 seventh seal
rows:
  - W4-001
  - W4-002
  - W4-003
  - W4-004
  - W4-005
  - W4-006
  - W4-007
  - W4-008
  - W4-009
  - W4-010
  - W4-011
follows_disposition: true
evidence:
  - Parents: W4-001 to W4-006 tile 6:1-6:17 in P13, W4-007 to W4-009 tile 7:1-7:17 in P14, W4-010 and W4-011 tile 8:1-8:5 in P15; no row straddles 6:17/7:1 or 7:17/8:1 (check_tiling.py GREEN; _validate_writer_part_rev.py GREEN).
  - Membership: the seven seal rows (W4-001 to W4-006, W4-010) each quote the number as the text gives it and cite the series register of section 5; no other row claims a place in the series. Six have an ordinal adjective in both witnesses (6:3, 6:5, 6:7, 6:9, 6:12, 8:1); at 6:1 the text has the cardinal, μίαν ἐκ τῶν ἑπτὰ (rp:Rev.6.1).
  - Where 8:1 faces: W4-010 argues 8:1 as its own row and names the rivals 8:1-8:2, 8:1-8:5 whole, and the parent-level one that sets no seam at 7:17/8:1. Its weighing is spoiled at one point: it counts the missing pilcrow at 8:1 against its seam (finding 024), and it states the seal's content as settled (findings 023 and 025). The disposition is followed once those are corrected; the span is not affected.
  - Confidence: W4-010 medium_low and W4-011 low, as expected in P15; W4-009, which closes on the C-graded seam, is medium_low.
  - The Greek at 8:1: Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (rp:Rev.8.1) in RP, Καὶ ⸀ὅταν ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (sbl:Rev.8.1) in SBLGNT; both carry the formula with the ordinal.

## L2O, unresolved_uncertainty
what: Whether RP's form at 6:4 (and 12:3) was read by its scribes as the noun for fire or as a spelling of the colour word.
why_it_matters: Findings 001 and 002 rest on the installed layer's parse of RP (N-GSN, REPORTED) and on RP never printing the colour word; no apparatus is staged that could settle it. The finding asks only that RP's string not be glossed as red.

## L2O, unresolved_uncertainty
what: Descriptions such as a narrative verb with a new subject stand at EXTRACTED in W4-001, W4-008 and W4-009 and at INFERRED once in W4-008.
why_it_matters: §8 rule 3 names mood, tense, person and case as INFERRED labels and does not name this kind of description. I filed it only at 8:1, where the Greek makes the description doubtful (finding 019); the BOSS may want one rule for the class.

## L2O, unresolved_uncertainty
what: Finding 005 adds Greek to device_notes of W4-004.
why_it_matters: The row's own sentence 15 Greek runs, 15 of 15 becomes stale when the correction is installed; by rev_lib GREEK_RUN the corrected row has 18. The count must be measured again by the installing lane.

## L2O, unresolved_uncertainty
what: The seven findings on the content of signs (003, 004, 006, 012, 018, 022, 028) are one class.
why_it_matters: W4-001, W4-005, W4-007 and W4-010 word the same disclosure safely; other parts may carry the wording too. A single sweep would serve better than seven separate fixes.
