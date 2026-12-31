# W9-008, 21:5-21:8: what the first judge decided on this row

finding: L1-W9-004
by: L1
kind: DEFECT
field: device_notes
objection:
  - check_w9.py H2: two sentences of W9-008 device_notes carry no tier word: 'RP and SBLGNT have a 3sg future verb of inheriting whose subject is the victor; the WEB has 'I will give him these things' (a 1sg subject and a 3sg object).' and 'Quote RP and argue from the third person.'; the first states witness readings and grammatical labels (§8 rule 3), and the second is an instruction carried into row prose.
  - rev_web_departures.v1.json departure_list entry Rev.21.7: its disclosure_line equals those two sentences as check_w9.py printed it.
  - run_validator_suite.py web_quotes flag on [7].device_notes, a6_web_wording_without_the_convention, quote 'I will give him these'; Rev_web_clean.txt 21:7 reads 'He who overcomes, I will give him these things.' (check_w9.py B).
disposition: correction
reason: Upheld. Two sentences of W9-008 device_notes, the 21:7 disclosure line of rev_web_departures.v1.json byte for byte (re-measured), state a witness reading and person labels with no tier word, against §8 rule 3; the second is an order to a writer that reads oddly in a row. The reading holds on the layer (rp:Rev.21.7:2 V-FAI-3S with twin sbl:Rev.21.7:2, REPORTED), and the row does what the order asks: its rationale quotes RP 21:7 and argues from the third person. Strongest point the other way: the text is a pinned file's own line, so the row may have been right to carry it whole. The copied line is therefore left untouched and two tier sentences follow it; whether the order sentence should stand in a row at all goes to the end review under L1F-W9-010.

finding: L1-W9-006
by: L1
kind: CONCERN
field: device_notes
objection:
  - W9-008 device_notes labels the speaker of Καὶ λέγει μοι, Γράψον (rp:Rev.21.5) contested (the one seated on the throne or the angel), then reads 21:6-21:8 as the seated one because the subject named in 21:5 is not replaced before 21:9; if the angel spoke the second formula of 21:5, the named subject was replaced, so the continuity argument assumes what the contested label leaves open.
  - Rev_rp.txt rp:Rev.21.6: Καὶ εἶπέν μοι, Γέγονα τὸ Ἄλφα καὶ τὸ Ὦ: the formula names no subject, and the self-naming in the first person is the signal of the Greek that §8 rule 7 accepts.
  - book_strategy_Rev.md §8 rule 7: 'A speaker inferred from content alone is INFERRED and is written contested unless a signal of the Greek supports it'.
disposition: correction
reason: Upheld. W9-008 writes the speaker of the second formula of 21:5 contested (the one seated on the throne or the angel) and then read 21:6-21:8 as the seated one because the subject named in 21:5 was not replaced. If the angel spoke the second formula, the named subject was replaced, so the argument assumed what the row's own label leaves open. §8 rule 7 accepts a first-person self-naming as a signal of the Greek, and 21:6 has one. Strongest point the other way: no narrative verb with a new named subject stands between 21:5 and 21:9, which is true; it is kept in the corrected text as a fact that is no signal by itself. The witnesses part at the self-naming: RP has a first-singular perfect (rp:Rev.21.6:3, V-2RAI-1S), SBLGNT a third-plural perfect and then the first-person pronoun inside one pair of signs (sbl:Rev.21.6:3 and sbl:Rev.21.6:4), so the signal rests on the verb in RP and on the pronoun in SBLGNT; an added sentence says so. Still open: who speaks the second formula of 21:5. For the angel stand the present verb of saying between two aorists (rp:Rev.21.5:12 against rp:Rev.21.5:1 and rp:Rev.21.6:1) and the same four words at the head of 19:9; for the seated one stands
the unbroken speech. No byte of the pinned witnesses settles it, and the row rightly keeps it contested.

finding: L1-W9-007
by: L1
kind: CONCERN
field: device_notes
objection:
  - run_validator_suite.py web_quotes: three e15b flags on [7].device_notes, for the signals Καὶ εἶπεν ὁ καθήμενος ἐπὶ τῷ θρόνῳ (rp:Rev.21.5), Καὶ λέγει μοι, Γράψον (rp:Rev.21.5) and Γέγονα τὸ Ἄλφα καὶ τὸ Ὦ (rp:Rev.21.6), each set inside curly double quotes, which that member reserves for WEB English.
  - TOOLKIT.md, ngram7.py row: the tool does not see prose inside curly double quotes; the three signals are byte-found in RP 21:5 and 21:6 (check_w9.py A), so dropping the marks loses no quotation.
disposition: for_fable_end_review
reason: Not corrected; sent to the end review. Three Greek speaker signals stand inside curly double quotes in W9-008 device_notes, which the suite's web_quotes member keeps for WEB English (three e15b triage flags, seen in my own suite run; the suite's hard status is GREEN). The bytes collate to Rev_rp.txt and no fact changes, so under OW-40 this is a wording finding. Strongest reason to have corrected it now: the fix is mechanical, and L1 and L2O ask for it alike. Reason against, which prevails: convention C3 asks for a quotation in the speaker warrant, the writer brief is not pinned to this lane, and I cannot tell whether these quote marks were ordered for speaker signals; taking them out could break a check that I cannot see. What would settle it: the writer brief's rule for speaker signals, or the C3 check's code.

finding: L1F-W9-010
by: L1F
kind: CONCERN
field: device_notes
objection:
  - Row W9-008 device_notes holds 'Quote RP and argue from the third person.', an order addressed to a writer, and before it an untiered witness sentence, 'RP and SBLGNT have a 3sg future verb of inheriting ... the WEB has 'I will give him these things' (a 1sg subject and a 3sg object).' (s3_check.py lex NOTIER). Strategy §8 rule 3 asks a tier word on every witness reading.
  - Both sentences are the disclosure_line of rev_web_departures.v1.json at Rev.21.7, byte for byte (s6_build.py: True).
  - The WEB words are verbatim (Rev_web_clean.txt, 21:7 line: found True) but stand in straight single quotes with no web: ref; run_validator_suite.py web_quotes flags them a6_web_wording_without_the_convention. The row does what the order asks: it quotes Rev_rp.txt Rev.21.7 Ὁ νικῶν κληρονομήσει ταῦτα and argues from the third person.
disposition: for_fable_end_review
reason: The tier part of this finding is cured by correction 17 (see L1-W9-004). What remains goes to the end review. The copied line equals the disclosure_line of rev_web_departures.v1.json byte for byte (re-measured), and no binding of the three pinned phase-0 rulings that I searched (T1B writer_brief_rules, T3B and FXB writer_brief_bindings) speaks of that line, so whether a writer was ordered to copy it whole is unknown to this lane. The copied line of W9-008 ends with 'Quote RP and argue from the third person.', an order to a writer standing in a row's prose, and holds five WEB words in straight single quotes without a web: ref (the suite's a6 triage flag). Strongest reason to have dropped the order sentence now: it tells a reader nothing about the text. Reason against, which prevails: it is part of a pinned line that other rows of the book may carry in the same form, so the decision belongs to one sweep over the book.

finding: L2-W9-007
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - Three sentences of boundary_rationale state a grammatical person under the tier word EXTRACTED alone: the onset sentence ('the speech turns to the speaker's own person', on rp:Rev.21.5:10 (V-PAI-1S)), 'In 21:6 the speaker names himself' (on rp:Rev.21.6:3 (V-2RAI-1S)) and 'He goes on in his own person' (on rp:Rev.21.6:17 (V-FAI-1S)). The same holds for the 21:6 signal sentence of device_notes and for boundary_evidence_refs[2]. Rule 3 of section 8 makes a person label a reading of the bytes, INFERRED; W9-007 states the same turn at 21:5 with INFERRED, and this row does so at 21:7.
  - The layer supports the labels at tier REPORTED (src A:REV.csv, C:TEGMC), which is below EXTRACTED. At 21:6 the person is the very point where the witnesses part: Rev_rp.txt Rev.21.6 has Γέγονα (first singular), Rev_sbl.txt Rev.21.6 has ⸂Γέγοναν, word row sbl:Rev.21.6:3 (V- 3XAI-P--), third plural (tier REPORTED, src B:87-Re-morphgnt.txt); the row discloses that wording. The row may stand; the correction adds one sentence that gives the person labels their own tier.
disposition: correction
reason: Upheld. Three sentences of W9-008's rationale state a grammatical person (the speaker's own person at 21:5 and twice at 21:6) under the tier word EXTRACTED, which there covers only the slicing of the quotation. §8 rule 3 makes a person label a reading of the bytes, INFERRED; W9-007 gives the same turn at 21:5 with INFERRED. Strongest point the other way: the layer now reports the labels (rp:Rev.21.5:10 V-PAI-1S, rp:Rev.21.6:3 V-2RAI-1S, rp:Rev.21.6:17 V-FAI-1S), so one might write REPORTED. I keep rule 3's word, because the strategy fixes it and a row may not raise a tier. It matters at 21:6, where the witnesses part in the very verb: SBLGNT's is third plural (sbl:Rev.21.6:3). L2's one added sentence is installed as written.

finding: L2-W9-008
by: L2
kind: CONCERN
field: device_notes
objection:
  - device_notes carries, byte for byte, the disclosure_line of rev_web_departures.v1.json for Rev.21.7 (s03_analyze.py G: verbatim True): a witness reading (a third-singular future verb in RP and SBLGNT) and a WEB wording with no tier word, followed by the file's instruction sentence 'Quote RP and argue from the third person.', which reads in the row as an order to its writer. Rule 3 of section 8 asks a tier word on every witness reading.
  - The layer supports the reading: rp:Rev.21.7:2 (V-FAI-3S) and its twin sbl:Rev.21.7:2 (V- 3FAI-S--) (tier REPORTED on both sides), lemma row G2816, TBESG gloss 'to inherit' (REPORTED); Rev_rp.txt Rev.21.7 opens Ὁ νικῶν κληρονομήσει ταῦτα. The correction adds one sentence naming the source and its tier and leaves the copied line untouched.
  - run_validator_suite.py, member web_quotes, flags the WEB words 'I will give him these' in this field as a6_web_wording_without_the_convention (five or more WEB words owe curly double quotes and an in-field web: ref). The words stand inside the copied line. The flag is a question for the BOSS; the correction does not touch the copied line, and the same question arises wherever a row carries a disclosure line whole.
disposition: correction
reason: Upheld, and its form of remedy is the one installed: leave the copied 21:7 line whole and state its source and tier after it, with one more sentence giving the person and number labels their own tier (INFERRED). The reading holds on the layer (rp:Rev.21.7:2 V-FAI-3S with twin sbl:Rev.21.7:2, REPORTED). Strongest point the other way is L2O's edit of the WEB words inside the line; see L2-W9-005 for why the line is left whole. The order sentence that ends the line goes to the end review under L1F-W9-010.

finding: L2O-W9-003
by: L2O
kind: CONCERN
field: device_notes
objection:
  - W9-008 device_notes: the departure sentence on 21:7 states the RP, SBLGNT and WEB readings with no tier word (§8 rule 3; C9), and ends on an instruction copied from the disclosure_line of rev_web_departures.v1.json Rev.21.7 (EXTRACTED, that file).
  - run_validator_suite.py on work/W9_rows.jsonl: web_quotes flag a6_web_wording_without_the_convention at [7].device_notes on the WEB words of Rev_web_clean.txt Rev.21.7.
  - The grammar holds on the layer: κληρονομήσει (rp:Rev.21.7) V-FAI-3S with an agreeing SBLGNT twin (REPORTED); see layer_recheck.
disposition: correction
reason: Upheld as to the missing tier word; a different remedy is installed, for the reason given under L2O-W9-002: the 21:7 line is a byte-for-byte copy of rev_web_departures.v1.json, so it is left whole and its tiers are stated after it (correction 17). Strongest point for L2O's edit: it clears the a6 triage flag at once. The delimiter question and the order sentence go to the end review under L1F-W9-010.

finding: L2O-W9-004
by: L2O
kind: CONCERN
field: device_notes
objection:
  - run_validator_suite.py on work/W9_rows.jsonl: web_quotes flag e15b at [7].device_notes: a Greek speaker signal sliced from Rev_rp.txt Rev.21.5 stands inside curly double quotes, which the campaign keeps for WEB English; Greek is spliced bare. The bytes collate (byte tier, s4_measure.py); only the delimiters change.
disposition: for_fable_end_review
reason: Not corrected; sent to the end review. The Greek speaker signal stands inside curly double quotes in W9-008 device_notes, which the suite's web_quotes member keeps for WEB English (an e15b triage flag, seen in my own suite run; the suite's hard status is GREEN). The bytes collate to Rev_rp.txt and no fact changes, so under OW-40 this is a wording finding. Strongest reason to have corrected it now: the fix is mechanical, and L1 and L2O ask for it alike. Reason against, which prevails: convention C3 asks for a quotation in the speaker warrant, the writer brief is not pinned to this lane, and I cannot tell whether these quote marks were ordered for speaker signals; taking them out could break a check that I cannot see. What would settle it: the writer brief's rule for speaker signals, or the C3 check's code.

finding: L2O-W9-005
by: L2O
kind: CONCERN
field: device_notes
objection:
  - run_validator_suite.py on work/W9_rows.jsonl: web_quotes flag e15b at [7].device_notes: a Greek speaker signal sliced from Rev_rp.txt Rev.21.5 stands inside curly double quotes, which the campaign keeps for WEB English; Greek is spliced bare. The bytes collate (byte tier, s4_measure.py); only the delimiters change.
disposition: for_fable_end_review
reason: Not corrected; sent to the end review. The Greek speaker signal stands inside curly double quotes in W9-008 device_notes, which the suite's web_quotes member keeps for WEB English (an e15b triage flag, seen in my own suite run; the suite's hard status is GREEN). The bytes collate to Rev_rp.txt and no fact changes, so under OW-40 this is a wording finding. Strongest reason to have corrected it now: the fix is mechanical, and L1 and L2O ask for it alike. Reason against, which prevails: convention C3 asks for a quotation in the speaker warrant, the writer brief is not pinned to this lane, and I cannot tell whether these quote marks were ordered for speaker signals; taking them out could break a check that I cannot see. What would settle it: the writer brief's rule for speaker signals, or the C3 check's code.

finding: L2O-W9-006
by: L2O
kind: CONCERN
field: device_notes
objection:
  - run_validator_suite.py on work/W9_rows.jsonl: web_quotes flag e15b at [7].device_notes: a Greek speaker signal sliced from Rev_rp.txt Rev.21.6 stands inside curly double quotes, which the campaign keeps for WEB English; Greek is spliced bare. The bytes collate (byte tier, s4_measure.py); only the delimiters change.
disposition: for_fable_end_review
reason: Not corrected; sent to the end review. The Greek speaker signal stands inside curly double quotes in W9-008 device_notes, which the suite's web_quotes member keeps for WEB English (an e15b triage flag, seen in my own suite run; the suite's hard status is GREEN). The bytes collate to Rev_rp.txt and no fact changes, so under OW-40 this is a wording finding. Strongest reason to have corrected it now: the fix is mechanical, and L1 and L2O ask for it alike. Reason against, which prevails: convention C3 asks for a quotation in the speaker warrant, the writer brief is not pinned to this lane, and I cannot tell whether these quote marks were ordered for speaker signals; taking them out could break a check that I cannot see. What would settle it: the writer brief's rule for speaker signals, or the C3 check's code.

finding: L2O-W9-007
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - book_strategy_Rev.md §7 (line 268) lists 21:5-21:8 among the expected low-confidence regions: a fact of the file, EXTRACTED under §8 rule 3, while the row's sentence carries only INFERRED, which covers its second clause (the unnamed speaker of the formulae in 21:5 and 21:6).
disposition: correction
reason: Upheld. The sentence says that book_strategy_Rev.md lists 21:5-21:8 among its low-confidence regions, and closes on INFERRED alone. The listing is a fact of the file: line 268 stands under the heading '§7 Expected low-confidence regions' and names 21:5-21:8 (re-measured). Under §8 rule 3 that is EXTRACTED; INFERRED fits only the second clause, that the speaker of the formulae in 21:5 and 21:6 is not named. Strongest point the other way: a weaker tier word than the evidence supports misleads no one into over-trust; but rule 3 asks for the true tier, and a sentence with two claims needs each one tiered. L2O's insertion is installed as written.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W9-007
verses: Rev.21.5-Rev.21.8
finding: boundary_rationale: person labels at 21:5 and 21:6 under EXTRACTED (L2 files L2-W9-007; L2O records HOLDS and files nothing)
what: DISAGREEMENT
ruling: upheld
reason: The grammar holds for both (rp:Rev.21.5:10 V-PAI-1S, rp:Rev.21.6:3 V-2RAI-1S, rp:Rev.21.6:17 V-FAI-1S; REPORTED). L2's finding is about the tier word, not the grammar, and is upheld (correction 14). sbl:Rev.21.6:3 is V- 3XAI-P--: the witnesses differ in wording there, which is a textual difference and not a parse disagreement.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W9-007
verses: Rev.21.5-Rev.21.8
finding: boundary_rationale: 'lists 21:5-21:8 among its low-confidence regions' under INFERRED (L2O files L2O-W9-007; L2 files nothing)
what: DISAGREEMENT
ruling: upheld
reason: No layer row bears on it; the fact is in book_strategy_Rev.md line 268 under the §7 heading (re-measured). Upheld (correction 15).

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2-W9-008
  - L2O-W9-003
verses: Rev.21.5-Rev.21.8
finding: device_notes: the untiered 21:7 departure line (L2: append; L2O: rewrite inside the line)
what: DISAGREEMENT
ruling: upheld
reason: Both read rp:Rev.21.7:2 V-FAI-3S and sbl:Rev.21.7:2 V- 3FAI-S-- alike. Both findings are upheld; L2's form of remedy is installed (correction 17) and L2O's edit goes to the end review.

## A point the first judge settled between the two Greek reviewers
finding_id: []
verses: Rev.21.5-Rev.21.8
finding: two claims resting on 21:9 and on 19:9 (L2: UNAVAILABLE)
what: DISAGREEMENT
ruling: upheld
reason: 19:9 and 21:9 lie outside the part's extract, so the layer has no row for them; L2's UNAVAILABLE is right and nothing is filled from memory. The witness bytes were tested instead: the first four words of Rev_rp.txt 19:9 equal words 11-14 of 21:5, end punctuation apart. L2O recorded neither claim.
