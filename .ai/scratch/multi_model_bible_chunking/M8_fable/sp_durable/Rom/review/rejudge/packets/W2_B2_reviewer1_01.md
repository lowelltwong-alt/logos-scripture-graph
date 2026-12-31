# Everything reviewer 1 wrote on this part. It was written on an earlier wording; judge it against the wording above (1 of 2)

## Reviewer 1, finding L1-W2-001
id: L1-W2-001
row_id: W2-001
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - pmarks_Rom.json rp_sbl_differences holds Rom.2.16 and sbl_variant_sites holds Rom.2.16 (span_open 2, span_close 2, single_word_variant 1)
  - Rom_sbl.txt sbl:Rom.2.16 carries ⸂Χριστοῦ Ἰησοῦ⸃ where the row quotes the RP order of the two names at rp:Rom.2.16
  - W2-001 boundary_rationale quotes the 2:16 phrase through the names as its onset far-side warrant and names no SBLGNT reading at 2:16; strategy §8 rule 5: where a row's argument rests on wording at a difference verse, disclose the SBLGNT reading
  - check.py/build.py: the gospel phrase is present on the skeleton of both rp:Rom.2.16 and sbl:Rom.2.16 = True
- exact_correction:
  field: boundary_rationale
  old: κατὰ τὸ εὐαγγέλιόν μου, διὰ Ἰησοῦ χριστοῦ (rp:Rom.2.16), a close on the day of judgment (INFERRED).
  new: κατὰ τὸ εὐαγγέλιόν μου, διὰ Ἰησοῦ χριστοῦ (rp:Rom.2.16), a close on the day of judgment (INFERRED). 2:16 is an RP/SBLGNT difference verse and an SBLGNT sign site, and SBLGNT prints the two names in the other order, ⸂Χριστοῦ Ἰησοῦ⸃ (sbl:Rom.2.16) (EXTRACTED); the close rests on the gospel phrase, which both print (INFERRED).

## Reviewer 1, finding L1-W2-002
id: L1-W2-002
row_id: W2-003
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - check.py skeleton sweep of second-person singular pronouns (su, sou, soi, se) over rp:Rom.2.17-Rom.3.8: hits at 2:17, 2:25 and 2:27; none at 2:28, 2:29, 3:1, 3:2 or 3:3; the next hits are at 3:4, inside the quotation
  - W2-002 strongest_rejected_alternative itself places the change at 2:27/2:28: 'the address gives way to a third-person definition'
  - strategy §10 C1: a row opening on a cal_no_onset verse (3:1 is one) must name a closure of the row before it; the addressee change named here falls two verses inside that row, not at 2:29/3:1
- exact_correction:
  field: boundary_rationale
  old: The unit before 3:1 has closed with an addressee change: the second-person singular of 2:17-27 gives way to a third-person question about the Jew and circumcision (INFERRED).
  new: The unit before 3:1 has closed with an addressee change inside it: the second-person singular of 2:17-27 gives way at 2:28 to a third-person definition of the Jew, and the third-person question of 3:1 continues that person, so the change falls at 2:27/2:28 and not at this seam (INFERRED).

## Reviewer 1, finding L1-W2-003
id: L1-W2-003
row_id: W2-003
field: boundary_evidence_refs
kind: CONCERN
tier: tier
- evidence:
  - W2-003 boundary_evidence_refs entry rp:Rom.3.1 [WARRANT-onset:near] tags 'after an addressee change' EXTRACTED; the rationale tags the same claim INFERRED, and no inventory or mark file records an addressee change
  - check.py pronoun sweep: the change of person falls at 2:27/2:28, not at 2:29/3:1
- exact_correction:
  field: boundary_evidence_refs
  - old:
    - rp:Rom.2.29 [WARRANT-onset:far] antithetic close οὗ ὁ ἔπαινος οὐκ ἐξ ἀνθρώπων, ἀλλ’ ἐκ τοῦ θεοῦ (INFERRED)
    - rp:Rom.3.1 [WARRANT-onset:near] DIATRIBE_QUESTION Τί οὖν τὸ περισσὸν τοῦ Ἰουδαίου, after an addressee change (EXTRACTED)
    - rp:Rom.3.2 [ANCHOR] answer Πολὺ κατὰ πάντα τρόπον (INFERRED)
    - rp:Rom.3.3 [ANCHOR] question form Τί γὰρ εἰ ἠπίστησάν τινες from the sweep list (EXTRACTED)
    - rp:Rom.3.4 [WARRANT-close:near] ME_GENOITO answer and CITATION formula καθὼς γέγραπται (EXTRACTED)
    - sbl:Rom.3.4 [DISCLOSURE-device] SBLGNT reads ⸀νικήσεις in the quotation (EXTRACTED)
    - rp:Rom.3.5 [WARRANT-close:far] DIATRIBE_QUESTION τί ἐροῦμεν (EXTRACTED)
    - rp:Rom.3.5-Rom.3.8 [WARRANT-rival:merge] 3.4/3.5 one exchange through the verdict clause (INFERRED)
    - sbl:Rom.3.2 [DISCLOSURE-mark] SBLGNT sign site; a variant site decides nothing (EXTRACTED)
  - new:
    - rp:Rom.2.29 [WARRANT-onset:far] antithetic close οὗ ὁ ἔπαινος οὐκ ἐξ ἀνθρώπων, ἀλλ’ ἐκ τοῦ θεοῦ (INFERRED)
    - rp:Rom.3.1 [WARRANT-onset:near] DIATRIBE_QUESTION Τί οὖν τὸ περισσὸν τοῦ Ἰουδαίου (EXTRACTED)
    - rp:Rom.3.2 [ANCHOR] answer Πολὺ κατὰ πάντα τρόπον (INFERRED)
    - rp:Rom.3.3 [ANCHOR] question form Τί γὰρ εἰ ἠπίστησάν τινες from the sweep list (EXTRACTED)
    - rp:Rom.3.4 [WARRANT-close:near] ME_GENOITO answer and CITATION formula καθὼς γέγραπται (EXTRACTED)
    - sbl:Rom.3.4 [DISCLOSURE-device] SBLGNT reads ⸀νικήσεις in the quotation (EXTRACTED)
    - rp:Rom.3.5 [WARRANT-close:far] DIATRIBE_QUESTION τί ἐροῦμεν (EXTRACTED)
    - rp:Rom.3.5-Rom.3.8 [WARRANT-rival:merge] 3.4/3.5 one exchange through the verdict clause (INFERRED)
    - sbl:Rom.3.2 [DISCLOSURE-mark] SBLGNT sign site; a variant site decides nothing (EXTRACTED)

## Reviewer 1, finding L1-W2-004
id: L1-W2-004
row_id: W2-003
field: boundary_rationale
kind: DEFECT
tier: tier
- evidence:
  - rom_device_inventory.json formulae.kathos_gegraptai verses_rp holds Rom.3.4 and formulae.me_genoito verses_rp holds Rom.3.4: the hits are EXTRACTED
  - Rom_rp.txt rp:Rom.3.4: the formula stands mid-verse and the quotation follows it; the inventory records no quotation extent, and strategy §8 rule 4 makes a quotation's end a reading (where the argument's own voice resumes)
  - strategy §8 rule 8: a device claim is EXTRACTED from rom_device_inventory.json; the extent claim is not in that file
- exact_correction:
  field: boundary_rationale
  old: and ends on a quotation introduced by καθὼς γέγραπται (rp:Rom.3.4), so the citation ends with the verse (EXTRACTED).
  new: and carries the formula καθὼς γέγραπται (rp:Rom.3.4) (EXTRACTED). The quotation it introduces runs to the end of the verse, so the citation ends with the verse (INFERRED).

## Reviewer 1, finding L1-W2-005
id: L1-W2-005
row_id: W2-004
field: boundary_rationale
kind: DEFECT
tier: tier
- evidence:
  - rom_device_inventory.json: me_genoito and kathos_gegraptai both list Rom.3.4 (EXTRACTED); the end of the quotation at 3:4 is not recorded by any pinned file
  - strategy §8 rule 4 and rule 8: a quotation's end is read where the argument's voice resumes; the tier for that reading is INFERRED
- exact_correction:
  field: boundary_rationale
  old:  and the citation ends with that verse (EXTRACTED).
  new:  (EXTRACTED), and the citation ends with that verse (INFERRED).

## Reviewer 1, finding L1-W2-006
id: L1-W2-006
row_id: W2-005
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - strategy_plan_Rom.json cal_no_onset.verses_web holds 3:9, so C1 asks for a closure of the row before (W2-004, 3:5-3:8)
  - rom_device_inventory.json me_genoito verses_rp holds Rom.3.6, interior to W2-004; W2-004's own rationale says 3:7 'restates the objection' and 3:8 'extends it', closing on the verdict clause (INFERRED there)
  - check.py: no family formula lists Rom.3.7 or Rom.3.8
  - W2-007 states the parallel case openly ('follows a concluding statement rather than one of the listed closure kinds'); W2-005 tiers the 3:6 answer as the closure without that statement
- exact_correction:
  field: boundary_rationale
  old: 3:8 then ends on Paul's verdict against the slanderers (INFERRED).
  new: 3:8 then ends on Paul's verdict against the slanderers (INFERRED). The objection that me genoito answered is taken up again at 3:7-8, so the closure nearest the seam is that verdict clause, which is not one of the closure kinds C1 lists, and this is carried for review (INFERRED).

## Reviewer 1, finding L1-W2-007
id: L1-W2-007
row_id: W2-005
field: boundary_rationale
kind: CONCERN
tier: wording
- evidence:
  - rom_device_inventory.json formulae.ho_nomos_legei: family 'citation', verses_rp Rom.3.19 and Rom.7.7
  - rom_device_inventory.json citation_sweep_constants.family_members.CITATION lists kathos_gegraptai, kathaper_gegraptai, gegraptai_gar, legei_he_graphe, esaias_legei_krazei, david_legei, moses_graphei, moses_legei, kathos_proeireken; ho_nomos_legei is not a member
  - strategy §2 CITATION RP verse list has no 3:19; 'of the citation family' can be read as the CITATION family, which a citation-formula onset rule (§2: a citation formula opens no row) would then touch
- exact_correction:
  field: boundary_rationale
  old: That phrase is the ho_nomos_legei formula of the citation family at 3:19 (EXTRACTED).
  new: That phrase is the ho_nomos_legei formula at 3:19, a formula the inventory files under citation but outside the CITATION family's members, whose verse list in §2 has no 3:19 (EXTRACTED).

## Reviewer 1, finding L1-W2-008
id: L1-W2-008
row_id: W2-007
field: device_notes
kind: DEFECT
tier: row
- evidence:
  - book_strategy_Rom.md §6 (binding, copied in the brief): 'A confessional formula (1:3-4, 3:24-26, 4:25, 10:9) is a feature recorded inside its row, not a unit_type'
  - W2-007 spans 3:21-3:26 and holds 3:24-26; none of its 23 fields names the confessional formula (boundary_rationale, device_notes, literature_type_guess and observed_substrate_signals read whole)
- exact_correction:
  field: device_notes
  old: No reading moves a seam (INFERRED).
  new: No reading moves a seam (INFERRED). The strategy names 3:24-26 a confessional formula, recorded here as a feature inside the row and not as its unit_type, with no position taken on the formula's origin (EXTRACTED).

## Reviewer 1, finding L1-W2-009
id: L1-W2-009
row_id: W2-007
field: device_notes
kind: CONCERN
tier: tier
- evidence:
  - Rom_web_clean.txt web:Rom.3.22 holds the quoted words (check.py exact substring: True); that the rendering takes one side of the pistis Christou division is a reading of the translation, not a fact of the file
- exact_correction:
  field: device_notes
  old: , one side of that division (EXTRACTED).
  new:  (EXTRACTED), which reads as one side of that division (INFERRED).

## Reviewer 1, finding L1-W2-010
id: L1-W2-010
row_id: W2-007
field: device_notes
kind: CONCERN
tier: tier
- evidence:
  - BRIEF_W.template.md lines 84-87: no version or reception source is staged; reception is prose metadata, attributed
  - book_strategy_Rom.md §7 target disposition names 'the propitiation and expiation readings' for 3:25; W2-007 adds a third reading (the mercy seat) that no pinned file names (grep of book_strategy_Rom.md for 'mercy': absent)
  - W2-007 device_notes tiers the pistis Christou and 3:25 readings REPORTED and attributes them to 'some traditions' and 'others', naming no tradition (§8 rule 7: attribute it to its tradition)
exact_correction: null
no_correction_reason: The right tier and attribution for reception knowledge with no staged source (REPORTED with no reporter, or ASSUMED) is a campaign-level ruling for the BOSS, and naming the traditions needs a reception source this lane cannot ground in the bytes.

## Reviewer 1, finding L1-W2-011
id: L1-W2-011
row_id: W2-008
field: boundary_rationale
kind: DEFECT
tier: tier
- evidence:
  - rom_device_inventory.json me_genoito (family diatribe_answer) verses_rp holds Rom.3.31: the hit is EXTRACTED
  - strategy §2: ME_GENOITO's role is 'evidence' and it is a texture signal; that it closes the exchange is a reading of the row's structure, which no pinned file records
- exact_correction:
  field: boundary_rationale
  old: The me genoito at 3:31 closes the exchange (EXTRACTED).
  new: The me genoito at 3:31 closes the exchange (INFERRED).

## Reviewer 1, finding L1-W2-012
id: L1-W2-012
row_id: W2-008
field: boundary_rationale
kind: CONCERN
tier: tier
- evidence:
  - rom_device_inventory.json ti_oun_eroumen verses_rp holds Rom.4.1 (EXTRACTED); the new-subject reading is not in the inventory
  - the W3-001 seam row carried in the brief tiers the same claim '[subject reading (INFERRED)]'
- exact_correction:
  field: boundary_rationale
  old: a DIATRIBE_QUESTION that names a new subject (EXTRACTED).
  new: a DIATRIBE_QUESTION (EXTRACTED) that names a new subject (INFERRED).

## Reviewer 1, finding L1-W2-013
id: L1-W2-013
row_id: W2-008
field: device_notes
kind: CONCERN
tier: tier
- evidence:
  - BRIEF_W.template.md lines 84-87: no reception source is staged
  - W2-008 device_notes: 'some traditions read it as justification by faith alone, and others read works of law as markers of covenant identity (REPORTED)'; neither tradition is named and no pinned file holds the second reading (grep of book_strategy_Rom.md for 'covenant': absent)
exact_correction: null
no_correction_reason: Same campaign-level question as the 3:25 and pistis Christou notes in W2-007: the tier and attribution of unstaged reception knowledge is for the BOSS, and naming traditions needs a source this lane cannot ground.

## Reviewer 1, notes on the steps for W2-001
row_id: W2-001
- checks:
  [1]
    step: 1 seam from both sides
    result: Front 2:16/2:17 (parent seam P05, grade B): near side 2:16 judgment clause, far side named second-person addressee at 2:17; agrees with the carried W1-010 row, which closes at 2:16 on the same reading. Back 2:24/2:25: near side verse-final citation formula at 2:24 (Rom_rp.txt: formula then full stop at verse end); far side circumcision enters at 2:25, absent from 2:17-2:24 on the RP skeleton (check.py: 0 hits), with the gar link back to 2:23 stated against the seam.
  [2]
    step: 2 devices
    result: kathos_gegraptai (CITATION) lists Rom.2.24 in rom_device_inventory.json: present. No family formula lists 2:17 or 2:25 (check.py). 2:17 is not on the cal_no_onset list, so C1 does not apply. No unweighed device in 2:17-2:24.
  [3]
    step: 3 voice extent
    result: Second-person singular address runs 2:17-2:23 (pronoun hit at 2:17; verbs not swept) and the 2:24 quotation is Scripture's voice; no WEB quotation mark or paragraph is used as evidence (C3). The SBLGNT conditional versus RP interjection at 2:17 and the resulting protasis extent are stated as rival readings.
  [4]
    step: 4 citations and catenae
    result: The 2:24 citation stays in the row of the address it concludes; 2:24 is not in a C4 catena. Source wording outside Romans stated UNAVAILABLE.
  [5]
    step: 5 parents, typing, granularity, confidence
    result: Inside P05 (2:17-2:29); no parent seam straddled. diatribe_exchange is on the §6 list; the address with accusing questions and a scriptural verdict fits the 'apostrophe with its answer' gloss. 8 verses, within §6's two to eight. medium_low on a B front seam: C10 not engaged.
  [6]
    step: 6 disputed passages and reception
    result: No zone verse (14:24-26, 16:25) in the span; no divided reading of the §8 rule 7 list falls in 2:17-2:24.
  [7]
    step: 7 quotations, tiers, unquoted runs
    result: All Greek strings found in the cited verses (check.py). The onset far-side warrant quotes 2:16 through the two names in RP order, and 2:16 is a difference verse whose SBLGNT reading reverses them, undisclosed in this row (finding L1-W2-001). Attribution line present; part validator warns that it carries no tier word (all 8 rows). ngram7 GREEN.

## Reviewer 1, notes on the steps for W2-002
row_id: W2-002
- checks:
  [1]
    step: 1 seam from both sides
    result: Front 2:24/2:25: citation end on the near side, new subject circumcision on the far side, gar link to 2:23 stated against it. Back 2:29/3:1 (parent seam P06, grade A): antithetic close on praise at 2:29 near side; DIATRIBE_QUESTION at 3:1 far side (ti_oun_any lists Rom.3.1).
  [2]
    step: 2 devices
    result: No family formula lists 2:25-2:29 (check.py). The 3:1 DIATRIBE_QUESTION is weighed as far-side evidence only. No unweighed device.
  [3]
    step: 3 voice extent
    result: Second-person singular pronouns at 2:25 and 2:27 (check.py), third-person definition at 2:28-29; the row weighs and rejects a seam at 2:27/2:28 on the gar of 2:28. No WEB marks used.
  [4]
    step: 4 citations and catenae
    result: No citation formula in 2:25-2:29 (inventory); no catena.
  [5]
    step: 5 parents, typing, granularity, confidence
    result: Inside P05; ends on the P05/P06 parent seam. argument is on the §6 list. 5 verses. medium; both seams B or A, C10 not engaged.
  [6]
    step: 6 disputed passages and reception
    result: No zone verse; no listed divided reading in 2:25-2:29.
  [7]
    step: 7 quotations, tiers, unquoted runs
    result: Greek strings verified. The 2:27 punctuation claim checked: RP ends with a question mark, SBLGNT with a full stop (check.py), as the row says. Sign verse 2:26 listed as a bare location; 2:26 difference disclosed. Mark claims (no pilcrow at 2:25 or 3:1; WEB start at 3:1 not 2:25) match pmarks_Rom.json.

## Reviewer 1, notes on the steps for W2-003
row_id: W2-003
- checks:
  [1]
    step: 1 seam from both sides
    result: Front 2:29/3:1: the near side is the antithesis at 2:29, but the 'addressee change' the row names as its C1 closure falls at 2:27/2:28, inside the row before, not at this seam (check.py pronoun sweep; finding L1-W2-002). Back 3:4/3:5: me genoito and citation at 3:4 on the near side, DIATRIBE_QUESTION (ti_eroumen_bare lists Rom.3.5) on the far side; the dikai- word link across the seam is weighed as the live rival.
  [2]
    step: 2 devices
    result: ti_oun_any at 3:1, ti_gar at 3:3 (a diatribe_question formula key in the inventory, listed by the strategy's sweep as a question form outside the family), me_genoito and kathos_gegraptai at 3:4: all present in rom_device_inventory.json.
  [3]
    step: 3 voice extent
    result: Objector's questions at 3:1 and 3:3 and Paul's answers at 3:2 and 3:4 are stated as one reading and nothing further decided; consistent with §8 rule 4.
  [4]
    step: 4 citations and catenae
    result: The 3:4 citation stays in the row of the me genoito answer it supports; it is not a C4 catena. Its end is tiered EXTRACTED though the inventory records no extent (finding L1-W2-004).
  [5]
    step: 5 parents, typing, granularity, confidence
    result: Inside P06 (3:1-3:8). diatribe_exchange is on the §6 list. 4 verses; the §6 over-split risk for 3:1-8 is respected: two questions with their answers, not one row per question. medium, front seam A: C10 not engaged.
  [6]
    step: 6 disputed passages and reception
    result: No zone verse; no listed divided reading in 3:1-3:4.
  [7]
    step: 7 quotations, tiers, unquoted runs
    result: Greek strings verified, including the 3:3 punctuation contrast (RP and SBLGNT text checked in check.py). Sign verses 3:2 and 3:4 listed; difference 3:4 disclosed. The rp:Rom.3.1 onset ref tags its addressee-change clause EXTRACTED (finding L1-W2-003).

## Reviewer 1, notes on the steps for W2-004
row_id: W2-004
- checks:
  [1]
    step: 1 seam from both sides
    result: Front 3:4/3:5: C1 (3:5 is on cal_no_onset) is met by the me genoito at 3:4 and the citation end. Back 3:8/3:9 (parent seam P07, grade C): verdict clause at 3:8 on the near side; bare question at 3:9 (ti_oun_bare lists Rom.3.9) and summary charge on the far side; rival single parent recorded.
  [2]
    step: 2 devices
    result: ti_eroumen_bare at 3:5 and me_genoito at 3:6 are present in the inventory; no family formula lists 3:7 or 3:8 (check.py), as the row claims.
  [3]
    step: 3 voice extent
    result: First person of 3:5 and 3:7 stated with both extents (objector's or Paul's taking up the objector's terms), as §8 rule 4 names this contested extent; nothing decided. RP dashes at 3:5 and 3:8 and none in SBLGNT confirmed on the bytes (check.py).
  [4]
    step: 4 citations and catenae
    result: No citation inside 3:5-3:8; the near-side citation end at 3:4 is tiered EXTRACTED for its extent (finding L1-W2-005).
  [5]
    step: 5 parents, typing, granularity, confidence
    result: Inside P06; ends on the P06/P07 parent seam. diatribe_exchange is on the §6 list. 4 verses. medium_low on a C seam: within the C10 cap.
  [6]
    step: 6 disputed passages and reception
    result: No zone verse; no listed divided reading in 3:5-3:8.
  [7]
    step: 7 quotations, tiers, unquoted runs
    result: Greek strings verified; sign verse 3:7 listed; the 3:7 connective difference disclosed with the reason-or-step reading tied to it (C5 met). Pilcrow at 3:9 and WEB starts at 3:5 and 3:9 match pmarks.

## Reviewer 1, notes on the steps for W2-005
row_id: W2-005
- checks:
  [1]
    step: 1 seam from both sides
    result: Front 3:8/3:9 (C seam): the C1 closure named is the me genoito at 3:6, two verses inside the row before, whose objection 3:7-8 take up again; the closure nearest the seam is the 3:8 verdict clause, not a listed C1 kind, and the row does not say so (finding L1-W2-006). Back 3:18/3:19: catena end at 3:18; first-person plural verb with de and ho_nomos_legei at 3:19 on the far side.
  [2]
    step: 2 devices
    result: ti_oun_bare at 3:9, kathos_gegraptai at 3:10, ho_nomos_legei at 3:19 all present in the inventory; ho_nomos_legei is filed under formula family 'citation' but is not a member of the CITATION sweep family, and §2's CITATION list has no 3:19 (finding L1-W2-007).
  [3]
    step: 3 voice extent
    result: Catena 3:10-3:18 ends where the argument's voice resumes at 3:19; the rival (3:19-20 as the catena's frame) is stated in W2-005 and W2-006. No WEB quotation mark used.
  [4]
    step: 4 citations and catenae
    result: Catena 3:10-3:18 (a C4 catena) is held whole with its formula verse 3:10 and with 3:9, whose infinitive clause runs into the formula; no seam strictly inside it. C4 met.
  [5]
    step: 5 parents, typing, granularity, confidence
    result: Inside P07 (3:9-3:20). scripture_catena is on the §6 list. 10 verses, above §6's two to eight; the part validator warns and the row justifies it (one sentence 3:9-10, catena never split). medium_low on a C front seam: within C10.
  [6]
    step: 6 disputed passages and reception
    result: No zone verse; no listed divided reading in 3:9-3:18.
  [7]
    step: 7 quotations, tiers, unquoted runs
    result: Greek strings verified (including the RP and SBLGNT 3:9 openings and the 3:12 spelling difference). Sign verses 3:11 and 3:12 listed; difference 3:12 disclosed. Pilcrows at 3:9 and 3:19 match pmarks.

## Reviewer 1, notes on the steps for W2-006
row_id: W2-006
- checks:
  [1]
    step: 1 seam from both sides
    result: Front 3:18/3:19: catena end on the near side; voice, person and connective change at 3:19 on the far side; the backward reference of 3:19 to the law's speech stated against the seam. Back 3:20/3:21 (parent seam P08, grade A): conclusion at 3:20; nyni_de lists Rom.3.21.
  [2]
    step: 2 devices
    result: ho_nomos_legei at 3:19 and nyni_de at 3:21 present in the inventory; no other family formula in 3:19-3:20.
  [3]
    step: 3 voice extent
    result: The catena's far edge is stated with both extents (closing at 3:18, or 3:19-20 as its frame), as §8 rule 4 asks for the end of a catena.
  [4]
    step: 4 citations and catenae
    result: 3:19-20 hold no citation formula of the CITATION family; the row does not split the catena (it begins after 3:18).
  [5]
    step: 5 parents, typing, granularity, confidence
    result: Inside P07; ends on the P07/P08 seam. argument is on the §6 list. 2 verses, within §6. medium_low, matching the target's expectation at the catena's far row seam.
  [6]
    step: 6 disputed passages and reception
    result: No zone verse; no listed divided reading in 3:19-3:20.
  [7]
    step: 7 quotations, tiers, unquoted runs
    result: Greek strings verified. 'No difference verse and no sign site' in 3:19-3:20 confirmed against pmarks_Rom.json. Pilcrow at 3:19 and none at 3:21 confirmed.

## Reviewer 1, notes on the steps for W2-007
row_id: W2-007
- checks:
  [1]
    step: 1 seam from both sides
    result: Front 3:20/3:21 (A seam): nyni_de at 3:21 on the far side; the near-side closure is a concluding statement, not a listed C1 kind (3:21 is on cal_no_onset), and the row says so and carries it for review. Back 3:26/3:27: purpose clause completes the period at 3:26; the 3:27 question form (strategy §2 sweep list) on the far side.
  [2]
    step: 2 devices
    result: nyni_de at 3:21 present; no family formula lists 3:22-3:26 (inventory); the 3:27 question form is from the strategy's sweep list, outside the families, as the row says.
  [3]
    step: 3 voice extent
    result: One voice through 3:21-3:26; no contested extent arises.
  [4]
    step: 4 citations and catenae
    result: No citation formula in 3:21-3:26.
  [5]
    step: 5 parents, typing, granularity, confidence
    result: Inside P08 (3:21-3:31). argument is on the §6 list. 6 verses. medium, matching the target's expectation at 3:26/3:27. §6 names 3:24-26 a confessional formula to be recorded inside its row; this row does not record it (finding L1-W2-008).
  [6]
    step: 6 disputed passages and reception
    result: pistis Christou at 3:22 and 3:26 and the 3:25 readings are reported without adjudication and move no seam; but a third 3:25 reading beyond the strategy's named pair is added and every reading is tiered REPORTED to unnamed 'traditions' with no staged reception source (finding L1-W2-010).
  [7]
    step: 7 quotations, tiers, unquoted runs
    result: Greek strings verified; WEB quotation at 3:22 found verbatim in Rom_web_clean.txt; the WEB attribution line is present. Sign verses 3:22, 3:25, 3:26 listed and all three differences disclosed; WEB footnote at 3:25 matches pmarks. The WEB rendering is tiered EXTRACTED as 'one side of that division' (finding L1-W2-009).

## Reviewer 1, notes on the steps for W2-008
row_id: W2-008
- checks:
  [1]
    step: 1 seam from both sides
    result: Front 3:26/3:27: period complete at 3:26; question form at 3:27 answered at once. Back 3:31/4:1 (parent seam P09, grade A): question and me genoito within 3:31 on the near side; ti_oun_eroumen at 4:1 on the far side; agrees with the carried W3-001 row; the 3:30/3:31 rival is recorded.
  [2]
    step: 2 devices
    result: me_genoito lists Rom.3.31 and ti_oun_eroumen lists Rom.4.1 in the inventory; 3:27 and 3:31 are on the strategy's sweep question list; no other family formula in 3:27-3:30 (check.py).
  [3]
    step: 3 voice extent
    result: The questions of 3:27, 3:29 and 3:31 and their answers are not assigned to an objector beyond what the text shows; no WEB mark used as evidence.
  [4]
    step: 4 citations and catenae
    result: No citation formula in 3:27-3:31.
  [5]
    step: 5 parents, typing, granularity, confidence
    result: Inside P08; ends on the P08/P09 seam. diatribe_exchange is on the §6 list. 5 verses. medium_low, matching the target's expectation at 3:30/3:31. The row ends on 3:31, a sweep-list question verse that holds its own me genoito: the C2 predicate as worded flags it, the part validator reports C2-PLAN-CONFLICT (not RED) and the row discloses it.
  [6]
    step: 6 disputed passages and reception
    result: 3:28 reception reported without adjudication; 'alone' absent from both witnesses at 3:28 on the skeleton (check.py: 0 hits). The readings are tiered REPORTED to unnamed traditions with no staged source (finding L1-W2-013).
  [7]
    step: 7 quotations, tiers, unquoted runs
    result: Greek strings verified; WEB quotation at 3:31 found verbatim. Sign and difference verses 3:28-3:31 listed and disclosed; the 3:28 connective difference is disclosed where the inference link is argued (C5 met). Two over-tiered claims: the me genoito 'closes the exchange' (finding L1-W2-011) and 4:1 'names a new subject' (finding L1-W2-012), both tagged EXTRACTED.

## Reviewer 1, target_answers
  [1]
    target: 1:18-32 (1:26-27); 2:1-3:20 (3:9; 3:10-18 catena)
    - rows:
      - W2-001
      - W2-002
      - W2-003
      - W2-004
      - W2-005
      - W2-006
    follows_disposition: True
    - evidence:
      - Part W2 holds P05, P06 and P07 of this target; 1:18-32 and P04 lie in W1 and are not reviewed here.
      - 3:9 opens P07 on the summary charge in W2-005 (ti_oun_bare lists Rom.3.9 in rom_device_inventory.json); the bare question's dependence on edition punctuation is stated in W2-004 and W2-005, and the rival single parent from 3:1 to 3:20 is recorded in both.
      - The 3:10-18 catena opens on kathos_gegraptai at 3:10 and ends at 3:18; it is held whole in W2-005 with 3:9, never split (no row seam inside 3:10-3:18, check_tiling GREEN over 2:17-3:31); 3:19 returns to the argument's voice and opens W2-006.
      - Expected medium_low at 3:8/3:9: W2-004 and W2-005 are both medium_low. Expected medium_low at the catena's far row seam 3:18/3:19: W2-005 and W2-006 are both medium_low.
      - Caveat: W2-005's C1 closure at 3:9 is named as the me genoito at 3:6, not the verdict clause nearest the seam (finding L1-W2-006); the disposition itself is followed.
  [2]
    target: 3:21-31 (3:22, 26 pistis Christou; 3:25; 3:28)
    - rows:
      - W2-007
      - W2-008
    follows_disposition: True
    - evidence:
      - One parent P08 3:21-3:31, split at 3:26/3:27 into W2-007 and W2-008; nyni_de at 3:21 (inventory).
      - 3:22 and 3:26: the genitive's reading is reported without adjudication and no morphology layer is claimed (UNAVAILABLE in W2-007); both are disclosed as difference verses and sign sites, matching pmarks_Rom.json; no seam is moved.
      - 3:25 is row-internal in W2-007, its readings unadjudicated; W2-007 adds a third reading beyond the disposition's propitiation and expiation pair, and the attribution names no tradition (finding L1-W2-010).
      - 3:28: the connective difference is disclosed in W2-008; neither witness prints a word for 'alone' at 3:28 (check.py skeleton sweep: 0 hits in RP and SBLGNT), and the reception item stays metadata.
      - 3:27 opens W2-008 on the sweep's question form; 3:31 is recorded as the rival seam toward chapter 4 (W2-008 strongest_rejected_alternative and WARRANT-rival ref).
      - Expected medium at 3:26/3:27: W2-007 is medium; expected medium_low at 3:30/3:31: W2-008 is medium_low.
