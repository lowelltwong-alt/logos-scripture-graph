# Question Q4: the seam 11:18/11:19

Verse 11:19 (the temple opened in heaven) stands in the accepted row with 11:15-11:18; the Byzantine text prints a pilcrow at 11:19 and none at 12:1. Rule whether 11:19 closes the seventh trumpet's row or opens what follows.
Say what each reading of the evidence would require, give the strongest case for each side, decide, and say what would change your decision.

### Strategy lines, copied (book_strategy_Rev.md)

- line 12: 2. Transition parents. Four passages carry devices that face both ways. Each is its own parent, so that neither neighbour claims it: P15 8:1-8:5, P20 11:15-11:19, P27 15:1-15:8 and P37 22:6-22:9. Which way each verse inside them faces is a row question, argued from both sides (§7).
- line 23: - Interlocking shape. ADOPTED as the transition parents. For: 8:1 carries the SEAL formula with its ordinal and 8:2 already gives the trumpets, which 8:6 resumes after 8:3-8:5; 11:15 carries the TRUMPET formula, and 11:19 shares ὤφθη with 12:1 and 12:3 (the three verses that carry that verb form; MEASURED) and Καὶ ἠνοίγη with 15:5; 15:1 carries the third of three verses with the word sign in that form (12:1 12:3 15:1; MEASURED) and 15:5 a vision formula. Against: a hinge is a reader's construct; the bytes show devices on both sides and do not say which side governs.
- line 145: Overlay, MEASURED by gen_strategy.py: 19 of the 38 parent openings carry an RP verse-start pilcrow, and 46 pilcrows open no parent (most open septet-member rows or epilogue turns). RP sets no pilcrow at 4:1, 5:1, 6:1, 7:1, 8:1, 10:1, 12:1, 13:1, 14:1, 15:1, 16:1, 17:1, 18:1, 19:1, 20:1 or 21:1; it sets one at 11:19, one verse before 12:1, and at 8:13. No first verse of any chapter carries an RP verse-start pilcrow in this staging, 1:1 included (MEASURED by check lane C2 and by the BOSS lane, m1.py, from pmarks_Rev.json rp_paragraph_starts; REPORTED here). The cause is UNAVAILABLE (the RP source file is not pinned to these lanes), so the absence of a pilcrow at a chapter's first verse is disclosed and counts neither for nor against a seam: wherever §5 or §7 writes no pilcrow of a chapter's first verse, read it as that disclosure and not as counter-evidence. 36 of the 38 parent openings coincide with a WEB paragraph start (the exceptions are 8:13 and 22:10). That coincidence is disclosed, not used: WEB paragraphing never drives or corroborates (E-23), and each seam in §5 names a text signal of the Greek that stands without
 it. A reviewer tests independence seam by seam, not by the coincidence count.

## The accepted rows

### Row W6-001, Rev.11.15-Rev.11.19

- **decision_id**: W6-001
- **span**: Rev.11.15-Rev.11.19
- **boundary_rationale**: Onset at 11:15: the trumpet formula with the text's own ordinal, Καὶ ὁ ἕβδομος ἄγγελος ἐσάλπισεν (rp:Rev.11.15), opens the verse in Rev_rp.txt (EXTRACTED). The verse before it opens with the notice Ἡ οὐαὶ ἡ δευτέρα ἀπῆλθεν (rp:Rev.11.14), which rev_device_inventory.json lists as WOE_DEPARTED (EXTRACTED). That verse ends on the announcement ἡ οὐαὶ ἡ τρίτη, ἰδού, ἔρχεται ταχύ (rp:Rev.11.14), as Rev_rp.txt prints it (EXTRACTED). pmarks_Rev.json records an RP pilcrow at 11:15 (EXTRACTED). From that mark I conclude that RP's paragraphing agrees with this onset (INFERRED). The row keeps together the voices that answer the trumpet, φωναὶ μεγάλαι ἐν τῷ οὐρανῷ (rp:Rev.11.15), the elders' worship, καὶ προσεκύνησαν τῷ θεῷ (rp:Rev.11.16), and their thanksgiving, λέγοντες, Εὐχαριστοῦμέν σοι (rp:Rev.11.17), which runs to καὶ διαφθεῖραι τοὺς διαφθείροντας τὴν γῆν (rp:Rev.11.18), as Rev_rp.txt prints them (EXTRACTED). The thanksgiving ends there, since 11:19 turns to a narrative verb with a new subject (INFERRED). 11:19 opens Καὶ ἠνοίγη ὁ ναὸς τοῦ θεοῦ (rp:Rev.11.19) and ends with the storm catalogue καὶ ἐγένοντο ἀστραπαὶ 
καὶ φωναὶ καὶ βρονταὶ καὶ χάλαζα μεγάλη (rp:Rev.11.19), where SBLGNT prints καὶ ἐγένοντο ἀστραπαὶ καὶ φωναὶ καὶ βρονταὶ ⸂καὶ σεισμὸς⸃ καὶ χάλαζα μεγάλη (sbl:Rev.11.19), as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED). Seen from 11:18, the catalogue gives 11:19 a closing shape, and book_strategy_Rev.md ends the transition parent 8:1-8:5 on the same family at 8:5 (INFERRED). Seen from 12:1, 11:19 shares its second verb, ὤφθη (rp:Rev.11.19), with the two sign verses that follow (INFERRED). build_w6.py sweeps RP over 11:15-13:18 and finds that verb at 3 verses, 11:19, 12:1 and 12:3 (MEASURED). The row holds 11:19 with 11:15-11:18 because the catalogue closes the verse and 12:1 opens a new participant, γυνὴ περιβεβλημένη τὸν ἥλιον (rp:Rev.12.1), under its own formula, and which way 11:19 faces stays open for Fable (INFERRED). pmarks_Rev.json records an RP pilcrow at 11:19 (EXTRACTED). From that interior mark I conclude that RP's paragraphing offers a seam inside the row at 11:18/11:19, which this row weighs as its rival (INFERRED).
- **boundary_evidence_refs**:
  - rp:Rev.11.15 [WARRANT-onset:near] TRUMPET with the text's ordinal, Καὶ ὁ ἕβδομος ἄγγελος ἐσάλπισεν, opens the verse in Rev_rp.txt (EXTRACTED)
  - rp:Rev.11.14 [WARRANT-onset:far] the WOE_DEPARTED notice Ἡ οὐαὶ ἡ δευτέρα ἀπῆλθεν opens the verse before, which ends on the announcement of the third woe, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.11.19 [WARRANT-close:near] the THEOPHANY_CATALOGUE καὶ ἐγένοντο ἀστραπαὶ καὶ φωναὶ καὶ βρονταὶ καὶ χάλαζα μεγάλη ends the verse, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.12.1 [WARRANT-close:far] SIGN_OPHTHE with a new participant, Καὶ σημεῖον μέγα ὤφθη ἐν τῷ οὐρανῷ, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.11.19 [WARRANT-rival:near] 11.18/11.19 the temple verse Καὶ ἠνοίγη ὁ ναὸς τοῦ θεοῦ weighed as a row of its own or as facing forward, left to Fable (INFERRED)
  - rp:Rev.11.16-Rev.11.18 [QUOTE] the elders' worship and thanksgiving, quoted in the rationale from Rev_rp.txt (EXTRACTED)
  - sbl:Rev.11.19 [DISCLOSURE-note] SBLGNT prints the catalogue with two more words inside its signs, καὶ ἐγένοντο ἀστραπαὶ καὶ φωναὶ καὶ βρονταὶ ⸂καὶ σεισμὸς⸃ καὶ χάλαζα μεγάλη, in Rev_sbl.txt (EXTRACTED)
- **strongest_rejected_alternative**: Rival seam 11:18/11:19: 11:19 as a one-verse row, or 11:19 joined to 12:1, because the verb of καὶ ὤφθη ἡ κιβωτὸς τῆς διαθήκης (rp:Rev.11.19) returns in Καὶ σημεῖον μέγα ὤφθη (rp:Rev.12.1), as Rev_rp.txt prints it (EXTRACTED). book_strategy_Rev.md records this seam in §5 as the rival for the parent that opens at 12:1, and in §1 asks that the transition verses be argued from both sides (EXTRACTED). Declined because 11:19 ends on the catalogue while 12:1 brings the woman under a new formula (INFERRED). The rival stays live, and the frontier flag is set for that reason (INFERRED).
- **literature_type_guess**: numbered septet member with heavenly voices, the elders' hymn and a theophany close
- **confidence**: medium_low
- **strong_or_hebrew_tags_used**:
- **wj_or_red_letter_considered**: false
- **frontier_flag_considered**: true
- **parent_collection**: P20 (The seventh trumpet, the hymn, the temple opened (transition))
- **unit_type**: septet_member
- **writer_part**: W6
- **observed_substrate_signals**:
  - TRUMPET 11:15 with ordinal
  - DOXOLOGY 11:15 off the head of the verse
  - PANTOKRATOR_TITLE 11:17
  - THEOPHANY_CATALOGUE 11:19
  - RP pilcrow 11:15
  - RP pilcrow 11:19
  - WOE_DEPARTED 11:14 before the row
  - SBLGNT signs 11:15 11:16 11:18 11:19
- **device_notes**: Series register (book_strategy_Rev.md §5): 11:15 is the seventh trumpet, and the text gives the ordinal as ἕβδομος (rp:Rev.11.15) (EXTRACTED). The notice at 11:14 also announces ἡ οὐαὶ ἡ τρίτη, ἰδού, ἔρχεται ταχύ (rp:Rev.11.14), where SBLGNT prints ⸂ἰδοὺ ἡ οὐαὶ ἡ τρίτη⸃ ἔρχεται ταχύ (sbl:Rev.11.14), as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED). The series register in book_strategy_Rev.md records no notice that a third woe has passed (EXTRACTED). Where the third woe stands is left undecided here, as §8 rule 12 of book_strategy_Rev.md asks (EXTRACTED). rev_device_inventory.json lists TRUMPET and DOXOLOGY at 11:15, PANTOKRATOR_TITLE at 11:17 and THEOPHANY_CATALOGUE at 4:5, 8:5, 11:19 and 16:18 (EXTRACTED). The title stands as κύριε ὁ θεὸς ὁ παντοκράτωρ (rp:Rev.11.17) in Rev_rp.txt (EXTRACTED). rev_device_inventory.json lists DOXOLOGY as a closing candidate, and its formula stands inside 11:15 after the head of the verse (EXTRACTED). From that position I conclude that the onset holds (INFERRED). SBLGNT sign verses in this span (pmarks_Rev.json): 11:15, 11:16, 11:18 and 11:19 (EXTRACTED). The staging holds SBLGNT's 
text without its apparatus, so what a sign records is UNAVAILABLE beyond the SBLGNT wording quoted here (UNAVAILABLE). The WEB's “an earthquake” (web:Rev.11.19) follows SBLGNT's ⸂καὶ σεισμὸς⸃ (sbl:Rev.11.19), as Rev_web_clean.txt and Rev_sbl.txt print them (EXTRACTED). build_w6.py finds that noun absent from RP 11:19 (MEASURED). The row rests no seam on that reading (INFERRED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

### Row W6-002, Rev.12.1-Rev.12.6

- **decision_id**: W6-002
- **span**: Rev.12.1-Rev.12.6
- **boundary_rationale**: Onset at 12:1: the formula Καὶ σημεῖον μέγα ὤφθη ἐν τῷ οὐρανῷ (rp:Rev.12.1) brings a new participant, γυνὴ περιβεβλημένη τὸν ἥλιον (rp:Rev.12.1), as Rev_rp.txt prints it (EXTRACTED). The verse before ends the storm catalogue on καὶ χάλαζα μεγάλη (rp:Rev.11.19), so the seam falls between the end of a list and a fresh subject (INFERRED). pmarks_Rev.json records no RP pilcrow at 12:1 (EXTRACTED). §8 rule 9 of book_strategy_Rev.md asks that nothing be concluded from a missing mark at a chapter's first verse, whose cause is UNAVAILABLE in this staging (UNAVAILABLE). The row then follows the labor, βασανιζομένη τεκεῖν (rp:Rev.12.2), the second formula Καὶ ὤφθη ἄλλο σημεῖον ἐν τῷ οὐρανῷ (rp:Rev.12.3), the dragon set against the woman, καὶ ὁ δράκων ἕστηκεν ἐνώπιον τῆς γυναικὸς τῆς μελλούσης τεκεῖν (rp:Rev.12.4), the birth, Καὶ ἔτεκεν (rp:Rev.12.5), the child's removal, καὶ ἡρπάσθη τὸ τέκνον αὐτῆς (rp:Rev.12.5), and the flight, Καὶ ἡ γυνὴ ἔφυγεν εἰς τὴν ἔρημον (rp:Rev.12.6), in Rev_rp.txt (EXTRACTED). The text's own time words close the flight, ἡμέρας χιλίας διακοσίας ἑξήκοντα (rp:Rev.12.6), in Rev_rp.txt (EXTRACTED
). Close after 12:6: 12:7 opens a new event with new participants, Καὶ ἐγένετο πόλεμος ἐν τῷ οὐρανῷ (rp:Rev.12.7) and ὁ Μιχαὴλ καὶ οἱ ἄγγελοι αὐτοῦ (rp:Rev.12.7), in Rev_rp.txt (EXTRACTED). pmarks_Rev.json records an RP pilcrow at 12:7 (EXTRACTED). From that mark I conclude that RP's paragraphing agrees with this close (INFERRED).
- **boundary_evidence_refs**:
  - rp:Rev.12.1 [WARRANT-onset:near] SIGN_OPHTHE Καὶ σημεῖον μέγα ὤφθη ἐν τῷ οὐρανῷ with a new participant, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.11.19 [WARRANT-onset:far] the storm catalogue ends the verse, καὶ χάλαζα μεγάλη, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.12.6 [WARRANT-close:near] the flight ends on the text's time words, ἡμέρας χιλίας διακοσίας ἑξήκοντα, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.12.7 [WARRANT-close:far] a new event with new participants, Καὶ ἐγένετο πόλεμος ἐν τῷ οὐρανῷ, in Rev_rp.txt (EXTRACTED)
  - rp:Rev.12.2-Rev.12.5 [QUOTE] the labor, the dragon set against the woman, the birth and the child's removal, quoted from Rev_rp.txt (EXTRACTED)
  - rp:Rev.12.3 [WARRANT-rival:near] 12.2/12.3 the second formula Καὶ ὤφθη ἄλλο σημεῖον weighed as a row onset, declined (INFERRED)
  - rp:Rev.11.19 [WARRANT-rival:near] 11.18/11.19 the parent rival of book_strategy_Rev.md §5, where the verse carries καὶ ὤφθη (EXTRACTED)
- **strongest_rejected_alternative**: Rival seam 12:2/12:3: a row onset at the second formula Καὶ ὤφθη ἄλλο σημεῖον (rp:Rev.12.3), where KAI_IDOU follows, καὶ ἰδού (rp:Rev.12.3), as rev_device_inventory.json lists it (EXTRACTED). Declined because the labor begun in 12:2 reaches its outcome at Καὶ ἔτεκεν (rp:Rev.12.5), and the dragon of 12:3 is set against the woman in καὶ ὁ δράκων ἕστηκεν ἐνώπιον τῆς γυναικὸς (rp:Rev.12.4), so a seam at 12:3 would cut the labor from the birth (INFERRED). The parent rival that §5 of book_strategy_Rev.md records is the seam 11:18/11:19, since 11:19 carries the verb of 12:1, καὶ ὤφθη (rp:Rev.11.19) (EXTRACTED). Kept at 11:19/12:1 because 11:19 ends on the catalogue and 12:1 brings the woman as a new participant (INFERRED).
- **literature_type_guess**: sign narrative: the woman, the dragon, the birth and the flight
- **confidence**: medium
- **strong_or_hebrew_tags_used**:
- **wj_or_red_letter_considered**: false
- **frontier_flag_considered**: true
- **parent_collection**: P21 (The woman, the dragon and the war in heaven)
- **unit_type**: sign_narrative
- **writer_part**: W6
- **observed_substrate_signals**:
  - SIGN_OPHTHE 12:1
  - SIGN_OPHTHE 12:3
  - KAI_IDOU 12:3
  - RP pilcrow 12:7 after the row
  - SBLGNT signs 12:2 12:3 12:5 12:6
- **device_notes**: Series register (book_strategy_Rev.md §5): signs stand at 12:1 and 12:3 (EXTRACTED). The text names them σημεῖον μέγα (rp:Rev.12.1) and then ἄλλο σημεῖον (rp:Rev.12.3), as Rev_rp.txt prints them (EXTRACTED). Neither carries an ordinal in Rev_rp.txt (EXTRACTED). rev_device_inventory.json lists SIGN_OPHTHE at 12:1 and 12:3 and KAI_IDOU at 12:3 (EXTRACTED). SBLGNT sign verses in this span (pmarks_Rev.json): 12:2, 12:3, 12:5 and 12:6 (EXTRACTED). The staging holds SBLGNT's text without its apparatus, so what a sign records is UNAVAILABLE beyond the SBLGNT wording quoted here (UNAVAILABLE). build_w6.py checks the quotations of this row against the signs and finds them clear (MEASURED). The words εἰς τὴν ἔρημον (rp:Rev.12.6) stand again at 12:14, as build_w6.py finds (MEASURED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.
