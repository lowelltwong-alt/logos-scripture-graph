# W5-012, 11:7-11:13: what the first judge decided on this row

finding: L1-W5-002
by: L1
kind: DEFECT
field: boundary_rationale
objection:
  - W5-012 boundary_rationale: the sentence that begins 'At 11:11 the narration turns to aorists with a new subject' labels tense ('aorists') and person ('the first-person' verb at rp:Rev.11.12) and closes on one tier word, EXTRACTED (s05_verify.py GRAMTIER hit).
  - book_strategy_Rev.md section 8 rule 3: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED: no morphology layer is staged.'
disposition: fixup_order
reason: Upheld. Tense and person labels stand under EXTRACTED (section 8 rule 3). The order also installs the limit the Greek lenses found: the new subject and the AUDITION hit at 11:12 are RP's alone.

finding: L1-W5-003
by: L1
kind: DEFECT
field: device_notes
objection:
  - W5-012 device_notes: 'a third-person plural where RP's ... is first person' (person and number labels at sbl:Rev.11.12 and rp:Rev.11.12) closes on EXTRACTED (s05_verify.py GRAMTIER hit).
  - book_strategy_Rev.md section 8 rule 3: a grammatical label is INFERRED. The bytes themselves hold: Rev_rp.txt 11:12 carries Καὶ ἤκουσα (rp:Rev.11.12) and Rev_sbl.txt 11:12 carries καὶ ⸀ἤκουσαν (sbl:Rev.11.12), both byte-found by s06_toolsum.py.
disposition: fixup_order
reason: Upheld. Person labels stand under EXTRACTED and are sourced to a file that prints no parse.

finding: L1F-W5-010
by: L1F
kind: DEFECT
field: boundary_rationale
objection:
  - book_strategy_Rev.md section 8 rule 3: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED'; convention C9 gives a sentence one tier word.
  - W5-012 boundary_rationale: the sentence that begins 'At 11:11 the narration turns to aorists with a new subject' and calls the form at 11:12 'the first-person' ends "a narrative verb with a new subject (EXTRACTED)." A tense label, a person label and two subject readings stand under EXTRACTED (s03_flags_tiers.py: 'aorists', 'first-person', 'narrative verb', 'new subject').
  - The file fact in that sentence holds: AUDITION_PAIRS of rev_device_inventory.json holds 11:12 (s02_checks.py). The person label agrees with the word-study extract at the extract's own tier: W5_word_study.v1.jsonl row rp:Rev.11.12:1, parse_code V-AAI-1S (tier REPORTED, src A:REV.csv). The aorists of 11:11 were not looked up in the extract by this lane.
disposition: fixup_order
reason: Upheld; see L1-W5-002.

finding: L1F-W5-011
by: L1F
kind: DEFECT
field: device_notes
objection:
  - book_strategy_Rev.md section 8 rule 3: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED'; convention C9 gives a sentence one tier word.
  - W5-012 device_notes: the sentence that begins 'At 11:12 SBLGNT reads' calls SBLGNT's form 'a third-person plural' and RP's 'first person' and ends " with RP, as Rev_sbl.txt prints it (EXTRACTED)." Rev_sbl.txt prints the form and not its person.
  - W5_word_study.v1.jsonl carries both labels at REPORTED, which is not raised here: row rp:Rev.11.12:1, parse_code V-AAI-1S, parse_decoded summary 'Verb Aorist Active Indicative 1st Singular' (tier REPORTED, src A:REV.csv, decoded by C:TEGMC); row sbl:Rev.11.12:1, parse_code 'V- 3AAI-P--', person 3rd, number plural (tier REPORTED, src B:87-Re-morphgnt.txt, decoded by F:morphgnt_sblgnt_README).
  - The byte facts hold: Rev_rp.txt Rev.11.12 has Καὶ ἤκουσα (rp:Rev.11.12); Rev_sbl.txt Rev.11.12 has καὶ ⸀ἤκουσαν (sbl:Rev.11.12); Rev_web_clean.txt Rev.11.12 has the words 'I heard' (rev_lib.web_quote_found, s02_checks.py).
disposition: fixup_order
reason: Upheld; see L1-W5-003.

finding: L2-W5-007
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - W5_rows.jsonl line 12, boundary_rationale: the sentence that ends 'a narrative verb with a new subject (EXTRACTED)' offers the new subject as the signal that the call of 11:12 has ended (section 8 rule 6)
  - layer: rp:Rev.11.12:1 parse_code V-AAI-1S (REPORTED, A:REV.csv) is first person singular; sbl:Rev.11.12:1 parse_code 'V- 3AAI-P--' (REPORTED, B:87-Re-morphgnt.txt) is third person plural, under a critical sign; the two tokens are no twin pair
  - on SBLGNT's reading the hearers and those who go up are one third-person plural subject, so the subject of the answering verb is new only in RP; the row discloses SBLGNT's form and still states the signal without that limit (TOOLKIT.md Witnesses: where the witnesses differ, argue from neither alone)
  - the same sentence sets person and narrative-verb labels under EXTRACTED; section 8 rule 3 makes a grammatical label INFERRED; the correction parts the labels from the extracted readings
disposition: fixup_order
reason: Upheld; this lens's parting of the sentence is the one installed, with the RP-only AUDITION record added.

finding: L2-W5-008
by: L2
kind: DEFECT
field: device_notes
objection:
  - W5_rows.jsonl line 12, device_notes: "At 11:12 SBLGNT reads καὶ ⸀ἤκουσαν (sbl:Rev.11.12), a third-person plural where RP's Καὶ ἤκουσα (rp:Rev.11.12) is first person, and the WEB has “I heard” (web:Rev.11.12) with RP, as Rev_sbl.txt prints it (EXTRACTED)."
  - the sentence states person and number of two verbs and tiers them EXTRACTED 'as Rev_sbl.txt prints it'; Rev_sbl.txt prints the form and no parse; section 8 rule 3 (copied in the brief): a grammatical label (mood, tense, person, case) is INFERRED
  - layer: sbl:Rev.11.12:1 parse_decoded person 3rd, number plural (REPORTED, F:morphgnt_sblgnt_README); rp:Rev.11.12:1 parse_decoded person 1st, number singular (REPORTED, C:TEGMC). The labels are true to the layer and the layer's tier for them is REPORTED, below EXTRACTED (OW-18)
disposition: fixup_order
reason: Upheld; this lens's wording is installed.

finding: L2O-W5-016
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.11.9: ἡμέρας τρεῖς ἥμισυ ; Rev_sbl.txt Rev.11.9: ἡμέρας τρεῖς ⸀καὶ ἥμισυ
  - The row gives the span of 11:9 as ἡμέρας τρεῖς, which is three days; the verse says three and a half. The word cut off (extract row rp:Rev.11.9:16, G2255, Abbott-Smith REPORTED: half) is what makes 11:9 and 11:11 the same span, and the row's rejection of a cut at 11:10/11:11 rests on that sameness
  - The cut falls exactly at SBLGNT's sign, so the witness difference (SBLGNT has one more word, under the sign) goes undisclosed against section 8 rule 10. The refs entry for rp:Rev.11.9 carries the same clipped words
disposition: fixup_order
reason: Upheld. The clipped quotation gives a different span from the verse and hides the signed word; the same clip in the refs entry is corrected in the same order.

finding: L2O-W5-017
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - Row text: 'turns to aorists with a new subject', 'first-person' and 'a narrative verb with a new subject' all stand under one EXTRACTED; section 8 rule 3 makes tense and person labels INFERRED
  - Rev_rp.txt Rev.11.12: Καὶ ἤκουσα ; Rev_sbl.txt Rev.11.12: καὶ ⸀ἤκουσαν . Extract: rp:Rev.11.12:1 is V-AAI-1S, sbl:Rev.11.12:1 is V- 3AAI-P--, and the next verb is third plural in both (rp:Rev.11.12:12, sbl:Rev.11.12:12). The new subject, one of section 8 rule 6's end signals, is therefore RP's alone; in SBLGNT those who hear and those who go up can be the same
  - rev_device_inventory.json formulae kai_ekousa, witness_disagreements: Rev.11.12 rp true, sbl false. The rationale names AUDITION at 11:12 without saying that the hit is RP's alone; the row discloses the SBLGNT verb in refs and device_notes but not what it does to this argument
disposition: fixup_order
reason: Upheld; see L2-W5-007.

finding: L2O-W5-018
by: L2O
kind: DEFECT
field: device_notes
objection:
  - Row text: 'a third-person plural' and 'is first person' stand under EXTRACTED, sourced to Rev_sbl.txt, which prints words and no person or number
  - book_strategy_Rev.md section 8 rule 3: person is the writer's reading and INFERRED. Extract rows sbl:Rev.11.12:1 (V- 3AAI-P--) and rp:Rev.11.12:1 (V-AAI-1S) bear the labels out at REPORTED
  - The one source named, Rev_sbl.txt, cannot carry the RP and WEB wordings quoted in the same sentence. The refs entry for web:Rev.11.12 has the same label under EXTRACTED
disposition: fixup_order
reason: Upheld; see L2-W5-008.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W5-007
  - L2O-W5-017
verses: Rev.11.7-Rev.11.13
finding: boundary_rationale: At 11:11 the narration turns to aorists with a new subject, πνεῦμα ζωῆς ἐκ τοῦ θεοῦ εἰσῆλθεν (rp:Rev.11.11), and at 11:12 the first-person Καὶ ἤκουσα (rp:Rev.11.12), AUDITION in rev_device_inventory.json, brings a voice whose call Ἀνάβητε ὧδε (rp:Rev.11.12), in SBLGNT ⸀Ἀνάβατε ὧδε (sbl:Rev.11.12), is answered by Καὶ ἀνέβησαν (rp:Rev.11.12), a narrative verb with a new subject (EXTRACTED).
what: DISAGREEMENT
ruling: upheld
reason: L2 gave HOLDS on the labels and filed a row concern; L2O filed a tier defect. rp:Rev.11.12:1 V-AAI-1S, twin null; sbl:Rev.11.12:1 V- 3AAI-P--; rp:Rev.11.12:12 V-2AAI-3P and sbl:Rev.11.12:12 V- 3AAI-P-- (REPORTED). Both readings of the layer agree; both points stand. Order FX-W5-18.
