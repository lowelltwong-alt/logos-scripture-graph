# W3-001, 4:1-4:8: what the first judge decided on this row

finding: L1-W3-001
by: L1
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - book_strategy_Rev.md §2 ruling 3 (line 87): "A hymn stays in the row of the scene it answers, with its speech-introduction verse."
  - book_strategy_Rev.md §6 (line 229): "A hymn is a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it; otherwise it stays in the row of the scene it answers."
  - Rev_rp.txt Rev.4.9 opens Καὶ ὅταν δῶσιν τὰ ζῷα δόξαν (rp:Rev.4.9): the falling and the speech of the elders in 4:10-4:11 are set under the creatures' giving of glory, the act of 4:8, which both W3-001 and W3-002 say 4:9 takes up (their strongest_rejected_alternative fields).
  - W3-001 strongest_rejected_alternative rejects the one-row rival only on §8 rule 6 signals (a narrative verb with a new subject; a response by another group), which mark where the speech of 4:8 ends, not where a row ends; ruling 3 is cited in boundary_rationale for the hymn of 4:8 only, and neither row weighs it for the hymn of 4:11 that answers 4:8.
  - check_l1.py on Rev_rp.txt and rev_device_inventory.json (MEASURED): legein forms in chapter 4 stand at 4:1, 4:8 and 4:10 only; the only family hit at 4:9 is DOXOLOGY, a closing_candidate whose member stands at the verse end, so C1 does not bar 4:9 as a first verse.
  - book_strategy_Rev.md §7 (line 255) names 4:9 as the verse after a hymn under the risk "A hymn split from the scene it closes."; the seam choice is the BOSS's, and the confidence (medium_low) already equals the cap a whole-chapter row 4:1-4:11 would carry under cap_sweep.py (TOOLKIT.md contract).
disposition: fixup_order
reason: The seam 4:8/4:9 does not stand. Strategy §6 (line 229) and §2 ruling 3 (line 87) keep a hymn in the row of the scene it answers unless its introduction verse opens the row; convention C2 reads the introduction verse as the verse with the speech-introducing form, and the extract has lexeme key G3004 at Rev.4.10 word 28 in both witnesses and at no word of Rev.4.9 (s4_measure.py). Rev.4.9 carries no onset family (its one family pair is DOXOLOGY, a closing_candidate), is outside cal_no_onset verses_web, and its clause has the subject of 4:8 (key G2226 at rp:Rev.4.8:3 and rp:Rev.4.9:4). The main verbs of 4:10 are future indicatives in both editions (REPORTED). W3-003 holds the same construction at 5:8 row-internal. The remedy merges two rows and needs a writer.

finding: L1-W3-002
by: L1
kind: CONCERN
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 4: "Narrated order, never event order. Describe the order in which the text narrates." and "The text's own time words are quoted and cited, not paraphrased."
  - W3-001 boundary_rationale: "the voice is one heard before, ἡ φωνὴ ἡ πρώτη ἣν ἤκουσα (rp:Rev.4.1)": "heard before" paraphrases the text's own time word, which the row also quotes (byte-exact in Rev_rp.txt Rev.4.1, MEASURED by check_l1.py).
disposition: for_fable_end_review
reason: Wording that changes no fact (OW-40): the row quotes the text's own words for the voice at 4:1 beside the paraphrase; §8 rule 4 asks that time words be quoted, not paraphrased. The sentence lies in a row that FX-W3-01 has rewritten, and the rewrite is bound by rule 4 in any case.

finding: L1-W3-003
by: L1
kind: DEFECT
field: device_notes
objection:
  - phase0_landed/T3B/t3_ruling_t3b.json writer_brief_bindings (binding on every row): "write a denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'."
  - W3-001 device_notes writes the denial as "SBLGNT prints no sign in that verse", none of the six permitted forms.
  - The denial itself holds: pmarks_Rev.json sbl_variant_sites carries no 4:1, and Rev_sbl.txt Rev.4.1 holds 0 characters of U+2E00-U+2E05 (MEASURED by check_l1.py and build_l1.py).
disposition: for_fable_end_review
reason: Wording that changes no fact (OW-40): the denial holds (Rev_sbl.txt Rev.4.1 has 0 characters of U+2E00-U+2E05, s4_measure.py); only its form departs from T3B writer_brief_bindings[1], which allows 'no SBL sign'. The rewrite under FX-W3-01 is bound by T3B in any case.

finding: L1F-W3-001
by: L1F
kind: CONCERN
field: device_notes
objection:
  - Rev_rp.txt Rev.4.1: the last five of the verse's 33 words are ἃ δεῖ γενέσθαι μετὰ ταῦτα (rp:Rev.4.1), followed only by the verse's final full stop; no stop stands inside them (MEASURED by s4_final.py on the verse line).
  - Rev_sbl.txt Rev.4.1: the last five words are ἃ δεῖ γενέσθαι. μετὰ ταῦτα (sbl:Rev.4.1), with a full stop after the third of them and no stop at the end of the verse; Rev_sbl.txt Rev.4.2 then opens ⸀εὐθέως ἐγενόμην (sbl:Rev.4.2) (MEASURED by s4_final.py on the two verse lines; after the skeleton the five words are the same in both witnesses).
  - W3-001 device_notes says of the voice of 4:1 that its words 'end with the verse' (INFERRED) and quotes the speech only as far as the third of those five words. The row's disclosure at 4:1 names the participle of the door only, and at 4:2 the missing conjunction and the sign; SBLGNT's pointing of the last two words of 4:1 is not disclosed.
  - book_strategy_Rev.md line 281 (§8 rule 6): 'Where two endings remain possible, or no signal stands where a speech may end (14:11/14:12; 18:23/18:24), say so and name the signal for each.' The row names one ending where the two editions point two. No seam is touched: both verses lie inside W3-001, and SBLGNT's pointing binds 4:2 to 4:1, as the row's rejection of a one-verse row at 4:1 does.
disposition: fixup_order
reason: Upheld as a disclosure gap under §8 rule 6 (two endings possible): Rev_rp.txt Rev.4.1 has its full stop after the last of its final five words, Rev_sbl.txt Rev.4.1 after the third of them and none at the verse end; the five words are the same after punctuation is dropped (s5_build.py). No seam is touched and no reading is chosen.

finding: L1F-W3-006
by: L1F
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - W3-001 strongest_rejected_alternative, in its reasons against the one-row rival: 'Such a row would hold the whole of chapter 4, which cap_sweep.py treats as a whole-chapter fallback unit capped below medium (EXTRACTED), so it would claim no more than this row (INFERRED).'
  - book_strategy_Rev.md line 284 (§8 rule 9): 'WEB paragraphing, chapter and verse numbers, footnote sites, capitals, punctuation and line breaks are never evidence.' Line 289 (§8 rule 14): 'Length and balance are never reasons.' Line 229 (§6): 'A row is a literary unit and never a verse count; length and balance license nothing.' A validator's cap on a span that equals a WEB chapter is a fact about a tool and a chapter number, not a signal of the text, and it stands among the row's reasons against a rival.
  - run_validator_suite.py on the private copy, member register (triage, flags only): a flag of class launch_assignment_staged_actor, match 'cap_sweep', decision W3-1, field strongest_rejected_alternative (lines 451-456 of the report the suite wrote beside the copy).
  - The rival is the parent unit P11 (4:1-4:11), whose bounds §5 of book_strategy_Rev.md argues from HEARING at 3:22, VISION_META_TAUTA at 4:1 and HYMN_AXIOS at 4:11, not from chapter 4.
disposition: fixup_order
reason: Upheld as a matter of argument, not of wording alone: a tool's cap on a span that equals a WEB chapter is given as a reason against a rival, and §8 rule 9 makes chapter numbers no evidence while §6 says length and balance license nothing. With the merge the rival becomes the row; the cap disclosure that cap_sweep.py tests (TOOLKIT.md line 230) is then owed as a disclosure and is not a reason.

finding: L2-W3-001
by: L2
kind: DEFECT
field: boundary_evidence_refs
objection:
  - W3-001 boundary_evidence_refs[4] gives an interpretive reading the tier EXTRACTED: rp:Rev.4.2 [QUOTE] Καὶ εὐθέως binds the verse to the summons before it, per Rev_rp.txt (EXTRACTED).
  - The same row's boundary_rationale gives the same reading the tier INFERRED: The adverb in Καὶ εὐθέως (rp:Rev.4.2) binds 4:2 to the summons of 4:1, so 4:1 is not taken as a row alone (INFERRED)
  - W3-001 boundary_evidence_refs[7] labels a clause type at EXTRACTED: rp:Rev.4.9 [WARRANT-close:far] Καὶ ὅταν δῶσιν opens a temporal clause at the head of the verse, per Rev_rp.txt (EXTRACTED).
  - W3-002 boundary_evidence_refs[0] makes the same statement at INFERRED: rp:Rev.4.9 [WARRANT-onset:near] Καὶ ὅταν δῶσιν opens a temporal clause at the head of the verse after the speech before it has ended, per Rev_rp.txt (INFERRED).
  - W3-001 boundary_evidence_refs[9] labels main verb and subject at EXTRACTED: rp:Rev.4.10 [QUOTE] πεσοῦνται οἱ εἴκοσι τέσσαρες πρεσβύτεροι gives the main verb of the clause begun at 4:9 a new subject, per Rev_rp.txt (EXTRACTED).
  - book_strategy_Rev.md §8 rule 3 (pinned, copied in the brief): a grammatical label is the writer's reading of the bytes and is INFERRED. The installed layer (W3_word_study.v1.jsonl) gives only REPORTED parts of speech for these words (rp:Rev.4.2:1 ADV, src C:TEGMC; rp:Rev.4.9:1 CONJ; rp:Rev.4.10:0 V-FNI-3P; rp:Rev.4.10:4 A-NPM-C) and no row for clause structure or for 'binds'; s3_layer.py output.
disposition: fixup_order
reason: Upheld on §8 rule 3: the one tier word EXTRACTED covers what the named file prints (bytes, a device hit); a reading of syntax or person under it is over-tiered, and the rows give the same readings INFERRED elsewhere (W3-002 boundary_evidence_refs[0]; W3-001 boundary_rationale). The sentence is rewritten in the fix-up, so the exact correction is folded into the order.

finding: L2-W3-002
by: L2
kind: CONCERN
field: device_notes
objection:
  - W3-001 device_notes reads 'SBLGNT prints no sign in that verse' of 4:1. t3_ruling_t3b.json writer_brief_bindings[1] (pinned) allows a denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'.
  - The fact itself holds: pmarks_Rev.json sbl_variant_sites has no key Rev.4.1 and Rev_sbl.txt Rev.4.1 holds 0 sign characters (s2_analyze.py).
disposition: for_fable_end_review
reason: As L1-W3-003: the denial holds and only its form departs from T3B writer_brief_bindings[1]; wording that changes no fact (OW-40).

finding: L2-W3-003
by: L2
kind: CONCERN
field: device_notes
objection:
  - Rev_sbl.txt Rev.4.1 ends with the bytes: γενέσθαι. μετὰ ταῦτα (a full stop after the third word from the end, none after the last word). Rev_rp.txt Rev.4.1 ends: γενέσθαι μετὰ ταῦτα followed by a full stop. s3b_checks.py printed both tails.
  - W3-001 device_notes says of the voice of 4:1: Voices and extents under §8 rule 6: the voice of 4:1 speaks after λέγων (rp:Rev.4.1), and its words, Ἀνάβα ὧδε (rp:Rev.4.1) and καὶ δείξω σοι ἃ δεῖ γενέσθαι (rp:Rev.4.1), end with the verse, where a narrative verb in the first person follows, Καὶ εὐθέως ἐγενόμην (rp:Rev.4.2) (INFERRED)
  - The two witnesses are skeleton-equal at these words, so the verse is in rp_sbl_differences only for its participle (word 6) and the row discloses nothing here. In SBLGNT's punctuation the last two words of 4:1 open the sentence that 4:2 continues; in RP they end the voice's words. The row's speech-end claim is true of RP alone, and the SBLGNT pointing tells for the row's rejection of 4:1 as a row alone. No seam moves.
disposition: fixup_order
reason: Upheld, as L1F-W3-001.

finding: L2-W3-004
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - W3-001 boundary_rationale: Close, far side (4:9): Καὶ ὅταν δῶσιν (rp:Rev.4.9) opens a temporal clause whose main verbs stand in 4:10 with a new subject, πεσοῦνται οἱ εἴκοσι τέσσαρες πρεσβύτεροι (rp:Rev.4.10) (EXTRACTED) from Rev_rp.txt
  - The one tier word of the sentence is EXTRACTED, and it covers 'temporal clause', 'main verbs' and 'new subject' as well as the two quotations. §8 rule 3 makes a grammatical label INFERRED. The layer supports REPORTED for the word classes (rp:Rev.4.9:1 CONJ and sbl:Rev.4.9:1 conjunction; rp:Rev.4.9:2 V-2AAS-3P; rp:Rev.4.10:0 V-FNI-3P with twin sbl:Rev.4.10:0 V- 3FMI-P--; rp:Rev.4.10:4 nominative plural in both editions) and has no row for clause structure; s3_layer.py.
disposition: fixup_order
reason: Upheld on §8 rule 3: the one tier word EXTRACTED covers what the named file prints (bytes, a device hit); a reading of syntax or person under it is over-tiered, and the rows give the same readings INFERRED elsewhere (W3-002 boundary_evidence_refs[0]; W3-001 boundary_rationale). The sentence is rewritten in the fix-up, so the exact correction is folded into the order.

finding: L2O-W3-001
by: L2O
kind: DEFECT
field: device_notes
objection:
  - Rev_rp.txt Rev.4.1 ends: ἃ δεῖ γενέσθαι μετὰ ταῦτα (full stop after the last word), so the row's quoted end, καὶ δείξω σοι ἃ δεῖ γενέσθαι, stops two words before the verse does, while the row says the words 'end with the verse'.
  - Rev_sbl.txt Rev.4.1 ends: ἃ δεῖ γενέσθαι. μετὰ ταῦτα (full stop before the last two words, none after them), and Rev.4.2 opens ⸀εὐθέως ἐγενόμην. The letters are the same in both witnesses; only the punctuation differs at this point; the one difference of letters in the verse is at the participle of the door (both lines printed by s03_witness.py and read).
  - book_strategy_Rev.md §8 rule 6: where two endings remain possible, the row says so and names the signal for each. No field of W3-001 names the second ending. The correction changes the row's Greek quotations, so the sentence 'Quotation check' at the end of device_notes must be recounted when it is applied.
disposition: fixup_order
reason: Upheld as a rule 6 disclosure gap, not as a byte defect: every quotation of the sentence is exact, and 'end with the verse' is true of RP as printed. As L1F-W3-001.

finding: L2O-W3-002
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - Row bytes: 'Close, far side (4:9): Καὶ ὅταν δῶσιν (rp:Rev.4.9) opens a temporal clause whose main verbs stand in 4:10 with a new subject, πεσοῦνται οἱ εἴκοσι τέσσαρες πρεσβύτεροι (rp:Rev.4.10) (EXTRACTED) from Rev_rp.txt'. Rev_rp.txt Rev.4.9 and Rev.4.10 print the words; that they form a temporal clause with its main verbs and a new subject in the next verse is a reading of syntax, which the file does not state.
  - book_strategy_Rev.md §8 rule 3: a grammatical label is the writer's reading of the bytes and is INFERRED. The companion entry boundary_evidence_refs[0] of W3-002 stamps the same claim (INFERRED).
disposition: fixup_order
reason: Upheld on §8 rule 3: the one tier word EXTRACTED covers what the named file prints (bytes, a device hit); a reading of syntax or person under it is over-tiered, and the rows give the same readings INFERRED elsewhere (W3-002 boundary_evidence_refs[0]; W3-001 boundary_rationale). The sentence is rewritten in the fix-up, so the exact correction is folded into the order.

finding: L2O-W3-003
by: L2O
kind: DEFECT
field: boundary_evidence_refs
objection:
  - Entry [4]: 'rp:Rev.4.2 [QUOTE] Καὶ εὐθέως binds the verse to the summons before it, per Rev_rp.txt (EXTRACTED).' The rationale of the same row stamps the same claim, that the adverb binds 4:2 to 4:1, (INFERRED).
  - Entries [7] and [9]: 'rp:Rev.4.9 [WARRANT-close:far] Καὶ ὅταν δῶσιν opens a temporal clause at the head of the verse, per Rev_rp.txt (EXTRACTED).' and 'rp:Rev.4.10 [QUOTE] πεσοῦνται οἱ εἴκοσι τέσσαρες πρεσβύτεροι gives the main verb of the clause begun at 4:9 a new subject, per Rev_rp.txt (EXTRACTED).' Both state clause structure (temporal clause, main verb, new subject), a reading and not a content of Rev_rp.txt; W3-002 stamps the temporal clause (INFERRED) in its entry [0].
  - book_strategy_Rev.md §8 rule 3 (a grammatical label is INFERRED).
disposition: fixup_order
reason: Upheld on §8 rule 3: the one tier word EXTRACTED covers what the named file prints (bytes, a device hit); a reading of syntax or person under it is over-tiered, and the rows give the same readings INFERRED elsewhere (W3-002 boundary_evidence_refs[0]; W3-001 boundary_rationale). The sentence is rewritten in the fix-up, so the exact correction is folded into the order.

finding: L2O-W3-004
by: L2O
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - Row bytes: 'Against it: the speech of 4:8 ends there on two of the signals of §8 rule 6, a narrative verb with a new subject and a response by another group, πεσοῦνται οἱ εἴκοσι τέσσαρες πρεσβύτεροι (rp:Rev.4.10) (EXTRACTED) from Rev_rp.txt.'. The file prints the words of 4:10; that the speech of 4:8 has ended, on signals of §8 rule 6, is a conclusion.
  - The row's own boundary_rationale stamps the same conclusion (INFERRED): 'Under §8 rule 6 these are a narrative verb with a new subject and a response by another group, so the speech of 4:8 ends with 4:8 (INFERRED)'.
disposition: fixup_order
reason: Upheld on §8 rule 3: the one tier word EXTRACTED covers what the named file prints (bytes, a device hit); a reading of syntax or person under it is over-tiered, and the rows give the same readings INFERRED elsewhere (W3-002 boundary_evidence_refs[0]; W3-001 boundary_rationale). The sentence is rewritten in the fix-up, so the exact correction is folded into the order. Here the reading is that the speech of 4:8 has ended on rule 6 signals, which the row's boundary_rationale gives INFERRED.

finding: L2O-W3-005
by: L2O
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - Rev_rp.txt Rev.4.9 opens Καὶ ὅταν δῶσιν and Rev_sbl.txt Rev.4.9 opens καὶ ὅταν ⸀δώσουσιν; the sentence runs over the comma at the verse end into πεσοῦνται οἱ εἴκοσι τέσσαρες πρεσβύτεροι in Rev.4.10, in both witnesses.
  - Layer (REPORTED): rp:Rev.4.10:0, rp:Rev.4.10:12 and rp:Rev.4.10:21 and their SBLGNT twins are all future indicatives; rp:Rev.4.9:2 is an aorist subjunctive and its twin sbl:Rev.4.9:2 a future indicative. Lemma row G3752, Abbott-Smith (REPORTED, K_AS_STRONG): the particle is used 'usually of things expected to occur in an indefinite future', 'whenever', and the entry lists Re 4:9 for its use with the future.
  - So the futures of 4:10 answer the temporal clause of 4:9. The row counts the turn from present to future against the one-row rival and does not say that the clause itself accounts for the turn. The seam keeps its other signal, the response by another group. The correction changes the row's Greek quotations, so the sentence 'Quotation check' at the end of device_notes must be recounted when it is applied.
disposition: fixup_order
reason: The seam 4:8/4:9 does not stand. Strategy §6 (line 229) and §2 ruling 3 (line 87) keep a hymn in the row of the scene it answers unless its introduction verse opens the row; convention C2 reads the introduction verse as the verse with the speech-introducing form, and the extract has lexeme key G3004 at Rev.4.10 word 28 in both witnesses and at no word of Rev.4.9 (s4_measure.py). Rev.4.9 carries no onset family (its one family pair is DOXOLOGY, a closing_candidate), is outside cal_no_onset verses_web, and its clause has the subject of 4:8 (key G2226 at rp:Rev.4.8:3 and rp:Rev.4.9:4). The main verbs of 4:10 are future indicatives in both editions (REPORTED). W3-003 holds the same construction at 5:8 row-internal. The remedy merges two rows and needs a writer. The lemma row G3752 carries an Abbott-Smith entry under K_AS_STRONG (REPORTED) that lists Re 4:9; what it says is that lexicon's claim.

finding: L2O-W3-006
by: L2O
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - Rev_rp.txt Rev.4.2 opens Καὶ εὐθέως ἐγενόμην; Rev_sbl.txt Rev.4.2 opens ⸀εὐθέως ἐγενόμην, without the conjunction. s07_collate.py: the row's three words are not contiguous in SBLGNT.
  - book_strategy_Rev.md §8 rule 2: a rival is never rejected on a word SBLGNT lacks. This field rejects the rival '4:1 as a row alone' on a phrase whose first word SBLGNT lacks; the rationale names the adverb as the ground, and both witnesses print the adverb, so the rejection stands once it is rested there.
disposition: fixup_order
reason: Upheld in the narrow form: the rival is rejected with a three-word RP phrase whose first word SBLGNT does not print at Rev.4.2, while the ground the rationale names is the adverb, which both print (rp:Rev.4.2:1, twin sbl:Rev.4.2:0, key G2112). §8 rule 2 is kept by resting the rejection on the adverb.

## A point the first judge settled between the two Greek reviewers
finding_id: []
verses: Rev.4.1-Rev.4.8
finding: all layer_recheck records of all four rows
what: CONFLICTS
ruling: dismissed
reason: Neither lens files a CONFLICTS record: L2 gives 57 HOLDS and 1 UNAVAILABLE over 58 claims, L2O 37 HOLDS and 5 UNAVAILABLE over 42 (counted by s2_dump.py). There is none to rule on.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W3-006
  - L2O-W3-005
  - L2O-W3-009
verses: Rev.4.1-Rev.4.8
finding: boundary_rationale and strongest_rejected_alternative: the verb of 4:10 as 'a narrative verb with a new subject'
what: DISAGREEMENT
ruling: upheld
reason: L2 counts the tense reading HOLDS and files a concern without wording; L2O counts the claim UNAVAILABLE and files corrections. Re-measured: rp:Rev.4.10:0 V-FNI-3P, rp:Rev.4.10:12 and rp:Rev.4.10:21 V-FAI-3P, twins future indicative; rp:Rev.4.9:2 V-2AAS-3P against sbl:Rev.4.9:2 V- 3FAI-P-- (two forms, no twin). The layer has no category 'narrative verb'; L2O's UNAVAILABLE is the exact status. Folded into FX-W3-01.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W3-003
  - L2O-W3-001
verses: Rev.4.1-Rev.4.8
finding: device_notes: the words of the voice of 4:1 'end with the verse'
what: DISAGREEMENT
ruling: upheld
reason: L2 files a CONCERN, L2O a DEFECT. Witness lines re-measured (s4_measure.py, s5_build.py): the full stop stands at the verse end in RP and after the third of the last five words in SBLGNT. A rule 6 disclosure gap, not a byte defect. FX-W3-02.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W3-006
verses: Rev.4.1-Rev.4.8
finding: strongest_rejected_alternative: the rival '4:1 as a row alone' rejected on the three-word head of RP 4:2
what: DISAGREEMENT
ruling: upheld
reason: L2 step 2 says no rival is rejected on a word SBLGNT lacks; L2O files the rejection. Re-measured: rp:Rev.4.2:0 has no SBLGNT counterpart at the verse head, and rp:Rev.4.2:1 (ADV, G2112) has the twin sbl:Rev.4.2:0. The ground is the adverb; the quoted phrase includes a word SBLGNT lacks. Upheld in the narrow form, FX-W3-04.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W3-004
verses: Rev.4.1-Rev.4.8
finding: strongest_rejected_alternative: the end of the speech of 4:8 on rule 6 signals, tiered EXTRACTED
what: DISAGREEMENT
ruling: upheld
reason: Given by L2O alone. The row's boundary_rationale gives the same conclusion INFERRED (read in the rows' dump). FX-W3-03.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W3-001
  - L2-W3-004
  - L2O-W3-002
  - L2O-W3-003
verses: Rev.4.1-Rev.4.8
finding: boundary_evidence_refs[4], [7], [9] and the close sentence of boundary_rationale under EXTRACTED
what: DISAGREEMENT
ruling: upheld
reason: Same findings, different replacement wording ('per Rev_rp.txt (INFERRED)' against 'read in Rev_rp.txt (INFERRED)'), and L2 gives no wording for the rationale sentence. rp:Rev.4.9:1 CONJ, rp:Rev.4.2:1 ADV (REPORTED); the layer has no row for clause structure. The fix-up writer words it under FX-W3-03.
