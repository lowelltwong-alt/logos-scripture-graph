# W3-004, 5:11-5:14: what the first judge decided on this row

finding: L1-W3-008
by: L1
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - book_strategy_Rev.md §6 names among the over-split risks "the kai eidon verses inside one scene (5:1-5:14, 20:11-20:15)"; §2 ruling 3: "A hymn stays in the row of the scene it answers, with its speech-introduction verse."
  - check_l1.py on Rev_rp.txt (MEASURED): legein forms in 5:11-5:14 stand at 5:12, 5:13 and 5:14, none at 5:11; the row opens at Καὶ εἶδον, καὶ ἤκουσα (rp:Rev.5.11).
  - The acclamation Ἄξιόν ἐστιν τὸ ἀρνίον τὸ ἐσφαγμένον (rp:Rev.5.12) names the Lamb whose taking of the scroll W3-003 holds, Καὶ ἦλθεν, καὶ εἴληφεν (rp:Rev.5.7); the row's weighing cites §6 and limit (a) for the rival and cal_no_onset against it, and does not test ruling 3 for the two acclamations it separates from the scene they answer.
  - W3-003 keeps 5:6 row-internal under book_strategy_Rev.md §2 limit "(a) kai eidon inside a scene whose participants continue is row-internal (for example 5:2, 5:6, 15:2, 20:12)", although 5:6 also carries VISION at its head, a new participant and a completed speech (5:5), the features W3-004 cites at 5:11 besides AUDITION and the completed song; the BOSS weighs whether the two calls are consistent.
disposition: fixup_order
reason: The seam 5:10/5:11 stands, and the row owes the weighing the finding asks. Unlike 4:9, Rev.5.11 carries VISION and AUDITION at its head, is in cal_no_onset verses_web, opens on two first-person aorists (rp:Rev.5.11:1 and rp:Rev.5.11:3, REPORTED) after a completed song, and a new group is heard; §2 limit (a) names 5:2 and 5:6 and not 5:11. The device-onset rule lets such a verse open a row; it does not decide the class question, which is recorded in unresolved_uncertainty.

finding: L1-W3-009
by: L1
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - book_strategy_Rev.md §8 rule 4: "Narrated order, never event order. Describe the order in which the text narrates."
  - W3-004 strongest_rejected_alternative: "name the Lamb who took the scroll before them" states the order of events; the text narrates the taking at 5:7, Καὶ ἦλθεν, καὶ εἴληφεν (rp:Rev.5.7), and the acclamations at 5:12-5:13.
disposition: for_fable_end_review
reason: Wording that changes no fact (OW-40): 'before them' can be read of narrated order (5:7 is narrated before 5:12-5:13), and §8 rule 4 prefers the narrated order to be stated as such.

finding: L1F-W3-007
by: L1F
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - W3-004 strongest_rejected_alternative, in its reasons against the one-row rival: 'Such a row would hold the whole of chapter 5, which cap_sweep.py treats as a whole-chapter fallback unit capped below medium (EXTRACTED), so it would claim no more than this row (INFERRED).'
  - book_strategy_Rev.md line 284 (§8 rule 9): 'WEB paragraphing, chapter and verse numbers, footnote sites, capitals, punctuation and line breaks are never evidence.' Line 289 (§8 rule 14): 'Length and balance are never reasons.' Line 229 (§6): 'A row is a literary unit and never a verse count; length and balance license nothing.' A validator's cap on a span that equals a WEB chapter is a fact about a tool and a chapter number, not a signal of the text, and it stands among the row's reasons against a rival.
  - run_validator_suite.py on the private copy, member register (triage, flags only): a flag of class launch_assignment_staged_actor, match 'cap_sweep', decision W3-4, field strongest_rejected_alternative (lines 2787-2792 of the report the suite wrote beside the copy).
  - The rival is the parent unit P12 (5:1-5:14), whose bounds §5 of book_strategy_Rev.md argues from HYMN_AXIOS at 4:11, VISION at 5:1 and AMEN with the prostration at 5:14, not from chapter 5.
disposition: fixup_order
reason: Upheld, as L1F-W3-006, for the chapter-5 sentence of W3-004.

finding: L2-W3-010
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - W3-004 boundary_rationale: The elders then act with narrative verbs, RP Καὶ οἱ πρεσβύτεροι ἔπεσον, καὶ προσεκύνησαν (rp:Rev.5.14) and SBLGNT καὶ οἱ πρεσβύτεροι ἔπεσαν καὶ προσεκύνησαν (sbl:Rev.5.14) (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt
  - W3-004 boundary_evidence_refs[7]: rp:Rev.5.14 [WARRANT-close:near] AMEN Καὶ τὰ τέσσαρα ζῷα λέγοντα τὸ Ἀμήν, then narrative verbs with a new subject, Καὶ οἱ πρεσβύτεροι ἔπεσον, καὶ προσεκύνησαν, per rev_device_inventory.json (EXTRACTED).
  - 'Narrative verbs' and 'a new subject' are grammatical labels under EXTRACTED; in the refs entry they are credited to rev_device_inventory.json, whose families at 5:14 are AMEN only (AMEN_PAIRS holds 5:14; no family of that file names a verb's subject; s2_analyze.py section 5). §8 rule 3 makes the labels INFERRED. The layer gives REPORTED: rp:Rev.5.14:10 V-2AAI-3P (no twin: SBLGNT prints another form), rp:Rev.5.14:12 V-AAI-3P (twin V- 3AAI-P--), rp:Rev.5.14:9 nominative plural in both editions.
disposition: fixup_order
reason: Upheld on §8 rule 3: the one tier word EXTRACTED covers what the named file prints (bytes, a device hit); a reading of syntax or person under it is over-tiered, and the rows give the same readings INFERRED elsewhere (W3-002 boundary_evidence_refs[0]; W3-001 boundary_rationale). The sentence is rewritten in the fix-up, so the exact correction is folded into the order. The only family pair at 5:14 is AMEN, so the refs entry credits the verbs to a file that does not carry them.

finding: L2O-W3-014
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - Row bytes: 'The elders then act with narrative verbs, RP Καὶ οἱ πρεσβύτεροι ἔπεσον, καὶ προσεκύνησαν (rp:Rev.5.14) and SBLGNT καὶ οἱ πρεσβύτεροι ἔπεσαν καὶ προσεκύνησαν (sbl:Rev.5.14) (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt.' The words are EXTRACTED; that they are narrative verbs, an end signal of §8 rule 6, is a reading. The same row stamps the same reading (INFERRED) for 5:11 and for 6:1.
  - The reading is sound: rp:Rev.5.14:10, rp:Rev.5.14:12 and their twins are third person plural aorist indicatives (REPORTED) in both witnesses. Only the tier word is other than its evidence (§8 rule 3).
disposition: fixup_order
reason: Upheld on §8 rule 3: the one tier word EXTRACTED covers what the named file prints (bytes, a device hit); a reading of syntax or person under it is over-tiered, and the rows give the same readings INFERRED elsewhere (W3-002 boundary_evidence_refs[0]; W3-001 boundary_rationale). The sentence is rewritten in the fix-up, so the exact correction is folded into the order. rp:Rev.5.14:10 V-2AAI-3P and rp:Rev.5.14:12 V-AAI-3P are REPORTED.

finding: L2O-W3-015
by: L2O
kind: CONCERN
field: boundary_evidence_refs
objection:
  - Entry [7]: 'rp:Rev.5.14 [WARRANT-close:near] AMEN Καὶ τὰ τέσσαρα ζῷα λέγοντα τὸ Ἀμήν, then narrative verbs with a new subject, Καὶ οἱ πρεσβύτεροι ἔπεσον, καὶ προσεκύνησαν, per rev_device_inventory.json (EXTRACTED).' rev_device_inventory.json carries the AMEN hit at Rev.5.14 (AMEN_PAIRS) and no family for the falling of the elders, so the second half is not extracted from the file it names; 'narrative verbs with a new subject' is a reading of Rev_rp.txt Rev.5.14.
  - s09_lex.py on citation_sweep_constants: the only family at 5:14 is AMEN.
disposition: fixup_order
reason: Upheld on §8 rule 3: the one tier word EXTRACTED covers what the named file prints (bytes, a device hit); a reading of syntax or person under it is over-tiered, and the rows give the same readings INFERRED elsewhere (W3-002 boundary_evidence_refs[0]; W3-001 boundary_rationale). The sentence is rewritten in the fix-up, so the exact correction is folded into the order. The only family pair at 5:14 is AMEN (s4_measure.py).

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W3-010
  - L2O-W3-014
  - L2O-W3-015
verses: Rev.5.11-Rev.5.14
finding: boundary_rationale and boundary_evidence_refs[7]: 'narrative verbs with a new subject' at 5:14 under EXTRACTED
what: DISAGREEMENT
ruling: upheld
reason: One finding without wording in L2, two with wording in L2O. rp:Rev.5.14:10 V-2AAI-3P, rp:Rev.5.14:12 V-AAI-3P (REPORTED); the only family at 5:14 is AMEN. FX-W3-09.
