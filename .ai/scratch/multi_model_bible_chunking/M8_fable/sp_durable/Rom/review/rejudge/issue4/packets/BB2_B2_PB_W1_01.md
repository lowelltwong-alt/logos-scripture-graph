# Part ruling PB_W1, whole (1 of 1)

## attempt_id
rom_review_pbb_a_a1

## execution_id
rom_review_pbb_a_a1#e1

## book
Rom

## lane
PB

## part
W1

## model_ordered
a-model

## rows_file
path: Rom/writer/W1_rows.jsonl
sha256: 35dd84fd1238c6f9c71e7cd9d0c5c414a3d204be8e0215e144b4dab25f023f5f

## lens_inputs
lane: L1
path: Rom/review/landed/lens_L1_W1.json
sha256: c5a81613f69f238e4d447fa229eec32af24f30808259d69c320d6923492f7151

lane: L2
path: Rom/review/landed/lens_L2_W1.json
sha256: d5e50debe8d9062483cddff428ea7f37a6ee293466b8d8f4806fb72e6336ba41


## verdict
FIXUP

## rulings
finding_id: L1-W1-001
lane: L1
disposition: fixup_order
ref: FX-W1-03
reason: Class T (T-mix): the sentence joins an inventory fact (the travel formula's two hits) to a reading (the wish straddles the 1:12/1:13 seam) under one (EXTRACTED). The lens's split keeps every word and tiers the reading INFERRED; its old string occurs once in W1-002.boundary_rationale (s03). Folded into the part's fix-up because the verdict is FIXUP.

finding_id: L1-W1-002
lane: L1
disposition: fixup_order
ref: FX-W1-04
reason: Class R (R-5, R-3, R-4): W1-003.device_notes says the divided readings 'belong to their traditions' and names none (ctx by s05). The clause claims a step not taken; R-3's UNAVAILABLE statement replaces it and the description beyond the strategy's words is tiered ASSUMED or dropped. No reading is adjudicated.

finding_id: L1-W1-003
lane: L1
disposition: for_end_review
ref: null
reason: Wording only (OW-40): 'in this part' names the same verses as 1:1-2:16 and changes no fact.

finding_id: L1-W1-004
lane: L1
disposition: for_end_review
ref: null
reason: Wording only (OW-40): 'the only doxology in this part' against 'in 1:1-2:16'; no fact changes.

finding_id: L1-W1-005
lane: L1
disposition: fixup_order
ref: FX-W1-06
reason: Class S6-a: section 7 governs, so a row may end on the 1:25 doxology and the 1:25/1:26 seam stands; no span changes. S6-a asks the row to say that the doxology closes a row and no parent. W1-005 says only that it reads section 2's phrase as 'not a parent closure'; the fix-up installs the plain statement. W1-005 is medium, not high, and states both sides of its opening edge (rationale read whole).

finding_id: L1-W1-006
lane: L1
disposition: fixup_order
ref: FX-W1-07
reason: Class R (R-1, R-3, R-4, R-5): W1-006.device_notes says the readings of 1:26-1:27 'are attributed to their traditions' and names none (ctx by s05). 1:26-27 is on section 8 rule 7's list. The fix-up installs R-1 and R-3 and tiers the description ASSUMED or drops it. No reading is adjudicated and none moves a seam.

finding_id: L1-W1-007
lane: L1
disposition: for_end_review
ref: null
reason: Wording (OW-40): the sentence is true as written (SBLGNT prints the quoted words at a sign site) and the one token that differs at 1:27 is disclosed in device_notes. Measured: the punctuation-stripped NFC token diff of 1:27 has one replace, token 4 (s05 diff).

finding_id: L1-W1-008
lane: L1
disposition: fixup_order
ref: FX-W1-01
reason: Class T (T-c, T-mix): 'since 2:4 is a question (EXTRACTED)' rests on RP's question mark alone. Measured: RP prints ';' at the end of 2:3 and 2:4 and nowhere else in 1:1-2:16 (s05 has/ends). The mark is a surface form (MEASURED); that the verse is a question, and that section 2's ruling bars a seam there, are readings (INFERRED). The lens's longer rewrite adds claims this lane did not need; the tier is fixed inside the merged row's rewrite.

finding_id: L1-W1-009
lane: L1
disposition: for_end_review
ref: null
reason: Wording (OW-40): 'the change of addressee' against 'the end of the second-person singular address'. The sentence it stands in is rewritten by FX-W1-01 in any case.

finding_id: L1-W1-010
lane: L1
disposition: for_end_review
ref: null
reason: Wording only (OW-40): 'at no other verse of this part' against 'of 1:1-2:16'; the measured fact stands (RP ';' only at 2:3 and 2:4 in 1:1-2:16, s05).

finding_id: L1-W1-011
lane: L1
disposition: fixup_order
ref: FX-W1-01
reason: Class C1 (C1-R6): W1-009 opens at 2:6, whose head depends on 2:5. Measured: RP 2:5 ends on a comma (U+002C) and 2:6 opens ὃς ἀποδώσει (s05 ends); the class ruling measured the same two facts. No section 7 disposition names a 2:5/2:6 seam (the W1 targets copied in the brief name P04 as a parent only). The remedy moves a seam and needs a writer: W1-008 and W1-009 become one row 2:1-2:11.

finding_id: L1-W1-012
lane: L1
disposition: fixup_order
ref: FX-W1-02
reason: Byte defect confirmed. Measured (s05 tok sbl 2.16 with code points): tokens 1-2 are one sign span (U+2E02 ... U+2E03) that closes before the verb, and token 3, the verb, opens with the single-word sign U+2E00. 'Inside a sign span' is false. Ruled with L2-W1-010; the shorter replacement is installed.

finding_id: L2-W1-001
lane: L2
disposition: fixup_order
ref: FX-W1-10
reason: The bar on crossing a parent seam is real, but the pointer under (EXTRACTED) is wrong: section 5 as copied in the brief is the parent table and its grade key and states no bar, while section 8 rule 1, copied whole, states it. The lens points to section 6, which this lane cannot see; section 8 rule 1 is the pointer this lane has read, so that is installed.

finding_id: L2-W1-002
lane: L2
disposition: fixup_order
ref: FX-W1-03
reason: Class T (T-c, T-mix): the evidence-ref entry for 1:16 tiers 'opens a general claim' EXTRACTED; the quotation is extracted, the function is a reading, and the row's own rationale tiers it INFERRED (read). An unsplit entry takes the lowest tier.

finding_id: L2-W1-003
lane: L2
disposition: fixup_order
ref: FX-W1-04
reason: The pronoun census is true in its surface terms (T-a), but the row that opens at 1:16 leaves out the counter-evidence its sibling W1-002 states: the verb heading 1:16 is first person singular. Re-read from the extract: line 1103 (rom_parsing.v1.jsonl line 239, RP, code V-PNI-1S, tier REPORTED) and line 1124 (line 7449, SBLGNT twin, tier REPORTED); the twins agree on person and number. A both-sides statement of the onset needs it; the fix-up adds the clause at INFERRED, as W1-002 has it.

finding_id: L2-W1-004
lane: L2
disposition: fixup_order
ref: FX-W1-04
reason: Class T (T-c, T-mix): 'the revealing verb with a new subject' at 1:18 is tiered EXTRACTED in the evidence ref and INFERRED in the row's own rationale (read). The subject change is a reading.

finding_id: L2-W1-005
lane: L2
disposition: fixup_order
ref: FX-W1-05
reason: Class T (T-c, T-mix): the same entry for 1:18 in W1-004, tiered EXTRACTED; the row's rationale tiers the reading INFERRED.

finding_id: L2-W1-006
lane: L2
disposition: for_end_review
ref: null
reason: Wording (OW-40), ruled with L1-W1-007. Measured: 1:27 differs in one token, token 4, a spelling (s05 diff); the row already says the witnesses spell that word differently. The word 'also' suggests a second difference that does not exist, but no stated fact is false.

finding_id: L2-W1-007
lane: L2
disposition: fixup_order
ref: FX-W1-08
reason: Class T (T-c): a grammatical label ('second person singular') stands under (EXTRACTED) in the 2:1 evidence ref of W1-007; the row's rationale tiers it INFERRED. Dropping the label keeps the entry's EXTRACTED true of the inventory hit.

finding_id: L2-W1-008
lane: L2
disposition: fixup_order
ref: FX-W1-01
reason: Class T (T-c): two grammatical labels stand under (EXTRACTED) in W1-008's evidence refs (2:1 'second person singular', 2:6 'in the third person'). Both entries are rewritten when the row is merged; the order carries the tier rule.

finding_id: L2-W1-009
lane: L2
disposition: fixup_order
ref: FX-W1-01
reason: Class T (T-c): 'in the third person' under (EXTRACTED) in W1-009's 2:6 evidence ref. The row is merged into 2:1-2:11 by FX-W1-01, where 2:6 becomes interior; the order carries the tier rule.

finding_id: L2-W1-010
lane: L2
disposition: fixup_order
ref: FX-W1-02
reason: Byte defect confirmed, with L1-W1-012 (same measurement). The lens's replacement 'at a single-word sign' says exactly what the bytes show.

finding_id: L2-W1-011
lane: L2
disposition: for_end_review
ref: null
reason: The row's disclosure ('a different accent') is true of the bytes: RP κρινεῖ against SBLGNT ⸀κρίνει (s05 tok). What the accent means for tense rests on two unharmonised parsing schemes (lexical rule 5), each REPORTED, and no seam rests on it.

finding_id: L2-W1-012
lane: L2
disposition: fixup_order
ref: FX-W1-02
reason: Class T (T-c, T-mix): 'named addressee in the second person singular' at 2:17 under (EXTRACTED) in W1-010's evidence ref; the row's rationale tiers it INFERRED.

finding_id: PB-W1-001
lane: PB
disposition: fixup_order
ref: FX-W1-02
reason: Found in the bytes by this lane (class R, R-5 and R-4, scope all rows): W1-010.device_notes says the readings of the 2:14-2:15 parenthesis 'are attributed to their traditions' and names none; neither lens filed it.

finding_id: PB-W1-002
lane: PB
disposition: fixup_order
ref: FX-W1-01
reason: Found in the bytes by this lane (class R, R-4): W1-008.device_notes describes who the addressee of 2:1-2:5 is as 'divided among readers' with three candidates under (INFERRED). The description goes beyond the strategy's words and rests on unstaged knowledge: ASSUMED, or dropped.

finding_id: PB-W1-003
lane: PB
disposition: for_end_review
ref: null
reason: Class T residue seen while reading every rationale: sentences that join a quotation or formula hit to a reading verb under one (EXTRACTED), which neither lens filed.


## corrections_in_order
(none)

## expected_rows_sha256_after
null

## fixup_orders
id: FX-W1-01
row_id: W1-008
- fields:
  - span
  - boundary_rationale
  - boundary_evidence_refs
  - strongest_rejected_alternative
  - observed_substrate_signals
  - device_notes
  - confidence
order: Merge W1-008 and W1-009 into one row with span Rom.2.1-Rom.2.11 and remove the seam 2:5/2:6; W1-010 keeps its span Rom.2.12-Rom.2.16. Rewrite the merged row's fields from the bytes: the onset is the parent seam 1:32/2:1 as W1-008 has it; 2:5/2:6 is disclosed as an interior turn (the second-person singular pronouns stop after 2:5, MEASURED; the relative clause of 2:6 continues the sentence, INFERRED); the close is 2:11 as W1-009 has it. Carry these tier rules into the rewrite: the RP question marks at 2:3 and 2:4 are MEASURED as marks, and 'is a question' and the application of section 2's ruling are INFERRED; a person label ('second person singular', 'in the third person') is INFERRED or is dropped from an entry tiered EXTRACTED; the sentence on who the addressee is ('divided among readers') is tiered ASSUMED or dropped (class R, R-4). Do not claim a listed closure at 1:32 that is not there (C1-R1). Confidence no higher than medium_low unless the rewrite shows why.
- exact_spans:
  - Rom.2.1-Rom.2.5
  - Rom.2.6-Rom.2.11
  - A row ending at 2:4 is barred by §2 ruling 1, since 2:4 is a question (EXTRACTED)
  - §2's ruling that a question never closes a row keeps both questions inside this row (EXTRACTED)
  - rp:Rom.2.1 [WARRANT-onset:near] APOSTROPHE formula o_anthrope with second person singular: Διὸ ἀναπολόγητος εἶ, ὦ ἄνθρωπε (EXTRACTED)
  - rp:Rom.2.6 [WARRANT-close:far] general rule in the third person: ὃς ἀποδώσει ἑκάστῳ (EXTRACTED)
  - rp:Rom.2.6 [WARRANT-onset:near] the rule of recompense in the third person: ὃς ἀποδώσει ἑκάστῳ κατὰ τὰ ἔργα αὐτοῦ (EXTRACTED)
  - is divided among readers, and this row decides nothing it cannot measure (INFERRED)
fact: RP 2:5 ends on a comma and 2:6 opens with a relative pronoun whose antecedent is the last noun of 2:5, so a row opening at 2:6 opens inside a sentence (C1-R6); no section 7 disposition names that seam.
verse: 2:6
- from_findings:
  - L1-W1-011
  - L1-W1-008
  - L2-W1-008
  - L2-W1-009
  - PB-W1-002

id: FX-W1-02
row_id: W1-010
- fields:
  - device_notes
  - boundary_evidence_refs
order: (a) In device_notes replace the first exact span with: with a different accent at a single-word sign (EXTRACTED). (b) In boundary_evidence_refs, in the entry given as the second exact span, change the tier word (EXTRACTED) to (INFERRED) and change nothing else. (c) In device_notes, in the sentence holding the third exact span, remove the attribution claim and state instead that the traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE); tier the description of the two readings ASSUMED or drop it (R-4); keep 'none moves a seam'.
- exact_spans:
  - with a different accent inside a sign span (EXTRACTED)
  - rp:Rom.2.17 [WARRANT-close:far] named addressee in the second person singular: Ἴδε σὺ Ἰουδαῖος ἐπονομάζῃ (EXTRACTED)
  - that are attributed to their traditions and not adjudicated (INFERRED)
fact: In SBLGNT 2:16 the sign span covers tokens 1-2 and closes before the verb; the verb carries its own single-word sign. A person label is INFERRED (T-c). No tradition is named and no reception source is staged (R-3, R-5).
verse: 2:16
- from_findings:
  - L1-W1-012
  - L2-W1-010
  - L2-W1-012
  - PB-W1-001

id: FX-W1-03
row_id: W1-002
- fields:
  - boundary_rationale
  - boundary_evidence_refs
order: (a) In boundary_rationale replace the first exact span with:  (EXTRACTED), so the travel wish straddles the 1:12/1:13 seam that the DISCLOSURE formula offers (INFERRED) [the replacement begins with one space, so the formula hits keep (EXTRACTED) and the reading takes (INFERRED)]. (b) In boundary_evidence_refs, in the entry given as the second exact span, change the tier word (EXTRACTED) to (INFERRED) and change nothing else.
- exact_spans:
  - , so the travel wish straddles the 1:12/1:13 seam that the DISCLOSURE formula offers (EXTRACTED)
  - rp:Rom.1.16 [WARRANT-close:far] gar with the gospel stem opens a general claim: Οὐ γὰρ ἐπαισχύνομαι (EXTRACTED)
fact: The travel formula's hits at 1:10 and 1:13 are inventory facts; that the wish straddles a seam, and that 1:16 opens a general claim, are readings (class T).
verse: 1:13
- from_findings:
  - L1-W1-001
  - L2-W1-002

id: FX-W1-04
row_id: W1-003
- fields:
  - boundary_rationale
  - boundary_evidence_refs
  - device_notes
order: (a) In boundary_rationale replace the first exact span with: against five verses with one in 1:8-1:15 (MEASURED), though the verb that opens 1:16 is itself first person singular (INFERRED). (b) In boundary_evidence_refs, in the entry given as the second exact span, change the tier word (EXTRACTED) to (INFERRED) and change nothing else. (c) In device_notes, in the sentence holding the third exact span, remove the attribution claim and state instead that the traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE); tier the description of the readings ASSUMED or drop it (R-4); keep 'none moves a seam'.
- exact_spans:
  - against five verses with one in 1:8-1:15 (MEASURED).
  - rp:Rom.1.18 [WARRANT-close:far] the revealing verb with a new subject: Ἀποκαλύπτεται γὰρ ὀργὴ θεοῦ (EXTRACTED)
  - belong to their traditions and are reported, not decided (INFERRED)
fact: The verb that heads 1:16 is first person singular in both editions' parses (extract lines 1103 and 1124, tier REPORTED), so the first-person voice continues across 1:15/1:16 in the verb. A subject-change label is INFERRED (T-c). No tradition is named and no reception source is staged (R-3, R-5).
verse: 1:16
- from_findings:
  - L2-W1-003
  - L2-W1-004
  - L1-W1-002

id: FX-W1-05
row_id: W1-004
- fields:
  - boundary_evidence_refs
order: In the entry given as the exact span, change the tier word (EXTRACTED) to (INFERRED) and change nothing else.
- exact_spans:
  - rp:Rom.1.18 [WARRANT-onset:near] the revealing verb with a new subject: Ἀποκαλύπτεται γὰρ ὀργὴ θεοῦ (EXTRACTED)
fact: The quotation is extracted; 'with a new subject' is a reading (T-c, T-mix).
verse: 1:18
- from_findings:
  - L2-W1-005

id: FX-W1-06
row_id: W1-005
- fields:
  - device_notes
order: Add to device_notes, before the attribution line, the sentence: The doxology of 1:25 closes this row and no parent (INFERRED). Change no span and no other field.
- exact_spans:
  - The tension between §2's 'row-internal' and §7's refrain rows is reported upward, not patched (INFERRED)
fact: Class ruling S6-a: section 7's disposition governs, a row may end on the 1:25 doxology, and such a row says the doxology closes a row and no parent. RP 1:25 ends on the doxology and amen.
verse: 1:25
- from_findings:
  - L1-W1-005

id: FX-W1-07
row_id: W1-006
- fields:
  - device_notes
order: In the sentence holding the exact span: state that the strategy lists 1:26-27 as carrying divided reception (EXTRACTED, strategy section 8 rule 7) and that no reading is adopted; remove the attribution claim and state instead that the traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE); tier the description of the readings ASSUMED, with equal weight and no tradition named, or drop it (R-4); keep 'none moves a seam'.
- exact_spans:
  - are attributed to their traditions and not adjudicated (INFERRED)
fact: No reception source is staged, so no tradition can be named from bytes (class R: R-1, R-3, R-4, R-5).
verse: 1:26
- from_findings:
  - L1-W1-006

id: FX-W1-08
row_id: W1-007
- fields:
  - boundary_evidence_refs
order: In the entry given as the exact span, delete the words ' with second person singular' so that the entry's (EXTRACTED) covers the inventory hit and the quotation only; change nothing else.
- exact_spans:
  - rp:Rom.2.1 [WARRANT-close:far] APOSTROPHE formula o_anthrope with second person singular: Διὸ ἀναπολόγητος εἶ, ὦ ἄνθρωπε (EXTRACTED)
fact: A grammatical label is INFERRED (section 8 rule 8; T-c); the apostrophe formula's hit at 2:1 is the extracted fact.
verse: 2:1
- from_findings:
  - L2-W1-007

id: FX-W1-10
row_id: W1-001
- fields:
  - strongest_rejected_alternative
order: Replace the exact span with: which §8 rule 1 bars (EXTRACTED).
- exact_spans:
  - which §5 bars (EXTRACTED)
fact: Section 8 rule 1 states that rows never straddle a parent seam; section 5 is the parent table and states no bar.
verse: 1:7
- from_findings:
  - L2-W1-001


## dismissed
(none)

## for_end_review
finding_id: L1-W1-003
lane: L1
what: W1-003.boundary_rationale says the revealing verb stands 'nowhere else in this part'; the lens asks for the verse range instead.
why: A part name loses its referent once rows are renumbered book-wide; no fact changes, so it is not a correction or an order.

finding_id: L1-W1-004
lane: L1
what: W1-005.device_notes uses 'this part' for the range 1:1-2:16.
why: Same register question as L1-W1-003.

finding_id: L1-W1-007
lane: L1
what: W1-006.boundary_rationale puts 'SBLGNT reads' the sign-site words straight after '1:27 is a difference verse', which can be read as if those words were the difference; they are the same in RP.
why: Section 8 rule 5 says a sign site is not a difference; the row states no false fact, so the clearer wording is an end-review matter. Ruled together with L2-W1-006.

finding_id: L1-W1-009
lane: L1
what: W1-008.strongest_rejected_alternative speaks of a 'change of addressee' at 2:5/2:6 where the pronoun census shows the address ending and no new addressee named.
why: If the merged row keeps the phrase, the end review may prefer the measured wording.

finding_id: L1-W1-010
lane: L1
what: W1-008.boundary_rationale uses 'this part' for the range 1:1-2:16.
why: Same register question as L1-W1-003.

finding_id: L2-W1-006
lane: L2
what: W1-006.device_notes: 'At 1:27 the witnesses also spell the word for the men differently'; the lens asks that the sign-site word be said to be the same in RP.
why: The lens's replacement tiers a token comparison EXTRACTED; a comparison this lane measured is MEASURED, so the exact wording and its tier are for the end review.

finding_id: L2-W1-011
lane: L2
what: Whether W1-010 should carry the REPORTED future/present parses of the 2:16 verb into its disclosure.
why: It is a choice about how much of the lexical layer a row cites, the same for every part; the bytes the row states are right.

finding_id: PB-W1-003
lane: PB
what: Seen in boundary_rationale: W1-002 ('after the prescript has closed on its salutation at 1:7'), W1-003 ('1:15 ends the eagerness statement', 'the citation ends with the verse'), W1-005 ('after 1:23 has closed the exchange clause'), W1-006 ('the row before has closed'), W1-007 ('1:32 ends the third-person catalogue'), W1-010 ('2:16 ends on the day of judgment'), each under (EXTRACTED). T-b tiers a closure or an end INFERRED.
why: The class ruling makes its own check advisory (C8-READING-TIER) and the list here is from reading, not from a sweep; a part-wide tier sweep is better done once for the book than as one part's order (OW-40 sends later tier and wording matters to the end review).


## target_answers
target: 1:1-17 (1:3-4 formula; 1:16-17 thesis; Hab 2:4 form)
- rows:
  - W1-001
  - W1-002
  - W1-003
follows_disposition: True
- evidence:
  - W1-001 spans 1:1-1:7 (P01), so the 1:3-4 formula stays inside the prescript; W1-002 spans 1:8-1:15 and W1-003 1:16-1:17, both inside P02 (spans read by s01).
  - The thesis 1:16-17 is its own row inside P02; W1-002 and W1-003 both record the rival parent seam 1:15/1:16 as queued for MODEL and both stand at medium_low, the grade the disposition expects (rationales read whole).
  - Measured by this lane (s05 diff, punctuation and signs stripped, NFC): RP and SBLGNT have the same tokens at 1:3, and at 1:4 and 1:17 they differ only in the capital letter of one word each (token 13 of 1:4, token 0 of 1:17), no difference of wording. W1-003 holds the relation of the 1:17 quotation to its source as metadata (UNAVAILABLE).
  - FX-W1-04 adds to W1-003 the first-person verb of 1:16 as evidence against its onset; that changes no span and no grade.

target: 1:18-32 (1:26-27); 2:1-3:20 (3:9; 3:10-18 catena)
- rows:
  - W1-004
  - W1-005
  - W1-006
  - W1-007
  - W1-008
  - W1-009
  - W1-010
follows_disposition: True
- evidence:
  - P03's rows open at 1:18, 1:24, 1:26 and 1:28; the handing-over verb form stands at 1:24, 1:26 and 1:28 and at no other verse of 1:18-1:32 (s05 stem), so the rows follow the refrains and the dia touto of 1:26.
  - 1:26-27 is row-internal in W1-006; its divided reception is reported neutrally and moves no seam. The attribution wording is corrected under class R (FX-W1-07); no reading is adjudicated.
  - The 1:25/1:26 row seam stands by class ruling S6-a; W1-006 names the doxology and amen of 1:25 as the closure before its device onset (C1-R3).
  - P04 is tiled by W1-008..W1-010 and no row crosses 1:32/2:1 or 2:16/2:17. The seam 2:5/2:6 inside P04 fails C1-R6 and is removed by FX-W1-01; the disposition names P04 only as a parent, so the answer to the target is unchanged. 3:9 and the 3:10-18 catena lie in part W2.


## verification
claim: all 26 pinned inputs match the brief's digests; line 1 of W6_rows.jsonl matches the digest the brief carries
how: s01_setup.py: sha256 of each file's bytes by exact path
result: confirmed

claim: RP 2:5 ends on a comma and 2:6 opens with the two words quoted in the L1-W1-011 ruling
how: s05_measure.py ends rp 2.5 2.6: 2:5 endchar U+002C; 2:6 first two tokens as quoted, endchar U+00B7
result: confirmed

claim: the verb of SBLGNT 2:16 stands inside a sign span (W1-010.device_notes)
how: s05_measure.py tok sbl 2.16 0:4 cp: token 1 opens with U+2E02, token 2 ends with U+2E03, token 3 (the verb) opens with U+2E00
result: refuted

claim: RP prints a question mark at 2:3 and 2:4 and at no other verse of 1:1-2:16
how: s05_measure.py has rp 1.1 2.16 ';' and ends rp 2.3 2.4 (endchar U+003B at both)
result: confirmed

claim: at 1:27 the two witnesses differ in one token only, token 4
how: s05_measure.py diff 1.27: 35 tokens each, one replace at index 4
result: confirmed

claim: the verb heading 1:16 is first person singular in both editions' parses, tier REPORTED
how: s05_measure.py lex parsing 239 and 7449: extract lines 1103 and 1124 of lex_A.jsonl, product rom_parsing.v1.jsonl, parse codes V-PNI-1S and 'V- 1PMI-S--', each tier REPORTED, twins aligned
result: confirmed

claim: each lens exact_correction string used here occurs exactly once in its row field
how: s03_part.py W1: count of each 'old' in the row's current field value
result: confirmed

claim: every Greek run in every prose field of the ten W1 rows is a substring of a witness verse line, and every quotation with a witness citation is a substring of the cited verse
how: s03_part.py W1: 0 misses
result: confirmed

claim: the near/far tags of boundary_evidence_refs follow N-1 (near = the text before the seam)
how: read of the W1 evidence refs carried in the lens corrections: [WARRANT-onset:far] cites the verse before the row's span and [WARRANT-onset:near] the row's first verse; [WARRANT-close:near] cites the row's last verse and [WARRANT-close:far] the verse after it. The tags are row-relative: the close tags agree with N-1 and the onset tags are its opposite. The prose of the ten rationales uses near and far in N-1's sense (read whole).
result: refuted

claim: section 8 rule 1 states the bar on straddling a parent seam and section 5 does not
how: read of the two sections as copied in the brief
result: confirmed

claim: every Greek-script run in this deliverable is an exact substring of a verse line of Rom_rp.txt or Rom_sbl.txt
how: s06_build.py: 11 Greek runs tested against the two witness files (0 sub-pieces tested where a run joined two quotations across punctuation); every Greek string entered through a copy placeholder from the rows, a lens file or a witness line, none was typed
result: confirmed


## unresolved_uncertainty
what: The onset tags of boundary_evidence_refs are written in the row-relative sense, opposite to N-1; this ruling orders no tag change.
why_it_matters: The class ruling makes the tag sweep the orchestrator's byte work over every row at once; a fix-up writer for W1 should write new or rewritten tags in whichever sense that sweep fixes.

what: Of each lens deliverable this lane read whole the findings, the summary, the target answers and the unresolved uncertainty; the rows_checked, tool_runs and lexical_lines_cited sections were rendered to work files and not read, because the lane's context could not hold them.
why_it_matters: The brief says READ whole. A note a lens left only in rows_checked was not weighed here.

what: Of each row this lane read boundary_rationale whole and, in device_notes and strongest_rejected_alternative, the sentences a keyword scan returned (tradition, attribution, divided, UNAVAILABLE, ASSUMED, REPORTED, plan, parent seam); boundary_evidence_refs and observed_substrate_signals were checked by script for Greek and quotation exactness and read only where a finding cited them.
why_it_matters: A defect that lives only in an unread sentence of those fields is not ruled here.

what: W1-008 rests the placing of 2:3-2:4 inside its row on RP question marks, which are edition punctuation.
why_it_matters: No seam is placed by it, and the merged row 2:1-2:11 no longer needs the argument; if the end review treats edition punctuation as evidence that decides nothing, the sentence should say so.

what: The merged row 2:1-2:11 has 11 verses; section 6's granularity rule is not among this lane's inputs.
why_it_matters: If section 6 sets a ceiling below 11 verses the fix-up writer must report the conflict upward rather than re-cut inside the sentence of 2:5-2:10.


## e19_selfreport
I ran no listing and no glob. Every file was opened by its exact path from the brief or by a path this lane wrote under its own OUT; no tool call named a directory or carried a wildcard.

## limit
one BOSS ruling on one part; candidate-only, non-authorizing research
