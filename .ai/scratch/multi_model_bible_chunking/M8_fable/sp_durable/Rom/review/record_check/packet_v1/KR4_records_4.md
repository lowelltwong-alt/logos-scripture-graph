# KR4: records, file 4 of 9

## W4-004, Romans 7:7-7:12

Ids: public M8-Rom-034, part W4-004; this index keys it as W4-004 (from Rom/close/row_id_crosswalk.v1.json).
W4-004  Rom.7.7-Rom.7.12  confidence: medium  (full process, this checkout)
  hardness: 61 in Rom (score 3.112)
  signals: confidence 0.071, objections 0.702, escalated 0.631, language 0.4, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset, the verse after the seam 7:7: Τί οὖν ἐροῦμεν (rp:Rom.7.7) (DIATRIBE_QUESTION, formula ti_oun_eroumen), the question Ὁ νόμος ἁμαρτία (rp:Rom.7.7) and the answer Μὴ γένοιτο (rp:Rom.7.7) in the same verse (ME_GENOITO at 7:7) (EXTRACTED). Onset, the verse before the seam 7:6: P14 ends on the NYNI_DE antithesis (EXTRACTED); no ME_GENOITO answer, citation end, catena end, doxology, amen, benediction stands at 7:6 (EXTRACTED) (from the family verse lists of rom_device_inventory.json), and no addressee change stands there (INFERRED), so no listed closure stands in 7:6, and the row opens at the start of parent P15, on the plan's seam, a parent seam graded A (strategy §5; §8 rule 1) (EXTRACTED). Interior: the quotation Οὐκ ἐπιθυμήσεις (rp:Rom.7.7) is introduced at 7:7 by ὁ νόμος ἔλεγεν (rp:Rom.7.7), the inventory's ho_nomos_legei formula of the citation family, which hits 7:7 in both witnesses (EXTRACTED), though 7:7 is absent from the CITATION family list of citation_sweep_constants (EXTRACTED); the citation stays in the row of the argument it serves (strategy §2 ruling 2), and the citation ends with its verse, the argument's voice resuming at 7:8 with ἀφορμὴν δὲ (rp:Rom.7.8) (INFERRED); the Old Testament wording behind it is not staged for this book (UNAVAILABLE). 7:8-7:11 tell of sin and the commandment in past tenses (INFERRED) (the writer had no morphology layer), with διὰ τῆς ἐντολῆς (rp:Rom.7.8) at 7:8 and 7:11 (MEASURED). Close,
~ near side 7:12: Ὥστε ὁ μὲν νόμος ἅγιος (rp:Rom.7.12), a consecutive conclusion that answers the 7:7 question about the law (INFERRED). Close, far side 7:13: a second question, Τὸ οὖν ἀγαθὸν ἐμοὶ γέγονεν θάνατος (rp:Rom.7.13), answered by Μὴ γένοιτο (rp:Rom.7.13) in the same verse (EXTRACTED) (ME_GENOITO at 7:13), the same question, answer and adversative shape that opened 7:7 (INFERRED); SBLGNT reads ⸀ἐγένετο (sbl:Rom.7.13) at 7:13 for RP's verb (EXTRACTED) (difference verse and sign site, slice (MEASURED)). Against the close: 7:13 picks up the adjective of 7:12 (MEASURED) (the stem at 7:12 and 7:13), and its question form stands in neither the DIATRIBE_QUESTION family nor the §2 sweep list (EXTRACTED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): A seam at 7:13/7:14 instead of 7:12/7:13, joining the second question to this row (7:7-7:13) because its answer completes the account of sin working death through the commandment, with the same phrase as 7:8 and 7:11 (MEASURED), and because 7:14 turns to the present tense (INFERRED); strategy §7 names 7:13 and 7:14 as the row-seam candidates (EXTRACTED). Rejected: 7:12 closes on a consecutive conclusion that answers the 7:7 question (INFERRED), and 7:13 opens its own question with a me genoito answer and an adversative, repeating the shape of 7:7 (EXTRACTED) (for the me genoito at 7:13, the parallel is (INFERRED)); 7:14 grounds the 7:13 answer with a causal particle (INFERRED). The rival is close in weight, which holds this row at medium (INFERRED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 13)

  THE RULING IN ITS OWN WORDS (step 13, disputes record; the longest reason given): In 7:7-25 Paul speaks as "I", and readers have never agreed who that "I" is. The writer divided the stretch at 7:13 and 7:21 and ended it at 7:25, and refused to let any view of the "I" decide a break. Verse 7:25 is the hard one: it thanks God, as if the struggle were over, and then says "So then with the mind, I myself serve God’s law, but with the flesh, sin’s law", as if it were not. The best rival is a break before the thanks, at 7:24/7:25; the writer refused it because the cry "Who will deliver me" would lose its answer. Neither reviewer attacked a boundary; both corrected what was said at the edges, such as a link between 7:18 and 7:21 that only one of the two Greek editions has. The boss left every break alone and had the accounts say that the holders of each view are not named, because no source for them was on hand. Where the second half of 7:25 belongs is still open, since a verse cannot be cut in two here.  Other rulings: steps 8, 9, 11, 14

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.7.7-Rom.7.12
        confidence: medium
        fields_that_differ_in_the_closed_unit: ["boundary_rationale"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L37
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "Onset 7:7: ti_oun_eroumen, ti_oun_any and me_genoito at RP and SBLGNT 7:7; far side 7:6 nyni de; A parent seam. Close 7:12/7:13: near side the verse-head consecutive at 7:12 (a non-family inferential named in §2's a2 scope note), tested as the conclusion of its own row; far side the 7:13 question with me_genoito (inventory 7:13); the adjective link 7:12/7:13 is stated against the close. Both sides given."}, {"step": "2 devices", "result": "ho_nomos_legei (family citation) hits RP and SBLGNT 7:7 and no citation_sweep_constants list carries 7:7, as the row says (s04_checks.py); strategy line 253 reports 7:7 among formula-opened quotations in neither list (REPORTED by check lane C1), as the row says."}, {"step": "3 voice extent", "result": "First person singular from 7:7; the 'I' is a §8 rule 4 contested extent and §8 rule 7 divided reading: the row lists rival referents and decides none, but claims an attribution it does not give (L1-W4-006)."}, {"step": "4 citations and catenae", "result": "The 7:7 quotation stays in the row of the argument it serves (§2 ruling 2), ends with 7:7, and the argument's voice resumes at 7:8 with its particle; no C4 catena."}, {"step": "5 parents, typing, granularity, confidence", "result": "Inside P15; 6 verses; diatribe_exchange fits. medium: A near seam; internal far seam with the §7-named rival 7:13/7:14 recorded and weighed; not above its evidence."}, {"step": "6 disputed passages
~ and reception", "result": "The 'I' of 7:7-25 is reported neutrally and moves no seam; attribution gap raised as L1-W4-006."}, {"step": "7 quotations, tiers, unquoted runs", "result": "Greek runs verified; the verse-division difference at 7:9/7:10 is disclosed (pmarks: 7:9, 7:10 difference verses; no sign site in 7:7-7:12). The phrase cited to rp:Rom.7.13 for a claim about 7:8 and 7:11 is raised as L1-W4-004; the addressee-change negative at 7:6 as L1-W4-005."}]
        -> sp_durable/Rom/review/landed/lens_L1_W4.json /rows_checked/3
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "20 Greek runs in the prose fields, each an exact substring of the witness verse its token cites (RP 7:7, 7:8, 7:9, 7:10, 7:12, 7:13; SBLGNT 7:9, 7:10, 7:13); 0 failures (work/s04_check.py). One token names 7:13 for a phrase the clause places at 7:8 and 7:11: finding L2-W4-002."}, {"step": "2 Witness differences", "result": "Difference verses 7:9 and 7:10 (no sign site in the span): the script's word diff shows the same three words closing RP's 7:9 and opening SBLGNT's 7:10, a verse-division difference, as the row says; no warrant rests on it. The close's far side 7:13 is a difference verse and sign site (RP perfect, SBLGNT signed aorist of the same verb) and the row discloses the SBLGNT form; the question and me genoito of 7:13 stand in both."}, {"step": "3 Numbering and zones", "result": "Span Rom.7.7-Rom.7.12 on the WEB face; tokens name 7:6-7:13; no zone verse."}, {"step": "4 The seam in Greek, from both sides", "result": "Onset 7:7: ti oun eroumen, the question and me genoito in one verse, both witnesses; 7:6 ends on the nyni de antithesis; the Greek bears the seam. Close 7:12/7:13: 7:12 opens hoste with men (a consecutive conclusion, with no answering de in the verse); 7:13 opens to oun agathon, an inferential oun that takes up the adjective of 7:12 (stem at 7:12 and 7:13 in both witnesses) and is answered by me genoito. Tested first as a conclusion, the oun of 7:13 draws its question from 7:12, which tells against the
~ close; the me genoito shape tells for it. The row records both. The phrase 'through the commandment' stands at 7:8, 7:11 and 7:13 in both witnesses, a further link across the close."}, {"step": "5 Marks", "result": "Row claims RP pilcrow at 7:7, WEB starts 7:7 and 7:13, difference verses 7:9 and 7:10, no sign verse: all equal pmarks (SAME x4). The pilcrow at the onset informs only."}, {"step": "6 The lexical layer", "result": "The row's 'past tenses in 7:8-7:11 (no morphology layer staged)': the parsing output, staged for this review, gives the indicatives of 7:8-7:11 as aorist or imperfect in both witnesses (RP codes ADI; IAI AAI 2AAI; API; AAI AAI; SBLGNT the same tenses under its own verse division), REPORTED; the label holds. 7:7 formula verb: future indicative first plural (rom_parsing line 2783; the SBLGNT token carries contested_keys in the lemma output, line 9967, and no meaning is taken from it). 7:13: RP V-2RAI-3S (line 2887), SBLGNT V- 3AMI-S-- (line 10071)."}, {"step": "7 Tiers on Greek claims", "result": "ME_GENOITO at 7:7 and 7:13 and the citation formula ho_nomos_legei at 7:7 are EXTRACTED and match the inventory in both witnesses; 7:7 is not in CITATION_PAIRS and 7:13 is not in DIATRIBE_QUESTION_PAIRS, as the row says. Tense labels are INFERRED. The phrase count at 7:8 and 7:11 is MEASURED and true; its token is the subject of finding L2-W4-002."}]
        -> sp_durable/Rom/review/landed/lens_L2_W4.json /rows_checked/3
   4. L1, claude-opus-5-5: OBJECTED [L1-W4-004]
        kind: CONCERN
        tier: byte
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "(rp:Rom.7.13) at 7:8 and 7:11", "new": "(rp:Rom.7.8) at 7:8 and 7:11"}
        evidence: ["the phrase stands at Rom_rp.txt Rom.7.8 \"διὰ τῆς ἐντολῆς\", Rom_rp.txt Rom.7.11 \"διὰ τῆς ἐντολῆς\" and also at Rom.7.13 (s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json: 'dia tes entoles' at 7:8, 7:11, 7:13)", "the claim names 7:8 and 7:11 but cites rp:Rom.7.13, a verse outside the span Rom.7.7-Rom.7.12; the suite's refs_mirror classes it a far-side citation"]
        -> sp_durable/Rom/review/landed/lens_L1_W4.json /findings/3
   5. L1, claude-opus-5-5: OBJECTED [L1-W4-005]
        kind: CONCERN
        tier: tier
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "benediction or addressee change stands at 7:6 (EXTRACTED) (from the family verse lists of rom_device_inventory.json)", "new": "benediction stands at 7:6 (EXTRACTED) (from the family verse lists of rom_device_inventory.json), and no addressee change stands there (INFERRED)"}
        evidence: ["rom_device_inventory.json formulae: no family list records an addressee change; the inventory carries formula keys, so a negative about an addressee change at 7:6 cannot be read from those lists (s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json: formula keys hitting 6:14-8:18 are ti_oun_eroumen, ti_oun_any, ti_oun_bare, e_agnoeite, ouk_oidate_any, me_genoito, thanksgiving_eucharisto, charis_to_theo, ho_nomos_legei, ara_oun, nyni_de, adelphoi_any, adelphoi_mou)", "book_strategy_Rom.md §8 rule 8: a negative claim is EXTRACTED when read from an inventory list; an addressee change is a reading of the text (INFERRED)"]
        -> sp_durable/Rom/review/landed/lens_L1_W4.json /findings/4
   6. L1, claude-opus-5-5: OBJECTED [L1-W4-006]
        kind: DEFECT
        tier: row
        field: device_notes
        exact_correction: {"field": "device_notes", "old": "each attributed to the traditions that hold it and none adopted here (REPORTED)", "new": "none adopted here (REPORTED); the traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE)"}
        evidence: ["book_strategy_Rom.md §8 rule 7 lists 'the I of 7:7-25' and requires each divided reading to be attributed to its tradition; the §7 target disposition: 'attributes its referent to the traditions that read it'", "W4_rows.jsonl W4-004 device_notes lists five readings by label and says they are 'each attributed to the traditions that hold it', but names no tradition, interpreter or source for any of them", "book_strategy_Rom.md §11: no apparatus, version or reception source is staged, so an attribution cannot be grounded in the pinned bytes"]
        -> sp_durable/Rom/review/landed/lens_L1_W4.json /findings/5
   7. L2, claude-fable-5-2: OBJECTED [L2-W4-002]
        kind: CONCERN
        tier: wording
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "διὰ τῆς ἐντολῆς (rp:Rom.7.13) at 7:8 and 7:11", "new": "διὰ τῆς ἐντολῆς (rp:Rom.7.8) at 7:8 and 7:11"}
        evidence: ["Rom/writer/W4_rows.jsonl line 4, boundary_rationale: \"διὰ τῆς ἐντολῆς (rp:Rom.7.13) at 7:8 and 7:11 (MEASURED)\": the clause locates the phrase at 7:8 and 7:11 and cites it from 7:13, the verse after the row (span Rom.7.7-Rom.7.12)", "work/s07_build.py: the three-word phrase is an exact substring of Rom_rp.txt Rom.7.8, Rom.7.11 and Rom.7.13 and of Rom_sbl.txt at the same three verses; work/s04_check.py skeleton sweep of chapter 7 -> RP 7:8, 7:11, 7:13; SBL 7:8, 7:11, 7:13", "The quotation is byte-exact at the cited verse, so this is no splice defect; the token names a verse the clause does not, and the third occurrence, across the row's close seam 7:12/7:13, is stated only in strongest_rejected_alternative. rp:Rom.7.8 already stands in this field."]
        -> sp_durable/Rom/review/landed/lens_L2_W4.json /findings/1
   8. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB_W4.json
        why: PB accepts part W4 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/33
   9. part_boss, claude-fable-5-2: ruled [L1-W4-004]
        disposition: correction
        reason: Byte finding confirmed. Measured (s05 tok): the three-word phrase stands in RP 7:8 and 7:11, the two verses the clause names, and the clause cites it from 7:13, outside the span. The token is corrected to the first verse named.
        ref: 7
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W4.json /rulings/3
  10. part_boss, claude-fable-5-2: ruled [L1-W4-005]
        disposition: correction
        reason: Class T, as L1-W4-002, at 7:6.
        ref: 8
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W4.json /rulings/4
  11. part_boss, claude-fable-5-2: ruled [L1-W4-006]
        disposition: correction
        reason: Class R (R-1, R-3, R-4, R-5): the note says each reading of the 'I' is 'attributed to the traditions that hold it' and names none; R-5 removes that claim and R-3 supplies the UNAVAILABLE statement. The lens kept (REPORTED) for the description; under R-4 a description from no staged source is ASSUMED, and under R-1 only the strategy's listing is EXTRACTED. No reading is adopted.
        ref: 10
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W4.json /rulings/5
  12. part_boss, claude-fable-5-2: ruled [L2-W4-002]
        disposition: correction
        reason: Same clause and same measurement as L1-W4-004; one replacement serves both.
        ref: 7
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W4.json /rulings/19
  13. disputes record: stated its reason
        listed_because: ["Rom.7.13-Rom.7.20: confidence medium_low", "Rom.7.21-Rom.7.25: confidence medium_low", "Rom.8.1-Rom.8.8: confidence medium_low", "a reviewer questioned the boundary or the reasons given for it"]
        escalation: The corrections went to the boss as points of fact. The question of the unnamed views was settled for the whole book by a class ruling. The plan itself sends the place of 7:25b to the final review.
        ruling: {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "No verse boundary changed and no grade changed.", "reason": "The boss (claude-fable-5-2) confirmed the link as one-sided: ‘the word link against the close 7:20/7:21 is RP's alone’. On the ‘I’: ‘The 'I' is held as a form of the text (INFERRED) and its referent decided nowhere; no row uses it as a seam reason.’ Of the plan's two candidates at 7:13 and 7:14, the ruling states only ‘the seam stands at 7:12/7:13 and the rival 7:13/7:14 is recorded’. Why 7:13 beats 7:14 is given by the writer, not by the boss: the ‘for’ of 7:14 gives the ground of the answer in 7:13, so a break at 7:14 would cut the question off from the ground of its answer.", "evidence": "Rom/review/landed/ruling_PB_W4.json"}
        outcome: The boundary did not move. No verse boundary changed and no grade changed. The accounts now mark the link of 7:18 as RP's alone, name 7:8 where they had cited 7:13 by mistake, and state that no source for the views of the "I" was on hand.
        before_after: (part of the text of step 13, word for word)
        still_open: “Where does 7:25b belong, given that the verse face cannot split 7:25?” stands in the plan's own list for the final review and is routed item ROM-FE-STRAT-03, open. The second formula at 7:25 is routed item ROM-FE-PB-W4-02. A numbering that allowed half verses would let the rivals at 7:25 be tested. Whether the plan's grade for the break before 7:7 may stand, since nothing on the list of closing signs stands in the verse before, is routed item ROM-FE-TB-01; the second reviewer had left to the boss whether a start may rest on the plan's break alone.
        would_change_it: UNAVAILABLE
        story: In 7:7-25 Paul speaks as "I", and readers have never agreed who that "I" is. The writer divided the stretch at 7:13 and 7:21 and ended it at 7:25, and refused to let any view of the "I" decide a break. Verse 7:25 is the hard one: it thanks God, as if the struggle were over, and then says "So then with the mind, I myself serve God’s law, but with the flesh, sin’s law", as if it were not. The best rival is a break before the thanks, at 7:24/7:25; the writer refused it because the cry "Who will deliver me" would lose its answer. Neither reviewer attacked a boundary; both corrected what was said at the edges, such as a link between 7:18 and 7:21 that only one of the two Greek editions has. The boss left every break alone and had the accounts say that the holders of each view are not named, because no source for them was on hand. Where the second half of 7:25 belongs is still open, since a verse cannot be cut in two here.
        story_by: the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader
        story_date: 2026-12-14
        (this record speaks of 5 units)
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/18
  14. disputes record: stated its reason
        listed_because: ["only a wording question, sent to the end review"]
        escalation: The remark was sent to the end review by the session that ran the close, as a wording question.
        ruling: {"by": "the writer (claude-opus-5-5, as ordered), kept by the judge of this part (claude-fable-5-2, as ordered); the wording question has no ruling yet", "decision": "7:7-7:12 stays as the writer drew it.", "reason": "No judge ruled on the remark about 7:9-10; it was found at the close, when only false facts were still changed, and it is true verse by verse.", "evidence": "Rom/fable_end_review/routed_items.v4.jsonl"}
        outcome: The boundary did not move; only wording, or the grade, was corrected where the positions say so.
        before_after: No boundary moved: 7:7-7:12 before and after.
        still_open: Whether the notes should say at 7:9-10 that the editions divide the verses differently. It waits for the end review.
        would_change_it: UNAVAILABLE
        story: The boundary was not in question here; the notes were. The reviewers made four objections to them, and all were answered: two named the same wrong verse and one a claim that each view of the "I" had been given to those who hold it, which the entry on Romans 7:7-8:1 tells; the fourth asked that the absence of a change of address at 7:6 be marked as a reading, and it was. One remark is left. The notes on 7:7-12 say that one Greek edition prints a word in 7:9-10 that the other lacks. Both print the clause, but one ends 7:9 with the words "and I died", and the other opens 7:10 with the same words in Greek. One of the two last readers of the whole book found that the remark is true verse by verse but misleading as put. The correction was left for the end review. The boundary itself is told in the entry on Romans 7:7-8:1, under the break at 7:12/7:13.
        story_by: orchestrating session, claude-opus-5-5
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/19
  15. close_lane, claude-opus-5-5: checked
        severity: low
        tier: MEASURED (the text stands in the row); INFERRED (the grade)
        field: device_notes
        proposed_cure: Say 'the witnesses divide the verses differently' at both places.
        defective_text: where one witness prints a word the other lacks
        byte_evidence: At 7:9-7:10 both witnesses print the clause ἐγὼ δὲ ἀπέθανον; RP ends 7:9 with it and SBLGNT opens 7:10 with it. Verse by verse the sentence is true, but neither witness lacks the words; the row's own signal list says it rightly, as a verse-division difference.
        -> sp_durable/Rom/merged_close/lane_b_e1/final_check.json /residual/4
  16. close_lane, claude-opus-5-5: checked
        severity: low
        tier: MEASURED (the text stands in the row); INFERRED (the grade)
        field: device_notes
        proposed_cure: Say 'the witnesses divide the verses differently' at both places.
        defective_text: where one witness prints a word the other lacks
        byte_evidence: At 7:9-7:10 both witnesses print the clause ἐγὼ δὲ ἀπέθανον; RP ends 7:9 with it and SBLGNT opens 7:10 with it. Verse by verse the sentence is true, but neither witness lacks the words; the row's own signal list says it rightly, as a verse-division difference.
        -> sp_durable/Rom/merged_close/lane_b_e1/postcheck.json /residual/4
  17. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-11]
        ruling: Rom/merged_close/lane_b_e1/postcheck.json
        tier: REPORTED
        what: W4-004 says of 7:9-7:10 that one witness prints a word the other lacks. Both print the clause; they divide the verses differently. Say so at both places?
        why: True verse by verse, misleading as put; the row's own list of signs says it rightly.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L131
  18. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-11]
        ruling: Rom/merged_close/lane_b_e1/postcheck.json
        tier: REPORTED
        what: W4-004 says of 7:9-7:10 that one witness prints a word the other lacks. Both print the clause; they divide the verses differently. Say so at both places?
        why: True verse by verse, misleading as put; the row's own list of signs says it rightly.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L131
  19. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-11]
        ruling: Rom/merged_close/lane_b_e1/postcheck.json
        tier: REPORTED
        what: W4-004 says of 7:9-7:10 that one witness prints a word the other lacks. Both print the clause; they divide the verses differently. Say so at both places?
        why: True verse by verse, misleading as put; the row's own list of signs says it rightly.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L131
  20. routed to the end-of-campaign review, claude-opus-5-5: left open [ROM-FE-LATE-11]
        ruling: Rom/merged_close/lane_b_e1/postcheck.json
        tier: REPORTED
        what: W4-004 says of 7:9-7:10 that one witness prints a word the other lacks. Both print the clause; they divide the verses differently. Say so at both places?
        why: True verse by verse, misleading as put; the row's own list of signs says it rightly.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L131
  language mention (greek_witnesses_differ, boundary_rationale): ...(EXTRACTED) (ME_GENOITO at 7:13), the same question, answer and adversative shape that opened 7:7 (INFERRED); SBLGNT reads ⸀ἐγένετο (sbl:Rom.7.13) at 7:13 for RP's verb (EXTRACTED) (difference verse and sign site, slice (MEASURED))....
  language mention (greek_witnesses_differ, device_notes): ...ened quotations in neither list (REPORTED); the inventory formula hit is a fact of the inventory (EXTRACTED). SBLGNT reads at 7:9 otherwise than RP: RP ἀνέζησεν, ἐγὼ δὲ ἀπέθανον (rp:Rom.7.9), SBLGNT reads ἀνέζησεν (sbl:Rom.7.9), whe...
  No separate step found for: cross_check, author_response, escalation, change, later_audit (it may still be recorded, for example in the disputes record)

