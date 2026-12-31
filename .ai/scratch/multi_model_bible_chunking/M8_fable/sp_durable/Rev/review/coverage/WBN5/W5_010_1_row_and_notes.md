# W5-010, 11:1-11:2: the accepted text over these verses, and the notes the first judge was not shown

## THE ACCEPTED ROW W5-011 Rev.11.1-Rev.11.2, every field
decision_id: W5-011
book: Rev
model_id: M8_fable
chunk_index_in_book: 11
span: Rev.11.1-Rev.11.2
boundary_rationale: Onset, far side: 10:11 ends the charge on ἔθνεσιν καὶ γλώσσαις καὶ βασιλεῦσιν πολλοῖς (rp:Rev.10.11) (INFERRED). Onset, near side: 11:1 opens Καὶ ἐδόθη μοι κάλαμος ὅμοιος ῥάβδῳ (rp:Rev.11.1), KAI_EDOTHE in rev_device_inventory.json, and the speech form λέγων (rp:Rev.11.1) brings in the command καὶ μέτρησον τὸν ναὸν τοῦ θεοῦ (rp:Rev.11.1) (EXTRACTED). The one who speaks with λέγων (rp:Rev.11.1) is not named in the text (INFERRED). 11:2 carries the command on, Καὶ τὴν αὐλὴν τὴν ἔξωθεν τοῦ ναοῦ ἔκβαλε (rp:Rev.11.2), and closes with καὶ τὴν πόλιν τὴν ἁγίαν πατήσουσιν μῆνας (rp:Rev.11.2) and the count of months (INFERRED). Close, near side: 11:2 ends the measuring command (INFERRED). Close, far side: 11:3 opens Καὶ δώσω τοῖς δυσὶν μάρτυσίν μου (rp:Rev.11.3), a first-person future that keeps the same speech going and turns it to the two witnesses (INFERRED). The seam at 11:2/11:3 therefore falls inside one speech, at a change of subject matter and with no change of speaker, which is why confidence here is held below medium (INFERRED).
boundary_evidence_refs:
  - web:Rev.11.1-Rev.11.2 [ANCHOR] this row's span on the WEB face (INFERRED)
  - rp:Rev.10.11 [WARRANT-onset:far] ἔθνεσιν καὶ γλώσσαις καὶ βασιλεῦσιν πολλοῖς ends the charge, sliced from Rev_rp.txt (EXTRACTED)
  - rp:Rev.11.1 [WARRANT-onset:near] Καὶ ἐδόθη μοι κάλαμος ὅμοιος ῥάβδῳ, the KAI_EDOTHE hit of rev_device_inventory.json (EXTRACTED)
  - rp:Rev.11.2 [WARRANT-close:near] καὶ τὴν πόλιν τὴν ἁγίαν πατήσουσιν μῆνας and the count of months close the command, sliced from Rev_rp.txt (EXTRACTED)
  - rp:Rev.11.3 [WARRANT-close:far] Καὶ δώσω τοῖς δυσὶν μάρτυσίν μου, first person inside the same speech, sliced from Rev_rp.txt (EXTRACTED)
  - web:Rev.11.6 [DISCLOSURE-note] a candidate end of the speech begun at 11:1 (INFERRED)
  - web:Rev.11.10 [DISCLOSURE-note] a further candidate end of that speech (INFERRED)
strongest_rejected_alternative: 11:1-11:3 as one row, carrying the speech as far as its first-person μάρτυσίν μου (rp:Rev.11.3) (INFERRED). It is set aside because 11:3 turns from measuring to the two witnesses, who then stay the subject through 11:13 (INFERRED). book_strategy_Rev.md gives 11:1-11:2 as an example of an act laid on the seer (EXTRACTED). The speech's extent stays contested, since the text gives no mark of where the words begun at 11:1 stop (INFERRED).
literature_type_guess: prophetic act: the reed given and the command to measure
confidence: medium_low
strong_or_hebrew_tags_used: []
wj_or_red_letter_considered: true
frontier_flag_considered: true
non_authorizing: true
review_status: pending
parent_collection: P19 (The angel with the small scroll, the measuring, the two witnesses)
unit_type: prophetic_act
writer_part: W5
writer_decision_id: W5-011
writer_attempt_id: rev_writer_W5_a1
observed_substrate_signals:
  - KAI_EDOTHE 11:1
  - SBLGNT sign 11:1
  - SBLGNT sign 11:2
device_notes: SBLGNT sign verses in this span: 11:1, 11:2 (EXTRACTED), from the sbl_variant_sites list in pmarks_Rev.json. Read from pmarks_Rev.json: no RP pilcrow at 11:1 (EXTRACTED). Because 11:1 heads chapter 11, nothing is concluded from that, its cause being UNAVAILABLE (UNAVAILABLE). Read from pmarks_Rev.json: no RP pilcrow at 11:3 (EXTRACTED). The unnamed voice of 11:1 speaks at least into 11:3, where δώσω τοῖς δυσὶν μάρτυσίν μου (rp:Rev.11.3) is first person, and whether it runs on to 11:6 or 11:10 is contested (INFERRED). A words-of-Jesus reading was weighed for that first-person speaker and not adopted, because the text names no speaker and a speaker drawn from content alone would be contested (INFERRED). Question for Fable's end review: the seam at 11:2/11:3 inside one speech, against 11:1-11:3 or 11:1-11:6 (INFERRED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation.
language: G

## STEP NOTES of L2O that the first judge was not shown (25 texts; field names as in the reviewer's file)
- step 1 Splices: 14 Greek runs across the rationale, refs, rejected alternative and device notes; each is an exact substring of the RP or SBLGNT verse its token or entry names (verses 10.11, 11.1, 11.2, 11.3; work/s05_collate.py, 0 failures).
- step 2 Witness differences: Sign verses 11:1 and 11:2 listed. The command is quoted from its second verb on, past the signed first one (RP Ἔγειραι, SBLGNT ⸀Ἔγειρε), and the count at 11:2 is named as 'the count of months' past a signed word (RP τεσσαράκοντα καὶ δύο, SBLGNT ⸀τεσσεράκοντα δύο). Both differences are of form or of a connective and carry no weight here.
- step 3 Numbering and the standing clause: Span Rev.11.1-Rev.11.2 on the WEB face; 3 web:, 14 rp: and 0 sbl: tokens, each a verse on its own face at offset zero; no token at 12:18 or 13:1, and the standing clause lies outside this row.
- step 4 The seam in Greek, from both sides: 10:11/11:1: neutral, as for W5-009. 11:2/11:3: the far side is Καὶ δώσω τοῖς δυσὶν μάρτυσίν μου, a connective and a first-person future with no new speech verb; nothing in the Greek ends the speech. The Greek tells against a strong seam, and the row says the cut falls inside one speech and holds its confidence below medium.
- step 5 Marks in both directions: No RP pilcrow at 11:1 (chapter's first verse, nothing concluded) or 11:3; both denials true.
- step 6 The versional face: No entry of rev_web_departures.v1.json at 11:1-11:3. The WEB supplies a subject at 11:1 (“Someone said”) for the bare participle λέγων; the list does not count it, so it is recorded under unresolved_uncertainty and not as a finding.
- step 7 Tiers on Greek claims: Person label under EXTRACTED in one refs entry (L2O-W5-011); a subject claim under EXTRACTED in the rejected alternative (L2O-W5-010).
- step 8 Layer re-check (F-03): 6 claims re-checked against the part's extract: 5 HOLDS, 1 CONFLICTS, 0 UNAVAILABLE (L2O-W5-010). Verses touched: 11.1, 11.3, 11.5, 11.7, 11.10, 11.11, 11.13.
- layer_recheck[0].tokens[1]: sbl:Rev.11.1:6
- layer_recheck[0].layer_rows[1].row: sbl:Rev.11.1:6
- layer_recheck[1].tokens[0]: rp:Rev.11.1:3
- layer_recheck[1].tokens[1]: sbl:Rev.11.1:3
- layer_recheck[1].tokens[3]: sbl:Rev.11.1:6
- layer_recheck[1].layer_rows[0].row: rp:Rev.11.1:3
- layer_recheck[1].layer_rows[1].row: sbl:Rev.11.1:3
- layer_recheck[1].layer_rows[3].row: sbl:Rev.11.1:6
- layer_recheck[3].tokens[2]: rp:Rev.11.3:5
- layer_recheck[3].tokens[3]: sbl:Rev.11.3:5
- layer_recheck[3].layer_rows[2].row: rp:Rev.11.3:5
- layer_recheck[3].layer_rows[3].row: sbl:Rev.11.3:5
- layer_recheck[4].tokens[0]: rp:Rev.11.3:5
- layer_recheck[4].tokens[1]: sbl:Rev.11.3:5
- layer_recheck[4].layer_rows[0].row: rp:Rev.11.3:5
- layer_recheck[4].layer_rows[1].row: sbl:Rev.11.3:5
