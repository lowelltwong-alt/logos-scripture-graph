# W3-002, 4:9-4:11: what the first judge decided on this row

finding: L1-W3-004
by: L1
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md §6 (line 229): "A hymn is a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it; otherwise it stays in the row of the scene it answers."
  - W3-002 boundary_rationale, tiered EXTRACTED: "Under §6 of book_strategy_Rev.md a hymn with its introduction may stand as a row when a narrative verb closes the scene after it, as Καὶ εἶδον (rp:Rev.5.1) does (EXTRACTED).": it turns the necessary condition ("only when") into a permission and drops both "its introduction verse opens it" and the "otherwise" clause, which is the clause that bears against a separate row.
  - The sentence before it in the same field measures that 4:9, the row's first verse, lacks a legein form while 4:10 has one; check_l1.py on Rev_rp.txt agrees (legein at 4:10, none at 4:9; MEASURED). By the row's own measurement the first condition of the §6 sentence is unmet, so the sentence cited does not support the row.
disposition: fixup_order
reason: Upheld: W3-002 gives §6 as a permission and drops its first condition and its default clause, under the tier EXTRACTED; line 229 was re-read by script. The row's own measurement (no speech-introducing form at 4:9) is confirmed on the extract. The sentence falls with the merge, and the merged row cites §6 whole.

finding: L1-W3-005
by: L1
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - book_strategy_Rev.md §6 (line 229): "A hymn is a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it; otherwise it stays in the row of the scene it answers."
  - W3-002 strongest_rejected_alternative uses the same shortened rule against the rival, tiered EXTRACTED: "and §6 of book_strategy_Rev.md lets a hymn with its introduction stand as a row when a narrative verb closes the scene after it, as Καὶ εἶδον (rp:Rev.5.1) does (EXTRACTED)".
  - check_l1.py on Rev_rp.txt (MEASURED): legein forms at 4:10 and not at 4:9, as W3-002 boundary_rationale also measures.
disposition: fixup_order
reason: Upheld, as L1-W3-004: the same shortened §6 is given against the one-row rival, which is the shape §6's default clause points to. The sentence falls with the merge.

finding: L1-W3-006
by: L1
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - book_strategy_Rev.md: the word "straddle" stands at line 276 (§8 rule 1: "A row never straddles a parent seam.") and line 293 (§9), and nowhere in §5 (lines 151-205; Grep over the pinned file).
  - W3-002 strongest_rejected_alternative: "which a row never does under book_strategy_Rev.md §5 (EXTRACTED)".
disposition: fixup_order
reason: Upheld as a fact of citation, not of wording alone: the no-straddle rule is tiered EXTRACTED from §5, and the stem 'straddl' stands at lines 7 (§1), 276 (§8 rule 1) and 293 (§9) only; §5 is lines 151-205 (s3_probe.py).

finding: L1F-W3-002
by: L1F
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md line 229 (§6, Granularity): 'A hymn is a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it; otherwise it stays in the row of the scene it answers.'
  - W3-002 boundary_rationale: 'Under §6 of book_strategy_Rev.md a hymn with its introduction may stand as a row when a narrative verb closes the scene after it, as Καὶ εἶδον (rp:Rev.5.1) does (EXTRACTED).' The tier word EXTRACTED stands on a restatement that turns 'only when its introduction verse opens it and a narrative verb closes the scene after it' into 'may stand as a row when a narrative verb closes the scene after it' and leaves out the default clause that follows the semicolon.
  - The condition left out is the one the row's own measurement bears on: the sentence before it says that 4:9, the row's opening verse, lacks a speech-introducing legein form while 4:10 has one (MEASURED, in the row). Re-measured by s2_checks.py on Rev_rp.txt through rev_lib's skeleton: tokens of the §2 legein pattern in Rev.4.9: 0; in Rev.4.10: 1, the last of its 29 tokens, λέγοντες (rp:Rev.4.10).
disposition: fixup_order
reason: Upheld: tier EXTRACTED on a restatement that is not what line 229 says. On the question the lens leaves to the BOSS: the two-verse sentence of 4:9-4:10 does not count as the introduction verse, because C2 tests the verse that holds the speech-introducing form, which is 4:10.

finding: L1F-W3-003
by: L1F
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - book_strategy_Rev.md line 229 (§6, Granularity): 'A hymn is a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it; otherwise it stays in the row of the scene it answers.'
  - W3-002 strongest_rejected_alternative: '§6 of book_strategy_Rev.md lets a hymn with its introduction stand as a row when a narrative verb closes the scene after it, as Καὶ εἶδον (rp:Rev.5.1) does (EXTRACTED).' The same restatement as in boundary_rationale (L1F-W3-002), again tiered EXTRACTED, and here given as a reason against the one-row rival, which is the shape the default clause of §6 points to when its first condition is not met.
disposition: fixup_order
reason: Upheld, as L1F-W3-002.

finding: L1F-W3-004
by: L1F
kind: CONCERN
field: span
objection:
  - Rev_rp.txt Rev.4.9 opens Καὶ ὅταν δῶσιν τὰ ζῷα δόξαν (rp:Rev.4.9): a temporal clause at the head of the verse, whose main verb stands at the head of Rev.4.10, πεσοῦνται (rp:Rev.4.10). W3-002 itself records that the clause 'takes up the act of 4:8' (INFERRED, in the row), and the elders were named at 4:4, as W3-001 quotes them from rp:Rev.4.4: no new place and no new participant stands at 4:8/4:9.
  - rev_device_inventory.json citation_sweep_constants: the only family pair at 4:9 is DOXOLOGY (family_role closing_candidate; member eis_tous_aionas_ton_aionon, positions_rp internal); none of the 14 families with the role onset_candidate has a pair at 4:9; strategy_plan_Rev.json cal_no_onset.verses_web does not hold 4:9 (MEASURED by s2_checks.py and s4_final.py).
  - book_strategy_Rev.md line 229 (§6, Granularity): 'A hymn is a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it; otherwise it stays in the row of the scene it answers.' and line 87 (§2 ruling 3): 'A hymn stays in the row of the scene it answers, with its speech-introduction verse.' In the sense of convention C2 the introduction verse of the hymn of 4:11 is 4:10, which holds the one legein-pattern token as its last word, and W3-002 itself rejects a row opening at 4:10 because 4:9 and 4:10 are one sentence. A hymn row that opens at its introduction verse cannot be cut here, and the default of §6 is the row of the scene the hymn answers: P11 as one row, 4:1-4:11, the rival both rows reject. The row is typed throne_scene, so C2 does not test it.
  - The same form is treated the other way inside the part. Rev_rp.txt Rev.5.8 opens Καὶ ὅτε ἔλαβεν τὸ βιβλίον (rp:Rev.5.8), a temporal clause at the head of the verse that leads to a prostration, ἔπεσον (rp:Rev.5.8), and to a song. W3-003 rejects a seam there: 'A third rival, a seam at 5:7/5:8 with the falling and the song as a row of their own, is rejected because Καὶ ὅτε ἔλαβεν τὸ βιβλίον (rp:Rev.5.8) takes up the act of Καὶ ἦλθεν, καὶ εἴληφεν (rp:Rev.5.7)'. At 4:9 the same take-up is recorded as counter-evidence and the seam is kept.
  - W3_word_study.v1.jsonl (the part's extract; each label carried at the layer's own tier and source): line 212, id rp:Rev.4.9:2, δῶσιν (rp:Rev.4.9), parse_code V-2AAS-3P (REPORTED, A:REV.csv), decoded 'Verb 2nd Aorist Active Subjunctive 3rd Plural' (REPORTED, C:TEGMC); line 232, id rp:Rev.4.10:0, πεσοῦνται (rp:Rev.4.10), parse_code V-FNI-3P (REPORTED, A:REV.csv), decoded 'Verb Future Middle or Passive Deponent Indicative 3rd Plural' (REPORTED, C:TEGMC); line 244, id rp:Rev.4.10:12, προσκυνήσουσιν (rp:Rev.4.10), parse_code V-FAI-3P (REPORTED, A:REV.csv), decoded 'Verb Future Active Indicative 3rd Plural' (REPORTED, C:TEGMC); line 253, id rp:Rev.4.10:21, βαλοῦσιν (rp:Rev.4.10), parse_code V-FAI-3P (REPORTED, A:REV.csv), decoded 'Verb Future Active Indicative 3rd Plural' (REPORTED, C:TEGMC). The main verbs of 4:10 are labelled futures after a clause of the whenever kind; whether the 'narrative verb with a new subject' of §8 rule 6 covers them is not settled by the rule's words (INFERRED, this lane).
  - W3-002 states its own limit: confidence medium_low and an onset that 'rests on speech signals and on no device'. The signals of §8 rule 6 show where the speech of 4:8 ends; the rule is one of speech extent, and the row gives no other signal for a row seam at that point.
disposition: fixup_order
reason: The seam 4:8/4:9 does not stand. Strategy §6 (line 229) and §2 ruling 3 (line 87) keep a hymn in the row of the scene it answers unless its introduction verse opens the row; convention C2 reads the introduction verse as the verse with the speech-introducing form, and the extract has lexeme key G3004 at Rev.4.10 word 28 in both witnesses and at no word of Rev.4.9 (s4_measure.py). Rev.4.9 carries no onset family (its one family pair is DOXOLOGY, a closing_candidate), is outside cal_no_onset verses_web, and its clause has the subject of 4:8 (key G2226 at rp:Rev.4.8:3 and rp:Rev.4.9:4). The main verbs of 4:10 are future indicatives in both editions (REPORTED). W3-003 holds the same construction at 5:8 row-internal. The remedy merges two rows and needs a writer.

finding: L1F-W3-005
by: L1F
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - W3-002 strongest_rejected_alternative: 'A rival joining 4:9-4:11 to 5:1 would straddle the parent seam 4:11/5:1, which a row never does under book_strategy_Rev.md §5 (EXTRACTED).'
  - book_strategy_Rev.md: the stem 'straddl' stands on three lines, 7 (§1), 276 (§8 rule 1: 'A row never straddles a parent seam.') and 293 (§9); none lies in §5, lines 151 to 205 (Grep on the exact file path; line scan by s4_final.py). The rule the row cites is in the file, in another section.
disposition: fixup_order
reason: Upheld, as L1-W3-006.

finding: L2-W3-005
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - W3-002 boundary_rationale: Onset, near side (4:9): Καὶ ὅταν δῶσιν (rp:Rev.4.9) opens a temporal clause at the head of the verse, and its main verbs in 4:10 take a new subject, πεσοῦνται οἱ εἴκοσι τέσσαρες πρεσβύτεροι (rp:Rev.4.10) (EXTRACTED) from Rev_rp.txt
  - W3-002 boundary_rationale: Close, far side (5:1): the VISION formula Καὶ εἶδον (rp:Rev.5.1) stands at the head of the verse, a narrative verb in the first person, with a new object, βιβλίον γεγραμμένον (rp:Rev.5.1) (EXTRACTED) per rev_device_inventory.json and Rev_rp.txt
  - Both sentences carry EXTRACTED alone over grammatical labels ('temporal clause', 'main verbs', 'new subject'; 'a narrative verb in the first person', 'a new object'). §8 rule 3 makes such a label INFERRED; the same row's boundary_evidence_refs[0] gives the first of them INFERRED. The layer gives REPORTED: rp:Rev.5.1:1 V-2AAI-1S (twin sbl:Rev.5.1:1 V- 1AAI-S--), rp:Rev.5.1:10 N-ASN (twin N- ----ASN-); s3_layer.py.
disposition: fixup_order
reason: Upheld on §8 rule 3: the one tier word EXTRACTED covers what the named file prints (bytes, a device hit); a reading of syntax or person under it is over-tiered, and the rows give the same readings INFERRED elsewhere (W3-002 boundary_evidence_refs[0]; W3-001 boundary_rationale). The sentence is rewritten in the fix-up, so the exact correction is folded into the order. In the 5:1 sentence the person label is the over-tiered part (rp:Rev.5.1:1 V-2AAI-1S, twin sbl:Rev.5.1:1, REPORTED); 'a new object' may stand, since key G0975 first occurs in the part at Rev.5.1.

finding: L2-W3-006
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - W3-002 boundary_rationale: Under §8 rule 6 the elders of 4:10 are a response by another group, and their verb is a narrative verb with a new subject, so a new speech begins with its introduction at 4:9 (INFERRED)
  - Layer rows (REPORTED): rp:Rev.4.10:0 V-FNI-3P, decoded tense Future (C:TEGMC), twin sbl:Rev.4.10:0 V- 3FMI-P-- decoded future (F:morphgnt_sblgnt_README); rp:Rev.4.10:12 V-FAI-3P with twin sbl:Rev.4.10:12 V- 3FAI-P--. The verb of 4:9 is rp:Rev.4.9:2 V-2AAS-3P (subjunctive) in RP and sbl:Rev.4.9:2 V- 3FAI-P-- (future indicative) in SBLGNT, after the conjunction rp:Rev.4.9:1 whose TBESG gloss column reads 'when(-ever)' (REPORTED, C:TBESG). s3_layer.py.
  - The onset warrant of this row names its rule 6 signal 'a narrative verb with a new subject', and both editions parse that verb, and the two that follow it in 4:10, as future. W3-001 states the turn to the future in its strongest_rejected_alternative; W3-002, whose onset rests on the signal, does not. The seam is not contradicted by the Greek: the speech of 4:8 does end with its verse.
disposition: fixup_order
reason: The seam 4:8/4:9 does not stand. Strategy §6 (line 229) and §2 ruling 3 (line 87) keep a hymn in the row of the scene it answers unless its introduction verse opens the row; convention C2 reads the introduction verse as the verse with the speech-introducing form, and the extract has lexeme key G3004 at Rev.4.10 word 28 in both witnesses and at no word of Rev.4.9 (s4_measure.py). Rev.4.9 carries no onset family (its one family pair is DOXOLOGY, a closing_candidate), is outside cal_no_onset verses_web, and its clause has the subject of 4:8 (key G2226 at rp:Rev.4.8:3 and rp:Rev.4.9:4). The main verbs of 4:10 are future indicatives in both editions (REPORTED). W3-003 holds the same construction at 5:8 row-internal. The remedy merges two rows and needs a writer. The parses the lens supplies were re-measured: rp:Rev.4.9:2 V-2AAS-3P; sbl:Rev.4.9:2 V- 3FAI-P--; rp:Rev.4.10:0 V-FNI-3P, rp:Rev.4.10:12 and rp:Rev.4.10:21 V-FAI-3P, their twins future indicative.

finding: L2O-W3-007
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - Row bytes: 'Onset, near side (4:9): Καὶ ὅταν δῶσιν (rp:Rev.4.9) opens a temporal clause at the head of the verse, and its main verbs in 4:10 take a new subject, πεσοῦνται οἱ εἴκοσι τέσσαρες πρεσβύτεροι (rp:Rev.4.10) (EXTRACTED) from Rev_rp.txt.'. The same row stamps the same claim (INFERRED) in boundary_evidence_refs[0]: 'rp:Rev.4.9 [WARRANT-onset:near] Καὶ ὅταν δῶσιν opens a temporal clause at the head of the verse after the speech before it has ended, per Rev_rp.txt (INFERRED).'
  - book_strategy_Rev.md §8 rule 3: a grammatical label is a reading of the bytes and is INFERRED. Rev_rp.txt Rev.4.9-Rev.4.10 prints the words and no clause structure.
disposition: fixup_order
reason: Upheld on §8 rule 3: the one tier word EXTRACTED covers what the named file prints (bytes, a device hit); a reading of syntax or person under it is over-tiered, and the rows give the same readings INFERRED elsewhere (W3-002 boundary_evidence_refs[0]; W3-001 boundary_rationale). The sentence is rewritten in the fix-up, so the exact correction is folded into the order.

finding: L2O-W3-008
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - Row bytes: 'Close, far side (5:1): the VISION formula Καὶ εἶδον (rp:Rev.5.1) stands at the head of the verse, a narrative verb in the first person, with a new object, βιβλίον γεγραμμένον (rp:Rev.5.1) (EXTRACTED) per rev_device_inventory.json and Rev_rp.txt.' A person label stands under EXTRACTED.
  - book_strategy_Rev.md §8 rule 3 names person among the labels that are INFERRED. W3-003 stamps the same label on the same verb at 5:1 (INFERRED): 'the narrative verb in the first person at 5:1 is an end signal under §8 rule 6 (INFERRED)'. The label itself is right: rp:Rev.5.1:1 and sbl:Rev.5.1:1 are first person singular (REPORTED).
disposition: fixup_order
reason: Upheld on §8 rule 3: the one tier word EXTRACTED covers what the named file prints (bytes, a device hit); a reading of syntax or person under it is over-tiered, and the rows give the same readings INFERRED elsewhere (W3-002 boundary_evidence_refs[0]; W3-001 boundary_rationale). The sentence is rewritten in the fix-up, so the exact correction is folded into the order. As L2-W3-005 for the 5:1 sentence.

finding: L2O-W3-009
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.4.9: Καὶ ὅταν δῶσιν τὰ ζῷα δόξαν; Rev_sbl.txt Rev.4.9: καὶ ὅταν ⸀δώσουσιν τὰ ζῷα δόξαν. The subject of the row's first verse is the group that speaks in 4:8; the new subject stands only in Rev.4.10: πεσοῦνται οἱ εἴκοσι τέσσαρες πρεσβύτεροι.
  - Layer (REPORTED): the three main verbs of 4:10 (rp:Rev.4.10:0, :12, :21 and their twins) are futures, and lemma row G3752 in Abbott-Smith (K_AS_STRONG) gives 'whenever' and lists Re 4:9. The sentence states what follows whenever the creatures give glory; the row rests its onset on 'a narrative verb with a new subject' (§8 rule 6) and does not disclose, under 'Against the onset', that these verbs are futures answering a temporal clause.
  - The other signal, a response by another group, stands in both witnesses, so the seam is weakened and not removed. The correction changes the row's Greek quotations, so the sentence 'Quotation check' at the end of device_notes must be recounted when it is applied.
disposition: fixup_order
reason: The seam 4:8/4:9 does not stand. Strategy §6 (line 229) and §2 ruling 3 (line 87) keep a hymn in the row of the scene it answers unless its introduction verse opens the row; convention C2 reads the introduction verse as the verse with the speech-introducing form, and the extract has lexeme key G3004 at Rev.4.10 word 28 in both witnesses and at no word of Rev.4.9 (s4_measure.py). Rev.4.9 carries no onset family (its one family pair is DOXOLOGY, a closing_candidate), is outside cal_no_onset verses_web, and its clause has the subject of 4:8 (key G2226 at rp:Rev.4.8:3 and rp:Rev.4.9:4). The main verbs of 4:10 are future indicatives in both editions (REPORTED). W3-003 holds the same construction at 5:8 row-internal. The remedy merges two rows and needs a writer.

finding: L2O-W3-010
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md §6, Granularity: 'A hymn is a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it; otherwise it stays in the row of the scene it answers.' The row reports one of the two conditions, stamps it EXTRACTED, and leaves out the other condition and the 'otherwise'.
  - The condition left out is the one the Greek does not meet: the first speech-introducing form of the span is λέγοντες at Rev.4.10 in both witnesses, and the row opens at Rev.4.9. The row says so itself one sentence earlier ('4:9, its opening verse, lacks a speech-introducing legein form while 4:10 has one (MEASURED)').
  - The type throne_scene is right on that ground; what fails is the use of the hymn clause to support the row. The correction changes the row's Greek quotations, so the sentence 'Quotation check' at the end of device_notes must be recounted when it is applied.
disposition: fixup_order
reason: Upheld, as L1-W3-004.

finding: L2O-W3-011
by: L2O
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - The same report of §6 as in L2O-W3-010, here as a reason against the one-row rival: 'Against it: the speech of 4:8 is closed by a response by another group, πεσοῦνται οἱ εἴκοσι τέσσαρες πρεσβύτεροι (rp:Rev.4.10), and §6 of book_strategy_Rev.md lets a hymn with its introduction stand as a row when a narrative verb closes the scene after it, as Καὶ εἶδον (rp:Rev.5.1) does (EXTRACTED).' book_strategy_Rev.md §6 makes the hymn row depend on its introduction verse opening it; λέγοντες stands at Rev.4.10 and the row opens at Rev.4.9. By the rule's own 'otherwise' the clause speaks for the rival, the scene the hymn answers.
  - The first half of the sentence, that the speech of 4:8 is closed by a response by another group, is a conclusion under §8 rule 6 and stands under the one tier word EXTRACTED; the rationale stamps it INFERRED. The correction changes the row's Greek quotations, so the sentence 'Quotation check' at the end of device_notes must be recounted when it is applied.
disposition: fixup_order
reason: Upheld, as L1-W3-005.

finding: L2O-W3-012
by: L2O
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - g2_rows12.py on book_strategy_Rev.md: the stem 'straddl' stands in §1 (line 7), §8 (line 276) and §9 (line 293), and nowhere in §5. The rule the row extracts is §8 rule 1: 'A row never straddles a parent seam.'
  - The seam 4:11/5:1 itself is in the §5 table, so only the section named for the rule is wrong.
disposition: fixup_order
reason: Upheld, as L1-W3-006.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W3-005
  - L2O-W3-008
verses: Rev.4.9-Rev.4.11
finding: boundary_rationale: the 5:1 sentence, 'a narrative verb in the first person' under EXTRACTED
what: DISAGREEMENT
ruling: upheld
reason: L2 files a CONCERN without wording, L2O a DEFECT with wording. rp:Rev.5.1:1 V-2AAI-1S, twin sbl:Rev.5.1:1 V- 1AAI-S-- (REPORTED): the label is right and its tier word is not. FX-W3-03.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W3-010
  - L2O-W3-011
  - L2O-W3-012
verses: Rev.4.9-Rev.4.11
finding: boundary_rationale and strongest_rejected_alternative: §6 given as a permission; the no-straddle rule cited to §5
what: DISAGREEMENT
ruling: upheld
reason: Given by L2O alone among the Greek lenses. Lines 229, 276 and the §5 range re-read by script; G3004 at Rev.4.10 word 28 and not in Rev.4.9. FX-W3-01 and FX-W3-05.
