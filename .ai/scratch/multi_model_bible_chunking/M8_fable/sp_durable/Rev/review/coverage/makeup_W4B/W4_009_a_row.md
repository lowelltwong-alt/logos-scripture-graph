# W4-009, 7:13-7:17: THE PASSAGE'S ROW, every field
decision_id: W4-009
book: Rev
model_id: M8_fable
chunk_index_in_book: 9
span: Rev.7.13-Rev.7.17
boundary_rationale: Onset, near side of 7:12/7:13: the angels' acclamation ends on AMEN, Ἀμήν (rp:Rev.7.12), as rev_device_inventory.json lists AMEN and DOXOLOGY at 7:12 (EXTRACTED). Onset, far side: 7:13 opens with a narrative verb whose subject is new, an elder, and a speech formula with the seer as addressee, Καὶ ἀπεκρίθη εἷς ἐκ τῶν πρεσβυτέρων, λέγων μοι (rp:Rev.7.13), from Rev_rp.txt (EXTRACTED). The RP pilcrow at 7:13 informs this reading and decides nothing by itself (INFERRED). The elder asks about the robed ones, οἱ περιβεβλημένοι τὰς στολὰς τὰς λευκάς (rp:Rev.7.13), the seer answers, Καὶ εἶπον αὐτῷ (rp:Rev.7.14), and the elder speaks again, Καὶ εἶπέν μοι (rp:Rev.7.14), in Rev_rp.txt (EXTRACTED). gen_w4_rows.py finds no legein-pattern form and no form of the speech verb of 7:14 in 7:15-7:17 (MEASURED). 7:15 is tied to 7:14 by Διὰ τοῦτό (rp:Rev.7.15), so I read 7:15-7:17 as the elder's speech running on (INFERRED). Close, near side of 7:17/8:1: the speech ends καὶ ἐξαλείψει ὁ θεὸς πᾶν δάκρυον ἐκ τῶν ὀφθαλμῶν αὐτῶν (rp:Rev.7.17), a clause about God in the third person (INFERRED). Close, far side: 8:1 heads with the SEAL formula and the ordinal, Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα
τὴν ἑβδόμην (rp:Rev.8.1), a narrative verb with a new subject, one of the speech-ending signals that rule 6 of section 8 in book_strategy_Rev.md names (EXTRACTED). There is no RP pilcrow at 8:1 in pmarks_Rev.json, and book_strategy_Rev.md section 5 grades this parent seam C (EXTRACTED). Two endings of the elder's answer remain possible: at 7:14, where no narrative verb or speech formula follows, or at 7:17, where the narrative verb of 8:1 follows, and with the C-graded close this keeps my confidence moderate to low (INFERRED).
boundary_evidence_refs:
  - rp:Rev.7.13 [WARRANT-onset:near] a narrative verb of a new subject and a speech formula to the seer, in Rev_rp.txt: Καὶ ἀπεκρίθη εἷς ἐκ τῶν πρεσβυτέρων, λέγων μοι (EXTRACTED)
  - rp:Rev.7.12 [WARRANT-onset:far] AMEN ends the angels' acclamation, in Rev_rp.txt: Ἀμήν (EXTRACTED)
  - rp:Rev.7.17 [WARRANT-close:near] the elder's speech ends on a clause about God, in Rev_rp.txt: καὶ ἐξαλείψει ὁ θεὸς πᾶν δάκρυον ἐκ τῶν ὀφθαλμῶν αὐτῶν (EXTRACTED)
  - rp:Rev.8.1 [WARRANT-close:far] SEAL formula with the ordinal heads the verse in Rev_rp.txt: Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (EXTRACTED)
  - sbl:Rev.8.1 [DISCLOSURE-device] the SEAL formula in SBLGNT's wording, in Rev_sbl.txt: Καὶ ⸀ὅταν ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (EXTRACTED)
  - rp:Rev.7.14 [QUOTE] the seer replies and the elder speaks again, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.7.15 [QUOTE] a link back to the elder's words before it, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.7.16 [QUOTE] verbs I read as future, cited for the rival (INFERRED)
strongest_rejected_alternative: Rival: the elder's words end at 7:14, and 7:15-7:17 stand as a row of their own about the robed ones in the third person, with verbs I read as future, Οὐ πεινάσουσιν ἔτι (rp:Rev.7.16) (INFERRED). I reject it because no narrative verb, speech formula or change of addressee stands at 7:14/7:15, and Διὰ τοῦτό (rp:Rev.7.15) links the verses (INFERRED). The recorded rival of book_strategy_Rev.md section 5 at this C-graded seam keeps the seventh seal with the six and so sets no seam at 7:17/8:1, and its other rival seam is 8:1/8:2, parent questions this row leaves to Fable (EXTRACTED).
literature_type_guess: interpretive dialogue: an elder explains the robed ones
confidence: medium_low
strong_or_hebrew_tags_used: []
wj_or_red_letter_considered: false
frontier_flag_considered: true
non_authorizing: true
review_status: pending
parent_collection: P14 (The sealing and the great multitude)
unit_type: interpretation
writer_part: W4
writer_decision_id: W4-9
writer_attempt_id: rev_writer_W4_a1
observed_substrate_signals:
  - speech formula at 7:13
  - RP pilcrow at 7:13
  - SEAL at 8:1
  - SBL signs at 7:14, 7:15, 7:16 and 7:17
device_notes: SBLGNT sign verses in this span, after pmarks_Rev.json: 7:14, 7:15, 7:16 and 7:17 (EXTRACTED). No SBL sign stands at 7:13 in pmarks_Rev.json (EXTRACTED). Which reading stands behind each sign is UNAVAILABLE without a staged apparatus (UNAVAILABLE). At 7:14 SBLGNT prints καὶ ⸀εἴρηκα αὐτῷ (sbl:Rev.7.14) for RP Καὶ εἶπον αὐτῷ (rp:Rev.7.14), per Rev_sbl.txt (EXTRACTED). At 7:17 RP reads ποιμαίνει (rp:Rev.7.17) where SBLGNT reads ⸀ποιμανεῖ (sbl:Rev.7.17), a tense difference by my reading that moves no seam (INFERRED). At 8:1 SBLGNT prints Καὶ ⸀ὅταν ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (sbl:Rev.8.1), per Rev_sbl.txt (EXTRACTED). RP pilcrow at 7:13, at the head of this row, in pmarks_Rev.json (EXTRACTED). I find no RP pilcrow at 7:14, 7:15, 7:16 or 7:17 in pmarks_Rev.json (EXTRACTED). That pilcrow informs the onset beside the new speaker and decides nothing by itself (INFERRED). The WEB footnote marker in 7:14 is no evidence and is not weighed, per pmarks_Rev.json (EXTRACTED). For Fable's end review: where the elder's answer ends, at 7:14 or at 7:17, the voice-extent question book_strategy_Rev.md section 7 lists for this span (EXTRACTED). For the 23 Greek runs and 0 WEB quotes
here, gen_w4_rows.py finds 23 of 23 byte-exact in the witness texts (MEASURED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.
language: G
