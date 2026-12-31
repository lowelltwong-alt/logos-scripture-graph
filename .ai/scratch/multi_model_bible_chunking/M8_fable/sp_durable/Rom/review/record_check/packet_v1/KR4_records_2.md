# KR4: records, file 2 of 9

## W3-013, Romans 6:11-6:14

Ids: public M8-Rom-030, part W3-013; this index keys it as W3-013 (from Rom/close/row_id_crosswalk.v1.json).
W3-013  Rom.6.11-Rom.6.14  confidence: medium_low  (full process, this checkout)
  hardness: 18 in Rom (score 5.393)
  signals: confidence 0.405, boundary_contested 0.3, objections 0.845, escalated 0.94, language 0.4, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset 6:11, the verse after the seam: rp:Rom.6.11 "Οὕτως καὶ ὑμεῖς λογίζεσθε" applies the death-and-life pair of 6:10 to the readers with a second person plural imperative (EXTRACTED) [sliced; mood label (INFERRED)]; within 6:1-6:14 the second person plural pronouns first stand at 6:11 (MEASURED). The verse before the seam: 6:10 closes the paired relative clauses on life toward God (INFERRED). The comparative adverb that opens 6:11 links it to 6:10 and counts against the seam (INFERRED). Interior: 6:12 opens with a prohibition and oun, rp:Rom.6.12 "Μὴ οὖν βασιλευέτω" (EXTRACTED) [sliced], where an RP pilcrow stands and informs only (EXTRACTED). Close 6:14, near side: the antithesis rp:Rom.6.14 "οὐ γάρ ἐστε ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν." (EXTRACTED) [sliced] ends the parent (INFERRED). Far side: 6:15 opens the DIATRIBE_QUESTION in its bare form with its own ME_GENOITO, rp:Rom.6.15 "Τί οὖν;" and rp:Rom.6.15 "Μὴ γένοιτο." (EXTRACTED); the 6:15 question repeats the closing antithesis of 6:14, rp:Rom.6.15 "ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν" where SBLGNT reads sbl:Rom.6.15 "ὑπὸ νόμον ἀλλὰ ὑπὸ χάριν" (EXTRACTED) [sliced], a word link that counts against the seam (INFERRED); the plan sets the parent seam 6:14/6:15 there, grade A, and W4 rows its far side (EXTRACTED) [book_strategy_Rom.md sections 5 and 9].

  STRONGEST ALTERNATIVE REJECTED (the writer's): Ending the row before at 6:11 and opening this one at 6:12, where a prohibition with oun stands and an RP pilcrow informs (EXTRACTED) [for the pilcrow; reading (INFERRED)]. Rejected on balance: the strategy reads the verse-final 'our Lord' phrase of 6:11 as row-internal (EXTRACTED) [section 2], and the second person plural pronoun first stands at 6:11, not 6:12 (MEASURED); 6:12 is a non-family inferential onset that is not on the C1 list (EXTRACTED) [strategy section 2]. The rival stays live and the region 6:11-6:15 is expected medium_low (EXTRACTED) [section 7].

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 23)

  THE RULING IN ITS OWN WORDS (step 23, disputes record; the longest reason given): Paul now applies the argument: "consider yourselves also to be dead to sin" (6:11), and the commands run to 6:14. The live question is whether 6:11 belongs here or closes the passage before, with the new start at 6:12, "Therefore don’t let sin reign". The writer kept 6:11 here, because it is the first verse of the chapter where the Greek uses its separate word for "you", and admitted that it opens with "thus", leaning on 6:10. One reviewer noted that the Greek verb of 6:11 is written the same way when it is a statement (that they do so consider themselves), which would weaken the case for a command there. Both parsing sources read it as a command; whether the notes must mention the other reading was sent to the end review. The end has its own difficulty: the question of 6:15 repeats the last words of 6:14. The plan sets a section break there, and the repetition is now written down as evidence against it.  Other rulings: steps 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.6.11-Rom.6.14
        confidence: medium_low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale", "strongest_rejected_alternative"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L33
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides (OW-3)", "result": "onset 6:11 after 6:10, with the comparative link weighed; close at the A parent seam 6:14/6:15, matching W4-001's onset (ti_oun_bare with me_genoito at 6:15), but the repetition of 6:14's antithesis in 6:15, which W4-001 weighs, goes unweighed here (finding L1-W3-005)"}, {"step": "2 devices", "result": "ti_oun_bare and me_genoito at 6:15 confirmed; the 'our Lord' phrase at 6:11 is RP-only, as the row says: SBLGNT ends 6:11 sbl:Rom.6.11 \"ἐν Χριστῷ ⸀Ἰησοῦ.\""}, {"step": "3 voice extent", "result": "no contested extent"}, {"step": "4 citations and catenae", "result": "no citation"}, {"step": "5 parents, typing, granularity, confidence", "result": "P12 ends at 6:14; paraenesis is in §6; 4 verses; medium_low (§7 names 6:11-6:15); the 6:11 imperative reading is ambiguous (finding L1-W3-004)"}, {"step": "6 disputed passages and reception", "result": "no disputed passage; no rule-7 reading"}, {"step": "7 quotations, tiers, unquoted runs", "result": "15 tagged Greek quotes byte-found; signs 6:11-6:13 and differences 6:11-6:14 as pmarks holds them; pilcrows 6:12, 6:15; one MEASURED claim overreaches (finding L1-W3-002)"}]
        -> sp_durable/Rom/review/landed/lens_L1_W3.json /rows_checked/14
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "15 token-quoted Greek strings (rp 10, sbl 5), each an exact substring of the verse line its token cites in Rom_rp.txt or Rom_sbl.txt (collate mode 'byte' for all; s3_checks.py); verses cited: rp:6:11, rp:6:12, rp:6:13, rp:6:14, rp:6:15, sbl:6:11, sbl:6:12, sbl:6:13, sbl:6:14. No Greek stands outside a token-quoted string."}, {"step": "2 Witness differences", "result": "pmarks sign verses in the span: 6:11, 6:12, 6:13; rp_sbl_differences verses in the span: 6:11, 6:12, 6:13, 6:14; each is written as a bare C:V location in device_notes (script test true). 6:11, 6:12, 6:13 and 6:14 are sliced in both witnesses. The verse-final 'our Lord' phrase of 6:11 is RP only (MEASURED: last-three-word test true in RP, false in SBLGNT, s3_checks.py), and the row says the strategy's signal there is RP only; the rival 6:11/6:12 is not rejected on that word but on the person change and the non-family status of 6:12. The 6:14 antithesis stands in both (elided against full adversative)."}, {"step": "3 Numbering and zones", "result": "Span Rom.6.11-Rom.6.14 on the WEB face, inside its parent; tokens outside the span (seam neighbours, rival seams and anchor ranges, all inside 3:30-6:15) are bare:6.15, rp:6.10, rp:6.15; no sbl: token on 14:24-14:26 and nothing names 16:25."}, {"step": "4 The seam in Greek, from both sides", "result": "Onset 6:10/6:11 as in W3-014. Interior 6:12: negative, oun and a third-singular imperative, rp:Rom.6.12:1 (rom_lemma
~ line 2431, lemma tier REPORTED; rom_parsing line 2431, code CONJ, tier REPORTED), rp:Rom.6.12:2 (rom_lemma line 2432, lemma tier REPORTED; rom_parsing line 2432, code V-PAM-3S, tier REPORTED), twin sbl:Rom.6.12:2 (rom_lemma line 9618, lemma tier REPORTED; rom_parsing line 9618, code V- 3PAD-S--, tier REPORTED). Close 6:14/6:15: 6:14 gives its reason with gar, rp:Rom.6.14:1 (rom_lemma line 2475, lemma tier REPORTED; rom_parsing line 2475, code CONJ, tier REPORTED); 6:15 opens the bare question with its own me genoito (inventory ti_oun_bare and me_genoito at 6:15), and the last five skeleton words of 6:14 return inside 6:15 (MEASURED, s4_build.py: True): the objection is generated from 6:14, a link, while the formula with its answer bears the seam (grade A), as the carried W4 row also states."}, {"step": "5 Marks", "result": "pmarks RP pilcrows in the row's disclosure set (first verse through the verse after the last): 6:12, 6:15; the row states the same. The row cites no WEB paragraph start (count of 'WEB' or 'paragraph' in its fields: 0) and its sign sites are listed as variant locations only; the three mark layers are not conflated."}, {"step": "6 The lexical layer", "result": "The 6:11 verb is imperative second plural in both twins, rp:Rom.6.11:3 (rom_lemma line 2413, lemma tier REPORTED; rom_parsing line 2413, code V-PNM-2P, tier REPORTED), sbl:Rom.6.11:3 (rom_lemma line 9602, lemma tier REPORTED; rom_parsing line 9602, code V- 2PMD-P--, tier REPORTED); the row holds the
~ mood label at INFERRED. The rejected-alternative field says 'the second person plural begins at 6:11' as MEASURED, but a second-plural verb stands at 6:3 (rp:Rom.6.3:1 (rom_lemma line 2295, lemma tier REPORTED; rom_parsing line 2295, code V-PAI-2P, tier REPORTED), sbl:Rom.6.3:1 (rom_lemma line 9484, lemma tier REPORTED; rom_parsing line 9484, code V- 2PAI-P--, tier REPORTED)): finding L2-W3-005."}, {"step": "7 Tiers on Greek claims", "result": "Mark claims EXTRACTED and right (pilcrows at 6:12 and 6:15); 6:12 as a non-family oun onset is EXTRACTED from the strategy (line 59). The rationale puts 'prohibition' under EXTRACTED [sliced] (class finding L2-W3-009)."}]
        -> sp_durable/Rom/review/landed/lens_L2_W3.json /rows_checked/14
   4. L1, claude-opus-5-5: OBJECTED [L1-W3-002]
        kind: DEFECT
        tier: tier
        field: strongest_rejected_alternative
        exact_correction: {"field": "strongest_rejected_alternative", "old": "the second person plural begins at 6:11, not 6:12 (MEASURED)", "new": "the second person plural pronoun first stands at 6:11, not 6:12 (MEASURED)"}
        evidence: ["RP 6:3 opens rp:Rom.6.3 \"Ἢ ἀγνοεῖτε\", a second person plural verb (INFERRED label), so a second person plural stands in P12 before 6:11", "my script audit.py swept 6:1-6:14 for second person plural pronouns and endings: the pronoun first stands at 6:11 (rp:Rom.6.11 \"Οὕτως καὶ ὑμεῖς\"), matching the row's own rationale, which says 'pronouns'", "the MEASURED claim 'the second person plural begins at 6:11' covers the person, which the measurement (pronouns) does not reach"]
        -> sp_durable/Rom/review/landed/lens_L1_W3.json /findings/1
   5. L1, claude-opus-5-5: OBJECTED [L1-W3-004]
        kind: CONCERN
        tier: row
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "with a second person plural imperative (EXTRACTED) [sliced; mood label (INFERRED)]", "new": "with a second person plural verb read here as imperative, though the same form serves the indicative (INFERRED) [sliced (EXTRACTED)]"}
        evidence: ["RP rp:Rom.6.11 \"λογίζεσθε\": the present middle-passive second person plural has one form for imperative and indicative (INFERRED, grammatical label; no morphology layer staged)", "the row's onset warrant and its unit_type paraenesis both lean on reading 6:11 as an imperative; the unambiguous imperatives of the row stand at 6:12-6:13 (rp:Rom.6.12 \"Μὴ οὖν βασιλευέτω\"; rp:Rom.6.13 \"ἀλλὰ παραστήσατε ἑαυτοὺς\")", "the ambiguity bears on the rival seam 6:11/6:12 the row itself records"]
        -> sp_durable/Rom/review/landed/lens_L1_W3.json /findings/3
   6. L1, claude-opus-5-5: OBJECTED [L1-W3-005]
        kind: CONCERN
        tier: row
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "(EXTRACTED); the plan sets the parent seam 6:14/6:15 there", "new": "(EXTRACTED); the 6:15 question repeats the closing antithesis of 6:14, rp:Rom.6.15 \"ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν\" where SBLGNT reads sbl:Rom.6.15 \"ὑπὸ νόμον ἀλλὰ ὑπὸ χάριν\" (EXTRACTED) [sliced], a word link that counts against the seam (INFERRED); the plan sets the parent seam 6:14/6:15 there"}
        evidence: ["rp:Rom.6.14 \"ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν\" closes 6:14 and rp:Rom.6.15 \"ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν\" stands in the 6:15 question: the same bytes (audit.py MINE check, both True)", "6:15 is an RP/SBLGNT difference verse (pmarks_Rom.json rp_sbl_differences) and SBLGNT reads sbl:Rom.6.15 \"ὑπὸ νόμον ἀλλὰ ὑπὸ χάριν\"", "the far-side row W4-001 (read-only context in the brief) weighs this repetition against the 6:14/6:15 seam; this row's close names only the question formula and its me genoito, so the near side of its own close omits a link that counts against the seam (OW-3 both-sides test)"]
        -> sp_durable/Rom/review/landed/lens_L1_W3.json /findings/4
   7. L2, claude-fable-5-2: OBJECTED [L2-W3-005]
        kind: CONCERN
        tier: tier
        field: strongest_rejected_alternative
        exact_correction: {"field": "strongest_rejected_alternative", "old": "the second person plural begins at 6:11", "new": "the second person plural pronouns begin at 6:11"}
        evidence: ["The field says 'the second person plural begins at 6:11, not 6:12 (MEASURED)'. What the script measure supports is the pronoun: second-plural pronouns on the RP skeleton in 6:1-6:14 stand at 6:11, 6:12, 6:13, 6:14 (s4_build.py), first at 6:11, rp:Rom.6.11 \"ὑμεῖς\".", "A second-plural verb stands earlier in the same parent, at 6:3: rp:Rom.6.3:1 (rom_lemma line 2295, lemma tier REPORTED; rom_parsing line 2295, code V-PAI-2P, tier REPORTED) and sbl:Rom.6.3:1 (rom_lemma line 9484, lemma tier REPORTED; rom_parsing line 9484, code V- 2PAI-P--, tier REPORTED), present active indicative second plural in both twins. The MEASURED word covers more than was measured; the row's own rationale and W3-014 word the same fact as 'pronouns'. The rival's rejection (6:11 against 6:12) is not changed."]
        -> sp_durable/Rom/review/landed/lens_L2_W3.json /findings/4
   8. L2, claude-fable-5-2: OBJECTED [L2-W3-009]
        kind: CONCERN
        tier: tier
        field: boundary_rationale
        evidence: ["Class of one pattern, filed once. Strategy section 8 rule 8 tiers a grammatical label INFERRED. Where a clause carries a sliced quotation and a label, several rows write '(EXTRACTED) [sliced]' with no note that the label is INFERRED: W3-015 rationale at 6:12 ('opens with a prohibition and oun'), W3-004 rationale at 4:13 ('a negated gar clause'), W3-013 rationale at 6:5 ('opens a conditional with gar'), W3-014 rationale at 6:5 and 6:8 ('conditionals'), and the refs entries W3-005[0] ('relative pronoun ... (EXTRACTED)') and W3-015[2] ('prohibition with oun ... (EXTRACTED)'). Other clauses of the same rows do add the note ('[sliced; mood label (INFERRED)]').", "Every one of these labels agrees with the lexical layer at REPORTED, for example rp:Rom.6.12:2 (rom_lemma line 2432, lemma tier REPORTED; rom_parsing line 2432, code V-PAM-3S, tier REPORTED) and sbl:Rom.6.12:2 (rom_lemma line 9618, lemma tier REPORTED; rom_parsing line 9618, code V- 3PAD-S--, tier REPORTED) (imperative third singular), rp:Rom.4.18:0 (rom_lemma line 1728, lemma tier REPORTED; rom_parsing line 1728, code R-NSM, tier REPORTED) (relative pronoun), rp:Rom.6.5:0 (rom_lemma line 2334, lemma tier REPORTED; rom_parsing line 2334, code COND, tier REPORTED) (conditional particle). No label is wrong; the tier word is stronger than rule 8 allows for a label without a source line."]
        -> sp_durable/Rom/review/landed/lens_L2_W3.json /findings/8
   9. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB2_W3.json
        why: PB2 accepts part W3 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        (tied to this unit by: the passage this number meant, by the rows file this record's file cites)
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/29
  10. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W3-002]
        disposition: dismissed
        reason: Remedied by the fix-up and verified on the bytes of the FIXUP rows (work/s3.py: the changes record replays from the round-1 rows to the FIXUP rows with no residual difference, and the ordered text stands exactly once). FX-W3-05(a): W3-015 now says the second person plural pronoun first stands at 6:11 (MEASURED). Measured: pronoun forms in 6:1-6:14 stand at 6:11, 6:12, 6:13 and 6:14 only, in both witnesses.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W3.json /rulings/1
  11. part_boss, claude-fable-5-2: ruled [L1-W3-004]
        disposition: for_fable_end_review
        reason: No tier is wrong: W3-015 tiers its mood label (INFERRED), and both parsing schemes give the 6:11 verb as imperative (rom_parsing.v1.jsonl lines 2413 and 9602, tier REPORTED). That the written form also serves the indicative is in no pinned output line (those two lines carry no alternative parse), so by this lane's brief the disclosure question goes to the end review.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W3.json /rulings/3
  12. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W3-005]
        disposition: dismissed
        reason: Remedied by the fix-up and verified on the bytes of the FIXUP rows (work/s3.py: the changes record replays from the round-1 rows to the FIXUP rows with no residual difference, and the ordered text stands exactly once). FX-W3-05(b): W3-015 now names the repetition of the closing antithesis of 6:14 in the 6:15 question as a word link against the seam, with the SBLGNT reading disclosed. Measured: the RP phrase is a substring of RP 6:14 and of RP 6:15, and the SBLGNT phrase of SBLGNT 6:15. The both-sides test agrees with W4-001, which weighs the same repetition; the parent seam is the plan's and stays.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W3.json /rulings/4
  13. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L2-W3-005]
        disposition: dismissed
        reason: Remedied by the fix-up and verified on the bytes of the FIXUP rows (work/s3.py: the changes record replays from the round-1 rows to the FIXUP rows with no residual difference, and the ordered text stands exactly once). Same sentence and measurement as L1-W3-002 (FX-W3-05(a)).
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W3.json /rulings/15
  14. part_boss, claude-fable-5-2: ruled [L2-W3-009]
        disposition: for_fable_end_review
        reason: Class-level convention, unchanged by the fix-up and with no exact correction: whether '(EXTRACTED) [sliced]' after a clause that also carries a grammatical label covers only the quotation. The part validator lists the same places as C8-READING-TIER advisories (35 warnings, none hard). One more place of the class: W3-008 keeps the label 'the same aorist' inside a (MEASURED) bracket and 'verse-final repeated aorist' in observed_substrate_signals.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W3.json /rulings/19
  15. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L1-W3-002]
        disposition: fixup_order
        reason: Class T (T-a): a MEASURED claim reaches no further than the form swept. Measured (s05 exact): RP second-person plural pronoun forms in 6:1-6:14 stand at 6:11, 6:12, 6:13 and 6:14 only, while the verb that opens 6:3 is second person plural in both twins (extract lines 9867 and 9880, rom_parsing.v1.jsonl lines 2295 and 9484, tier REPORTED). The lens's wording by the pronoun is installed.
        ref: FX-W3-05
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W3.json /rulings/1
  16. part_boss, claude-fable-5-2: ruled [L1-W3-004]
        disposition: for_fable_end_review
        reason: The row already tiers its mood label INFERRED ('[sliced; mood label (INFERRED)]'), so no tier is wrong. That the written form of the 6:11 verb also serves the indicative is a lexical claim the lens gave no extract line for, and this lane did not re-read it from the extract.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W3.json /rulings/3
  17. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L1-W3-005]
        disposition: fixup_order
        reason: Both-sides test of the close 6:14/6:15. Measured (s05 tok): RP 6:14 ends νόμον, ἀλλ’ ὑπὸ χάριν. and the question of 6:15 repeats the phrase, νόμον, ἀλλ’ ὑπὸ χάριν;. W3-015 names only the question formula and its answer after the seam and omits this word link against it. The lens's clause is installed; the parent seam is the plan's and does not move.
        ref: FX-W3-05
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W3.json /rulings/4
  18. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L2-W3-005]
        disposition: fixup_order
        reason: Same sentence and same measurement as L1-W3-002; one replacement serves both.
        ref: FX-W3-05
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W3.json /rulings/15
  19. part_boss, claude-fable-5-2: ruled [L2-W3-009]
        disposition: for_fable_end_review
        reason: A class-level convention question with no exact correction: whether '(EXTRACTED) [sliced]' after a clause that also carries a grammatical label covers only the quotation. Class T says a label is INFERRED, but the remedy is one sweep of the bracket notes across rows, which this lane cannot write exactly.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W3.json /rulings/19
  20. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W3-002]
        reason: (the same text as step 10)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W3.json /dismissed/1
  21. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W3-005]
        reason: (the same text as step 12)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W3.json /dismissed/2
  22. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L2-W3-005]
        reason: (the same text as step 13)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W3.json /dismissed/11
  23. disputes record: stated its reason
        listed_because: ["Rom.6.11-Rom.6.14: confidence medium_low", "a question about it was sent to the end review"]
        escalation: The reviewer's question on the verb of 6:11 was sent to the end review by the judge of this part, because the reviewer gave no line of the parsing files for it.
        ruling: {"by": "the writer (claude-opus-5-5, as ordered), kept by the judge of this part (claude-fable-5-2, as ordered)", "decision": "6:11-6:14 stays as the writer drew it.", "reason": "The boundary stayed; the words that 6:14 and 6:15 share were added as evidence against the end, and the claim about 6:11 was narrowed to the pronoun.", "evidence": "Rom/review/landed/ruling_PB_W3.json; Rom/review/landed/ruling_PB2_W3.json"}
        outcome: The boundary did not move; only wording, or the grade, was corrected where the positions say so.
        before_after: No boundary moved: 6:11-6:14 before and after.
        still_open: Whether the notes must say that the verb of 6:11, which both parsing sources read as a command, is written the same way when it is a statement (routed item ROM-FE-PB2-W3-01). It bears on the rival start at 6:12.
        would_change_it: UNAVAILABLE
        story: Paul now applies the argument: "consider yourselves also to be dead to sin" (6:11), and the commands run to 6:14. The live question is whether 6:11 belongs here or closes the passage before, with the new start at 6:12, "Therefore don’t let sin reign". The writer kept 6:11 here, because it is the first verse of the chapter where the Greek uses its separate word for "you", and admitted that it opens with "thus", leaning on 6:10. One reviewer noted that the Greek verb of 6:11 is written the same way when it is a statement (that they do so consider themselves), which would weaken the case for a command there. Both parsing sources read it as a command; whether the notes must mention the other reading was sent to the end review. The end has its own difficulty: the question of 6:15 repeats the last words of 6:14. The plan sets a section break there, and the repetition is now written down as evidence against it.
        story_by: orchestrating session, claude-opus-5-5
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/15
  24. part_boss, claude-fable-5-2: ordered a change [FX-W3-05]
        order: (a) In strongest_rejected_alternative replace the first exact span with: the second person plural pronoun first stands at 6:11, not 6:12 (MEASURED). (b) In boundary_rationale replace the second exact span with: (EXTRACTED); the 6:15 question repeats the closing antithesis of 6:14, rp:Rom.6.15 "ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν" where SBLGNT reads sbl:Rom.6.15 "ὑπὸ νόμον ἀλλὰ ὑπὸ χάριν" (EXTRACTED) [sliced], a word link that counts against the seam (INFERRED); the plan sets the parent seam 6:14/6:15 there.
        exact_spans: ["the second person plural begins at 6:11, not 6:12 (MEASURED)", "(EXTRACTED); the plan sets the parent seam 6:14/6:15 there"]
        fact: The second-person plural pronoun forms of 6:1-6:14 stand at 6:11-6:14 only, and a second-person plural verb opens 6:3; the question of 6:15 repeats the closing phrase of 6:14.
        verse: 6:11
        -> sp_durable/Rom/review/landed/ruling_PB_W3.json /fixup_orders/4
  25. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: MEASURED
        field: strongest_rejected_alternative
        order: FX-W3-05
        evidence: replacement text cut from the order string of ruling_PB_W3.json by script; old span counted once in the landed field
        before: the second person plural begins at 6:11, not 6:12 (MEASURED)
        after: the second person plural pronoun first stands at 6:11, not 6:12 (MEASURED)
        -> sp_durable/Rom/review/landed/fixup_W3_changes.json /changes/21
  26. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: INFERRED
        field: boundary_rationale
        order: FX-W3-05
        evidence: replacement text cut from the order string of ruling_PB_W3.json by script; old span counted once in the landed field; both Greek slices checked as substrings of 6:15 in their witness
        before: (EXTRACTED); the plan sets the parent seam 6:14/6:15 there
        after: (EXTRACTED); the 6:15 question repeats the closing antithesis of 6:14, rp:Rom.6.15 "ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν" where SBLGNT reads sbl:Rom.6.15 "ὑπὸ νόμον ἀλλὰ ὑπὸ χάριν" (EXTRACTED) [sliced], a word link that counts against the seam (INFERRED); the plan sets the parent seam 6:14/6:15 there
        -> sp_durable/Rom/review/landed/fixup_W3_changes.json /changes/22
  27. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: EXTRACTED
        field: boundary_rationale
        order: FX-W3-10
        evidence: work/build.py: label counted once in the onset paragraph (the text before ' Close ') of the landed field; no other word changed by this order
        before: Onset 6:11, near side:
        after: Onset 6:11, the verse after the seam:
        -> sp_durable/Rom/review/landed/fixup_W3_changes.json /changes/49
  28. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: EXTRACTED
        field: boundary_rationale
        order: FX-W3-10
        evidence: work/build.py: label counted once in the onset paragraph (the text before ' Close ') of the landed field; no other word changed by this order
        before: Far side:
        after: The verse before the seam:
        -> sp_durable/Rom/review/landed/fixup_W3_changes.json /changes/50
  29. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W3-01]
        ruling: Rom/review/landed/ruling_PB2_W3.json
        tier: TRANSCRIBED
        what: Whether W3-015 must disclose that the 6:11 verb is one written form for imperative and indicative; it bears on the rival seam 6:11/6:12 and on unit_type paraenesis.
        why: A lexical claim that no pinned output line carries cannot be ruled here; both editions' parses agree on the imperative (REPORTED).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L39
  30. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W3-01]
        ruling: Rom/review/landed/ruling_PB2_W3.json
        tier: TRANSCRIBED
        what: Whether W3-015 must disclose that the 6:11 verb is one written form for imperative and indicative; it bears on the rival seam 6:11/6:12 and on unit_type paraenesis.
        why: A lexical claim that no pinned output line carries cannot be ruled here; both editions' parses agree on the imperative (REPORTED).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L39
  31. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W3-01]
        ruling: Rom/review/landed/ruling_PB2_W3.json
        tier: TRANSCRIBED
        what: Whether W3-015 must disclose that the 6:11 verb is one written form for imperative and indicative; it bears on the rival seam 6:11/6:12 and on unit_type paraenesis.
        why: A lexical claim that no pinned output line carries cannot be ruled here; both editions' parses agree on the imperative (REPORTED).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L39
  32. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W3-01]
        ruling: Rom/review/landed/ruling_PB2_W3.json
        tier: TRANSCRIBED
        what: Whether W3-015 must disclose that the 6:11 verb is one written form for imperative and indicative; it bears on the rival seam 6:11/6:12 and on unit_type paraenesis.
        why: A lexical claim that no pinned output line carries cannot be ruled here; both editions' parses agree on the imperative (REPORTED).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L39
  33. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W3-01]
        ruling: Rom/review/landed/ruling_PB2_W3.json
        tier: TRANSCRIBED
        what: Whether W3-015 must disclose that the 6:11 verb is one written form for imperative and indicative; it bears on the rival seam 6:11/6:12 and on unit_type paraenesis.
        why: A lexical claim that no pinned output line carries cannot be ruled here; both editions' parses agree on the imperative (REPORTED).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L39
  34. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W3-01]
        ruling: Rom/review/landed/ruling_PB2_W3.json
        tier: TRANSCRIBED
        what: Whether W3-015 must disclose that the 6:11 verb is one written form for imperative and indicative; it bears on the rival seam 6:11/6:12 and on unit_type paraenesis.
        why: A lexical claim that no pinned output line carries cannot be ruled here; both editions' parses agree on the imperative (REPORTED).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L39
  35. part_boss, claude-fable-5-2: left open [L1-W3-004]
        what: Whether W3-015 must disclose that the 6:11 verb is one written form for imperative and indicative; it bears on the rival seam 6:11/6:12 and on unit_type paraenesis.
        why: A lexical claim that no pinned output line carries cannot be ruled here; both editions' parses agree on the imperative (REPORTED).
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W3.json /for_fable_end_review/0
  36. part_boss, claude-fable-5-2: left open [L2-W3-009]
        what: The bracket convention '(EXTRACTED) [sliced]' on clauses that also carry a grammatical label, across the rows the lens lists, and the tense label under (MEASURED) in W3-008.
        why: A book-wide convention is settled once, not row by row (OW-40); strategy section 8 rule 8 tiers a grammatical label INFERRED.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W3.json /for_fable_end_review/2
  37. part_boss, claude-fable-5-2: left open [L1-W3-004]
        what: Whether W3-015 must disclose that the verb of 6:11 is one written form for imperative and indicative, which bears on the rival seam 6:11/6:12 the row records and on its unit_type.
        why: A lexical claim not re-read from a line of the extract goes to the end review by this lane's brief.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W3.json /for_fable_end_review/0
  38. part_boss, claude-fable-5-2: left open [L2-W3-009]
        what: In W3-015 (6:12), W3-004 (4:13), W3-013 (6:5) and the other places the lens lists, a clause with a sliced quotation and a grammatical label carries '(EXTRACTED) [sliced]' with no note that the label is INFERRED.
        why: T-c makes the label INFERRED; the bracket convention is used through the part and should be settled once for the book (OW-40: later tier and wording matters go to the end review).
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W3.json /for_fable_end_review/2
  39. low-confidence register: left open
        why_low_confidence: The rival stays live and the region 6:11-6:15 is expected medium_low (EXTRACTED) [section 7]. The comparative adverb that opens 6:11 links it to 6:10 and counts against the seam (INFERRED).
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L606
  40. specialist-review queue: left open
        why_frontier_review_needed: Boundary reasoning on record: The verse before the seam: 6:10 closes the paired relative clauses on life toward God (INFERRED).
        concern_type: contested_between_lanes
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L606
  41. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.6.5-Rom.6.10 and Rom.6.15-Rom.6.18, so moving either boundary moves two units. It sits inside a frame shared with 2 other units of this book. 4 questions on record name it, the widest of them classed one book. The review record names it together with 8 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L606
  language mention (greek_witnesses_differ, boundary_rationale): ...TED); the 6:15 question repeats the closing antithesis of 6:14, rp:Rom.6.15 "ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν" where SBLGNT reads sbl:Rom.6.15 "ὑπὸ νόμον ἀλλὰ ὑπὸ χάριν" (EXTRACTED) [sliced], a word link that counts against the seam (INFER...
  language mention (greek_witnesses_differ, device_notes): ...6:11 is a difference verse on which the rival seam turns: RP ends the verse on the 'our Lord' phrase and SBLGNT ends it on the name with a sign and has no such phrase, rp:Rom.6.11 "ἐν χριστῷ Ἰησοῦ τῷ κυρίῳ ἡμῶν." at the e...
  language mention (greek_witnesses_differ, step 6): ...D); the 6:15 question repeats the closing antithesis of 6:14, rp:Rom.6.15 \"ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν\" where SBLGNT reads sbl:Rom.6.15 \"ὑπὸ νόμον ἀλλὰ ὑπὸ χάριν...
  language mention (greek_witnesses_differ, step 6): ...λλ’ ὑπὸ χάριν\" stands in the 6:15 question: the same bytes (audit.py MINE check, both True)", "6:15 is an RP/SBLGNT difference verse (pmarks_Rom.json rp_sbl_differences) and SBLGNT reads sbl:Ro...
  language mention (greek_witnesses_differ, step 12): ...e repetition of the closing antithesis of 6:14 in the 6:15 question as a word link against the seam, with the SBLGNT reading disclosed. Measured: the RP phrase is a subs...
  language mention (greek_witnesses_differ, step 21): ...e repetition of the closing antithesis of 6:14 in the 6:15 question as a word link against the seam, with the SBLGNT reading disclosed. Measured: the RP phrase is a subs...
  No separate step found for: cross_check, author_response, escalation, final_check, later_audit (it may still be recorded, for example in the disputes record)

