# Question Q5: confidence at 7:1-7:8 and 7:9-7:12, and the rejected rivals at 8:1 and 8:2

The rows 7:1-7:8 (medium) and 7:9-7:12 (high) meet at 7:8/7:9, an edge the make-up judge ruled high; the other edge of 7:9-7:12, at 7:12/7:13, was ruled medium. The strategy says a row's confidence is not higher than its weaker seam allows. Rule whether both confidences stand. Then rule whether the sentences at 8:1 and 8:2-8:5 that set the rivals aside give a real reason, and correct them if not.
Say what each reading of the evidence would require, give the strongest case for each side, decide, and say what would change your decision.

### Strategy lines, copied (book_strategy_Rev.md)

- line 233: Seam grade and row confidence (method record, open question on seam grades; a working rule, for Fable). A row's confidence is not higher than its weaker seam allows: a row whose first or last verse stands on a C-graded parent seam is not graded above medium unless its warrant names the recorded rival and the evidence against it. The number of rows this moves is to be recorded at the first review round.

## The accepted rows

### Row W4-007, Rev.7.1-Rev.7.8

- **decision_id**: W4-007
- **span**: Rev.7.1-Rev.7.8
- **boundary_rationale**: Onset, near side of 6:17/7:1: the kings' speech ends on its question, καὶ τίς δύναται σταθῆναι (rp:Rev.6.17), and rev_device_inventory.json lists no closing-family formula in 6:17 (EXTRACTED). Onset, far side: 7:1 heads with VISION_META_TAUTA, Καὶ μετὰ τοῦτο εἶδον τέσσαρας ἀγγέλους (rp:Rev.7.1), and four angels holding the winds enter as new participants, from Rev_rp.txt (EXTRACTED). SBLGNT opens the verse without the first word, ⸀Μετὰ τοῦτο εἶδον τέσσαρας ἀγγέλους (sbl:Rev.7.1), so the formula stands in both witnesses, per Rev_sbl.txt (EXTRACTED). No RP pilcrow stands at 7:1, where a chapter starts, in pmarks_Rev.json, and I conclude nothing from that (EXTRACTED). The onset therefore rests on the far side's formula, which is one reason the row holds medium (INFERRED). Inside the row 7:2 heads with VISION, Καὶ εἶδον ἄλλον ἄγγελον (rp:Rev.7.2), but the four angels of 7:1 continue as the ones addressed, τοῖς τέσσαρσιν ἀγγέλοις (rp:Rev.7.2), so under limit (a) of book_strategy_Rev.md section 2 it is row-internal (EXTRACTED). The sealing awaited in σφραγίσωμεν τοὺς δούλους (rp:Rev.7.3) is answered by the number
 heard at 7:4, Καὶ ἤκουσα τὸν ἀριθμὸν τῶν ἐσφραγισμένων (rp:Rev.7.4), and gen_w4_rows.py finds the sealing stem in both verses on the RP skeleton (MEASURED). The tribe list opens and closes on the same word, Ἐκ φυλῆς Ἰούδα, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.5) and ἐκ φυλῆς Βενιαμίν, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.8), as gen_w4_rows.py confirms on the skeleton (MEASURED). Close, near side of 7:8/7:9: the list ends at 7:8 with that participle (INFERRED). Close, far side: 7:9 heads with VISION_META_TAUTA and KAI_IDOU, Μετὰ ταῦτα εἶδον, καὶ ἰδού, ὄχλος πολύς (rp:Rev.7.9), and the multitude enters as a new participant, in Rev_rp.txt (EXTRACTED). At 7:9 an RP pilcrow stands, and it informs this close without settling it (INFERRED).
- **boundary_evidence_refs**:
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
- **strongest_rejected_alternative**: Rival: a row boundary at 7:3/7:4, where AUDITION heads 7:4, Καὶ ἤκουσα τὸν ἀριθμὸν τῶν ἐσφραγισμένων (rp:Rev.7.4), turning from what is seen to what is heard, per rev_device_inventory.json (EXTRACTED). I reject it because book_strategy_Rev.md section 2 treats AUDITION as evidence that needs a new speaker or scene, and 7:4 counts the sealed whose sealing 7:3 names (EXTRACTED). A second rival puts a boundary at the RP pilcrow of 7:5, but book_strategy_Rev.md section 6 reads the eight mid-verse pilcrows of the tribe list as list items (EXTRACTED). The verse-start pilcrow of 7:5 stands on the first item of that list, and I read it the same way (INFERRED). A third rival takes the whole chapter as one row, but 7:9 heads with its own formula and brings a new participant (INFERRED).
- **literature_type_guess**: vision report: four angels, the sealing and the number of the sealed
- **confidence**: medium
- **strong_or_hebrew_tags_used**:
- **wj_or_red_letter_considered**: false
- **frontier_flag_considered**: false
- **parent_collection**: P14 (The sealing and the great multitude)
- **unit_type**: vision_report
- **writer_part**: W4
- **observed_substrate_signals**:
  - VISION_META_TAUTA at 7:1
  - VISION at 7:2
  - AUDITION at 7:4
  - RP pilcrows at 7:5 to 7:8, start and mid-verse
  - RP pilcrow at 7:9
  - SBL signs at 7:1, 7:3, 7:4, 7:5 and 7:8
- **device_notes**: SBLGNT signs fall in this span at 7:1, 7:3, 7:4, 7:5 and 7:8, per pmarks_Rev.json (EXTRACTED). Which manuscripts stand behind these signs is not derivable from the witness texts at hand (UNAVAILABLE). At 7:5 SBLGNT prints ἐκ φυλῆς Ἰούδα δώδεκα χιλιάδες ⸀ἐσφραγισμένοι (sbl:Rev.7.5) for RP Ἐκ φυλῆς Ἰούδα, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.5), and at 7:8 it prints ἐκ φυλῆς Βενιαμὶν δώδεκα χιλιάδες ⸀ἐσφραγισμένοι (sbl:Rev.7.8) for RP ἐκ φυλῆς Βενιαμίν, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.8), per Rev_sbl.txt (EXTRACTED). The number heard is “one hundred forty-four thousand” (web:Rev.7.4) in the WEB, and RP prints ἑκατὸν καὶ τεσσαράκοντα τέσσαρες χιλιάδες (rp:Rev.7.4) where SBLGNT prints ⸀ἑκατὸν τεσσεράκοντα τέσσαρες χιλιάδες (sbl:Rev.7.4), per Rev_sbl.txt (EXTRACTED). RP pilcrow at the verse start of 7:5, 7:6, 7:7 and 7:8, in pmarks_Rev.json (EXTRACTED). RP pilcrow mid-verse at 7:5, twice, at offsets 48 and 83 in pmarks_Rev.json (EXTRACTED). RP pilcrow mid-verse at 7:6, twice, at offsets 33 and 71 in pmarks_Rev.json (EXTRACTED). RP pilcrow mid-verse at 7:7, twice, at offsets 35 and 68 in pmarks_Rev.json (EXT
RACTED). RP pilcrow mid-verse at 7:8, twice, at offsets 37 and 71 in pmarks_Rev.json (EXTRACTED). gen_w4_rows.py counts three tribe items opening ἐκ φυλῆς (rp:Rev.7.5) in each of 7:5, 7:6, 7:7 and 7:8, and finds each recorded mid-verse offset within three characters of the head of the second or third item (MEASURED). These pilcrows sit on list items: each informs the list and decides nothing about the row (INFERRED). RP pilcrow at 7:9, the verse after this row, as pmarks_Rev.json records (EXTRACTED). There is no RP pilcrow at 7:1, 7:2, 7:3 or 7:4 in pmarks_Rev.json (EXTRACTED). gen_w4_rows.py re-checks the quotations of this row against the witness files: 25 Greek runs and 1 WEB quotes, 26 of 26 found byte-exact (MEASURED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

### Row W4-008, Rev.7.9-Rev.7.12

- **decision_id**: W4-008
- **span**: Rev.7.9-Rev.7.12
- **boundary_rationale**: Onset, near side of 7:8/7:9: the tribe list ends ἐκ φυλῆς Βενιαμίν, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.8), closing the count of the sealed, in Rev_rp.txt (EXTRACTED). Onset, far side: 7:9 heads with VISION_META_TAUTA and KAI_IDOU, Μετὰ ταῦτα εἶδον, καὶ ἰδού, ὄχλος πολύς (rp:Rev.7.9), and the multitude, a new participant, stands ἐνώπιον τοῦ θρόνου (rp:Rev.7.9), in Rev_rp.txt (EXTRACTED). The RP pilcrow at 7:9 informs this onset and decides nothing alone (INFERRED). Inside the row the multitude cries out, καὶ κράζουσιν φωνῇ μεγάλῃ, λέγοντες (rp:Rev.7.10), and the angels respond as another group with narrative verbs of a new subject, Καὶ πάντες οἱ ἄγγελοι εἱστήκεισαν (rp:Rev.7.11) and καὶ προσεκύνησαν (rp:Rev.7.11), before they speak, λέγοντες, Ἀμήν (rp:Rev.7.12), from Rev_rp.txt (EXTRACTED). Close, near side of 7:12/7:13: the angels' speech ends on AMEN after the duration phrase of DOXOLOGY, εἰς τοὺς αἰῶνας τῶν αἰώνων (rp:Rev.7.12) and Ἀμήν (rp:Rev.7.12), both families listed at 7:12 in rev_device_inventory.json (EXTRACTED). Close, far side: 7:13 opens with a narrative verb of a new subject and a speech 
formula addressed to the seer, Καὶ ἀπεκρίθη εἷς ἐκ τῶν πρεσβυτέρων, λέγων μοι (rp:Rev.7.13), an amen followed by a change of addressee (INFERRED). At 7:13 an RP pilcrow stands, and it informs the close without settling it (INFERRED). The acclamations of 7:10 and 7:12 stay with the scene they answer, opened by the vision formula of 7:9, so the row is a throne scene and not a hymn row (INFERRED). The onset has its formulae, its new participant and its RP pilcrow all on 7:9, after a list that 7:8 closes, and the close has an amen at 7:12 on one side and a new speaker with an RP pilcrow at 7:13 on the other, which is why the row stands at high (INFERRED).
- **boundary_evidence_refs**:
  - rp:Rev.7.9 [WARRANT-onset:near] VISION_META_TAUTA and KAI_IDOU head the verse in Rev_rp.txt: Μετὰ ταῦτα εἶδον, καὶ ἰδού, ὄχλος πολύς (EXTRACTED)
  - rp:Rev.7.8 [WARRANT-onset:far] the tribe list ends on its framing participle, in Rev_rp.txt: ἐκ φυλῆς Βενιαμίν, δώδεκα χιλιάδες ἐσφραγισμέναι (EXTRACTED)
  - rp:Rev.7.12 [WARRANT-close:near] AMEN ends the angels' acclamation, in Rev_rp.txt: Ἀμήν (EXTRACTED)
  - rp:Rev.7.13 [WARRANT-close:far] a new speaker and a speech formula to the seer, in Rev_rp.txt: Καὶ ἀπεκρίθη εἷς ἐκ τῶν πρεσβυτέρων, λέγων μοι (EXTRACTED)
  - rp:Rev.7.10 [QUOTE] the multitude's loud cry, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.7.11 [QUOTE] the angels enter as a new subject, in Rev_rp.txt (EXTRACTED)
- **strongest_rejected_alternative**: Rival: 7:9-7:17 as one row, since the elder's question returns to the robes of 7:9, περιβεβλημένους στολὰς λευκάς (rp:Rev.7.9) and οἱ περιβεβλημένοι τὰς στολὰς τὰς λευκάς (rp:Rev.7.13), whose robe words gen_w4_rows.py finds in both verses (MEASURED). I reject it because 7:13 turns from the scene to a dialogue with the seer after an amen, and book_strategy_Rev.md section 6 names 7:13-7:17 among its interpretation examples (EXTRACTED). A second rival splits the acclamations, 7:9-7:10 against 7:11-7:12, but item 3 of section 2 in book_strategy_Rev.md keeps a hymn in the row of the scene it answers, and 7:11 heads with no formula (EXTRACTED).
- **literature_type_guess**: throne scene: the multitude and the angels' acclamations
- **confidence**: high
- **strong_or_hebrew_tags_used**:
- **wj_or_red_letter_considered**: false
- **frontier_flag_considered**: false
- **parent_collection**: P14 (The sealing and the great multitude)
- **unit_type**: throne_scene
- **writer_part**: W4
- **observed_substrate_signals**:
  - VISION_META_TAUTA at 7:9
  - KAI_IDOU at 7:9
  - NATIONS_LIST at 7:9
  - AMEN at 7:12
  - DOXOLOGY at 7:12
  - RP pilcrow at 7:9
  - RP pilcrow at 7:13
  - SBL sign at 7:9
- **device_notes**: SBLGNT prints three signs at 7:9, the sign verse of this span in pmarks_Rev.json (EXTRACTED). There is no SBL sign at 7:10, 7:11 or 7:12 in pmarks_Rev.json (EXTRACTED). The manuscript support behind those signs is UNAVAILABLE, no apparatus being staged (UNAVAILABLE). At 7:10 SBLGNT prints καὶ κράζουσι φωνῇ μεγάλῃ λέγοντες (sbl:Rev.7.10) for RP καὶ κράζουσιν φωνῇ μεγάλῃ, λέγοντες (rp:Rev.7.10), and at 7:11 καὶ ἔπεσαν (sbl:Rev.7.11) for RP καὶ ἔπεσον (rp:Rev.7.11), per Rev_sbl.txt (EXTRACTED). The tribe list closing at 7:8 reads ἐκ φυλῆς Βενιαμὶν δώδεκα χιλιάδες ⸀ἐσφραγισμένοι (sbl:Rev.7.8) in SBLGNT for RP ἐκ φυλῆς Βενιαμίν, δώδεκα χιλιάδες ἐσφραγισμέναι (rp:Rev.7.8), per Rev_sbl.txt (EXTRACTED). RP pilcrow at 7:9, at the head of this row, in pmarks_Rev.json (EXTRACTED). RP pilcrow at 7:13, the verse after this row, as pmarks_Rev.json records (EXTRACTED). No RP pilcrow stands at 7:10, 7:11 or 7:12 in pmarks_Rev.json (EXTRACTED). Both pilcrows inform seams that formulae and speakers also carry, and neither decides one (INFERRED). Re-check by gen_w4_rows.py: of 23 Greek runs and 0 WEB quotes in this row, 23 of 23 ma
tch Rev_rp.txt, Rev_sbl.txt or Rev_web_clean.txt byte for byte (MEASURED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

### Row W4-010, Rev.8.1-Rev.8.1

- **decision_id**: W4-010
- **span**: Rev.8.1-Rev.8.1
- **boundary_rationale**: Onset, near side of 7:17/8:1: the elder's speech ends on καὶ ἐξαλείψει ὁ θεὸς πᾶν δάκρυον ἐκ τῶν ὀφθαλμῶν αὐτῶν (rp:Rev.7.17), and rev_device_inventory.json lists no closing-family formula in 7:17 (EXTRACTED). Onset, far side: 8:1 heads with the SEAL formula and its ordinal, Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (rp:Rev.8.1), where SBLGNT prints Καὶ ⸀ὅταν ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (sbl:Rev.8.1), from Rev_rp.txt and Rev_sbl.txt (EXTRACTED). No RP pilcrow stands at 8:1, where a chapter starts, in pmarks_Rev.json, and I conclude nothing from that (EXTRACTED). The verse goes on, ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον (rp:Rev.8.1), in the WEB “there was silence in heaven for about half an hour” (web:Rev.8.1), the text's own time words, from Rev_rp.txt and Rev_web_clean.txt (EXTRACTED). Close, near side of 8:1/8:2: the silence clause completes the verse (INFERRED). Close, far side: 8:2 heads with VISION, Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (rp:Rev.8.2), and seven angels enter as new participants, and the device-onset rule of strategy_plan_Rev.json lets such a formula open a row when what precedes it has closed 
(EXTRACTED). No RP pilcrow stands at 8:2 in pmarks_Rev.json (EXTRACTED). By pmarks_Rev.json the RP pilcrow before this row is at 7:13 and the next RP pilcrow is at 8:3 (EXTRACTED). That there is no RP pilcrow at 8:2 informs the close of this row against it and decides nothing by itself (INFERRED). A one-verse row here is a candidate of book_strategy_Rev.md section 6, and its warrant is its own SEAL formula and ordinal on the near face and the VISION formula of 8:2 on the far face (EXTRACTED). My confidence is moderate to low because the onset stands on a C-graded parent seam whose recorded rival keeps 8:1 with the six seals, and two rivals inside this parent contest the close (INFERRED).
- **boundary_evidence_refs**:
  - rp:Rev.8.1 [WARRANT-onset:near] SEAL formula with the ordinal heads the verse in Rev_rp.txt: Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (EXTRACTED)
  - rp:Rev.7.17 [WARRANT-onset:far] the elder's speech ends, in Rev_rp.txt: καὶ ἐξαλείψει ὁ θεὸς πᾶν δάκρυον ἐκ τῶν ὀφθαλμῶν αὐτῶν (EXTRACTED)
  - rp:Rev.8.1 [WARRANT-close:near] the silence clause ends the verse, in Rev_rp.txt: ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον (EXTRACTED)
  - rp:Rev.8.2 [WARRANT-close:far] VISION heads the verse with new participants, in Rev_rp.txt: Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (EXTRACTED)
  - sbl:Rev.8.1 [DISCLOSURE-device] the SEAL formula in SBLGNT's wording, in Rev_sbl.txt: Καὶ ⸀ὅταν ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην (EXTRACTED)
- **strongest_rejected_alternative**: Rival: 8:1-8:2 as one row, following the RP layout, so that the trumpets given at 8:2, καὶ ἐδόθησαν αὐτοῖς ἑπτὰ σάλπιγγες (rp:Rev.8.2), stand in the seventh seal's row (INFERRED). No RP pilcrow stands at 8:2 in that layout, by pmarks_Rev.json (EXTRACTED). RP pilcrow at 8:3 in pmarks_Rev.json, where the RP layout breaks next (EXTRACTED). Section 1 of book_strategy_Rev.md leaves open whether a septet contains what stands between its sixth and seventh members, and rule 12 of section 8 there keeps a series row to its ordinal and the register (EXTRACTED). I reject the rival because joining 8:2 to the seventh seal would assert by grouping that the giving of the trumpets belongs to that seal, which is a containment claim (INFERRED). The rival 8:1-8:5 whole falls on the same ground, and 8:2 stands in the cal_no_onset list of strategy_plan_Rev.json, where a vision formula at the head of its verse may open a row (EXTRACTED). The parent-level rival at 7:17/8:1 that keeps the seventh seal with the six cannot be a row here and stays with Fable (INFERRED).
- **literature_type_guess**: seal vision: the seventh seal and the silence
- **confidence**: medium_low
- **strong_or_hebrew_tags_used**:
- **wj_or_red_letter_considered**: false
- **frontier_flag_considered**: true
- **parent_collection**: P15 (The seventh seal, the seven trumpets given, the altar (transition))
- **unit_type**: septet_member
- **writer_part**: W4
- **observed_substrate_signals**:
  - SEAL at 8:1
  - VISION at 8:2
  - SBL sign at 8:1
- **device_notes**: SBLGNT prints a sign at 8:1, the one sign verse of this one-verse span in pmarks_Rev.json (EXTRACTED). What stands behind it is UNAVAILABLE, as no apparatus is staged (UNAVAILABLE). There is no RP pilcrow at 8:1 or 8:2 in pmarks_Rev.json (EXTRACTED). The series register of book_strategy_Rev.md section 5 (6:1 6:3 6:5 6:7 6:9 6:12 8:1) carries the seventh seal here, the text's ἑβδόμην (rp:Rev.8.1), and this row says nothing of what the series holds between members (EXTRACTED). For Fable's end review: which way 8:1 faces, toward the six seals, alone, or toward 8:2-8:5, one of the for_fable_end_review questions of strategy_plan_Rev.json (EXTRACTED). gen_w4_rows.py re-checks the quotations of this row against the witness files: 14 Greek runs and 1 WEB quotes, 15 of 15 found byte-exact (MEASURED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

### Row W4-011, Rev.8.2-Rev.8.5

- **decision_id**: W4-011
- **span**: Rev.8.2-Rev.8.5
- **boundary_rationale**: Onset, near side of 8:1/8:2: the seventh seal's clause ends 8:1, ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον (rp:Rev.8.1), in Rev_rp.txt (EXTRACTED). Onset, far side: 8:2 heads with VISION, Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (rp:Rev.8.2), the seven angels enter as new participants, and they receive καὶ ἐδόθησαν αὐτοῖς ἑπτὰ σάλπιγγες (rp:Rev.8.2), from Rev_rp.txt (EXTRACTED). I find no RP pilcrow at 8:2 in pmarks_Rev.json (EXTRACTED). The usage notes of rev_device_inventory.json call the bare vision formula frequent and weak evidence alone (EXTRACTED). This onset therefore rests on that weak formula together with the new participants (INFERRED). Inside the row another angel comes, Καὶ ἄλλος ἄγγελος ἦλθεν (rp:Rev.8.3), and stands at the altar, καὶ ἐστάθη ἐπὶ τοῦ θυσιαστηρίου (rp:Rev.8.3), from Rev_rp.txt (EXTRACTED). The RP pilcrow at 8:3 is interior: it informs a turn to the altar angel and decides nothing alone (INFERRED). The phrase ἐνώπιον τοῦ θεοῦ (rp:Rev.8.2) of 8:2 stands again at the end of 8:4, ἐνώπιον τοῦ θεοῦ (rp:Rev.8.4), which gen_w4_rows.py finds on the RP skeleton (MEASURED). I read the altar scene as keep
ing the setting that 8:2 names (INFERRED). Close, near side of 8:5/8:6: the angel throws to the earth, καὶ ἔβαλεν εἰς τὴν γῆν (rp:Rev.8.5), and THEOPHANY_CATALOGUE ends the verse, καὶ ἐγένοντο βρονταὶ καὶ φωναὶ καὶ ἀστραπαὶ καὶ σεισμός (rp:Rev.8.5), which book_strategy_Rev.md section 2 counts as closing-side texture at 8:5 (EXTRACTED). Close, far side: 8:6 resumes the seven angels and their trumpets, Καὶ οἱ ἑπτὰ ἄγγελοι οἱ ἔχοντες τὰς ἑπτὰ σάλπιγγας (rp:Rev.8.6), with no family of rev_device_inventory.json at its head (EXTRACTED). gen_w4_rows.py finds the angel and trumpet words of 8:2 again in 8:6 (MEASURED). This close is the C-graded parent seam 8:5/8:6 of book_strategy_Rev.md section 5, whose recorded rival runs 8:2-8:6 on with the altar scene inside, so my confidence in this row is weak (EXTRACTED).
- **boundary_evidence_refs**:
  - rp:Rev.8.2 [WARRANT-onset:near] VISION heads the verse in Rev_rp.txt: Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους (EXTRACTED)
  - rp:Rev.8.1 [WARRANT-onset:far] the seventh seal's silence clause, in Rev_rp.txt: ἐγένετο σιγὴ ἐν τῷ οὐρανῷ ὡς ἡμιώριον (EXTRACTED)
  - rp:Rev.8.5 [WARRANT-close:near] THEOPHANY_CATALOGUE ends the verse in Rev_rp.txt: καὶ ἐγένοντο βρονταὶ καὶ φωναὶ καὶ ἀστραπαὶ καὶ σεισμός (EXTRACTED)
  - rp:Rev.8.6 [WARRANT-close:far] the seven angels of 8:2 resume, in Rev_rp.txt: Καὶ οἱ ἑπτὰ ἄγγελοι οἱ ἔχοντες τὰς ἑπτὰ σάλπιγγας (EXTRACTED)
  - rp:Rev.8.3 [QUOTE] another angel comes to the altar, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.8.4 [QUOTE] the setting phrase of 8:2 returns, in Rev_rp.txt (EXTRACTED)
- **strongest_rejected_alternative**: Rival: 8:3-8:5 as the row, with 8:2 joined to 8:1, following the RP pilcrow at 8:3 and the new participant Καὶ ἄλλος ἄγγελος ἦλθεν (rp:Rev.8.3), per pmarks_Rev.json (EXTRACTED). By section 1 of book_strategy_Rev.md the spine says nothing of what a septet contains between its sixth and seventh members, and its section 8 rule 12 keeps a series row from saying what the series contains between members (EXTRACTED). I reject this rival because it would put the giving of the trumpets in the seventh seal's row, a containment claim made by grouping, and would part 8:2 from the 8:6 that resumes it (INFERRED). The recorded parent rival 8:2-8:6 cannot be a row because 8:6 heads the next parent, and it remains the strongest reading against this close (INFERRED).
- **literature_type_guess**: vision report: seven angels given trumpets, the altar angel and the censer
- **confidence**: low
- **strong_or_hebrew_tags_used**:
- **wj_or_red_letter_considered**: false
- **frontier_flag_considered**: true
- **parent_collection**: P15 (The seventh seal, the seven trumpets given, the altar (transition))
- **unit_type**: vision_report
- **writer_part**: W4
- **observed_substrate_signals**:
  - VISION at 8:2
  - KAI_EDOTHE at 8:3
  - THEOPHANY_CATALOGUE at 8:5
  - RP pilcrow at 8:3
  - RP pilcrow at 8:6
  - SBL sign at 8:3
- **device_notes**: SBLGNT sign verse here, per pmarks_Rev.json: 8:3 (EXTRACTED). pmarks_Rev.json lists no SBL sign at 8:2, 8:4 or 8:5 (EXTRACTED). The manuscript support behind that sign is UNAVAILABLE, no apparatus being staged (UNAVAILABLE). The WEB closes the verse “Thunders, sounds, lightnings, and an earthquake followed” (web:Rev.8.5), from Rev_web_clean.txt (EXTRACTED). RP pilcrow at 8:3, inside this row, in pmarks_Rev.json (EXTRACTED). RP pilcrow at 8:6, the verse after this row, as pmarks_Rev.json records (EXTRACTED). No RP pilcrow stands at 8:2, 8:4 or 8:5 in pmarks_Rev.json (EXTRACTED). The pilcrow at 8:6 informs the parent seam beside the resumption and decides nothing by itself (INFERRED). For Fable's end review: which way 8:2-8:5 faces, and whether the parent seam belongs at 8:5/8:6 or the angels of 8:2 and 8:6 hold one unit (INFERRED). Re-check by gen_w4_rows.py: of 15 Greek runs and 1 WEB quotes in this row, 16 of 16 match Rev_rp.txt, Rev_sbl.txt or Rev_web_clean.txt byte for byte (MEASURED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution t
erms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.
