# W8-008, 18:17-18:20: what the first judge decided on this row

finding: L1-W8-010
by: L1
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - m_l1w8.py: the judging verb of 18:20 stands at 18:20 and 19:2 only in Rev_rp.txt (MEASURED), which reproduces the count; 'ties 18:20 forward to the acclamation' is a reading under the MEASURED tag
  - 18:20 and 19:2 lie on two sides of the parent seam 18:24/19:1, which no row straddles (brief PART_FACTS; check_tiling GREEN), and the row does not say why this rival is not taken
disposition: correction
reason: The form printed at rp:Rev.18.20:14 stands in two verses of the book, 18:20 and 19:2, in both editions (my sweep), so the count is right for that form. The row, though, said 'the verb of judging of 18:20' stands in two verses, and the extract's lemma row G2919 lists that verb in nine verses of RP (6:10, 11:18, 16:5, 18:8, 18:20, 19:2, 19:11, 20:12, 20:13), one of them rp:Rev.18.8:24 (V-AAP-NSM) inside the speech of the voice of 18:4. The count is true of one inflected form and false of the verb, and 'which ties 18:20 forward to the acclamation' is a reading that stood under MEASURED. Correction 11 limits the count to the form, gives the reading its own sentence under INFERRED, and discloses the other form at 18:8, which is evidence for the rival the sentence describes. No edge of the row moves on this; where 18:20 belongs is in seam_decision_18_19_18_20. This lens's replacement would add that the tie crosses the parent seam and 'moves no edge of the row'; that is true (no row straddles 18:24/19:1) but it is argument the writer did not make, and the row's missing answer to this rival belongs to the open question of 18:20. L1F-W8-011 and L2-W8-011 share this ground.

finding: L1F-W8-010
by: L1F
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - W8-008 strongest_rejected_alternative: 'It is not taken because a one-verse row at 18:20 would stand outside the one-verse candidates listed in book_strategy_Rev.md (REPORTED).'
  - book_strategy_Rev.md §6 Granularity: 'A one-verse row is allowed only where both faces carry a stated warrant; the candidates this record expects are 8:1, 11:14, 11:19, 15:1 and 22:21, each to be argued and none prescribed.' The test is a stated warrant on both faces; the list is what the record expects and it prescribes none, so it is not a closed list.
  - Both faces of 18:20 carry signals the row itself states: the third WOE refrain and the one-hour clause end 18:19 (rev_device_inventory.json WOE pairs 18:10, 18:16, 18:19; s02_measure.py item e), and 18:21 has an RP pilcrow (pmarks_Rev.json rp_paragraph_starts) with a new participant and narrative verbs. Rev_rp.txt Rev.18.20 opens Εὐφραίνου ἐπ’ αὐτῇ, οὐρανέ (rp:Rev.18.20), a call to a new addressee, where the verse before has the refrain Οὐαί, οὐαί (rp:Rev.18.19).
  - The row types 18:17-18:20 dirge though its last verse calls for rejoicing, and §7 lists '18:20 and 18:21 at the end of the laments' among its added low-confidence regions. The row is low and names both open edges, so it may stand; the BOSS should weigh the placements of 18:20 (with 18:17-18:19, alone, or facing 18:21) on signals and not on the list.
disposition: for_fable_end_review
reason: Whether 18:20 belongs with the third lament (the row's choice), stands alone, or resumes the voice of 18:4. W8-008's stated reason against a one-verse row is that 18:20 'would stand outside the one-verse candidates listed', but §6 Granularity calls those candidates 'each to be argued and none prescribed', so the list alone does not exclude 18:20. The row's other reason is confirmed: no speech formula stands at 18:20 (no first-person hearing or seeing verb between 18:4 and 19:1 in my sweep, and the row's own statement that 18:20 lacks a speech formula), and RP's pilcrow is at 18:21, not 18:20. The placement turns on who speaks 18:20 and how far the voice of 18:4 runs, which §7 lists as open ('18:4-18:24, how far the voice of 18:4 runs'; '18:20 and 18:21 at the end of the laments'). That is a divided reading; a BOSS ruling may not adjudicate one or move a seam. The row is rated low and names both rivals, so it misleads no one meanwhile. The weighing is in seam_decision_18_19_18_20. What would settle it: An end-review ruling on the speaker of 18:20; or a strategy revision that either admits 18:20 as a one-verse candidate, attaches it to 18:21-18:24, or says the call to
rejoice closes the third lament.

finding: L1F-W8-011
by: L1F
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - W8-008 strongest_rejected_alternative: 'counts the verb of judging of 18:20 in two verses, 18:20 and 19:2, which ties 18:20 forward to the acclamation (MEASURED)'.
  - sweep.py --greek on ἔκρινεν (sliced from rp:Rev.18.20): byte, accent-stripped and skeleton counts 2, refs Rev.18.20 and Rev.19.2 (MEASURED). The count is confirmed; that it ties 18:20 forward is a reading of the count (INFERRED) standing under the count's tier word (§8 rule 3).
disposition: correction
reason: The form printed at rp:Rev.18.20:14 stands in two verses of the book, 18:20 and 19:2, in both editions (my sweep), so the count is right for that form. The row, though, said 'the verb of judging of 18:20' stands in two verses, and the extract's lemma row G2919 lists that verb in nine verses of RP (6:10, 11:18, 16:5, 18:8, 18:20, 19:2, 19:11, 20:12, 20:13), one of them rp:Rev.18.8:24 (V-AAP-NSM) inside the speech of the voice of 18:4. The count is true of one inflected form and false of the verb, and 'which ties 18:20 forward to the acclamation' is a reading that stood under MEASURED. Correction 11 limits the count to the form, gives the reading its own sentence under INFERRED, and discloses the other form at 18:8, which is evidence for the rival the sentence describes. No edge of the row moves on this; where 18:20 belongs is in seam_decision_18_19_18_20. This lens's tier split ('That shared verb form ties 18:20 forward to the acclamation (INFERRED)') is inside correction 11 nearly word for word. L1-W8-010 and L2-W8-011 share this ground.

finding: L2-W8-011
by: L2
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - s4_measure.py, skeleton sweep of Rev_rp.txt: the form ἔκρινεν stands in two verses, 18:20 and 19:2; the verb's stem stands as a whole word in six verses, 6:10, 16:5, 18:8, 18:20, 19:2, 19:11.
  - Word-study extract lemma row G2919, book_occurrences (tier MEASURED): rp count 9, refs 6:10, 11:18, 16:5, 18:8, 18:20, 19:2, 19:11, 20:12, 20:13. The verb of judging of 18:20 therefore stands in nine verses, not two; at 18:8 it is ὁ κρίνας αὐτήν (extract row rp:Rev.18.8:24, V-AAP-NSM), inside the voice of 18:4-18:8.
  - The row says m_w8.py 'counts the verb of judging of 18:20 in two verses, 18:20 and 19:2, which ties 18:20 forward'. Only the one form has that count (W8-010 says 'that verb form' of the same sweep). As written the count hides the same verb at 18:8, which ties 18:20 back to the voice of 18:4, the rival the sentence is weighing.
disposition: correction
reason: The form printed at rp:Rev.18.20:14 stands in two verses of the book, 18:20 and 19:2, in both editions (my sweep), so the count is right for that form. The row, though, said 'the verb of judging of 18:20' stands in two verses, and the extract's lemma row G2919 lists that verb in nine verses of RP (6:10, 11:18, 16:5, 18:8, 18:20, 19:2, 19:11, 20:12, 20:13), one of them rp:Rev.18.8:24 (V-AAP-NSM) inside the speech of the voice of 18:4. The count is true of one inflected form and false of the verb, and 'which ties 18:20 forward to the acclamation' is a reading that stood under MEASURED. Correction 11 limits the count to the form, gives the reading its own sentence under INFERRED, and discloses the other form at 18:8, which is evidence for the rival the sentence describes. No edge of the row moves on this; where 18:20 belongs is in seam_decision_18_19_18_20. This lens's replacement kept the reading under MEASURED and credited m_w8.py with a count of 'seven more verses' that I cannot confirm that script made, so correction 11 uses separate sentences with their own tiers. L1-W8-010 and L1F-W8-011 share this ground.

finding: L2-W8-012
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - pmarks_Rev.json rp_paragraph_starts holds Rev.18.21 (s4_measure.py MARKS section), and the row discloses it: 'RP pilcrow at 18:21, the verse after this row, per pmarks_Rev.json (EXTRACTED).'. Section 8 rule 9: 'say what you conclude from each separately'; the row states the mark and draws no conclusion from it in any field.
disposition: for_fable_end_review
reason: §8 rule 9 asks a row to disclose the RP pilcrow on its first verse, each interior one and the one on the verse after its last, and to 'say what you conclude from each separately'. pmarks_Rev.json has RP paragraph starts at 18:4, 18:21 and 19:11 in this part's range (re-read). W8-008 discloses the pilcrow at 18:21, the verse after its last, truthfully, and adds no sentence saying what it concludes from it. Adding the missing sentence changes no fact, and it would be the writer's own judgement, which I cannot supply as an exact correction; OW-40 sends wording that changes no fact to the end review. The close 18:20/18:21 does not rest on the mark: it rests on the new participant with narrative verbs at 18:21. L2-W8-006, L2-W8-016 and L2-W8-019 share this ground. What would settle it: One class ruling for the book on whether a bare, true disclosure meets rule 9 when the row draws nothing from the mark; or a writer's one-line conclusion for each mark.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W8-011
verses: Rev.18.17-Rev.18.20
finding: strongest_rejected_alternative: counts the verb of judging of 18:20 in two verses, 18:20 and 19:2
what: DISAGREEMENT
ruling: upheld
reason: L2 marked this CONFLICTS; L2O has no layer record and no finding on it. L2 is upheld: lemma row G2919 lists the verb in nine verses of RP and rp:Rev.18.8:24 carries it (V-AAP-NSM), while the bytes of the form at rp:Rev.18.20:14 stand at 18:20 and 19:2 only. Correction 11.
