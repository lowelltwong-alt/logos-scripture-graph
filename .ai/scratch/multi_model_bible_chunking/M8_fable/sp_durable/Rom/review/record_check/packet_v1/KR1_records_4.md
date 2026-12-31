# KR1: records, file 4 of 7

## W1-005, Romans 1:24-1:25

Ids: public M8-Rom-005, part W1-005; this index keys it as W1-005 (from Rom/close/row_id_crosswalk.v1.json).
W1-005  Rom.1.24-Rom.1.25  confidence: medium  (full process, this checkout)
  hardness: 53 in Rom (score 5.48)
  signals: confidence 0.071, boundary_contested 1.0, objections 0.44, escalated 0.738, language 1.0, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset: rp:Rom.1.24 Διὸ καὶ παρέδωκεν αὐτοὺς ὁ θεὸς, the first handing-over verse, after 1:23 has closed the exchange clause (EXTRACTED). The verb of handing over recurs at 1:26 and 1:28 (MEASURED). 1:24 is a difference verse and a sign site (EXTRACTED). SBLGNT reads sbl:Rom.1.24 ⸀Διὸ παρέδωκεν without the kai RP prints, and both witnesses print the connective and the verb on which the seam rests (EXTRACTED). This dio is not on the cal_no_onset list, and the strategy's a2 note lists it among non-family inferentials (EXTRACTED). Tested first as a conclusion, it presents the handing-over as the consequence of 1:21-1:23, a link across the seam (INFERRED). The RP pilcrow at 1:24 informs (EXTRACTED). Close: 1:25 ends on a doxology, rp:Rom.1.25 ὅς ἐστιν εὐλογητὸς εἰς τοὺς αἰῶνας, and the verse closes on amen (EXTRACTED); the DOXOLOGY and DOXOLOGY_AMEN families hit 1:25 (EXTRACTED). Far side: rp:Rom.1.26 Διὰ τοῦτο παρέδωκεν αὐτοὺς ὁ θεὸς opens 1:26 with INFERENTIAL dia touto and the second handing-over (EXTRACTED). The RP pilcrow at 1:26 informs the 1:25/1:26 seam (EXTRACTED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): One row 1:24-1:27 that keeps the 1:25 doxology inside it, since the strategy's §2 device table calls the 1:25 doxology row-internal (EXTRACTED). Rejected on the text's own signals: the doxology with amen ends the relative clause on the exchange of truth, and dia touto with the repeated refrain heads 1:26 (EXTRACTED). §7 also keys this parent's rows on the refrains and on the dia touto at 1:26 (EXTRACTED). This row reads §2's phrase as 'not a parent closure', an INFERRED reading flagged for review (INFERRED). A merge with 1:18-1:23 was weighed and rejected because the refrain opens a repeated sequence (MEASURED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 13)

  THE RULING IN ITS OWN WORDS (step 13, disputes record; the longest reason given): In the middle of his charge against the nations Paul breaks off to bless the Creator: "who is blessed for ever, amen". The plan said two things about this. In one place it treated the blessing as something inside a passage; in another it told the writer to begin a new passage at the very next verse. The writer chose the second and said openly that the two statements do not fit. A reviewer asked the boss to settle the plan's wording and not the writer's work. The boss decided for the whole book that the second statement governs: an amen may close a small passage even when it closes no main section. The merged passage 1:24-27 therefore stays a recorded rival.  Other rulings: steps 7, 8, 9, 10, 11, 12

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.1.24-Rom.1.25
        confidence: medium
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L5
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "near side 1:23 closes exchange clause; onset 1:24 dio (non-family, a2 list) tested as conclusion first; close 1:25 doxology with amen; far side 1:26 dia touto with second refrain"}, {"step": "2 devices", "result": "DOXOLOGY and DOXOLOGY_AMEN at 1:25 in the inventory; handing-over verb at 1:24, 1:26, 1:28 only (s03)"}, {"step": "3 voice extent", "result": "1:25 doxology is the writer's own ascription in a relative clause; no quotation"}, {"step": "4 citations and catenae", "result": "no citation in span"}, {"step": "5 parents, typing, granularity, confidence", "result": "2 verses inside P03; follows §7 (rows on refrains and on dia touto at 1:26) but ends a row on the 1:25 doxology that §2 calls row-internal (finding L1-W1-005); confidence medium"}, {"step": "6 disputed passages and reception", "result": "no rule-7 reading in span"}, {"step": "7 quotations, tiers, unquoted runs", "result": "1:24 two signs and verse-end SBLGNT reading confirmed at the verse's last word, where SBLGNT's single-word sign stands (s03); part-scoped 'in this part' (finding L1-W1-004)"}]
        -> sp_durable/Rom/review/landed/lens_L1_W1.json /rows_checked/4
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "10 Greek runs in the row's fields, each tested as an exact substring of the verse line its nearest ref token cites (Rom_rp.txt for rp:, Rom_sbl.txt for sbl:, signs kept): 0 not found (span Rom.1.24-Rom.1.25)."}, {"step": "2 Witness differences", "result": "pmarks for Rom.1.24-Rom.1.25: sign verses 1:24; difference verses 1:24; the row lists the same sign verses as bare locations. 1:24 is the span's difference and sign verse: SBLGNT lacks RP's kai and reads a shorter pronoun at the verse end; both are disclosed with bytes, and 'two signs' is true (single_word_variant 2). 1:25 is skeleton-equal."}, {"step": "3 Numbering and zones", "result": "Span Rom.1.24-Rom.1.25 is on the WEB face, 2 verses, inside its parent; 16 ref tokens in the row run from 1:23 to 1:27; 0 of them touch 14:24-26, 16:25 or a non-verse."}, {"step": "4 The seam in Greek, from both sides", "result": "Onset 1:23/1:24 as in W1-004. Close 1:25/1:26: 1:25 opens with a relative (rom_parsing line 396) that keeps it with 1:24, and ends on the blessing clause and amen (rom_lemma line 420; its RP parse code is of the class the brief bars from decoding and is left undecoded); 1:26 opens with dia touto (lines 421, 422) and the second occurrence of the verb (line 423). The inferential is tested as a conclusion in W1-006. The Greek bears a row seam here."}, {"step": "5 Marks", "result": "RP pilcrows at 1:24 and 1:26: true. Sign site at 1:24: true."}, {"step": "6 The
~ lexical layer", "result": "Inventory: eulogetos_eis_tous_aionas (family doxology) and amen (family doxology_amen) list 1:25, and dia_touto (family inferential) lists 1:26, in both witnesses: the row's device claims hold."}, {"step": "7 Tiers on Greek claims", "result": "No tier finding on a Greek claim. The row itself reports that strategy §2 (lines 48-49) calls the 1:25 doxology row-internal while this row closes on it; recorded under unresolved_uncertainty as a form question."}]
        -> sp_durable/Rom/review/landed/lens_L2_W1.json /rows_checked/4
   4. L1, claude-opus-5-5: OBJECTED [L1-W1-004]
        kind: CONCERN
        tier: wording
        field: device_notes
        exact_correction: {"field": "device_notes", "old": "the only doxology in this part", "new": "the only doxology in 1:1-2:16"}
        evidence: ["rom_device_inventory.json: the only doxology / doxology_amen keys with RP verses in 1:1-2:17 are eulogetos_eis_tous_aionas and amen at Rom.1.25 (s02_dump.py marks)", "register member flag cross_part_or_part_range ('this part')"]
        -> sp_durable/Rom/review/landed/lens_L1_W1.json /findings/3
   5. L1, claude-opus-5-5: OBJECTED [L1-W1-005]
        kind: CONCERN
        tier: row
        field: strongest_rejected_alternative
        evidence: ["book_strategy_Rom.md §2 table, DOXOLOGY and DOXOLOGY_AMEN rows: '1:25 is row-internal (a doxology inside the indictment)'", "book_strategy_Rom.md §7 (target text copied in the brief): P03 rows 'follow the handing-over refrains ... and the dia touto at 1:26', which puts a row seam at 1:25/1:26", "Rom_rp.txt Rom.1.25 ends on the doxology and amen: ἐστιν εὐλογητὸς εἰς τοὺς αἰῶνας. Ἀμήν.", "W1-005 span Rom.1.24-Rom.1.25 makes the doxology row-final; the row discloses the tension and reads §2 as 'not a parent closure' (INFERRED)"]
        -> sp_durable/Rom/review/landed/lens_L1_W1.json /findings/4
   6. comparison of two editions (script): LANGUAGE DISAGREEMENT
        verse: Rom.1.25
        differs_in: ["voice"]
        rp: {"word": "ἐσεβάσθησαν", "code": "V-ADI-3P", "parse": "voice: Middle Deponent", "source": "the Byzantine edition's own parsing (A:ROM.csv)"}
        sblgnt: {"word": "ἐσεβάσθησαν", "code": "V- 3API-P--", "parse": "voice: passive", "source": "MorphGNT's parsing of SBLGNT (B:66-Ro-morphgnt.txt)"}
        boundary_rests_on_it: NO: the break after 1:25 rests on the blessing and "amen" that end the verse, not on the voice of "worshipped"
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/decision_trail/greek_disagreements.v1.json /pairs/0
   7. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB2_W1.json
        why: PB2 accepts part W1 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/4
   8. part_boss, claude-fable-5-2: ruled [L1-W1-004]
        disposition: for_fable_end_review
        reason: Wording only (OW-40), unchanged: the inventory's doxology formulae hit 1:25 only in 1:1-2:17 (s3_measure.py).
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /rulings/3
   9. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W1-005]
        disposition: dismissed
        reason: Cured by the fix-up, re-read in the FIXUP rows at e1735fba (s3_measure.py and the row dump): W1-005.device_notes now carries the sentence FX-W1-06 ordered, that the doxology of 1:25 closes this row and no parent (INFERRED), before the attribution line; the span is unchanged and the 1:25/1:26 row seam stands under section 7's disposition, as ruled in round 1.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /rulings/4
  10. part_boss, claude-fable-5-2: ruled [L1-W1-004]
        disposition: for_fable_end_review
        reason: Wording only (OW-40): 'the only doxology in this part' against 'in 1:1-2:16'; no fact changes.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W1.json /rulings/3
  11. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L1-W1-005]
        disposition: fixup_order
        reason: Class S6-a: section 7 governs, so a row may end on the 1:25 doxology and the 1:25/1:26 seam stands; no span changes. S6-a asks the row to say that the doxology closes a row and no parent. W1-005 says only that it reads section 2's phrase as 'not a parent closure'; the fix-up installs the plain statement. W1-005 is medium, not high, and states both sides of its opening edge (rationale read whole).
        ref: FX-W1-06
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W1.json /rulings/4
  12. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W1-005]
        reason: (the same text as step 9)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /dismissed/2
  13. disputes record: stated its reason
        listed_because: ["a reviewer questioned the boundary or the reasons given for it"]
        escalation: The conflict between the two sections of the plan was sent up as the first of six such conflicts for the whole book.
        ruling: {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "The two passages and their grades are as the writer left them.", "reason": "The boss (claude-fable-5-2) applied the class decision here: ‘section 7 governs, so a row may end on the 1:25 doxology and the 1:25/1:26 seam stands; no span changes’. One plain sentence was ordered into the notes, that the blessing closes a small passage and no main section. The second ruling confirmed that it stands there.", "evidence": "Rom/review/landed/ruling_PB_W1.json"}
        outcome: The boundary did not move. The two passages and their grades are as the writer left them. The notes gained the ordered sentence; before, they only said how the writer read the plan.
        before_after: The two passages and their grades are as the writer left them. The notes gained the ordered sentence; before, they only said how the writer read the plan.
        still_open: The plan's wording itself has still to be repaired in its next version (routed item ROM-FE-TB-03). The boundary is not open in any ruling.
        would_change_it: UNAVAILABLE
        story: In the middle of his charge against the nations Paul breaks off to bless the Creator: "who is blessed for ever, amen". The plan said two things about this. In one place it treated the blessing as something inside a passage; in another it told the writer to begin a new passage at the very next verse. The writer chose the second and said openly that the two statements do not fit. A reviewer asked the boss to settle the plan's wording and not the writer's work. The boss decided for the whole book that the second statement governs: an amen may close a small passage even when it closes no main section. The merged passage 1:24-27 therefore stays a recorded rival.
        story_by: the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/2
  14. part_boss, claude-fable-5-2: ordered a change [FX-W1-06]
        order: Add to device_notes, before the attribution line, the sentence: The doxology of 1:25 closes this row and no parent (INFERRED). Change no span and no other field.
        exact_spans: ["The tension between §2's 'row-internal' and §7's refrain rows is reported upward, not patched (INFERRED)"]
        fact: Class ruling S6-a: section 7's disposition governs, a row may end on the 1:25 doxology, and such a row says the doxology closes a row and no parent. RP 1:25 ends on the doxology and amen.
        verse: 1:25
        -> sp_durable/Rom/review/landed/ruling_PB_W1.json /fixup_orders/5
  15. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: INFERRED
        field: device_notes
        order: FX-W1-06
        evidence: work/build.py on work/landed_W1.jsonl: the old string occurs exactly once in the field; sentence as ordered, placed before the attribution line; Rom_rp.txt 1:25 is the span's last verse
        before: Witness licences for this doxology row (EXTRACTED): 
        after: The doxology of 1:25 closes this row and no parent (INFERRED). Witness licences for this doxology row (EXTRACTED): 
        -> sp_durable/Rom/review/landed/fixup_W1_changes.json /changes/16
  16. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W1-08]
        ruling: Rom/review/landed/ruling_PB_W1.json
        tier: TRANSCRIBED
        what: Seen in boundary_rationale: W1-002 ('after the prescript has closed on its salutation at 1:7'), W1-003 ('1:15 ends the eagerness statement', 'the citation ends with the verse'), W1-005 ('after 1:23 has closed the exchange clause'), W1-006 ('the row before has closed'), W1-007 ('1:32 ends the third-person catalogue'), W1-010 ('2:16 ends on the day of judgment'), each under (EXTRACTED). T-b tiers a closure or an end INFERRED.
        why: The class ruling makes its own check advisory (C8-READING-TIER) and the list here is from reading, not from a sweep; a part-wide tier sweep is better done once for the book than as one part's order (OW-40 sends later tier and wording matters to the end review).
        status: open
        (this record speaks of 6 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L3
  17. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W1-02]
        ruling: Rom/review/landed/ruling_PB2_W1.json
        tier: TRANSCRIBED
        what: W1-005.device_notes still says 'the only doxology in this part'; the lens asks for the verse range.
        why: Wording only (OW-40), unchanged: the inventory's doxology formulae hit 1:25 only in 1:1-2:17 (s3_measure.py).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v1.jsonl L34
  18. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W1-08]
        ruling: Rom/review/landed/ruling_PB_W1.json
        tier: TRANSCRIBED
        what: (the same text as step 16)
        why: (the same text as step 16)
        status: open
        (this record speaks of 6 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L3
  19. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W1-02]
        ruling: Rom/review/landed/ruling_PB2_W1.json
        tier: TRANSCRIBED
        what: W1-005.device_notes still says 'the only doxology in this part'; the lens asks for the verse range.
        why: Wording only (OW-40), unchanged: the inventory's doxology formulae hit 1:25 only in 1:1-2:17 (s3_measure.py).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v2.jsonl L34
  20. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W1-08]
        ruling: Rom/review/landed/ruling_PB_W1.json
        tier: TRANSCRIBED
        what: (the same text as step 16)
        why: (the same text as step 16)
        status: open
        (this record speaks of 6 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L3
  21. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W1-02]
        ruling: Rom/review/landed/ruling_PB2_W1.json
        tier: TRANSCRIBED
        what: W1-005.device_notes still says 'the only doxology in this part'; the lens asks for the verse range.
        why: Wording only (OW-40), unchanged: the inventory's doxology formulae hit 1:25 only in 1:1-2:17 (s3_measure.py).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v3.jsonl L34
  22. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W1-08]
        ruling: Rom/review/landed/ruling_PB_W1.json
        tier: TRANSCRIBED
        what: (the same text as step 16)
        why: (the same text as step 16)
        status: open
        (this record speaks of 6 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L3
  23. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W1-02]
        ruling: Rom/review/landed/ruling_PB2_W1.json
        tier: TRANSCRIBED
        what: W1-005.device_notes still says 'the only doxology in this part'; the lens asks for the verse range.
        why: Wording only (OW-40), unchanged: the inventory's doxology formulae hit 1:25 only in 1:1-2:17 (s3_measure.py).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v4.jsonl L34
  24. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W1-08]
        ruling: Rom/review/landed/ruling_PB_W1.json
        tier: TRANSCRIBED
        what: (the same text as step 16)
        why: (the same text as step 16)
        status: open
        (this record speaks of 6 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L3
  25. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W1-02]
        ruling: Rom/review/landed/ruling_PB2_W1.json
        tier: TRANSCRIBED
        what: W1-005.device_notes still says 'the only doxology in this part'; the lens asks for the verse range.
        why: Wording only (OW-40), unchanged: the inventory's doxology formulae hit 1:25 only in 1:1-2:17 (s3_measure.py).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v5.jsonl L34
  26. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB-W1-08]
        ruling: Rom/review/landed/ruling_PB_W1.json
        tier: TRANSCRIBED
        what: (the same text as step 16)
        why: (the same text as step 16)
        status: open
        (this record speaks of 6 units)
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L3
  27. routed to the end-of-campaign review, claude-fable-5-2 (as launched): left open [ROM-FE-PB2-W1-02]
        ruling: Rom/review/landed/ruling_PB2_W1.json
        tier: TRANSCRIBED
        what: W1-005.device_notes still says 'the only doxology in this part'; the lens asks for the verse range.
        why: Wording only (OW-40), unchanged: the inventory's doxology formulae hit 1:25 only in 1:1-2:17 (s3_measure.py).
        status: open
        (tied to this unit by: unit ids named in the text of `what`)
        -> sp_durable/Rom/fable_end_review/routed_items.v6.jsonl L34
  28. part_boss, claude-fable-5-2: left open [L1-W1-004]
        what: W1-005.device_notes still says 'the only doxology in this part'; the lens asks for the verse range.
        why: Wording only (OW-40), unchanged: the inventory's doxology formulae hit 1:25 only in 1:1-2:17 (s3_measure.py).
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /for_fable_end_review/1
  29. part_boss, claude-fable-5-2: left open [L1-W1-004]
        what: W1-005.device_notes uses 'this part' for the range 1:1-2:16.
        why: Same register question as L1-W1-003.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W1.json /for_fable_end_review/1
  language mention (greek_witnesses_differ, boundary_rationale): ...b of handing over recurs at 1:26 and 1:28 (MEASURED). 1:24 is a difference verse and a sign site (EXTRACTED). SBLGNT reads sbl:Rom.1.24 ⸀Διὸ παρέδωκεν without the kai RP prints, and both witnesses print the connective and the verb o...
  language mention (greek_witnesses_differ, device_notes): ...Bare location of the sign verse here: 1:24, which carries two signs (EXTRACTED). At 1:24 SBLGNT also differs at the verse end, sbl:Rom.1.24 ⸀αὐτοῖς (EXTRACTED). The 1:25 doxology is the only doxology in this part and ...
  No separate step found for: author_response, escalation, final_check, later_audit (it may still be recorded, for example in the disputes record)

## W1-008, Romans 2:1-2:11

Ids: public M8-Rom-008, part W1-008; this index keys it as W1-008 (from Rom/close/row_id_crosswalk.v1.json).
W1-008  Rom.2.1-Rom.2.11  confidence: medium_low  (full process, this checkout)
  hardness: 2 in Rom (score 9.643)
  signals: confidence 0.405, boundary_contested 1.0, boundary_moved 1.0, objections 0.964, escalated 0.988, language 1.0, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset at the parent seam 1:32/2:1: on the near side the third-person catalogue stops with 1:32 (INFERRED), and no inventory formula stands at 1:32, so no listed closure is claimed there (EXTRACTED). On the far side the APOSTROPHE family formula opens 2:1 (EXTRACTED) with a second-person singular address (INFERRED), rp:Rom.2.1 Διὸ ἀναπολόγητος εἶ, ὦ ἄνθρωπε (EXTRACTED). The dio links the address back to 1:32, which the strategy records as evidence against this A seam (EXTRACTED). No RP pilcrow stands at 2:1 (EXTRACTED). Interior: 2:2 interposes a first-person plural principle (INFERRED), and the apostrophe recurs as rp:Rom.2.3 Λογίζῃ δὲ τοῦτο, ὦ ἄνθρωπε (EXTRACTED). RP prints a question mark at 2:3 and at 2:4 and at no other verse of 1:1-2:16 (MEASURED). Both verses are read as questions, and §2's ruling that a question never closes a row is applied to keep them inside this row (INFERRED). 2:5 answers them with the addressee's own case (INFERRED), opening rp:Rom.2.5 Κατὰ δὲ τὴν σκληρότητά σου (EXTRACTED). 2:5 is a difference verse and a sign site (EXTRACTED). SBLGNT reads sbl:Rom.2.5 ⸀ἀποκαλύψεως δικαιοκρισίας where RP joins the two nouns with kai (EXTRACTED). Interior turn at 2:5/2:6, disclosed and not taken as a seam: a second-person singular pronoun stands in 2:1, 2:3, 2:4 and 2:5 and in no verse from 2:6 to 2:16 (MEASURED). 2:6 states the rule of recompense to each person in the third person (INFERRED), as rp:Rom.2.6 ὃς ἀποδώσει
~ ἑκάστῳ κατὰ τὰ ἔργα αὐτοῦ (EXTRACTED). Its opening relative pronoun takes up the last noun of 2:5, so the sentence continues across the turn and this row keeps it whole (INFERRED). 2:6 carries no citation formula, being in neither the CITATION family nor the §2 sweep list (EXTRACTED). Whether it echoes a scriptural wording cannot be settled by a formula census (UNAVAILABLE). 2:7-2:10 distribute recompense to doers of good and of evil in a crossed order (INFERRED), and the Jew-and-Greek pairing of 1:16 returns at 2:9 and 2:10 (MEASURED). 2:8 is a difference verse and a sign site (EXTRACTED). SBLGNT reads sbl:Rom.2.8 ⸂ὀργὴ καὶ θυμός⸃ where RP prints the two nouns in the other order (EXTRACTED). Close at 2:11/2:12: on the near side 2:11 grounds the distribution with gar on God's impartiality (INFERRED), rp:Rom.2.11 οὐ γάρ ἐστιν προσωποληψία παρὰ τῷ θεῷ (EXTRACTED). SBLGNT spells the noun sbl:Rom.2.11 προσωπολημψία, and 2:11 is a difference verse on that spelling (EXTRACTED). The recompense rule of 2:6 and the impartiality ground of 2:11 frame 2:7-2:10 (INFERRED). Far side: 2:12 opens with gar and brings in the law (INFERRED), rp:Rom.2.12 Ὅσοι γὰρ ἀνόμως ἥμαρτον (EXTRACTED). No word of the law stem stands in 1:1-2:11, while it stands in 2:12, 2:13, 2:14 and 2:15 (MEASURED). Against the close: the gar of 2:12 grounds 2:11, a link across the seam (INFERRED), and the day noun of 2:5 returns at 2:16 (MEASURED). The row runs to 11 verses, above the two to eight that §6 expects in
~ the argument (EXTRACTED). It is held as a single unit because the questions take their answer at 2:5 and the sentence of 2:5 runs on into the recompense frame (INFERRED). Held below medium for the turn inside the row and the gar across its close (INFERRED).

  STRONGEST ALTERNATIVE REJECTED (the writer's): A row seam at 2:5/2:6, giving one row where the singular address stops and another for the recompense frame 2:6-2:11 (INFERRED). For it: the second-person singular pronouns stop after 2:5 (MEASURED). Rejected: 2:6 opens with a relative pronoun on the last noun of 2:5, so the second row would open inside a sentence (INFERRED), and no §7 disposition names that seam (EXTRACTED). A row ending at 2:4 is barred by §2 ruling 1, applied to 2:4 because it is read as a question (INFERRED). Second rival: the merge of 2:6-2:11 with 2:12-2:16, one row holding the whole judgment-by-works argument to the day named in 2:16 (INFERRED). Rejected because the law vocabulary enters at 2:12 (MEASURED), because 2:11 closes the frame opened at 2:6, and because that row too would open inside the sentence of 2:5 (INFERRED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 33)

  THE RULING IN ITS OWN WORDS (step 33, disputes record; the longest reason given): {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "Joined into one passage, 2:1-11, at fairly low confidence. Before: 2:1-5 and 2:6-11.", "reason": "The boss (claude-fable-5-2) ordered the merger on this fact: ‘RP 2:5 ends on a comma and 2:6 opens with a relative pronoun whose antecedent is the last noun of 2:5, so a row opening at 2:6 opens inside a sentence’. The whole-book ruling agreed and added why no other cut works: ‘2:4 is a question and cannot end a row, and 2:11 grounds 2:6-2:10 with gar’. (‘Gar’ is the Greek word for ‘for’.) One reviewer had objected that only an editor's question mark makes 2:4 a question, and the boss of this stretch had agreed that this is a reading and not a recorded fact.", "evidence": "Rom/review/landed/ruling_BB_BOOK.json; Rom/review/landed/ruling_PB_W1.json"}  Other rulings: steps 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.2.1-Rom.2.5
        confidence: medium_low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale", "span", "strongest_rejected_alternative"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L8
   2. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.2.6-Rom.2.11
        confidence: medium_low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale", "span", "strongest_rejected_alternative"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L9
   3. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "parent seam 1:32/2:1 weighed both sides; close 2:5/2:6 inside one sentence (2:6 relative pronoun), recorded by the writer as evidence against"}, {"step": "2 devices", "result": "APOSTROPHE at 2:1 and 2:3 (inventory); 2sg pronouns at 2:1, 2:3, 2:4, 2:5 then next at 2:17 (s03)"}, {"step": "3 voice extent", "result": "interlocutor given no words in 2:1-2:5; addressee identity left undecided"}, {"step": "4 citations and catenae", "result": "no citation in span"}, {"step": "5 parents, typing, granularity, confidence", "result": "inside P04; 5 verses; diatribe_exchange; medium_low; the questions of 2:3-2:4 are questions only by RP punctuation, not in DIATRIBE_QUESTION or the §2 sweep list (finding L1-W1-008)"}, {"step": "6 disputed passages and reception", "result": "addressee identity reported as divided, not decided"}, {"step": "7 quotations, tiers, unquoted runs", "result": "2:5 SBLGNT reading byte-exact; RP ';' only at 2:3 and 2:4 in 1:1-2:17 (s03); 'this part' scope (finding L1-W1-010); 'change of addressee' overstated (finding L1-W1-009)"}]
        -> sp_durable/Rom/review/landed/lens_L1_W1.json /rows_checked/7
   4. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "near side 2:5 address ends; onset 2:6 is a relative clause on the last noun of 2:5 with no onset device (finding L1-W1-011); close 2:11 gar impartiality, far side 2:12 law stem enters, gar link recorded against"}, {"step": "2 devices", "result": "no inventory family in 2:6-2:11 (s02); law stem first at 2:12 in the letter (s03, after excluding false substring hits at 1:3, 1:5, 1:16)"}, {"step": "3 voice extent", "result": "third-person rule; no interlocutor words"}, {"step": "4 citations and catenae", "result": "2:6 carries no citation formula: not in CITATION or the §2 sweep list; possible scriptural echo left UNAVAILABLE"}, {"step": "5 parents, typing, granularity, confidence", "result": "inside P04; 6 verses; argument; medium_low"}, {"step": "6 disputed passages and reception", "result": "no rule-7 reading in span"}, {"step": "7 quotations, tiers, unquoted runs", "result": "2:8 order reversal and 2:11 spelling difference byte-true (s03); Jew-and-Greek pairing at 1:16, 2:9, 2:10 (dative at 1:16 and 2:10, genitive at 2:9)"}]
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L1_W1.json /rows_checked/8
   5. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "11 Greek runs in the row's fields, each tested as an exact substring of the verse line its nearest ref token cites (Rom_rp.txt for rp:, Rom_sbl.txt for sbl:, signs kept): 0 not found (span Rom.2.1-Rom.2.5)."}, {"step": "2 Witness differences", "result": "pmarks for Rom.2.1-Rom.2.5: sign verses 2:5; difference verses 2:5; the row lists the same sign verses as bare locations. 2:5 is the span's difference and sign verse: RP's kai between the last two nouns is absent in SBLGNT, disclosed with bytes. 2:1-2:4 are skeleton-equal, so both apostrophes and both questions stand in both witnesses."}, {"step": "3 Numbering and zones", "result": "Span Rom.2.1-Rom.2.5 is on the WEB face, 5 verses, inside its parent; 19 ref tokens in the row run from 1:32 to 2:16; 0 of them touch 14:24-26, 16:25 or a non-verse."}, {"step": "4 The seam in Greek, from both sides", "result": "Onset 1:32/2:1 as in W1-007. Close 2:5/2:6: 2:6 opens with a relative pronoun (rom_parsing line 650, R-NSM; twin 7854) whose nearest masculine singular antecedent is the last word of 2:5 (line 649). The Greek tells against this seam, which falls inside a sentence; the row says so and holds medium_low. What bears it is person: the singular second-person forms end at 2:5."}, {"step": "5 Marks", "result": "No RP pilcrow in 2:1-2:6: true. Sign site at 2:5: true. RP prints a question mark at 2:3 and 2:4 and at no other verse of 1:1-2:16 (s2.py count over Rom_rp.txt): the
~ MEASURED claim is reproduced; SBLGNT prints one at the same two verses."}, {"step": "6 The lexical layer", "result": "Singular second-person pronoun or reflexive at 2:1 (line 563), 2:3 (601), 2:4 (628) and 2:5 (634, 639), and in no verse of 2:6-2:16: reproduced. The day noun at 2:5 and 2:16 (lines 642, 801): reproduced."}, {"step": "7 Tiers on Greek claims", "result": "Tier finding L2-W1-008: boundary_evidence_refs[1] ('second person singular', 2:1) and [6] ('in the third person', 2:6) carry grammatical labels under EXTRACTED."}]
        -> sp_durable/Rom/review/landed/lens_L2_W1.json /rows_checked/7
   6. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "10 Greek runs in the row's fields, each tested as an exact substring of the verse line its nearest ref token cites (Rom_rp.txt for rp:, Rom_sbl.txt for sbl:, signs kept): 0 not found (span Rom.2.6-Rom.2.11)."}, {"step": "2 Witness differences", "result": "pmarks for Rom.2.6-Rom.2.11: sign verses 2:8; difference verses 2:8, 2:11; the row lists the same sign verses as bare locations. 2:8 (difference and sign) and 2:11 (difference, no sign). At 2:8 the skeleton differs in the order of the two nouns inside a sign span (disclosed), in the participle's ending (disclosed) and in RP's men after that participle, which SBLGNT lacks (not named in the row; no warrant rests on it). At 2:11 one letter of the noun's spelling, disclosed with bytes."}, {"step": "3 Numbering and zones", "result": "Span Rom.2.6-Rom.2.11 is on the WEB face, 6 verses, inside its parent; 19 ref tokens in the row run from 1:1 to 2:16; 0 of them touch 14:24-26, 16:25 or a non-verse."}, {"step": "4 The seam in Greek, from both sides", "result": "Onset 2:5/2:6: the relative pronoun tells against (as W1-008). Close 2:11/2:12: 2:11 carries gar (rom_lemma line 720) and 2:12 opens with gar again (line 727); the connective tells against the seam and the row records it. The law vocabulary's first verse, 2:12, bears it."}, {"step": "5 Marks", "result": "No RP pilcrow in 2:6-2:12: true. Sign site at 2:8: true. 2:11 is tagged DISCLOSURE-note and not a mark: true, it has no
~ sign."}, {"step": "6 The lexical layer", "result": "Law-lemma census on rom_lemma (RP side): no token in 1:1-2:11; 2:12 has 4 (two of the adverb), 2:13 has 2, 2:14 has 4, 2:15 has 1, 2:16 none. A bare skeleton-substring sweep would also hit 1:3, 1:5 and 1:16 through other lemmas, so the row's count is right on lemma. The Jew-and-Greek pair at 1:16, 2:9 and 2:10: reproduced. 2:6 is in no citation list of the inventory or of strategy line 51: true."}, {"step": "7 Tiers on Greek claims", "result": "Tier finding L2-W1-009: boundary_evidence_refs[1] carries 'in the third person' (2:6) under EXTRACTED."}]
        (tied to this unit by: the passage this number meant, by the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L2_W1.json /rows_checked/8
   7. L1, claude-opus-5-5: OBJECTED [L1-W1-008]
        kind: CONCERN
        tier: tier
        field: strongest_rejected_alternative
        exact_correction: {"field": "strongest_rejected_alternative", "old": "A row ending at 2:4 is barred by §2 ruling 1, since 2:4 is a question (EXTRACTED)", "new": "A row ending at 2:4 was not taken: 2:4 is a question by RP's punctuation (MEASURED), edition evidence that decides nothing (EXTRACTED), and 2:5 keeps the second-person singular address of 2:1-2:4 (MEASURED)"}
        evidence: ["s03_bytes.py: RP ';' stands only at Rom.2.3 and Rom.2.4 in 1:1-2:17; RP 2:3 ends κρίμα τοῦ θεοῦ; and 2:4 ends σε ἄγει;", "book_strategy_Rom.md §2: neither 2:3 nor 2:4 is in DIATRIBE_QUESTION (list starts at 3:1) or the sweep's question list (3:3 3:27 3:31 4:3 4:10 10:14 10:18 10:19); the question status is edition punctuation, which §7 and §2's device item treat as deciding nothing", "the row tags '2:4 is a question' (EXTRACTED) and uses it to bar a 2:4 seam; the same reliance stands in its rationale ('§2's ruling that a question never closes a row keeps both questions inside this row')"]
        -> sp_durable/Rom/review/landed/lens_L1_W1.json /findings/7
   8. L1, claude-opus-5-5: OBJECTED [L1-W1-009]
        kind: CONCERN
        tier: wording
        field: strongest_rejected_alternative
