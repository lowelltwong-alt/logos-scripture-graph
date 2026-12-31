# W4-007, 7:1-7:8: THE PASSAGE'S ROW, every field
decision_id: W4-007
book: Rev
model_id: M8_fable
chunk_index_in_book: 7
span: Rev.7.1-Rev.7.8
boundary_rationale: Onset, near side of 6:17/7:1: the kings' speech ends on its question, καὶ τίς δύναται σταθῆναι (rp:Rev.6.17), and rev_device_inventory.json lists no closing-family formula in 6:17 (EXTRACTED). Onset, far side: 7:1 heads with VISION_META_TAUTA, Καὶ μετὰ τοῦτο εἶδον τέσσαρας ἀγγέλους (rp:Rev.7.1), and four angels holding the winds enter as new participants, from Rev_rp.txt (EXTRACTED). SBLGNT opens the verse without the first word, ⸀Μετὰ τοῦτο εἶδον τέσσαρας ἀγγέλους (sbl:Rev.7.1), so the formula stands in both witnesses, per Rev_sbl.txt (EXTRACTED). No RP pilcrow stands at 7:1, where a chapter starts, in pmarks_Rev.json, and I conclude nothing from that (EXTRACTED). The onset therefore rests on the far side's formula, which is one reason the row holds medium (INFERRED). Inside the row 7:2 heads with VISION, Καὶ εἶδον ἄλλον ἄγγελον (rp:Rev.7.2), but the four angels of 7:1 continue as the ones addressed, τοῖς τέσσαρσιν ἀγγέλοις (rp:Rev.7.2), so under limit (a) of book_strategy_Rev.md section 2 it is row-internal (EXTRACTED). The command σφραγίσωμεν τοὺς δούλους (rp:Rev.7.3) is answered by the number heard at 7:4, Καὶ ἤκουσα τὸν ἀριθμὸν τῶν ἐσφραγισμένων
(rp:Rev.7.4), and gen_w4_rows.py finds the sealing stem in both verses on the RP skeleton (MEASURED). The tribe list opens and closes on the same participle, Ἐκ φυλῆς Ἰούδα, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.5) and ἐκ φυλῆς Βενιαμίν, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.8), as gen_w4_rows.py confirms on the skeleton (MEASURED). Close, near side of 7:8/7:9: the list ends at 7:8 with that participle (INFERRED). Close, far side: 7:9 heads with VISION_META_TAUTA and KAI_IDOU, Μετὰ ταῦτα εἶδον, καὶ ἰδού, ὄχλος πολύς (rp:Rev.7.9), and the multitude enters as a new participant, in Rev_rp.txt (EXTRACTED). At 7:9 an RP pilcrow stands, and it informs this close without settling it (INFERRED).
boundary_evidence_refs:
  - rp:Rev.7.1 [WARRANT-onset:near] VISION_META_TAUTA heads the verse in Rev_rp.txt: Καὶ μετὰ τοῦτο εἶδον τέσσαρας ἀγγέλους (EXTRACTED)
  - rp:Rev.6.17 [WARRANT-onset:far] the kings' speech ends on a question, in Rev_rp.txt: καὶ τίς δύναται σταθῆναι (EXTRACTED)
  - rp:Rev.7.8 [WARRANT-close:near] the list ends on its framing participle, in Rev_rp.txt: ἐκ φυλῆς Βενιαμίν, δώδεκα χιλιάδες ἐσφραγισμέναι (EXTRACTED)
  - rp:Rev.7.9 [WARRANT-close:far] VISION_META_TAUTA and KAI_IDOU head the verse in Rev_rp.txt: Μετὰ ταῦτα εἶδον, καὶ ἰδού, ὄχλος πολύς (EXTRACTED)
  - sbl:Rev.7.1 [DISCLOSURE-device] the formula in SBLGNT's wording, in Rev_sbl.txt: ⸀Μετὰ τοῦτο εἶδον τέσσαρας ἀγγέλους (EXTRACTED)
  - rp:Rev.7.2 [ANCHOR] a vision formula that stays row-internal under limit (a) of book_strategy_Rev.md (EXTRACTED)
  - rp:Rev.7.3 [QUOTE] the command to wait for the sealing, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.7.4 [QUOTE] the count of the sealed is heard, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.7.5 [ANCHOR] the tribe list starts here, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.7.6 [ANCHOR] a verse of three tribe items, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.7.7 [ANCHOR] three more tribe items, in Rev_rp.txt (EXTRACTED)
strongest_rejected_alternative: Rival: a row boundary at 7:3/7:4, where AUDITION heads 7:4, Καὶ ἤκουσα τὸν ἀριθμὸν τῶν ἐσφραγισμένων (rp:Rev.7.4), turning from what is seen to what is heard, per rev_device_inventory.json (EXTRACTED). I reject it because book_strategy_Rev.md section 2 treats AUDITION as evidence that needs a new speaker or scene, and 7:4 counts the sealed whom 7:3 orders to be sealed (EXTRACTED). A second rival puts a boundary at the RP pilcrow of 7:5, but book_strategy_Rev.md section 6 reads the pilcrows of the tribe list as list items (EXTRACTED). A third rival takes the whole chapter as one row, but 7:9 heads with its own formula and brings a new participant (INFERRED).
literature_type_guess: vision report: four angels, the sealing and the number of the sealed
confidence: medium
strong_or_hebrew_tags_used: []
wj_or_red_letter_considered: false
frontier_flag_considered: false
non_authorizing: true
review_status: pending
parent_collection: P14 (The sealing and the great multitude)
unit_type: vision_report
writer_part: W4
writer_decision_id: W4-7
writer_attempt_id: rev_writer_W4_a1
observed_substrate_signals:
  - VISION_META_TAUTA at 7:1
  - VISION at 7:2
  - AUDITION at 7:4
  - RP pilcrows at 7:5 to 7:8, start and mid-verse
  - RP pilcrow at 7:9
  - SBL signs at 7:1, 7:3, 7:4, 7:5 and 7:8
device_notes: SBLGNT signs fall in this span at 7:1, 7:3, 7:4, 7:5 and 7:8, per pmarks_Rev.json (EXTRACTED). Which manuscripts stand behind these signs is not derivable from the witness texts at hand (UNAVAILABLE). At 7:5 SBLGNT prints ἐκ φυλῆς Ἰούδα δώδεκα χιλιάδες ⸀ἐσφραγισμένοι (sbl:Rev.7.5) for RP Ἐκ φυλῆς Ἰούδα, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.5), and at 7:8 it prints ἐκ φυλῆς Βενιαμὶν δώδεκα χιλιάδες ⸀ἐσφραγισμένοι (sbl:Rev.7.8) for RP ἐκ φυλῆς Βενιαμίν, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.8), per Rev_sbl.txt (EXTRACTED). The number heard is “one hundred forty-four thousand” (web:Rev.7.4) in the WEB, and RP prints ἑκατὸν καὶ τεσσαράκοντα τέσσαρες χιλιάδες (rp:Rev.7.4) where SBLGNT prints ⸀ἑκατὸν τεσσεράκοντα τέσσαρες χιλιάδες (sbl:Rev.7.4), per Rev_sbl.txt (EXTRACTED). RP pilcrow at the verse start of 7:5, 7:6, 7:7 and 7:8, in pmarks_Rev.json (EXTRACTED). RP pilcrow mid-verse at 7:5, twice, at offsets 48 and 83 in pmarks_Rev.json (EXTRACTED). RP pilcrow mid-verse at 7:6, twice, at offsets 33 and 71 in pmarks_Rev.json (EXTRACTED). RP pilcrow mid-verse at 7:7, twice, at offsets 35 and 68 in pmarks_Rev.json (EXTRACTED). RP pilcrow mid-verse at 7:8, twice, at offsets
37 and 71 in pmarks_Rev.json (EXTRACTED). gen_w4_rows.py counts three tribe items opening ἐκ φυλῆς (rp:Rev.7.5) in each of 7:5, 7:6, 7:7 and 7:8, and finds each recorded mid-verse offset within three characters of the head of the second or third item (MEASURED). These pilcrows sit on list items: each informs the list and decides nothing about the row (INFERRED). RP pilcrow at 7:9, the verse after this row, as pmarks_Rev.json records (EXTRACTED). There is no RP pilcrow at 7:1, 7:2, 7:3 or 7:4 in pmarks_Rev.json (EXTRACTED). gen_w4_rows.py re-checks the quotations of this row against the witness files: 25 Greek runs and 1 WEB quotes, 26 of 26 found byte-exact (MEASURED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.
language: G
