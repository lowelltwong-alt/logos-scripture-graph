# KR1: records, file 5 of 7

## W1-008, Romans 2:1-2:11 (its view goes on)

        exact_correction: {"field": "strongest_rejected_alternative", "old": "would hide the change of addressee", "new": "would hide the end of the second-person singular address"}
        evidence: ["s03_bytes.py: second-person singular pronouns at 2:1, 2:3, 2:4, 2:5 and next at 2:17; no new addressee is named in 2:6-2:16", "rom_device_inventory.json: apostrophe keys hit only 2:1 and 2:3 in 1:1-2:17; no VOCATIVE in 2:6-2:16 (s02_dump.py marks)", "at 2:6 the address ends and a third-person statement follows; no change to another addressee occurs"]
        -> sp_durable/Rom/review/landed/lens_L1_W1.json /findings/8
   9. L1, claude-opus-5-5: OBJECTED [L1-W1-010]
        kind: CONCERN
        tier: wording
        field: boundary_rationale
        exact_correction: {"field": "boundary_rationale", "old": "at no other verse of this part", "new": "at no other verse of 1:1-2:16"}
        evidence: ["s03_bytes.py: RP ';' only at 2:3 and 2:4 in 1:1-2:17", "register member flag cross_part_or_part_range ('this part')"]
        -> sp_durable/Rom/review/landed/lens_L1_W1.json /findings/9
  10. L1, claude-opus-5-5: OBJECTED [L1-W1-011]
        kind: CONCERN
        tier: row
        field: boundary_rationale
        evidence: ["Rom_rp.txt Rom.2.5 ends δικαιοκρισίας τοῦ θεοῦ, and Rom.2.6 opens ὃς ἀποδώσει: the relative pronoun takes the last noun of 2:5, so the seam falls inside one sentence", "no inventory family stands at 2:6 (s02_dump.py marks); §6 asks for 'the smallest unit with a text-signalled onset'", "the row's own rationale records this against the onset and holds medium_low; the only far-side signal it can cite is the end of the second-person pronouns after 2:5 (MEASURED)"]
        (tied to this unit by: the passage this number meant, by its verses and the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L1_W1.json /findings/10
  11. L2, claude-fable-5-2: OBJECTED [L2-W1-008]
        kind: DEFECT
        tier: tier
        field: boundary_evidence_refs
        exact_correction: {"field": "boundary_evidence_refs", "old": ["rp:Rom.1.32 [WARRANT-onset:far] the third-person catalogue ends: ἀλλὰ καὶ συνευδοκοῦσιν τοῖς πράσσουσιν (EXTRACTED)", "rp:Rom.2.1 [WARRANT-onset:near] APOSTROPHE formula o_anthrope with second person singular: Διὸ ἀναπολόγητος εἶ, ὦ ἄνθρωπε (EXTRACTED)", "rp:Rom.2.3 [DISCLOSURE-device] APOSTROPHE formula recurs: ὦ ἄνθρωπε (EXTRACTED)", "rp:Rom.2.3-Rom.2.4 [ANCHOR] RP question marks at both verses (MEASURED)", "rp:Rom.2.5 [WARRANT-close:near] the addressee's own case: θησαυρίζεις σεαυτῷ ὀργὴν ἐν ἡμέρᾳ ὀργῆς (EXTRACTED)", "sbl:Rom.2.5 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads ⸀ἀποκαλύψεως δικαιοκρισίας (EXTRACTED)", "rp:Rom.2.6 [WARRANT-close:far] general rule in the third person: ὃς ἀποδώσει ἑκάστῳ (EXTRACTED)", "rp:Rom.2.1-Rom.2.16 [ANCHOR] second-person singular pronoun at 2:1, 2:3, 2:4 and 2:5 only (MEASURED)", "rp:Rom.2.6-Rom.2.11 [WARRANT-rival:merge] 2.5/2.6 one row 2:1-2:11 would keep the sentence of 2:5-2:8 whole (INFERRED)"], "new": ["rp:Rom.1.32 [WARRANT-onset:far] the third-person catalogue ends: ἀλλὰ καὶ συνευδοκοῦσιν τοῖς πράσσουσιν (EXTRACTED)", "rp:Rom.2.1 [WARRANT-onset:near] APOSTROPHE formula o_anthrope: Διὸ ἀναπολόγητος εἶ, ὦ ἄνθρωπε (EXTRACTED)", "rp:Rom.2.3 [DISCLOSURE-device] APOSTROPHE formula recurs: ὦ ἄνθρωπε (EXTRACTED)", "rp:Rom.2.3-Rom.2.4 [ANCHOR] RP question marks at both verses (MEASURED)", "rp:Rom.2.5 [WARRANT-close:near] the addressee's own case:
~ θησαυρίζεις σεαυτῷ ὀργὴν ἐν ἡμέρᾳ ὀργῆς (EXTRACTED)", "sbl:Rom.2.5 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads ⸀ἀποκαλύψεως δικαιοκρισίας (EXTRACTED)", "rp:Rom.2.6 [WARRANT-close:far] general rule in the third person: ὃς ἀποδώσει ἑκάστῳ (INFERRED)", "rp:Rom.2.1-Rom.2.16 [ANCHOR] second-person singular pronoun at 2:1, 2:3, 2:4 and 2:5 only (MEASURED)", "rp:Rom.2.6-Rom.2.11 [WARRANT-rival:merge] 2.5/2.6 one row 2:1-2:11 would keep the sentence of 2:5-2:8 whole (INFERRED)"]}
        evidence: ["boundary_evidence_refs[1] states 'second person singular' for 2:1 under (EXTRACTED), and boundary_evidence_refs[6] states 'general rule in the third person' for 2:6 under (EXTRACTED). §8 rule 8: 'A grammatical label is INFERRED.' The row's boundary_rationale tiers both INFERRED ('with a second-person singular address (INFERRED)'; 'in the third person (INFERRED)').", "Pinned lines, tier REPORTED: rom_parsing 551 and 7756 (2:1, second singular); rom_parsing 651 (RP rp:Rom.2.6 ἀποδώσει, V-FAI-3S) and 7855 (SBLGNT twin, 'V- 3FAI-S--')."]
        -> sp_durable/Rom/review/landed/lens_L2_W1.json /findings/7
  12. L2, claude-fable-5-2: OBJECTED [L2-W1-009]
        kind: DEFECT
        tier: tier
        field: boundary_evidence_refs
        exact_correction: {"field": "boundary_evidence_refs", "old": ["rp:Rom.2.5 [WARRANT-onset:far] the address ends on the addressee's own case (INFERRED)", "rp:Rom.2.6 [WARRANT-onset:near] the rule of recompense in the third person: ὃς ἀποδώσει ἑκάστῳ κατὰ τὰ ἔργα αὐτοῦ (EXTRACTED)", "sbl:Rom.2.8 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads ⸂ὀργὴ καὶ θυμός⸃ (EXTRACTED)", "rp:Rom.2.9-Rom.2.10 [ANCHOR] the Jew-and-Greek pairing recurs (MEASURED)", "rp:Rom.2.11 [WARRANT-close:near] impartiality ground: οὐ γάρ ἐστιν προσωποληψία παρὰ τῷ θεῷ (EXTRACTED)", "sbl:Rom.2.11 [DISCLOSURE-note] difference verse on a spelling; SBLGNT reads προσωπολημψία (EXTRACTED)", "rp:Rom.2.12 [WARRANT-close:far] the law vocabulary enters: Ὅσοι γὰρ ἀνόμως ἥμαρτον (EXTRACTED)", "rp:Rom.1.1-Rom.2.15 [ANCHOR] law-stem census, first at 2:12 (MEASURED)", "rp:Rom.2.12-Rom.2.16 [WARRANT-rival:merge] 2.11/2.12 one row 2:6-2:16 would run to the day of judgment (INFERRED)"], "new": ["rp:Rom.2.5 [WARRANT-onset:far] the address ends on the addressee's own case (INFERRED)", "rp:Rom.2.6 [WARRANT-onset:near] the rule of recompense in the third person: ὃς ἀποδώσει ἑκάστῳ κατὰ τὰ ἔργα αὐτοῦ (INFERRED)", "sbl:Rom.2.8 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads ⸂ὀργὴ καὶ θυμός⸃ (EXTRACTED)", "rp:Rom.2.9-Rom.2.10 [ANCHOR] the Jew-and-Greek pairing recurs (MEASURED)", "rp:Rom.2.11 [WARRANT-close:near] impartiality ground: οὐ γάρ ἐστιν προσωποληψία παρὰ τῷ θεῷ (EXTRACTED)",
~ "sbl:Rom.2.11 [DISCLOSURE-note] difference verse on a spelling; SBLGNT reads προσωπολημψία (EXTRACTED)", "rp:Rom.2.12 [WARRANT-close:far] the law vocabulary enters: Ὅσοι γὰρ ἀνόμως ἥμαρτον (EXTRACTED)", "rp:Rom.1.1-Rom.2.15 [ANCHOR] law-stem census, first at 2:12 (MEASURED)", "rp:Rom.2.12-Rom.2.16 [WARRANT-rival:merge] 2.11/2.12 one row 2:6-2:16 would run to the day of judgment (INFERRED)"]}
        evidence: ["boundary_evidence_refs[1] states 'the rule of recompense in the third person' for 2:6 under (EXTRACTED). §8 rule 8: 'A grammatical label is INFERRED.' The row's boundary_rationale splits the two: the quotation (EXTRACTED), 'states the rule of recompense in the third person (INFERRED)'.", "Pinned lines, tier REPORTED: rom_parsing 651 (RP rp:Rom.2.6 ἀποδώσει, V-FAI-3S) and 7855 (SBLGNT twin)."]
        (tied to this unit by: the passage this number meant, by the rows file this record's file cites)
        -> sp_durable/Rom/review/landed/lens_L2_W1.json /findings/8
  13. comparison of two editions (script): LANGUAGE DISAGREEMENT
        verse: Rom.2.8
        differs_in: ["voice"]
        rp: {"word": "πειθομένοις", "code": "V-PMP-DPM", "parse": "voice: Middle", "source": "the Byzantine edition's own parsing (A:ROM.csv)"}
        sblgnt: {"word": "πειθομένοις", "code": "V- -PPPDPM-", "parse": "voice: passive", "source": "MorphGNT's parsing of SBLGNT (B:66-Ro-morphgnt.txt)"}
        boundary_rests_on_it: NO: the word stands inside 2:1-11; that passage opens on the question to "man" at 2:1 and ends at 2:11, before the law vocabulary of 2:12
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/decision_trail/greek_disagreements.v1.json /pairs/1
  14. boss: ruled
        verdict: CONFIRM
        ruling: Rom/review/landed/ruling_PB2_W1.json
        why: PB2 accepts part W1 (ACCEPT_WITH_CORRECTIONS), and the part replays to the reviewed bytes
        -> sp_durable/Rom/review/rom_boss_audit.v1.json /rows/7
  15. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W1-008]
        disposition: dismissed
        reason: Cured by the fix-up, re-read in the FIXUP rows at e1735fba (s3_measure.py and the row dump): the merged W1-008 tiers the RP question marks MEASURED (they stand at 2:3 and 2:4 and at no other verse of 1:1-2:16, measured) and tiers 'read as questions' and the application of section 2 ruling 1 INFERRED, in both boundary_rationale and strongest_rejected_alternative; the old sentence 'since 2:4 is a question (EXTRACTED)' is gone (count 0).
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /rulings/7
  16. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W1-009]
        disposition: dismissed
        reason: Cured by the fix-up, re-read in the FIXUP rows at e1735fba (s3_measure.py and the row dump): the phrase 'change of addressee' stands in no row (count 0); the rewritten rival speaks of the place where the singular address stops, which the pronoun census bears (second-person singular pronouns at 2:1, 2:3, 2:4, 2:5 and next at 2:17, measured).
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /rulings/8
  17. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W1-010]
        disposition: dismissed
        reason: Cured by the fix-up, re-read in the FIXUP rows at e1735fba (s3_measure.py and the row dump): W1-008.boundary_rationale now reads 'at no other verse of 1:1-2:16'; the phrase 'of this part' stands in no row (count 0).
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /rulings/9
  18. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W1-011]
        disposition: dismissed
        reason: Cured by the fix-up, re-read in the FIXUP rows at e1735fba (s3_measure.py and the row dump): FX-W1-01 was carried out: W1-008 spans Rom.2.1-Rom.2.11, the row that opened at 2:6 is removed, and 2:5/2:6 is disclosed as an interior turn. Measured: RP 2:5 ends on U+002C and 2:6 opens on the relative pronoun; check_tiling says GREEN, 48 of 48 verses, 9 decisions. The merged row states that it runs to 11 verses against section 6's expected two to eight (strategy line 163, read) and stays at medium_low.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /rulings/10
  19. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L2-W1-008]
        disposition: dismissed
        reason: Cured by the fix-up, re-read in the FIXUP rows at e1735fba (s3_measure.py and the row dump): in the merged W1-008 the 2:1 entry no longer carries a person label, and the 2:6 entry is rewritten as an interior-turn rival at (INFERRED); no grammatical label stands under (EXTRACTED) in the row's evidence refs (read whole).
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /rulings/19
  20. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L2-W1-009]
        disposition: dismissed
        reason: Cured by the fix-up, re-read in the FIXUP rows at e1735fba (s3_measure.py and the row dump): the row it was filed on is removed by the merge; its 2:6 entry survives only as W1-008's interior-turn rival at (INFERRED). rom_parsing.v1.jsonl lines 651 and 7855 (both REPORTED) give the verb of 2:6 as third singular, so INFERRED is not above the layer.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /rulings/20
  21. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L1-W1-008]
        disposition: fixup_order
        reason: Class T (T-c, T-mix): 'since 2:4 is a question (EXTRACTED)' rests on RP's question mark alone. Measured: RP prints ';' at the end of 2:3 and 2:4 and nowhere else in 1:1-2:16 (s05 has/ends). The mark is a surface form (MEASURED); that the verse is a question, and that section 2's ruling bars a seam there, are readings (INFERRED). The lens's longer rewrite adds claims this lane did not need; the tier is fixed inside the merged row's rewrite.
        ref: FX-W1-01
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W1.json /rulings/7
  22. part_boss, claude-fable-5-2: ruled [L1-W1-009]
        disposition: for_fable_end_review
        reason: Wording (OW-40): 'the change of addressee' against 'the end of the second-person singular address'. The sentence it stands in is rewritten by FX-W1-01 in any case.
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W1.json /rulings/8
  23. part_boss, claude-fable-5-2: ruled [L1-W1-010]
        disposition: for_fable_end_review
        reason: Wording only (OW-40): 'at no other verse of this part' against 'of 1:1-2:16'; the measured fact stands (RP ';' only at 2:3 and 2:4 in 1:1-2:16, s05).
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W1.json /rulings/9
  24. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L1-W1-011]
        disposition: fixup_order
        reason: Class C1 (C1-R6): W1-009 opens at 2:6, whose head depends on 2:5. Measured: RP 2:5 ends on a comma (U+002C) and 2:6 opens ὃς ἀποδώσει (s05 ends); the class ruling measured the same two facts. No section 7 disposition names a 2:5/2:6 seam (the W1 targets copied in the brief name P04 as a parent only). The remedy moves a seam and needs a writer: W1-008 and W1-009 become one row 2:1-2:11.
        ref: FX-W1-01
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W1.json /rulings/10
  25. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L2-W1-008]
        disposition: fixup_order
        reason: Class T (T-c): two grammatical labels stand under (EXTRACTED) in W1-008's evidence refs (2:1 'second person singular', 2:6 'in the third person'). Both entries are rewritten when the row is merged; the order carries the tier rule.
        ref: FX-W1-01
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W1.json /rulings/19
  26. part_boss, claude-fable-5-2: ruled FOR the objection or proposal [L2-W1-009]
        disposition: fixup_order
        reason: Class T (T-c): 'in the third person' under (EXTRACTED) in W1-009's 2:6 evidence ref. The row is merged into 2:1-2:11 by FX-W1-01, where 2:6 becomes interior; the order carries the tier rule.
        ref: FX-W1-01
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB_W1.json /rulings/20
  27. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W1-008]
        reason: (the same text as step 15)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /dismissed/4
  28. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W1-009]
        reason: (the same text as step 16)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /dismissed/5
  29. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W1-010]
        reason: (the same text as step 17)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /dismissed/6
  30. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L1-W1-011]
        reason: (the same text as step 18)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /dismissed/7
  31. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L2-W1-008]
        reason: (the same text as step 19)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /dismissed/15
  32. part_boss, claude-fable-5-2: ruled AGAINST the objection or proposal [L2-W1-009]
        reason: (the same text as step 20)
        (tied to this unit by: the unit named by the finding it rules on)
        -> sp_durable/Rom/review/landed/ruling_PB2_W1.json /dismissed/16
  33. disputes record: stated its reason
        listed_because: ["Rom.2.1-Rom.2.11: confidence medium_low", "Rom.2.1-Rom.2.11: the boundary moved", "a reviewer questioned the boundary or the reasons given for it"]
        escalation: The reviewer wrote that the remedies “(merge 2:1-2:11, or keep the seam) move a span; that is a ruling for the BOSS”. The whole-book question later asked by name whether 2:1-11, eleven verses where two to eight are expected, stands as one passage.
        ruling: {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": "Joined into one passage, 2:1-11, at fairly low confidence. Before: 2:1-5 and 2:6-11.", "reason": "The boss (claude-fable-5-2) ordered the merger on this fact: ‘RP 2:5 ends on a comma and 2:6 opens with a relative pronoun whose antecedent is the last noun of 2:5, so a row opening at 2:6 opens inside a sentence’. The whole-book ruling agreed and added why no other cut works: ‘2:4 is a question and cannot end a row, and 2:11 grounds 2:6-2:10 with gar’. (‘Gar’ is the Greek word for ‘for’.) One reviewer had objected that only an editor's question mark makes 2:4 a question, and the boss of this stretch had agreed that this is a reading and not a recorded fact.", "evidence": "Rom/review/landed/ruling_BB_BOOK.json; Rom/review/landed/ruling_PB_W1.json"}
        outcome: The boundary moved. Before: 2:1-5 and 2:6-11. After: 2:1-11, still at fairly low confidence. The next passage, 2:12-16, kept its span. The end of the "you" after 2:5 is now recorded as a turn inside the passage.
        before_after: Before: 2:1-5 and 2:6-11. After: 2:1-11, still at fairly low confidence. The next passage, 2:12-16, kept its span. The end of the "you" after 2:5 is now recorded as a turn inside the passage.
        still_open: Nothing on the boundary itself. Two notes on the writer's wording were closed when the passage was rewritten (routed items ROM-FE-PB-W1-04 and ROM-FE-PB-W1-05). The general question of long passages is routed item ROM-FE-BB-05.
        would_change_it: UNAVAILABLE
        story: In 2:1-5 Paul speaks to one person, "O man", and warns him about the day of judgment. From 2:6 he no longer says "you"; he states how God repays every person. The writer put a break there, and admitted in the same breath that it falls inside a sentence. One reviewer pressed that admission: in Greek 2:6 begins with "who", and the word it points back to is the last word of 2:5. The best case for the break is the change of address, which is real and can be counted. The boss ruled that a passage may not begin in the middle of a sentence, and the two became one passage, 2:1-11. The whole-book review asked the question again and gave the same answer; no doubt about this place was sent on.
        story_by: the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader
        story_date: 2026-12-14
        (tied to this unit by: the verse the record names)
        -> sp_durable/Rom/disputes.json /entries/3
  34. part_boss, claude-fable-5-2: ordered a change [FX-W1-01]
        order: Merge W1-008 and W1-009 into one row with span Rom.2.1-Rom.2.11 and remove the seam 2:5/2:6; W1-010 keeps its span Rom.2.12-Rom.2.16. Rewrite the merged row's fields from the bytes: the onset is the parent seam 1:32/2:1 as W1-008 has it; 2:5/2:6 is disclosed as an interior turn (the second-person singular pronouns stop after 2:5, MEASURED; the relative clause of 2:6 continues the sentence, INFERRED); the close is 2:11 as W1-009 has it. Carry these tier rules into the rewrite: the RP question marks at 2:3 and 2:4 are MEASURED as marks, and 'is a question' and the application of section 2's ruling are INFERRED; a person label ('second person singular', 'in the third person') is INFERRED or is dropped from an entry tiered EXTRACTED; the sentence on who the addressee is ('divided among readers') is tiered ASSUMED or dropped (class R, R-4). Do not claim a listed closure at 1:32 that is not there (C1-R1). Confidence no higher than medium_low unless the rewrite shows why.
        exact_spans: ["Rom.2.1-Rom.2.5", "Rom.2.6-Rom.2.11", "A row ending at 2:4 is barred by §2 ruling 1, since 2:4 is a question (EXTRACTED)", "§2's ruling that a question never closes a row keeps both questions inside this row (EXTRACTED)", "rp:Rom.2.1 [WARRANT-onset:near] APOSTROPHE formula o_anthrope with second person singular: Διὸ ἀναπολόγητος εἶ, ὦ ἄνθρωπε (EXTRACTED)", "rp:Rom.2.6 [WARRANT-close:far] general rule in the third person: ὃς ἀποδώσει ἑκάστῳ (EXTRACTED)", "rp:Rom.2.6 [WARRANT-onset:near] the rule of recompense in the third person: ὃς ἀποδώσει ἑκάστῳ κατὰ τὰ ἔργα αὐτοῦ (EXTRACTED)", "is divided among readers, and this row decides nothing it cannot measure (INFERRED)"]
        fact: RP 2:5 ends on a comma and 2:6 opens with a relative pronoun whose antecedent is the last noun of 2:5, so a row opening at 2:6 opens inside a sentence (C1-R6); no section 7 disposition names that seam.
        verse: 2:6
        -> sp_durable/Rom/review/landed/ruling_PB_W1.json /fixup_orders/0
  35. measured from the saved versions: BOUNDARY MOVED
        boundary_change: merged
        before: ["Rom.2.1-Rom.2.5", "Rom.2.6-Rom.2.11"]
        after: ["Rom.2.1-Rom.2.11"]
        from_version: sp_durable/Rom/writer/draft_rows_combined.jsonl
        to_version: sp_durable/Rom/rows_v1_final.jsonl
        decided in step(s): 15, 18, 19, 20, 21, 25, 26, 27, 30, 31, 32
        (tied to this unit by: span overlap between two saved versions)
        -> sp_durable/Rom/writer/draft_rows_combined.jsonl L8
  36. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: MEASURED
        field: span
        order: FX-W1-01
        evidence: work/measure.py on Rom_rp.txt and Rom_sbl.txt (question marks only at 2:3, 2:4; pronoun forms sy/sou/soi/se/seauton/seauto at 2:1, 2:3, 2:4, 2:5 then 2:17; RP 2:5 ends U+002C, 2:6 opens on the relative pronoun; day stem at 2:5 and 2:16); Greek sliced by work/build.py g()
        before: Rom.2.1-Rom.2.5
        after: Rom.2.1-Rom.2.11
        -> sp_durable/Rom/review/landed/fixup_W1_changes.json /changes/0
  37. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: INFERRED
        field: boundary_rationale
        order: FX-W1-01
        evidence: (the same text as step 36)
        before: Onset at the parent seam 1:32/2:1: on the near side 1:32 closes the third-person catalogue (INFERRED). On the far side the APOSTROPHE family formula opens 2:1 (EXTRACTED) with a second-person singular address (INFERRED), rp:Rom.2.1 Διὸ ἀναπολόγητος εἶ, ὦ ἄνθρωπε (EXTRACTED). The dio links the address back to 1:32, which the strategy records as evidence against this A seam (EXTRACTED). No RP pilcrow stands at 2:1 (EXTRACTED). Interior: 2:2 interposes a first-person plural principle (INFERRED), and the apostrophe recurs as rp:Rom.2.3 Λογίζῃ δὲ τοῦτο, ὦ ἄνθρωπε (EXTRACTED). RP prints a question mark at 2:3 and at 2:4 and at no other verse of this part (MEASURED). §2's ruling that a question never closes a row keeps both questions inside this row (EXTRACTED). Close: 2:5 answers them with the addressee's own case (INFERRED), opening rp:Rom.2.5 Κατὰ δὲ τὴν σκληρότητά σου (EXTRACTED). A second-person singular pronoun stands in 2:1, 2:3, 2:4 and 2:5 and in no verse from 2:6 to 2:16 (MEASURED). 2:5 is a difference verse and a sign site (EXTRACTED). SBLGNT reads sbl:Rom.2.5 ⸀ἀποκαλύψεως δικαιοκρισίας where RP joins the two nouns with kai (EXTRACTED). Far side: 2:6 states the rule of recompense to each person in the third person (INFERRED), as rp:Rom.2.6 ὃς ἀποδώσει ἑκάστῳ κατὰ τὰ ἔργα αὐτοῦ (EXTRACTED). Against this close: 2:6 is a relative clause on the closing noun of 2:5, so the seam falls inside one sentence (INFERRED), and the day noun of 2:5 returns at 2:16
~ (MEASURED). The row is held at medium_low for that reason (INFERRED).
        after: Onset at the parent seam 1:32/2:1: on the near side the third-person catalogue stops with 1:32 (INFERRED), and no inventory formula stands at 1:32, so no listed closure is claimed there (EXTRACTED). On the far side the APOSTROPHE family formula opens 2:1 (EXTRACTED) with a second-person singular address (INFERRED), rp:Rom.2.1 Διὸ ἀναπολόγητος εἶ, ὦ ἄνθρωπε (EXTRACTED). The dio links the address back to 1:32, which the strategy records as evidence against this A seam (EXTRACTED). No RP pilcrow stands at 2:1 (EXTRACTED). Interior: 2:2 interposes a first-person plural principle (INFERRED), and the apostrophe recurs as rp:Rom.2.3 Λογίζῃ δὲ τοῦτο, ὦ ἄνθρωπε (EXTRACTED). RP prints a question mark at 2:3 and at 2:4 and at no other verse of 1:1-2:16 (MEASURED). Both verses are read as questions, and §2's ruling that a question never closes a row is applied to keep them inside this row (INFERRED). 2:5 answers them with the addressee's own case (INFERRED), opening rp:Rom.2.5 Κατὰ δὲ τὴν σκληρότητά σου (EXTRACTED). 2:5 is a difference verse and a sign site (EXTRACTED). SBLGNT reads sbl:Rom.2.5 ⸀ἀποκαλύψεως δικαιοκρισίας where RP joins the two nouns with kai (EXTRACTED). Interior turn at 2:5/2:6, disclosed and not taken as a seam: a second-person singular pronoun stands in 2:1, 2:3, 2:4 and 2:5 and in no verse from 2:6 to 2:16 (MEASURED). 2:6 states the rule of recompense to each person in the third person (INFERRED), as rp:Rom.2.6 ὃς ἀποδώσει ἑκάστῳ κατὰ τὰ ἔργα αὐτοῦ
~ (EXTRACTED). Its opening relative pronoun takes up the last noun of 2:5, so the sentence continues across the turn and this row keeps it whole (INFERRED). 2:6 carries no citation formula, being in neither the CITATION family nor the §2 sweep list (EXTRACTED). Whether it echoes a scriptural wording cannot be settled by a formula census (UNAVAILABLE). 2:7-2:10 distribute recompense to doers of good and of evil in a crossed order (INFERRED), and the Jew-and-Greek pairing of 1:16 returns at 2:9 and 2:10 (MEASURED). 2:8 is a difference verse and a sign site (EXTRACTED). SBLGNT reads sbl:Rom.2.8 ⸂ὀργὴ καὶ θυμός⸃ where RP prints the two nouns in the other order (EXTRACTED). Close at 2:11/2:12: on the near side 2:11 grounds the distribution with gar on God's impartiality (INFERRED), rp:Rom.2.11 οὐ γάρ ἐστιν προσωποληψία παρὰ τῷ θεῷ (EXTRACTED). SBLGNT spells the noun sbl:Rom.2.11 προσωπολημψία, and 2:11 is a difference verse on that spelling (EXTRACTED). The recompense rule of 2:6 and the impartiality ground of 2:11 frame 2:7-2:10 (INFERRED). Far side: 2:12 opens with gar and brings in the law (INFERRED), rp:Rom.2.12 Ὅσοι γὰρ ἀνόμως ἥμαρτον (EXTRACTED). No word of the law stem stands in 1:1-2:11, while it stands in 2:12, 2:13, 2:14 and 2:15 (MEASURED). Against the close: the gar of 2:12 grounds 2:11, a link across the seam (INFERRED), and the day noun of 2:5 returns at 2:16 (MEASURED). The row runs to 11 verses, above the two to eight that §6 expects in the argument (EXTRACTED). It
~ is held as a single unit because the questions take their answer at 2:5 and the sentence of 2:5 runs on into the recompense frame (INFERRED). Held below medium for the turn inside the row and the gar across its close (INFERRED).
        -> sp_durable/Rom/review/landed/fixup_W1_changes.json /changes/1
  38. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: INFERRED
        field: boundary_evidence_refs
        order: FX-W1-01
        evidence: (the same text as step 36)
        before: ["rp:Rom.1.32 [WARRANT-onset:far] the third-person catalogue ends: ἀλλὰ καὶ συνευδοκοῦσιν τοῖς πράσσουσιν (EXTRACTED)", "rp:Rom.2.1 [WARRANT-onset:near] APOSTROPHE formula o_anthrope with second person singular: Διὸ ἀναπολόγητος εἶ, ὦ ἄνθρωπε (EXTRACTED)", "rp:Rom.2.3 [DISCLOSURE-device] APOSTROPHE formula recurs: ὦ ἄνθρωπε (EXTRACTED)", "rp:Rom.2.3-Rom.2.4 [ANCHOR] RP question marks at both verses (MEASURED)", "rp:Rom.2.5 [WARRANT-close:near] the addressee's own case: θησαυρίζεις σεαυτῷ ὀργὴν ἐν ἡμέρᾳ ὀργῆς (EXTRACTED)", "sbl:Rom.2.5 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads ⸀ἀποκαλύψεως δικαιοκρισίας (EXTRACTED)", "rp:Rom.2.6 [WARRANT-close:far] general rule in the third person: ὃς ἀποδώσει ἑκάστῳ (EXTRACTED)", "rp:Rom.2.1-Rom.2.16 [ANCHOR] second-person singular pronoun at 2:1, 2:3, 2:4 and 2:5 only (MEASURED)", "rp:Rom.2.6-Rom.2.11 [WARRANT-rival:merge] 2.5/2.6 one row 2:1-2:11 would keep the sentence of 2:5-2:8 whole (INFERRED)"]
        after: ["rp:Rom.1.32 [WARRANT-onset:far] the third-person catalogue stops: ἀλλὰ καὶ συνευδοκοῦσιν τοῖς πράσσουσιν (INFERRED)", "rp:Rom.2.1 [WARRANT-onset:near] APOSTROPHE formula o_anthrope: Διὸ ἀναπολόγητος εἶ, ὦ ἄνθρωπε (EXTRACTED)", "rp:Rom.2.3 [DISCLOSURE-device] APOSTROPHE formula recurs: ὦ ἄνθρωπε (EXTRACTED)", "rp:Rom.2.3-Rom.2.4 [ANCHOR] RP question marks at both verses (MEASURED)", "rp:Rom.2.5 [ANCHOR] the addressee's own case: θησαυρίζεις σεαυτῷ ὀργὴν ἐν ἡμέρᾳ ὀργῆς (INFERRED)", "sbl:Rom.2.5 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads ⸀ἀποκαλύψεως δικαιοκρισίας (EXTRACTED)", "rp:Rom.2.1-Rom.2.16 [ANCHOR] second-person singular pronoun at 2:1, 2:3, 2:4 and 2:5 only (MEASURED)", "rp:Rom.2.6 [WARRANT-rival:near] 2.5/2.6 interior turn to the rule of recompense, on a relative pronoun: ὃς ἀποδώσει ἑκάστῳ κατὰ τὰ ἔργα αὐτοῦ (INFERRED)", "rp:Rom.2.5 [WARRANT-rival:far] 2.5/2.6 its last noun is taken up by the relative pronoun of 2:6 (INFERRED)", "sbl:Rom.2.8 [DISCLOSURE-mark] difference verse and sign site; SBLGNT reads ⸂ὀργὴ καὶ θυμός⸃ (EXTRACTED)", "rp:Rom.2.9-Rom.2.10 [ANCHOR] the Jew-and-Greek pairing recurs (MEASURED)", "rp:Rom.2.11 [WARRANT-close:near] impartiality ground: οὐ γάρ ἐστιν προσωποληψία παρὰ τῷ θεῷ (INFERRED)", "sbl:Rom.2.11 [DISCLOSURE-note] difference verse on a spelling; SBLGNT reads προσωπολημψία (EXTRACTED)", "rp:Rom.2.12 [WARRANT-close:far] the law vocabulary enters: Ὅσοι γὰρ ἀνόμως ἥμαρτον (INFERRED)",
~ "rp:Rom.1.1-Rom.2.15 [ANCHOR] law-stem census, first at 2:12 (MEASURED)", "rp:Rom.2.12-Rom.2.16 [WARRANT-rival:merge] 2.11/2.12 one row 2:6-2:16 would run to the day of judgment (INFERRED)"]
        -> sp_durable/Rom/review/landed/fixup_W1_changes.json /changes/2
  39. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: INFERRED
        field: strongest_rejected_alternative
        order: FX-W1-01
        evidence: (the same text as step 36)
        before: One row 2:1-2:11, which keeps the sentence of 2:5-2:8 whole and ends on God's impartiality at 2:11 (INFERRED). Rejected because an 11-verse row would hide the change of addressee: the singular address ends at 2:5 (MEASURED), and 2:6-2:11 is framed by recompense to each at 2:6 and by impartiality at 2:11 (INFERRED). A row ending at 2:4 is barred by §2 ruling 1, since 2:4 is a question (EXTRACTED).
        after: A row seam at 2:5/2:6, giving one row where the singular address stops and another for the recompense frame 2:6-2:11 (INFERRED). For it: the second-person singular pronouns stop after 2:5 (MEASURED). Rejected: 2:6 opens with a relative pronoun on the last noun of 2:5, so the second row would open inside a sentence (INFERRED), and no §7 disposition names that seam (EXTRACTED). A row ending at 2:4 is barred by §2 ruling 1, applied to 2:4 because it is read as a question (INFERRED). Second rival: the merge of 2:6-2:11 with 2:12-2:16, one row holding the whole judgment-by-works argument to the day named in 2:16 (INFERRED). Rejected because the law vocabulary enters at 2:12 (MEASURED), because 2:11 closes the frame opened at 2:6, and because that row too would open inside the sentence of 2:5 (INFERRED).
        -> sp_durable/Rom/review/landed/fixup_W1_changes.json /changes/3
  40. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: INFERRED
        field: observed_substrate_signals
        order: FX-W1-01
        evidence: (the same text as step 36)
        before: ["APOSTROPHE o_anthrope at 2:1 and 2:3 (EXTRACTED)", "RP question marks at 2:3 and 2:4 (MEASURED)", "second-person singular pronoun census over 2:1-2:16 (MEASURED)", "SBLGNT sign site at 2:5 (EXTRACTED)", "no RP pilcrow in 2:1-2:6 (EXTRACTED)"]
        after: ["APOSTROPHE o_anthrope at 2:1 and 2:3 (EXTRACTED)", "RP question marks at 2:3 and 2:4 (MEASURED)", "second-person singular pronoun census over 2:1-2:16 (MEASURED)", "SBLGNT sign sites at 2:5 and 2:8 (EXTRACTED)", "law-stem census over 1:1-2:16 (MEASURED)", "Jew-and-Greek pairing at 1:16, 2:9 and 2:10 (MEASURED)", "no RP pilcrow in 2:1-2:12 (EXTRACTED)"]
        -> sp_durable/Rom/review/landed/fixup_W1_changes.json /changes/4
  41. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: INFERRED
        field: device_notes
        order: FX-W1-01
        evidence: (the same text as step 36)
        before: Sign verse of the span, bare: 2:5 (EXTRACTED). 2:5 is the span's only difference verse (EXTRACTED); the kai between the two nouns is RP's (EXTRACTED). Voice extent: the address is Paul's to a singular interlocutor, who is given no words of his own in 2:1-2:5 (INFERRED); who that addressee is (a gentile moralist, a Jewish interlocutor, or any judge) is divided among readers, and this row decides nothing it cannot measure (INFERRED). Apostrophe row slices are attributed as (EXTRACTED): Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary (EXTRACTED).
        after: Sign verses of the span, bare: 2:5 and 2:8 (EXTRACTED). Difference verses of the span: 2:5, 2:8 and 2:11, each disclosed above (EXTRACTED); the kai between the two nouns of 2:5 is RP's (EXTRACTED). At 2:8 SBLGNT also prints a shorter form of the word for disobeying and no men after it (MEASURED). Voice extent: the address is Paul's to a singular interlocutor, who is given no words of his own in 2:1-2:11 (INFERRED). Who that addressee is stays open here, because no reception source is staged (UNAVAILABLE). The crossed order of 2:7-2:10 is this row's reading of the structure, not a measured fact (INFERRED). Apostrophe row slices are attributed as (EXTRACTED): Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary (EXTRACTED).
        -> sp_durable/Rom/review/landed/fixup_W1_changes.json /changes/5
  42. fix-up_author, claude-opus-5-5 (as launched): changed the text
        tier: MEASURED
        field: (whole row)
        order: FX-W1-01
        evidence: the order's 'Merge W1-008 and W1-009 into one row'; check_tiling.py on the deliverable copy
        before: {"decision_id": "W1-009", "book": "Rom", "model_id": "M8_fable", "chunk_index_in_book": 9, "span": "Rom.2.6-Rom.2.11", "boundary_rationale": "Onset: rp:Rom.2.6 ὃς ἀποδώσει ἑκάστῳ κατὰ τὰ ἔργα αὐτοῦ (EXTRACTED) states the rule of recompense in the third person (INFERRED). No second-person singular pronoun stands in 2:6-2:16 (MEASURED). Near side: 2:5 closes the address to the judge on his own stored-up wrath (INFERRED). Against the onset: 2:6 opens with a relative pronoun on the last noun of 2:5, so the row begins inside a sentence (INFERRED). 2:6 carries no citation formula, being in neither the CITATION family nor the §2 sweep list (EXTRACTED). Whether it echoes a scriptural wording cannot be settled by a formula census (UNAVAILABLE). Interior: 2:7-2:10 distribute recompense to doers of good and of evil in a crossed order (INFERRED), and the Jew-and-Greek pairing of 1:16 returns at 2:9 and 2:10 (MEASURED). 2:8 is a difference verse and a sign site (EXTRACTED). SBLGNT reads sbl:Rom.2.8 ⸂ὀργὴ καὶ θυμός⸃ where RP prints the two nouns in the other order (EXTRACTED). Close: 2:11 grounds the distribution with gar on God's impartiality (INFERRED), rp:Rom.2.11 οὐ γάρ ἐστιν προσωποληψία παρὰ τῷ θεῷ (EXTRACTED). SBLGNT spells the noun sbl:Rom.2.11 προσωπολημψία, and 2:11 is a difference verse on that spelling (EXTRACTED). The recompense rule of 2:6 and the impartiality ground of 2:11 frame 2:7-2:10 as one unit (INFERRED). Far side: 2:12 opens with gar and brings in
