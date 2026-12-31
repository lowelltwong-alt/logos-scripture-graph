# W6-001, 11:15-11:19: what the first judge decided on this row

finding: L1-W6-001
by: L1
kind: DEFECT
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.11.14 reads in full: Ἡ οὐαὶ ἡ δευτέρα ἀπῆλθεν· ἡ οὐαὶ ἡ τρίτη, ἰδού, ἔρχεται ταχύ.
  - s7_pos.py: RP 11:14 ends on the WOE_DEPARTED notice = False; the notice opens the verse and the verse ends on the third-woe announcement
  - rev_device_inventory.json formulae woe_apelthen: positions_rp Rev.11.14 = sentence_start (s6_more.py)
disposition: correction
reason: Rev_rp.txt Rev.11.14 is 61 characters long and the WOE_DEPARTED notice the row quotes stands at offset 0 of it; the verse ends on the announcement of the third woe (asserted by work/s06_build.py; rev_device_inventory.json formulae woe_apelthen gives Rev.11.14 as sentence_start). The row says that verse 'ends on the notice'. The bytes refute that, so the far side of the onset seam 11:14/11:15 was described wrongly. The seam does not move: the trumpet formula still opens 11:15. L1's text is the one installed (correction 1) because it also says what does end the verse, which is the fact a reader of the onset warrant needs.

finding: L1-W6-002
by: L1
kind: CONCERN
field: boundary_evidence_refs
objection:
  - boundary_evidence_refs[1] says the notice 'closes the verse before'; Rev_rp.txt Rev.11.14 ends on ἡ οὐαὶ ἡ τρίτη, ἰδού, ἔρχεται ταχύ, not on the notice (s7_pos.py)
  - the same position error stands in boundary_rationale (finding L1-W6-001); if 'closes' means 'closes P19', the entry does not say so
disposition: correction
reason: Entry 1 of boundary_evidence_refs says the notice 'closes the verse before'. In Rev_rp.txt the notice is the first 24 characters of Rev.11.14 and the verse closes on the third-woe announcement. The strategy (line 243) does say the woe notices close the parents P17 and P19, but the entry speaks of the verse, not the parent, and as a position claim it is false. L1's replacement list is installed whole (correction 4); only entry 1 changes.

finding: L1-W6-003
by: L1
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - book_strategy_Rev.md headings: §1 at line 5, §2 'Device matrix' at line 30, §3 at line 102 (Grep of the pinned file)
  - the rule that transition verses are argued from both sides stands at line 12, item 2 of §1 ('Which way each verse inside them faces is a row question, argued from both sides (§7)'), and at line 243 in §7 ('11:19 is argued from both sides inside P20'); no 'both sides' line falls in lines 30-101 (§2)
disposition: correction
reason: The row cites section 2 of book_strategy_Rev.md for the rule that transition verses are argued from both sides. My scan of the file (work/s03_measure.py) finds the words 'both sides' at line 12, which is item 2 of section 1 (lines 5 to 29), and at line 243 in section 7; section 2 runs from line 30 to line 101 and holds no such line. A wrong section number under EXTRACTED misstates what the file says, which is a fact and not a matter of wording, so it is corrected.

finding: L1F-W6-001
by: L1F
kind: DEFECT
field: boundary_rationale
objection:
  - Row sentence: 'The verse before it ends on the notice <quotation> (rp:Rev.11.14), which rev_device_inventory.json lists as WOE_DEPARTED'. work/s4.py (inputs: Rev_rp.txt, Rev_sbl.txt, rev_web_departures.v1.json, private rows copy): in Rev_rp.txt Rev.11.14 the 24-character notice the row quotes stands at offset 0 of the 61-character verse line, with 37 characters after it; the verse does not end on it (MEASURED).
  - work/s4.py (inputs: Rev_rp.txt, Rev_sbl.txt, rev_web_departures.v1.json, private rows copy): the announcement of the third woe that the row itself quotes in device_notes from rp:Rev.11.14 starts at offset 26 and is what ends the verse (MEASURED). The words standing directly before the trumpet formula of 11:15 are therefore that announcement, not the WOE_DEPARTED notice.
  - Form consequence: the far side of the onset seam 11:14/11:15 is a verse that opens with a closing-family notice and ends with a forward-pointing announcement; the row's warrant describes the position of the closing device wrongly, although its device_notes carries the right bytes.
disposition: correction
reason: Rev_rp.txt Rev.11.14 is 61 characters long and the WOE_DEPARTED notice the row quotes stands at offset 0 of it; the verse ends on the announcement of the third woe (asserted by work/s06_build.py; rev_device_inventory.json formulae woe_apelthen gives Rev.11.14 as sentence_start). The row says that verse 'ends on the notice'. The bytes refute that, so the far side of the onset seam 11:14/11:15 was described wrongly. The seam does not move: the trumpet formula still opens 11:15. This lens's one-phrase remedy is contained in the installed text (correction 1, L1's wording), which adds the verse's true ending.

finding: L1F-W6-002
by: L1F
kind: CONCERN
field: boundary_evidence_refs
objection:
  - Entry index 1 ('rp:Rev.11.14 [WARRANT-onset:far] the WOE_DEPARTED notice ... closes the verse before, in Rev_rp.txt (EXTRACTED)') can be read as a position claim. work/s4.py (inputs: Rev_rp.txt, Rev_sbl.txt, rev_web_departures.v1.json, private rows copy): the notice stands at offset 0 of Rev_rp.txt Rev.11.14 and the verse closes on the third-woe announcement (MEASURED). The same position error as L1F-W6-001.
disposition: correction
reason: Entry 1 of boundary_evidence_refs says the notice 'closes the verse before'. In Rev_rp.txt the notice is the first 24 characters of Rev.11.14 and the verse closes on the third-woe announcement. The strategy (line 243) does say the woe notices close the parents P17 and P19, but the entry speaks of the verse, not the parent, and as a position claim it is false. L1F gave the one-phrase remedy without a list; correction 4 makes that change in entry 1 and adds what ends the verse.

finding: L2-W6-001
by: L2
kind: DEFECT
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.11.14: the quoted notice 'Ἡ οὐαὶ ἡ δευτέρα ἀπῆλθεν' stands at character offset 0 of the verse (61 characters long); the verse ends on 'ἔρχεται ταχύ' (s3_check.py greek: '11.14 offset of notice 0 len 61'). The row says the verse 'ends on the notice'.
  - The same position claim stands in boundary_evidence_refs[1] ('closes the verse before'); book_strategy_Rev.md section 5 row P20 says 'near: WOE_DEPARTED at 11:14' without a position.
disposition: correction
reason: Rev_rp.txt Rev.11.14 is 61 characters long and the WOE_DEPARTED notice the row quotes stands at offset 0 of it; the verse ends on the announcement of the third woe (asserted by work/s06_build.py; rev_device_inventory.json formulae woe_apelthen gives Rev.11.14 as sentence_start). The row says that verse 'ends on the notice'. The bytes refute that, so the far side of the onset seam 11:14/11:15 was described wrongly. The seam does not move: the trumpet formula still opens 11:15. This lens's one-phrase remedy is contained in the installed text (correction 1, L1's wording), which adds the verse's true ending.

finding: L2O-W6-001
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.11.14, whole verse: Ἡ οὐαὶ ἡ δευτέρα ἀπῆλθεν· ἡ οὐαὶ ἡ τρίτη, ἰδού, ἔρχεται ταχύ.
  - s05_collate.py: the notice Ἡ οὐαὶ ἡ δευτέρα ἀπῆλθεν (rp:Rev.11.14) stands at character offset 0 and ends at offset 24 of 61; the verse ends ἔρχεται ταχύ (rp:Rev.11.14)
  - rev_device_inventory.json formulae.woe_apelthen.positions_rp gives Rev.11.14 as sentence_start
  - the row says the verse before 'ends on the notice'; the bytes put the notice at its head, and its last clause announces the third woe, as the row's own device_notes quote
disposition: correction
reason: Rev_rp.txt Rev.11.14 is 61 characters long and the WOE_DEPARTED notice the row quotes stands at offset 0 of it; the verse ends on the announcement of the third woe (asserted by work/s06_build.py; rev_device_inventory.json formulae woe_apelthen gives Rev.11.14 as sentence_start). The row says that verse 'ends on the notice'. The bytes refute that, so the far side of the onset seam 11:14/11:15 was described wrongly. The seam does not move: the trumpet formula still opens 11:15. This lens's one-phrase remedy is contained in the installed text (correction 1, L1's wording), which adds the verse's true ending.

finding: L2O-W6-002
by: L2O
kind: DEFECT
field: boundary_evidence_refs
objection:
  - Rev_rp.txt Rev.11.14, whole verse: Ἡ οὐαὶ ἡ δευτέρα ἀπῆλθεν· ἡ οὐαὶ ἡ τρίτη, ἰδού, ἔρχεται ταχύ.
  - s05_collate.py: the notice Ἡ οὐαὶ ἡ δευτέρα ἀπῆλθεν (rp:Rev.11.14) stands at character offset 0 and ends at offset 24 of 61; the verse ends ἔρχεται ταχύ (rp:Rev.11.14)
  - rev_device_inventory.json formulae.woe_apelthen.positions_rp gives Rev.11.14 as sentence_start
  - entry 1 (WARRANT-onset:far) says the notice 'closes the verse before'
disposition: correction
reason: Entry 1 of boundary_evidence_refs says the notice 'closes the verse before'. In Rev_rp.txt the notice is the first 24 characters of Rev.11.14 and the verse closes on the third-woe announcement. The strategy (line 243) does say the woe notices close the parents P17 and P19, but the entry speaks of the verse, not the parent, and as a position claim it is false. L2O's list differs from the installed one (correction 4) only in not naming the verse's ending; the fuller entry matches the corrected rationale.

finding: L2O-W6-003
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.11.19 holds two finite verbs before the catalogue: ἠνοίγη (rp:Rev.11.19) and ὤφθη (rp:Rev.11.19); the only verb of 11:19 the rationale has quoted at this point is the first
  - s05_collate.py over RP 11:15-13:18: the form of 11:19 token 10 stands at 11:19, 12:1 and 12:3, and the form of 11:19 token 1 at 11:19 alone; so 'its verb' and 'that verb' in the two sentences read against the wrong word, and the MEASURED sweep cannot be checked from the field
disposition: correction
reason: RP 11:19 has two finite verbs before the storm catalogue (word rows rp:Rev.11.19:1, Strong's G0455, and rp:Rev.11.19:10, G3708; both REPORTED, src A:REV.csv). When the rationale says 'its verb' and then 'that verb', the only verb of 11:19 it has quoted is the first; the form that stands at 11:19, 12:1 and 12:3 is the second (my stem sweep over 11:15-13:18: three verses in each witness). As written, the MEASURED sentence sends a reader to the wrong word, so this is more than wording. L2 marked the claim as holding, and its content does hold; the correction only quotes the verb that is meant.

finding: L2O-W6-004
by: L2O
kind: CONCERN
field: boundary_rationale
objection:
  - book_strategy_Rev.md §8 rule 3: a grammatical label is the author's reading of the bytes and is INFERRED; the original-language layer gives the same label no higher than REPORTED
  - word row rp:Rev.11.19:1: parse V-2API-3S (tier REPORTED, src A:REV.csv)
  - word row rp:Rev.11.19:3: parse N-NSM (tier REPORTED, src A:REV.csv)
  - the sentence stamps 'a narrative verb with a new subject' EXTRACTED together with the quotations; the quotations are EXTRACTED, the syntactic reading is not. It is also the row's only signal for the end of the elders' speech (§8 rule 6)
disposition: correction
reason: The sentence stamps 'a narrative verb with a new subject' EXTRACTED together with its quotation of 11:19. Rev_rp.txt prints words and no syntax, and section 8 rule 3 makes a grammatical label the writer's reading of the bytes, INFERRED. The layer supports the label and gives it no higher than REPORTED. So the content holds and the tier EXTRACTED does not. Layer rows: rp:Rev.11.19:1 V-2API-3S and rp:Rev.11.19:3 N-NSM, both REPORTED, and their SBLGNT twins agree. The correction keeps the quotation at EXTRACTED and gives the reading its own INFERRED sentence, which also names the speech-end signal that section 8 rule 6 asks a row to name. L2 raised no finding here because it tested content only.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W6-004
  - L2O-W6-007
  - L2O-W6-008
  - L2O-W6-010
  - L2O-W6-012
  - L2O-W6-025
verses: Rev.11.15-Rev.11.19
finding: boundary_rationale: 11:19 then turns to a narrative verb with a new subject; and the same kind of label at 12:13 (W6-003 rationale and refs entry 3; W6-004 rationale and refs entry 0) and at 13:5 (W6-006 refs entry 0)
what: DISAGREEMENT
ruling: upheld
reason: L2O raises a tier finding on each; L2 records HOLDS on the same claims and no finding. Rows rp:Rev.11.19:1 V-2API-3S, rp:Rev.11.19:3 N-NSM, rp:Rev.12.13:2 V-2AAI-3S, rp:Rev.12.13:4 N-NSM, rp:Rev.13.5:1 V-API-3S, rp:Rev.13.5:2 P-DSN (REPORTED, twins agreeing). L2 is right that the content holds; L2O is right that EXTRACTED from a witness file is a higher tier than any source gives a syntactic label. Section 8 rule 3 lists mood, tense, person and case as examples; voice, number and subject are labels of the same kind. Upheld for L2O. No boundary rests on a disputed parse here: the editions parse these tokens alike.

## A point the first judge settled between the two Greek reviewers
finding_id:
  - L2O-W6-003
verses: Rev.11.15-Rev.11.19
finding: boundary_rationale: Seen from 12:1, 11:19 shares its verb with the two sign verses that follow
what: DISAGREEMENT
ruling: upheld
reason: L2 HOLDS with rp:Rev.11.19:10; L2O HOLDS with a wording finding. Rows rp:Rev.11.19:1 (G0455) and rp:Rev.11.19:10 (G3708) are two different verbs; only the second stands at 12:1 and 12:3. The claim holds of the second verb and the field quoted only the first. Upheld; the correction quotes the second.

## A point the first judge settled between the two Greek reviewers
finding_id: []
verses: Rev.11.15-Rev.11.19
finding: the part's twin pairs whose two editions decode a different case, number or gender
what: DISAGREEMENT
ruling: upheld
reason: Both lenses report three such pairs (13:2 twice, 13:11 once) and I confirm those three. My sweep of all 967 resolved twin pairs of the extract (work/s05_layer_rows.py) finds two more where the decoded case, number or gender differ: rp:Rev.11.17:3 with sbl:Rev.11.17:3, and rp:Rev.12.12:8 with sbl:Rev.12.12:9. Both involve a vocative on the SBLGNT side, whose case element the layer rules give as ASSUMED, which may be why both lenses passed them. They are listed in end_review with that caution. No row claim rests on the case of either token.

## A point the first judge settled between the two Greek reviewers
finding_id: []
verses: Rev.11.15-Rev.11.19
finding: Abbott-Smith entries under K_AS_LEMMA_UNNUMBERED in the extract
what: DISAGREEMENT
ruling: upheld
reason: L2 found none among the entries it read; L2O found one in the extract. My scan finds the key string in two lemma rows, G6051 and G20140 (work/s05_layer_rows.py). No row of W6 cites a lexicon entry, and the one lexicon reading my ruling relies on (G1799) is keyed K_AS_STRONG. No row goes to the end review under the Abbott-Smith rule.
