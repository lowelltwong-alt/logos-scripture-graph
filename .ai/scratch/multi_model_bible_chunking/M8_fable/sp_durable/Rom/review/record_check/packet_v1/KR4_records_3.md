# KR4: records, file 3 of 9

## W4-001, Romans 6:15-6:18

Ids: public M8-Rom-031, part W4-001; this index keys it as W4-001 (from Rom/close/row_id_crosswalk.v1.json).
W4-001  Rom.6.15-Rom.6.18  confidence: medium_low  (full process, this checkout)
  hardness: 12 in Rom (score 5.75)
  signals: confidence 0.405, boundary_contested 1.0, objections 0.44, escalated 0.25, language 1.0, left_open 1.0

  WHY THIS UNIT (the writer's reason): Onset, the verse after the seam 6:15: the verse opens on the bare question Τί οὖν (rp:Rom.6.15) (DIATRIBE_QUESTION, formula ti_oun_bare) and holds its own answer Μὴ γένοιτο (rp:Rom.6.15) in the same verse (EXTRACTED) (rom_device_inventory.json). Onset, the verse before the seam 6:14: P12 ends on the antithesis ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν (rp:Rom.6.14) (INFERRED), and no ME_GENOITO answer, citation end, catena end, doxology, amen, benediction stands at 6:14 (EXTRACTED) (from the family verse lists of rom_device_inventory.json), and no addressee change stands there (INFERRED); so no listed closure stands in 6:14, and the me genoito inside 6:15 answers 6:15's own question and closes nothing before it (INFERRED); the row opens at 6:15, the start of parent P13, on the plan's seam, because 6:14/6:15 is a plan parent seam graded A (strategy §5) and a parent seam is a hard row boundary (§8 rule 1) (EXTRACTED). Against the onset: the 6:15 question restates the 6:14 antithesis byte for byte, ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν (rp:Rom.6.15) beside ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν (rp:Rom.6.14), so the objection is generated from the verse before (MEASURED) (by this lane's script). The 6:15 wording differs between the witnesses: SBLGNT reads ⸀ἁμαρτήσωμεν (sbl:Rom.6.15) where RP reads Ἁμαρτήσομεν (rp:Rom.6.15), and ἀλλὰ (sbl:Rom.6.15) for the elided form (EXTRACTED) (difference verse and sign site, slices (MEASURED)); the question-and-answer shape on which the onset
~ rests stands in both (MEASURED). Close, near side 6:18: ἐδουλώθητε τῇ δικαιοσύνῃ (rp:Rom.6.18) completes the slave image that the counter-question Οὐκ οἴδατε (rp:Rom.6.16) opened at 6:16 and the thanksgiving Χάρις δὲ τῷ θεῷ (rp:Rom.6.17) carried at 6:17 (INFERRED). Close, far side 6:19: an asyndetic first-person comment on the speaker's own idiom, Ἀνθρώπινον λέγω (rp:Rom.6.19), opens and is followed by the imperative παραστήσατε (rp:Rom.6.19) (INFERRED); the turn from indicative statement to that comment and an imperative is the change of voice that closes the row (INFERRED). Against the close: the slave stem runs on across it, at 6:16, 6:17, 6:18, 6:19, 6:20, 6:22 (MEASURED) (by this lane's script).

  STRONGEST ALTERNATIVE REJECTED (the writer's): A seam at 6:16/6:17, giving the question with its counter-question (6:15-6:16) one row and the thanksgiving formula charis_to_theo at 6:17 (EXTRACTED) (an epistolary_frame_control formula hit at 6:17 in both witnesses) another (INFERRED). Rejected: 6:17 opens with de and carries the slave stem of 6:16 forward (MEASURED) (6:16, 6:17, 6:18), so the thanksgiving is the answer's second step and closes nothing before it (INFERRED). Second rival: one row for all of P13, 6:15-6:23, nine verses, since the slave stem runs to 6:22 (MEASURED); rejected because 6:19 opens asyndetically on a comment about the speaker's idiom and turns to the imperative (INFERRED). The row is held at medium_low because strategy §7 lists 6:11-6:15 among the regions expected to yield low or medium_low rows (EXTRACTED) and because the onset objection is built from 6:14's own words (MEASURED).

  WHAT WOULD CHANGE IT: UNAVAILABLE (step 12)

  THE RULING IN ITS OWN WORDS (step 12, disputes record; the longest reason given): "Shall we sin because we are not under law but under grace?" The question of 6:15 is built from the last words of 6:14, so it leans on the passage before. The plan nevertheless starts a section here, and the writer followed it and gave the passage a fairly low grade for that reason. The plan lets a passage open on such a question only where the verses before have come to a close, and the writer had counted the answer "May it never be!" in 6:15 as that close. A reviewer objected that this answers the question of 6:15 itself, and the judge agreed: the passage now says that the start rests on the plan, and a ruling for the whole book allows that where the plan itself draws the break. At the other end, 6:19 breaks off to comment on its own way of speaking and then gives a command, so the passage ends at 6:18; no one asked to move either end. A cut before 6:17 was refused, because 6:17 carries on the word for slaves and is the second step of the same answer.  Other rulings: steps 9, 10, 11

  TRAIL
   1. writer, claude-opus-5-5 (as launched): wrote the first saved version
        span: Rom.6.15-Rom.6.18
        confidence: medium_low
        fields_that_differ_in_the_closed_unit: ["boundary_rationale"]
        (tied to this unit by: span overlap with the first saved version)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L34
   2. L1, claude-opus-5-5: checked the unit
        checks: [{"step": "1 seam from both sides", "result": "Onset 6:15: ti_oun_bare, ti_oun_any and me_genoito all hit RP and SBLGNT 6:15 (rom_device_inventory.json via s04_checks.py); far side 6:14 ends on the antithesis and no closure family hits 6:14. The onset stands on the A parent seam 6:14/6:15 (strategy §5), and W3-015 reads the same edge from its side; but the row's sentence that the C1 closure is 'met' by the me genoito inside 6:15 misreads C1 (L1-W4-001). Close 6:18/6:19: 6:19 opens asyndetically on a first-person comment and turns to the imperative; the slave stem crossing 6:18/6:19 (RP 6:16-6:20, 6:22, s04_checks.py) is stated against the close. Both sides are given at both edges."}, {"step": "2 devices", "result": "ouk_oidate_any (diatribe_question_control) at RP 6:16 and charis_to_theo (epistolary_frame_control) at RP and SBLGNT 6:17 are present as the row says (s04_checks.py); no other formula key hits 6:15-6:19. The 6:17 thanksgiving formula is weighed as a rival onset and rejected on its continuing particle."}, {"step": "3 voice extent", "result": "Interlocutor's share set to the 6:15 question, the answer in the writer's voice from the me genoito (§8 rule 4); decided without WEB marks. 6:15 is not among §8 rule 4's contested extents."}, {"step": "4 citations and catenae", "result": "No citation formula key hits 6:15-6:19 (s04_checks.py); no C4 catena lies in the span."}, {"step": "5 parents, typing, granularity, confidence", "result": "Inside P13
~ (6:15-6:23); 4 verses; diatribe_exchange fits §6 (question with me genoito answer and counter-question at 6:16). medium_low matches §7's region 6:11-6:15 (book_strategy_Rom.md line 183); not above its evidence."}, {"step": "6 disputed passages and reception", "result": "No disputed passage of §8 rule 6 and no divided reading of §8 rule 7 in 6:15-6:18; nothing names 14:24-26 or 16:25."}, {"step": "7 quotations, tiers, unquoted runs", "result": "Every Greek run in the row is an exact substring of its cited verse (s04_checks.py, 0 misses over the part's 172 runs); no WEB quotation; the 6:15 difference and sign site are disclosed with both readings (pmarks_Rom.json: 6:15 in both lists). The addressee-change negative at 6:14 is tagged EXTRACTED from family lists that carry no such item (L1-W4-002)."}]
        -> sp_durable/Rom/review/landed/lens_L1_W4.json /rows_checked/0
   3. L2, claude-fable-5-2: checked the unit
        checks: [{"step": "1 Splices", "result": "21 Greek runs in the prose fields, each an exact substring of the witness verse its token cites (RP 6:14, 6:15, 6:16, 6:17, 6:18, 6:19; SBLGNT 6:15); 0 failures (work/s04_check.py)."}, {"step": "2 Witness differences", "result": "6:15 is the span's only pmarks difference verse and only sign site. Word diff at 6:15: the RP verb against SBLGNT's signed verb form, and RP's elided adversative against SBLGNT's full form; both are disclosed in rationale, refs and device_notes. The ti oun question and the me genoito answer the onset rests on stand in both witnesses (inventory ti_oun_bare and me_genoito, verses_rp and verses_sbl both hold 6:15)."}, {"step": "3 Numbering and zones", "result": "Span Rom.6.15-Rom.6.18 on the WEB face; every rp:/sbl: token names a real verse of 6:14-6:19; no zone verse (14:24-26, 16:25) is named."}, {"step": "4 The seam in Greek, from both sides", "result": "Onset 6:15: bare ti oun with its me genoito in the same verse; the oun is inside the question formula, and the question repeats the four-word antithesis of 6:14 byte for byte in RP (script), which the row states against the onset. The Greek bears the seam by the formula and tells against it by the repeated antithesis. Close 6:18/6:19: 6:19 opens asyndetically in both witnesses on a first person singular present and turns to an imperative; the slave stem stands at 6:16, 6:17, 6:18, 6:19, 6:20, 6:22 in both witnesses and crosses the close, as the row
~ says. The Greek bears this close weakly."}, {"step": "5 Marks", "result": "Row claims RP pilcrow at 6:15, WEB starts at 6:15 and 6:19, difference verse 6:15, sign verse 6:15: all four lines equal pmarks_Rom.json over the span plus the verse after (s04_check.py, SAME x4). The pilcrow is at the onset verse and is used as information only; no WEB start is used as evidence."}, {"step": "6 The lexical layer", "result": "6:15 verb: RP rp:Rom.6.15:2 parse V-FAI-1P (rom_parsing line 2489), SBLGNT sbl:Rom.6.15:2 parse V- 1AAS-P-- (line 9673), both REPORTED: the witnesses differ in mood at the question, and the row labels no mood, so no claim rests on it. 6:18 verb: aorist passive indicative second plural in both (lines 2544, 9728), matching the row's 'aorist statement'. 6:19: present indicative first singular (lines 2548, 9732) and aorist imperative second plural (lines 2572, 9756). Concordance keys G1401 (line 750) and G1402 (line 770) give the same slave-stem verses as the script."}, {"step": "7 Tiers on Greek claims", "result": "The stem list is tiered MEASURED and reproduced by script; formula claims are EXTRACTED and match the inventory (ti_oun_bare family diatribe_question; ouk_oidate_any family diatribe_question_control at 6:16; charis_to_theo family epistolary_frame_control at 6:17 in both witnesses); grammatical labels (aorist, imperative, asyndetic) are INFERRED. No tier word is stronger than its evidence at 6:15-6:19."}]
        -> sp_durable/Rom/review/landed/lens_L2_W4.json /rows_checked/0
   4. L1, claude-opus-5-5: OBJECTED [L1-W4-001]
        kind: DEFECT
        tier: row
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "so the C1 closure condition is met only by the me genoito inside 6:15 itself, and the row opens at 6:15 because", "new": "so the C1 closure condition is not met by a listed kind: the me genoito inside 6:15 answers 6:15's own question and closes nothing before it (INFERRED); the row opens at 6:15 because"}
        evidence: ["book_strategy_Rom.md §10 C1: a row opening on a cal_no_onset verse must name 'a closure of the row before it'; the me genoito at 6:15 answers 6:15's own question, Rom_rp.txt Rom.6.15 \"Τί οὖν;\" ... Rom_rp.txt Rom.6.15 \"Μὴ γένοιτο.\"", "rom_device_inventory.json formulae me_genoito verses_rp in range: 6:15, 7:7, 7:13 (s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json); none at 6:14", "the sister row W4-003 states for the same situation at 6:23/7:1 that 'the C1 closure condition is not met by a listed kind' (W4_rows.jsonl W4-003 boundary_rationale)"]
        -> sp_durable/Rom/review/landed/lens_L1_W4.json /findings/0
   5. L1, claude-opus-5-5: OBJECTED [L1-W4-002]
        kind: CONCERN
        tier: tier
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "benediction or addressee change stands at 6:14 (EXTRACTED) (from the family verse lists of rom_device_inventory.json)", "new": "benediction stands at 6:14 (EXTRACTED) (from the family verse lists of rom_device_inventory.json), and no addressee change stands there (INFERRED)"}
        evidence: ["rom_device_inventory.json formulae: no family list records an addressee change; the inventory carries formula keys, so a negative about an addressee change at 6:14 cannot be read from those lists (s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json: formula keys hitting 6:14-8:18 are ti_oun_eroumen, ti_oun_any, ti_oun_bare, e_agnoeite, ouk_oidate_any, me_genoito, thanksgiving_eucharisto, charis_to_theo, ho_nomos_legei, ara_oun, nyni_de, adelphoi_any, adelphoi_mou)", "book_strategy_Rom.md §8 rule 8: a negative claim is EXTRACTED when read from an inventory list; an addressee change is a reading of the text (INFERRED)"]
        -> sp_durable/Rom/review/landed/lens_L1_W4.json /findings/1
   6. comparison of two editions (script): LANGUAGE DISAGREEMENT
        verse: Rom.6.15
        differs_in: ["case"]
        rp: {"word": "Τί", "code": "I-NSN", "parse": "case: Nominative", "source": "the Byzantine edition's own parsing (A:ROM.csv)"}
        sblgnt: {"word": "Τί", "code": "RI ----ASN-", "parse": "case: accusative", "source": "MorphGNT's parsing of SBLGNT (B:66-Ro-morphgnt.txt)"}
        boundary_rests_on_it: NO: the break before 6:15 is the plan's own and rests on the new question; the case of "what" plays no part
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/decision_trail/greek_disagreements.v1.json /pairs/6
   7. comparison of two editions (script): LANGUAGE DISAGREEMENT
        verse: Rom.6.16
        differs_in: ["gender"]
        rp: {"word": "ᾧ", "code": "R-DSN", "parse": "gender: Neuter", "source": "the Byzantine edition's own parsing (A:ROM.csv)"}
        sblgnt: {"word": "ᾧ", "code": "RR ----DSM-", "parse": "gender: masculine", "source": "MorphGNT's parsing of SBLGNT (B:66-Ro-morphgnt.txt)"}
        boundary_rests_on_it: NO: the word stands inside 6:15-18; the passage ends where 6:19 comments on its own way of speaking
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/decision_trail/greek_disagreements.v1.json /pairs/7
   8. comparison of two editions (script): LANGUAGE DISAGREEMENT
        verse: Rom.6.16
        differs_in: ["gender"]
        rp: {"word": "ᾧ", "code": "R-DSN", "parse": "gender: Neuter", "source": "the Byzantine edition's own parsing (A:ROM.csv)"}
        sblgnt: {"word": "ᾧ", "code": "RR ----DSM-", "parse": "gender: masculine", "source": "MorphGNT's parsing of SBLGNT (B:66-Ro-morphgnt.txt)"}
        boundary_rests_on_it: NO: the word stands inside 6:15-18; the passage ends where 6:19 comments on its own way of speaking
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/decision_trail/greek_disagreements.v1.json /pairs/8
   9. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB_W4.json
        why: PB accepts part W4 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/30
  10. part_boss, claude-fable-5-2: ruled [L1-W4-001]
        disposition: correction
        reason: Class C1 (C1-R1, C1-R2): 6:15 is the start of parent P13 and a device-onset verse; the row says the closure condition 'is met only by the me genoito inside 6:15 itself'. C1-R2 says the answer inside the onset verse is not the closure, and C1-R1 forbids claiming a closure that is not there. The row's own negative list shows none at 6:14. The declared parent-start form is installed; the seam is the plan's and does not move.
        ref: 2
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W4.json /rulings/0
  11. part_boss, claude-fable-5-2: ruled [L1-W4-002]
        disposition: correction
        reason: Class T (T-a, T-c): a negative read from the inventory's family lists is EXTRACTED; that no addressee change stands at 6:14 is a reading of the text. The lens's split is installed.
        ref: 1
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W4.json /rulings/1
  12. disputes record: stated its reason
        listed_because: ["Rom.6.15-Rom.6.18: confidence medium_low", "a review record on it uses a word for moving or splitting; read in full, no one asked to move the boundary"]
        escalation: The second reviewer left to the boss whether a start may rest on the plan's break alone; the ruling on questions that many passages share allowed it and sent up whether the plan's grade for the break before 6:15 may stand. Neither reviewer asked to move it.
        ruling: {"by": "the writer (claude-opus-5-5, as ordered), kept by the judge of this part (claude-fable-5-2, as ordered)", "decision": "6:15-6:18 stays as the writer drew it.", "reason": "The answer in 6:15 belongs to the question of 6:15 and closes nothing before it, so the passage opens on the plan's break and says so.", "evidence": "Rom/review/landed/ruling_PB_W4.json"}
        outcome: The boundary did not move; only wording, or the grade, was corrected where the positions say so.
        before_after: No boundary moved: 6:15-6:18 before and after.
        still_open: Whether the plan's grade for the break before 6:15 may stand, since nothing on the list of closing signs stands in 6:14 (routed item ROM-FE-TB-01).
        would_change_it: UNAVAILABLE
        story: "Shall we sin because we are not under law but under grace?" The question of 6:15 is built from the last words of 6:14, so it leans on the passage before. The plan nevertheless starts a section here, and the writer followed it and gave the passage a fairly low grade for that reason. The plan lets a passage open on such a question only where the verses before have come to a close, and the writer had counted the answer "May it never be!" in 6:15 as that close. A reviewer objected that this answers the question of 6:15 itself, and the judge agreed: the passage now says that the start rests on the plan, and a ruling for the whole book allows that where the plan itself draws the break. At the other end, 6:19 breaks off to comment on its own way of speaking and then gives a command, so the passage ends at 6:18; no one asked to move either end. A cut before 6:17 was refused, because 6:17 carries on the word for slaves and is the second step of the same answer.
        story_by: orchestrating session, claude-opus-5-5
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/16
  13. low-confidence register: left open
        why_low_confidence: The row is held at medium_low because strategy §7 lists 6:11-6:15 among the regions expected to yield low or medium_low rows (EXTRACTED) and because the onset objection is built from 6:14's own words (MEASURED). Recorded alternative: Second rival: one row for all of P13, 6:15-6:23, nine verses, since the slave stem runs to 6:22 (MEASURED); rejected because 6:19 opens asyndetically on a comment about the speaker's idiom and turns to the imperative (INFERRED).
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> low_confidence_register.jsonl L607
  14. specialist-review queue: left open
        why_frontier_review_needed: Rival reading on record: Rejected: 6:17 opens with de and carries the slave stem of 6:16 forward (MEASURED) (6:16, 6:17, 6:18), so the thanksgiving is the answer's second step and closes nothing before it (INFERRED).
        concern_type: contested_between_lanes
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> frontier_escalation_queue.jsonl L607
  15. risk feed: left open
        possible_downstream_risk: It shares seams with the adjacent units at Rom.6.11-Rom.6.14 and Rom.6.19-Rom.6.23, so moving either boundary moves two units. It sits inside a frame shared with 1 other unit of this book. 2 questions on record name it, the widest of them classed campaign wide. The review record names it together with 6 other units.
        (tied to this unit by: the passage this number meant in a saved rows file)
        -> atlas_candidate_feed.jsonl L607
  language mention (greek_witnesses_differ, boundary_rationale): ...14), so the objection is generated from the verse before (MEASURED) (by this lane's script). The 6:15 wording differs between the witnesses: SBLGNT reads ⸀ἁμαρτήσωμεν (sbl:Rom.6.15) where RP reads Ἁμαρτήσομεν (rp:Rom.6.15), and ἀλλὰ (sbl:Rom.6.15) for the elided form (EXTRACTED) (...
  language mention (greek_witnesses_differ, device_notes): ...e writer's voice from the me genoito on (INFERRED) (decided without any reliance on translation punctuation). SBLGNT reads at 6:15 otherwise than RP: RP Ἁμαρτήσομεν (rp:Rom.6.15), SBLGNT reads ⸀ἁμαρτήσωμεν (sbl:Rom.6.15), and RP ἀλλ...
  No separate step found for: author_response, escalation, change, final_check, later_audit (it may still be recorded, for example in the disputes record)

