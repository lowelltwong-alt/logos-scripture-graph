# KR5: records, file 2 of 7

## W5-002, Romans 8:26-8:27

Ids: public M8-Rom-041, part W5-002; this index keys it as W5-002 (from Rom/close/row_id_crosswalk.v1.json).
W5-002  Rom.8.26-Rom.8.27  confidence: medium_low  (full process, this checkout)
  hardness: 11 in Rom (score 5.915)
  signals: confidence 0.405, boundary_contested 0.6, objections 0.702, escalated 0.631, language 1.0, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset 8:26, near side: 8:25 closes the waiting and hope chains, neither of which recurs after 8:25 in the swept range (w5_sweep.py) (MEASURED). Far side: RP "Ὡσαύτως δὲ καὶ τὸ πνεῦμα" (rp:Rom.8.26) (EXTRACTED) gives a comparative connective and a new grammatical subject, the Spirit (INFERRED); an RP pilcrow stands at 8:26 and informs only (pmarks_Rom.json) (EXTRACTED). Against the seam: the groaning stem joins 8:22, 8:23 and 8:26 (MEASURED), and the comparative ties the Spirit's help to the groaning before it (INFERRED). Close 8:27: the simplex of 8:26's compound intercession verb stands here, RP "ὅτι κατὰ θεὸν ἐντυγχάνει ὑπὲρ ἁγίων" (rp:Rom.8.27) (EXTRACTED), and rounds off the Spirit unit (INFERRED). Far side: 8:28 opens RP "Οἴδαμεν δὲ ὅτι" (rp:Rom.8.28) (EXTRACTED) on a new subject, God's purpose working everything toward good for the called (INFERRED). No inventory formula and no RP pilcrow mark 8:28 (rom_device_inventory.json, pmarks_Rom.json) (EXTRACTED), so this close rests on a change of subject alone and is held at medium_low (INFERRED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): One row 8:26-8:30 joining the Spirit's intercession to the purpose chain: rejected because 8:28 turns to a new subject and 8:29-8:30 form a closed chain of their own (INFERRED). The rival is close: no inventory device marks either 8:26 or 8:28 (EXTRACTED), and 8:28 repeats the knowledge verb that opens 8:22 inside the previous row, RP "Οἴδαμεν" (rp:Rom.8.22) at 8:22 and "Οἴδαμεν" (rp:Rom.8.28) at 8:28 (EXTRACTED), so the same opener does not mark a row there (INFERRED). The knowledge verb also stands inside this row, negated at 8:26, RP "οὐκ οἴδαμεν" (rp:Rom.8.26), and at 8:27, RP "οἶδεν" (rp:Rom.8.27) (EXTRACTED), so the not-knowing of 8:26 and the knowing of 8:28 face each other across the close (INFERRED), a further link in favour of the rival (INFERRED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 14)

  THE RULING IN ITS OWN WORDS (step 14, disputes record; the longest reason given): Two verses stand alone here: the Spirit helps our weakness and prays for us (8:26-27). At the start, "in the same way" ties 8:26 to the groaning of creation and of believers before it. At the end, nothing marks 8:28 except that the subject changes to God's purpose. The writer said the rival, one passage 8:26-30, is close, and graded these verses fairly low. Both reviewers found one more link for that rival: "we don’t know" in 8:26 is faced by "we know" in 8:28. The judge had it written into the record and left the break where it was. No one asked to move it. Whether the passage after it, 8:28-30, should carry the same low grade was sent to the end review.  Other rulings: steps 9, 10, 12

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.8.26-Rom.8.27
        confidence: medium_low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale", "strongest_rejected_alternative"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L44
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "8:25/8:26 as in W5-001; 8:27/8:28: close rests on a subject change only, no formula key and no pilcrow at 8:28 (confirmed); knowledge stem 8:26 (negated), 8:27, 8:28 crosses the close unweighed (L1-W5-003)"}, {"step": "2 devices", "result": "no inventory formula key at 8:26, 8:27 or 8:28 (confirmed); Spirit stem 8:23, 8:26, 8:27 confirmed (pneum- also at 8:16 and 9:1 outside the claim range)"}, {"step": "3 voice extent", "result": "first-person plural in Paul's voice; no interlocutor; no WEB mark used"}, {"step": "4 citations and catenae", "result": "no citation in 8:26-8:27"}, {"step": "5 parents, typing, granularity, confidence", "result": "P17; 2 verses, section 6 lower bound; argument; medium_low consistent with its own subject-change close"}, {"step": "6 disputed passages and reception", "result": "8:26 difference and sign site, 8:27 difference not a sign site, both disclosed as the 6-8 target directs; manuscript readings stated UNAVAILABLE"}, {"step": "7 quotations, tiers, unquoted runs", "result": "quotes found; signs: 8:26 listed; 'sBLGNT's' case error (L1-W5-004)"}]
        -> sp_durable/Rom/review/landed/lens_L1_W5.json /rows_checked/1
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 splices", "result": "13 quoted Greek strings in the row's fields (9 cited rp, 4 cited sbl), each an exact substring of the verse line it cites in Rom_rp.txt or Rom_sbl.txt across Rom.8.26-Rom.8.27 and its neighbour verses; no Greek stands outside a cited quotation (work/s2_verify.py section A); the suite's normalizer reports defects=0 for the part."}, {"step": "2 witness differences", "result": "pmarks_Rom.json sign verses in Rom.8.26-Rom.8.27: 8:26; device_notes lists each as a bare location. Difference verses in the span: 8:26, 8:27; device_notes carries an sbl-cited reading at each. RP quotations in the warrant fields at a difference verse: 4, of which 0 do not stand in the SBLGNT skeleton (work/s5_build.py, rom_lib.skeleton)."}, {"step": "3 numbering and zones", "result": "Span Rom.8.26-Rom.8.27 on the WEB face, inside chapters 8-9 where WEB, RP and SBLGNT print every verse at the same ref; 17 witness tokens (13 rp, 4 sbl, 0 web), every one inside 8:17-9:30; no token on 14:24-14:26 and none naming 16:25 (work/s3_probe.py)."}, {"step": "4 seam in Greek, both sides", "result": "Onset 8:25/8:26: \"Ὡσαύτως δὲ καὶ\" (rp:Rom.8.26) turns and links, as under W5-001; neutral to slightly against. Close 8:27/8:28: 8:28 opens \"Οἴδαμεν δὲ\" (rp:Rom.8.28), the knowledge verb with the weak adversative particle, the same in both witnesses; the same verb stands inside this row at 8:26, \"οἴδαμεν\" (rp:Rom.8.26), and at 8:27, \"οἶδεν\" (rp:Rom.8.27), a link
~ across the seam that neither row names; the Greek tells mildly against (finding L2-W5-003)."}, {"step": "5 marks", "result": "pmarks_Rom.json over Rom.8.26-Rom.8.27 and the verse after it (8:28): RP pilcrows at 8:26; WEB paragraph starts at 8:26, 8:28. Every pilcrow, WEB-start and sign claim of the row, positive or negative, agrees with these lists; the row keeps the three mark types apart and uses the pilcrow to inform only."}, {"step": "6 lexical layer", "result": "8:26's verb of intercession, \"ὑπερεντυγχάνει\" (rp:Rom.8.26) (rom_lemma.v1.jsonl line 3553, key G5241), and 8:27's, \"ἐντυγχάνει\" (rp:Rom.8.27) (line 3572, key G1793), are two lexemes, so 8:26's verb does not itself return at 8:27 (finding L2-W5-002); the simplex stands again at 8:34 (line 3690). The onset noun of 8:26 is parsed nominative singular neuter by both twins (rom_parsing.v1.jsonl lines 3536 and 10711), which supports the subject reading. The Spirit noun stands at 8:23, 8:26, 8:27 inside P17 (lines 3491, 3536, 3552, 3568), as the row lists, and next at 9:1 (line 3788), outside the parent."}, {"step": "7 tiers on Greek claims", "result": "The unit-closing reading at 8:27 is tiered INFERRED in refs [2]; UNAVAILABLE on the manuscript readings behind the 8:26 signs fits the unread apparatus; refs [1] and [3] put a subject reading under EXTRACTED (finding L2-W5-008); device_notes miscases SBLGNT once (finding L2-W5-010)."}]
        -> sp_durable/Rom/review/landed/lens_L2_W5.json /rows_checked/1
   4. L1, claude-opus-5-5: OBJECTED [L1-W5-003]
        kind: CONCERN
        tier: row
        field: strongest_rejected_alternative
        exact_correction: {"field": "strongest_rejected_alternative", "old": "so the same opener does not mark a row there (INFERRED).", "new": "so the same opener does not mark a row there (INFERRED). The knowledge verb also stands inside this row, negated at 8:26, RP \"οὐκ οἴδαμεν\" (rp:Rom.8.26), and at 8:27, RP \"οἶδεν\" (rp:Rom.8.27) (EXTRACTED), so the not-knowing of 8:26 and the knowing of 8:28 face each other across the close (INFERRED), a further link in favour of the rival (INFERRED)."}
        evidence: ["Rom_rp.txt Rom.8.26 holds \"οὐκ οἴδαμεν\" (rp:Rom.8.26); Rom.8.27 holds \"οἶδεν\" (rp:Rom.8.27); Rom.8.28 opens \"Οἴδαμεν δὲ\" (rp:Rom.8.28)", "s03_check.py on the RP skeleton: knowledge stem (oid-) hits 8:22, 8:26, 8:27, 8:28", "W5-002 weighs only the 8:22/8:28 repetition; the not-knowing of 8:26 against the knowing of 8:28, which crosses this row's own close 8:27/8:28, goes unweighed"]
        -> sp_durable/Rom/review/landed/lens_L1_W5.json /findings/2
   5. L1, claude-opus-5-5: OBJECTED [L1-W5-004]
        kind: DEFECT
        tier: wording
        field: device_notes
        exact_correction: {"field": "device_notes", "old": "sBLGNT's", "new": "SBLGNT's"}
        evidence: ["W5-002 device_notes reads \"sBLGNT's\" for the siglum SBLGNT (case error in the witness name)"]
        -> sp_durable/Rom/review/landed/lens_L1_W5.json /findings/3
   6. L2, claude-fable-5-2: OBJECTED [L2-W5-002]
        kind: CONCERN
        tier: row
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "the intercession verb of 8:26 returns", "new": "the simplex of 8:26's compound intercession verb stands here"}
        evidence: ["Rom_rp.txt: the verb of intercession in Rom.8.26 is \"ὑπερεντυγχάνει\" (rp:Rom.8.26) (word 21) and in Rom.8.27 it is \"ἐντυγχάνει\" (rp:Rom.8.27) (word 14): two different words, a compound and its simplex.", "rom_lemma.v1.jsonl line 3553 (rp:Rom.8.26:21, lexeme key G5241, lemma tier REPORTED) against line 3572 (rp:Rom.8.27:14, lexeme key G1793, lemma tier REPORTED); SBLGNT side lines 10728 and 10745 carry the same two keys (the SBLGNT key link is INFERRED by the layer).", "The row says 'the intercession verb of 8:26 returns' at 8:27. On the bytes 8:26's verb does not return; its simplex stands at 8:27 and again at 8:34, \"ἐντυγχάνει\" (rp:Rom.8.34) (rom_lemma.v1.jsonl line 3690, key G1793). The cognate link is real, so the close may stand; the wording overstates it.", "boundary_evidence_refs entry [2] carries the same phrase ('intercession verb of 8:26 returns') and needs the same change: 'rp:Rom.8.27 (the simplex of 8:26's compound intercession verb stands here, unit closes) (INFERRED)'."]
        -> sp_durable/Rom/review/landed/lens_L2_W5.json /findings/1
   7. L2, claude-fable-5-2: OBJECTED [L2-W5-010]
        kind: DEFECT
        tier: wording
        field: device_notes
        exact_correction: {"field": "device_notes", "old": "sBLGNT's", "new": "SBLGNT's"}
        evidence: ["W5-002 device_notes writes the secondary witness's siglum as 'sBLGNT' ('sBLGNT's', before the second 8:26 reading). The witness is SBLGNT in strategy section 3, in the row's attribution line and everywhere else in the row. No fact changes."]
        -> sp_durable/Rom/review/landed/lens_L2_W5.json /findings/9
   8. comparison of two editions (script): LANGUAGE DISAGREEMENT
        verse: Rom.8.27
        differs_in: ["case"]
        rp: {"word": "τί", "code": "I-NSN", "parse": "case: Nominative", "source": "the Byzantine edition's own parsing (A:ROM.csv)"}
        sblgnt: {"word": "τί", "code": "RI ----ASN-", "parse": "case: accusative", "source": "MorphGNT's parsing of SBLGNT (B:66-Ro-morphgnt.txt)"}
        boundary_rests_on_it: NO: the break after 8:27 rests on the change of subject at 8:28; the case of "what" in 8:27 plays no part
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/decision_trail/greek_disagreements.v1.json /pairs/9
   9. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB_W5.json
        why: PB accepts part W5 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/40
  10. part_boss, claude-fable-5-2: ruled [L1-W5-003]
        disposition: correction
        reason: Both-sides test of the close 8:27/8:28. Measured (s05 exact): the two forms of the knowledge verb stand at 8:22, 8:26, 8:27 and 8:28 in both witnesses; the lemma layer's edition words were re-read at extract lines 15076, 15171 and 15239 (REPORTED). W5-002 weighs only the 8:22/8:28 repetition. The lens's sentence is installed; the seam does not move.
        ref: 2
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /rulings/2
  11. part_boss, claude-fable-5-2: ruled [L1-W5-004]
        disposition: for_fable_end_review
        reason: Wording that changes no fact (OW-40): a miscased siglum.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /rulings/3
  12. part_boss, claude-fable-5-2: ruled [L2-W5-002]
        disposition: correction
        reason: Confirmed. Measured (s05 tok; lemma layer edition words at extract lines 15081 and 15180, REPORTED): 8:26 has the compound verb and 8:27 the same word without its prefix, so the verb of 8:26 does not 'return'. The lens's wording is installed in the rationale and, by correction 4, in the evidence ref that carries the same phrase.
        ref: 3
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /rulings/15
  13. part_boss, claude-fable-5-2: ruled [L2-W5-010]
        disposition: for_fable_end_review
        reason: Wording that changes no fact (OW-40); the same siglum as L1-W5-004.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /rulings/23
  14. disputes record: stated its reason
        listed_because: ["Rom.8.26-Rom.8.27: confidence medium_low", "a question about it was sent to the end review", "a review record on it uses a word for moving or splitting; read in full, no one asked to move the boundary"]
        escalation: No one sent the boundary up. The first reviewer asked for a lower grade for the next passage, 8:28-30, the second left that question to the judge, and the judge of this part sent it to the end review.
        ruling: {"by": "the writer (claude-opus-5-5, as ordered), kept by the judge of this part (claude-fable-5-2, as ordered)", "decision": "8:26-8:27 stays as the writer drew it.", "reason": "The verb \"know\" stands at 8:22, 8:26, 8:27 and 8:28, so the link across 8:27/8:28 was added as evidence for the rival, and the break stayed.", "evidence": "Rom/review/landed/ruling_PB_W5.json"}
        outcome: The boundary did not move; only wording, or the grade, was corrected where the positions say so.
        before_after: No boundary moved: 8:26-8:27 before and after.
        still_open: Whether 8:28-30 should have the same fairly low grade as 8:26-27, since they share the weak break. It waits for the end review.
        would_change_it: UNAVAILABLE
        story: Two verses stand alone here: the Spirit helps our weakness and prays for us (8:26-27). At the start, "in the same way" ties 8:26 to the groaning of creation and of believers before it. At the end, nothing marks 8:28 except that the subject changes to God's purpose. The writer said the rival, one passage 8:26-30, is close, and graded these verses fairly low. Both reviewers found one more link for that rival: "we don’t know" in 8:26 is faced by "we know" in 8:28. The judge had it written into the record and left the break where it was. No one asked to move it. Whether the passage after it, 8:28-30, should carry the same low grade was sent to the end review.
        story_by: orchestrating session, claude-opus-5-5
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/22
  15. close_lane, claude-opus-5-5: checked
        severity: low
        tier: REPORTED
        proposed_cure: Route the question; test it with leave to open the apparatus.
        defective_text: The manuscript readings behind the 8:26 signs are not staged; which manuscripts stand behind each is not staged
        byte_evidence: The confirming lanes TF5 and TF6 report that an SBLGNT apparatus for Romans is staged. They could not open it and neither could I, so whether it names manuscripts is UNAVAILABLE here. Their notes to the end review on this are not in the 120 routed items.
        (tied to this unit by: unit ids named in the text of `row_id`)
        -> sp_durable/Rom/merged_close/lane_a_e1/final_check.json /residual/6
  16. close_lane, claude-opus-5-5: checked
        severity: low
        tier: REPORTED
        proposed_cure: Route the question; test it with leave to open the apparatus.
        defective_text: The manuscript readings behind the 8:26 signs are not staged; which manuscripts stand behind each is not staged
        byte_evidence: The confirming lanes TF5 and TF6 report that an SBLGNT apparatus for Romans is staged. They could not open it and neither could I, so whether it names manuscripts is UNAVAILABLE here. Their notes to the end review on this are not in the 120 routed items.
        (tied to this unit by: unit ids named in the text of `row_id`)
        -> sp_durable/Rom/merged_close/lane_a_e1/postcheck.json /residual/6
  17. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-02]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's" (both lenses give the same exact replacement).
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L11
  18. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-03]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-003 should stand at medium_low, as W5-002 does on their shared seam 8:27/8:28, now that the word link across that seam is recorded in both rows.
        why: Both lenses raise it and L2 leaves it to the BOSS; no class ruling decides the confidence of a row with one weak ungraded edge and one graded-A edge.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L12
  19. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-07]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's".
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L16
  20. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-02]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's" (both lenses give the same exact replacement).
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L11
  21. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-03]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-003 should stand at medium_low, as W5-002 does on their shared seam 8:27/8:28, now that the word link across that seam is recorded in both rows.
        why: Both lenses raise it and L2 leaves it to the BOSS; no class ruling decides the confidence of a row with one weak ungraded edge and one graded-A edge.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L12
  22. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-07]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's".
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L16
  23. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-02]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's" (both lenses give the same exact replacement).
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L11
  24. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-03]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-003 should stand at medium_low, as W5-002 does on their shared seam 8:27/8:28, now that the word link across that seam is recorded in both rows.
        why: Both lenses raise it and L2 leaves it to the BOSS; no class ruling decides the confidence of a row with one weak ungraded edge and one graded-A edge.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L12
  25. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-07]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's".
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L16
  26. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-LATE-01]
        ruling: Rom/close/landed/TF5_e1/confirm_tf5.json
        tier: REPORTED
        what: W5-002 and W4-007 say that the manuscripts, or the manuscript readings, behind SBLGNT's signs are not staged. An SBLGNT apparatus for this book is staged and closed to lanes. Does it name them, and should either sentence change?
        why: TF5, TF6 and merged lane A each met the question and none could open the apparatus.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L121
  27. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-02]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's" (both lenses give the same exact replacement).
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L11
  28. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-03]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-003 should stand at medium_low, as W5-002 does on their shared seam 8:27/8:28, now that the word link across that seam is recorded in both rows.
        why: Both lenses raise it and L2 leaves it to the BOSS; no class ruling decides the confidence of a row with one weak ungraded edge and one graded-A edge.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L12
  29. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-07]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's".
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L16
  30. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-LATE-01]
        ruling: Rom/close/landed/TF5_e1/confirm_tf5.json
        tier: REPORTED
        what: (the same text as step 26)
        why: TF5, TF6 and merged lane A each met the question and none could open the apparatus.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L121
  31. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-02]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's" (both lenses give the same exact replacement).
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L11
  32. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-03]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-003 should stand at medium_low, as W5-002 does on their shared seam 8:27/8:28, now that the word link across that seam is recorded in both rows.
        why: Both lenses raise it and L2 leaves it to the BOSS; no class ruling decides the confidence of a row with one weak ungraded edge and one graded-A edge.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L12
  33. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-07]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's".
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L16
  34. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-LATE-01]
        ruling: Rom/close/landed/TF5_e1/confirm_tf5.json
        tier: REPORTED
        what: (the same text as step 26)
        why: TF5, TF6 and merged lane A each met the question and none could open the apparatus.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L121
  35. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-02]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's" (both lenses give the same exact replacement).
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L11
  36. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-03]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: Whether W5-003 should stand at medium_low, as W5-002 does on their shared seam 8:27/8:28, now that the word link across that seam is recorded in both rows.
        why: Both lenses raise it and L2 leaves it to the BOSS; no class ruling decides the confidence of a row with one weak ungraded edge and one graded-A edge.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L12
  37. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W5-07]
        ruling: Rom/review/landed/ruling_PB_W5.json
        tier: TRANSCRIBED
        what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's".
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L16
  38. routed to the end-of-campaign review, claude-opus-5-5 (as launched): left open [ROM-FE-LATE-01]
        ruling: Rom/close/landed/TF5_e1/confirm_tf5.json
        tier: REPORTED
        what: (the same text as step 26)
        why: TF5, TF6 and merged lane A each met the question and none could open the apparatus.
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L121
  39. part_boss, claude-fable-5-2: left open [L1-W5-004]
        what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's" (both lenses give the same exact replacement).
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /for_fable_end_review/1
  40. part_boss, claude-fable-5-2: left open [L2-W5-010]
        what: W5-002.device_notes: "sBLGNT's" should read "SBLGNT's".
        why: A wording finding that changes no fact goes to the end review by this lane's brief.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W5.json /for_fable_end_review/6
  41. low-confidence register: left open
        why_low_confidence: Against the seam: the groaning stem joins 8:22, 8:23 and 8:26 (MEASURED), and the comparative ties the Spirit's help to the groaning before it (INFERRED). Recorded alternative: One row 8:26-8:30 joining the Spirit's intercession to the purpose chain: rejected because 8:28 turns to a new subject and 8:29-8:30 form a closed chain of their own (INFERRED).
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L614
  42. specialist-review queue: left open
        why_frontier_review_needed: Composed from measured facts: Rom.8.26-Rom.8.27 is recorded at medium_low confidence, 4 questions on record and still open name it, and the two blind lanes do not differ on whether it holds a defect.
        concern_type: open_question_carried
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L614
  43. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.8.18-Rom.8.25 and Rom.8.28-Rom.8.30, so moving either boundary moves two units. It sits inside a frame shared with 2 other units of this book. 4 questions on record name it, the widest of them classed one book. The review record names it together with 7 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L614
  language mention (greek_witnesses_differ, device_notes): ...), SBLGNT's "⸀προσευξώμεθα" (sbl:Rom.8.26) answers RP's "προσευξόμεθα" (rp:Rom.8.26) at 8:26 (EXTRACTED), and SBLGNT reads "⸀ὑπερεντυγχάνει στεναγμοῖς ἀλαλήτοις" (sbl:Rom.8.26) without the phrase RP prints after the verb, "ὑπερεντυγ...
  language mention (greek_witnesses_differ, step 7): ...["W5-002 device_notes writes the secondary witness's siglum as 'sBLGNT' ('sBLGNT's', before the second 8:26 reading). The witness is SBLGNT in strategy section 3, in the row's attribution line and everywhere else in the ro...
  language mention (greek_witnesses_differ, step 17): ...W5-002.device_notes: "sBLGNT's" should read "SBLGNT's" (both lenses give the same exact replacement)....
  language mention (greek_witnesses_differ, step 19): ...W5-002.device_notes: "sBLGNT's" should read "SBLGNT's"....
  language mention (greek_witnesses_differ, step 20): ...W5-002.device_notes: "sBLGNT's" should read "SBLGNT's" (both lenses give the same exact replacement)....
  language mention (greek_witnesses_differ, step 22): ...W5-002.device_notes: "sBLGNT's" should read "SBLGNT's"....
  No separate step found for: author_response, escalation, change, later_audit (it may still be recorded, for example in the disputes record)

