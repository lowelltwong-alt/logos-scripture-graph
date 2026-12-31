# W8-011, 19:5-19:8: the accepted text over these verses, and the notes the first judge was not shown

## THE ACCEPTED ROW W8-011 Rev.19.5-Rev.19.8, every field
decision_id: W8-011
book: Rev
model_id: M8_fable
chunk_index_in_book: 11
span: Rev.19.5-Rev.19.8
boundary_rationale: At the verse preceding the row, 19:4 ends with the elders' response λέγοντες, Ἀμήν· Ἁλληλούϊα (rp:Rev.19.4) (INFERRED). Across the edge, 19:5 opens with a narrative verb and a new subject, Καὶ φωνὴ ἀπὸ τοῦ θρόνου ἐξῆλθεν, λέγουσα (rp:Rev.19.5), and the call is Αἰνεῖτε τὸν θεὸν ἡμῶν (rp:Rev.19.5) (INFERRED). At 19:6 the seer hears the answer, Καὶ ἤκουσα ὡς φωνὴν ὄχλου πολλοῦ (rp:Rev.19.6), listed as AUDITION at 19:6 in rev_device_inventory.json (EXTRACTED). The answer opens Ἁλληλούϊα (rp:Rev.19.6) (INFERRED). m_w8.py finds the first-person plural possessive at 19:1, 19:5 and 19:6 within 19:1-19:8 as RP prints it (MEASURED). At 19:6 Rev_sbl.txt prints no such possessive (EXTRACTED). The hymn gives its ground, ὅτι ἦλθεν ὁ γάμος τοῦ ἀρνίου (rp:Rev.19.7), and 19:8 adds Καὶ ἐδόθη αὐτῇ (rp:Rev.19.8), the KAI_EDOTHE of rev_device_inventory.json, with the gloss τὸ γὰρ βύσσινον τὰ δικαιώματα τῶν ἁγίων ἐστίν (rp:Rev.19.8) (EXTRACTED). On the far side of the closing edge, 19:9 has a change of addressee, speech now directed to the seer with Καὶ λέγει μοι, Γράψον (rp:Rev.19.9), a narrative verb of speaking (INFERRED).
boundary_evidence_refs:
  - rp:Rev.19.4 [WARRANT-onset:far] the elders' response λέγοντες, Ἀμήν· Ἁλληλούϊα ends the opening exchange (INFERRED)
  - rp:Rev.19.5 [WARRANT-onset:near] a new voice with a narrative verb Καὶ φωνὴ ἀπὸ τοῦ θρόνου ἐξῆλθεν, λέγουσα per Rev_rp.txt (EXTRACTED)
  - rp:Rev.19.8 [WARRANT-close:near] KAI_EDOTHE Καὶ ἐδόθη αὐτῇ with its gloss, which the row reads as closing the hymn (INFERRED)
  - rp:Rev.19.9 [WARRANT-close:far] speech turned to the seer Καὶ λέγει μοι, Γράψον (INFERRED)
  - rp:Rev.19.6 [QUOTE] Καὶ ἤκουσα ὡς φωνὴν ὄχλου πολλοῦ the answering hearing, AUDITION in rev_device_inventory.json (EXTRACTED)
  - rp:Rev.19.7 [QUOTE] ὅτι ἦλθεν ὁ γάμος τοῦ ἀρνίου the ground of the hymn (INFERRED)
strongest_rejected_alternative: m_w8.py finds that WEB closes its quotation at the end of 19:7 in Rev_web_clean.txt (MEASURED). The main rival ends the hymn there and gives 19:8 to the narrator, but 19:8 cannot stand as a row of its own and belongs with the hymn it glosses (INFERRED). A second rival joins 19:5-19:8 to 19:1-19:4 as one throne scene (INFERRED).
literature_type_guess: call to praise from the throne and the multitude's hymn
confidence: medium_low
strong_or_hebrew_tags_used: []
wj_or_red_letter_considered: false
frontier_flag_considered: true
non_authorizing: true
review_status: pending
parent_collection: P31 (The hallelujahs, the marriage of the Lamb, the refused worship)
unit_type: hymn
writer_part: W8
writer_decision_id: W8-11
writer_attempt_id: rev_writer_W8_a1
observed_substrate_signals:
  - AUDITION 19:6
  - ALLELUIA 19:6
  - PANTOKRATOR_TITLE 19:6 (SBLGNT, not RP)
  - KAI_EDOTHE 19:8
  - change of addressee at 19:9 (verse after)
device_notes: At 19:5 SBLGNT reads Αἰνεῖτε ⸂τῷ θεῷ⸃ ἡμῶν (sbl:Rev.19.5) where RP reads Αἰνεῖτε τὸν θεὸν ἡμῶν (rp:Rev.19.5), per Rev_sbl.txt (EXTRACTED).
RP's grammar is quoted as printed and nothing in it is corrected (INFERRED).
The speech has two possible endings, at 19:7/19:8 or at 19:8/19:9, and the row takes the later one (INFERRED).
The signal for the earlier ending is the third-person verb at the head of 19:8, Καὶ ἐδόθη αὐτῇ (rp:Rev.19.8), after the first-person plural verbs of 19:7, and the signal for the later ending is the speech formula turned to the seer at 19:9 (INFERRED).
pmarks_Rev.json has no RP pilcrow at 19:5 or 19:9 (EXTRACTED).
Sign verses on the SBLGNT face in this row are 19:5, 19:6, 19:7 and 19:8 per pmarks_Rev.json (EXTRACTED).
Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation
World English Bible (WEB); its attribution terms travel with any quotation
language: G

## STEP NOTES of L1F that the first judge was not shown (8 texts; field names as in the reviewer's file)
- step 1 the seam from both sides: Onset 19:4/19:5: the amen response on the near side; a narrative verb with a new subject and a participle of saying at 19:5. Close 19:8/19:9: a speech formula turned to the seer at the head of 19:9.
- step 2 devices: Inventory pairs in 19:5-19:8 and its two neighbour verses: ALLELUIA 19:4; AMEN 19:4; ALLELUIA 19:6; AUDITION 19:6; KAI_EDOTHE 19:8; BEATITUDE 19:9; GRAPSON 19:9. Every family the row names with a verse is a pair of that family (s02 DEVICES: no mismatch). AUDITION and ALLELUIA at 19:6 and KAI_EDOTHE at 19:8 are inventory pairs; PANTOKRATOR_TITLE at 19:6 is an SBLGNT-only pair, as the row's signal says. KAI_EDOTHE is cited as the hymn's close, while the same verb at the head of 19:8 is the Greek signal for the earlier ending (finding L1F-W8-012).
- step 3 hymns, speech extent and speakers: C2: the hymn row begins at a verse with a speech-introducing form (19:5) and names an end signal for 19:8/19:9. Two endings are declared, but for 19:7/19:8 the only ground named is WEB's closing quotation mark; no signal of the Greek is named. Finding L1F-W8-012.
- step 4 series, transitions and proclamations: No SEAL, TRUMPET, BOWL, WOE_DEPARTED, SIGN_OPHTHE, LETTER_OPENING or HEARING pair stands in 19:5-19:8 (rev_device_inventory.json pairs), so no ordinal, register citation or proclamation edge is owed and the row gives none.
- step 5 parents, typing and confidence: Span 19:5-19:8 lies inside P31 and straddles no parent seam (check_tiling GREEN, part validator GREEN); unit_type hymn is in the §6 list; confidence medium_low. §6 allows a hymn row when its introduction verse opens it and a narrative verb follows it; both hold at 19:5 and 19:9. medium_low.
- step 6 narrated order, reception and allusions: In 19:5-19:8 the row uses none of the order words of §8 rule 4, no school name and no other biblical book's name in any field (s02 register scan), and names figures by the text's words; no allusion is offered as evidence.
- step 7 quotations and tiers: 17 Greek runs in the row, each an exact substring of the verse it cites (s02 binding; citation_sweep GREEN). RP starts owed at first verse, interior or the verse after: none; SBLGNT sign verses in span: 19:5, 19:6, 19:7, 19:8, matching the row. Every sentence of the three prose fields carries a tier word and both attribution lines are present. The 19:5 case disclosure collates on both witnesses.

## STEP NOTES of L2 that the first judge was not shown (6 texts; field names as in the reviewer's file)
- step 1 Splices: 17 Greek runs in the row's string fields, each bound to the rp: or sbl: ref written beside it (or heading its refs entry); 17 of 17 are exact substrings of that verse line in Rev_rp.txt or Rev_sbl.txt (s4_measure.py; the suite's greek_normalize_dryrun reports ok=183 fixed=0 defects=0 over the part).
- step 2 Witness differences: pmarks_Rev.json sbl_variant_sites inside Rev.19.5-Rev.19.8: 19:5, 19:6, 19:7, 19:8; every one is named as a sign verse in the row's device_notes or sbl: entries: True. RP quotations in the row at RP/SBLGNT difference verses: 14; their words are not contiguous in SBLGNT's skeleton at 19:5; the row carries an SBLGNT slice (signs kept, collated to Rev_sbl.txt) for each of those verses: True. No RP quotation that is contiguous in SBLGNT falls on or across a sign (s4_measure.py, section C6).
- step 3 Numbering and the standing clause: span Rev.19.5-Rev.19.8 is on the WEB face at offset zero inside parent P31; 19 Rev refs in the row (bare 2, rp 16, sbl 1); refs at 12:18 or 13:1: 0, so rule 11 does not reach this row; citation_sweep.py GREEN with zone_ref_warn_count 0 and check_tiling.py GREEN (52 of 52 verses, 17:1-19:10).
- step 5 Marks in both directions: pmarks_Rev.json rp_paragraph_starts: first verse 19:5 carries none; interior none; verse after (19:9) carries none; rp_paragraph_midverse in the span: none. The row says no RP pilcrow at 19:5 or 19:9 (true). Sign verses 19:5, 19:6, 19:7, 19:8 equal the row's list. check_marks.py GREEN, 0 flags.
- step 6 The versional face: rev_web_departures.v1.json lists 9 verses and none lies in 17:1-19:10 (its note names 17:6 and 17:9 as false positives). The row quotes no WEB words; its claim that the WEB closes its quotation at the end of 19:7 holds (s4_measure.py). At 19:5 it sets RP Αἰνεῖτε τὸν θεὸν ἡμῶν beside SBLGNT Αἰνεῖτε ⸂τῷ θεῷ⸃ ἡμῶν with the signs kept and corrects nothing.
- step 7 Tiers on Greek claims: The possessive count carries MEASURED and is RP's alone; SBLGNT has no such word at 19:6, a sign site (finding L2-W8-018). Device hits carry EXTRACTED and equal citation_sweep_constants (AUDITION 19:6, ALLELUIA 19:6, KAI_EDOTHE 19:8, PANTOKRATOR_TITLE in the SBLGNT-only set at 19:6).

## STEP NOTES of L2O that the first judge was not shown (8 texts; field names as in the reviewer's file)
- step 1 splices: 17 Greek strings in this row byte-collate in the verse each cites (analyze.py against Rev_rp.txt and Rev_sbl.txt); 0 missing.
- step 2 witness differences: Sign verses in span (pmarks_Rev.json, EXTRACTED): Rev.19.5, Rev.19.6, Rev.19.7, Rev.19.8; each is named in the row: True. RP/SBLGNT difference verses in span: Rev.19.5, Rev.19.6, Rev.19.7, Rev.19.8. RP quotations at a difference verse that are not contiguous in SBLGNT (analyze.py skeleton test): 2, each with an sbl: token and SBLGNT wording at that verse: True. RP quotations whose words fall on a signed SBLGNT word (build.py): 0, disclosed: n/a. No rival is rejected on a word SBLGNT lacks.
- step 3 numbering and the standing clause: Span Rev.19.5-Rev.19.8 is on the WEB face at offset zero; tokens name no 12:18 and no web:/rp: token falls there; the row neither holds 13:1 nor ends at 12:17, so §8 rule 11 is not engaged; citation_sweep.py GREEN and check_tiling.py GREEN on the copy.
- step 5 marks in both directions: pmarks_Rev.json (EXTRACTED, analyze.py): first verse Rev.19.5: RP verse-start pilcrow False; interior RP starts: none; verse after Rev.19.9: RP pilcrow False; RP mid-verse pilcrows in span or after: none. Every RP pilcrow of this disclosure set that exists is stated in the row and no mark the row claims is absent from the file; check_marks.py GREEN (0 flags).
- step 6 the versional face: rev_web_departures.v1.json lists no departure in 17:1-19:11 (EXTRACTED, analyze.py: 0 entries). The WEB closing quotation at 19:7 is reported as a rival's ground, not as Greek evidence.
- step 7 tiers on Greek claims: The possessive count (19:1, 19:5, 19:6) re-measured equal on RP; SBLGNT has no such possessive at 19:6 (its verse differs there), which the count does not say; tier words otherwise match their evidence.
- layer_recheck[0].tokens[4]: sbl:Rev.19.5:10
- layer_recheck[0].layer_rows[4].row: sbl:Rev.19.5:10
