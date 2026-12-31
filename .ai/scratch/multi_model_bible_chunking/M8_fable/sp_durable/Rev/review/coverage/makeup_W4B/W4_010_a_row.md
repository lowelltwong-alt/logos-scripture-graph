# W4-010, 8:1-8:1: THE PASSAGE'S ROW, every field
decision_id: W4-010
book: Rev
model_id: M8_fable
chunk_index_in_book: 10
span: Rev.8.1-Rev.8.1
boundary_rationale: Onset, near side of 7:17/8:1: the elder's speech ends on καὶ ἐξαλείψει ὁ θεὸς πᾶν δάκρυον ἐκ τῶν ὀφθαλμῶν αὐτῶν (rp:Rev.7.17), and rev_device_inventory.json lists no closing-family formula in 7:17 (EXTRACTED). Onset, far side: 8:1 heads with the SEAL formula and its ordinal, Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (rp:Rev.8.1), where SBLGNT prints Καὶ ⸀ὅταν ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (sbl:Rev.8.1), from Rev_rp.txt and Rev_sbl.txt (EXTRACTED). No RP pilcrow stands at 8:1, where a chapter starts, in pmarks_Rev.json, and I conclude nothing from that (EXTRACTED). The seal's content is one clause, ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον (rp:Rev.8.1), in the WEB “there was silence in heaven for about half an hour” (web:Rev.8.1), the text's own time words, from Rev_rp.txt and Rev_web_clean.txt (EXTRACTED). Close, near side of 8:1/8:2: the silence clause completes the verse (INFERRED). Close, far side: 8:2 heads with VISION, Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (rp:Rev.8.2), and seven angels enter as new participants, and the device-onset rule of strategy_plan_Rev.json lets such a formula open a row when what precedes it has closed (EXTRACTED). No RP pilcrow stands at 8:2
in pmarks_Rev.json (EXTRACTED). By pmarks_Rev.json the RP paragraph that starts at 7:13 runs on through 8:2, since the next RP pilcrow is at 8:3 (EXTRACTED). That layout informs both seams of this row against it and decides nothing by itself (INFERRED). A one-verse row here is a candidate of book_strategy_Rev.md section 6, and its warrant is its own SEAL formula and ordinal on the near face and the VISION formula of 8:2 on the far face (EXTRACTED). My confidence is moderate to low because the onset stands on a C-graded parent seam whose recorded rival keeps 8:1 with the six seals, and two rivals inside this parent contest the close (INFERRED).
boundary_evidence_refs:
  - rp:Rev.8.1 [WARRANT-onset:near] SEAL formula with the ordinal heads the verse in Rev_rp.txt: Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (EXTRACTED)
  - rp:Rev.7.17 [WARRANT-onset:far] the elder's speech ends, in Rev_rp.txt: καὶ ἐξαλείψει ὁ θεὸς πᾶν δάκρυον ἐκ τῶν ὀφθαλμῶν αὐτῶν (EXTRACTED)
  - rp:Rev.8.1 [WARRANT-close:near] the silence clause completes the seventh seal, in Rev_rp.txt: ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον (EXTRACTED)
  - rp:Rev.8.2 [WARRANT-close:far] VISION heads the verse with new participants, in Rev_rp.txt: Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (EXTRACTED)
  - sbl:Rev.8.1 [DISCLOSURE-device] the SEAL formula in SBLGNT's wording, in Rev_sbl.txt: Καὶ ⸀ὅταν ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (EXTRACTED)
strongest_rejected_alternative: Rival: 8:1-8:2 as one row, following the RP layout, so that the trumpets given at 8:2, καὶ ἐδόθησαν αὐτοῖς ἑπτὰ σάλπιγγες (rp:Rev.8.2), stand in the seventh seal's row (INFERRED). No RP pilcrow stands at 8:2 in that layout, by pmarks_Rev.json (EXTRACTED). RP pilcrow at 8:3 in pmarks_Rev.json, where the RP layout breaks next (EXTRACTED). Section 1 of book_strategy_Rev.md leaves open whether a septet contains what stands between its members, and rule 12 of section 8 there keeps a series row to its ordinal and the register (EXTRACTED). I reject the rival because joining 8:2 to the seventh seal would assert by grouping that the giving of the trumpets belongs to that seal, which is a containment claim (INFERRED). The rival 8:1-8:5 whole falls on the same ground, and 8:2 stands in the cal_no_onset list of strategy_plan_Rev.json, where a vision formula at the head of its verse may open a row (EXTRACTED). The parent-level rival at 7:17/8:1 that keeps the seventh seal with the six cannot be a row here and stays with Fable (INFERRED).
literature_type_guess: seal vision: the seventh seal and the silence
confidence: medium_low
strong_or_hebrew_tags_used: []
wj_or_red_letter_considered: false
frontier_flag_considered: true
non_authorizing: true
review_status: pending
parent_collection: P15 (The seventh seal, the seven trumpets given, the altar (transition))
unit_type: septet_member
writer_part: W4
writer_decision_id: W4-10
writer_attempt_id: rev_writer_W4_a1
observed_substrate_signals:
  - SEAL at 8:1
  - VISION at 8:2
  - SBL sign at 8:1
device_notes: SBLGNT prints a sign at 8:1, the one sign verse of this one-verse span in pmarks_Rev.json (EXTRACTED). What stands behind it is UNAVAILABLE, as no apparatus is staged (UNAVAILABLE). There is no RP pilcrow at 8:1 or 8:2 in pmarks_Rev.json (EXTRACTED). The series register of book_strategy_Rev.md section 5 (6:1 6:3 6:5 6:7 6:9 6:12 8:1) carries the seventh seal here, the text's ἑβδόμην (rp:Rev.8.1), and this row says nothing of what the series holds between members (EXTRACTED). For Fable's end review: which way 8:1 faces, toward the six seals, alone, or toward 8:2-8:5, one of the for_fable_end_review questions of strategy_plan_Rev.json (EXTRACTED). gen_w4_rows.py re-checks the quotations of this row against the witness files: 14 Greek runs and 1 WEB quotes, 15 of 15 found byte-exact (MEASURED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.
language: G
