# Everything reviewer 1 wrote on this part. It was written on an earlier wording; judge it against the wording above (1 of 2)

## Reviewer 1, finding L1-W4-001
id: L1-W4-001
row_id: W4-001
field: boundary_rationale
kind: DEFECT
tier: row
- evidence:
  - book_strategy_Rom.md §10 C1: a row opening on a cal_no_onset verse must name 'a closure of the row before it'; the me genoito at 6:15 answers 6:15's own question, Rom_rp.txt Rom.6.15 "Τί οὖν;" ... Rom_rp.txt Rom.6.15 "Μὴ γένοιτο."
  - rom_device_inventory.json formulae me_genoito verses_rp in range: 6:15, 7:7, 7:13 (s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json); none at 6:14
  - the sister row W4-003 states for the same situation at 6:23/7:1 that 'the C1 closure condition is not met by a listed kind' (W4_rows.jsonl W4-003 boundary_rationale)
- exact_correction:
  field: boundary_rationale
  old: so the C1 closure condition is met only by the me genoito inside 6:15 itself, and the row opens at 6:15 because
  new: so the C1 closure condition is not met by a listed kind: the me genoito inside 6:15 answers 6:15's own question and closes nothing before it (INFERRED); the row opens at 6:15 because

## Reviewer 1, finding L1-W4-002
id: L1-W4-002
row_id: W4-001
field: boundary_rationale
kind: CONCERN
tier: tier
- evidence:
  - rom_device_inventory.json formulae: no family list records an addressee change; the inventory carries formula keys, so a negative about an addressee change at 6:14 cannot be read from those lists (s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json: formula keys hitting 6:14-8:18 are ti_oun_eroumen, ti_oun_any, ti_oun_bare, e_agnoeite, ouk_oidate_any, me_genoito, thanksgiving_eucharisto, charis_to_theo, ho_nomos_legei, ara_oun, nyni_de, adelphoi_any, adelphoi_mou)
  - book_strategy_Rom.md §8 rule 8: a negative claim is EXTRACTED when read from an inventory list; an addressee change is a reading of the text (INFERRED)
- exact_correction:
  field: boundary_rationale
  old: benediction or addressee change stands at 6:14 (EXTRACTED) (from the family verse lists of rom_device_inventory.json)
  new: benediction stands at 6:14 (EXTRACTED) (from the family verse lists of rom_device_inventory.json), and no addressee change stands there (INFERRED)

## Reviewer 1, finding L1-W4-003
id: L1-W4-003
row_id: W4-003
field: boundary_rationale
kind: CONCERN
tier: tier
- evidence:
  - rom_device_inventory.json formulae: no family list records an addressee change; the inventory carries formula keys, so a negative about an addressee change at 6:23 cannot be read from those lists (s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json: formula keys hitting 6:14-8:18 are ti_oun_eroumen, ti_oun_any, ti_oun_bare, e_agnoeite, ouk_oidate_any, me_genoito, thanksgiving_eucharisto, charis_to_theo, ho_nomos_legei, ara_oun, nyni_de, adelphoi_any, adelphoi_mou)
  - book_strategy_Rom.md §8 rule 8: a negative claim is EXTRACTED when read from an inventory list; an addressee change is a reading of the text (INFERRED)
- exact_correction:
  field: boundary_rationale
  old: benediction or addressee change stands at 6:23 (EXTRACTED) (from the family verse lists of rom_device_inventory.json)
  new: benediction stands at 6:23 (EXTRACTED) (from the family verse lists of rom_device_inventory.json), and no addressee change stands there (INFERRED)

## Reviewer 1, finding L1-W4-004
id: L1-W4-004
row_id: W4-004
field: boundary_rationale
kind: CONCERN
tier: byte
- evidence:
  - the phrase stands at Rom_rp.txt Rom.7.8 "διὰ τῆς ἐντολῆς", Rom_rp.txt Rom.7.11 "διὰ τῆς ἐντολῆς" and also at Rom.7.13 (s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json: 'dia tes entoles' at 7:8, 7:11, 7:13)
  - the claim names 7:8 and 7:11 but cites rp:Rom.7.13, a verse outside the span Rom.7.7-Rom.7.12; the suite's refs_mirror classes it a far-side citation
- exact_correction:
  field: boundary_rationale
  old: (rp:Rom.7.13) at 7:8 and 7:11
  new: (rp:Rom.7.8) at 7:8 and 7:11

## Reviewer 1, finding L1-W4-005
id: L1-W4-005
row_id: W4-004
field: boundary_rationale
kind: CONCERN
tier: tier
- evidence:
  - rom_device_inventory.json formulae: no family list records an addressee change; the inventory carries formula keys, so a negative about an addressee change at 7:6 cannot be read from those lists (s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json: formula keys hitting 6:14-8:18 are ti_oun_eroumen, ti_oun_any, ti_oun_bare, e_agnoeite, ouk_oidate_any, me_genoito, thanksgiving_eucharisto, charis_to_theo, ho_nomos_legei, ara_oun, nyni_de, adelphoi_any, adelphoi_mou)
  - book_strategy_Rom.md §8 rule 8: a negative claim is EXTRACTED when read from an inventory list; an addressee change is a reading of the text (INFERRED)
- exact_correction:
  field: boundary_rationale
  old: benediction or addressee change stands at 7:6 (EXTRACTED) (from the family verse lists of rom_device_inventory.json)
  new: benediction stands at 7:6 (EXTRACTED) (from the family verse lists of rom_device_inventory.json), and no addressee change stands there (INFERRED)

## Reviewer 1, finding L1-W4-006
id: L1-W4-006
row_id: W4-004
field: device_notes
kind: DEFECT
tier: row
- evidence:
  - book_strategy_Rom.md §8 rule 7 lists 'the I of 7:7-25' and requires each divided reading to be attributed to its tradition; the §7 target disposition: 'attributes its referent to the traditions that read it'
  - W4_rows.jsonl W4-004 device_notes lists five readings by label and says they are 'each attributed to the traditions that hold it', but names no tradition, interpreter or source for any of them
  - book_strategy_Rom.md §11: no apparatus, version or reception source is staged, so an attribution cannot be grounded in the pinned bytes
- exact_correction:
  field: device_notes
  old: each attributed to the traditions that hold it and none adopted here (REPORTED)
  new: none adopted here (REPORTED); the traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE)

## Reviewer 1, finding L1-W4-007
id: L1-W4-007
row_id: W4-005
field: device_notes
kind: DEFECT
tier: row
- evidence:
  - book_strategy_Rom.md §8 rule 7 lists 'the I of 7:7-25' and requires each divided reading to be attributed to its tradition; the §7 target disposition: 'attributes its referent to the traditions that read it'
  - W4_rows.jsonl W4-005 device_notes lists five readings by label and says they are 'each attributed to the traditions that hold it', but names no tradition, interpreter or source for any of them
  - book_strategy_Rom.md §11: no apparatus, version or reception source is staged, so an attribution cannot be grounded in the pinned bytes
- exact_correction:
  field: device_notes
  old: each attributed to the traditions that hold it and none adopted here (REPORTED)
  new: none adopted here (REPORTED); the traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE)

## Reviewer 1, finding L1-W4-008
id: L1-W4-008
row_id: W4-005
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - Rom_rp.txt Rom.7.18 "τὸ καλὸν οὐχ εὑρίσκω" against Rom_sbl.txt Rom.7.18 "τὸ καλὸν ⸀οὔ·"; s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json: verb stem at RP 7:10, 7:18, 7:21 and SBLGNT 7:10, 7:21 only
  - pmarks_Rom.json rp_sbl_differences and sbl_variant_sites both carry 7:18; §10 C5: a warrant resting on wording at a difference verse names the SBLGNT reading there; the row's device_notes disclose the 7:18 reading but the rationale's 'against the close' link is not marked as RP-only
- exact_correction:
  field: boundary_rationale
  old: and its verb repeats the verb of 7:18 (MEASURED) (the stem at 7:18 and 7:21).
  new: and its verb repeats the verb of 7:18 (MEASURED) (the stem at 7:18 and 7:21), a link that RP alone carries, since SBLGNT ends 7:18 without that verb (EXTRACTED) (difference verse 7:18, disclosed below).

## Reviewer 1, finding L1-W4-009
id: L1-W4-009
row_id: W4-005
field: boundary_evidence_refs
kind: CONCERN
tier: tier
- evidence:
  - W4_rows.jsonl W4-005 boundary_rationale tags the same fact 'MEASURED (as a repeat, (INFERRED) as a refrain)'; the refs entry tags the refrain reading EXTRACTED
  - rom_device_inventory.json formulae nyni_de verses_rp include 7:17 (EXTRACTED); no inventory key records a refrain at 7:17 or 7:20 (s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json)
- exact_correction:
  field: boundary_evidence_refs
  - old:
    - rp:Rom.7.13 [WARRANT-onset:near] question with ME_GENOITO answer Μὴ γένοιτο (EXTRACTED)
    - rp:Rom.7.12 [WARRANT-onset:far] consecutive conclusion Ὥστε ὁ μὲν νόμος ἅγιος (INFERRED)
    - sbl:Rom.7.13 [DISCLOSURE-note] SBLGNT verb ⸀ἐγένετο (EXTRACTED)
    - sbl:Rom.7.14 [DISCLOSURE-note] SBLGNT adjective ⸀σάρκινός (EXTRACTED)
    - rp:Rom.7.17 [WARRANT-close:interior] NYNI_DE formula with the repeated clause, a refrain inside the row (EXTRACTED)
    - rp:Rom.7.20 [WARRANT-close:near] the repeated clause οὐκέτι ἐγὼ κατεργάζομαι (MEASURED)
    - rp:Rom.7.21 [WARRANT-close:far] summary Εὑρίσκω ἄρα τὸν νόμον naming the law it finds (INFERRED)
    - rp:Rom.7.14 [WARRANT-rival:near] 7.13/7.14 the present-tense turn; rejected, 7:14 grounds the 7:13 answer (INFERRED)
    - rp:Rom.7.18 [WARRANT-rival:near] 7.17/7.18 the refrain's first occurrence; rejected, 7:18 grounds 7:17 (INFERRED)
  - new:
    - rp:Rom.7.13 [WARRANT-onset:near] question with ME_GENOITO answer Μὴ γένοιτο (EXTRACTED)
    - rp:Rom.7.12 [WARRANT-onset:far] consecutive conclusion Ὥστε ὁ μὲν νόμος ἅγιος (INFERRED)
    - sbl:Rom.7.13 [DISCLOSURE-note] SBLGNT verb ⸀ἐγένετο (EXTRACTED)
    - sbl:Rom.7.14 [DISCLOSURE-note] SBLGNT adjective ⸀σάρκινός (EXTRACTED)
    - rp:Rom.7.17 [WARRANT-close:interior] NYNI_DE formula (EXTRACTED) with the repeated clause, a refrain inside the row (INFERRED)
    - rp:Rom.7.20 [WARRANT-close:near] the repeated clause οὐκέτι ἐγὼ κατεργάζομαι (MEASURED)
    - rp:Rom.7.21 [WARRANT-close:far] summary Εὑρίσκω ἄρα τὸν νόμον naming the law it finds (INFERRED)
    - rp:Rom.7.14 [WARRANT-rival:near] 7.13/7.14 the present-tense turn; rejected, 7:14 grounds the 7:13 answer (INFERRED)
    - rp:Rom.7.18 [WARRANT-rival:near] 7.17/7.18 the refrain's first occurrence; rejected, 7:18 grounds 7:17 (INFERRED)

## Reviewer 1, finding L1-W4-010
id: L1-W4-010
row_id: W4-006
field: device_notes
kind: DEFECT
tier: row
- evidence:
  - book_strategy_Rom.md §8 rule 7 lists 'the I of 7:7-25' and requires each divided reading to be attributed to its tradition; the §7 target disposition: 'attributes its referent to the traditions that read it'
  - W4_rows.jsonl W4-006 device_notes lists five readings by label and says they are 'each attributed to the traditions that hold it', but names no tradition, interpreter or source for any of them
  - book_strategy_Rom.md §11: no apparatus, version or reception source is staged, so an attribution cannot be grounded in the pinned bytes
- exact_correction:
  field: device_notes
  old: each attributed to the traditions that hold it and none adopted here (REPORTED)
  new: none adopted here (REPORTED); the traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE)

## Reviewer 1, finding L1-W4-011
id: L1-W4-011
row_id: W4-006
field: boundary_rationale
kind: CONCERN
tier: tier
- evidence:
  - book_strategy_Rom.md §10 C8: every required prose field carries a tier word after each claim; the clause 'but the question stays with its answer all the same (strategy §6)' in W4-006 boundary_rationale carries none (its preceding tier word closes the C2 negative)
- exact_correction:
  field: boundary_rationale
  old: all the same (strategy §6).
  new: all the same (strategy §6) (INFERRED).

## Reviewer 1, finding L1-W4-012
id: L1-W4-012
row_id: W4-008
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - Rom_rp.txt Rom.8.13 "εἰ γὰρ κατὰ σάρκα ζῆτε, μέλλετε ἀποθνῄσκειν" and Rom_rp.txt Rom.8.15 "Οὐ γὰρ ἐλάβετε"; s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json: second person plural endings at 8:13 (three forms) and 8:15 (two), none at 8:14 or 8:16-8:17; the grammatical label is INFERRED
  - the row measures the turn to the addressees by pronouns only ('second-person plural pronouns stand in P16 at 8:9, 8:10, 8:11 only'), so the address that runs on in the verbs across its own close at 8:13/8:14 goes unweighed
- exact_correction:
  field: boundary_rationale
  old: Against the close: 8:14's causal particle grounds the promise of 8:13 (INFERRED).
  new: Against the close: 8:14's causal particle grounds the promise of 8:13 (INFERRED), and the second person plural verbs of 8:13 resume at 8:15, so the address to the readers runs across 8:13/8:14 (INFERRED) (from the RP verb endings; no morphology layer is staged).

## Reviewer 1, finding L1-W4-013
id: L1-W4-013
row_id: W4-008
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - Rom_rp.txt Rom.8.3 "τὸν ἑαυτοῦ υἱὸν"; s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json: son stem at RP 8:3, 8:14, 8:15 in 8:1-8:18
  - the measurement window 8:4-8:13 starts one verse after the parent's only earlier son-stem verse, 8:3, without saying so
- exact_correction:
  field: boundary_rationale
  old: and nowhere in 8:4-8:13 (MEASURED)
  new: and nowhere in 8:4-8:13, though the son stem also stands at 8:3, of God's own Son, inside P16 (MEASURED)

## Reviewer 1, finding L1-W4-014
id: L1-W4-014
row_id: W4-008
field: boundary_rationale
kind: CONCERN
tier: tier
- evidence:
  - rom_device_inventory.json formulae: no family list records an addressee change; the inventory carries formula keys, so a negative about an addressee change at 8:11 cannot be read from those lists (s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json: formula keys hitting 6:14-8:18 are ti_oun_eroumen, ti_oun_any, ti_oun_bare, e_agnoeite, ouk_oidate_any, me_genoito, thanksgiving_eucharisto, charis_to_theo, ho_nomos_legei, ara_oun, nyni_de, adelphoi_any, adelphoi_mou)
  - book_strategy_Rom.md §8 rule 8: a negative claim is EXTRACTED when read from an inventory list; an addressee change is a reading of the text (INFERRED)
- exact_correction:
  field: boundary_rationale
  old: benediction or addressee change stands at 8:11 (EXTRACTED) (from the family verse lists of rom_device_inventory.json)
  new: benediction stands at 8:11 (EXTRACTED) (from the family verse lists of rom_device_inventory.json), and no addressee change stands there (INFERRED)

## Reviewer 1, finding L1-W4-015
id: L1-W4-015
row_id: W4-008
field: boundary_evidence_refs
kind: CONCERN
tier: tier
- evidence:
  - W4_rows.jsonl W4-008 boundary_rationale tags the stem distribution MEASURED and its reading as a change of subject INFERRED; the refs entry tags 'opens the sonship field' MEASURED
- exact_correction:
  field: boundary_evidence_refs
  - old:
    - rp:Rom.8.9 [WARRANT-onset:near] emphatic second-person plural Ὑμεῖς δὲ (INFERRED)
    - rp:Rom.8.8 [WARRANT-onset:far] close of the third-person antithesis (INFERRED)
    - rp:Rom.8.12 [WARRANT-close:interior] INFERENTIAL formula ara_oun with VOCATIVE, Ἄρα οὖν, ἀδελφοί, a conclusion inside the row (EXTRACTED)
    - rp:Rom.8.13 [WARRANT-close:near] the paired conditions end on life (INFERRED)
    - rp:Rom.8.14 [WARRANT-close:far] Ὅσοι γὰρ πνεύματι θεοῦ ἄγονται opens the sonship field (MEASURED)
    - rp:Rom.8.12 [WARRANT-rival:near] 8.11/8.12 the strategy's recorded rival seam, with an RP pilcrow (EXTRACTED); rejected, no listed closure at 8:11 (INFERRED)
  - new:
    - rp:Rom.8.9 [WARRANT-onset:near] emphatic second-person plural Ὑμεῖς δὲ (INFERRED)
    - rp:Rom.8.8 [WARRANT-onset:far] close of the third-person antithesis (INFERRED)
    - rp:Rom.8.12 [WARRANT-close:interior] INFERENTIAL formula ara_oun with VOCATIVE, Ἄρα οὖν, ἀδελφοί, a conclusion inside the row (EXTRACTED)
    - rp:Rom.8.13 [WARRANT-close:near] the paired conditions end on life (INFERRED)
    - rp:Rom.8.14 [WARRANT-close:far] Ὅσοι γὰρ πνεύματι θεοῦ ἄγονται opens the sonship field (INFERRED), on the son, child and heir stems of 8:14-8:17 (MEASURED)
    - rp:Rom.8.12 [WARRANT-rival:near] 8.11/8.12 the strategy's recorded rival seam, with an RP pilcrow (EXTRACTED); rejected, no listed closure at 8:11 (INFERRED)

## Reviewer 1, finding L1-W4-016
id: L1-W4-016
row_id: W4-009
field: boundary_rationale
kind: CONCERN
tier: row
- evidence:
  - Rom_rp.txt Rom.8.3 "τὸν ἑαυτοῦ υἱὸν"; s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json: son stem at RP 8:3, 8:14, 8:15 in 8:1-8:18
  - the measurement window 8:4-8:13 starts one verse after the parent's only earlier son-stem verse, 8:3, without saying so
- exact_correction:
  field: boundary_rationale
  old: and nowhere in 8:4-8:13 (MEASURED)
  new: and nowhere in 8:4-8:13, though the son stem also stands at 8:3, of God's own Son, inside P16 (MEASURED)

## Reviewer 1, finding L1-W4-017
id: L1-W4-017
row_id: W4-009
field: boundary_rationale
kind: CONCERN
tier: tier
- evidence:
  - Rom_rp.txt Rom.8.17 "συνδοξασθῶμεν" / Rom_rp.txt Rom.8.18 "δόξαν": shared skeleton stem; Rom_rp.txt Rom.8.17 "συμπάσχομεν" / Rom_rp.txt Rom.8.18 "παθήματα": no shared skeleton string (s04_checks.py on Rom_rp.txt/Rom_sbl.txt/rom_device_inventory.json/pmarks_Rom.json: 'pasch' only at 8:17, 'path' only at 8:18)
- exact_correction:
  field: boundary_rationale
  old: the suffering and glory stems of 8:18 take up the two compound verbs of 8:17 (MEASURED) (at 8:17 and 8:18)
  new: the glory stem of 8:18 takes up the second compound verb of 8:17 (MEASURED) (at 8:17 and 8:18), and its sufferings noun takes up the first through a shared root that is not one stem string (INFERRED)

## Reviewer 1, finding L1-W4-018
id: L1-W4-018
row_id: W4-009
field: boundary_evidence_refs
kind: CONCERN
tier: tier
- evidence:
  - W4_rows.jsonl W4-009 boundary_rationale tags the onset reading 'opens the sonship field (INFERRED)' and the stem distribution MEASURED; the refs entry tags the reading MEASURED
- exact_correction:
  field: boundary_evidence_refs
  - old:
    - rp:Rom.8.14 [WARRANT-onset:near] Ὅσοι γὰρ πνεύματι θεοῦ ἄγονται opens the sonship field (MEASURED)
    - rp:Rom.8.13 [WARRANT-onset:far] the paired conditions end on life (INFERRED)
    - rp:Rom.8.17 [WARRANT-close:near] the compound pair εἴπερ συμπάσχομεν, ἵνα καὶ συνδοξασθῶμεν (INFERRED)
    - rp:Rom.8.18 [WARRANT-close:far] first-person judgment Λογίζομαι γὰρ with a causal particle; parent seam graded C (EXTRACTED)
    - rp:Rom.8.17 [WARRANT-rival:near] 8.16/8.17 the strategy's recorded rival seam (EXTRACTED); rejected, 8:17's condition hangs on 8:16 (INFERRED)
    - rp:Rom.8.9-Rom.8.13 [WARRANT-rival:merge] 8.13/8.14 one row 8:9-8:17; rejected for the sonship field at 8:14 (INFERRED)
  - new:
    - rp:Rom.8.14 [WARRANT-onset:near] Ὅσοι γὰρ πνεύματι θεοῦ ἄγονται opens the sonship field (INFERRED), on the son, child and heir stems of 8:14-8:17 (MEASURED)
    - rp:Rom.8.13 [WARRANT-onset:far] the paired conditions end on life (INFERRED)
    - rp:Rom.8.17 [WARRANT-close:near] the compound pair εἴπερ συμπάσχομεν, ἵνα καὶ συνδοξασθῶμεν (INFERRED)
    - rp:Rom.8.18 [WARRANT-close:far] first-person judgment Λογίζομαι γὰρ with a causal particle; parent seam graded C (EXTRACTED)
    - rp:Rom.8.17 [WARRANT-rival:near] 8.16/8.17 the strategy's recorded rival seam (EXTRACTED); rejected, 8:17's condition hangs on 8:16 (INFERRED)
    - rp:Rom.8.9-Rom.8.13 [WARRANT-rival:merge] 8.13/8.14 one row 8:9-8:17; rejected for the sonship field at 8:14 (INFERRED)

## Reviewer 1, notes on the steps for W4-001
row_id: W4-001
- checks:
  [1]
    step: 1 seam from both sides
    result: Onset 6:15: ti_oun_bare, ti_oun_any and me_genoito all hit RP and SBLGNT 6:15 (rom_device_inventory.json via s04_checks.py); far side 6:14 ends on the antithesis and no closure family hits 6:14. The onset stands on the A parent seam 6:14/6:15 (strategy §5), and W3-015 reads the same edge from its side; but the row's sentence that the C1 closure is 'met' by the me genoito inside 6:15 misreads C1 (L1-W4-001). Close 6:18/6:19: 6:19 opens asyndetically on a first-person comment and turns to the imperative; the slave stem crossing 6:18/6:19 (RP 6:16-6:20, 6:22, s04_checks.py) is stated against the close. Both sides are given at both edges.
  [2]
    step: 2 devices
    result: ouk_oidate_any (diatribe_question_control) at RP 6:16 and charis_to_theo (epistolary_frame_control) at RP and SBLGNT 6:17 are present as the row says (s04_checks.py); no other formula key hits 6:15-6:19. The 6:17 thanksgiving formula is weighed as a rival onset and rejected on its continuing particle.
  [3]
    step: 3 voice extent
    result: Interlocutor's share set to the 6:15 question, the answer in the writer's voice from the me genoito (§8 rule 4); decided without WEB marks. 6:15 is not among §8 rule 4's contested extents.
  [4]
    step: 4 citations and catenae
    result: No citation formula key hits 6:15-6:19 (s04_checks.py); no C4 catena lies in the span.
  [5]
    step: 5 parents, typing, granularity, confidence
    result: Inside P13 (6:15-6:23); 4 verses; diatribe_exchange fits §6 (question with me genoito answer and counter-question at 6:16). medium_low matches §7's region 6:11-6:15 (book_strategy_Rom.md line 183); not above its evidence.
  [6]
    step: 6 disputed passages and reception
    result: No disputed passage of §8 rule 6 and no divided reading of §8 rule 7 in 6:15-6:18; nothing names 14:24-26 or 16:25.
  [7]
    step: 7 quotations, tiers, unquoted runs
    result: Every Greek run in the row is an exact substring of its cited verse (s04_checks.py, 0 misses over the part's 172 runs); no WEB quotation; the 6:15 difference and sign site are disclosed with both readings (pmarks_Rom.json: 6:15 in both lists). The addressee-change negative at 6:14 is tagged EXTRACTED from family lists that carry no such item (L1-W4-002).

## Reviewer 1, notes on the steps for W4-002
row_id: W4-002
- checks:
  [1]
    step: 1 seam from both sides
    result: Onset 6:19 (asyndetic comment plus imperative) against far side 6:18 (aorist close of the slave image), with the crossing slave stem stated against it. Close 6:23/7:1: near side the verse-final 'our Lord' phrase at 6:23, on §2's measured list; far side e_agnoeite and adelphoi_any hit RP and SBLGNT 7:1 (s04_checks.py); A parent seam. Both sides given.
  [2]
    step: 2 devices
    result: nyni_de hits RP 6:22 (inventory family transition, §2 NYNI_DE); tested first as a conclusion of 6:20-6:21, and the end-word and fruit-word repeats at 6:21 and 6:22 hold in the RP bytes. No other formula key hits 6:19-6:23.
  [3]
    step: 3 voice extent
    result: No interlocutor: the 6:21 question is answered inside 6:21 in the writer's voice; no contested extent.
  [4]
    step: 4 citations and catenae
    result: No citation formula in 6:19-6:23 (s04_checks.py).
  [5]
    step: 5 parents, typing, granularity, confidence
    result: Inside P13; 5 verses; argument (with a hortatory turn at 6:19) is a §6 value. medium rests on an A far seam and an ungraded internal near seam whose merge rival is recorded; not above its evidence.
  [6]
    step: 6 disputed passages and reception
    result: None in 6:19-6:23.
  [7]
    step: 7 quotations, tiers, unquoted runs
    result: Greek runs verified; pmarks disclosure set (6:19-7:1) matches: WEB starts 6:19, 7:1; no RP pilcrow, sign site or difference verse. The claim that 6:19 holds P13's only imperative holds on reading RP 6:15-6:23 (INFERRED). A double space before 'Mark layers' in device_notes changes no fact and is not raised.

## Reviewer 1, notes on the steps for W4-003
row_id: W4-003
- checks:
  [1]
    step: 1 seam from both sides
    result: Onset 7:1: e_agnoeite with adelphoi_any at RP and SBLGNT 7:1; far side 6:23's verse-final phrase; the row says plainly that C1 is not met by a listed kind and rests on the A parent seam. Close 7:6/7:7: nyni_de at 7:6 (§2 names 7:6 the close of a unit); far side ti_oun_eroumen with me_genoito at 7:7; A parent seam. Both sides given.
  [2]
    step: 2 devices
    result: ara_oun at RP 7:3, adelphoi_mou and adelphoi_any at RP 7:4, nyni_de at 7:6 are present as described (s04_checks.py). citation_sweep_constants claim_arm_evidence lists 7:1 and 7:4; the claim arm is carried to MODEL unchanged (§2) and moves no seam here.
  [3]
    step: 3 voice extent
    result: Third-person case at 7:2-7:3, second person plural application at 7:4, first person plural at 7:4b-7:6; no contested extent under §8 rule 4.
  [4]
    step: 4 citations and catenae
    result: No citation formula in 7:1-7:6.
  [5]
    step: 5 parents, typing, granularity, confidence
    result: P14 whole (7:1-7:6), 6 verses; argument. The 7:3/7:4 rival is recorded: §2's closure list (no listed closure at 7:3) supports keeping 7:4 row-internal, while §6's 'change of subject' test (from the third-person case to the readers at 7:4) leans to the rival; the row weighs only the addressee, so its medium, with both outer seams A, is at the top of what its evidence allows. Noted, not raised.
  [6]
    step: 6 disputed passages and reception
    result: The analogy's divided reading is not on §8 rule 7's list; it is reported and moves no seam.
  [7]
    step: 7 quotations, tiers, unquoted runs
    result: Greek runs verified; disclosure set 7:1-7:7 matches pmarks (RP pilcrow 7:7; WEB starts 7:1, 7:7; no sign site or difference). The addressee-change negative at 6:23 is tagged EXTRACTED from family lists that carry no such item (L1-W4-003).

## Reviewer 1, notes on the steps for W4-004
row_id: W4-004
- checks:
  [1]
    step: 1 seam from both sides
    result: Onset 7:7: ti_oun_eroumen, ti_oun_any and me_genoito at RP and SBLGNT 7:7; far side 7:6 nyni de; A parent seam. Close 7:12/7:13: near side the verse-head consecutive at 7:12 (a non-family inferential named in §2's a2 scope note), tested as the conclusion of its own row; far side the 7:13 question with me_genoito (inventory 7:13); the adjective link 7:12/7:13 is stated against the close. Both sides given.
  [2]
    step: 2 devices
    result: ho_nomos_legei (family citation) hits RP and SBLGNT 7:7 and no citation_sweep_constants list carries 7:7, as the row says (s04_checks.py); strategy line 253 reports 7:7 among formula-opened quotations in neither list (REPORTED by check lane C1), as the row says.
  [3]
    step: 3 voice extent
    result: First person singular from 7:7; the 'I' is a §8 rule 4 contested extent and §8 rule 7 divided reading: the row lists rival referents and decides none, but claims an attribution it does not give (L1-W4-006).
  [4]
    step: 4 citations and catenae
    result: The 7:7 quotation stays in the row of the argument it serves (§2 ruling 2), ends with 7:7, and the argument's voice resumes at 7:8 with its particle; no C4 catena.
  [5]
    step: 5 parents, typing, granularity, confidence
    result: Inside P15; 6 verses; diatribe_exchange fits. medium: A near seam; internal far seam with the §7-named rival 7:13/7:14 recorded and weighed; not above its evidence.
  [6]
    step: 6 disputed passages and reception
    result: The 'I' of 7:7-25 is reported neutrally and moves no seam; attribution gap raised as L1-W4-006.
  [7]
    step: 7 quotations, tiers, unquoted runs
    result: Greek runs verified; the verse-division difference at 7:9/7:10 is disclosed (pmarks: 7:9, 7:10 difference verses; no sign site in 7:7-7:12). The phrase cited to rp:Rom.7.13 for a claim about 7:8 and 7:11 is raised as L1-W4-004; the addressee-change negative at 7:6 as L1-W4-005.

## Reviewer 1, notes on the steps for W4-005
row_id: W4-005
- checks:
  [1]
    step: 1 seam from both sides
    result: Onset 7:13: question with me_genoito; 7:13 is not on the 46-verse cal_no_onset list, so C1 does not bind (checked against §2's list); far side 7:12's consecutive conclusion. Close 7:20/7:21: the 7:17 clause recurs byte for byte at 7:20 (s04_checks.py: True); far side 7:21 opens with ara alone (inventory ara_oun hits 7:3, 7:25, 8:12 only). Against the close the row names the ara as a conclusion and the verb link 7:18/7:21, a link RP alone carries (L1-W4-008).
  [2]
    step: 2 devices
    result: me_genoito at 7:13 and nyni_de at 7:17 present as described (s04_checks.py); no other formula key hits 7:13-7:21. The 7:17 nyni de is tested first as a conclusion, as §2 requires.
  [3]
    step: 3 voice extent
    result: The rival extents of the 7:13 question (objector's or the writer's) are stated and left undecided, per §8 rule 4; the 'I' referent list carries the attribution gap (L1-W4-007).
  [4]
    step: 4 citations and catenae
    result: No citation formula in 7:13-7:21.
  [5]
    step: 5 parents, typing, granularity, confidence
    result: Inside P15; 8 verses, the top of §6's range, argued as one question with two grounding cycles; diatribe_exchange is defensible on the 7:13 question-and-answer. medium_low with close rivals at both seams; not above its evidence.
  [6]
    step: 6 disputed passages and reception
    result: The 'I' readings are neutral and move no seam; attribution gap raised.
  [7]
    step: 7 quotations, tiers, unquoted runs
    result: Greek runs verified; difference verses 7:13, 7:14, 7:17, 7:18, 7:19, 7:20 and sign verses 7:13, 7:14, 7:17, 7:18, 7:20 match pmarks. The 7:17 refs entry tags the refrain reading EXTRACTED against the rationale's INFERRED (L1-W4-009).
