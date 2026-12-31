# W9-007, 21:1-21:4: what the first judge decided on this row

finding: L1-W9-005
by: L1
kind: DEFECT
field: strongest_rejected_alternative
objection:
  - book_strategy_Rev.md family table, AUDITION row: 'evidence: opens a row only with a new speaker or scene'; the row restates it as opening a row 'when a new speaker or scene comes with it' (EXTRACTED) and rejects the 21:2/21:3 cut on it.
  - Rev_rp.txt rp:Rev.21.3 opens Καὶ ἤκουσα φωνῆς μεγάλης and introduces speech with λεγούσης; rev_device_inventory.json lists kai_ekousa (AUDITION) at 21:3 and no audition or speech key at 21:1 or 21:2 (check_w9.py C), and the row's own rationale has the voice's words begin at 21:3: the voice is a new speaker, so the cited rule supports the rival rather than rejecting it.
  - 'the people of the city seen in 21:2' is not the text's words: Rev_rp.txt rp:Rev.21.3 reads ἡ σκηνὴ τοῦ θεοῦ μετὰ τῶν ἀνθρώπων (byte-found in RP and, sign-free, in SBLGNT 21:3 by build_w9.py); §8 rule 5 asks for figures named by the text's words.
disposition: correction
reason: Upheld as a defect. W9-007 rejected a cut at 21:2/21:3 by citing the strategy's AUDITION rule, but line 46 of book_strategy_Rev.md reads 'opens a row only with a new speaker or scene', and 21:3 brings a voice that has not spoken before: the hearing verb stands in 21:3 alone in 19:11-21:9, and no speech form stands in 21:1-21:2. So the cited rule allows the rival and does not reject it. The row also called those of 21:3 'the people of the city', where 21:3 has the word for human beings and names no city (§8 rule 5 asks for the text's words). Strongest point the other way: 'only with' states a condition that must be met and not a command to cut, so the rule never required a second row, and the row's real grounds remain (the passed-away verb of 21:1 returning at the end of 21:4 in both witnesses, and the voice's words read with the city of 21:2). The correction keeps those grounds and states the rule truly. L1's text is installed, split so that each sentence carries one tier word; its Greek is sliced by script from Rev_rp.txt 21:3.

finding: L1F-W9-009
by: L1F
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - Row W9-007 rejects a cut at 21:2/21:3 'because book_strategy_Rev.md lists AUDITION as an evidence family that opens a row when a new speaker or scene comes with it'. book_strategy_Rev.md line 46: AUDITION 'opens a row only with a new speaker or scene'.
  - Rev_rp.txt Rev.21.3: Καὶ ἤκουσα φωνῆς μεγάλης ἐκ τοῦ οὐρανοῦ, λεγούσης. No speaker stands in 21:1-21:2 (no speech form there), so the voice is a new speaker and the cited condition is met on its face; the row does not say why it is not.
  - The row's stated reason is continuity of matter, and it calls those of 21:3 'the people of the city seen in 21:2'; Rev.21.3 reads μετὰ τῶν ἀνθρώπων and names no city. The second ground (the passed-away stem in 21:1 and 21:4) is confirmed by s3_check.py stems.
disposition: correction
reason: Upheld. The row's stated reason for keeping 21:3-21:4 with 21:1-21:2 was a strategy rule that, read as written (line 46: 'opens a row only with a new speaker or scene'), is met at 21:3 and so permits the cut. Its second reason spoke of 'the people of the city', and 21:3 names no city. What survives re-measurement is the frame: the passed-away verb stands in 21:1 and 21:4 and nowhere else in 19:11-21:9, in both witnesses. Strongest point for a split: the hearing formula, a new speaker and a speech of two verses are exactly what opens a row elsewhere. I keep the row whole at medium with the rival named as live, as the row itself does, and I do not order a split: the frame encloses the four verses, and the next named speaker, at 21:5, is a firmer edge than the voice of 21:3. The case is moderate; seam_decision_21_2__21_3 gives both sides and what RP and SBLGNT each read at 21:3.

finding: L2-W9-006
by: L2
kind: CONCERN
field: parent_collection
objection:
  - parent_collection is 'P35 (The new heaven and new earth; the voice from the throne)'. In Rev_rp.txt Rev.21.3 the voice is φωνῆς μεγάλης ἐκ τοῦ οὐρανοῦ; in Rev_sbl.txt Rev.21.3 it is φωνῆς μεγάλης ἐκ τοῦ ⸀θρόνου (both sliced by s05_build.py, SBLGNT's sign kept). Rev_web_clean.txt Rev.21.3 has 'out of heaven' and no 'throne' (s04_supp.py section 8: True, False). The title's phrase follows SBLGNT's wording at a sign, not the primary witness and not the WEB face.
  - The voice word (lemma row G5456, TBESG gloss 'voice/sound: voice', tier REPORTED) stands in P35 only at 21:3 (word rows of the part: 19:17 and 21:3 in both witnesses), so the title's voice is the voice of 21:3; the throne of P35 stands at 21:5 (rp:Rev.21.5:6 (N-DSM)), where no voice word stands. book_strategy_Rev.md line 125 itself records the difference at 21:3; rule 4 of section 8 says a title names what the text names.
  - The value equals the plan's title for P35 (strategy_plan_Rev.json parents; s03_analyze.py D: title_matches_plan True) and the same value stands in W9-008. The row's own prose is clean: it quotes RP and discloses SBLGNT's wording at 21:3.
disposition: for_fable_end_review
reason: Not corrected; sent to the end review. parent_collection of W9-007 and W9-008 carries the plan's title for P35, 'The new heaven and new earth; the voice from the throne'. In RP the voice of 21:3 is from heaven (rp:Rev.21.3:6, the heaven noun), in SBLGNT from the throne, at a sign (sbl:Rev.21.3:6), and the WEB has 'out of heaven'. The voice stem stands in P35 at 21:3 alone, and RP's throne of P35 stands at 21:5, where no voice word stands. So if the title means 21:3 it follows the secondary witness against the primary one and the WEB face; if it means the seated one of 21:5 it names a voice where the Greek has a speech formula. Strongest point for leaving it: the field must equal strategy_plan_Rev.json, and both rows' own prose quotes RP and discloses SBLGNT at 21:3. A new title belongs to the strategy's next version; no correction of mine may select a reading, and this one would. What would settle it: the strategy author's statement of which verse the phrase names.

## A point the first judge settled between the two Greek reviewers
finding_id: []
verses: Rev.21.1-Rev.21.4
finding: boundary_rationale: 'The voice speaks of God in the third person' (L2: HOLDS; L2O: UNAVAILABLE)
what: DISAGREEMENT
ruling: upheld
reason: Different verdicts on one claim. L2O cited only rp:Rev.21.3:12, a noun (N-GSM), which carries no person, hence its UNAVAILABLE. L2 cited the verbs as well: rp:Rev.21.3:17 V-FAI-3S and rp:Rev.21.3:29 V-FDI-3S (re-measured, REPORTED). The layer supports the third-person verbs; that the voice 'speaks of God in the third person' is the row's reading (INFERRED, as the row says). L2's HOLDS is upheld; the row needs no change.
