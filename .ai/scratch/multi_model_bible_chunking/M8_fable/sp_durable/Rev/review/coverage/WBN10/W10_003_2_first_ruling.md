# W10-003, 21:22-21:27: what the first judge decided on this row

finding: L1-W10-002
by: L1
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 9 (binding): conclude nothing from the absence of a pilcrow at a chapter's first verse; §4: that absence counts neither for nor against a seam. Rev.22.1 is chapter 22's first verse and pmarks_Rev.json rp_paragraph_starts holds no Rev.22.1 (EXTRACTED).
  - The same rationale names PANTOKRATOR_TITLE at Rev.21.22, the onset edge, as an evidence family, so 'neither edge carries a device family' contradicts the row's own sentence; s3_check.py finds no onset_candidate or closing_candidate family key at 21:21, 21:22, 21:27 or 22:1 (MEASURED).
disposition: correction
reason: W10-003's last sentence says neither edge carries a device family or a mark. It contradicts the row's own sentence that 21:22 carries PANTOKRATOR_TITLE (ὁ παντοκράτωρ, role evidence), and it draws a lowered confidence from the absent pilcrow at 22:1, chapter 22's first verse, where §8 rule 9 says to conclude nothing. Measured (work/s4.py): no onset_candidate or closing_candidate pair at 21:21, 21:22, 21:27 or 22:1; RP pilcrows in the part at 21:9, 22:6, 22:8, 22:10, 22:16, 22:17, 22:18, 22:20, 22:21 only. Correction 3 narrows the family ground to the two seam roles and drops the mark ground; the absent pilcrow at 21:22 stays disclosed in its own sentence. L1's longer replacement was not taken: it adds two authored sentences where removing the barred conclusion is enough.

finding: L1-W10-003
by: L1
kind: CONCERN
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.21.10 prints 'καὶ ἔδειξέν μοι' with a lower-case first word; the capitalised slice the row quotes from Rev.22.1 stands byte-exact in 1 RP verse (Rev.22.1) and in 2 (21:10, 22:1) only after case folding (s3_check.py: byte 1 verse, skeleton 2 verses; MEASURED).
  - boundary_evidence_refs entry 4 repeats the count ('in 2 RP verses'); strategy §6 states the pair at 21:10 and 22:1 in the lower-case form (EXTRACTED).
disposition: correction
reason: W10-003 says the showing verb 'stands in 2 RP verses'. Measured over the 404 RP verses (work/s4.py): the word ἔδειξέν is byte-identical at 21:10 and 22:1 and stands in no other verse, while the verb's stem stands in 8 verses (1:1, 4:1, 17:1, 21:9, 21:10, 22:1, 22:6, 22:8), the same 8 the layer counts for lexeme key G1166 (book_occurrences rp, tier MEASURED; work/s5.py). The count is true of the form, so corrections 4 (rationale) and 5 (refs entry 4) say 'form'. L1's 'case aside' is right about the quoted three words (the capital first word is exact only at 22:1; 21:10 prints it lower-case) but is not needed once the count is tied to the verb's form, which is byte-identical. The close 21:27/22:1 leans on this word; SBLGNT prints the same word at both verses, so nothing here turns on a witness difference.

finding: L1F-W10-003
by: L1F
kind: DEFECT
field: boundary_rationale
objection:
  - Row W10-003 boundary_rationale itself states that 21:22, its first verse, carries PANTOKRATOR_TITLE (Rev_rp.txt Rev.21.22, bytes 'ὁ παντοκράτωρ'), 'an evidence family in rev_device_inventory.json'; its last sentence then says neither edge carries a device family. The two sentences of one field contradict each other.
  - rev_device_inventory.json citation_sweep_constants (read by work/s4.py): [21, 22] is in PANTOKRATOR_TITLE_PAIRS (role evidence); no onset or closing family stands at 21:21, 21:22, 21:27 or 22:1.
disposition: correction
reason: W10-003's last sentence says neither edge carries a device family or a mark. It contradicts the row's own sentence that 21:22 carries PANTOKRATOR_TITLE (ὁ παντοκράτωρ, role evidence), and it draws a lowered confidence from the absent pilcrow at 22:1, chapter 22's first verse, where §8 rule 9 says to conclude nothing. Measured (work/s4.py): no onset_candidate or closing_candidate pair at 21:21, 21:22, 21:27 or 22:1; RP pilcrows in the part at 21:9, 22:6, 22:8, 22:10, 22:16, 22:17, 22:18, 22:20, 22:21 only. Correction 3 narrows the family ground to the two seam roles and drops the mark ground; the absent pilcrow at 21:22 stays disclosed in its own sentence. L1F's wording kept 'or a mark'; that half is removed because of rule 9 at 22:1.

finding: L1F-W10-004
by: L1F
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - The seam 21:21/21:22 is the onset of W10-003 and the close of W10-002. Neither row names the rival that there is no seam there: W10-002 weighs only a split at 21:17/21:18, and W10-003 weighs only the merge forward, 21:22-22:5 (both fields read in work/rows_dump.txt).
  - The seam's evidence in the rows is one first-person verb under negation at the head of Rev_rp.txt Rev.21.22, bytes 'Καὶ ναὸν οὐκ εἶδον ἐν αὐτῇ', with no onset family (rev_device_inventory.json citation_sweep_constants (read by work/s4.py)) and no RP pilcrow at 21:22 (pmarks_Rev.json rp_paragraph_starts in 21:9-22:5 holds only Rev.21.9; work/s4.py). The phrase at the end of those bytes refers back to the city of the verses before.
  - book_strategy_Rev.md section 6 (line 231) names the guide's acts at 21:10 and 22:1 as the turns of P36; 21:22 is neither. OW-3 asks for the seam from both sides with the rival weighed.
disposition: for_fable_end_review
reason: The seam 21:21/21:22 (close of W10-002, onset of W10-003) is argued by neither row against the rival that there is no seam there (one row 21:15-21:27). The seam's ground is Καὶ ναὸν οὐκ εἶδον ἐν αὐτῇ at the head of 21:22, a first-person verb of seeing under negation and a turn of subject; it has no onset family and no RP pilcrow, and strategy §6 (line 231) names the guide's acts at 21:10 and 22:1, not 21:22, as the turns of P36. Both rows are already medium_low for that reason. Naming and weighing the no-seam rival is new argued prose, and adopting it would merge rows; neither is an exact correction, and no byte in either row is wrong. This lane lets the seam stand at medium_low; see seam_decision_21:21_21:22. The end review settles it by deciding whether a first-person seeing verb without a guide's act is enough for a row seam inside P36.

finding: L2-W10-004
by: L2
kind: DEFECT
field: boundary_rationale
objection:
  - W10-003 boundary_rationale: 'Close, far side: 22:1 opens with the showing verb of the guide, Καὶ ἔδειξέν μοι (rp:Rev.22.1), which stands in 2 RP verses, 21:10 and 22:1, swept over all 404 by w10_measure.py (MEASURED).'
  - Layer (W10_word_study.v1.jsonl): lemma row G1166, book_occurrences tier MEASURED, RP count 8, RP refs Rev.1.1, Rev.4.1, Rev.17.1, Rev.21.9, Rev.21.10, Rev.22.1, Rev.22.6, Rev.22.8.
  - Own sweep of Rev_rp.txt (work/s06_build.py, accent-stripped word equality over all 404 RP verses): the form of rp:Rev.22.1 word 1, ἔδειξέν (rp:Rev.22.1), stands in 21:10, 22:1 only; the same lexeme key G1166 stands on these RP word rows of this part: rp:Rev.21.10:11 (V-AAI-3S); rp:Rev.21.9:24 (V-FAI-1S); rp:Rev.22.1:1 (V-AAI-3S); rp:Rev.22.6:21 (V-AAN); rp:Rev.22.8:20 (V-PAP-GSM).
  - book_strategy_Rev.md line 231 (§6) names the phrase at the two verses, not the verb: 'Under-split risk: 21:9-22:5, one parent of 24 verses, whose rows turn on the guide's actions (καὶ ἔδειξέν μοι at 21:10 and 22:1;'
  - The count of 2 is true of the verb form and false of the verb: the guide's own word at 21:9 and the participle of 22:8, which row W10-004 cites, are the same lexeme. W10-003 boundary_evidence_refs entry 4 repeats the count and needs the same change: 'rp:Rev.22.1 [WARRANT-close:far] the showing verb of the guide, Καὶ ἔδειξέν μοι, in 2 RP verses by w10_measure.py (MEASURED)'
disposition: correction
reason: W10-003 says the showing verb 'stands in 2 RP verses, 21:10 and 22:1' under MEASURED. Measured over the 404 RP verses (work/s4.py): the word ἔδειξέν is byte-identical at 21:10 and 22:1 and stands in no other verse, while the verb's stem stands in 8 verses (1:1, 4:1, 17:1, 21:9, 21:10, 22:1, 22:6, 22:8), the same 8 the layer counts for lexeme key G1166 (book_occurrences rp, tier MEASURED; work/s5.py). The layer conflicts with the sentence as written and agrees with it once it speaks of the form. Correction 4 installs L2's wording in the rationale and correction 5 the same change in refs entry 4, which repeats the count. The close 21:27/22:1 leans on this word; SBLGNT prints the same word at both verses, so nothing here turns on a witness difference.

finding: L2-W10-005
by: L2
kind: DEFECT
field: boundary_rationale
objection:
  - W10-003 boundary_rationale: 'Its confidence is lowered because neither edge carries a device family or a mark (INFERRED).'
  - The row's own rationale says of its onset edge 21:22: 'The same verse carries the PANTOKRATOR_TITLE ὁ παντοκράτωρ (rp:Rev.21.22), an evidence family in rev_device_inventory.json that marks no seam by itself (EXTRACTED).' rev_device_inventory.json, citation_sweep_constants (read by work/s06_build.py): the *_PAIRS lists that hold 21:22 are ['PANTOKRATOR_TITLE'] (family_role ['evidence']); the lists that hold 21:15: none; the lists that hold 22:1: none.
  - The row's far edge is 22:1, the first verse of chapter 22. §8 rule 9, as copied in the brief: 'say what you conclude from each separately, and conclude nothing from the absence of a pilcrow at a chapter's first verse'. The sentence draws a lowered confidence from the absent mark at 22:1.
  - pmarks_Rev.json (read by work/s02_struct.py through rev_lib.load_pmarks): RP pilcrows in chapters 21-22 stand at 21:9, 22:6, 22:8, 22:10, 22:16, 22:17, 22:18, 22:20, 22:21; none at 21:22 or 22:1.
disposition: correction
reason: W10-003's last sentence says neither edge carries a device family or a mark. It contradicts the row's own sentence that 21:22 carries PANTOKRATOR_TITLE (ὁ παντοκράτωρ, role evidence), and it draws a lowered confidence from the absent pilcrow at 22:1, chapter 22's first verse, where §8 rule 9 says to conclude nothing. Measured (work/s4.py): no onset_candidate or closing_candidate pair at 21:21, 21:22, 21:27 or 22:1; RP pilcrows in the part at 21:9, 22:6, 22:8, 22:10, 22:16, 22:17, 22:18, 22:20, 22:21 only. Correction 3 narrows the family ground to the two seam roles and drops the mark ground; the absent pilcrow at 21:22 stays disclosed in its own sentence. The wording installed is L2's.

finding: L2O-W10-003
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - the same field discloses PANTOKRATOR_TITLE ὁ παντοκράτωρ at 21:22, the row's first verse, as an evidence family in rev_device_inventory.json (PANTOKRATOR_TITLE_PAIRS [[21, 22]], MEASURED by s05_layer.py); so an edge does carry a family, of the evidence role, and the sentence reads as a denial the row itself contradicts
disposition: correction
reason: W10-003's last sentence says neither edge carries a device family or a mark. It contradicts the row's own sentence that 21:22 carries PANTOKRATOR_TITLE (ὁ παντοκράτωρ, role evidence), and it draws a lowered confidence from the absent pilcrow at 22:1, chapter 22's first verse, where §8 rule 9 says to conclude nothing. Measured (work/s4.py): no onset_candidate or closing_candidate pair at 21:21, 21:22, 21:27 or 22:1; RP pilcrows in the part at 21:9, 22:6, 22:8, 22:10, 22:16, 22:17, 22:18, 22:20, 22:21 only. Correction 3 narrows the family ground to the two seam roles and drops the mark ground; the absent pilcrow at 21:22 stays disclosed in its own sentence. L2O's wording kept 'or a mark'; that half is removed because of rule 9 at 22:1.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W10-004
verses: Rev.21.22-Rev.21.27
finding: boundary_rationale: 'which stands in 2 RP verses, 21:10 and 22:1'
what: DISAGREEMENT
ruling: upheld
reason: L2 gives CONFLICTS and a finding; L2O records no finding on this row for the same claim it faults in W10-004. The layer rows are the same for both rows (G1166 rp count 8; work/s5.py), so L2's finding is upheld for W10-003 as well.
