# Micah writer (mic_writer_a1): row content, rows 1-8 (1:1-3:8). Executed by rows_data.py.
# ---------------------------------------------------------------- 1
row(a='1.1',b='1.1',unit_type='superscription',confidence='high',parent='PA',
 lit="book title: the word of Yahweh to Micah of Morasheth, dated by three kings of Judah, with its scope (Samaria and Jerusalem)",
 rationale=(
 "The verse is a title and nothing else. It names the word and its recipient, {h 1.1|0:1} and {h 1.1|2:6}, {w 1.1|Yahweh’s word that came to Micah of Morasheth}; it dates the word, {hw 1.1|6:12|in the days of Jotham, Ahaz, and Hezekiah, kings of Judah}; and it states the scope, {hw 1.1|12:15|which he saw concerning Samaria and Jerusalem} (EXTRACTED). "
 "The verse has no main clause: the head noun carries two relative clauses, and the relative particle stands twice in 1:1 (lemma 834, MEASURED from the OSHB lemma attribute). It speaks of Micah in the third person, and no first-person or second-person form stands in it (MEASURED from the OSHB morphology tags). The title fills the whole verse, and WEB ends it with a full stop (EXTRACTED). "
 "The next verse begins a different kind of speech, a summons in the imperative plural: {hw 1.2|0:3|Hear, you peoples, all of you!} (EXTRACTED; the first word is tagged imperative masculine plural, EXTRACTED). WEB sets 1:1 as a prose paragraph and begins poetry lines at 1:2 (EXTRACTED from the layout column; reported, not used as licence). "
 "The name Micah stands in 1:1 only, and the three kings are named in 1:1 only (MEASURED, writer_tools/check_claims.py). The title therefore heads the book and not the first oracle alone (INFERRED)."),
 evidence=[('o','1.1',"title: head noun with two relative clauses; third person; no main clause"),
           ('w','1.1',"one sentence, ending in a full stop; set as a prose paragraph"),
           ('o','1.2',"imperative plural summons: next onset"),
           ('w','1.2',"first poetry line of the book")],
 alt=("Keep 1:1 with 1:2-7 as the heading of the first oracle. In favour: Samaria and Jerusalem are named together in 1:1 and again in 1:5, and in no other verse of the book (MEASURED), so the scope clause of the title, {h 1.1|13:15}, points first of all at the oracle that follows (INFERRED). "
      "Rejected: the date by three reigns covers more than one oracle, the verse is third-person prose about the prophet while 1:2 is direct address in verse, and the title is syntactically complete in itself (EXTRACTED for the forms, INFERRED for the weight). A title that fills its verse was set apart in Joel and Amos in this lane, and Obadiah differed only because its title shared a verse with the poem (REPORTED from the Obadiah row of this lane). "
      "No serious rival remains: the only question is whether a one-verse title is a unit, and the lane's practice answers it."),
 signals=["title formula 'the word of Yahweh that came to N' at 1:1","date by three kings of Judah","scope clause 'concerning Samaria and Jerusalem'","no first- or second-person form in 1:1","imperative plural summons at 1:2","WEB prose paragraph at 1:1, poetry from 1:2"],
 device=("Title of the 'word of Yahweh that came to N' type with a second relative clause of seeing; the verb of that clause (lemma 2372) stands again only at 4:11 (MEASURED). The place names Samaria and Jerusalem of the scope clause return as the two answers of 1:5 (EXTRACTED). "
  "@@STATS@@"),
 tags=[('1.1','0:1',"head of the title"),('1.1','2:6',"first relative clause: recipient"),('1.1','6:12',"date"),('1.1','12:15',"second relative clause: scope"),('1.2','0:3',"summons: next onset")])
# ---------------------------------------------------------------- 2
row(a='1.2',b='1.7',unit_type='judgment_oracle',confidence='medium',parent='PA',
 lit="summons to the peoples, Yahweh's descent from his place, and the judgment it brings: the reason (Jacob's transgression, Samaria and Jerusalem) and the sentence on Samaria",
 rationale=(
 "The unit opens with a summons to the peoples and the earth, {hw 1.2|0:3|Hear, you peoples, all of you!}, and names Yahweh as witness, {hw 1.2|6:11|Let the Lord Yahweh be witness against you} (EXTRACTED). The reason for the summons follows at once with a particle of grounding: {hw 1.3|0:4|For behold, Yahweh comes out of his place}, and the mountains dissolve, {hw 1.4|0:3|The mountains melt under him} (EXTRACTED). "
 "1:5 does not begin a new saying. Its first clause points back with a demonstrative, {hw 1.5|0:3|All this is for the disobedience of Jacob}: the words 'all this' have no referent except the descent of 1:3-4 (INFERRED from the EXTRACTED wording). WEB sets a stanza break before 1:5 and opens a quotation there; the break is reported and not followed (EXTRACTED for the layout). "
 "The sentence follows in the first person: {hw 1.6|0:2|Therefore I will make Samaria}, {hw 1.6|6:9|and I will pour down its stones into the valley}. WEB's 'Therefore' at 1:6 renders a simple conjunction; the Hebrew particle for 'therefore' stands in six verses of the book, of which 1:14 is the first, and 1:6 is not among them (MEASURED, writer_tools/check_claims.py). The verb of pouring down joins the theophany to the sentence: its lemma (5064) stands at 1:4 and 1:6 and nowhere else in the book (MEASURED). "
 "The unit closes on a motive clause about the idols, {hw 1.7|8:15|for of the hire of a prostitute has she gathered them, and to the hire of a prostitute shall they return.}, and WEB closes there the quotation it opened at 1:5 (EXTRACTED). The name Samaria stands at 1:1, 1:5 and 1:6 only (MEASURED): the sentence on Samaria is confined to this unit. "
 "The next verse changes the speaker's stance from destroying to mourning: {hw 1.8|0:3|For this I will lament and wail.} (EXTRACTED). The first-person verbs of 1:6-7 are acts of destruction and those of 1:8 are acts of lament; that the first are Yahweh's and the second the prophet's is the writer's reading (INFERRED), since the grammatical person is the same (first-person singular forms: three in 1:6, one in 1:7, four in 1:8, MEASURED from the OSHB tags)."),
 evidence=[('o','1.2',"summons to the peoples; Yahweh as witness"),
           ('o','1.3',"grounding particle with 'behold': the descent"),
           ('o','1.5',"'all this' points back to 1:3-4"),
           ('w','1.5',"WEB stanza break and opening quotation mark, reported"),
           ('o','1.6',"first-person sentence on Samaria; verb of pouring as in 1:4"),
           ('o','1.7',"closing motive clause"),
           ('w','1.7',"WEB closes the quotation opened at 1:5"),
           ('o','1.8',"first-person lament: next onset")],
 alt=("End the unit at 1:9 and begin the lament over the towns at 1:10. In favour: {h 1.8|0:1} looks back at the judgment just pronounced, and the suffix of {hw 1.9|2:3|her wounds} continues the feminine singular suffixes that refer to Samaria in 1:6-7 (third-person feminine singular suffixes: two in 1:6, three in 1:7, one in 1:9, MEASURED from the OSHB tags), so that 1:8-9 can be read as the prophet's response that closes the Samaria oracle (INFERRED). "
      "Rejected: the announcement of mourning in 1:8 is carried out in 1:10-16 and not before it. The mourning root of 1:8 returns at 1:11 (lemma 5594 at 1:8 and 1:11 only, MEASURED); the nakedness of 1:8 returns at 1:11 (WEB 'naked' and 'nakedness' at 1:8 and 1:11 only, MEASURED); and the gate of Jerusalem of 1:9 returns at 1:12 (EXTRACTED). 1:9 also moves the blow from Samaria to Judah, which is the subject of the town list. "
      "The rival is real, because 1:8-9 is a hinge that looks both ways; confidence is medium for that reason. The opening of the unit at 1:2 is not in doubt."),
 signals=["imperative plural summons at 1:2","'for behold' at 1:3","demonstrative 'all this' at 1:5","first-person sentence 1:6-7","lemma of 'pour down' at 1:4 and 1:6 only","name Samaria at 1:1, 1:5, 1:6 only","WEB quotation opened in 1:5, closed in 1:7","first-person lament at 1:8"],
 device=("Theophany and judgment speech in one movement: summons, descent, cosmic effect, reason, sentence (INFERRED). The reason is given as two question-and-answer pairs, {hw 1.5|6:10|What is the disobedience of Jacob? Isn’t it Samaria?} and its twin for Judah (EXTRACTED). The 'high places' on which Yahweh treads in 1:3 return as Judah's 'high places' in 1:5; the word stands again only at 3:12 (MEASURED on the Hebrew consonants). "
  "The imperative plural of 'hear' (lemma 8085) stands at 1:2, 3:1, 3:9, 6:1, 6:2 and 6:9 and nowhere else in the book (MEASURED from the OSHB tags); parents of this draft begin at two of them (3:1 and 6:1), and the first unit after the title begins at a third (1:2). "
  "One of the book's four ketiv/qere sites is in this unit, at 1:3 (location only; the written form is the one in the running text)."),
 tags=[('1.2','0:3',"summons"),('1.2','6:11',"Yahweh as witness"),('1.3','0:4',"the descent"),('1.5','0:3',"'all this': backward link"),('1.6','0:2',"sentence on Samaria"),('1.7','8:15',"closing motive clause"),('1.8','0:3',"lament: next onset")])
# ---------------------------------------------------------------- 3
row(a='1.8',b='1.16',unit_type='lament_qinah',confidence='medium',parent='PA',
 lit="prophetic lament over the towns of Judah: announcement of mourning, the blow reaching Jerusalem's gate, a chain of sayings on place names, and a closing call to the mother city to shave her head for her exiled children",
 rationale=(
 "The unit opens with the announcement of mourning, {hw 1.8|0:3|For this I will lament and wail.}, and gives its reason in 1:9: the blow has passed from Samaria to Judah, {hw 1.9|3:5|for it has come even to Judah}, {hw 1.9|5:9|It reaches to the gate of my people, even to Jerusalem.} (EXTRACTED). "
 "1:10-15 is a chain of short sayings on towns, beginning {hw 1.10|0:2|Don’t tell it in Gath.}. WEB names eleven towns in 1:10-15 besides Jerusalem and Zion (Gath, Beth Ophrah, Shaphir, Zaanan, Beth Ezel, Maroth, Lachish, Moresheth Gath, Achzib, Mareshah, Adullam; MEASURED, writer_tools/check_claims.py). The feminine participle for 'inhabitant' stands five times in 1:11-15 (twice in 1:11, once each in 1:12, 1:13 and 1:15) and in no other verse of the book (MEASURED on the Hebrew consonants). "
 "The chain is tied to the opening verses. The gate of Jerusalem of 1:9 returns in the middle of the list, {hw 1.12|4:10|because evil has come down from Yahweh to the gate of Jerusalem.} (EXTRACTED); the mourning root of 1:8 returns at 1:11 (lemma 5594 at 1:8 and 1:11 only, MEASURED). "
 "The unit closes with a call to mourn addressed to a feminine singular 'you', {hw 1.16|0:2|Shave your heads, and cut off your hair}, and on the reason for all the mourning, exile: {hw 1.16|7:10|for they have gone into captivity from you!} (EXTRACTED; three imperatives of 1:16 are tagged feminine singular, EXTRACTED). Mourning rites thus stand at both ends, the stripped and wailing prophet in 1:8 and the shaven mother in 1:16 (INFERRED frame). "
 "After 1:16 the received Hebrew layer has a setuma, and 2:1 begins with the book's only {h 2.1|0:1} (MEASURED: lemma 1945 stands at 2:1 only; the other woe interjection of the book, {h 7.1|0:1}, is a different word)."),
 evidence=[('o','1.8',"announcement of mourning in the first person"),
           ('o','1.9',"reason: the blow reaches Judah and the gate of Jerusalem"),
           ('o','1.10',"town chain begins at Gath"),
           ('o','1.12',"gate of Jerusalem again"),
           ('o','1.14',"'therefore' inside the chain, tied to Lachish in 1:13"),
           ('o','1.16',"feminine singular call to mourn; exile as the close; setuma follows"),
           ('o','2.1',"woe cry: next onset")],
 alt=("Divide at 1:9/1:10: a short lament of the prophet (1:8-9) and then the town list (1:10-16), which has its own opening in the words that David's lament over Saul also uses, {xh 2Sam.1.20|0:2}, {xw 2Sam.1.20|Don’t tell it in Gath.} (EXTRACTED from the raw WEB zip and the pinned OSHB 2Sam.xml; Micah has the same two Hebrew words in the other order, MEASURED on the consonants). In favour: 1:8-9 speaks in the first person about 'her' and 'my people', while 1:10-16 addresses the towns in the second person (EXTRACTED). "
      "Rejected: 1:8-9 alone announces a lament and does not perform one, and 1:10-16 alone lacks the reason that 1:9 states. The two shared words (mourning at 1:8 and 1:11, the gate of Jerusalem at 1:9 and 1:12) bind the announcement to the list (MEASURED and EXTRACTED as above; the weight is INFERRED). "
      "The other rival, 1:2-9 with the list beginning at 1:10, is argued in the row for 1:2-7. Confidence is medium because 1:8-9 is a hinge; the close at 1:16 is firm."),
 signals=["first-person mourning verbs at 1:8","'gate of ... Jerusalem' at 1:9 and 1:12","lemma of mourning at 1:8 and 1:11 only","participle 'inhabitant' five times in 1:11-15 and nowhere else","eleven town names in 1:10-15","'therefore' at 1:14 inside the unit","feminine singular imperatives at 1:16","exile clause closes 1:16","woe cry at 2:1"],
 device=("Dirge-like lament with wordplay on place names; WEB's own footnote at 1:10 explains Beth Ophrah as a 'House of Dust' beside the dust of the same verse (EXTRACTED from the working view). The plays are in the Hebrew sound and are named here, not rendered. "
  "The 'therefore' of 1:14 (the first of the six in the book, MEASURED) draws a consequence from the charge against Lachish in 1:13 and is not a seam (INFERRED). "
  "Two of the book's four ketiv/qere sites are in this unit, at 1:8 and 1:10. At 1:10 the written form in the running text, {h 1.10|7:8}, is tagged first-person singular and the qere {q 1.10} is tagged imperative feminine singular (EXTRACTED from the OSHB tags); WEB's {w 1.10|I have rolled myself in the dust.} follows the written form (INFERRED). Nothing in the boundary argument rests on either reading."),
 tags=[('1.8','0:3',"announcement of mourning"),('1.9','5:9',"the gate, Jerusalem"),('1.10','0:2',"first saying of the chain"),('1.12','4:10',"evil at the gate of Jerusalem"),('1.14','0:1',"'therefore' inside the chain"),('1.16','0:2',"closing call to mourn"),('1.16','7:10',"exile: close")])
# ---------------------------------------------------------------- 4
row(a='2.1',b='2.5',unit_type='woe_oracle',confidence='medium',parent='PA',
 lit="woe oracle on those who plan and seize fields and houses: accusation, sentence by messenger formula that answers plan with plan, a taunt-lament 'in that day', and a closing sentence on the land lot",
 rationale=(
 "The unit opens with the book's only {h 2.1|0:1} ('woe'), {hw 2.1|0:2|Woe to those who devise iniquity} (EXTRACTED; the interjection stands at 2:1 only, MEASURED). It follows the setuma after 1:16. The accusation runs through 2:2, {hw 2.2|0:3|They covet fields and seize them} (EXTRACTED). "
 "The sentence is joined to the accusation by 'therefore' and the messenger formula, {hw 2.3|0:4|Therefore Yahweh says:}, and it answers the crime in the crime's own words: the planners of 2:1 are met by Yahweh's plan, {hw 2.3|4:9|Behold, I am planning against these people a disaster} (EXTRACTED). The lemma of 'plan' (2803) stands at 2:1 and 2:3 and nowhere else in the book, and the lemma of 'evil' (7451) stands once in 2:1 and twice in 2:3 (MEASURED from the OSHB lemma attribute). "
 "The fields seized in 2:2 are the fields lost in the taunt of 2:4, {hw 2.4|17:20|assigns our fields to traitors} (EXTRACTED). A second 'therefore' draws the last consequence, exclusion from the allotment of land: {hw 2.5|0:8|Therefore you will have no one who divides the land by lot in Yahweh’s assembly.} (EXTRACTED). The punishment fits the crime from first to last, land for land (INFERRED). "
 "The received Hebrew layer has a petuha after 2:2, inside this unit, between the accusation and the sentence. It is weighed and not followed: a division there would cut the 'therefore' of 2:3 from its grounds (INFERRED). "
 "The unit ends at 2:5. The next verse is speech of a new kind, a quoted prohibition against the prophet: {h 2.6|2:4}, in WEB {w 2.6|Don’t prophesy about these things.} (EXTRACTED)."),
 evidence=[('o','2.1',"woe cry, the book's only lemma 1945; accusation begins"),
           ('o','2.2',"fields and houses seized; petuha follows, weighed"),
           ('o','2.3',"'therefore' and messenger formula; plan answers plan"),
           ('w','2.3',"WEB opens Yahweh's quotation"),
           ('o','2.4',"'in that day': the taunt; fields again"),
           ('w','2.4',"WEB closes the quotation"),
           ('o','2.5',"second 'therefore': no share in the land lot"),
           ('o','2.6',"quoted prohibition: next onset")],
 alt=("Follow the petuha and divide 2:1-2 from 2:3-5. In favour: the mark is a petuha, by convention the stronger of the two paragraph marks (REPORTED), and 2:3 has its own formula of divine speech (EXTRACTED). "
      "Rejected: 2:1-2 would be an accusation without a sentence and 2:3-5 a sentence whose 'therefore' has lost its ground; the shared lemmas of 2:1 and 2:3 show that the sentence was shaped on the accusation (MEASURED for the lemmas, INFERRED for the weight). "
      "A second rival joins 2:1-5 to 2:6-11 because the dispute of 2:6 reacts to the woe; it is argued in the next row. A third treats 2:5 as a separate saying because it turns from the plural 'you' of 2:3-4 to a singular (the suffix of {h 2.5|2:3} is tagged second-person masculine singular, EXTRACTED); the 'therefore' and the land vocabulary hold it to the woe (INFERRED). "
      "Confidence is medium and not high because the received mark inside the unit runs against it."),
 signals=["woe interjection at 2:1 (only here)","setuma before the unit","'therefore' with messenger formula at 2:3","lemma of 'plan' at 2:1 and 2:3 only","fields at 2:2 and 2:4","'in that day' at 2:4","second 'therefore' at 2:5","WEB quotation opened in 2:3, closed in 2:4","quoted prohibition at 2:6"],
 device=("Woe form with talion: those who plan evil on their beds are met by a planned evil, and those who took fields lose the measuring line (EXTRACTED for the wording, INFERRED for the form). The messenger formula stands at 2:3 and 3:5 only (MEASURED on the Hebrew consonants). "
  "'In that day' with its preposition stands at 2:4, 4:6 and {r 5.10} only (MEASURED on the Hebrew consonants; 7:11 and 7:12 have the noun without the preposition); here it introduces a quoted lament inside the sentence and does not open a unit (INFERRED). "
  "Second-person plural forms stand in 2:3 (three) and 2:4 (one); 2:5 addresses a singular (MEASURED from the OSHB tags)."),
 tags=[('2.1','0:2',"woe cry"),('2.3','0:4',"'therefore' and messenger formula"),('2.3','4:9',"plan answers plan"),('2.4','0:2',"'in that day'"),('2.5','0:8',"closing sentence on the land lot"),('2.6','0:2',"prohibition: next onset")])
# ---------------------------------------------------------------- 5
row(a='2.6',b='2.11',unit_type='disputation',confidence='medium',parent='PA',
 lit="disputation with those who forbid such preaching: their quoted protest, the prophet's counter-questions, the accusation of what is done to 'my people', the order to depart, and a sarcastic close on the preacher this people would like",
 rationale=(
 "The unit opens by quoting opponents who forbid the preaching of judgment, {h 2.6|2:4}, in WEB {w 2.6|Don’t prophesy about these things.}, and it closes on the kind of preacher they would accept, {hw 2.11|9:13|he would be the prophet of this people.} (EXTRACTED). "
 "The verb of that preaching frames the unit. Its lemma (5197) stands three times in 2:6 and twice in 2:11 and nowhere else in the book (MEASURED from the OSHB lemma attribute): the dispute begins and ends on the same word. "
 "Between the two ends the argument moves by question and accusation. The house of Jacob is challenged about what is being said, {hw 2.7|0:2|Shall it be said, O house of Jacob}; the answer is a charge, {hw 2.8|0:4|But lately my people have risen up as an enemy.}, continued in 2:9 with the women and children of 'my people' (EXTRACTED; 'my people' stands in 2:8 and 2:9). The charge ends in a sentence of expulsion, {hw 2.10|0:2|Arise, and depart!} (EXTRACTED). "
 "The front seam falls after the closing sentence of the woe (2:5) and has no received mark; it is argued from the change of form, from a woe with its sentence to quoted dispute (INFERRED). "
 "The end seam is likewise unmarked. It is argued from the turn at 2:12 to unconditional promise in the first person, with the doubled verb forms of assurance: {hw 2.12|0:4|I will surely assemble all of you, Jacob.} (EXTRACTED). The people of 2:11 are {h 2.11|11:13}, 'this people', spoken of with distance; 2:12 names Jacob and the remnant of Israel (EXTRACTED)."),
 evidence=[('o','2.6',"quoted prohibition; the verb of preaching three times"),
           ('w','2.6',"WEB sets the protest in quotation marks"),
           ('o','2.7',"counter-question to the house of Jacob"),
           ('o','2.8',"accusation: 'my people' as an enemy"),
           ('o','2.10',"order to depart"),
           ('o','2.11',"the verb of preaching twice more: close"),
           ('o','2.12',"first-person promise: next onset")],
 alt=("Read 2:1-11 as one unit, the woe and the quarrel it provoked. In favour: the pronoun of {h 2.6|3:4} ('these things') has its content in the woe, no received mark stands between 2:2 and 2:13, and the dispossession of women and children in 2:9 continues the seizure of houses in 2:2 (EXTRACTED for the wording, INFERRED for the link). "
      "Rejected: the woe is complete at its second 'therefore' (2:5), and 2:6 changes the form of speech, the speakers and the frame: the verb that frames 2:6-11 does not stand in 2:1-5 (MEASURED). The two are kept side by side in one parent. "
      "A further rival runs the unit on to 2:13 by reading 2:12-13 as the opponents' own preaching of safety; it is argued in the next row. Confidence is medium: the frame is strong evidence for 2:6-11 as a unit, but neither seam has a received mark."),
 signals=["quoted prohibition at 2:6","lemma of 'preach' three times in 2:6, twice in 2:11, nowhere else","counter-questions at 2:7","'my people' at 2:8 and 2:9","imperatives of expulsion at 2:10","'this people' at 2:11","doubled first-person verbs of promise at 2:12"],
 device=("Disputation: the opponents' words are quoted and then turned (INFERRED). WEB marks quoted speech in 2:6, 2:7 and 2:11 (EXTRACTED). The Hebrew of 2:6-8 is difficult and WEB's rendering is one reading of it; the boundary argument uses only the repeated verb, the vocative and the change of form, which do not depend on that reading (INFERRED). "
  "The closing verse is a conditional sentence of irony about wine and strong drink (EXTRACTED). Second-person plural forms stand in 2:6, 2:8, 2:9 and 2:10 (MEASURED from the OSHB tags)."),
 tags=[('2.6','0:2',"prohibition and the verb of preaching"),('2.7','0:2',"question to the house of Jacob"),('2.8','0:4',"accusation"),('2.10','0:2',"order to depart"),('2.11','9:13',"close on the verb of preaching"),('2.12','0:4',"promise: next onset")])
# ---------------------------------------------------------------- 6
row(a='2.12',b='2.13',unit_type='salvation_oracle',confidence='medium',parent='PA',
 lit="promise of the gathering of the remnant as a flock, and of the breakout through the gate behind the breaker, the king and Yahweh",
 rationale=(
 "The two verses stand apart from what precedes by their content and their grammar. Yahweh speaks in the first person and promises without condition: {hw 2.12|0:4|I will surely assemble all of you, Jacob.}, {hw 2.12|4:8|I will surely gather the remnant of Israel.} (EXTRACTED). Three first-person singular forms stand in 2:12 (MEASURED from the OSHB tags). "
 "2:13 continues the same scene in the third person, the gathered flock breaking out behind its leader: {hw 2.13|0:3|He who breaks open the way goes up before them.}, and it closes on the procession's head, {hw 2.13|8:13|Their king passes on before them, with Yahweh at their head.} (EXTRACTED). The pronoun 'them' of 2:13 has its referent in the flock of 2:12, so the two verses cannot be parted (INFERRED). "
 "This is the first of the five verses of the book that have the word 'remnant' (2:12, 4:7, {r 5.7}, {r 5.8}, 7:18; MEASURED on the Hebrew consonants). The pair of verbs 'assemble' and 'gather' (lemmas 622 and 6908) stands together in 2:12 and in 4:6 and in no other verse (MEASURED): the promise is of one cloth with the remnant sayings of the later chapters (INFERRED). "
 "The received Hebrew layer has a petuha after 2:13. The next verse begins with a first-person narrative verb of speaking found only there in the book, {hw 3.1|0:1|I said} (EXTRACTED; MEASURED on the consonants), and with a new summons to the heads of Jacob."),
 evidence=[('o','2.12',"first-person promise with doubled verbs; 'remnant'"),
           ('o','2.13',"third-person breakout; 'them' depends on 2:12; petuha follows"),
           ('o','4.6',"same verb pair 'assemble' and 'gather'"),
           ('o','3.1',"'I said' and summons: next onset")],
 alt=("Read 2:12-13 as the end of the disputation, the words of the preacher of 2:11 or of the opponents of 2:6, who promise safety where Micah announces ruin. In favour: no received mark stands before 2:12, the promise comes without preparation after the expulsion of 2:10, and {h 3.1|0:1} at the head of the next unit can be read as the prophet's reply to it (EXTRACTED for the forms, INFERRED for the reading). "
      "Rejected: nothing introduces 2:12-13 as quotation. The protest of 2:6 is tied to its speakers by a verb of preaching, and the preacher's words of 2:11 by a verb of lying; WEB puts quotation marks in 2:6, 2:7 and 2:11 and none in 2:12 or 2:13 (EXTRACTED). The diction is that of the book's own remnant promises (MEASURED as above). "
      "Whichever reading is right, 2:12-13 is a distinct movement with a marked close; the rival concerns its voice and its parent more than its limits, so confidence is medium. A reader should know that many place these verses with the promises of 4:6-8 (REPORTED from general knowledge of the commentaries; no staged source)."),
 signals=["doubled first-person verbs at 2:12","first 'remnant' of the book at 2:12","verb pair 'assemble'/'gather' at 2:12 and 4:6 only","flock simile at 2:12","third-person 'them' in 2:13 resumes 2:12","petuha after 2:13","'I said' at 3:1 (only here)"],
 device=("Shepherd-and-flock promise followed by a breakout scene with a play on the root 'break' in 2:13 (EXTRACTED). The word for 'gate' stands at 1:9, 1:12 and 2:13 only (MEASURED on the Hebrew consonants): the gate that disaster reached becomes the gate the flock leaves by; whether that echo is intended is open (INFERRED). "
  "No first-person form stands in 2:13 (MEASURED)."),
 tags=[('2.12','0:4',"promise to Jacob"),('2.12','4:8',"the remnant of Israel"),('2.13','0:3',"the breaker goes up"),('2.13','8:13',"king and Yahweh at the head: close"),('3.1','0:1',"'I said': next onset")])
# ---------------------------------------------------------------- 7
row(a='3.1',b='3.4',unit_type='judgment_oracle',confidence='high',parent='PB',
 lit="judgment speech against the heads and rulers: summons, a question about justice, the accusation in the image of butchery, and the sentence that Yahweh will not answer their cry",
 rationale=(
 "The unit follows the petuha after 2:13. It opens with a first-person report of speaking and a summons to the leaders: {hw 3.1|0:1|I said}, {hw 3.1|1:7|Please listen, you heads of Jacob, and rulers of the house of Israel:} (EXTRACTED). The summons leads into a question that sets the standard, {hw 3.1|7:11|Isn’t it for you to know justice?} (EXTRACTED). "
 "The accusation is one long sentence of descriptions hung on the addressees, {hw 3.2|0:2|You who hate the good} and {hw 3.3|0:4|who also eat the flesh of my people}; WEB ends 3:2 with a semicolon and carries the sentence to the end of 3:3 (EXTRACTED), so no division can fall inside 3:1-3. "
 "The sentence of judgment begins with an adverb of time that stands only here in the book (lemma 227, MEASURED): {hw 3.4|0:6|Then they will cry to Yahweh, but he will not answer them.}, and it closes on a clause that measures the penalty by the deeds, {h 3.4|11:14} (EXTRACTED). WEB closes at 3:4 the quotation it opened in 3:1 (EXTRACTED). "
 "The received Hebrew layer has a petuha after 3:4, and 3:5 opens with the messenger formula and a new group of addressees, the prophets: {h 3.5|0:4} (EXTRACTED)."),
 evidence=[('o','3.1',"'I said'; summons to heads and rulers; question about justice"),
           ('w','3.1',"WEB opens the quotation"),
           ('o','3.2',"accusation by description, continued into 3:3"),
           ('o','3.4',"'then': the sentence; petuha follows"),
           ('w','3.4',"WEB closes the quotation"),
           ('o','3.5',"messenger formula about the prophets: next onset")],
 alt=("Treat 3:1-12 as one unit in three parts. In favour: 3:1 and 3:9 open with nearly the same summons to the same addressees (the word for 'rulers', lemma 7101, stands at 3:1 and 3:9 only, MEASURED), 'justice' stands in 3:1, 3:8 and 3:9, and the three parts rise to one climax at 3:12 (EXTRACTED for the wording, INFERRED for the design). "
      "Rejected as a chunk, kept as the parent: each part has its own addressee, its own accusation and its own sentence (3:4, 3:6-7, 3:12), and the received layer marks the end of each (petuha after 3:4, setuma after 3:8, petuha after 3:12; EXTRACTED). A reader who retrieves 3:1-4 has a complete judgment speech. "
      "A second rival attaches 3:1 backward, reading {h 3.1|0:1} as the prophet's answer to 2:12-13; the petuha after 2:13 and the new summons stand against it. The first rival is a difference of level and not of seams; marks, formula and quotation agree at both seams, so confidence is high."),
 signals=["petuha before the unit","'I said' at 3:1 (only here)","summons with 'heads' and 'rulers' at 3:1","question about justice","one sentence 3:2-3 in WEB (3:1 ends with a question)","'then' at 3:4 (only here)","WEB quotation opened in 3:1, closed in 3:4","petuha after 3:4","messenger formula at 3:5"],
 device=("Judgment speech with the accusation carried by descriptions of the addressees and an extended image of flaying and cooking (EXTRACTED). The refusal of an answer in 3:4 is taken up for the prophets in 3:7; WEB has 'answer' in both verses (EXTRACTED). "
  "One of the book's four ketiv/qere sites is in this unit, at 3:2 (location only; it is not quoted here)."),
 tags=[('3.1','0:1',"'I said'"),('3.1','1:7',"summons to heads and rulers"),('3.1','7:11',"question about justice"),('3.3','0:4',"accusation"),('3.4','0:6',"'then': the sentence"),('3.5','0:4',"messenger formula: next onset")])
# ---------------------------------------------------------------- 8
row(a='3.5',b='3.8',unit_type='judgment_oracle',confidence='medium',parent='PB',
 lit="judgment speech against the prophets who lead the people astray: accusation inside the messenger formula, sentence of darkness and silence, and the speaker's contrasting claim to be filled with power to declare Jacob's transgression",
 rationale=(
 "The unit follows the petuha after 3:4 and opens with the messenger formula joined to its topic, {hw 3.5|0:6|Yahweh says concerning the prophets who lead my people astray} (EXTRACTED). The formula stands at 2:3 and 3:5 only (MEASURED on the Hebrew consonants). The accusation is packed into the same verse, which WEB ends with a colon (EXTRACTED); the verse cannot close a unit. "
 "The sentence comes with 'therefore': {hw 3.6|0:4|Therefore night is over you, with no vision} (EXTRACTED). It ends in silence from heaven, {hw 3.7|7:11|for there is no answer from God.}, where WEB closes the quotation it opened at 3:6 (EXTRACTED). The Hebrew noun for 'prophet' (lemma 5030) stands in 3:5, 3:6 and 3:11 and in no other verse of the book (MEASURED from the OSHB lemma attribute; WEB's 'prophet' at 2:11 renders the verb of preaching). "
 "3:8 belongs to this unit as its counterpart. It begins with a strong adversative and an emphatic 'I', {hw 3.8|0:6|But as for me, I am full of power by Yahweh’s Spirit}: the speaker sets himself against the prophets just sentenced, and the contrast has no meaning without them (INFERRED from the EXTRACTED wording). The pronoun of {h 3.8|1:2} stands only here in the book (lemma 595, MEASURED). The verse closes on the speaker's task, {hw 3.8|8:13|to declare to Jacob his disobedience, and to Israel his sin.} (EXTRACTED). "
 "The received Hebrew layer has a setuma after 3:8, and 3:9 begins with a new summons, {hw 3.9|0:2|Please listen to this} (EXTRACTED)."),
 evidence=[('o','3.5',"messenger formula with its topic, the prophets"),
           ('w','3.5',"prose paragraph opening; the verse ends with a colon"),
           ('o','3.6',"'therefore': night without vision"),
           ('o','3.7',"no answer from God"),
           ('w','3.7',"WEB closes the quotation opened at 3:6"),
           ('o','3.8',"adversative and emphatic 'I'; setuma follows"),
           ('o','3.9',"summons: next onset")],
 alt=("Set 3:8 apart, either as a one-verse self-declaration or as the head of 3:9-12. In favour of the second: the task named in 3:8, to declare transgression, is carried out at once in 3:9-12, and 'justice' links 3:8 to 3:9 (EXTRACTED for the wording, INFERRED for the link). In favour of the first: WEB closes its quotation at 3:7 and the speaker changes from Yahweh to the prophet (EXTRACTED for the punctuation, INFERRED for the speaker). "
      "Rejected: the opening words of 3:8 are an antithesis and need the other side; the received layer puts its mark after 3:8 and not before it (EXTRACTED); and 3:9 has its own complete opening. The two terms of 3:8, Jacob's transgression and Israel's sin, are the pair of 1:5: the two nouns and the name Jacob stand together in 1:5 and 3:8 and in no other verse (MEASURED on the Hebrew consonants), which marks 3:8 as a closing statement of the prophet's commission (INFERRED). "
      "Confidence is medium: the link forward from 3:8 is a fair rival."),
 signals=["petuha before the unit","messenger formula at 3:5 (again only at 2:3)","verse 3:5 ends with a colon in WEB","'therefore' at 3:6","Hebrew noun 'prophet' at 3:5, 3:6, 3:11 only","adversative with emphatic 'I' at 3:8","WEB quotation opened in 3:6, closed in 3:7","setuma after 3:8","summons at 3:9"],
 device=("Judgment speech in which the punishment matches the offence: those who sell their words will have no word, night instead of vision (EXTRACTED for the wording, INFERRED for the form). Address shifts inside the sentence from 'you' (two second-person plural forms in 3:6, MEASURED from the OSHB tags) to 'the prophets' in the third person (EXTRACTED). "
  "The word for 'spirit' stands at 2:7, 2:11 and 3:8 only (MEASURED on the Hebrew consonants): the man of wind and lies in 2:11 and the speaker filled by Yahweh's Spirit in 3:8 are opposites (INFERRED)."),
 tags=[('3.5','0:6',"messenger formula and topic"),('3.6','0:4',"'therefore': the sentence"),('3.7','7:11',"no answer from God"),('3.8','0:6',"adversative self-declaration"),('3.8','8:13',"the commission: close"),('3.9','0:2',"summons: next onset")])
