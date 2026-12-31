# Part ruling PB_W3, whole (1 of 1)

## attempt_id
rom_review_pbb_a_a1

## execution_id
rom_review_pbb_a_a1#e1

## book
Rom

## lane
PB

## part
W3

## model_ordered
a-model

## rows_file
path: Rom/writer/W3_rows.jsonl
sha256: 9d05290fcd6032eeb0add8978e37e1172965ea83549c2103f66d7e23d988d92f

## lens_inputs
lane: L1
path: Rom/review/landed/lens_L1_W3.json
sha256: c731c28882964ead638624bbb062bc868c6296e740654d472dd8d5773e37b424

lane: L2
path: Rom/review/landed/lens_L2_W3.json
sha256: cb6a7e893b1f0838f825467267c63e31cf0efac5cbafab8132585e6457bf6ade


## verdict
FIXUP

## rulings
finding_id: L1-W3-001
lane: L1
disposition: fixup_order
ref: FX-W3-03
reason: Class C1 (C1-R4, C1-R5): 5:18 is a device-onset verse inside P11 and no plan parent start (the brief's part facts; the class ruling says so of 5:18 by name). W3-012 rightly says no listed closure stands before it, then says its onset 'rests on the plan's own seam', which C1-R5 refuses. The seam itself stands on warrant that does not depend on the device: measured (s05), RP 5:17 ends on a full stop, the conditional particle with the a fortiori phrase stands at 5:15 and 5:17, and the comparison pair of 5:12 returns at 5:18, 5:19 and 5:21; section 7's disposition says the comparison resumes at 5:18. The row is medium_low with the frontier flag set. No span changes; the false plan-seam clause goes and the C1-R4 statement is installed.

finding_id: L1-W3-002
lane: L1
disposition: fixup_order
ref: FX-W3-05
reason: Class T (T-a): a MEASURED claim reaches no further than the form swept. Measured (s05 exact): RP second-person plural pronoun forms in 6:1-6:14 stand at 6:11, 6:12, 6:13 and 6:14 only, while the verb that opens 6:3 is second person plural in both twins (extract lines 9867 and 9880, rom_parsing.v1.jsonl lines 2295 and 9484, tier REPORTED). The lens's wording by the pronoun is installed.

finding_id: L1-W3-003
lane: L1
disposition: fixup_order
ref: FX-W3-06
reason: The same two measurements: 6:11 has the first second-person plural pronoun of 6:1-6:14, not the first second person plural, which stands in the verb of 6:3. W3-014's far-side claim 'turns to the second person plural' is wider than the bytes; the lens's sentence is installed at INFERRED.

finding_id: L1-W3-004
lane: L1
disposition: for_end_review
ref: null
reason: The row already tiers its mood label INFERRED ('[sliced; mood label (INFERRED)]'), so no tier is wrong. That the written form of the 6:11 verb also serves the indicative is a lexical claim the lens gave no extract line for, and this lane did not re-read it from the extract.

finding_id: L1-W3-005
lane: L1
disposition: fixup_order
ref: FX-W3-05
reason: Both-sides test of the close 6:14/6:15. Measured (s05 tok): RP 6:14 ends νόμον, ἀλλ’ ὑπὸ χάριν. and the question of 6:15 repeats the phrase, νόμον, ἀλλ’ ὑπὸ χάριν;. W3-015 names only the question formula and its answer after the seam and omits this word link against it. The lens's clause is installed; the parent seam is the plan's and does not move.

finding_id: L1-W3-006
lane: L1
disposition: fixup_order
ref: FX-W3-02
reason: Class C1 (C1-R6) and class S6 (S6-f) govern over the lens's added sentence. Measured (s05): 4:18 opens with a relative pronoun, Ὃς παρ’, whose antecedent stands before the seam, and 4:17 and 4:18 share the three words of the 4:17 quotation (exact skeleton match, three hits in each verse). W3-004 and W3-005 both call the relative a link against the seam. No section 7 disposition among this part's targets names 4:17/4:18. The seam is removed by a writer.

finding_id: L1-W3-007
lane: L1
disposition: fixup_order
ref: FX-W3-01
reason: Class S6 (S6-f): a scriptural_exposition row holds the text it expounds. Measured (s05 stem): the righteousness noun stem stands at 4:3, 4:5 and 4:6; the reckoning stem at 4:3 (augmented form), 4:4, 4:5, 4:6 and 4:8; the faith stem at 4:3 (augmented verb) and 4:5. So 4:4-4:5 repeat the wording of the 4:3 quotation, and the class ruling measured the same for this seam by name. Citation and exposition become one row.

finding_id: L1-W3-008
lane: L1
disposition: fixup_order
ref: FX-W3-04
reason: Section 8 rule 4 and the section 7 disposition (the parenthesis runs 5:13-14 or 5:13-17; the strategy decides neither): W3-010's rationale states the shorter extent as if settled, while its other fields keep both live. The lens's wording is installed; no extent is adjudicated.

finding_id: L1-W3-009
lane: L1
disposition: fixup_order
ref: FX-W3-04
reason: Class R (R-3, R-4, R-5): W3-010.device_notes says the readings of the 5:12 phrase 'are attributed', names one tradition under (ASSUMED) and none for the other reading, and puts (UNAVAILABLE) after a statement of the row's own practice. R-4 allows an ASSUMED description only where it names no tradition and weighs each reading equally. The note is rewritten to R-1, R-3 and R-4; no reading is adjudicated.

finding_id: L1-W3-010
lane: L1
disposition: fixup_order
ref: FX-W3-10
reason: Class N (N-1, N-2): in W3 the onset paragraph of every rationale uses 'near side' for the row's own first verse and 'far side' for the verse before the seam (all 15 read), the opposite of N-1, while the C1 sentence of W3-010 uses 'near side of this seam' for the verse before it, which is N-1's sense. The refused labels are the onset labels; they are replaced by 'the verse after the seam' and 'the verse before the seam' across the part.

finding_id: L1-W3-011
lane: L1
disposition: fixup_order
ref: FX-W3-10
reason: Class N, as L1-W3-010: the same two senses in W3-013's rationale; the onset labels are the ones N-1 refuses.

finding_id: L2-W3-001
lane: L2
disposition: fixup_order
ref: FX-W3-04
reason: Section 8 rule 3 (an inferential is tested from both sides) and C1-R1 (a row at a plan parent start weighs both sides from the bytes): W3-010 names the dia touto of 5:12 and the C1 list check but states no test of it as a conclusion of 5:1-5:11, which its sibling rows state at 4:16, 4:22 and 5:18 (rationales read). The fix-up adds that test at INFERRED; what the demonstrative resumes is a reading and is tiered so.

finding_id: L2-W3-002
lane: L2
disposition: fixup_order
ref: FX-W3-03
reason: Byte finding confirmed. Measured (s05 exact, stem): in chapter 5 the conditional particle stands at 5:10, 5:15 and 5:17 and the a fortiori phrase at 5:9, 5:10, 5:15 and 5:17, so the series 5:15-5:17 holds two a fortiori conditionals. 'Its third' is false of the series the row names; 'second' is installed.

finding_id: L2-W3-003
lane: L2
disposition: for_end_review
ref: null
reason: Wording (OW-40): 'a third conditional with the a fortiori phrase' in W3-011 is true on the chapter count this lane measured (5:10, 5:15, 5:17) and the row does not tie it to the series; no stated fact is false.

finding_id: L2-W3-004
lane: L2
disposition: fixup_order
ref: FX-W3-04
reason: A count, not only wording: 'the third a fortiori comparison' at 5:17 fits no plain count of the measured hits (the a fortiori phrase at 5:9, 5:10, 5:15, 5:17: fourth of the chapter, second of 5:15-5:17). The lens's entry without the ordinal is installed.

finding_id: L2-W3-005
lane: L2
disposition: fixup_order
ref: FX-W3-05
reason: Same sentence and same measurement as L1-W3-002; one replacement serves both.

finding_id: L2-W3-006
lane: L2
disposition: fixup_order
ref: FX-W3-07
reason: Class T (T-a, T-c): measured (s05 ends), 5:6 and 5:8 end on the same word in RP. That it is an aorist is a label and that the pair is an inclusio is a reading; both stand under (MEASURED) in W3-008's evidence ref. The entry is cut back to the measured repetition.

finding_id: L2-W3-007
lane: L2
disposition: fixup_order
ref: FX-W3-08
reason: Class T (T-b, T-mix): the repetition is measured; that it is a frame and that the frame closes at 5:8 is a reading. The lens's split is installed in W3-009's rationale and the same split in its evidence ref, which carries the same tier word (field read by s05).

finding_id: L2-W3-008
lane: L2
disposition: fixup_order
ref: FX-W3-09
reason: Class T (T-mix), and a wrong token: W3-006's close warrant is argued from the Greek of 5:1 in its rationale but its evidence ref cites a WEB token, and its one (EXTRACTED) covers the reading 'the participle resumes the justification noun'. Only the grade B is extracted. The fix-up cites the RP verse and tiers the entry by its lowest part.

finding_id: L2-W3-009
lane: L2
disposition: for_end_review
ref: null
reason: A class-level convention question with no exact correction: whether '(EXTRACTED) [sliced]' after a clause that also carries a grammatical label covers only the quotation. Class T says a label is INFERRED, but the remedy is one sweep of the bracket notes across rows, which this lane cannot write exactly.

finding_id: PB-W3-001
lane: PB
disposition: fixup_order
ref: FX-W3-09
reason: Found by this lane (class R, R-4 and R-3): W3-006.device_notes says the readings of the two members of 4:25 'differ by tradition' under (INFERRED). A reception description from unstaged knowledge is ASSUMED, and the UNAVAILABLE statement is owed.


## corrections_in_order
(none)

## expected_rows_sha256_after
null

## fixup_orders
id: FX-W3-01
row_id: W3-001
- fields:
  - span
  - boundary_rationale
  - boundary_evidence_refs
  - strongest_rejected_alternative
  - observed_substrate_signals
  - device_notes
  - unit_type
  - confidence
order: Merge W3-001 and W3-002 into one row with span Rom.4.1-Rom.4.8 and remove the seam 4:3/4:4. The onset is the parent seam 3:31/4:1 as W3-001 has it (the completed me genoito answer of 3:31 is a listed closure in the verse before); the close is 4:8/4:9 as W3-002 has it. Rewrite the fields from the bytes, keep every witness-difference disclosure of both rows, record 4:3/4:4 as a rejected interior seam, and write near and far in N-1's sense (near = the text before the seam).
- exact_spans:
  - Rom.4.1-Rom.4.3
  - Rom.4.4-Rom.4.8
fact: 4:4-4:5 repeat the wording of the 4:3 quotation (the righteousness, reckoning and faith stems), so by class ruling S6-f the citation and its exposition are one row.
verse: 4:4
- from_findings:
  - L1-W3-007

id: FX-W3-02
row_id: W3-004
- fields:
  - span
  - boundary_rationale
  - boundary_evidence_refs
  - strongest_rejected_alternative
  - observed_substrate_signals
  - device_notes
  - confidence
order: Merge W3-004 and W3-005 into one row with span Rom.4.13-Rom.4.22 and remove the seam 4:17/4:18. The onset is 4:12/4:13 as W3-004 has it; the close is 4:22/4:23 as W3-005 has it. Rewrite the fields from the bytes, keep every witness-difference disclosure of both rows, keep the dia touto of 4:16 as an interior conclusion, disclose the repetition of the 4:17 quotation's words in 4:18, and write near and far in N-1's sense.
- exact_spans:
  - Rom.4.13-Rom.4.17
  - Rom.4.18-Rom.4.22
  - The onset is a relative clause and therefore weak (INFERRED).
fact: 4:18 opens with a relative pronoun whose antecedent stands before the seam (C1-R6), and it repeats three words of the quotation that 4:17 cites (S6-f).
verse: 4:18
- from_findings:
  - L1-W3-006

id: FX-W3-03
row_id: W3-012
- fields:
  - boundary_rationale
order: (a) Replace the first exact span, in W3-012 only, with: so no listed closure stands before 5:18 and the device carries nothing here; the seam stands on text signals that do not depend on it, the full stop that ends the contrasts of 5:15-5:17 and the return at 5:18 of the comparison pair of 5:12 (INFERRED). Say nowhere that 5:17/5:18 is the plan's seam. (b) Replace the second exact span with: on its second a fortiori conditional. Keep the span, the confidence medium_low and frontier_flag_considered true.
- exact_spans:
  - so the closure named here lies outside the C1 list and this onset rests on the plan's own seam or on the text signals named; it goes to MODEL (INFERRED)
  - on its third a fortiori conditional
fact: 5:18 is no plan parent start (C1-R5), and the series 5:15-5:17 holds two a fortiori conditionals, at 5:15 and 5:17.
verse: 5:18
- from_findings:
  - L1-W3-001
  - L2-W3-002

id: FX-W3-04
row_id: W3-010
- fields:
  - boundary_rationale
  - boundary_evidence_refs
  - device_notes
order: (a) In boundary_rationale add, after the sentence on the family and the comparison clause, one sentence that tests the dia touto of 5:12 first as a conclusion of 5:1-5:11 and says what stands for and against that, tiered INFERRED. (b) Replace the first exact span with: which closes the parenthesis on its shorter extent, 5:13-5:14, by naming Adam as type, the longer extent to 5:17 staying live (INFERRED). (c) In boundary_evidence_refs, in the entry given as the second exact span, replace 'the third a fortiori comparison' with 'the a fortiori conditional of 5:17'. (d) In device_notes rewrite the reception note holding the third exact span: say that the strategy lists 5:12 as carrying divided reception, by strategy section 8 rule 7 (EXTRACTED), and that no reading is adopted; describe the two readings with equal weight and no tradition named (ASSUMED), or drop the description; state that the traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE).
- exact_spans:
  - which closes the parenthesis by naming Adam as type (INFERRED)
  - rp:Rom.5.17 [WARRANT-rival:far] 5.17/5.18 the third a fortiori comparison behind the rival seam (INFERRED)
  - the latter associated with the Latin interpretive tradition (ASSUMED); no reception source is staged and the readings are attributed, not adjudicated (UNAVAILABLE)
fact: The parenthesis extent is undecided by the strategy; the a fortiori phrase stands at 5:9, 5:10, 5:15 and 5:17; no reception source is staged, so no tradition is named (class R).
verse: 5:12
- from_findings:
  - L2-W3-001
  - L1-W3-008
  - L2-W3-004
  - L1-W3-009

id: FX-W3-05
row_id: W3-015
- fields:
  - strongest_rejected_alternative
  - boundary_rationale
order: (a) In strongest_rejected_alternative replace the first exact span with: the second person plural pronoun first stands at 6:11, not 6:12 (MEASURED). (b) In boundary_rationale replace the second exact span with: (EXTRACTED); the 6:15 question repeats the closing antithesis of 6:14, rp:Rom.6.15 "ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν" where SBLGNT reads sbl:Rom.6.15 "ὑπὸ νόμον ἀλλὰ ὑπὸ χάριν" (EXTRACTED) [sliced], a word link that counts against the seam (INFERRED); the plan sets the parent seam 6:14/6:15 there.
- exact_spans:
  - the second person plural begins at 6:11, not 6:12 (MEASURED)
  - (EXTRACTED); the plan sets the parent seam 6:14/6:15 there
fact: The second-person plural pronoun forms of 6:1-6:14 stand at 6:11-6:14 only, and a second-person plural verb opens 6:3; the question of 6:15 repeats the closing phrase of 6:14.
verse: 6:11
- from_findings:
  - L1-W3-002
  - L2-W3-005
  - L1-W3-005

id: FX-W3-06
row_id: W3-014
- fields:
  - boundary_rationale
order: Replace the exact span with: Far side: 6:11 turns to the second person plural, already used in the verb of rp:Rom.6.3 "Ἢ ἀγνοεῖτε", so the turn is a return to the readers and no first address (INFERRED), with
- exact_spans:
  - Far side: 6:11 turns to the second person plural with
fact: A second-person plural verb stands at 6:3 (extract lines 9867 and 9880, tier REPORTED), so 6:11 returns to that person with its first pronoun.
verse: 6:11
- from_findings:
  - L1-W3-003

id: FX-W3-07
row_id: W3-008
- fields:
  - boundary_evidence_refs
order: In the entry given as the exact span, replace 'verse-final aorist repeats that of 5:6, an inclusio (MEASURED)' with 'verse-final verb repeats that of 5:6 (MEASURED)'.
- exact_spans:
  - rp:Rom.5.8 [WARRANT-close:near] verse-final aorist repeats that of 5:6, an inclusio (MEASURED)
fact: The repeated last word of 5:6 and 5:8 is measured; the tense label and the inclusio are readings (T-c).
verse: 5:8
- from_findings:
  - L2-W3-006

id: FX-W3-08
row_id: W3-009
- fields:
  - boundary_rationale
  - boundary_evidence_refs
order: (a) In boundary_rationale replace the first exact span with: 5:8 repeats the verse-final verb of 5:6 (MEASURED), read as the close of a frame (INFERRED). (b) In boundary_evidence_refs, in the entry given as the second exact span, replace 'the frame of the repeated aorist closes (MEASURED)' with 'the verse-final verb of 5:6 repeats at 5:8 (MEASURED), read as the close of a frame (INFERRED)'; if an entry may carry one tier word only, keep the reading and tier the entry (INFERRED).
- exact_spans:
  - 5:8 closes the frame of the repeated verse-final verb (MEASURED).
  - rp:Rom.5.8 [WARRANT-onset:far] the frame of the repeated aorist closes (MEASURED)
fact: The repetition is measured; the frame and its close are a reading (T-b).
verse: 5:8
- from_findings:
  - L2-W3-007

id: FX-W3-09
row_id: W3-006
- fields:
  - boundary_evidence_refs
  - device_notes
order: (a) In boundary_evidence_refs, in the entry given as the first exact span, cite rp:Rom.5.1 in place of web:Rom.5.1 and tier the entry (INFERRED), or split it so that only 'parent seam graded B' carries (EXTRACTED). (b) In device_notes replace the second exact span with: Reception note: readings of the two members of 4:25 differ among readers and are not adjudicated here (ASSUMED); the traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE).
- exact_spans:
  - web:Rom.5.1 [WARRANT-close:far] the participle resumes the justification noun; parent seam graded B (EXTRACTED)
  - Reception note: readings of the two members of 4:25 differ by tradition and are not adjudicated here (INFERRED).
fact: The warrant is the Greek of 5:1; only the seam grade is extracted from the strategy table; no reception source is staged (class R).
verse: 5:1
- from_findings:
  - L2-W3-008
  - PB-W3-001

id: FX-W3-10
row_id: W3-001
- fields:
  - boundary_rationale
order: Part-wide, in the boundary_rationale of every row of W3 (W3-001 to W3-015; the rows merged by FX-W3-01 and FX-W3-02 are written new in the same sense): in the onset paragraph replace the label 'near side' after 'Onset C:V,' with 'the verse after the seam', and the 'Far side:' that follows it, before 'Close', with 'The verse before the seam:'. Leave the close paragraph's labels, which already follow N-1. Change no other word. The tags inside boundary_evidence_refs are not part of this order: the class ruling leaves them to one sweep by the orchestrator.
- exact_spans:
  - Onset 5:12, near side:
  - Onset 6:1, near side:
  - stands on the near side of this seam
fact: Class ruling N-1: the near side of a seam is the text before it in reading order and the far side the text after it, for an opening edge and a closing edge alike.
verse: 5:12
- from_findings:
  - L1-W3-010
  - L1-W3-011


## dismissed
(none)

## for_end_review
finding_id: L1-W3-004
lane: L1
what: Whether W3-015 must disclose that the verb of 6:11 is one written form for imperative and indicative, which bears on the rival seam 6:11/6:12 the row records and on its unit_type.
why: A lexical claim not re-read from a line of the extract goes to the end review by this lane's brief.

finding_id: L2-W3-003
lane: L2
what: W3-011.boundary_rationale counts the 5:17 conditional as 'a third' without saying from where; W3-012 is corrected to 'second' of its series, so the two rows will count on different bases.
why: The end review may prefer one stated basis for the ordinal in both rows.

finding_id: L2-W3-009
lane: L2
what: In W3-015 (6:12), W3-004 (4:13), W3-013 (6:5) and the other places the lens lists, a clause with a sliced quotation and a grammatical label carries '(EXTRACTED) [sliced]' with no note that the label is INFERRED.
why: T-c makes the label INFERRED; the bracket convention is used through the part and should be settled once for the book (OW-40: later tier and wording matters go to the end review).


## target_answers
target: 5:1-21 (5:1 variant; 5:12 eph' ho; anacoluthon)
- rows:
  - W3-007
  - W3-008
  - W3-009
  - W3-010
  - W3-011
  - W3-012
follows_disposition: True
- evidence:
  - W3-007..W3-009 tile P10 (5:1-5:11) and W3-010..W3-012 tile P11 (5:12-5:21); no row crosses 5:11/5:12 (spans read by s01).
  - 5:1 variant: W3-007 holds the indicative-or-hortatory question as metadata and decides nothing; the hinge at 5:1 is left to MODEL (rationale and keyword sentences read).
  - 5:12 phrase: row-internal in W3-010 and adjudicated nowhere; its reception note is rewritten under class R (FX-W3-04) and still adopts no reading.
  - Anacoluthon: 5:12 closes no row by itself (W3-010 is 5:12-5:14); the comparison resumes at 5:18, where W3-012 opens. Measured: the comparison pair of 5:12 stands again at 5:18, 5:19 and 5:21 (s05 exact). FX-W3-04 keeps both parenthesis extents live in W3-010's rationale.
  - W3-010 and W3-011, the rows of 5:12-5:17, are medium_low as expected; W3-012 is medium_low too.
  - The fix-up orders that touch these six rows change no span.


## verification
claim: all 26 pinned inputs match the brief's digests
how: s01_setup.py: sha256 of each file's bytes by exact path
result: confirmed

claim: 4:4-4:5 repeat stems of the 4:3 quotation
how: s05_measure.py stem rp 4.1 4.8: dikaiosun at 4:3, 4:5, 4:6; logi at 4:4, 4:5, 4:6, 4:8 and the augmented form elogis at 4:3; pist at 4:5 and the augmented verb episteu at 4:3
result: confirmed

claim: 4:18 opens with a relative pronoun after a full stop at the end of 4:17, and repeats three words of 4:17
how: s05_measure.py ends rp 4.17 4.18 (4:17 endchar U+002E; 4:18 first tokens as quoted in the L1-W3-006 ruling) and exact rp 4.17 4.18 patera,pollon,ethnon: three hits in each verse
result: confirmed

claim: the second person plural begins at 6:11 (W3-015, MEASURED)
how: s05_measure.py exact rp 6.1 6.14 umeis,umon,umin,umas: pronoun forms at 6:11-6:14 only; lex parsing 2295 and 9484: extract lines 9867 and 9880, the verb of 6:3 is second plural in both twins, tier REPORTED. True of the pronoun, false of the person.
result: refuted

claim: 5:17 is the third a fortiori conditional of the series 5:15-5:17 (W3-012)
how: s05_measure.py exact rp 5.1 5.21 ei: 5:10, 5:15, 5:17; stem mallon: 5:9, 5:10, 5:15, 5:17; the series holds two
result: refuted

claim: 5:6 and 5:8 end on the same word; 6:15 repeats the closing phrase of 6:14; the comparison pair of 5:12 returns at 5:18
how: s05_measure.py ends rp 5.6 5.8; tok rp 6.14 -4: and tok rp 6.15 0:12; exact rp 5.12 5.21 os,osper and outos; ends rp 5.17 5.18
result: confirmed

claim: 5:17/5:18 is a plan parent seam (W3-012: 'the plan's own seam')
how: the brief's part facts for W3: internal parent seams 4:25/5:1, 5:11/5:12, 5:21/6:1 only; the class ruling's note that 5:18 is not a parent start
result: refuted

claim: every Greek run in every prose field of the fifteen W3 rows is a substring of a witness verse line
how: s03_part.py W3: 0 misses
result: confirmed

claim: the near/far words of W3 follow N-1
how: read of all fifteen rationales: every onset paragraph uses 'near side' for the row's own first verse; the evidence-ref tags are row-relative in the same way ([WARRANT-onset:far] cites the verse before the span, field of W3-009 read by s05)
result: refuted

claim: every Greek-script run in this deliverable is an exact substring of a verse line of Rom_rp.txt or Rom_sbl.txt
how: s06_build.py: 6 Greek runs tested against the two witness files (0 sub-pieces tested where a run joined two quotations across punctuation); every Greek string entered through a copy placeholder from the rows, a lens file or a witness line, none was typed
result: confirmed


## unresolved_uncertainty
what: The two merges make rows of 8 verses (4:1-4:8) and 10 verses (4:13-4:22); section 6's granularity rule is not among this lane's inputs, and W3-004 itself rejected a ten-verse row.
why_it_matters: If section 6 sets a ceiling the writer must report the conflict upward: C1-R6 and S6-f refuse the seam at 4:17/4:18, and a re-cut of 4:13-4:22 elsewhere would open at 4:16, a device-onset verse with no listed closure before it (C1-R4).

what: Whether the antecedent of the relative that opens 4:18 stands in 4:17 or in 4:16 is a reading; this lane measured only that 4:18 opens with a relative and that both rows call it a link across the seam.
why_it_matters: C1-R6 speaks of a head that depends on the verse before; S6-f reaches the same seam independently on the repeated words.

what: W3's rows introduce the attribution line with different sentences ('Licence attribution, carried as the brief requires and claiming nothing (EXTRACTED):', 'What follows is the licence attribution'); class ruling A-1 asks for the line alone.
why_it_matters: The attribution sweep is the orchestrator's byte work and is ordered here for no row; a fix-up writer should write the A-1 line as the sweep fixes it.

what: The onset tags of boundary_evidence_refs are row-relative, opposite to N-1; FX-W3-10 changes the prose labels only.
why_it_matters: The tag sweep is the orchestrator's under class N; prose and tags will differ in sense until it runs.

what: Of each lens deliverable the findings, summary, target answers and unresolved uncertainty were read whole (evidence items over 380 characters were read to that length); rows_checked, tool_runs and lexical_lines_cited were not read. Of each row boundary_rationale was read whole; other fields by keyword scan and by the script's Greek check.
why_it_matters: The brief says READ whole; a defect or note that lives only in an unread section is not ruled here.


## e19_selfreport
I ran no listing and no glob. Every file was opened by its exact path from the brief or by a path this lane wrote under its own OUT; no tool call named a directory or carried a wildcard.

## limit
one BOSS ruling on one part; candidate-only, non-authorizing research
