# Question Q6: what unit type fits a narrated act (18:21-18:24)?

The closed list of unit types has no entry for an act an angel performs and explains. Say which listed type the row should carry, whether the list needs a new entry in the next version, and whether any other row in this book has the same trouble.
Say what each reading of the evidence would require, give the strongest case for each side, decide, and say what would change your decision.

### Strategy lines, copied (book_strategy_Rev.md)

- line 206: ## §6 unit_type vocabulary and granularity
- line 207: 
- line 208: Working vocabulary for the unit_type field (a closed list for writers; whether the ported row schema admits these values is not known to this lane, since no schema is pinned to it, and the tool-port lane binds it):
- line 209: 
- line 210: | unit_type | use |
- line 211: |---|---|
- line 212: | title | 1:1-1:3 only |
- line 213: | epistolary_frame | the prescript and salutation with its doxology (in P02) and the grace (22:21) |
- line 214: | oracle | a saying in the divine or the exalted first person outside narrated action (for example 1:7, 1:8, 21:5-21:8, the first-person turns of the epilogue) |
- line 215: | proclamation | a proclamation to one assembly, or a part of one (P04 to P10) |
- line 216: | vision_report | a first-person report of what was seen |
- line 217: | audition | a report of what was heard where no vision formula governs (for example 14:13, 16:1, 18:4-18:8) |
- line 218: | throne_scene | the scenes before the throne (in P11, P12, P14, P31) |
- line 219: | septet_member | one numbered seal, trumpet or bowl with what its formula governs |
- line 220: | hymn | sung or acclaimed speech with its introduction verse, when it is a row of its own |
- line 221: | dirge | the laments over the city (in P30) |
- line 222: | interpretation | an explanation given to the seer (1:20, 7:13-7:17, 17:7-17:18) |
- line 223: | prophetic_act | an act the seer is told to perform (10:8-10:11, 11:1-11:2) |
- line 224: | sign_narrative | the narrated signs and the two-witness narrative (in P19, P21) |
- line 225: | epilogue_exchange | a speaker turn of 22:6-22:21 |
- line 226: 
- line 227: Two candidates are left out, with reasons. Interlude is not a unit_type: it asserts that a passage interrupts a series, which is a structural reading and not a text signal (rule 7); the position of 7:1-7:17 and 10:1-11:14 between numbered members is recorded by the series register. Beatitude is a device and not a unit_type: none of the seven opens a parent, six share a speech or a scene with other material, and 1:3 closes the title; a one-verse beatitude row would be an over-split.
- line 228: 
- line 229: Granularity. A row is a literary unit and never a verse count; length and balance license nothing. As guidance only: most rows should run from three to nine verses. A proclamation of four to seven verses is one row or two; the two longest (P07, P10) may take three. A septet member is by default one row, however short (6:3-6:4, 16:3); the rival a writer weighs is a row that groups adjoining members where the text groups them (the first four seals in 6:1-6:8; the first four trumpets in 8:7-8:12, before 8:13; the opening bowls), and the row argues the choice. A one-verse member row (8:7, 8:12, 16:2 and 16:3 are the candidates) has its own formula and ordinal as its stated warrant. A hymn is a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it; otherwise it stays in the row of the scene it answers. A one-verse row is allowed only where both faces carry a stated warrant; the candidates this record expects are 8:1, 11:14, 11:19, 15:1 and 22:21, each to be argued and none prescribed.
- line 230: 

## The accepted rows

### Row W8-009, Rev.18.21-Rev.18.24

- **decision_id**: W8-009
- **span**: Rev.18.21-Rev.18.24
- **boundary_rationale**: Before the row begins, 18:20 ends the call to rejoice on ὅτι ἔκρινεν ὁ θεὸς τὸ κρίμα ὑμῶν ἐξ αὐτῆς (rp:Rev.18.20) (INFERRED). Across the edge, 18:21 brings a new participant and narrative verbs, Καὶ ἦρεν εἷς ἄγγελος ἰσχυρὸς λίθον (rp:Rev.18.21), then καὶ ἔβαλεν εἰς τὴν θάλασσαν, λέγων (rp:Rev.18.21), an act and its spoken sense (INFERRED). RP pilcrow at 18:21 in pmarks_Rev.json (EXTRACTED). The saying heaps up negated subjunctives with the phrase οὐ μὴ ἀκουσθῇ ἐν σοὶ ἔτι (rp:Rev.18.22), and m_w8.py counts the address phrase with its time adverb three times in 18:22 and twice in 18:23 (MEASURED). At 18:24 the speech moves from second to third person, Καὶ ἐν αὐτῇ (rp:Rev.18.24), a change of person that leaves two possible endings, at 18:23/18:24 or at 18:24/19:1 (INFERRED). The row takes the later ending, because 18:24 still gives the reason for the judgment and on the far side 19:1 opens a new hearing with Μετὰ ταῦτα ἤκουσα ὡς φωνὴν μεγάλην ὄχλου πολλοῦ ἐν τῷ οὐρανῷ (rp:Rev.19.1) (INFERRED).
- **boundary_evidence_refs**:
  - rp:Rev.18.20 [WARRANT-onset:far] the call to rejoice ends on its ground ὅτι ἔκρινεν ὁ θεὸς τὸ κρίμα ὑμῶν ἐξ αὐτῆς (INFERRED)
  - rp:Rev.18.21 [WARRANT-onset:near] a new participant with narrative verbs Καὶ ἦρεν εἷς ἄγγελος ἰσχυρὸς λίθον per Rev_rp.txt (EXTRACTED)
  - rp:Rev.18.24 [WARRANT-close:near] the third-person verdict Καὶ ἐν αὐτῇ ends the saying (INFERRED)
  - rp:Rev.19.1 [WARRANT-close:far] a new hearing Μετὰ ταῦτα ἤκουσα ὡς φωνὴν μεγάλην ὄχλου πολλοῦ ἐν τῷ οὐρανῷ per Rev_rp.txt (EXTRACTED)
  - rp:Rev.18.22 [QUOTE] οὐ μὴ ἀκουσθῇ ἐν σοὶ ἔτι the repeated negated subjunctive (INFERRED)
  - rp:Rev.18.23 [ANCHOR] the earlier of the two possible endings of the saying (INFERRED)
- **strongest_rejected_alternative**: The main rival ends the row at 18:23 and lets 18:24 stand apart as a closing verdict, since book_strategy_Rev.md names 18:23/18:24 among the places with two possible endings (REPORTED). It is not taken because the opening words of 18:24, Καὶ ἐν αὐτῇ (rp:Rev.18.24), join it to the saying before it (INFERRED). 18:24 carries no opening signal of its own (INFERRED).
- **literature_type_guess**: symbolic act of a strong angel with its spoken sense
- **confidence**: medium_low
- **strong_or_hebrew_tags_used**:
- **wj_or_red_letter_considered**: false
- **frontier_flag_considered**: true
- **parent_collection**: P30 (The fall of the great city and the laments)
- **unit_type**: vision_report
- **writer_part**: W8
- **observed_substrate_signals**:
  - new participant with narrative verbs 18:21
  - RP pilcrow 18:21
  - negated-subjunctive series 18:21-18:23
  - change of person at 18:24
  - new hearing at 19:1 (verse after)
- **device_notes**: SBLGNT reads καὶ ἐν αὐτῇ ⸀αἷμα προφητῶν καὶ ἁγίων εὑρέθη (sbl:Rev.18.24) where RP reads Καὶ ἐν αὐτῇ αἵματα προφητῶν καὶ ἁγίων εὑρέθη (rp:Rev.18.24), per Rev_sbl.txt (EXTRACTED).
The difference is a singular noun against a plural one (INFERRED).
Where the angel's words of 18:21 end is open, which book_strategy_Rev.md lists among its low-confidence regions (REPORTED).
pmarks_Rev.json lists 18:21 and 18:24 as the verses where SBLGNT carries a sign here (EXTRACTED).
Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation
World English Bible (WEB); its attribution terms travel with any quotation
