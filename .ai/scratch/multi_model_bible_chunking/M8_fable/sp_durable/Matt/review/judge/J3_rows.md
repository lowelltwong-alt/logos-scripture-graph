# J3. The rows as they stand, whole

Open this only after your first ruling is saved. This is how the book is divided now. That gives no division a better claim: judge the reasons. Sentences in these rows that speak of traditions or of divided readings name no source and are due to be cut or rewritten; they carry no weight. A script tested what these rows say about where words stand, how the two Greek editions differ and how words are parsed. Known to be wrong or too wide:
- M8-Matt-122: "the testing participle appears at 16:1 and 19:3". In fact the plural does; the singular stands at 4:3 and 22:35.
- M8-Matt-156: "the warning of 24:4 comes back twice more in this speech". In fact the verb comes back three times after 24:4: at 24:5, 24:11 and 24:24, as the row's own list shows.

If you find another false statement, report it.

## M8-Matt-001  Matt 1:1-1:6
- parent_collection: P01 (Genealogy of Jesus Christ)
- unit_type: genealogy
- confidence: medium
- literature_type_guess: genealogy (heading and descent list)
- strong_or_hebrew_tags_used: G976, G1078, G1080, G935
- wj_or_red_letter_considered: False
- frontier_flag_considered: False

**Why these edges** (boundary_rationale)
The unit opens with the book itself: the heading "Βίβλος γενέσεως Ἰησοῦ χριστοῦ" (rp:Matt.1.1) gives the subject, and the two ancestors who frame the list follow, "υἱοῦ Δαυίδ, υἱοῦ Ἀβραάμ" (rp:Matt.1.1) (EXTRACTED). Nothing stands before 1:1, so the opening edge has one side (EXTRACTED). From 1:2 the list runs on one repeated verb, "Ἀβραὰμ ἐγέννησεν τὸν Ἰσαάκ" (rp:Matt.1.2), WEB “Abraham became the father of Isaac” (web:Matt.1.2), each son becoming the father in the clause after his own (EXTRACTED). At 1:6 that chain reaches a man who is given a title, "Ἰεσσαὶ δὲ ἐγέννησεν τὸν Δαυὶδ τὸν βασιλέα" (rp:Matt.1.6), and the tally at 1:17 counts its opening stage to exactly that man, "ἀπὸ Ἀβραὰμ ἕως Δαυὶδ" (rp:Matt.1.17) (EXTRACTED). The close stands there, and at 1:7 the chain goes on with David's son as the father, "Σολομὼν δὲ ἐγέννησεν τὸν Ῥοβοάμ" (rp:Matt.1.7) (EXTRACTED). What changes across 1:6/1:7 is the kind of name, from households before the monarchy to the kings who came after David (INFERRED). The edge is not clean, because David turns from son to father inside 1:6, between "Δαυὶδ τὸν βασιλέα" (rp:Matt.1.6) and "ἐγέννησεν τὸν Σολομῶνα" (rp:Matt.1.6), and a seam between verses cannot divide him (INFERRED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.1.1 (onset signal "Βίβλος γενέσεως Ἰησοῦ χριστοῦ", the book's heading) (EXTRACTED)
- web:Matt.1.1 (WEB paragraph start on the heading, informs only) (EXTRACTED)
- rp:Matt.1.2 (the begetting chain starts at Abraham, RP pilcrow 1:2) (EXTRACTED)
- web:Matt.1.2 (WEB paragraph start at Abraham, the English wording quoted) (EXTRACTED)
- rp:Matt.1.3 (Judah to Ram, inside the chain) (EXTRACTED)
- rp:Matt.1.4 (Ram to Salmon, inside the chain) (EXTRACTED)
- rp:Matt.1.5 (Jesse's birth, the father's clause that 1:6 takes up) (EXTRACTED)
- sbl:Matt.1.5 (Boaz and Obed spelled otherwise) (EXTRACTED)
- rp:Matt.1.6 (close signal "Δαυὶδ τὸν βασιλέα", David with the royal title, mid-verse RP pilcrow 1:6) (EXTRACTED)
- sbl:Matt.1.6 (David's second mention without the title) (EXTRACTED)
- rp:Matt.1.7 (Solomon as father, after the close) (EXTRACTED)
- rp:Matt.1.17 (the evangelist's own count from Abraham to David) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
The best boundary not taken is 1:5/1:6, so that 1:6 would open the group of the kings (INFERRED). Its case is real: David begets Solomon in the verse's second clause, "ἐγέννησεν τὸν Σολομῶνα" (rp:Matt.1.6), and the tally starts its second stage again from David, "καὶ ἀπὸ Δαυὶδ" (rp:Matt.1.17) (EXTRACTED). RP's one mid-verse pilcrow also stands inside 1:6, at that clause (EXTRACTED). It loses because 1:6 would then carry Jesse's clause, "Ἰεσσαὶ δὲ ἐγέννησεν τὸν Δαυὶδ" (rp:Matt.1.6), over to the kings and leave the older group ending at Jesse, a name 1:17 does not mention (INFERRED). The choice would change if the tally began its second stage from Solomon, or if a unit could be cut inside a verse (INFERRED). Setting 1:1 apart as a title was weighed too, and it would part the names David and Abraham from the list they introduce at 1:2 (INFERRED).

**Signals** (observed_substrate_signals)
- genealogy device family: the heading formula at 1:1, the begetting verb in 1:2, 1:3, 1:4, 1:5 and 1:6 (EXTRACTED)
- RP pilcrow 1:2, where Abraham begets Isaac, and a mid-verse RP pilcrow 1:6, between Jesse's clause and David's (EXTRACTED)
- WEB paragraph starts: the title line 1:1 and Abraham's line 1:2 (EXTRACTED)
- SBLGNT sign sites: Rahab's and Ruth's sons at 1:5, the royal father at 1:6 (EXTRACTED)
- the title verse 1:1 has no RP pilcrow of its own (MEASURED: s02_marks.py)
- no RP pilcrow and no WEB paragraph start at Solomon's 1:7 (MEASURED: s02_marks.py)

**Notes** (device_notes)
At 1:5 SBLGNT spells two names "⸂Βόες" (sbl:Matt.1.5) and "⸂Ἰωβὴδ" (sbl:Matt.1.5) where RP has "Βοὸζ" (rp:Matt.1.5) and "Ὠβὴδ" (rp:Matt.1.5) (EXTRACTED). At 1:6 SBLGNT reads "Δαυὶδ ⸀δὲ ἐγέννησεν" (sbl:Matt.1.6), without the second royal title that RP prints in "Δαυὶδ δὲ ὁ βασιλεὺς" (rp:Matt.1.6) (EXTRACTED). The close of this unit leans on the title in Jesse's clause, which both texts print (INFERRED). Counting both ends, Abraham to David makes fourteen names, as the tally says (INFERRED). The two sign verses here are 1:5 and 1:6 (EXTRACTED). WEB has a footnote at 1:1 and another at 1:6, and neither was weighed (EXTRACTED). RP Matthew has the begetting verb (G1080) 45 times, 40 of them in 1:2-1:16 (MEASURED: lexical_layer.py). The word for book (G976) comes 1 time in RP Matthew, in this heading (MEASURED: lexical_layer.py). Abbott-Smith takes the second word of the heading (G1078) as origin or lineage and compares a formula of the Greek Old Testament (REPORTED: lexical_layer.py). Whether that heading covers the list, the birth story or the whole book is an old question, and this boundary does not depend on it (INFERRED). Luke 3:23-38 gives another line of descent, running backwards from Jesus, and is noted as synoptic metadata without weight here (ASSUMED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation (EXTRACTED). World English Bible (WEB); its attribution terms travel with any quotation (EXTRACTED).

## M8-Matt-002  Matt 1:7-1:11
- parent_collection: P01 (Genealogy of Jesus Christ)
- unit_type: genealogy
- confidence: medium
- literature_type_guess: genealogy (the royal line)
- strong_or_hebrew_tags_used: G1080, G3350
- wj_or_red_letter_considered: False
- frontier_flag_considered: False

**Why these edges** (boundary_rationale)
The verse before ends with David's son named through his mother, "ἐγέννησεν τὸν Σολομῶνα ἐκ τῆς τοῦ Οὐρίου" (rp:Matt.1.6) (EXTRACTED). This unit opens when that son becomes the father, "Σολομὼν δὲ ἐγέννησεν τὸν Ῥοβοάμ" (rp:Matt.1.7), WEB “Solomon became the father of Rehoboam” (web:Matt.1.7) (EXTRACTED). The men named from Solomon to Josiah reigned in Jerusalem, which is general knowledge and is not said in the list (ASSUMED). The close is a date, something 1:2-1:10 does not give: Josiah's sons are placed "ἐπὶ τῆς μετοικεσίας Βαβυλῶνος" (rp:Matt.1.11) (EXTRACTED). At 1:12 the text steps to the far side of the same event, "Μετὰ δὲ τὴν μετοικεσίαν Βαβυλῶνος" (rp:Matt.1.12) (EXTRACTED). So 1:11/1:12 passes from the exile as a date to the years beyond it, and the tally names that event as the end of its second stage, "καὶ ἀπὸ Δαυὶδ ἕως τῆς μετοικεσίας Βαβυλῶνος" (rp:Matt.1.17) (INFERRED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.1.6 (the verse before: Solomon's birth, "ἐκ τῆς τοῦ Οὐρίου") (EXTRACTED)
- rp:Matt.1.7 (onset signal "Σολομὼν δὲ ἐγέννησεν τὸν Ῥοβοάμ", Solomon as father) (EXTRACTED)
- web:Matt.1.7 (English wording at Solomon) (EXTRACTED)
- sbl:Matt.1.7 (another form of Asa's name) (EXTRACTED)
- rp:Matt.1.8 (Asa to Uzziah, spelling only) (EXTRACTED)
- rp:Matt.1.9 (Uzziah to Hezekiah, inside the royal line) (EXTRACTED)
- rp:Matt.1.10 (Josiah's birth, the rival edge) (EXTRACTED)
- sbl:Matt.1.10 (another form of Amon's name) (EXTRACTED)
- rp:Matt.1.11 (close signal "ἐπὶ τῆς μετοικεσίας Βαβυλῶνος", the exile date) (EXTRACTED)
- rp:Matt.1.12 (after the exile, RP pilcrow 1:12) (EXTRACTED)
- web:Matt.1.12 (WEB paragraph start where Jechoniah returns to the list) (EXTRACTED)
- rp:Matt.1.17 (the tally's second stage ends at the exile) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
The nearest rival is 1:10/1:11, which would let Josiah open the exile group (INFERRED). For it: 1:11 already speaks of the deportation, so the event would stay whole in 1:11-1:17 and Jechoniah would belong to a single group (INFERRED). Against it: 1:12 restarts the clock with a phrase of its own, "Μετὰ δὲ τὴν μετοικεσίαν" (rp:Matt.1.12), and 1:17 uses the exile as an end, "ἕως τῆς μετοικεσίας Βαβυλῶνος" (rp:Matt.1.17), before using it as a beginning, "ἀπὸ τῆς μετοικεσίας Βαβυλῶνος" (rp:Matt.1.17) (EXTRACTED). If 1:12 did not repeat the exile phrase, the rival would be the better cut (INFERRED). The opening edge 1:6/1:7 is the weaker of the two, since it leaves David's fatherhood of Solomon outside the royal group (INFERRED). That cost is accepted for a plain reason, that 1:6 cannot be divided, and it is why confidence stops at medium (INFERRED).

**Signals** (observed_substrate_signals)
- genealogy device family: the begetting verb in 1:7, 1:8, 1:9, 1:10 and 1:11 (EXTRACTED)
- RP pilcrow 1:12, on the far side of the exile (EXTRACTED)
- WEB paragraph start 1:12, at Shealtiel's birth (EXTRACTED)
- SBLGNT sign sites: Abijah's son at 1:7 and 1:8, Manasseh's son at 1:10 (EXTRACTED)
- no RP pilcrow from Rehoboam's father 1:7 to Josiah's sons 1:11 (MEASURED: s02_marks.py)
- the kings of 1:7-1:11 run without a WEB paragraph start among their names (MEASURED: s02_marks.py)

**Notes** (device_notes)
SBLGNT names two of the kings otherwise: "⸂Ἀσάφ" (sbl:Matt.1.7) at 1:7 where RP has "Ἀσά" (rp:Matt.1.7), and "⸂Ἀμώς" (sbl:Matt.1.10) at 1:10 where RP has "Ἀμών" (rp:Matt.1.10) (EXTRACTED). Whether SBLGNT's forms point to the psalmist and the prophet or only spell the kings' names is a matter for its apparatus, which is not staged (UNAVAILABLE). Neither edge touches those names (INFERRED). Sign verses among the kings: 1:7, 1:8, 1:10 (EXTRACTED). The exile noun (G3350) is found 4 times in RP Matthew, all in this genealogy: at 1:11, at 1:12 and twice in 1:17 (MEASURED: lexical_layer.py). LSJ cites 1:11 for the sense of the captivity of the Jews (REPORTED: lexical_layer.py). Solomon to Jechoniah comes to fourteen names, the middle group of the tally (INFERRED). Three kings known from the history books are passed over between Joram and Uzziah at 1:8 (ASSUMED). Luke 3:31 runs through Nathan and not Solomon, a synoptic difference that has no weight at these seams (ASSUMED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation (EXTRACTED). World English Bible (WEB); its attribution terms travel with any quotation (EXTRACTED).

## M8-Matt-003  Matt 1:12-1:17
- parent_collection: P01 (Genealogy of Jesus Christ)
- unit_type: genealogy
- confidence: medium_low
- literature_type_guess: genealogy (exile to the Christ, with the tally)
- strong_or_hebrew_tags_used: G3350, G1080, G5547, G1074, G1180
- wj_or_red_letter_considered: False
- frontier_flag_considered: True

**Why these edges** (boundary_rationale)
The royal line closes on the event itself, "ἐπὶ τῆς μετοικεσίας Βαβυλῶνος" (rp:Matt.1.11), and this unit opens on what came after it, "Μετὰ δὲ τὴν μετοικεσίαν Βαβυλῶνος" (rp:Matt.1.12), WEB “After the exile to Babylon” (web:Matt.1.12) (EXTRACTED). The chain runs on from Jechoniah to Joseph, where its form breaks: 1:16 calls him "τὸν ἄνδρα Μαρίας" (rp:Matt.1.16) and turns to a passive, "ἐξ ἧς ἐγεννήθη Ἰησοῦς" (rp:Matt.1.16), so no father's begetting of Jesus is reported (EXTRACTED). The tally follows in the narrator's own voice, "Πᾶσαι οὖν αἱ γενεαὶ" (rp:Matt.1.17), and its third stage names this unit's limits, "ἀπὸ τῆς μετοικεσίας Βαβυλῶνος ἕως τοῦ χριστοῦ" (rp:Matt.1.17) (EXTRACTED). That is the ground for keeping 1:17 here: the sum ends on the same title with which 1:16 ends, "ὁ λεγόμενος χριστός" (rp:Matt.1.16) (INFERRED). At 1:18 counting gives way to telling, "Τοῦ δὲ Ἰησοῦ χριστοῦ" (rp:Matt.1.18), and the list of names is over (EXTRACTED). The doubt lies at 1:16/1:17 and is serious, because the sum covers three groups and this unit holds one of them (INFERRED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.1.11 (the verse before: "τῆς μετοικεσίας Βαβυλῶνος", the exile itself) (EXTRACTED)
- rp:Matt.1.12 (onset signal "Μετὰ δὲ τὴν μετοικεσίαν Βαβυλῶνος", RP pilcrow 1:12) (EXTRACTED)
- web:Matt.1.12 (English wording after the exile, WEB paragraph start) (EXTRACTED)
- rp:Matt.1.13 (Zerubbabel to Azor, spelling only) (EXTRACTED)
- rp:Matt.1.14 (Azor to Eliud, spelling only) (EXTRACTED)
- rp:Matt.1.15 (Eliud to Jacob, inside the chain) (EXTRACTED)
- rp:Matt.1.16 (Joseph, Mary and the birth in the passive) (EXTRACTED)
- rp:Matt.1.17 (close signal "ἕως τοῦ χριστοῦ, γενεαὶ δεκατέσσαρες", the last stage of the sum, RP pilcrow 1:17) (EXTRACTED)
- web:Matt.1.17 (WEB paragraph start at the fourteens) (EXTRACTED)
- rp:Matt.1.18 (the birth story begins, RP pilcrow 1:18) (EXTRACTED)
- web:Matt.1.18 (WEB paragraph start at the birth story) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
The boundary that nearly won is 1:16/1:17, with the tally standing by itself (INFERRED). Its case is strong: 1:17 counts "Πᾶσαι οὖν αἱ γενεαὶ" (rp:Matt.1.17) from Abraham on, so it closes 1:2-1:16 as a whole and not this group alone (INFERRED). 1:17 also has an RP pilcrow and a WEB paragraph start, which inform the case without settling it (EXTRACTED). What defeats it is modest but textual: a single verse would hold a total with nothing to total, while its closing stage, "ἀπὸ τῆς μετοικεσίας Βαβυλῶνος" (rp:Matt.1.17), is exactly the stretch of 1:12-1:16 (INFERRED). Moving 1:17 forward to 1:18 is weaker, since 1:18 has a heading of its own (INFERRED). If the study keeps one unit for 1:1-1:17, the sum belongs to that unit and the question disappears (INFERRED).

**Signals** (observed_substrate_signals)
- genealogy device family: the begetting verb in 1:12, 1:13, 1:14, 1:15 and 1:16, the fourteens of the tally at 1:17 (EXTRACTED)
- RP pilcrow 1:12 at the exile, RP pilcrow 1:17 at the sum, RP pilcrow 1:18 at Mary's betrothal (EXTRACTED)
- WEB paragraph starts: Shealtiel's father at 1:12, the total at 1:17, the engagement at 1:18 (EXTRACTED)
- no SBLGNT sign site from Shealtiel to the Christ, 1:12-1:17 (MEASURED: s02_marks.py)

**Notes** (device_notes)
SBLGNT spells Eliakim "Ἐλιακίμ" (sbl:Matt.1.13) at 1:13 and Achim "Ἀχίμ" (sbl:Matt.1.14) at 1:14, against "Ἐλιακείμ" (rp:Matt.1.13) and "Ἀχείμ" (rp:Matt.1.14) in RP (EXTRACTED). The two texts print the same words at 1:16 and at 1:17 (MEASURED: s08_measure.py). Across the close, SBLGNT prints the opening words of 1:18 as "Τοῦ δὲ ⸀Ἰησοῦ χριστοῦ" (sbl:Matt.1.18), with a sign at the name and no change of wording (EXTRACTED). What other manuscripts read at Joseph's verse is not staged (UNAVAILABLE). From Shealtiel to Jesus there are thirteen new names, so the third fourteen needs Jechoniah counted again or some other way of counting (INFERRED). That puzzle concerns the arithmetic of 1:17 and gives no ground for moving an edge (INFERRED). Of RP Matthew's 13 uses of the noun for generation (G1074), 4 are in this sum, and so are all 3 uses of the word fourteen (G1180) (MEASURED: lexical_layer.py). The title Christ (G5547) ties 1:16, 1:17 and 1:18 together across the close (INFERRED). WEB footnotes the name Jesus at 1:16 (EXTRACTED). Question for the end review: should the tally stay with the third group, stand alone, or close an undivided genealogy (INFERRED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation (EXTRACTED). World English Bible (WEB); its attribution terms travel with any quotation (EXTRACTED).

## M8-Matt-040  Matt 7:24-7:29
- parent_collection: P13 (Two ways, false prophets, two builders; discourse closure)
- unit_type: discourse_closure
- confidence: medium
- literature_type_guess: comparison of two builders, then the narrator’s close of the speech
- strong_or_hebrew_tags_used: G5429, G3474, G3618, G4073, G3056, G5055, G4931, G1605, G1322, G1849, G1122, G3793, G3735
- wj_or_red_letter_considered: False
- frontier_flag_considered: True

**Why these edges** (boundary_rationale)
Front edge, 7:23/7:24. The claimants are sent away, "ἀποχωρεῖτε ἀπ’ ἐμοῦ" (rp:Matt.7.23) (EXTRACTED); 7:24 gathers the hearers into a comparison, "Πᾶς οὖν ὅστις ἀκούει μου τοὺς λόγους τούτους" (rp:Matt.7.24), where the words named are the speech itself (INFERRED). Back edge, 7:29/8:1. The narrator’s reason for the astonishment ends "οὐχ ὡς οἱ γραμματεῖς" (rp:Matt.7.29) (EXTRACTED); in 8:1 Jesus is on the move again, "Καταβάντι δὲ αὐτῷ ἀπὸ τοῦ ὄρους" (rp:Matt.8.1), and that descent is the text signal at 7:29/8:1 (INFERRED). The closing formula is "Καὶ ἐγένετο ὅτε συνετέλεσεν ὁ Ἰησοῦς τοὺς λόγους τούτους" (rp:Matt.7.28), and 7:29 supports it with "ἦν γὰρ διδάσκων αὐτοὺς ὡς ἐξουσίαν ἔχων" (rp:Matt.7.29), so the formula and its reason belong in one unit (INFERRED). Why the builders stand with them: the phrase for these words is in 7:24, 7:26 and 7:28, said twice by the speaker and then by the narrator, so the comparison and the formula are tied by wording (MEASURED: w02_measure.py). What keeps confidence at medium is the change of voice at 7:28, the same kind of change that served as a seam at 5:2/5:3 (INFERRED); a formula that did not point back with these words would have stood better by itself (INFERRED).

**Evidence** (boundary_evidence_refs)
- web:Matt.7.24-Matt.7.29 (two builders, the formula, the astonishment) (EXTRACTED)
- rp:Matt.7.23 (the dismissal left behind) (EXTRACTED)
- rp:Matt.7.24 (onset signal, "Πᾶς οὖν ὅστις ἀκούει μου") (EXTRACTED)
- rp:Matt.7.25-Matt.7.27 (the two houses in the storm) (EXTRACTED)
- rp:Matt.7.28 (closing formula, "τοὺς λόγους τούτους") (MEASURED: w02_measure.py)
- sbl:Matt.7.28 (simple verb in the formula, "ὅτε ⸀ἐτέλεσεν ὁ Ἰησοῦς") (EXTRACTED)
- rp:Matt.7.29 (the reason, "ὡς ἐξουσίαν ἔχων") (EXTRACTED)
- rp:Matt.8.1-Matt.8.2 (descent after the seam at 7:29/8:1, then the leper) (EXTRACTED)
- rp:Matt.4.25 (crowds following, in the same words as 8:1) (MEASURED: w02_measure.py)
- rp:Matt.5.1-Matt.5.3 (the mountain, the teaching and the change of voice at the start) (EXTRACTED)
- rp:Matt.22.33 (astonishment at his teaching again) (MEASURED: w02_measure.py)

**Rival set aside** (strongest_rejected_alternative)
The narrator could have a unit to himself, with a seam at 7:27/7:28, giving 7:24-7:27 to the speaker and 7:28-7:29 to the narrator (INFERRED). For it: the speech is over at "ἦν ἡ πτῶσις αὐτῆς μεγάλη" (rp:Matt.7.27), the narrator takes over at 7:28, and the setting at 5:1-5:2 is already a unit of the narrator, so symmetry asks for the same at the end (INFERRED). It lost because 7:28 points back with the words the builders were told to do, and the crowd’s astonishment is the answer to hearing that 7:24-7:27 is about (INFERRED). This is a judgment between two good arrangements and is left to the end review (INFERRED). A rival farther on is 8:1/8:2, with the descent as the last line of the frame: "ἠκολούθησαν αὐτῷ ὄχλοι πολλοί" (rp:Matt.8.1) repeats 4:25 word for word and the mountain answers 5:1 (MEASURED: w02_measure.py). It lost because the movement in 8:1 brings Jesus to the leper of 8:2, so it starts the next scene while it closes the frame (INFERRED). The clause on crowds following stands at 19:2 as well, so the echo of 4:25 is weaker than it looks (MEASURED: w02_measure.py).

**Signals** (observed_substrate_signals)
- DISCOURSE_ENDING at 7:28, with its reason in 7:29 (EXTRACTED)
- the phrase for these words in 7:24, 7:26, 7:28 (MEASURED: w02_measure.py)
- descent from the mountain at 8:1 against the ascent at 5:1 (INFERRED)
- RP pilcrow on the closing formula 7:28; none on the builders 7:24, none on the descent 8:1 (EXTRACTED)
- WEB paragraph on the builders 7:24, on the closing formula 7:28, on the descent 8:1 (EXTRACTED)

**Notes** (device_notes)
Marks inform: the RP pilcrow comes at 7:28 with the formula, and the builders of 7:24 and the descent of 8:1 have none (EXTRACTED); WEB has paragraphs at 7:24, 7:28 and 8:1 (EXTRACTED). The SBLGNT signs fall at 7:24 at the comparison, 7:26 at his house, 7:28 at the verb of finishing, 7:29 at the scribes (EXTRACTED). At 7:24 RP has the speaker compare, "ὁμοιώσω αὐτὸν ἀνδρὶ φρονίμῳ" (rp:Matt.7.24), and SBLGNT reads "⸀ὁμοιωθήσεται ἀνδρὶ φρονίμῳ" (sbl:Matt.7.24), he will be like, which is how both read 7:26 (EXTRACTED). At 7:28 RP has the compound verb "συνετέλεσεν" (rp:Matt.7.28) and SBLGNT the simple "⸀ἐτέλεσεν" (sbl:Matt.7.28) (EXTRACTED); the other speeches close with the simple verb at 11:1, 13:53, 19:1 and 26:1, and the formula is the same device either way (INFERRED). At 7:29 SBLGNT adds their to the scribes, "οἱ γραμματεῖς ⸀αὐτῶν" (sbl:Matt.7.29) (EXTRACTED). Words: the storm is told twice in nearly the same words, 7:25 and 7:27, so the houses differ in what they are built on and not in the weather (INFERRED). Rock and building (G4073, G3618) come together again at 16:18 (MEASURED: lexical_layer.py). The foolish builder’s adjective (G3474) was the insult of 5:22 and describes the bridesmaids of 25:2 beside the wise (G5429) of 7:24, who in 25:1-25:12 also use the double Lord and are refused (INFERRED). Authority (G1849) in 7:29 is taken up at 8:9 and 9:6, where it is shown in healing and forgiving, and completed at 28:18 (INFERRED). The crowds (G3793) who are astonished here were seen at 5:1, where the disciples came near (EXTRACTED); the narrator lets both groups have heard (INFERRED). The narrator’s report of Jesus finishing, and his reason, are his own words and not part of the speech (INFERRED). A pair of builders at the end of a sermon in Luke is metadata (ASSUMED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation.

## M8-Matt-063  Matt 10:40-11:1
- parent_collection: P21 (Division and reception; discourse closure)
- unit_type: discourse_unit
- confidence: medium
- literature_type_guess: sayings on welcome, with the narrator's closing formula
- strong_or_hebrew_tags_used: G1209, G3408, G5055, G1299, G3327, G2491
- wj_or_red_letter_considered: True
- frontier_flag_considered: True

**Why these edges** (boundary_rationale)
The cost of discipleship ends on a paradox, "ὁ ἀπολέσας τὴν ψυχὴν αὐτοῦ ἕνεκεν ἐμοῦ εὑρήσει αὐτήν" (rp:Matt.10.39), English “he who loses his life for my sake will find it” (web:Matt.10.39) (EXTRACTED). The speech then turns to those who open their door, "Ὁ δεχόμενος ὑμᾶς ἐμὲ δέχεται" (rp:Matt.10.40) (EXTRACTED). To receive stands four times in 10:40 and twice in 10:41 (MEASURED: lexical_layer.py), and reward runs through 10:41 and 10:42 (MEASURED: lexical_layer.py). Even a drink for a little one gets the amen: "οὐ μὴ ἀπολέσῃ τὸν μισθὸν αὐτοῦ" (rp:Matt.10.42) (EXTRACTED). At 11:1 the narrator speaks for himself again, "Καὶ ἐγένετο ὅτε ἐτέλεσεν ὁ Ἰησοῦς" (rp:Matt.11.1), English “had finished directing his twelve disciples” (web:Matt.11.1) (EXTRACTED). This sentence looks back: it names the twelve of 10:1-5 and the orders they were given, so it ends what 10:5 began (INFERRED). It also moves Jesus off, "μετέβη ἐκεῖθεν" (rp:Matt.11.1) (EXTRACTED). With 11:2 the person, the place and the question are new, "Ὁ δὲ Ἰωάννης ἀκούσας ἐν τῷ δεσμωτηρίῳ" (rp:Matt.11.2) (EXTRACTED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.10.39 (the paradox before "ὁ ἀπολέσας τὴν ψυχὴν αὐτοῦ ἕνεκεν ἐμοῦ εὑρήσει αὐτήν") (EXTRACTED)
- rp:Matt.10.40 (onset: whoever receives you "Ὁ δεχόμενος ὑμᾶς ἐμὲ δέχεται") (EXTRACTED)
- rp:Matt.10.41 (prophet and righteous man "Ὁ δεχόμενος προφήτην") (EXTRACTED)
- rp:Matt.10.42 (the amen on the cup of water "ἀμὴν λέγω ὑμῖν, οὐ μὴ ἀπολέσῃ") (EXTRACTED)
- rp:Matt.11.1 (close: he finished directing the twelve "Καὶ ἐγένετο ὅτε ἐτέλεσεν ὁ Ἰησοῦς") (EXTRACTED)
- rp:Matt.11.1 (the departure "μετέβη ἐκεῖθεν") (EXTRACTED)
- rp:Matt.10.5 (the sending that 11:1 looks back to "Τούτους τοὺς δώδεκα ἀπέστειλεν ὁ Ἰησοῦς") (EXTRACTED)
- rp:Matt.11.2 (John in prison "Ὁ δὲ Ἰωάννης ἀκούσας ἐν τῷ δεσμωτηρίῳ") (EXTRACTED)
- web:Matt.10.39 (lost and found) (EXTRACTED)
- web:Matt.11.1 (the finished instructions) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
The rival cut is 10:42/11:1, with the narrator's sentence as a unit alone or as the head of the John story (INFERRED). The voice does change there, WEB starts a paragraph at 11:1 (EXTRACTED), and the teaching and preaching of 11:1 could be the works that John hears of in 11:2 (INFERRED). It is refused because the sentence is a backward one: when he had finished, directing, the twelve (INFERRED). The same formula, at 13:53, 19:1 and 26:1, likewise rounds off a speech just ended (MEASURED: sweep_w04.py). The doubt is one of kind more than of place, since this unit joins three verses of speech to one of narrative (INFERRED). A judgement that the finishing formula belongs to the following story would move the cut to 10:42/11:1 (INFERRED).

**Signals** (observed_substrate_signals)
- RP pilcrow at 10:40, the welcome, and at 11:2, the prison; none at 11:1 (MEASURED: sweep_w04.py)
- the finishing sentence of 11:1 is a WEB paragraph of its own, between starts at 10:40 and 11:2 (EXTRACTED)
- discourse_ending family: 11:1 (EXTRACTED)
- amen family: the cup of cold water, 10:42 (EXTRACTED)

**Notes** (device_notes)
The formula of 11:1 is kept with its speech and ends the unit (INFERRED). A case could be made for typing it as a discourse closure, and it is typed as speech because three of the four verses are sayings (INFERRED). SBLGNT signs one small particle in 10:42, "καὶ ὃς ⸀ἂν ποτίσῃ" (sbl:Matt.10.42), where RP has "Καὶ ὃς ἐὰν ποτίσῃ" (rp:Matt.10.42) (EXTRACTED). At 10:41 the editions differ in the spelling of will receive, "λήψεται" (rp:Matt.10.41) and "λήμψεται" (sbl:Matt.10.41) (EXTRACTED). The speech ends with the reward of 10:42, and the narrator's words start at "Καὶ ἐγένετο" (rp:Matt.11.1) (INFERRED). To direct, G1299, has 11:1 as its one verse in RP (MEASURED: lexical_layer.py). To pass on from a place, G3327, marks his moves at 11:1, 12:9 and 15:29 (MEASURED: lexical_layer.py). The receiving of 10:40 answers the refusal of 10:14 with the same verb, G1209 (MEASURED: lexical_layer.py). Reward, G3408, was the theme word of 6:1-16 and comes back here for what others do to disciples (MEASURED: lexical_layer.py). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-073  Matt 12:22-12:24
- parent_collection: P25 (The Beelzebul controversy)
- unit_type: miracle_story
- confidence: medium
- literature_type_guess: healing report with divided reaction
- strong_or_hebrew_tags_used: G4374, G1139, G2974, G1839, G0954, G3793
- wj_or_red_letter_considered: True
- frontier_flag_considered: False

**Why these edges** (boundary_rationale)
The part boundary 12:21/12:22 has its text signal in a change of voice: the prophet's words end at rp:Matt.12.21 "Καὶ τῷ ὀνόματι αὐτοῦ ἔθνη ἐλπιοῦσιν" (web:Matt.12.21 “In his name, the nations will hope”) and the narrator begins a new episode with rp:Matt.12.22 "Τότε προσηνέχθη αὐτῷ δαιμονιζόμενος" (web:Matt.12.22 “Then one possessed by a demon, blind and mute, was brought to him”) (EXTRACTED). The citation that starts at 12:17 comments on the withdrawal of 12:15-16, so it belongs to what stands behind this row, and the sufferer of 12:22 is someone the withdrawal had not mentioned (INFERRED). Inside, one cure draws two opposed verdicts: the crowds ask rp:Matt.12.23 "Μήτι οὗτός ἐστιν ὁ υἱὸς Δαυίδ" and the Pharisees counter with rp:Matt.12.24 "Οὗτος οὐκ ἐκβάλλει τὰ δαιμόνια" (EXTRACTED). The unit ends on that accusation, web:Matt.12.24 “by Beelzebul, the prince of the demons”, because 12:25 hands the floor to someone who starts to argue, rp:Matt.12.25 "τὰς ἐνθυμήσεις αὐτῶν εἶπεν αὐτοῖς" (EXTRACTED). Matthew has told this sequence before and stopped it at the same point: at 9:32-9:34 a mute demoniac is brought, the crowds marvel, the Pharisees name the ruler of the demons, and the scene ends without a reply (INFERRED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.12.21 (behind the onset: the Isaiah citation gives out on the hope of the nations) (EXTRACTED)
- rp:Matt.12.22 (onset signal: a passive verb brings a blind and mute man) (REPORTED: lexical_layer.py)
- rp:Matt.12.23-Matt.12.24 (interior and close: crowd's question, then the Beelzebul charge) (EXTRACTED)
- rp:Matt.12.25 (across the close: Jesus takes up the thoughts of his accusers) (EXTRACTED)
- sbl:Matt.12.22 (disclosure: one adjective fewer for the cured man) (EXTRACTED)
- rp:Matt.12.15-Matt.12.17 (the withdrawal and its formula, which own the citation) (INFERRED)
- rp:Matt.9.32-Matt.9.34 (earlier scene of the same shape, closed by the same charge) (INFERRED)

**Rival set aside** (strongest_rejected_alternative)
Carry the row on to 12:30, so that accusation and reply stand together as one controversy (INFERRED). The strongest argument is that the reply needs the charge: Jesus in 12:25 answers what they were thinking, and the name in rp:Matt.12.24 "Βεελζεβοὺλ" is taken up again in 12:27 (MEASURED: w05_checks.py). It loses on two counts: the cured man drops out, since no word for blind or mute returns from 12:25 to 12:37 (MEASURED: w05_checks.py), and 9:34 shows Matthew letting this charge finish a scene (INFERRED). The doubt is real, for a reader who wants challenge and answer in one piece would take nine verses here, and a single backward glance at the man within the reply would have settled it that way (INFERRED).

**Signals** (observed_substrate_signals)
- new sufferer brought in with a bare 'then', a texture word that is no onset family, at 12:22 (EXTRACTED)
- speaker change from the accusers to Jesus across 12:24/12:25 (EXTRACTED)
- RP pilcrow 12:22, weighed as informing where the afflicted man appears (EXTRACTED: pmarks_Matt.json)
- WEB paragraph 12:22, the translators' break before the cure, set aside (EXTRACTED: pmarks_Matt.json)

**Notes** (device_notes)
SBLGNT is shorter where the cure is told, sbl:Matt.12.22 "⸀κωφὸν λαλεῖν καὶ βλέπειν" of the mute man, where the fuller form is rp:Matt.12.22 "τυφλὸν καὶ κωφὸν καὶ λαλεῖν", though it too calls him blind when he is brought (EXTRACTED). The one sign verse of this healing is 12:22 (EXTRACTED). For the reply, sbl:Matt.12.25 "εἰδὼς ⸀δὲ τὰς ἐνθυμήσεις" leaves Jesus unnamed (EXTRACTED). Marks: an RP pilcrow 12:22 and a WEB paragraph 12:22 coincide on the bringing of the man, crowd and Pharisees pass without a break at 12:23 and 12:24, and after the charge WEB paragraph 12:25 stands by itself (MEASURED: w05_checks.py). The crowds' reaction is G1839, which Matthew's RP text has at 12:23 and at no other place (MEASURED: lexical_layer.py), and Acts 2.7 uses the verb of a crowd at a loss over what it hears (REPORTED: lexical_layer.py), so it suits people left with an open question more than people convinced (INFERRED). Counterpart material in Mark 3 and Luke 11 is metadata and was given no weight (ASSUMED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-074  Matt 12:25-12:30
- parent_collection: P25 (The Beelzebul controversy)
- unit_type: controversy_dialogue
- confidence: medium
- literature_type_guess: defence speech in a controversy
- strong_or_hebrew_tags_used: G1761, G4650, G4863, G0954, G3614
- wj_or_red_letter_considered: True
- frontier_flag_considered: True

**Why these edges** (boundary_rationale)
The row begins where the accused man answers: behind it stands the Pharisees' phrase rp:Matt.12.24 "ἐν τῷ Βεελζεβοὺλ ἄρχοντι τῶν δαιμονίων", and ahead of it rp:Matt.12.25 "τὰς ἐνθυμήσεις αὐτῶν εἶπεν αὐτοῖς" with web:Matt.12.25 “Every kingdom divided against itself is brought to desolation” (EXTRACTED). Speaker and mode change together, from a cure reported by the narrator to a reasoned defence in Jesus' own voice (INFERRED). The defence advances by linked steps, rp:Matt.12.26 "Καὶ εἰ ὁ Σατανᾶς" for the divided kingdom, rp:Matt.12.27 "Καὶ εἰ ἐγὼ" for the exorcists of their own side, rp:Matt.12.28 "Εἰ δὲ ἐν πνεύματι" for the arrival of God's kingdom and rp:Matt.12.29 "Ἢ πῶς δύναταί τις" for the burglary, until the strong man's house is plundered and the hearer is made to take a side, rp:Matt.12.30 "Ὁ μὴ ὢν μετ’ ἐμοῦ κατ’ ἐμοῦ ἐστιν" (EXTRACTED). It ends on rp:Matt.12.30 "σκορπίζει" (web:Matt.12.30 “who doesn’t gather with me, scatters”), after which rp:Matt.12.31 "Διὰ τοῦτο λέγω ὑμῖν" turns from rebutting the accusation to ruling on the words that made it (INFERRED). That four-word formula stands at 6:25, 12:31 and 21:43 (MEASURED: phr.py), and each time it draws a consequence from what has just been said (INFERRED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.12.24 (behind the onset: the charge about the prince of demons) (EXTRACTED)
- rp:Matt.12.25 (onset signal: Jesus speaks to the thoughts of the Pharisees) (EXTRACTED)
- rp:Matt.12.26-Matt.12.29 (interior: four linked conditions and a question on Satan's house) (EXTRACTED)
- rp:Matt.12.30 (close signal: gather or scatter) (EXTRACTED)
- rp:Matt.12.31 (across the close: an inference formula heads the ruling on blasphemy) (EXTRACTED)
- sbl:Matt.12.25 (disclosure: the speaker has no name) (EXTRACTED)
- sbl:Matt.12.27 (disclosure: the judges clause in another order) (EXTRACTED)
- sbl:Matt.12.29 (disclosure: a simpler verb of plundering) (EXTRACTED)
- rp:Matt.6.24-Matt.6.25 (a saying without connective, followed by the same formula) (INFERRED)
- rp:Matt.21.43 (third place of the formula) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
Close at 12:29 and let 12:30 head the warning that follows (INFERRED). For it, 12:26, 12:27, 12:28 and 12:29 each start with a linking particle while 12:30 starts with none (MEASURED: w05_checks.py), and the demand to be with Jesus or against him could be the very premise that 'therefore' in 12:31 needs (INFERRED). What defeats it is the picture: gathering and scattering finish the story of the seized household goods, the 'I' who casts out demons in 12:27-28 is still speaking of himself in 12:30, and the turn to a solemn verdict addressed to 'you' comes with 12:31 (INFERRED). This was close, and the same choice arises at 6:24-6:25, where an unlinked saying also precedes the formula, so a finding that Matthew treats such sayings as headings and not as endings would move this edge to 12:29/12:30 (INFERRED).

**Signals** (observed_substrate_signals)
- verb of speaking with a new speaker at 12:25 (EXTRACTED)
- chain of conditions about Satan's kingdom, 12:26-12:29 (EXTRACTED)
- inference formula across the close at 12:31 (MEASURED: phr.py)
- WEB paragraph 12:25 and, inside the strong-man saying's sequel, WEB paragraph 12:30, page layout left out of account (EXTRACTED: pmarks_Matt.json)

**Notes** (device_notes)
Where RP names Jesus as he reads their thoughts, sbl:Matt.12.25 "εἰδὼς ⸀δὲ τὰς ἐνθυμήσεις" does not (EXTRACTED). The judges clause runs sbl:Matt.12.27 "⸂κριταὶ ἔσονται ὑμῶν⸃" with the noun in front, but rp:Matt.12.27 "ὑμῶν ἔσονται κριταί" (EXTRACTED). The strong man's goods are sbl:Matt.12.29 "⸀ἁρπάσαι", shorter by a prefix than rp:Matt.12.29 "διαρπάσαι" (EXTRACTED). Sign verses touching this defence: 12:25 on the speaker, 12:27 on the judges, 12:29 on the plundering (EXTRACTED). Marks: RP leaves the whole defence unmarked, its neighbours being the RP pilcrow 12:22 and the RP pilcrow 12:38 (MEASURED: w05_checks.py). WEB paragraph 12:25 and WEB paragraph 12:30 fall inside, and the blasphemy saying of 12:31 that follows is bare in either edition (MEASURED: w05_checks.py). Jesus perceives hidden thoughts with the noun G1761 at 9:4 and 12:25 (MEASURED: lexical_layer.py), which supports hearing 12:25 as an answer to the Pharisees and not a new topic (INFERRED). G4650 is also the verb at John 10.12, of a wolf scattering sheep (REPORTED: lexical_layer.py), so 12:30 may carry a flock image beside the plundered house (INFERRED). Question for the end review: whether 12:30 finishes the strong-man picture, as here, or heads the warning of 12:31 (INFERRED). A parallel defence in Mark 3 and Luke 11 is metadata here (ASSUMED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-075  Matt 12:31-12:32
- parent_collection: P25 (The Beelzebul controversy)
- unit_type: discourse_unit
- confidence: medium
- literature_type_guess: solemn pronouncement on blasphemy
- strong_or_hebrew_tags_used: G0988, G0863
- wj_or_red_letter_considered: True
- frontier_flag_considered: False

**Why these edges** (boundary_rationale)
What closes behind this row is the either-or of 12:30, rp:Matt.12.30 "ὁ μὴ συνάγων μετ’ ἐμοῦ σκορπίζει", and what opens is a verdict under its own heading, rp:Matt.12.31 "Διὰ τοῦτο λέγω ὑμῖν" (web:Matt.12.31 “Therefore I tell you”) (EXTRACTED). The argument about whose power casts out demons gives way to a ruling on speech against that power (INFERRED). Two parallel sentences make the unit, the second restating the first with a case: pardon and refusal alternate, so the verb G0863 comes twice in 12:31 and twice in 12:32 (MEASURED: lexical_layer.py). The ruling ends by using up all time, rp:Matt.12.32 "οὔτε ἐν τῷ μέλλοντι" (web:Matt.12.32 “either in this age, or in that which is to come”) (EXTRACTED). Then rp:Matt.12.33 "Ἢ ποιήσατε τὸ δένδρον καλόν" brings a plural command (REPORTED: lexical_layer.py) and a new subject, a tree and its fruit (INFERRED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.12.30 (behind the onset: the saying on gathering and scattering) (EXTRACTED)
- rp:Matt.12.31 (onset signal: the solemn inference formula) (EXTRACTED)
- rp:Matt.12.32 (close signal: no pardon now or in the age to come) (EXTRACTED)
- rp:Matt.12.33 (across the close: the tree command) (EXTRACTED)
- sbl:Matt.12.31 (disclosure: the refusal clause is shorter) (EXTRACTED)
- sbl:Matt.12.32 (disclosure: 'this age' in place of 'the present age') (EXTRACTED)
- rp:Matt.12.34-Matt.12.37 (the rest of the speech on words, weighed for a longer row) (INFERRED)

**Rival set aside** (strongest_rejected_alternative)
Run on to 12:37 and read one long warning about words (INFERRED). The case for it is strong: 12:32 speaks of a word against Jesus as Son of Man, the mouth speaks in 12:34, an account is given in 12:36 and words acquit or condemn in 12:37 (EXTRACTED). It fails because the matters ruled on do not return, for neither Spirit nor pardon nor blasphemy is named from 12:33 to 12:37 (MEASURED: w05_checks.py), while the persons shift from an indefinite 'whoever' to hearers called vipers (INFERRED). The shared theme keeps the grade at medium, and a return of any of those three words after 12:33 would have joined the pieces (INFERRED).

**Signals** (observed_substrate_signals)
- inference formula with 'I tell you' at 12:31 (MEASURED: phr.py)
- alternation of forgiven and not forgiven across 12:31-12:32 (EXTRACTED)
- shift to a plural command at 12:33 (REPORTED: lexical_layer.py)
- no mark of either kind on the blasphemy saying itself, and WEB paragraph 12:33 after it, ignored as layout (MEASURED: w05_checks.py)

**Notes** (device_notes)
In the refusal clause sbl:Matt.12.31 "βλασφημία οὐκ ⸀ἀφεθήσεται" stops short, and it is only rp:Matt.12.31 "οὐκ ἀφεθήσεται τοῖς ἀνθρώποις" that names men again (EXTRACTED). For the present age the texts part, sbl:Matt.12.32 "ἐν ⸂τούτῳ τῷ⸃ αἰῶνι" being 'this age' and rp:Matt.12.32 "ἐν τῷ νῦν αἰῶνι" (EXTRACTED). Both verses of this saying carry signs, 12:31 in the refusal and 12:32 in the age clause (EXTRACTED). Marks: neither RP nor WEB has one at 12:31 or at 12:32 (MEASURED: w05_checks.py), and the tree saying that follows has a WEB paragraph 12:33 to itself (MEASURED: w05_checks.py). G0988 occurs in Matthew's RP text at 12:31, 15:19 and 26:65 (MEASURED: lexical_layer.py), and at 26:65 the same charge is laid against Jesus himself, so in this book the word covers speech about God's agent as well as about God (INFERRED). LSJ gives profane speech and slander among its senses (REPORTED: lexical_layer.py). Related sayings stand in Mark 3 and Luke 12, as metadata (ASSUMED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-076  Matt 12:33-12:37
- parent_collection: P25 (The Beelzebul controversy)
- unit_type: discourse_unit
- confidence: medium
- literature_type_guess: judgment saying on speech and character
- strong_or_hebrew_tags_used: G1186, G1081, G4487, G0692, G2613
- wj_or_red_letter_considered: True
- frontier_flag_considered: False

**Why these edges** (boundary_rationale)
Once the speaker against the Spirit has been told rp:Matt.12.32 "οὐκ ἀφεθήσεται αὐτῷ", the talk leaves pardon for an orchard: rp:Matt.12.33 "Ἢ ποιήσατε τὸ δένδρον καλόν" (web:Matt.12.33 “Either make the tree good and its fruit good”) (EXTRACTED). The command is plural (REPORTED: lexical_layer.py) and its hearers are named in the next breath, rp:Matt.12.34 "Γεννήματα ἐχιδνῶν", an address Matthew's RP text prints at 3:7, 12:34 and 23:33 (MEASURED: phr.py). One line of thought runs through the five verses, from tree to heart to mouth to verdict, since fruit shows the tree, talk shows the heart, and words decide the speaker's case (INFERRED). That line reaches its end in a balanced sentence, rp:Matt.12.37 "Ἐκ γὰρ τῶν λόγων σου δικαιωθήσῃ" and rp:Matt.12.37 "ἐκ τῶν λόγων σου καταδικασθήσῃ" (web:Matt.12.37 “by your words you will be condemned”) (EXTRACTED). At 12:38 Jesus is no longer the speaker, for rp:Matt.12.38 "τινες τῶν γραμματέων καὶ Φαρισαίων" come forward with a request of their own, which is the parent seam 12:37/12:38 (EXTRACTED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.12.32 (behind the onset: refusal in either age) (EXTRACTED)
- rp:Matt.12.33 (onset signal: a command about a tree) (EXTRACTED)
- rp:Matt.12.34-Matt.12.35 (interior: vipers, heart, mouth and treasure) (EXTRACTED)
- rp:Matt.12.36 (interior: idle words and judgment day) (EXTRACTED)
- sbl:Matt.12.36 (disclosure: another form of the verb of talking) (EXTRACTED)
- rp:Matt.12.37 (close signal: acquittal and condemnation by words) (EXTRACTED)
- rp:Matt.12.38 (across the close: scribes and Pharisees speak) (EXTRACTED)
- rp:Matt.3.7 (the viper address in the Baptist's mouth) (EXTRACTED)
- rp:Matt.23.33 (the viper address again) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
Break at 12:36, where rp:Matt.12.36 "Λέγω δὲ ὑμῖν ὅτι" resumes the announcing style of 12:31 and the scene moves to judgment day (INFERRED). Its best support is form, since 'I tell you' is what begins the saying just before this row (INFERRED). It is defeated by the vocabulary it would cut: people who talk idly in 12:36 take up the verb of the talking mouth in 12:34 (MEASURED: w05_checks.py), and 12:37 exists to ground 12:36 with its 'for', so two verses would be left as a sentence without its evidence (INFERRED). If 12:36 had brought a new addressee or a new image, the break would stand (INFERRED).

**Signals** (observed_substrate_signals)
- plural command and tree image at 12:33 (REPORTED: lexical_layer.py)
- viper address at 12:34, a turn toward the hearers within the speech (MEASURED: phr.py)
- paired verdict on words at 12:37, then new speakers (EXTRACTED)
- RP pilcrow 12:38, seen at the scribes' request, a hint from one edition (EXTRACTED: pmarks_Matt.json)
- WEB paragraph 12:33 where the tree comes in and WEB paragraph 12:38 where the scribes do, typographic choices of a translation (EXTRACTED: pmarks_Matt.json)

**Notes** (device_notes)
On idle talk the texts part, sbl:Matt.12.36 "ὃ ⸀λαλήσουσιν οἱ ἄνθρωποι" in the one and rp:Matt.12.36 "ὃ ἐὰν λαλήσωσιν οἱ ἄνθρωποι" in the other (EXTRACTED). The shorter is a plain future and the longer a subjunctive after a particle (INFERRED). That is the single sign verse among these sayings, 12:36 (EXTRACTED). Marks: WEB paragraph 12:33 stands by itself at the tree, the sayings on heart and mouth run on unbroken in either edition, and the scribes are met by RP pilcrow 12:38 together with WEB paragraph 12:38 (MEASURED: w05_checks.py). The verse on the good man's treasure, 12:35, is footnoted in WEB (EXTRACTED: pmarks_Matt.json). The adjective of the 'idle' word, G0692, describes in 20:3 and 20:6 men standing in the market without work (MEASURED: lexical_layer.py), so the word judged here is one that does nothing it should (INFERRED). G2613 stands at 12:7 and 12:37 (MEASURED: lexical_layer.py): those who condemned the guiltless in the first place are warned in the second that words condemn the speaker (INFERRED). A like saying on tree and treasure in Luke 6 is metadata (ASSUMED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-088  Matt 13:51-13:53
- parent_collection: P29 (In the house: interpretation, treasure, pearl, net; discourse closure)
- unit_type: discourse_closure
- confidence: medium_low
- literature_type_guess: closing dialogue and discourse ending
- strong_or_hebrew_tags_used: G4920, G1122, G3100, G2344, G5055, G3332
- wj_or_red_letter_considered: True
- frontier_flag_considered: True

**Why these edges** (boundary_rationale)
The last parable has ended in the furnace, rp:Matt.13.50 "ὁ κλαυθμὸς καὶ ὁ βρυγμὸς τῶν ὀδόντων", and Jesus turns from telling to checking: rp:Matt.13.51 "Συνήκατε ταῦτα πάντα" (web:Matt.13.51 “Have you understood all these things?”) (EXTRACTED). The onset rests on the question and on the disciples' answer, rp:Matt.13.51 "Λέγουσιν αὐτῷ", which both Greek texts carry, and not on the clause naming Jesus as speaker, which RP has and SBLGNT does not (EXTRACTED). Understanding is what the crowds lacked at 13:13 and what marked the good soil at 13:23, so their 'yes' settles a matter the whole discourse has raised (INFERRED). The scribe with old and new treasure draws the conclusion, rp:Matt.13.52 "Διὰ τοῦτο πᾶς γραμματεὺς", and the narrator ends the discourse with rp:Matt.13.53 "Καὶ ἐγένετο ὅτε ἐτέλεσεν ὁ Ἰησοῦς τὰς παραβολὰς ταύτας" (web:Matt.13.53 “When Jesus had finished these parables, he departed from there”) (EXTRACTED). That formula closes the speech it names and so stays here, and the parent seam 13:53/13:54 falls between leaving, rp:Matt.13.53 "μετῆρεν ἐκεῖθεν", and arriving, rp:Matt.13.54 "καὶ ἐλθὼν εἰς τὴν πατρίδα αὐτοῦ" (INFERRED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.13.50 (behind the onset: the furnace refrain) (EXTRACTED)
- rp:Matt.13.51 (onset signal: a question on the parables and a one-word answer) (EXTRACTED)
- sbl:Matt.13.51 (disclosure: no speaker clause, no 'Lord') (EXTRACTED)
- rp:Matt.13.52 (interior: the scribe trained for the kingdom) (EXTRACTED)
- sbl:Matt.13.52 (disclosure: the kingdom without a word for 'into') (EXTRACTED)
- rp:Matt.13.53 (close signal: the discourse-ending formula and a departure) (EXTRACTED)
- rp:Matt.13.54 (across the close: arrival in his own country) (EXTRACTED)
- rp:Matt.13.13 (the crowds' failure to understand) (EXTRACTED)
- rp:Matt.13.23 (the hearer who understands) (EXTRACTED)
- rp:Matt.12.35 (the good man bringing things out of his treasure) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
End at 13:52 and send 13:53 forward as the start of the home-town visit (INFERRED). This very nearly wins on grammar, for 'he departed from there' runs straight on into 'and coming', a participle that needs the same subject (INFERRED). RP's pilcrow is on its side as well, standing at 13:53 with none at 13:54 (MEASURED: w05_checks.py). WEB breaks at the same place, which is disclosed and not counted (MEASURED: w05_checks.py). It is refused because 'these parables' can point only backward, and because the same frame at 7:28, 11:1, 19:1 and 26:1 is kept in each case with the speech it finishes (INFERRED). That last reason is a working rule of this book's plan and not something the verse says, which is why the grade is medium_low (INFERRED). If the rule were withdrawn, 13:53 should be weighed again as the departure half of 13:54 (INFERRED).

**Signals** (observed_substrate_signals)
- question and answer at 13:51, a turn from parable to dialogue (EXTRACTED)
- DISCOURSE_ENDING at 13:53, held as the last verse of the discourse (EXTRACTED)
- RP pilcrow 13:51 at the question and RP pilcrow 13:53 at the departure, informing, the second against this close (EXTRACTED: pmarks_Matt.json)
- WEB paragraph 13:52 at the scribe and WEB paragraph 13:53 at the departure, outside the weighing as translation layout (EXTRACTED: pmarks_Matt.json)

**Notes** (device_notes)
The question opens the verse in sbl:Matt.13.51 "⸀Συνήκατε ταῦτα πάντα", and the answer there is a bare sbl:Matt.13.51 "⸀Ναί" in SBLGNT but a fuller rp:Matt.13.51 "Ναί, κύριε" (EXTRACTED). The scribe is trained sbl:Matt.13.52 "⸂τῇ βασιλείᾳ⸃" with a simple dative, or rp:Matt.13.52 "εἰς τὴν βασιλείαν" with a preposition (INFERRED). Signs: 13:51 at question and answer, 13:52 at the kingdom (EXTRACTED). Marks: the question has RP pilcrow 13:51, the answer a WEB break inside the same verse, the scribe WEB paragraph 13:52, the departure RP pilcrow 13:53 and WEB paragraph 13:53, and the arrival of 13:54 nothing in either edition (MEASURED: w05_checks.py). The type is discourse_closure because the row holds the entire formula verse and ends on it (INFERRED); the vocabulary pictures such a row as one verse, but 13:53 may not begin a row, so question and scribe travel with it (INFERRED). The householder brings things rp:Matt.13.52 "ἐκ τοῦ θησαυροῦ", with the noun G2344 that 12:35 uses of what the good and the evil man bring out of their hearts (MEASURED: lexical_layer.py), so the trained scribe is the good treasurer of the earlier saying (INFERRED). Being made a disciple, G3100, returns at 27:57 and 28:19 (MEASURED: lexical_layer.py), the second time as the task laid on these same hearers (INFERRED). G3332, the verb of departure, is at 13:53 and again in the closing formula of 19:1 (MEASURED: lexical_layer.py). Open question: whether 13:53 closes the parables or begins the visit of 13:54 (INFERRED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-089  Matt 13:54-13:58
- parent_collection: P30 (Rejection at the home town)
- unit_type: narrative_scene
- confidence: medium
- literature_type_guess: rejection scene in the home town
- strong_or_hebrew_tags_used: G3968, G1411, G4624, G0570, G1605
- wj_or_red_letter_considered: True
- frontier_flag_considered: True

**Why these edges** (boundary_rationale)
Jesus has finished the parables and gone, rp:Matt.13.53 "μετῆρεν ἐκεῖθεν", and what begins is an arrival: rp:Matt.13.54 "καὶ ἐλθὼν εἰς τὴν πατρίδα αὐτοῦ ἐδίδασκεν αὐτοὺς" (web:Matt.13.54 “Coming into his own country, he taught them in their synagogue”) (EXTRACTED). House, shore and disciples give way to a synagogue and to townspeople who know his family (INFERRED). Repeated words hold the scene together: his home country is in 13:54 and 13:57, and the mighty works asked about in 13:54 are the ones withheld in 13:58 (MEASURED: lexical_layer.py). It closes on the reason they were withheld, rp:Matt.13.58 "οὐκ ἐποίησεν ἐκεῖ δυνάμεις πολλάς" and rp:Matt.13.58 "τὴν ἀπιστίαν αὐτῶν" (web:Matt.13.58 “because of their unbelief”) (EXTRACTED). At the part boundary 13:58/14:1 the text signal is a time phrase with a new person at its centre, rp:Matt.14.1 "Ἐν ἐκείνῳ τῷ καιρῷ ἤκουσεν Ἡρῴδης" (web:Matt.14.1 “At that time, Herod the tetrarch heard the report”) (EXTRACTED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.13.53 (behind the onset: the parables finished and the place left) (EXTRACTED)
- rp:Matt.13.54 (onset signal: arrival and teaching in the home synagogue) (EXTRACTED)
- sbl:Matt.13.54 (disclosure: the Greek -ss- spelling of astonishment) (EXTRACTED)
- rp:Matt.13.55-Matt.13.56 (interior: carpenter, mother, brothers, sisters) (EXTRACTED)
- sbl:Matt.13.55 (disclosure: one brother's name) (EXTRACTED)
- rp:Matt.13.57 (interior: offence and the prophet saying) (EXTRACTED)
- sbl:Matt.13.57 (disclosure: home country without 'his') (EXTRACTED)
- rp:Matt.13.58 (close signal: few mighty works, because of unbelief) (EXTRACTED)
- rp:Matt.14.1-Matt.14.2 (across the close: Herod hears and explains) (EXTRACTED)
- rp:Matt.13.21 (the rocky hearer who stumbles) (INFERRED)

**Rival set aside** (strongest_rejected_alternative)
Start one verse earlier, at 13:53, so that departure and arrival are told in one breath (INFERRED). The sentence does read that way in both Greek texts, and the RP pilcrow is recorded at 13:53 and not here (MEASURED: w05_checks.py). It is set aside because 13:53 sums up the parables and this scene has none of them: its subject is who Jesus is, and its place is first named in 13:54 (INFERRED). On the far side, carrying on to 14:2 was tempting, since Herod speaks there of powers too, rp:Matt.14.2 "αἱ δυνάμεις ἐνεργοῦσιν", yet he responds to a report at a court and not to a sermon in a synagogue (INFERRED). The onset would move if the closing formulas were found to lead into what follows them (INFERRED).

**Signals** (observed_substrate_signals)
- arrival, new place and new audience at 13:54 (EXTRACTED)
- home country named twice, 13:54 and 13:57, as a frame (MEASURED: lexical_layer.py)
- TIME_MARKER across the close at 14:1, beside a new person (EXTRACTED)
- no RP pilcrow 13:54, which tells a little against the onset, and no WEB paragraph 13:54, which is not counted (MEASURED: w05_checks.py)
- WEB paragraph 14:1 at Herod, disclosed and not relied on (EXTRACTED: pmarks_Matt.json)

**Notes** (device_notes)
The crowd's shock is spelled sbl:Matt.13.54 "ἐκπλήσσεσθαι" in SBLGNT and, with the Attic spelling LSJ records, rp:Matt.13.54 "ἐκπλήττεσθαι" in RP (REPORTED: lexical_layer.py). The second brother is sbl:Matt.13.55 "⸀Ἰωσὴφ" (Joseph) or, as WEB follows, rp:Matt.13.55 "Ἰωσῆς" (EXTRACTED). The prophet lacks honour sbl:Matt.13.57 "ἐν τῇ ⸀πατρίδι καὶ" where RP adds a possessive, rp:Matt.13.57 "ἐν τῇ πατρίδι αὐτοῦ" (EXTRACTED). Signs: 13:55 at the family, 13:57 at the proverb (EXTRACTED). Marks: at 13:54 there is neither RP pilcrow nor WEB paragraph, WEB starts a paragraph inside 13:57, and after the unbelief comes a WEB paragraph 14:1 with no RP pilcrow (MEASURED: w05_checks.py). The verse of the family names, 13:55, carries a WEB footnote (EXTRACTED: pmarks_Matt.json). The brothers and sisters of 13:55-56 are read in divided ways, as Mary's later children in much Protestant tradition, as Joseph's older children in Eastern Orthodox tradition, and as near kin in Roman Catholic tradition (ASSUMED). None is preferred here, and no edge touches the question (INFERRED). The townspeople stumble at him with G4624, the verb of the rocky hearer in 13:21 (MEASURED: lexical_layer.py), so this visit shows in life what the sower's second soil described (INFERRED). In RP their astonishment, G1605, is the crowds' answer to his teaching at 7:28 and 22:33 too (MEASURED: lexical_layer.py), but here it turns to offence, so the same wonder ends in refusal (INFERRED). Open question: whether 13:53 belongs with this arrival (INFERRED). Mark 6 and Luke 4 tell of a like visit, as metadata (ASSUMED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-094  Matt 14:22-14:27
- parent_collection: P32 (Feeding of five thousand; walking on the sea; Gennesaret)
- unit_type: miracle_story
- confidence: medium
- literature_type_guess: nature miracle: the epiphany on the sea at night
- strong_or_hebrew_tags_used: G0315, G1684, G0630, G4008, G2293, G3798
- wj_or_red_letter_considered: True
- frontier_flag_considered: False

**Why these edges** (boundary_rationale)
The unit opens at 14:22 after the count of the fed, rp:Matt.14.21 "χωρὶς γυναικῶν καὶ παιδίων", web:Matt.14.21 “in addition to women and children” (EXTRACTED), with an immediate new action, rp:Matt.14.22 "εὐθέως ἠνάγκασεν ὁ Ἰησοῦς τοὺς μαθητὰς ἐμβῆναι εἰς τὸ πλοῖον" (EXTRACTED). SBLGNT, naming no subject, reads sbl:Matt.14.22 "εὐθέως ⸀ἠνάγκασεν τοὺς μαθητὰς ἐμβῆναι ⸀εἰς πλοῖον" (EXTRACTED). At 14:22 RP prints a pilcrow and WEB a paragraph, as Jesus sends the disciples ahead to the other side (EXTRACTED). Inside the span the parting is carried out: Jesus alone on the mountain at evening, rp:Matt.14.23 "ὀψίας δὲ γενομένης, μόνος ἦν ἐκεῖ" (EXTRACTED), the boat far out against a contrary wind, rp:Matt.14.24 "ἦν γὰρ ἐναντίος ὁ ἄνεμος" (EXTRACTED), and the disciples' cry at the sight on the water, rp:Matt.14.26 "Φάντασμά ἐστιν", rp:Matt.14.26 "ἀπὸ τοῦ φόβου ἔκραξαν" (EXTRACTED). The unit ends on the word that answers that fear, rp:Matt.14.27 "Θαρσεῖτε· ἐγώ εἰμι· μὴ φοβεῖσθε", in which "ἐγώ εἰμι" is the self-identification that ends the terror of 14:26 (INFERRED); SBLGNT prints the saying with the same words and sets its signs on the adverb and the subject, sbl:Matt.14.27 "⸀εὐθὺς δὲ ἐλάλησεν ⸂αὐτοῖς ὁ Ἰησοῦς⸃" (EXTRACTED). At 14:28 a new speaker takes the turn, rp:Matt.14.28 "Ἀποκριθεὶς δὲ αὐτῷ ὁ Πέτρος" (EXTRACTED). SBLGNT reads sbl:Matt.14.28 "Ἀποκριθεὶς δὲ ⸂αὐτῷ ὁ Πέτρος εἶπεν⸃" (EXTRACTED). Peter's words rp:Matt.14.28 "Κύριε, εἰ σὺ εἶ" test the identity just claimed (INFERRED). WEB paragraph at 14:28 as Peter takes the word (EXTRACTED). RP prints no pilcrow at 14:28 for this change of speaker (EXTRACTED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.14.21 (count of the fed, the words before the unit) (EXTRACTED)
- web:Matt.14.21 (WEB face of the count) (EXTRACTED)
- rp:Matt.14.22 (onset signal: the disciples compelled into the boat) (EXTRACTED)
- sbl:Matt.14.22 (SBLGNT verb and boat phrase) (EXTRACTED)
- rp:Matt.14.23 (Jesus alone at evening) (EXTRACTED)
- rp:Matt.14.24 (contrary wind) (EXTRACTED)
- rp:Matt.14.26 (the cry of fear) (EXTRACTED)
- rp:Matt.14.27 (close signal: the word that answers the fear) (EXTRACTED)
- sbl:Matt.14.27 (SBLGNT signs on the adverb and the subject) (EXTRACTED)
- rp:Matt.14.28 (new speaker across the seam) (EXTRACTED)
- sbl:Matt.14.28 (SBLGNT speaker phrase) (EXTRACTED)
- web:Matt.14.28 (WEB paragraph at Peter's answer) (EXTRACTED)
- rp:Matt.14.32 (the wind drops, cited by the rival) (EXTRACTED)
- rp:Matt.14.33 (worship that the rival takes as the close of one crossing) (INFERRED)
- rp:Matt.14.22-Matt.14.33 (the undivided-crossing rival) (INFERRED)
- rp:Matt.14.15 (the plea to dismiss the crowds) (EXTRACTED)
- sbl:Matt.14.22-Matt.14.27 (SBLGNT signs at 14:22, 14:24, 14:25, 14:26 and 14:27) (EXTRACTED)
- web:Matt.14.25 (WEB footnote on the watch of the night) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
The chief rival leaves the sea story undivided, 14:22-14:33 as one row of 12 verses: Peter's rp:Matt.14.28 "εἰ σὺ εἶ" takes up, in the form of a condition, the words of Jesus, rp:Matt.14.27 "ἐγώ εἰμι", while the contrary wind of 14:24 finally drops at 14:32, rp:Matt.14.32 "ἐκόπασεν ὁ ἄνεμος", and the worship of 14:33 answers the whole crossing (INFERRED). What defeats it: 14:22-14:27 is complete as an epiphany to the disciples together, fear met by a word, while 14:28-14:33 turns on Peter, with his own appeal, failure and rescue (INFERRED). A second rival starts the unit at 14:24 and leaves 14:22-14:23 with the feeding, since 14:23 carries out the dismissal pleaded for at 14:15 (INFERRED); it loses because 14:22 already puts the disciples on the sea, the setting of what follows (INFERRED). The doubt lies in the split at 14:27/14:28, which a reader who takes the crossing as one miracle will reject (INFERRED).

**Signals** (observed_substrate_signals)
- RP pilcrow at 14:22, the disciples compelled into the boat (EXTRACTED)
- self-identification rp:Matt.14.27 "ἐγώ εἰμι" at 14:27 answering the fear of 14:26 (EXTRACTED)
- WEB paragraph at 14:28 for Peter's turn (EXTRACTED)
- evening phrase rp:Matt.14.23 "ὀψίας δὲ γενομένης" inside the unit, the hour of the crossing (EXTRACTED)

**Notes** (device_notes)
In SBLGNT the night crossing carries critical signs at 14:22 on the verb of compelling and the boat, at 14:24 where it reads sbl:Matt.14.24 "⸂σταδίους πολλοὺς ἀπὸ τῆς γῆς ἀπεῖχεν⸃" for the boat's distance from land against RP rp:Matt.14.24 "ἤδη μέσον τῆς θαλάσσης ἦν", at 14:25 on the verb and the pronoun, at 14:26 on the order of the disciples' seeing and on the sea, and at 14:27 on the adverb and the subject (EXTRACTED). WEB prints footnotes at 14:25 on the watch of the night and at 14:27 on the words It is I (EXTRACTED). Lexical layer: rp:Matt.14.22 "ἠνάγκασεν" is G0315, which SBLGNT prints with a sign as sbl:Matt.14.22 "⸀ἠνάγκασεν", and RP Matthew uses the verb of compelling in 1 verse, the sending off of the disciples (MEASURED: lexical_layer.py); Abbott-Smith glosses it to necessitate, compel by force or persuasion, constrain (REPORTED: lexical_layer.py). Boarding, rp:Matt.14.22 "ἐμβῆναι", is G1684, 6 times in RP, and the far shore rp:Matt.14.22 "πέραν" is G4008, 7 times, a pair that frames the crossing (MEASURED: lexical_layer.py). The dismissal rp:Matt.14.22 "ἀπολύσῃ" is G0630 (MEASURED: lexical_layer.py). The evening of 14:23, rp:Matt.14.23 "ὀψίας", is G3798, the hour when Jesus prays alone on the mountain (MEASURED: lexical_layer.py). Courage, rp:Matt.14.27 "Θαρσεῖτε", is G2293 with 3 RP uses, the other two in healing stories (MEASURED: lexical_layer.py), glossed to be of good courage (REPORTED: lexical_layer.py, Abbott-Smith). That self-naming phrase rp:Matt.14.27 "ἐγώ εἰμι" stands in 5 RP verses of Matthew (MEASURED: w06_measure.py). The night crossing has counterparts in two other Gospels, both without Peter's walk on the water, and they stay metadata (ASSUMED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-095  Matt 14:28-14:33
- parent_collection: P32 (Feeding of five thousand; walking on the sea; Gennesaret)
- unit_type: miracle_story
- confidence: medium
- literature_type_guess: nature miracle: Peter on the water and the confession in the boat
- strong_or_hebrew_tags_used: G3640, G1365, G2869, G4352, G0756, G4074, G1684
- wj_or_red_letter_considered: True
- frontier_flag_considered: False

**Why these edges** (boundary_rationale)
The unit opens when Peter answers the word of 14:27, rp:Matt.14.27 "ἐγώ εἰμι· μὴ φοβεῖσθε" (EXTRACTED), with a conditional appeal, rp:Matt.14.28 "Ἀποκριθεὶς δὲ αὐτῷ ὁ Πέτρος", rp:Matt.14.28 "Κύριε, εἰ σὺ εἶ, κέλευσόν με πρός σε ἐλθεῖν" (EXTRACTED). SBLGNT reads sbl:Matt.14.28 "Ἀποκριθεὶς δὲ ⸂αὐτῷ ὁ Πέτρος εἶπεν⸃" and sbl:Matt.14.28 "⸂ἐλθεῖν πρὸς σὲ⸃" at 14:28 (EXTRACTED). The speaker changes from Jesus to Peter, and the action narrows from the whole boat to one disciple on the water (INFERRED). Peter's appeal at 14:28 begins a WEB paragraph (EXTRACTED), while RP prints no pilcrow at 14:28 (EXTRACTED). The RP paragraph that starts at 14:22 thus runs on through Peter's walk (EXTRACTED). Inside the unit the episode runs as appeal, permission, walk, fear and sinking, cry and rescue, the cry rp:Matt.14.30 "Κύριε, σῶσόν με" as he sinks, and after the rescue the question put to him, rp:Matt.14.31 "Ὀλιγόπιστε, εἰς τί ἐδίστασας" (EXTRACTED). The wind that opposed the boat at 14:24 abates when they board, rp:Matt.14.32 "ἐκόπασεν ὁ ἄνεμος" (EXTRACTED), and the boat's company worships, rp:Matt.14.33 "Ἀληθῶς θεοῦ υἱὸς εἶ" (EXTRACTED); the confession rounds off the episode and the crossing together (INFERRED). After the unit, 14:34 has the crossing completed and a new land, rp:Matt.14.34 "διαπεράσαντες ἦλθον", Gennesaret (EXTRACTED). RP pilcrow at 14:34 as they reach Gennesaret, with a WEB paragraph at 14:34 as well (EXTRACTED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.14.27 (the self-identification Peter answers, the words before the unit) (EXTRACTED)
- rp:Matt.14.28 (onset signal: Peter's conditional appeal) (EXTRACTED)
- sbl:Matt.14.28 (SBLGNT speaker phrase and word order) (EXTRACTED)
- web:Matt.14.28 (WEB paragraph at Peter's answer) (EXTRACTED)
- rp:Matt.14.30 (Peter's cry) (EXTRACTED)
- rp:Matt.14.31 (rescue and rebuke) (EXTRACTED)
- rp:Matt.14.24 (the contrary wind) (EXTRACTED)
- rp:Matt.14.32 (the wind abates) (EXTRACTED)
- rp:Matt.14.33 (close signal: worship in the boat) (EXTRACTED)
- sbl:Matt.14.33 (SBLGNT boat phrase) (EXTRACTED)
- rp:Matt.14.34 (crossing complete, a new land across the seam) (EXTRACTED)
- web:Matt.14.34 (WEB paragraph at the arrival) (EXTRACTED)
- rp:Matt.14.22-Matt.14.33 (the undivided-crossing rival) (INFERRED)
- rp:Matt.14.33-Matt.14.36 (the second rival's close and summary) (INFERRED)
- rp:Matt.16.8 (the little-faith rebuke again) (MEASURED: lexical_layer.py)
- sbl:Matt.14.28-Matt.14.33 (SBLGNT signs at 14:28, 14:29, 14:30, 14:32 and 14:33) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
The chief rival again joins 14:22-14:33 into one sea story, and from this side its case is that Peter's rp:Matt.14.28 "εἰ σὺ εἶ" makes no sense unless the hearer still has in mind the rp:Matt.14.27 "ἐγώ εἰμι" of 14:27, so a unit at 14:28 leans backward (INFERRED). That lean is real, but a unit can answer what precedes it and still be its own episode, here with its own actor, crisis and rescue, and the rebuke rp:Matt.14.31 "Ὀλιγόπιστε" at 14:31 judges Peter by himself (INFERRED). A second rival ends the unit at 14:32 and makes 14:33-14:36 a close and summary, since the worship comes from those in the boat rather than from Peter (INFERRED); it loses because 14:34 moves to land and a new people, while 14:33 still speaks from the boat, rp:Matt.14.33 "ἐν τῷ πλοίῳ" (EXTRACTED). SBLGNT prints the boat phrase as sbl:Matt.14.33 "ἐν τῷ ⸀πλοίῳ" (EXTRACTED).

**Signals** (observed_substrate_signals)
- speaker change at 14:28, rp:Matt.14.28 "Ἀποκριθεὶς δὲ αὐτῷ ὁ Πέτρος", a phrase that SBLGNT prints inside a sign span, sbl:Matt.14.28 "Ἀποκριθεὶς δὲ ⸂αὐτῷ ὁ Πέτρος εἶπεν⸃" (EXTRACTED)
- wind resolved, rp:Matt.14.24 "ὁ ἄνεμος" at 14:24 and rp:Matt.14.32 "ἐκόπασεν ὁ ἄνεμος" at 14:32 (EXTRACTED)
- RP pilcrow at 14:34 for the arrival in Gennesaret, counted at the landing seam (EXTRACTED)
- WEB paragraphs inside the span at 14:29, in mid-verse at the walk, and at 14:31 (EXTRACTED)

**Notes** (device_notes)
SBLGNT signs in 14:28-14:33 fall at 14:28 on the speaker phrase and the order of coming to you, at 14:29 on the boat and on the coming to Jesus, at 14:30 on the adjective for the strong wind, at 14:32 on the participle of boarding and at 14:33 on the boat (EXTRACTED). At 14:29 RP has the infinitive rp:Matt.14.29 "ἐλθεῖν" for Peter's purpose (EXTRACTED). SBLGNT has a finite verb, sbl:Matt.14.29 "⸂καὶ ἦλθεν⸃" (EXTRACTED). At 14:32 RP has rp:Matt.14.32 "ἐμβάντων" for getting into the boat (EXTRACTED). SBLGNT has sbl:Matt.14.32 "⸀ἀναβάντων" (EXTRACTED). Lexical layer: the rebuke word rp:Matt.14.31 "Ὀλιγόπιστε" is G3640, an adjective RP Matthew uses 4 times, again at 16:8 for the disciples and their bread (MEASURED: lexical_layer.py); Abbott-Smith has of little faith or trust for it (REPORTED: lexical_layer.py). Doubting, rp:Matt.14.31 "ἐδίστασας", is G1365, twice in RP (MEASURED: lexical_layer.py), glossed to doubt, hesitate (REPORTED: lexical_layer.py, Abbott-Smith). Ceasing of the wind, rp:Matt.14.32 "ἐκόπασεν", is G2869, used in 1 verse of RP Matthew for this calming (MEASURED: lexical_layer.py); the Abbott-Smith gloss for the verb, of the wind, is to abate, cease raging (REPORTED: lexical_layer.py). Worship in the boat, rp:Matt.14.33 "προσεκύνησαν", is G4352, 13 times in RP (MEASURED: lexical_layer.py). Peter beginning to sink, rp:Matt.14.30 "ἀρξάμενος", is G0756, also 13 times (MEASURED: lexical_layer.py). Peter's name rp:Matt.14.28 "Πέτρος", inside the SBLGNT sign span sbl:Matt.14.28 "⸂αὐτῷ ὁ Πέτρος εἶπεν⸃", is G4074, 24 times (MEASURED: lexical_layer.py). RP's verb of boarding at 14:32 is G1684 (REPORTED: lexical_layer.py). Peter's walk on the water stands in Matthew's telling alone among the Gospel sea crossings, a point of metadata that decides nothing (ASSUMED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-106  Matt 16:13-16:16
- parent_collection: P36 (Peter's confession)
- unit_type: narrative_scene
- confidence: medium_low
- literature_type_guess: dialogue scene: the question about the Son of Man and Peter's confession
- strong_or_hebrew_tags_used: G3313, G2065, G4396, G5547, G4074
- wj_or_red_letter_considered: True
- frontier_flag_considered: False

**Why these edges** (boundary_rationale)
The boat exchange ends with the narrator's comment on the teaching, rp:Matt.16.12 "ἀλλὰ ἀπὸ τῆς διδαχῆς" (EXTRACTED). At 16:13 Jesus arrives in a new district, rp:Matt.16.13 "Ἐλθὼν δὲ ὁ Ἰησοῦς εἰς τὰ μέρη Καισαρείας τῆς Φιλίππου", web:Matt.16.13 “Now when Jesus came into the parts of Caesarea Philippi” (EXTRACTED). RP pilcrow at 16:13 as Jesus reaches Caesarea Philippi, with a WEB paragraph at 16:13 also (EXTRACTED). A place clause and a question to the disciples begin the scene, rp:Matt.16.13 "ἠρώτα τοὺς μαθητὰς" (EXTRACTED). Inside the span come two questions, what people say, rp:Matt.16.13 "Τίνα με λέγουσιν" (EXTRACTED). SBLGNT reads sbl:Matt.16.13 "⸀Τίνα λέγουσιν" (EXTRACTED). Then the question turns to the disciples, rp:Matt.16.15 "Ὑμεῖς δὲ τίνα με λέγετε εἶναι" (EXTRACTED). The unit ends with Simon Peter's answer, rp:Matt.16.16 "Σὺ εἶ ὁ χριστὸς ὁ υἱὸς τοῦ θεοῦ τοῦ ζῶντος", web:Matt.16.16 “You are the Christ, the Son of the living God” (EXTRACTED). WEB starts paragraphs at 16:14, 16:15 and 16:16, one per turn of speech (EXTRACTED). At 16:17 Jesus answers Peter by name, rp:Matt.16.17 "Μακάριος εἶ, Σίμων Βαριωνᾶ" (EXTRACTED), with a pronoun in the singular, rp:Matt.16.17 "σοι" (EXTRACTED). The seam is kept at the confession because speaker and form change at 16:17, from the disciples' answer to a beatitude for one man, and because 16:13-16:16 is complete as question and answer (INFERRED). The doubt sits here: the reply of 16:17-16:19 answers the confession, and the silence command of 16:20 takes up its title (INFERRED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.16.12 (the teaching, the words before the unit) (EXTRACTED)
- rp:Matt.16.13 (onset signal: arrival in Caesarea Philippi and the question) (EXTRACTED)
- sbl:Matt.16.13 (SBLGNT question word) (EXTRACTED)
- web:Matt.16.13 (WEB face and WEB paragraph at the arrival) (EXTRACTED)
- rp:Matt.16.14 (what people say) (EXTRACTED)
- sbl:Matt.16.14 (SBLGNT verb of answering) (EXTRACTED)
- web:Matt.16.14-Matt.16.16 (WEB paragraphs at the turns of speech) (EXTRACTED)
- rp:Matt.16.15 (the question to the disciples) (EXTRACTED)
- rp:Matt.16.16 (close signal: Peter's confession) (EXTRACTED)
- web:Matt.16.16 (WEB face of the confession) (EXTRACTED)
- rp:Matt.16.17 (the beatitude across the seam) (EXTRACTED)
- rp:Matt.16.20 (the title in the silence command, cited by the rival) (EXTRACTED)
- rp:Matt.16.13-Matt.16.20 (the one-scene rival) (INFERRED)
- rp:Matt.16.13-Matt.16.14 (the second rival) (INFERRED)
- rp:Matt.16.17-Matt.16.19 (the reply that answers the confession) (INFERRED)
- rp:Matt.26.63 (the confession clause again) (MEASURED: w06_measure.py)
- rp:Matt.15.21 (the district noun before) (MEASURED: lexical_layer.py)

**Rival set aside** (strongest_rejected_alternative)
The chief rival keeps 16:13-16:20 as one unit, framed by the title at 16:16 and again in the silence command, rp:Matt.16.20 "ὁ χριστός" (EXTRACTED). For it: one place and one audience hold from 16:13 to 16:20 (INFERRED). Against it: the beatitude of 16:17 changes the form from dialogue to an address to Peter alone, while the confession already answers the question of 16:15 (INFERRED). A second rival puts the seam at 16:14/16:15, parting what others say from what the disciples say (INFERRED). It loses because the two questions are one inquiry joined by a contrastive rp:Matt.16.15 "δὲ" (EXTRACTED).

**Signals** (observed_substrate_signals)
- RP pilcrow at 16:13 with the arrival near Caesarea Philippi (EXTRACTED)
- place clause rp:Matt.16.13 "Ἐλθὼν δὲ ὁ Ἰησοῦς", which the measure finds once in RP Matthew (MEASURED: w06_measure.py)
- confession rp:Matt.16.16 "Σὺ εἶ ὁ χριστὸς" at 16:16, a clause that recurs at 26:63 (MEASURED: w06_measure.py)
- WEB paragraphs at 16:13, 16:14, 16:15 and 16:16 for the turns of speech (EXTRACTED)

**Notes** (device_notes)
SBLGNT puts a critical sign at 16:13 on the question word (EXTRACTED). At 16:14 the editions spell the verb of answering differently, rp:Matt.16.14 "εἶπον" in RP (EXTRACTED). SBLGNT spells it sbl:Matt.16.14 "εἶπαν" (EXTRACTED). The layer parses the RP pronoun of 16:15, rp:Matt.16.15 "Ὑμεῖς", as plural, the disciples together (REPORTED: lexical_layer.py). Lexical layer: the district noun rp:Matt.16.13 "μέρη" is G3313, as at the withdrawal toward Tyre and Sidon in 15:21 (MEASURED: lexical_layer.py). He asked, rp:Matt.16.13 "ἠρώτα", is G2065, a verb with 3 RP hits, here a teacher questioning his own (MEASURED: lexical_layer.py). Prophets, rp:Matt.16.14 "προφητῶν", is G4396, among the guesses of the people (MEASURED: lexical_layer.py). The title rp:Matt.16.16 "χριστὸς" is G5547, 17 times in RP Matthew, again in the silence command of 16:20 (MEASURED: lexical_layer.py). Peter's double name at 16:16, rp:Matt.16.16 "Σίμων Πέτρος", carries G4074, 24 RP occurrences (MEASURED: lexical_layer.py). Peter's confession is reported in other Gospels in other words, a reception matter kept out of the warrant (ASSUMED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-107  Matt 16:17-16:20
- parent_collection: P36 (Peter's confession)
- unit_type: discourse_unit
- confidence: medium_low
- literature_type_guess: discourse unit: the beatitude on Simon, the rock and the keys, and the command to silence
- strong_or_hebrew_tags_used: G3107, G4073, G4074, G1577, G2807, G1210, G3089, G0932, G1291, G5547
- wj_or_red_letter_considered: True
- frontier_flag_considered: True

**Why these edges** (boundary_rationale)
Peter's confession ends on the title, rp:Matt.16.16 "ὁ υἱὸς τοῦ θεοῦ τοῦ ζῶντος" (EXTRACTED). At 16:17 Jesus answers, rp:Matt.16.17 "ὁ Ἰησοῦς εἶπεν αὐτῷ", and the address turns to one man, rp:Matt.16.17 "Μακάριος εἶ, Σίμων Βαριωνᾶ" (EXTRACTED). The form changes from question and answer to a beatitude with promises, spoken in the singular, rp:Matt.16.18 "Κἀγὼ δέ σοι λέγω" (EXTRACTED). WEB paragraph at 16:17 as Jesus answers Peter (EXTRACTED). RP sets no pilcrow before the beatitude at 16:17 (EXTRACTED). The span holds the beatitude, the naming of Peter with the rock, rp:Matt.16.18 "καὶ ἐπὶ ταύτῃ τῇ πέτρᾳ" (EXTRACTED), and the keys with binding and loosing, rp:Matt.16.19 "δώσω σοὶ τὰς κλεῖς" (EXTRACTED). SBLGNT reads sbl:Matt.16.19 "⸀δώσω σοι τὰς ⸀κλεῖδας" at 16:19 (EXTRACTED). The unit ends with a command to silence that repeats the title, rp:Matt.16.20 "Τότε διεστείλατο" (EXTRACTED). SBLGNT reads sbl:Matt.16.20 "τότε ⸀διεστείλατο" (EXTRACTED). At 16:21 a new period starts, rp:Matt.16.21 "Ἀπὸ τότε ἤρξατο", web:Matt.16.21 “From that time, Jesus began to show his disciples” (EXTRACTED). RP pilcrow at 16:21 at the announcement of suffering, with a WEB paragraph there as well (EXTRACTED). The temporal phrase moves the narrative from who Jesus is to what he must suffer (INFERRED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.16.16 (the confession, the words before the unit) (EXTRACTED)
- rp:Matt.16.17 (onset signal: the reply and the beatitude) (EXTRACTED)
- sbl:Matt.16.17 (SBLGNT participle and particle) (EXTRACTED)
- web:Matt.16.17 (WEB paragraph at the reply) (EXTRACTED)
- rp:Matt.16.18 (the naming and the rock) (EXTRACTED)
- rp:Matt.16.19 (the keys, binding and loosing) (EXTRACTED)
- sbl:Matt.16.19 (SBLGNT wording of the keys) (EXTRACTED)
- rp:Matt.16.20 (close signal: the command to silence) (EXTRACTED)
- sbl:Matt.16.20 (SBLGNT wording of the command) (EXTRACTED)
- web:Matt.16.20 (WEB follows the longer wording) (EXTRACTED)
- rp:Matt.16.21 (the temporal phrase across the seam) (EXTRACTED)
- web:Matt.16.21 (WEB face and WEB paragraph) (EXTRACTED)
- rp:Matt.16.13-Matt.16.20 (the one-scene rival) (INFERRED)
- rp:Matt.16.20-Matt.16.21 (the second rival) (INFERRED)
- rp:Matt.5.3-Matt.5.11 (the beatitudes, the other uses of the adjective) (MEASURED: lexical_layer.py)
- rp:Matt.7.24-Matt.7.25 (the rock noun before) (MEASURED: lexical_layer.py)
- rp:Matt.18.17 (the assembly noun again) (MEASURED: lexical_layer.py)
- rp:Matt.18.18 (binding and loosing again) (MEASURED: lexical_layer.py)

**Rival set aside** (strongest_rejected_alternative)
The chief rival keeps 16:13-16:20 whole, since 16:17-16:19 answers the confession and 16:20 forbids the disciples to spread the title Peter confessed (INFERRED). For it: one place, one audience, and the title at 16:16 and 16:20 (INFERRED). Against it: the address at 16:17 changes form and person, from the disciples' answer to a beatitude in the singular (INFERRED). A second rival puts a seam at 16:19/16:20, ending the address to Peter with the keys and joining the silence command to the turn at 16:21 (INFERRED). It loses because 16:20 turns back to the disciples and finishes the scene at Caesarea Philippi, while 16:21 starts a new period with its own temporal phrase (INFERRED). The doubt: the reply and the command belong to one exchange with the confession, so both halves of the scene are kept at reduced confidence (INFERRED).

**Signals** (observed_substrate_signals)
- beatitude rp:Matt.16.17 "Μακάριος εἶ" with a singular address at 16:17 (EXTRACTED)
- WEB paragraph at 16:17 for the reply to Peter (EXTRACTED)
- command to silence at 16:20 with the title rp:Matt.16.20 "ὁ χριστός" (EXTRACTED)
- RP pilcrow at 16:21 at the announcement of suffering, weighed after the silence command (EXTRACTED)

**Notes** (device_notes)
SBLGNT critical signs in 16:17-16:20 stand at 16:17 around the participle and its particle, at 16:19 on the verb of giving, the keys and the two conditional particles, and at 16:20 on the verb of charging, the disciples and the copula (EXTRACTED). At 16:17 RP has rp:Matt.16.17 "Καὶ ἀποκριθεὶς" (EXTRACTED). SBLGNT has sbl:Matt.16.17 "⸂ἀποκριθεὶς δὲ⸃" (EXTRACTED). At 16:20 RP reads rp:Matt.16.20 "ὅτι αὐτός ἐστιν Ἰησοῦς ὁ χριστός" (EXTRACTED). SBLGNT reads sbl:Matt.16.20 "ὅτι αὐτός ⸀ἐστιν ὁ χριστός", without the personal name (EXTRACTED). WEB follows the longer wording there, web:Matt.16.20 “he was Jesus the Christ” (EXTRACTED). WEB prints footnote markers inside 16:18, so no WEB words are quoted across them (EXTRACTED). The rock and the keys of 16:18-16:19 are read in divided ways across the Christian traditions, and this row records the readings without choosing among them (INFERRED). In Roman Catholic teaching the rock is Peter, and the keys pass to an office that continues after him (ASSUMED: general background, no reception source staged). Many Protestant interpreters take the rock to be Peter's confession, or the Christ whom he confesses (ASSUMED: general background, no reception source staged). Eastern Orthodox and many patristic writers read it of Peter's faith, or of Peter as the one who confessed (ASSUMED: general background, no reception source staged). The reception sources themselves are not staged here (UNAVAILABLE). No seam in this row rests on any of these readings (INFERRED). Lexical layer: blessed, rp:Matt.16.17 "Μακάριος", is G3107, and of its 13 RP uses 9 are the beatitudes of 5:3-5:11, while 16:17 addresses one named man (MEASURED: lexical_layer.py). Rock, rp:Matt.16.18 "πέτρᾳ", is G4073, 5 RP uses, the house built on rock at 7:24-7:25 among them (MEASURED: lexical_layer.py). Abbott-Smith files 16:18 under a metaphorical sense and sends the reader to commentators for its meaning (REPORTED: lexical_layer.py, Abbott-Smith). The name spoken at 16:18, rp:Matt.16.18 "Πέτρος", is G4074 (MEASURED: lexical_layer.py). Assembly, rp:Matt.16.18 "ἐκκλησίαν", is G1577, 3 times in RP, twice more at 18:17 (MEASURED: lexical_layer.py). For this noun the lexicon's sense 1 is an assembly of citizens (REPORTED: lexical_layer.py, Abbott-Smith). Keys, rp:Matt.16.19 "κλεῖς", is G2807, once in RP Matthew (MEASURED: lexical_layer.py). SBLGNT spells the keys sbl:Matt.16.19 "⸀κλεῖδας" (EXTRACTED). Bind, rp:Matt.16.19 "δήσῃς", is G1210 and loose, rp:Matt.16.19 "λύσῃς", is G3089, and the same pair of verbs returns at 18:18 (MEASURED: lexical_layer.py). The kingdom in the keys phrase, rp:Matt.16.19 "βασιλείας", is G0932 (MEASURED: lexical_layer.py). Charged, rp:Matt.16.20 "διεστείλατο", is G1291, used in this verse alone in RP Matthew (MEASURED: lexical_layer.py), to command, charge expressly in Abbott-Smith's middle sense (REPORTED: lexical_layer.py). The title at the end of 16:20, rp:Matt.16.20 "χριστός", is G5547, closing the command (MEASURED: lexical_layer.py). The counterpart scene in another Gospel lacks the words of 16:17-16:19, held as metadata and weighed for no seam (ASSUMED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-121  Matt 18:23-19:2
- parent_collection: P41 (The erring brother; forgiveness; discourse closure)
- unit_type: parable
- confidence: medium_low
- literature_type_guess: parable of the unforgiving servant with application, then the discourse-ending formula and travel notice
- strong_or_hebrew_tags_used: G3666, G4868, G0591, G4697, G4889, G0863, G0080, G5055, G3332, G1563, G2323, G3076
- wj_or_red_letter_considered: True
- frontier_flag_considered: True

**Why these edges** (boundary_rationale)
Peter's exchange ends at 18:22 with "ἕως ἑβδομηκοντάκις ἑπτά" (rp:Matt.18.22) (EXTRACTED: RP). At 18:23 a parable formula opens the story, "Διὰ τοῦτο ὡμοιώθη ἡ βασιλεία τῶν οὐρανῶν ἀνθρώπῳ βασιλεῖ" (rp:Matt.18.23), a king who "ἠθέλησεν συνᾶραι λόγον" (rp:Matt.18.23) (EXTRACTED: RP); the formula recurs at 13:24 and 22:2 (MEASURED: w07_measure.py counts 3 verses with this one). The story moves through three scenes (INFERRED). The reckoning runs from "Ἀρξαμένου δὲ αὐτοῦ συναίρειν" (rp:Matt.18.24) at 18:24 to the release "τὸ δάνειον ἀφῆκεν αὐτῷ" (rp:Matt.18.27) at 18:27 (EXTRACTED: RP). The servant goes out, "Ἐξελθὼν δὲ ὁ δοῦλος ἐκεῖνος" (rp:Matt.18.28), at 18:28 and has his fellow servant held at 18:30 "ἕως οὗ ἀποδῷ" (rp:Matt.18.30) (EXTRACTED: RP). The report, "ἐλυπήθησαν σφόδρα" (rp:Matt.18.31), leads to the king's verdict "πᾶσαν τὴν ὀφειλὴν ἐκείνην ἀφῆκά σοι" (rp:Matt.18.32) and to the debtor handed over at 18:34 "ἕως οὗ ἀποδῷ" (rp:Matt.18.34) (EXTRACTED: RP). The plea for patience recurs at 18:26 and 18:29 (MEASURED: w07_measure.py, plea phrase in 2 verses), which ties the halves together (INFERRED). At 18:35 "Οὕτως καὶ ὁ πατήρ μου" (rp:Matt.18.35) applies it to the hearers (EXTRACTED: RP). Then 19:1 gives the formula "Καὶ ἐγένετο ὅτε ἐτέλεσεν ὁ Ἰησοῦς τοὺς λόγους" (rp:Matt.19.1), found in RP at 11:1, 13:53, 19:1 and 26:1 (MEASURED: w07_measure.py, 4 RP verses, with 7:28 added in SBLGNT), and the move "μετῆρεν ἀπὸ τῆς Γαλιλαίας" (rp:Matt.19.1); 19:2 ends the notice with "καὶ ἐθεράπευσεν αὐτοὺς" (rp:Matt.19.2) (EXTRACTED: RP). The closure belongs with the discourse it ends and cannot head a unit, so it stays here and the next unit opens at 19:3 with "πειράζοντες αὐτόν" (rp:Matt.19.3) (INFERRED). The unit runs 15 verses, beyond an 8-verse target, because the parable needs its two debts and the closure must stay attached (INFERRED). RP prints no pilcrow at 18:23, inside the unit or at 19:3, while WEB has paragraph starts at 18:28, 18:29, 19:1 and 19:3 (EXTRACTED: RP, WEB); the parable formula and the closure formula weigh more here (INFERRED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.18.22 "ἕως ἑβδομηκοντάκις ἑπτά": the exchange before ends (EXTRACTED: RP)
- rp:Matt.18.23 "Διὰ τοῦτο ὡμοιώθη ἡ βασιλεία τῶν οὐρανῶν ἀνθρώπῳ βασιλεῖ": parable formula at the onset (EXTRACTED: RP)
- web:Matt.18.24-Matt.18.34 the three scenes of the story, from the reckoning to the jailers (EXTRACTED: WEB)
- rp:Matt.18.27 "τὸ δάνειον ἀφῆκεν αὐτῷ": the release that the verdict recalls (EXTRACTED: RP)
- rp:Matt.18.33 "οὐκ ἔδει καὶ σὲ ἐλεῆσαι τὸν σύνδουλόν σου": the king's question links the two debts (EXTRACTED: RP)
- rp:Matt.18.35 "Οὕτως καὶ ὁ πατήρ μου": application to the hearers (EXTRACTED: RP)
- rp:Matt.19.1 "Καὶ ἐγένετο ὅτε ἐτέλεσεν ὁ Ἰησοῦς τοὺς λόγους": discourse-ending formula (EXTRACTED: RP)
- rp:Matt.19.2 "καὶ ἐθεράπευσεν αὐτοὺς": end of the travel notice (EXTRACTED: RP)
- rp:Matt.19.3 "πειράζοντες αὐτόν": new approach after the seam (EXTRACTED: RP)

**Rival set aside** (strongest_rejected_alternative)
A seam at 18:27/18:28, where WEB starts a paragraph and "Ἐξελθὼν δὲ ὁ δοῦλος ἐκεῖνος" (rp:Matt.18.28) turns from the king to the servant, giving 18:23-27 and 18:28-19:2 and bringing the length down (INFERRED). Rejected because the king's question "οὐκ ἔδει καὶ σὲ ἐλεῆσαι τὸν σύνδουλόν σου" (rp:Matt.18.33) at 18:33 draws the point from the release of 18:27, so 18:28-35 cannot stand without 18:23-27 (INFERRED). A seam at 18:35/19:1 is the other rival, but the travel close of 19:1-2 cannot open a unit and goes with the discourse it closes (INFERRED). Length and these seams keep confidence below medium (INFERRED).

**Signals** (observed_substrate_signals)
- parable formula at 18:23 (MEASURED: w07_measure.py)
- discourse-ending formula at 19:1 with the travel notice in 19:2 (MEASURED: w07_measure.py)
- WEB paragraph starts at 18:28, 18:29 and 19:1 inside the unit (EXTRACTED: WEB)

**Notes** (device_notes)
Nine verses of the parable carry SBLGNT signs: 18:24, 18:25, 18:26, 18:28, 18:29, 18:30, 18:31, 18:34 and 18:35 (EXTRACTED: SBLGNT). SBLGNT reads 18:26 "⸀Μακροθύμησον ἐπʼ ⸀ἐμοί" (sbl:Matt.18.26) against RP "Κύριε, μακροθύμησον ἐπ’ ἐμοί" (rp:Matt.18.26), 18:34 "τὸ ⸀ὀφειλόμενον" (sbl:Matt.18.34) against RP "τὸ ὀφειλόμενον αὐτῷ" (rp:Matt.18.34), and 18:35 "ὁ ⸀οὐράνιος" (sbl:Matt.18.35) against RP "ὁ ἐπουράνιος" (rp:Matt.18.35) (EXTRACTED: the two Greek texts); SBLGNT lacks the RP words "τὰ παραπτώματα αὐτῶν" (rp:Matt.18.35) at 18:35 (EXTRACTED: SBLGNT, RP). WEB footnotes 18:24 and 18:28 (EXTRACTED: WEB). G4889 has 5 occurrences, 18:28, 18:29, 18:31, 18:33 and 24:49, G4697 has 5, and G3332 has 2, 13:53 and 19:1 (MEASURED: lexical_layer.py), glossed to depart (REPORTED: Abbott-Smith via lexical_layer.py). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-122  Matt 19:3-19:9
- parent_collection: P42 (Divorce; eunuchs; children)
- unit_type: controversy_dialogue
- confidence: medium_low
- literature_type_guess: controversy dialogue on divorce with a scriptural appeal and ruling
- strong_or_hebrew_tags_used: G3985, G0630, G1832, G0156, G4202, G3429, G5563
- wj_or_red_letter_considered: True
- frontier_flag_considered: True

**Why these edges** (boundary_rationale)
The travel notice ends at 19:2 with "καὶ ἐθεράπευσεν αὐτοὺς" (rp:Matt.19.2) (EXTRACTED: RP). At 19:3 opponents arrive, "Καὶ προσῆλθον αὐτῷ οἱ Φαρισαῖοι πειράζοντες αὐτόν" (rp:Matt.19.3), and SBLGNT reads 19:3 "Καὶ προσῆλθον ⸀αὐτῷ Φαρισαῖοι πειράζοντες αὐτὸν" (sbl:Matt.19.3) (EXTRACTED: RP, SBLGNT); the testing participle appears at 16:1 and 19:3 (MEASURED: w07_measure.py, 2 verses for the participle). Their question asks whether one may "ἀπολῦσαι τὴν γυναῖκα αὐτοῦ κατὰ πᾶσαν αἰτίαν" (rp:Matt.19.3) (EXTRACTED: RP). Jesus answers at 19:4 with "Οὐκ ἀνέγνωτε" (rp:Matt.19.4) and the words "ἀπ’ ἀρχῆς" (rp:Matt.19.4), closes the appeal at 19:6 with "Ὃ οὖν ὁ θεὸς συνέζευξεν, ἄνθρωπος μὴ χωριζέτω" (rp:Matt.19.6), meets the counter-question of 19:7 ("Λέγουσιν αὐτῷ" (rp:Matt.19.7)) by returning to "ἀπ’ ἀρχῆς" (rp:Matt.19.8) at 19:8, and gives the ruling at 19:9, "Λέγω δὲ ὑμῖν ὅτι" (rp:Matt.19.9) (EXTRACTED: RP); the phrase about the beginning stands at 19:4, 19:8 and 24:21 (MEASURED: w07_measure.py over RP and SBLGNT, 3 verses). At 19:10 the speakers change to the disciples, "Λέγουσιν αὐτῷ οἱ μαθηταὶ αὐτοῦ" (rp:Matt.19.10), and SBLGNT reads 19:10 "Λέγουσιν αὐτῷ οἱ ⸀μαθηταί" (sbl:Matt.19.10) (EXTRACTED: RP, SBLGNT). On 19:9 church traditions are divided over the scope of "μὴ ἐπὶ πορνείᾳ" (rp:Matt.19.9) and over remarriage (ASSUMED); this cut keeps 19:9 with the reply it ends and takes no side (UNAVAILABLE: attribution of positions). WEB opens paragraphs at 19:3, 19:4, 19:7, 19:8 and 19:10, and RP prints no pilcrow from 19:3 to 19:12 (EXTRACTED: RP, WEB); the change of speakers at 19:10 carries the cut (INFERRED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.19.2 "καὶ ἐθεράπευσεν αὐτοὺς": the travel notice before the seam ends (EXTRACTED: RP)
- sbl:Matt.19.3 "Καὶ προσῆλθον ⸀αὐτῷ Φαρισαῖοι πειράζοντες αὐτὸν": opponents arrive (EXTRACTED: SBLGNT)
- rp:Matt.19.3 "ἀπολῦσαι τὴν γυναῖκα αὐτοῦ κατὰ πᾶσαν αἰτίαν": the question (EXTRACTED: RP)
- rp:Matt.19.4 "Οὐκ ἀνέγνωτε" and "ἀπ’ ἀρχῆς": the appeal (EXTRACTED: RP)
- rp:Matt.19.5-Matt.19.7 the appeal to the creation texts and the counter-question (EXTRACTED: RP)
- rp:Matt.19.8 "ἀπ’ ἀρχῆς": the appeal resumed (EXTRACTED: RP)
- rp:Matt.19.9 "Λέγω δὲ ὑμῖν ὅτι" and "μὴ ἐπὶ πορνείᾳ": the ruling that ends the reply (EXTRACTED: RP)
- sbl:Matt.19.10 "Λέγουσιν αὐτῷ οἱ ⸀μαθηταί": disciples speak after the seam (EXTRACTED: SBLGNT)

**Rival set aside** (strongest_rejected_alternative)
19:3-12 as one controversy, since "ἡ αἰτία" (rp:Matt.19.10) at 19:10 picks up "πᾶσαν αἰτίαν" (rp:Matt.19.3) at 19:3 and the disciples react to the ruling just given (INFERRED). Rejected because the reply to the opponents is complete at 19:9 and 19:10 begins an exchange with new speakers and its own frame of receiving the word (INFERRED). The merged unit would run to 10 verses, and the noun link is real, so confidence is held below medium (INFERRED).

**Signals** (observed_substrate_signals)
- opponents' approach with a testing participle at 19:3 (MEASURED: w07_measure.py)
- appeal to the beginning at 19:4 and 19:8 (MEASURED: w07_measure.py)
- speaker change to the disciples at 19:10 (EXTRACTED: RP, SBLGNT)

**Notes** (device_notes)
The divorce dialogue has SBLGNT signs at 19:3, 19:4, 19:5, 19:7 and 19:9 (EXTRACTED: SBLGNT). SBLGNT reads 19:4 "ὁ ⸀κτίσας" (sbl:Matt.19.4) against RP "ὁ ποιήσας" (rp:Matt.19.4), and 19:5 "⸀Ἕνεκα" (sbl:Matt.19.5) and "⸀κολληθήσεται" (sbl:Matt.19.5) against RP "Ἕνεκεν" (rp:Matt.19.5) and "προσκολληθήσεται" (rp:Matt.19.5) (EXTRACTED: SBLGNT, RP); at 19:9 SBLGNT encloses "⸂καὶ ὁ ἀπολελυμένην γαμήσας μοιχᾶται⸃" (sbl:Matt.19.9) in signs, its text otherwise in line with RP there (EXTRACTED: SBLGNT, RP). G4202 has 3 occurrences, 5:32, 15:19 and 19:9 (MEASURED: lexical_layer.py), glossed fornication, unchastity (REPORTED: lexical_layer.py, LSJ); G0156 has 3 occurrences, 19:3, 19:10 and 27:37 (MEASURED: lexical_layer.py). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-128  Matt 20:1-20:7
- parent_collection: P43 The rich man; the first and the last; the vineyard workers
- unit_type: parable
- confidence: medium
- literature_type_guess: Parable, opening scene: the hiring
- strong_or_hebrew_tags_used: G3664, G3617, G3409, G0290, G1831
- wj_or_red_letter_considered: True
- frontier_flag_considered: True

**Why these edges** (boundary_rationale)
The parable opens at 20:1 with "Ὁμοία γάρ ἐστιν ἡ βασιλεία τῶν οὐρανῶν ἀνθρώπῳ οἰκοδεσπότῃ" (rp:Matt.20.1), after the maxim of 19:30, "Πολλοὶ δὲ ἔσονται πρῶτοι ἔσχατοι" (rp:Matt.19.30), WEB “many will be last who are first” (web:Matt.19.30) (EXTRACTED). The comparison formula is a parable onset, and the WEB paragraph at 20:1 informs the same seam (EXTRACTED: formula and paragraph, INFERRED: onset role). Its connective "γάρ" (rp:Matt.20.1) keeps the story tied to the maxim it illustrates, so the cut at 19:30/20:1 parts a saying from its illustration and needs the case made on both sides of it (INFERRED). Inside, the householder goes out at daybreak, "ἐξῆλθεν ἅμα πρωῒ μισθώσασθαι" (rp:Matt.20.1), and again at the third, sixth, ninth and eleventh hours in 20:3-6, and he sends men into the vineyard at those hours (EXTRACTED). The verb of hiring brackets the unit, "μισθώσασθαι" (rp:Matt.20.1) at 20:1 and "ἐμισθώσατο" (rp:Matt.20.7) at 20:7, the 2 verses of Matthew's RP text that use it (MEASURED: lexical_layer.py). The hiring ends when the eleventh-hour men are sent with "Ὑπάγετε καὶ ὑμεῖς εἰς τὸν ἀμπελῶνα" (rp:Matt.20.7) (EXTRACTED). At 20:8 the time changes to evening, "Ὀψίας δὲ γενομένης" (rp:Matt.20.8), and the lord speaks to someone new, his steward, so the payment begins its own scene there (EXTRACTED: wording, INFERRED: seam). In RP, 20:1 and 20:8 both fall inside the paragraph that starts at 19:23 (EXTRACTED). WEB starts paragraphs at 20:7, within that verse as well, and at 20:8, and these inform the end seam (EXTRACTED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.19.30-Matt.20.1 seam 19:30/20:1, a maxim then a comparison formula: "Πολλοὶ δὲ ἔσονται πρῶτοι ἔσχατοι, καὶ ἔσχατοι πρῶτοι" then "Ὁμοία γάρ ἐστιν ἡ βασιλεία τῶν οὐρανῶν" (EXTRACTED)
- rp:Matt.20.7 close of the hiring: "Λέγει αὐτοῖς, Ὑπάγετε καὶ ὑμεῖς εἰς τὸν ἀμπελῶνα" (EXTRACTED)
- rp:Matt.20.8 onset of the payment scene after: "Ὀψίας δὲ γενομένης λέγει ὁ κύριος τοῦ ἀμπελῶνος τῷ ἐπιτρόπῳ αὐτοῦ" (EXTRACTED)
- rp:Matt.20.1 "μισθώσασθαι" (G3409) occurs 2 times in Matthew's RP text, at 20:1 and 20:7 (MEASURED: lexical_layer.py)
- rp:Matt.20.1 "οἰκοδεσπότῃ" (G3617) occurs 7 times in Matthew's RP text, at 10:25, 13:27, 13:52, 20:1, 20:11, 21:33 and 24:43 (MEASURED: lexical_layer.py); Abbott-Smith groups the man-and-householder phrase at 13:52, 20:1 and 21:33 (REPORTED: lexical_layer.py)
- rp:Matt.20.1 "ἀμπελῶνα" (G0290) occurs 10 times in Matthew's RP text, at 20:1, 20:2, 20:4, 20:7, 20:8, 21:28, 21:33, 21:39, 21:40 and 21:41 (MEASURED: lexical_layer.py)
- rp:Matt.20.1 "ἐξῆλθεν" (G1831), the going out that 20:3, 20:5 and 20:6 repeat (EXTRACTED)
- rp:Matt.20.1 "Ὁμοία" (G3664) heads the comparison (EXTRACTED)
- sbl:Matt.20.7 SBLGNT reads "λέγει αὐτοῖς· Ὑπάγετε καὶ ὑμεῖς εἰς τὸν ⸀ἀμπελῶνα" and ends the verse there (EXTRACTED)
- rp:Matt.20.7 RP continues with "καὶ ὃ ἐὰν ᾖ δίκαιον λήψεσθε", a promise SBLGNT does not print, which leaves the end of the hiring where it is (EXTRACTED: wording, INFERRED: effect)
- rp:Matt.20.1 RP paragraph layer: no pilcrow at the opening verse 20:1 (EXTRACTED); the pilcrow before it stands at 19:23 (EXTRACTED); no pilcrow inside the span (EXTRACTED); no pilcrow at 20:8, the verse after the span (EXTRACTED); the next pilcrow stands at 20:20 (EXTRACTED)
- web:Matt.20.1 WEB paragraph layer: a WEB paragraph begins at the opening verse 20:1 (EXTRACTED); inside the span WEB paragraphs begin at 20:7 (EXTRACTED); a mid-verse WEB paragraph stands within 20:7 (EXTRACTED); a WEB paragraph begins at 20:8, the verse after the span (EXTRACTED)
- sbl:Matt.20.2 SBLGNT critical signs stand in 20:2, 20:5, 20:6 and 20:7 (EXTRACTED); RP and SBLGNT differ in wording at 20:2, 20:6 and 20:7 (EXTRACTED)
- web:Matt.20.2 WEB prints a footnote at 20:2, 20:3, 20:5 and 20:6 (EXTRACTED)
- rp:Matt.19.23 rp:Matt.20.3-Matt.20.6 rp:Matt.20.9-Matt.20.16 rp:Matt.22.2: other verses this row's prose names, listed so that they can be found (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
The parable read whole, 20:1-16, is the leading rival, because the comparison formula of 20:1 governs the story to its end and the lord's reply in 20:13-15 answers men hired in 20:1-7 (INFERRED). It is not adopted because the evening of 20:8 changes the time and brings in the steward, giving the payment an onset of its own, and a sixteen-verse unit would pass over that turn in the story (INFERRED).

**Signals** (observed_substrate_signals)
- comparison formula opening a story told for the maxim
- hiring at daybreak and at four later hours
- Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation
- World English Bible (WEB); its attribution terms travel with any quotation

**Notes** (device_notes)
"Ὁμοία γάρ ἐστιν" (rp:Matt.20.1) at 20:1 belongs to the comparison formulas that open parables in Matthew, a family that returns at 22:2 for the wedding feast (EXTRACTED). The hours counted in 20:3-6 prepare the hour counting of the payment at 20:9 and 20:12 (EXTRACTED). WEB prints footnotes at 20:2, 20:3, 20:5 and 20:6 (EXTRACTED).

## M8-Matt-129  Matt 20:8-20:16
- parent_collection: P43 The rich man; the first and the last; the vineyard workers
- unit_type: parable
- confidence: medium
- literature_type_guess: Parable, closing scene: the payment
- strong_or_hebrew_tags_used: G3798, G2012, G3408, G1111, G2083, G2078, G2822, G1588
- wj_or_red_letter_considered: True
- frontier_flag_considered: True

**Why these edges** (boundary_rationale)
The payment scene opens at 20:8 with "Ὀψίας δὲ γενομένης" (rp:Matt.20.8), after the eleventh-hour men have been sent with "Ὑπάγετε καὶ ὑμεῖς εἰς τὸν ἀμπελῶνα" (rp:Matt.20.7), WEB “You also go into the vineyard” (web:Matt.20.7) (EXTRACTED). The change of time and the new addressee, the steward told "Κάλεσον τοὺς ἐργάτας" (rp:Matt.20.8), give the scene its onset (INFERRED). The order of payment, "ἀρξάμενος ἀπὸ τῶν ἐσχάτων ἕως τῶν πρώτων" (rp:Matt.20.8), sets up the complaint of 20:11-12 and the reversal at the close, so the unit runs from the command to the maxim that answers it (INFERRED). The lord's reply to one complainant, "Ἑταῖρε, οὐκ ἀδικῶ σε" (rp:Matt.20.13), carries the argument through 20:15 (EXTRACTED). The unit closes at 20:16 with "Οὕτως ἔσονται οἱ ἔσχατοι πρῶτοι, καὶ οἱ πρῶτοι ἔσχατοι" (rp:Matt.20.16), the maxim of 19:30 turned around, and RP goes on with "πολλοὶ γάρ εἰσιν κλητοί, ὀλίγοι δὲ ἐκλεκτοί" (rp:Matt.20.16), a clause SBLGNT does not print in this verse (EXTRACTED). Either way the maxim ends the parable, and 20:17 moves the scene onto the road, "Καὶ ἀναβαίνων ὁ Ἰησοῦς εἰς Ἱεροσόλυμα" (rp:Matt.20.17) (EXTRACTED: wording, INFERRED: closure). Nine verses are kept together because the complaint at 20:11-12 and the reply at 20:13-15 dispute the payment of 20:9-10, and a cut at 20:13 would part the complaint from its answer (INFERRED). RP prints no pilcrow at 20:8 or at 20:17 (EXTRACTED). WEB starts paragraphs at 20:13 and at 20:17, which inform the reading without settling it (EXTRACTED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.20.7-Matt.20.8 seam 20:7/20:8, the hiring ended and evening come: "Ὑπάγετε καὶ ὑμεῖς εἰς τὸν ἀμπελῶνα" then "Ὀψίας δὲ γενομένης" (EXTRACTED)
- rp:Matt.20.16 closing maxim: "Οὕτως ἔσονται οἱ ἔσχατοι πρῶτοι, καὶ οἱ πρῶτοι ἔσχατοι" (EXTRACTED)
- rp:Matt.20.17 onset of the unit after, a change of place: "Καὶ ἀναβαίνων ὁ Ἰησοῦς εἰς Ἱεροσόλυμα" (EXTRACTED)
- rp:Matt.20.8 "ἐπιτρόπῳ" (G2012) occurs 1 time in Matthew's RP text, here (MEASURED: lexical_layer.py)
- rp:Matt.20.8 "Ὀψίας" (G3798) occurs at 8:16, 14:15, 14:23, 16:2, 20:8, 26:20 and 27:57 in Matthew's RP text (MEASURED: lexical_layer.py)
- rp:Matt.20.8 "μισθόν" (G3408) has 10 RP occurrences in Matthew, at 5:12, 5:46, 6:1, 6:2, 6:5, 6:16, 10:41 twice, 10:42 and 20:8 (MEASURED: lexical_layer.py)
- rp:Matt.20.11 "ἐγόγγυζον" (G1111) occurs 1 time in Matthew's RP text, here (MEASURED: lexical_layer.py)
- rp:Matt.20.13 "Ἑταῖρε" (G2083) occurs at 11:16, 20:13, 22:12 and 26:50 in RP, and at 3 of these in SBLGNT, which lacks 11:16 (MEASURED: lexical_layer.py)
- rp:Matt.20.16 "κλητοί" (G2822) occurs at 20:16 and 22:14 in RP and at 22:14 in SBLGNT (MEASURED: lexical_layer.py)
- rp:Matt.20.16 "ἐκλεκτοί" (G1588) occurs at 20:16, 22:14, 24:22, 24:24 and 24:31 in RP, and SBLGNT lacks 20:16 (MEASURED: lexical_layer.py)
- sbl:Matt.20.16 SBLGNT reads "οὕτως ἔσονται οἱ ἔσχατοι πρῶτοι καὶ οἱ πρῶτοι ⸀ἔσχατοι" and ends the verse there (EXTRACTED)
- sbl:Matt.20.15 SBLGNT reads "⸀οὐκ ἔξεστίν μοι ⸂ὃ θέλω ποιῆσαι⸃ ἐν τοῖς ἐμοῖς" (EXTRACTED)
- rp:Matt.20.15 RP reads "Ἢ οὐκ ἔξεστίν μοι ποιῆσαι ὃ θέλω ἐν τοῖς ἐμοῖς" (EXTRACTED); neither difference moves the close at 20:16 (INFERRED)
- rp:Matt.20.8 RP paragraph layer: no pilcrow at the opening verse 20:8 (EXTRACTED); the pilcrow before it stands at 19:23 (EXTRACTED); no pilcrow inside the span (EXTRACTED); no pilcrow at 20:17, the verse after the span (EXTRACTED); the next pilcrow stands at 20:20 (EXTRACTED)
- web:Matt.20.8 WEB paragraph layer: a WEB paragraph begins at the opening verse 20:8 (EXTRACTED); inside the span WEB paragraphs begin at 20:13 (EXTRACTED); a WEB paragraph begins at 20:17, the verse after the span (EXTRACTED)
- sbl:Matt.20.8 SBLGNT critical signs stand in 20:8, 20:9, 20:10, 20:12, 20:13, 20:15 and 20:16 (EXTRACTED); RP and SBLGNT differ in wording at 20:10, 20:12, 20:13, 20:15 and 20:16 (EXTRACTED)
- rp:Matt.19.30-Matt.20.6 rp:Matt.20.9-Matt.20.10 rp:Matt.20.12 rp:Matt.20.14 rp:Matt.22.12 rp:Matt.22.14: other verses this row's prose names, listed so that they can be found (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
Splitting at 20:13, where WEB starts a paragraph and the lord answers "ἑνὶ αὐτῶν" (rp:Matt.20.13), would give the payment and the complaint one unit and the reply with the maxim another (EXTRACTED: paragraph, INFERRED: rival). That cut is rejected because the reply addresses the very complaint of 20:12, while the parable read whole, 20:1-16, stays the other serious candidate and is weighed against the evening onset at 20:8 (INFERRED).

**Signals** (observed_substrate_signals)
- evening payment ordered from the eleventh-hour men back to the men of daybreak
- a maxim of reversal closes the parable
- Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation
- World English Bible (WEB); its attribution terms travel with any quotation

**Notes** (device_notes)
The address "Ἑταῖρε" (rp:Matt.20.13) returns at 22:12, where the king questions the guest who lacks a wedding garment, and in both places it introduces a rebuke (EXTRACTED: wording, INFERRED: function). RP's closing clause "πολλοὶ γάρ εἰσιν κλητοί, ὀλίγοι δὲ ἐκλεκτοί" (rp:Matt.20.16) stands again at 22:14, where SBLGNT prints it too (EXTRACTED). The RP and SBLGNT counts for G2822 and G1588 differ by this verse because of that clause (MEASURED: lexical_layer.py).

## M8-Matt-155  Matt 24:1-24:3
- parent_collection: P52 (Temple departure; the question; the beginning of birth pains)
- unit_type: narrative_scene
- confidence: medium
- literature_type_guess: narrative frame of the eschatological discourse: temple departure, prediction and the disciples' question
- strong_or_hebrew_tags_used: G2411, G3952, G4930, G0991, G2521, G4334, G4592, G3735, G0611, G0281
- wj_or_red_letter_considered: True
- frontier_flag_considered: False

**Why these edges** (boundary_rationale)
Onset signal at the seam 23:39/24:1 (EXTRACTED). The lament closes in Jesus' own voice with "Εὐλογημένος ὁ ἐρχόμενος ἐν ὀνόματι κυρίου" (rp:Matt.23.39), and the narrator returns in 24:1 with a departure, "Καὶ ἐξελθὼν ὁ Ἰησοῦς ἐπορεύετο" (rp:Matt.24.1): speaker, voice and place change together, and that change is the text signal of 23:39/24:1 (EXTRACTED). The temple he walks out of is the house said at 23:38 to be left desolate, so the scene moves away from the place the speech condemned (INFERRED). Close at 24:3/24:4. The disciples ask "πότε ταῦτα ἔσται" (rp:Matt.24.3), and the demonstrative points back to Jesus' saying "Οὐ βλέπετε πάντα ταῦτα" (rp:Matt.24.2) (EXTRACTED), and the answer then starts with its own speech formula, "Καὶ ἀποκριθεὶς ὁ Ἰησοῦς εἶπεν αὐτοῖς" (rp:Matt.24.4), a turn from the questioners to the one who answers (EXTRACTED). Departure, the saying about the buildings and the question on the mount are held as one exchange, because the question has nothing to refer to without the saying (INFERRED). 24:3 adds a place and a participle clause, "Καθημένου δὲ αὐτοῦ ἐπὶ τοῦ ὄρους τῶν Ἐλαιῶν" (rp:Matt.24.3) (EXTRACTED); the layer parses the participle V-PNP-GSM (REPORTED: lexical_layer.py), and with its own subject it reads as a genitive absolute, a seated teacher whose setting suits the speech that follows, which is why the cut at 24:2/24:3 was weighed (INFERRED). RP and SBLGNT differ at 24:1, 24:2 and 24:3: SBLGNT reads "⸂ἀπὸ τοῦ ἱεροῦ ἐπορεύετο⸃" (sbl:Matt.24.1) for the verb and its phrase at 24:1 and "⸂ταῦτα πάντα⸃" (sbl:Matt.24.2) for the two pronouns at 24:2, while the departure and the question quoted here stand in both texts (EXTRACTED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.23.39 (far side of the onset seam: the lament ends in Jesus' voice, "Εὐλογημένος ὁ ἐρχόμενος ἐν ὀνόματι κυρίου") (EXTRACTED)
- rp:Matt.24.1 (onset signal at 23:39/24:1: the narrator's departure, "Καὶ ἐξελθὼν ὁ Ἰησοῦς ἐπορεύετο") (EXTRACTED), no RP pilcrow at 24:1 (MEASURED: w10_measure.py)
- rp:Matt.24.2 (the saying the question resumes, "Οὐ βλέπετε πάντα ταῦτα", SBLGNT orders the two pronouns the other way) (EXTRACTED)
- rp:Matt.24.3 (interior candidate weighed and declined: Olivet setting and question, "Καθημένου δὲ αὐτοῦ", RP pilcrow and WEB paragraph both sit at the seated teacher and inform it) (EXTRACTED)
- rp:Matt.24.4 (far side of the close: the answer's speech formula, "Καὶ ἀποκριθεὶς ὁ Ἰησοῦς εἶπεν αὐτοῖς", WEB indents the answer at 24:4, which RP leaves without a pilcrow) (EXTRACTED)
- sbl:Matt.24.1 (SBLGNT reads "⸂ἀπὸ τοῦ ἱεροῦ ἐπορεύετο⸃" inside a sign span) (EXTRACTED)
- web:Matt.24.1-Matt.24.3 (unit extent: departure, prediction, question, sign verses 24:1, 24:2, 24:3, which are also its difference verses) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
Cut at 24:2/24:3, opening the speech rows at 24:3 (INFERRED). For it: 24:3 moves to the Mount of Olives, begins with the participle clause "Καθημένου δὲ αὐτοῦ" (rp:Matt.24.3), and its question sets out what the long answer then treats (EXTRACTED), and the RP pilcrow at 24:3, beside the WEB paragraph there, informs this reading and decides nothing (EXTRACTED). Against it: the question "πότε ταῦτα ἔσται" (rp:Matt.24.3) leans on the prediction of 24:2 for its referent, and 24:3 is the disciples' turn, so it belongs to the frame and not to the answering speaker's stretch that 24:4 starts (INFERRED). Evidence that 24:3 heads the whole speech, rather than ending the temple exchange, would turn this decision (INFERRED).

**Signals** (observed_substrate_signals)
- narrator departure from the temple at 24:1, closing the lament scene (EXTRACTED)
- AMEN_SAYING family at 24:2, inside the stone-upon-stone prediction (EXTRACTED)
- RP pilcrow 24:3 at the Olivet setting; RP prints no pilcrow at 24:1 or 24:4 (MEASURED: w10_measure.py)
- WEB paragraphs at 24:1, 24:3 and 24:4 around the temple exchange (EXTRACTED)
- departure, buildings and question carry SBLGNT signs at 24:1, 24:2 and 24:3 (EXTRACTED)

**Notes** (device_notes)
Voice extents: 23:39 Jesus, 24:1 narrator, 24:2 Jesus, 24:3 narrator and then the disciples, 24:4 Jesus (INFERRED), and WEB quotation marks and the stripped red-letter markup were set aside (INFERRED). At 24:3 SBLGNT reads "Εἰπὸν" (sbl:Matt.24.3) where RP prints the verb of telling in another form, and "⸀καὶ συντελείας" (sbl:Matt.24.3) where RP repeats the article before the second noun (EXTRACTED). RP prints G2411 twice in 24:1 for the temple and 11 times in Matthew (MEASURED: lexical_layer.py), and its SBLGNT words are contested, so no SBLGNT figure is given (MEASURED: lexical_layer.py). The question's noun G3952 recurs inside the answer: RP Matthew has it 4 times, at 24:3, 24:27, 24:37 and 24:39 (MEASURED: lexical_layer.py). For G4930 the RP places are 13:39, 13:40, 13:49, 24:3 and 28:20, and the gloss consummation, completion comes from Abbott-Smith (REPORTED: lexical_layer.py). G0991 stands at 24:2 and again at 24:4, the verb of seeing turned into a warning across the close seam (MEASURED: lexical_layer.py), and it moves no boundary (INFERRED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-156  Matt 24:4-24:8
- parent_collection: P52 (Temple departure; the question; the beginning of birth pains)
- unit_type: discourse_unit
- confidence: medium
- literature_type_guess: prophetic discourse: warnings against deception, calamities named birth pangs
- strong_or_hebrew_tags_used: G0611, G0991, G4105, G5056, G5604, G5119, G2347, G3860
- wj_or_red_letter_considered: True
- frontier_flag_considered: False

**Why these edges** (boundary_rationale)
Onset at 24:3/24:4. The disciples' question ends “What is the sign of your coming, and of the end of the age?” (web:Matt.24.3), and 24:4 opens the reply with a participle of answering and a verb of saying, "Καὶ ἀποκριθεὶς ὁ Ἰησοῦς εἶπεν αὐτοῖς" (rp:Matt.24.4), followed at once by a warning in the second person, "Βλέπετε μή τις ὑμᾶς πλανήσῃ" (rp:Matt.24.4) (EXTRACTED). The warning's verb is G4105, which RP Matthew prints at 24:4, 24:5, 24:11 and 24:24 inside this speech (MEASURED: lexical_layer.py). Close at 24:8/24:9. False christs, wars, famines and earthquakes are summed up by "Πάντα δὲ ταῦτα ἀρχὴ ὠδίνων" (rp:Matt.24.8), a verbless clause whose noun G5604 RP Matthew prints once, at 24:8 (MEASURED: lexical_layer.py). Then "Τότε παραδώσουσιν ὑμᾶς εἰς θλίψιν" (rp:Matt.24.9) moves from what the hearers will hear about to what will be done to them (EXTRACTED). The summary label closes the run of birth-pain events and 24:9 begins the hearers' own hardships, so the seam falls between them (INFERRED). Inside the row 24:6 says "οὔπω ἐστὶν τὸ τέλος" (rp:Matt.24.6), which holds the end off, and 24:8 calls the events a beginning (EXTRACTED), and both look forward to the end named at 24:14, which is why the merge with 24:9-14 was weighed (INFERRED). The gloss for G5604 is birth pang and, as metaphor, extreme suffering, with Mt 24:8 cited by the Abbott-Smith entry (REPORTED: lexical_layer.py). WEB starts paragraphs at 24:4 and 24:9 where the reply and the handing over begin (EXTRACTED), while the RP text leaves 24:4, 24:5-8 and 24:9 without a pilcrow (MEASURED: w10_measure.py); those marks inform the reading here (EXTRACTED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.24.3 (far side of the onset: the question the speech answers, "Καὶ τί τὸ σημεῖον") (EXTRACTED)
- rp:Matt.24.4 (onset signal: speech formula and warning, "Καὶ ἀποκριθεὶς ὁ Ἰησοῦς εἶπεν αὐτοῖς", the reply is indented in WEB, no RP pilcrow at the reply) (EXTRACTED)
- rp:Matt.24.8 (close: the summary clause, "Πάντα δὲ ταῦτα ἀρχὴ ὠδίνων") (EXTRACTED)
- rp:Matt.24.9 (far side of the close: the hearers handed over, "Τότε παραδώσουσιν ὑμᾶς εἰς θλίψιν", WEB breaks before the handing over, no RP pilcrow at 24:9) (EXTRACTED)
- rp:Matt.24.14 (rival anchor: the end arrives, "καὶ τότε ἥξει τὸ τέλος") (INFERRED)
- rp:Matt.24.6 (the end held off, "οὔπω ἐστὶν τὸ τέλος", G5056 in RP Matthew at 10:22, 17:25, 24:6, 24:13, 24:14 and 26:58) (MEASURED: lexical_layer.py)
- web:Matt.24.4-Matt.24.8 (unit extent, sign verses 24:6 and 24:7, both also difference verses) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
Run 24:4-14 together as one row, with no cut at 24:8/24:9 (INFERRED). For it: the noun of the end frames the stretch, held off at 24:6 and arriving at 24:14 in "καὶ τότε ἥξει τὸ τέλος" (rp:Matt.24.14), and 24:9 follows 24:8 with a bare temporal adverb, the speaker, place and audience unchanged (EXTRACTED). Against it: 24:8 gathers the preceding events under one label, a beginning of birth pains, and 24:9 turns the address to the hearers' own handing over and death (EXTRACTED), while an eleven-verse row would also pass the working size of two to eight verses (INFERRED). If the frame of the end were judged the controlling structure, the merge would be preferred, and that doubt keeps confidence at medium (INFERRED).

**Signals** (observed_substrate_signals)
- speech onset at 24:4 answering the question of 24:3 (EXTRACTED)
- summary clause at 24:8 naming the calamities a beginning (EXTRACTED)
- WEB paragraphs at 24:4 and 24:9 framing the birth-pain list; no RP pilcrow at 24:4 or 24:9 (MEASURED: w10_measure.py)
- wars and famines signed by SBLGNT at 24:6 and 24:7 (EXTRACTED)

**Notes** (device_notes)
Voice: Jesus speaks from 24:4 through 24:8, the narrator silent and the speaker unchanged (INFERRED). SBLGNT signs 24:6 and 24:7 and differs there: at 24:6 SBLGNT reads "δεῖ ⸀γὰρ γενέσθαι" (sbl:Matt.24.6) where RP has one more word before the infinitive, and at 24:7 it reads "⸀λιμοὶ καὶ σεισμοὶ" (sbl:Matt.24.7) with one noun fewer in the list of calamities (EXTRACTED). G4105, the verb of leading astray, stands in RP Matthew at 18:12, 18:12, 18:13, 22:29, 24:4, 24:5, 24:11 and 24:24, so the warning of 24:4 comes back twice more in this speech (MEASURED: lexical_layer.py). G5604 has rp occurrences 1 (MEASURED: lexical_layer.py), so the summary noun reads as a closing label for the list rather than as a motif that recurs (INFERRED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-162  Matt 24:36-24:42
- parent_collection: P55 (The unknown day; watchfulness; the faithful servant)
- unit_type: discourse_unit
- confidence: medium_low
- literature_type_guess: prophetic exhortation: the unknown day and the call to watch
- strong_or_hebrew_tags_used: G4012, G1492, G1127, G3952, G5618, G5119, G1097
- wj_or_red_letter_considered: True
- frontier_flag_considered: True

**Why these edges** (boundary_rationale)
Onset at 24:35/24:36. The sayings close with "οἱ δὲ λόγοι μου οὐ μὴ παρέλθωσιν" (rp:Matt.24.35), and 24:36 opens with a heading on a new topic, "Περὶ δὲ τῆς ἡμέρας ἐκείνης καὶ ὥρας οὐδεὶς οἶδεν" (rp:Matt.24.36): the time is near, 24:33 said, but its day is known to no one (EXTRACTED). The two heading words "Περὶ δὲ" (rp:Matt.24.36) open 4 RP verses of Matthew, 20:6, 22:31, 24:36 and 27:46 (MEASURED: w10_measure.py); at 22:31 and here a genitive follows and the phrase names a topic, while at 20:6 and 27:46 an accusative follows and it names a time of day (INFERRED). Close at 24:42/24:43. The stretch ends with an inference and a command, "Γρηγορεῖτε οὖν, ὅτι οὐκ οἴδατε" (rp:Matt.24.42), whose not knowing answers the no one knows of 24:36, a frame of knowing around the Noah comparison and the pairs taken and left (INFERRED). The opening words of 24:42 stand in RP Matthew at 2 verses, 24:42 and 25:13, where they close the parable of the virgins (MEASURED: w10_measure.py). 24:43 then begins a new illustration with a call to know, "Ἐκεῖνο δὲ γινώσκετε" (rp:Matt.24.43), with a householder and a thief as its figures (EXTRACTED). SBLGNT prints within a sign span at 24:36 a clause on the Son, "⸂οὐδὲ ὁ υἱός⸃" (sbl:Matt.24.36), which RP and WEB lack, and WEB carries a footnote at 24:36 (EXTRACTED), and the clause is disclosed and decides nothing about the seam (EXTRACTED). WEB starts a paragraph at 24:36, 1 of the 8 verses 24:36-43 (EXTRACTED), and RP prints no pilcrow from 24:36 to 24:43 (MEASURED: w10_measure.py); these marks inform both seams (EXTRACTED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.24.35 (far side of the onset: the words that will not pass, "οἱ δὲ λόγοι μου οὐ μὴ παρέλθωσιν") (EXTRACTED)
- rp:Matt.24.36 (onset signal: topic heading and no one knowing, "Περὶ δὲ τῆς ἡμέρας ἐκείνης καὶ ὥρας οὐδεὶς οἶδεν", a WEB paragraph begins with the heading, no RP pilcrow at 24:36) (EXTRACTED)
- sbl:Matt.24.36 (SBLGNT clause on the Son inside a sign span, "⸂οὐδὲ ὁ υἱός⸃", WEB footnote here) (EXTRACTED)
- rp:Matt.24.42 (close: inference and command, "Γρηγορεῖτε οὖν, ὅτι οὐκ οἴδατε") (EXTRACTED)
- rp:Matt.25.13 (the same opening words close the virgins parable) (MEASURED: w10_measure.py)
- rp:Matt.24.43 (far side of the close: a call to know and a new figure, "Ἐκεῖνο δὲ γινώσκετε") (EXTRACTED), no RP pilcrow and no WEB paragraph at 24:43 (MEASURED: w10_measure.py)
- web:Matt.24.36-Matt.24.42 (unit extent, sign verses 24:36, 24:37, 24:38, 24:39, 24:40, 24:41, 24:42) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
Cut at 24:41/24:42, so that the command opens the thief illustration as 24:42-44 (INFERRED). For it: 24:42 commands watching, 24:43 grounds the command with a householder who would have watched, using the same verb, "ἐγρηγόρησεν ἄν" (rp:Matt.24.43), and 24:44 repeats the call with "Διὰ τοῦτο καὶ ὑμεῖς γίνεσθε ἕτοιμοι" (rp:Matt.24.44), a neat pattern of command, image and command (INFERRED). Against it: the not knowing of 24:42 completes the frame begun by the heading of 24:36, and the same command-sentence closes the virgins parable at 25:13, so in this speech it works as a closing line, while 24:43 starts on its own call to know (INFERRED). If the watch verb shared by 24:42 and 24:43 were weighted above the frame of knowing, the rival would win, and that doubt keeps confidence medium-low (INFERRED).

**Signals** (observed_substrate_signals)
- topic heading at 24:36 with a genitive (EXTRACTED)
- frame of knowing from 24:36 to 24:42 around Noah and the two in the field (INFERRED)
- WEB paragraph 24:36 with a footnote on the angels of heaven; RP prints no pilcrow at 24:36-43 (MEASURED: w10_measure.py)
- Noah's days through the mill, with SBLGNT signs at 24:36, 24:37, 24:38, 24:39, 24:40, 24:41 and 24:42 (EXTRACTED)

**Notes** (device_notes)
SBLGNT signs the seven verses 24:36-42 and differs from RP at 24:36, 24:37, 24:38, 24:40, 24:41 and 24:42: at 24:37 it reads "ὥσπερ ⸀γὰρ" (sbl:Matt.24.37) where RP has another particle, at 24:40 "⸀εἷς παραλαμβάνεται" (sbl:Matt.24.40) without the article, and at 24:42 "ποίᾳ ⸀ἡμέρᾳ" (sbl:Matt.24.42) where RP names the hour (EXTRACTED). G1492 carries the knowing of 24:36 and 24:42 and stands nearby at 24:43, 25:12, 25:13 and 26:2 (MEASURED: lexical_layer.py), and RP Matthew has 24 places, and the SBLGNT words are contested, so no SBLGNT figure is used (MEASURED: lexical_layer.py). G1127 for watching has 6 RP places in Matthew, 24:42, 24:43, 25:13, 26:38, 26:40 and 26:41 (MEASURED: lexical_layer.py); the lexicon of Abbott-Smith reads it as metaphorical at Mt 24:42 and 25:13 (REPORTED: lexical_layer.py). G3952 closes the Noah comparison at 24:37 and 24:39 (MEASURED: lexical_layer.py). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-163  Matt 24:43-24:44
- parent_collection: P55 (The unknown day; watchfulness; the faithful servant)
- unit_type: discourse_unit
- confidence: medium_low
- literature_type_guess: comparison with application: the householder and the thief
- strong_or_hebrew_tags_used: G1097, G1127, G1492, G1401
- wj_or_red_letter_considered: True
- frontier_flag_considered: False

**Why these edges** (boundary_rationale)
Onset at 24:42/24:43. The frame of knowing closes with "Γρηγορεῖτε οὖν, ὅτι οὐκ οἴδατε" (rp:Matt.24.42), and 24:43 opens "Ἐκεῖνο δὲ γινώσκετε" (rp:Matt.24.43): a call to know that brings in a householder, a watch of the night and a thief, figures new to the speech (EXTRACTED). Close at 24:44/24:45. The comparison is applied by "Διὰ τοῦτο καὶ ὑμεῖς γίνεσθε ἕτοιμοι" (rp:Matt.24.44) and grounded in an hour of the Son of Man that the hearers do not expect, and 24:45 turns to a question that brings in a servant and his lord, "Τίς ἄρα ἐστὶν ὁ πιστὸς δοῦλος καὶ φρόνιμος" (rp:Matt.24.45) (EXTRACTED). Two verses hold one comparison: the condition and its consequence in 24:43 and the inference drawn in 24:44 (INFERRED). The verb of watching in 24:43, "ἐγρηγόρησεν ἄν" (rp:Matt.24.43), is the one 24:42 commands, so the onset seam is close and confidence stays medium-low (INFERRED). WEB starts no paragraph at 24:43 or 24:44 and one at 24:45 (EXTRACTED); no RP pilcrow stands at the householder, the application or the servant question, 24:43, 24:44 and 24:45 (MEASURED: w10_measure.py); these marks inform the two seams (EXTRACTED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.24.42 (far side of the onset: the command that closes the frame, "Γρηγορεῖτε οὖν, ὅτι οὐκ οἴδατε") (EXTRACTED)
- rp:Matt.24.43 (onset signal: call to know and the householder, "Ἐκεῖνο δὲ γινώσκετε") (EXTRACTED)
- rp:Matt.24.44 (close: application to the hearers, "Διὰ τοῦτο καὶ ὑμεῖς γίνεσθε ἕτοιμοι") (EXTRACTED)
- rp:Matt.24.45 (far side of the close: question introducing the servant, "Τίς ἄρα ἐστὶν ὁ πιστὸς δοῦλος καὶ φρόνιμος", WEB puts the servant question on a new paragraph, and RP gives it no pilcrow) (EXTRACTED)
- rp:Matt.24.50 (rival support: the lord comes on a day and at an hour not known) (INFERRED)
- web:Matt.24.43-Matt.24.44 (unit extent, sign verse 24:44, difference verses 24:43 and 24:44) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
Merge across 24:44/24:45 into one row 24:43-51 (INFERRED). For it: the question of 24:45 draws an inference with "Τίς ἄρα" (rp:Matt.24.45) from the call to be ready, and the thief and the servant both teach readiness for an arrival at a time not known, which 24:50 restates with a day not expected and an hour not known (INFERRED). Against it: 24:45 introduces a new character and tells his story to its own end, closed by the weeping refrain at 24:51, while 24:43-44 is complete as a comparison and its application (INFERRED). A nine-verse row would also pass the working size (INFERRED), and if the two comparisons were read as one argument, the merge would be preferred (INFERRED).

**Signals** (observed_substrate_signals)
- call to know at 24:43 introducing the householder and the thief (EXTRACTED)
- watch verb shared by 24:42 and 24:43 across the onset seam (MEASURED: lexical_layer.py)
- no RP pilcrow at 24:43, 24:44 or 24:45; WEB paragraph at 24:45 where the servant question begins (MEASURED: w10_measure.py)
- unexpected hour signed by SBLGNT at 24:44 (EXTRACTED)

**Notes** (device_notes)
Voice: Jesus speaks both verses (INFERRED). SBLGNT signs 24:44 and differs from RP at 24:43 and 24:44: at 24:43 it reads "διορυχθῆναι" (sbl:Matt.24.43) for the breaking in where RP prints another form of that infinitive, and at 24:44 it orders the clause "ᾗ ⸂οὐ δοκεῖτε ὥρᾳ⸃" (sbl:Matt.24.44) (EXTRACTED). G1127 stands at 24:42 and 24:43 in adjacent verses, and G1097 for knowing has 20 RP places in Matthew, among them 24:32, 24:33, 24:39, 24:43 and 24:50 (MEASURED: lexical_layer.py). The two-verse extent is answered here: one comparison with its application, not a fragment (INFERRED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-165  Matt 25:1-25:5
- parent_collection: P56 (The ten virgins)
- unit_type: parable
- confidence: medium
- literature_type_guess: parable of the kingdom: the ten virgins, setting and delay
- strong_or_hebrew_tags_used: G3666, G3566, G5119, G2805
- wj_or_red_letter_considered: True
- frontier_flag_considered: False

**Why these edges** (boundary_rationale)
Onset at 24:51/25:1. The servant story ends with the refrain "ἐκεῖ ἔσται ὁ κλαυθμὸς καὶ ὁ βρυγμὸς τῶν ὀδόντων" (rp:Matt.24.51), a closing line, and 25:1 opens with the comparison formula "Τότε ὁμοιωθήσεται ἡ βασιλεία τῶν οὐρανῶν δέκα παρθένοις" (rp:Matt.25.1), the PARABLE_INTRO family, which names a fresh cast and a wedding night (EXTRACTED). The verb of likening is G3666, with 8 RP places in Matthew, the one before this at 22:2 (MEASURED: lexical_layer.py). The parent list places a seam at 24:51/25:1 as well (EXTRACTED). Close at 25:5/25:6. The setting runs through the ten, the five and five, the lamps without oil, and a delay told in a participle clause, "Χρονίζοντος δὲ τοῦ νυμφίου, ἐνύσταξαν πᾶσαι καὶ ἐκάθευδον" (rp:Matt.25.5), which ends with the ten asleep (EXTRACTED). 25:6 then breaks the night with "Μέσης δὲ νυκτὸς κραυγὴ γέγονεν" (rp:Matt.25.6), a time phrase and an event that set the plot moving (EXTRACTED). The row holds the parable's situation and its pause, and the cry at midnight starts the action that ends at the shut door (INFERRED). WEB starts a paragraph at 25:1, its one break in 25:1-6 (EXTRACTED), and RP prints no pilcrow over 25:1-6, virgins to midnight cry (MEASURED: w10_measure.py); these marks inform the onset and leave the close to the text (EXTRACTED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.24.51 (far side of the onset: the refrain that ends the servant story, "ἐκεῖ ἔσται ὁ κλαυθμὸς καὶ ὁ βρυγμὸς τῶν ὀδόντων") (EXTRACTED)
- rp:Matt.25.1 (onset signal: the comparison formula, "Τότε ὁμοιωθήσεται ἡ βασιλεία τῶν οὐρανῶν δέκα παρθένοις", WEB opens a paragraph with the virgins and no RP pilcrow stands there) (EXTRACTED)
- rp:Matt.25.5 (close: the delay and the sleep, "Χρονίζοντος δὲ τοῦ νυμφίου") (EXTRACTED)
- rp:Matt.25.6 (far side of the close: the midnight cry, "Μέσης δὲ νυκτὸς κραυγὴ γέγονεν", neither witness marks a paragraph at 25:6) (EXTRACTED)
- rp:Matt.25.13 (rival close: the closing command of the parable) (INFERRED)
- sbl:Matt.25.2 (SBLGNT orders the two groups the other way, "⸂μωραὶ καὶ πέντε φρόνιμοι⸃") (EXTRACTED)
- web:Matt.25.1-Matt.25.5 (the row's verses, SBLGNT signs 25:1, 25:2, 25:3, 25:4, which are also the difference verses) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
Keep the parable whole as one row 25:1-13 (INFERRED). For it: one cast, one night and one bridegroom run from 25:1 to 25:13, and the closing command of 25:13 draws the lesson of the whole story, so the parable is one unit of meaning (INFERRED). Against it: the story turns at 25:6, where the sleep of 25:5 is broken by "Μέσης δὲ νυκτὸς κραυγὴ γέγονεν" (rp:Matt.25.6) and the foolish five discover their lack, and a thirteen-verse row would pass the working size of two to eight verses (INFERRED). If the parable were treated as one indivisible story, the whole would be preferred, and that is why confidence is medium (INFERRED).

**Signals** (observed_substrate_signals)
- PARABLE_INTRO family at 25:1, the kingdom likened to ten virgins (EXTRACTED)
- WEEPING_GNASHING refrain at 24:51 before the onset (EXTRACTED)
- participle clause of delay at 25:5 before the midnight cry (EXTRACTED)
- WEB paragraph 25:1 at the ten virgins; no RP pilcrow at 25:1-6 (MEASURED: w10_measure.py)
- lamps, groups and vessels under SBLGNT signs at 25:1, 25:2, 25:3, 25:4 (EXTRACTED)

**Notes** (device_notes)
Voice: Jesus tells the parable, and quoted speech begins at 25:6 (INFERRED). SBLGNT's wording departs from RP's at the 4 sign verses: at 25:1 it reads "⸀ἑαυτῶν" (sbl:Matt.25.1) and "⸀ὑπάντησιν" (sbl:Matt.25.1), at 25:2 it names the foolish before the wise, "⸂μωραὶ καὶ πέντε φρόνιμοι⸃" (sbl:Matt.25.2), at 25:3 it opens "⸂αἱ γὰρ⸃ μωραὶ" (sbl:Matt.25.3) where RP has a relative pronoun, and at 25:4 it reads "⸀ἀγγείοις" (sbl:Matt.25.4) and "⸀ἑαυτῶν" (sbl:Matt.25.4) (EXTRACTED). The order of the groups at 25:2 does not touch the seams (INFERRED). G3566 for the bridegroom has 6 RP places in Matthew, 9:15 twice and 25:1, 25:5, 25:6 and 25:10 (MEASURED: lexical_layer.py). The delay of 25:5 picks up the thought the wicked servant voices at 24:48, a link across the parent seam that does not move it (INFERRED). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-166  Matt 25:6-25:13
- parent_collection: P56 (The ten virgins)
- unit_type: parable
- confidence: medium
- literature_type_guess: parable of the kingdom: the midnight cry, the shut door and the closing command
- strong_or_hebrew_tags_used: G3319, G3571, G3566, G0281, G1492, G1127, G5618
- wj_or_red_letter_considered: True
- frontier_flag_considered: False

**Why these edges** (boundary_rationale)
Onset at 25:5/25:6. The setting ends "Χρονίζοντος δὲ τοῦ νυμφίου, ἐνύσταξαν πᾶσαι καὶ ἐκάθευδον" (rp:Matt.25.5), and 25:6 opens "Μέσης δὲ νυκτὸς κραυγὴ γέγονεν" (rp:Matt.25.6): a time phrase, an event and a quoted cry wake the sleepers, and from here the story moves by speech and action (EXTRACTED). The nouns of that phrase, G3319 and G3571, occur 8 and 10 times in RP Matthew (MEASURED: lexical_layer.py). The row runs through the rising and trimming, the request for oil and its refusal, the bridegroom's arrival with "καὶ ἐκλείσθη ἡ θύρα" (rp:Matt.25.10), the plea at the door and the answer "Ἀμὴν λέγω ὑμῖν, οὐκ οἶδα ὑμᾶς" (rp:Matt.25.12) (EXTRACTED). Close at 25:13/25:14. The parable ends with an inference and a command, "Γρηγορεῖτε οὖν, ὅτι οὐκ οἴδατε" (rp:Matt.25.13), the opening words of 24:42 as well, and 25:14 begins another comparison, "Ὥσπερ γὰρ ἄνθρωπος ἀποδημῶν ἐκάλεσεν τοὺς ἰδίους δούλους" (rp:Matt.25.14), with a man going abroad and his servants (EXTRACTED). The two verses holding that command, 24:42 and 25:13, are the 2 RP verses that carry it (MEASURED: w10_measure.py). The conjunction of 25:14 reaches back across the seam to the call to watch, while the story it introduces is new (INFERRED). The parent list cuts at 25:13/25:14, where RP has a pilcrow and WEB a paragraph (EXTRACTED). Inside 25:6-13 neither witness has one, and the cry verse 25:6 also lacks an RP pilcrow (MEASURED: w10_measure.py).

**Evidence** (boundary_evidence_refs)
- rp:Matt.25.5 (far side of the onset: the ten asleep, "ἐνύσταξαν πᾶσαι καὶ ἐκάθευδον") (EXTRACTED)
- rp:Matt.25.6 (onset signal: the midnight cry, "Μέσης δὲ νυκτὸς κραυγὴ γέγονεν", no WEB paragraph and no RP pilcrow at 25:6) (EXTRACTED)
- rp:Matt.25.13 (close: the command to watch, "Γρηγορεῖτε οὖν, ὅτι οὐκ οἴδατε") (EXTRACTED)
- sbl:Matt.25.13 (SBLGNT ends the verse "τὴν ἡμέραν οὐδὲ τὴν ⸀ὥραν" and lacks the clause on the Son of Man) (EXTRACTED)
- rp:Matt.25.14 (far side of the close: a new comparison, "Ὥσπερ γὰρ ἄνθρωπος ἀποδημῶν ἐκάλεσεν τοὺς ἰδίους δούλους", RP pilcrow at the man going abroad, with a WEB paragraph beside it) (EXTRACTED)
- rp:Matt.25.10 (rival onset weighed and declined: the participle clause "Ἀπερχομένων δὲ αὐτῶν ἀγοράσαι") (INFERRED)
- rp:Matt.24.42 (the same command-sentence opening) (MEASURED: w10_measure.py)
- web:Matt.25.6-Matt.25.13 (span from the cry to the command, signs at 25:6, 25:7, 25:9, 25:13, a WEB note at 25:7) (EXTRACTED)

**Rival set aside** (strongest_rejected_alternative)
Cut at 25:9/25:10, so that 25:10-13 stands as the arrival and the shut door (INFERRED). For it: 25:10 opens with a participle clause of its own subject, "Ἀπερχομένων δὲ αὐτῶν ἀγοράσαι" (rp:Matt.25.10), the bridegroom arrives, and the door is shut, so the outcome could form its own row (EXTRACTED). Against it: the foolish five leave in 25:10 because of the refusal in 25:9, and their return in 25:11 needs the exchange about oil, so the dialogue and its outcome are one sequence (INFERRED), and a four-verse row would also cut the plea of 25:11 off from the cry of 25:6 that set things going (INFERRED). If the arrival were read as a new scene rather than as the result of the refusal, the cut would be preferable (INFERRED).

**Signals** (observed_substrate_signals)
- midnight time phrase at 25:6 that turns the plot (EXTRACTED)
- AMEN_SAYING family at 25:12, the bridegroom's refusal (EXTRACTED)
- closing command at 25:13 that 24:42 also opens with (MEASURED: w10_measure.py)
- RP pilcrow 25:14 at the talents; no WEB paragraph at 25:6-13 (MEASURED: w10_measure.py)
- cry, lamps, oil and hour carry SBLGNT signs at 25:6, 25:7, 25:9, 25:13 (EXTRACTED)

**Notes** (device_notes)
Voice: Jesus narrates, and the cry of 25:6, the dialogue of 25:8-9 and the plea and answer of 25:11-12 are quoted speech inside the parable (INFERRED). In the cry and the dialogue SBLGNT has other words than RP at 25:6, 25:7, 25:8, 25:9 and 25:13: at 25:6 it reads "Ἰδοὺ ὁ ⸀νυμφίος" (sbl:Matt.25.6) without RP's verb of coming, at 25:7 "⸀ἑαυτῶν" (sbl:Matt.25.7), at 25:9 "Μήποτε ⸂οὐ μὴ⸃ ἀρκέσῃ" (sbl:Matt.25.9), and at 25:13 it closes with "οὐδὲ τὴν ⸀ὥραν" (sbl:Matt.25.13), lacking the clause RP and WEB give on the coming of the Son of Man (EXTRACTED). At 25:8 the two texts differ in the form of the verb of speaking and SBLGNT prints no sign (EXTRACTED). The WEB footnote at 25:7 follows the word lamps (EXTRACTED). G1492 carries the refusal at 25:12 and the not knowing at 25:13 (MEASURED: lexical_layer.py), and its RP figure of 24 alone is used, since SBLGNT words are contested (MEASURED: lexical_layer.py). G1127 at 25:13 is the third of its 6 RP places in Matthew, after 24:42 and 24:43 (MEASURED: lexical_layer.py). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-172  Matt 25:41-25:45
- parent_collection: P58 (The judgment of the nations; discourse closure and passion hinge)
- unit_type: discourse_unit
- confidence: medium
- literature_type_guess: judgment speech and dialogue: the king and those on the left
- strong_or_hebrew_tags_used: G2046, G2176, G0166, G0281, G0611
- wj_or_red_letter_considered: True
- frontier_flag_considered: False

**Why these edges** (boundary_rationale)
Onset at 25:40/25:41. The answer to the righteous ends "ἐμοὶ ἐποιήσατε" (rp:Matt.25.40), and 25:41 begins "Τότε ἐρεῖ καὶ τοῖς ἐξ εὐωνύμων" (rp:Matt.25.41), the speech to the other group, sending them to "τὸ πῦρ τὸ αἰώνιον" (rp:Matt.25.41) (EXTRACTED). The article of 25:41 is neuter in the RP tags and masculine in the SBLGNT tags (REPORTED: lexical_layer.py); both are kept and the seam does not lean on it (INFERRED). The speech mirrors the right-hand one in negative form: the needs of 25:42-43 unmet, the question of 25:44 run together as one list, and the amen answer ending "οὐδὲ ἐμοὶ ἐποιήσατε" (rp:Matt.25.45) (EXTRACTED). Close at 25:45/25:46. 25:46 gives the outcome for both groups, "Καὶ ἀπελεύσονται οὗτοι εἰς κόλασιν αἰώνιον" (rp:Matt.25.46) and "οἱ δὲ δίκαιοι εἰς ζωὴν αἰώνιον" (rp:Matt.25.46), so it answers the whole scene and not just the left-hand speech (INFERRED). WEB opens paragraphs at 25:44 and 25:45 but not at 25:41 or 25:46 (EXTRACTED), and RP prints no pilcrow over 25:41-46 (MEASURED: w10_measure.py); these marks inform the turns of the dialogue (EXTRACTED). Readings of 25:46 are divided among traditions, and no reading of that verse is weighed for this seam (UNAVAILABLE).

**Evidence** (boundary_evidence_refs)
- rp:Matt.25.40 (far side of the onset: the amen answer to the righteous, "ἐμοὶ ἐποιήσατε") (EXTRACTED)
- rp:Matt.25.41 (onset signal: the speech to the left, "Τότε ἐρεῖ καὶ τοῖς ἐξ εὐωνύμων", no RP pilcrow and no WEB paragraph at 25:41) (EXTRACTED)
- rp:Matt.25.45 (close: the amen answer to the left, "οὐδὲ ἐμοὶ ἐποιήσατε", WEB paragraph at 25:45) (EXTRACTED)
- rp:Matt.25.46 (far side of the close and rival anchor: the twofold outcome, "Καὶ ἀπελεύσονται οὗτοι εἰς κόλασιν αἰώνιον") (EXTRACTED)
- web:Matt.25.41-Matt.25.45 (speech to the left, SBLGNT signs at 25:41 and 25:42, 0 of 5 verses differing) (MEASURED: w10_measure.py)

**Rival set aside** (strongest_rejected_alternative)
Extend the row across 25:45/25:46 to 26:2, so that 25:41-26:2 holds the speech, the outcome and the closing formula (INFERRED). For it: the pronoun of 25:46, "Καὶ ἀπελεύσονται οὗτοι" (rp:Matt.25.46), points to those addressed in 25:41-45, and G0166 links the eternal fire of 25:41 to the outcome in 25:46 (MEASURED: lexical_layer.py). Against it: 25:46 also names the righteous of 25:37, "οἱ δὲ δίκαιοι" (rp:Matt.25.46), so the outcome closes the scene as a whole, and the extended row would join the left-hand speech to a summary of both sides (INFERRED). If 25:46 were read as the end of the left-hand speech alone, the extension would be preferred (INFERRED).

**Signals** (observed_substrate_signals)
- speech formula at 25:41 with an added conjunction, addressing the left (EXTRACTED)
- negated needs at 25:42-43 mirroring 25:35-36 (EXTRACTED)
- AMEN_SAYING family at 25:45, deeds left undone (EXTRACTED)
- WEB paragraphs at 25:44 and 25:45; no RP pilcrow at 25:41-46 (MEASURED: w10_measure.py)
- the cursed and the thirsty, SBLGNT sign verses 25:41 and 25:42 (EXTRACTED)

**Notes** (device_notes)
Voice: Jesus narrates; the king speaks at 25:41-43 and 25:45, those on the left at 25:44 (INFERRED). SBLGNT signs 25:41, "⸀οἱ κατηραμένοι" (sbl:Matt.25.41), and 25:42, "⸀ἐδίψησα" (sbl:Matt.25.42), while its words there match RP once accents and punctuation are set aside (MEASURED: w10_measure.py). G2176 at 25:41 is the fourth of its 5 RP places in Matthew (MEASURED: lexical_layer.py). G0166 stands at 25:41 and twice at 25:46 among 6 RP places in Matthew, with 18:8, 19:16 and 19:29 the earlier ones (MEASURED: lexical_layer.py). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.

## M8-Matt-173  Matt 25:46-26:2
- parent_collection: P58 (The judgment of the nations; discourse closure and passion hinge)
- unit_type: discourse_closure
- confidence: medium_low
- literature_type_guess: closing verdict, discourse-ending formula and passion prediction
- strong_or_hebrew_tags_used: G2851, G0166, G5055, G3957, G3860, G1492
- wj_or_red_letter_considered: True
- frontier_flag_considered: True

**Why these edges** (boundary_rationale)
Onset at 25:45/25:46. The left-hand speech ends "οὐδὲ ἐμοὶ ἐποιήσατε" (rp:Matt.25.45), and 25:46 states the outcome for both groups at once, "Καὶ ἀπελεύσονται οὗτοι εἰς κόλασιν αἰώνιον" (rp:Matt.25.46) and "οἱ δὲ δίκαιοι εἰς ζωὴν αἰώνιον" (rp:Matt.25.46), a closing sentence for the judgment scene (EXTRACTED). Then 26:1 brings the narrator back with the formula "Καὶ ἐγένετο ὅτε ἐτέλεσεν ὁ Ἰησοῦς πάντας τοὺς λόγους τούτους" (rp:Matt.26.1), the DISCOURSE_ENDING family at 26:1 (EXTRACTED). The same formula with the same verb stands at 11:1, 13:53 and 19:1, and 7:28 has it with a compound verb (MEASURED: w10_verify.py). At 26:1 the object adds "πάντας" (rp:Matt.26.1) to the noun phrase that 7:28 and 19:1 print without it (MEASURED: w10_verify.py), a fuller close for a long speech (INFERRED). Jesus speaks again at 26:2 with "Οἴδατε ὅτι μετὰ δύο ἡμέρας τὸ Πάσχα γίνεται" (rp:Matt.26.2) and "ὁ υἱὸς τοῦ ἀνθρώπου παραδίδοται εἰς τὸ σταυρωθῆναι" (rp:Matt.26.2), tying the time of the feast to his handing over (EXTRACTED). Close at 26:2/26:3. The next verse moves to the chief priests gathering in the high priest's court, "Τότε συνήχθησαν οἱ ἀρχιερεῖς" (rp:Matt.26.3), new actors in a new place (EXTRACTED); SBLGNT reads "Τότε συνήχθησαν οἱ ⸀ἀρχιερεῖς καὶ οἱ πρεσβύτεροι" (sbl:Matt.26.3) at 26:3, without the scribes (EXTRACTED). This is the parent seam 26:2/26:3 (EXTRACTED). The row is a hinge: the verdict ends the scene, the formula ends the speech, and the prediction looks ahead to the passion (INFERRED). WEB begins a paragraph at 26:1 and at 26:3, but not at 25:46 (EXTRACTED), and RP gives the verdict, the formula, the prediction and the council at 25:46, 26:1, 26:2 and 26:3 no pilcrow (MEASURED: w10_measure.py); the WEB paragraph at 26:1 informs the joint without deciding it (EXTRACTED). Confidence stays medium-low because the row joins three voices and the readings of 25:46 are divided (INFERRED).

**Evidence** (boundary_evidence_refs)
- rp:Matt.25.45 (far side of the onset: the answer to the left, "οὐδὲ ἐμοὶ ἐποιήσατε") (EXTRACTED)
- rp:Matt.25.46 (onset signal: the twofold outcome, "Καὶ ἀπελεύσονται οὗτοι εἰς κόλασιν αἰώνιον", no RP pilcrow and no WEB paragraph at 25:46) (EXTRACTED)
- rp:Matt.26.1 (the closing formula, "Καὶ ἐγένετο ὅτε ἐτέλεσεν ὁ Ἰησοῦς πάντας τοὺς λόγους τούτους", WEB paragraph at 26:1, no RP pilcrow) (EXTRACTED)
- rp:Matt.26.2 (close: the Passover and the handing over, "ὁ υἱὸς τοῦ ἀνθρώπου παραδίδοται εἰς τὸ σταυρωθῆναι") (EXTRACTED)
- rp:Matt.26.3 (far side of the close: the council gathers, "Τότε συνήχθησαν οἱ ἀρχιερεῖς", WEB paragraph, RP without a pilcrow) (EXTRACTED)
- sbl:Matt.26.3 (SBLGNT reads "Τότε συνήχθησαν οἱ ⸀ἀρχιερεῖς καὶ οἱ πρεσβύτεροι") (EXTRACTED)
- rp:Matt.26.5 (rival anchor: not during the feast, "Μὴ ἐν τῇ ἑορτῇ") (INFERRED)
- web:Matt.25.46-Matt.26.2 (unit extent, no SBLGNT sign and no difference verse inside) (MEASURED: w10_measure.py)

**Rival set aside** (strongest_rejected_alternative)
Join 26:1-2 to the plot that follows, so that the passion section runs from 26:1 and the judgment scene ends at 25:46 (INFERRED). For it: 26:2 names the Passover two days off and the handing over, and 26:5 answers with the council's caution "Μὴ ἐν τῇ ἑορτῇ" (rp:Matt.26.5), so prediction and plot share the feast and the time (EXTRACTED). Against it: the formula of 26:1 looks back on the words just spoken and ends the speech rather than opening the plot, and the narrator's report at 26:1 leads into Jesus' own words to the disciples, not into the council (INFERRED). If the formula were read as the heading of the passion narrative, the rival would be preferred, and that is a reason for medium-low confidence (INFERRED).

**Signals** (observed_substrate_signals)
- closing sentence at 25:46 naming both groups (EXTRACTED)
- DISCOURSE_ENDING family at 26:1 after the long speech (EXTRACTED)
- passion prediction at 26:2 with the feast and the handing over (EXTRACTED)
- WEB paragraphs at 26:1 and 26:3; no RP pilcrow at 25:46-26:3 (MEASURED: w10_measure.py)
- no SBLGNT sign in 25:46, 26:1 or 26:2 (MEASURED: w10_measure.py)

**Notes** (device_notes)
Voice extents: 25:46 Jesus, 26:1 narrator, 26:2 Jesus to the disciples (INFERRED). 25:46 is a locus of divided readings (INFERRED). Traditions holding everlasting punishment, traditions holding conditional immortality or final destruction, and traditions holding a restorative end read the noun of punishment and the adjective of the age in their own ways (ASSUMED); the readings are divided, no reading is adjudicated here, and the reception sources are not staged (UNAVAILABLE). RP and SBLGNT do not differ at 25:46, 26:1 or 26:2 (MEASURED: w10_measure.py). G2851 has 1 RP place in Matthew, at 25:46, and Abbott-Smith glosses it correction, penalty, punishment, citing Mt 25:46 (REPORTED: lexical_layer.py). G5055 for finishing has 6 RP places in Matthew, 10:23, 11:1, 13:53, 17:24, 19:1 and 26:1, while SBLGNT counts differ, so the RP count is given (MEASURED: lexical_layer.py). G3957 for the Passover stands at 26:2, 26:17, 26:18 and 26:19 (MEASURED: lexical_layer.py), its Abbott-Smith gloss being the festival of the Passover at Mt 26:2 (REPORTED: lexical_layer.py). Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.
