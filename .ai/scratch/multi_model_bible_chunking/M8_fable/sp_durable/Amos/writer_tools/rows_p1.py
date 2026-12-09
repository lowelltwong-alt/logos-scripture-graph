# Amos writer a1: row content, part 1 (rows 1-10). Executed by rows_data.py.
# ---------------------------------------------------------------- 1
row(a='1.1',b='1.1',unit_type='superscription',confidence='high',parent='PA',frontier=True,
 lit="prophetic book superscription ('words of N' title with regnal date and earthquake date)",
 rationale=(
 "The unit is the title verse. It opens {hw 1.1|0:2|The words of Amos} and has no main verb after that: the rest hangs on two relative clauses, {h 1.1|2:5} (who he was) and {h 1.1|5:8} (what he saw and about whom), followed by the date (the words are EXTRACTED; the syntax is the writer's reading, INFERRED). "
 "The date names two kings and one event, {w 1.1|two years before the earthquake}. The verse speaks about Amos in the third person and addresses no one (EXTRACTED). "
 "The next verse begins with a verb of speaking, {hw 1.2|0:1|He said:}, and passes at once into four lines about Yahweh's voice. WEB sets 1:1 as a prose paragraph and sets 1:2, after its two opening words, as poetry lines (EXTRACTED from the working view). "
 "The title ends where the saying begins (INFERRED)."),
 evidence=[('o','1.1',"title: 'words of' plus the name, then two relative clauses and the date"),
           ('w','1.1',"one prose sentence; third person about Amos; no addressee"),
           ('o','1.2',"speech verb opens the next verse"),
           ('w','1.2',"poetry lines begin after the speech verb")],
 alt=("Keep 1:1-2 together as one heading unit. In favour: the speech verb of 1:2, {h 1.2|0:1}, has no subject of its own and takes Amos from 1:1, and the Hebrew paragraph layer has no mark after 1:1 and a petuha after 1:2 (EXTRACTED). "
      "Rejected: 1:1 is a title over the whole book and is complete in both languages (WEB ends it with a full stop), while 1:2 is a saying in verse with a subject of its own, Yahweh's voice. The dependence of the speech verb shows that 1:2 was placed after the title; it does not make the saying part of the title (INFERRED)."),
 signals=["title form at 1:1: 'words of' plus name","two kings and the earthquake date at 1:1","third person about Amos, no addressee","speech verb opens 1:2"],
 device=("Title of the 'words of N' type with a double regnal date and a date by an earthquake (EXTRACTED). The name Amos stands in seven verses of the book (1:1, 7:8, 7:10, 7:11, 7:12, 7:14, 8:2) and Jeroboam in four (1:1, 7:9, 7:10, 7:11) (MEASURED, writer_tools/check_claims.py). @@STATS@@"),
 tags=[('1.1','0:2',"title"),('1.1','5:8',"second relative clause: what he saw and about whom"),('1.2','0:1',"speech verb; next onset")])

# ---------------------------------------------------------------- 2
row(a='1.2',b='1.2',unit_type='book_motto',confidence='medium',parent='PA',frontier=True,
 lit="motto of the book: Yahweh's roar from Zion and the withering of the land",
 rationale=(
 "One verse of four lines in two pairs. The first pair gives the sound: {hw 1.2|2:5|will roar from Zion} and its parallel {w 1.2|and utter his voice from Jerusalem}. "
 "The second pair gives the effect on the land: {w 1.2|and the pastures of the shepherds will mourn}, {hw 1.2|11:14|and the top of Carmel will wither} (EXTRACTED). "
 "Yahweh is spoken of in the third person. No nation is named. No one is addressed (EXTRACTED). "
 "The verse is introduced by {h 1.2|0:1}, whose subject is the Amos of the title. It ends where the first messenger formula of the book stands, {hw 1.3|0:3|Yahweh says:}, after which Yahweh speaks in the first person about Damascus (EXTRACTED). "
 "The saying names no people, so it is not the first member of the series that follows; and it is not part of the title, which is prose about the prophet (INFERRED)."),
 evidence=[('o','1.2',"speech verb, then two bicola about Yahweh's voice and the land"),
           ('w','1.2',"third person about Yahweh; no nation and no addressee"),
           ('o','1.2',"petuha after the verse"),
           ('o','1.3',"first messenger formula: onset of the Damascus strophe"),
           ('w','1.3',"first-person divine speech about a named people")],
 alt=("Attach 1:2 forward as the opening of the oracles on the nations (1:2-5, or the head of 1:2-2:16): the roar would announce the eight sentences that follow. "
      "Rejected: each of the eight strophes begins with the same formula and names its people, and 1:2 has neither; a petuha stands after 1:2 (EXTRACTED). "
      "The verse also reaches beyond the nations cycle: the verb 'roar' returns at 3:4 and 3:8 and Carmel at 9:3 (MEASURED: the root of 'roar' in 1:2, 3:4 and 3:8 only; Carmel in 1:2 and 9:3 only). It is therefore kept as the motto of the book (INFERRED). "
      "The other rival, 1:1-2 as one heading, is weighed at the title row. Confidence is medium because a one-verse unit with a dependent speech verb can reasonably be attached either way."),
 signals=["speech verb without a named subject at 1:2","roar: 1:2, 3:4, 3:8","Carmel: 1:2, 9:3","Zion: 1:2, 6:1","no nation and no addressee in the verse"],
 device=("Two bicola. The verbs of the second pair, mourn and wither, make the land the first to answer the voice (EXTRACTED). "
  "Mourning returns for those who live in the land at 8:8 ({w 8.8|and everyone mourn who dwells in it}) and at 9:5 ({w 9.5|and all who dwell in it will mourn}) (EXTRACTED). "
  "Zion is named in two verses of the book, 1:2 and 6:1 (MEASURED)."),
 tags=[('1.2','0:1',"speech verb"),('1.2','2:5',"Yahweh roars from Zion"),('1.2','11:14',"the top of Carmel withers"),('1.3','0:3',"messenger formula; next onset")])

# ---------------------------------------------------------------- 3
row(a='1.3',b='1.5',unit_type='oracle_against_nations',confidence='high',parent='PA',frontier=True,
 lit="nation strophe (long form): Damascus",
 rationale=(
 "First of eight strophes built on one pattern. It opens with the messenger formula and the numbered charge, {h 1.3|0:9}: {w 1.3|For three transgressions of Damascus, yes, for four, I will not turn away its punishment} (EXTRACTED). "
 "One crime is named, {w 1.3|because they have threshed Gilead with threshing instruments of iron}. The sentence follows: fire on the dynasty, {hw 1.4|0:4|but I will send a fire into the house of Hazael}, then four further blows in 1:5 (the city's bar broken, the inhabitant and the sceptre-holder cut off, the people exiled to Kir). "
 "The strophe ends on the closing formula, {hw 1.5|13:15|says Yahweh.} (EXTRACTED). "
 "The next verse starts the pattern again for another people, {w 1.6|For three transgressions of Gaza} (EXTRACTED). "
 "Each strophe is taken as a unit of its own throughout the series, because each is bounded by its own opening formula and names its own people, crime and sentence (INFERRED)."),
 evidence=[('o','1.3',"messenger formula and numbered charge: onset"),
           ('w','1.3',"one crime, against Gilead"),
           ('o','1.4',"fire sentence"),
           ('o','1.5',"closing formula; petuha after the verse"),
           ('o','1.6',"the formula again with Gaza: next onset")],
 alt=("Treat 1:3-2:16 as a single unit, since the eight strophes share one pattern and lead to Israel as their goal. "
      "Rejected: the pattern supplies a full opening for every member; the received Hebrew layer sets a petuha after every one of the eight (after 1:5, 1:8, 1:10, 1:12, 1:15, 2:3, 2:5 and 2:16; EXTRACTED); and one row of 29 verses would hide eight separately addressed sentences. The cycle is kept as the parent. "
      "A narrower rival pairs Damascus with Gaza, which share {w 1.5|and him who holds the scepter} (also at 1:8). Rejected: the shared wording belongs to the pattern and does not bridge the closing formula of 1:5 (INFERRED)."),
 signals=["messenger formula at 1:3","numbered charge at 1:3","fire sentence at 1:4","closing formula at 1:5","the formula again at 1:6"],
 device=(SER+" Kir, the place of exile here, is named once more, as the place Aram was brought from: {w 9.7|and the Syrians from Kir} (MEASURED on WEB: Kir in 1:5 and 9:7 only)."),
 tags=[('1.3','0:3',"messenger formula; onset"),('1.3','3:9',"numbered charge"),('1.4','0:2',"fire sentence"),('1.5','13:15',"closing formula"),('1.6','0:3',"next onset")])

# ---------------------------------------------------------------- 4
row(a='1.6',b='1.8',unit_type='oracle_against_nations',confidence='high',parent='PA',frontier=False,
 lit="nation strophe (long form): Gaza and the Philistine cities",
 rationale=(
 "Second strophe. The opening is that of 1:3 with the name changed, {h 1.6|0:9}: {w 1.6|For three transgressions of Gaza, yes, for four, I will not turn away its punishment}. "
 "The crime: {w 1.6|because they carried away captive the whole community, to deliver them up to Edom}. "
 "The fire falls on the city wall, {hw 1.7|0:4|but I will send a fire on the wall of Gaza}, and 1:8 extends the sentence to three more Philistine cities and to {w 1.8|the remnant of the Philistines}. "
 "The close is the fuller formula {hw 1.8|12:15|says the Lord Yahweh.} (EXTRACTED). "
 "1:9 opens again with the formula and a new name, Tyre (EXTRACTED)."),
 evidence=[('o','1.6',"messenger formula and numbered charge: onset"),
           ('w','1.6',"crime: deportation of a whole community to Edom"),
           ('o','1.7',"fire sentence"),
           ('o','1.8',"closing formula with the double title; petuha after the verse"),
           ('o','1.9',"the formula again with Tyre: next onset")],
 alt=("Join Gaza and Tyre (1:6-10): the two charges use the same two words for the deportation, {h 1.6|10:12} and {h 1.9|9:11}, and both name Edom as the receiver. "
      "Rejected: 1:8 ends on the closing formula with a petuha after it, and 1:9 begins the whole pattern again (EXTRACTED). The shared charge links neighbouring strophes without merging them (INFERRED). "
      "The cycle-wide rival is weighed at the Damascus row."),
 signals=["messenger formula at 1:6","fire sentence at 1:7","closing formula with double title at 1:8","the formula again at 1:9"],
 device=("Of the four closing formulas in the series (1:5, 1:8, 1:15, 2:3), this one alone carries the double title (MEASURED over 1:3-2:16). "
  "The pair 'inhabitant cut off' and 'sceptre-holder' is shared with the Damascus strophe: {h 1.5|3:5} and {h 1.5|6:8} there, {h 1.8|0:2} and {h 1.8|3:5} here (EXTRACTED)."),
 tags=[('1.6','0:3',"messenger formula; onset"),('1.6','10:12',"the deportation phrase shared with 1:9"),('1.7','0:2',"fire sentence"),('1.8','12:15',"closing formula"),('1.9','0:3',"next onset")])

# ---------------------------------------------------------------- 5
row(a='1.9',b='1.10',unit_type='oracle_against_nations',confidence='high',parent='PA',frontier=True,
 lit="nation strophe (short form): Tyre",
 rationale=(
 "Third strophe, in the short form. Opening as before, {h 1.9|0:8}: {w 1.9|For three transgressions of Tyre, yes, for four, I will not turn away its punishment}. "
 "The charge has two members: {w 1.9|because they delivered up the whole community to Edom}, and {hw 1.9|12:16|and didn’t remember the brotherly covenant}. "
 "The fire sentence follows and the strophe stops there: {hw 1.10|0:4|but I will send a fire on the wall of Tyre}, {w 1.10|and it will devour its palaces.} "
 "There are no further blows. There is no closing formula (EXTRACTED). "
 "The end is still marked on both faces: the fire sentence is complete, and 1:11 opens with the formula and a new name, {w 1.11|For three transgressions of Edom} (EXTRACTED)."),
 evidence=[('o','1.9',"messenger formula and numbered charge: onset"),
           ('w','1.9',"two-member charge"),
           ('o','1.10',"fire sentence ends the strophe; petuha after the verse"),
           ('w','1.10',"no closing formula"),
           ('o','1.11',"the formula again with Edom: next onset")],
 alt=("Merge the two short strophes, Tyre and Edom (1:9-12): neither has a closing formula, Edom is named in the Tyre charge, and a brother stands in both charges ({h 1.9|14:16}; {h 1.11|9:12}). "
      "Rejected: 1:11 has the full opening formula and its own people, and the Hebrew layer divides the two with a petuha after 1:10 (EXTRACTED). "
      "The lack of a closing formula is a feature of the short form, shared with Judah (2:4-5); it does not join a strophe to its neighbour (INFERRED)."),
 signals=["messenger formula at 1:9","fire sentence at 1:10","no closing formula","the formula again at 1:11"],
 device=("Short form: charge and fire sentence, nothing more. Three strophes have it: Tyre, Edom and Judah (see the series census at the Damascus row). "
  "Apart from the city name, the fire sentence has the same Hebrew words as Gaza's: {h 1.7|0:6} and {h 1.10|0:6} (EXTRACTED; the consonants of the two verses were compared by check_claims.py and differ only in the name)."),
 tags=[('1.9','0:3',"messenger formula; onset"),('1.9','12:16',"second member of the charge"),('1.10','0:6',"fire sentence; close"),('1.11','0:3',"next onset")])

# ---------------------------------------------------------------- 6
row(a='1.11',b='1.12',unit_type='oracle_against_nations',confidence='high',parent='PA',frontier=True,
 lit="nation strophe (short form): Edom",
 rationale=(
 "Fourth strophe, short form. {h 1.11|0:9}: {w 1.11|For three transgressions of Edom, yes, for four, I will not turn away its punishment}. "
 "The charge has four clauses: {w 1.11|because he pursued his brother with the sword}, {w 1.11|and cast off all pity}, {w 1.11|and his anger raged continually}, {w 1.11|and he kept his wrath forever}. "
 "The fire sentence names a region and a city: {hw 1.12|0:3|but I will send a fire on Teman}, {w 1.12|and it will devour the palaces of Bozrah.} "
 "As with Tyre, nothing follows the fire and there is no closing formula (EXTRACTED). "
 "1:13 opens with the formula and {w 1.13|the children of Ammon} (EXTRACTED)."),
 evidence=[('o','1.11',"messenger formula and numbered charge: onset"),
           ('w','1.11',"four-clause charge in the singular"),
           ('o','1.12',"fire sentence ends the strophe; petuha after the verse"),
           ('o','1.13',"the formula again with Ammon: next onset")],
 alt=("Merge Edom with Tyre (weighed at the Tyre row), or let Edom open a group of three neighbours, Edom, Ammon and Moab (1:11-2:3), since Edom returns as the victim in the Moab charge (2:1). "
      "Rejected: that span would hold three opening formulas (1:11, 1:13, 2:1) and two interior petuha marks (after 1:12 and after 1:15), and Ammon and Moab each end on their own closing formula (EXTRACTED)."),
 signals=["messenger formula at 1:11","fire sentence at 1:12","no closing formula","the formula again at 1:13"],
 device=("Edom is named in five verses of the book: as receiver of the deported at 1:6 and 1:9, as the accused here, as the victim at 2:1, and at 9:12 (MEASURED on WEB: 1:6, 1:9, 1:11, 2:1, 9:12). "
  "WEB speaks of Edom in the singular, 'he' and 'his brother', where the three strophes before it say 'they' (EXTRACTED from WEB)."),
 tags=[('1.11','0:3',"messenger formula; onset"),('1.11','9:12',"first clause of the charge"),('1.12','0:3',"fire sentence"),('1.13','0:3',"next onset")])

# ---------------------------------------------------------------- 7
row(a='1.13',b='1.15',unit_type='oracle_against_nations',confidence='high',parent='PA',frontier=False,
 lit="nation strophe (long form): Ammon",
 rationale=(
 "Fifth strophe, long form. {h 1.13|0:9}: {w 1.13|For three transgressions of the children of Ammon, yes, for four, I will not turn away its punishment}. "
 "The charge comes with its motive: {w 1.13|because they have ripped open the pregnant women of Gilead, that they may enlarge their border.} "
 "The fire sentence has a different verb from the other six, {hw 1.14|0:4|But I will kindle a fire in the wall of Rabbah} (MEASURED: this verb in 1:14 only; the verb 'send' in the six others), and it is extended by a battle scene, {w 1.14|with shouting in the day of battle}. "
 "1:15 sends king and princes into exile and ends on {hw 1.15|6:8|says Yahweh.} (EXTRACTED). "
 "The chapter number that follows is not evidence. What marks the end is the closing formula and the new opening at 2:1 with Moab (EXTRACTED)."),
 evidence=[('o','1.13',"messenger formula and numbered charge: onset"),
           ('w','1.13',"crime against Gilead, with motive"),
           ('o','1.14',"fire sentence with its own verb"),
           ('o','1.15',"closing formula; petuha after the verse"),
           ('o','2.1',"the formula again with Moab: next onset")],
 alt=("Pair Ammon with Moab (1:13-2:3), the two neighbours east of the Jordan, whose sentences share the battle cry ({h 1.14|6:7}; {h 2.2|8:9}) and the fall of ruler and princes. "
      "Rejected: 1:15 closes on the formula and 2:1 opens the full pattern again; the petuha after 1:15 agrees (EXTRACTED). The WEB chapter division falls at the same place and is not counted as evidence."),
 signals=["messenger formula at 1:13","fire sentence with a different verb at 1:14","closing formula at 1:15","the formula again at 2:1"],
 device=("Gilead is the victim here and in the Damascus charge (MEASURED: Gilead in 1:3 and 1:13 only). The battle-cry word of 1:14 returns in the Moab sentence (MEASURED: 1:14 and 2:2 only). "
  "In the working view the Hebrew line of 1:14 has no verse-end sign, and WEB runs 1:14 into 1:15 as one sentence (EXTRACTED); the unit does not cut there."),
 tags=[('1.13','0:3',"messenger formula; onset"),('1.14','0:2',"fire sentence, verb found here only"),('1.15','6:8',"closing formula"),('2.1','0:3',"next onset")])

# ---------------------------------------------------------------- 8
row(a='2.1',b='2.3',unit_type='oracle_against_nations',confidence='high',parent='PA',frontier=False,
 lit="nation strophe (long form): Moab",
 rationale=(
 "Sixth strophe, long form, and the last on a foreign people. {h 2.1|0:9}: {w 2.1|For three transgressions of Moab, yes, for four, I will not turn away its punishment}. "
 "Charge: {w 2.1|because he burned the bones of the king of Edom into lime}. "
 "Fire: {hw 2.2|0:2|but I will send a fire on Moab}; then death in the noise of battle, {w 2.2|with the sound of the trumpet}, and in 2:3 the judge and the princes are cut down. "
 "Closing formula: {hw 2.3|6:8|says Yahweh.} (EXTRACTED). "
 "2:4 opens with the formula and Judah (EXTRACTED)."),
 evidence=[('o','2.1',"messenger formula and numbered charge: onset"),
           ('w','2.1',"crime against the king of Edom"),
           ('o','2.2',"fire sentence"),
           ('o','2.3',"closing formula; petuha after the verse"),
           ('o','2.4',"the formula again with Judah: next onset")],
 alt=("Begin a new unit at 2:1 on the strength of the chapter division and run it on (2:1-5 or 2:1-16), or join Moab back to Ammon (weighed at the Ammon row). "
      "Rejected: the chapter number cuts the series after its fifth member and is not evidence; within chapter 2 the formula opens three times (2:1, 2:4, 2:6) and a petuha follows each strophe (after 2:3, 2:5 and 2:16) (EXTRACTED)."),
 signals=["messenger formula at 2:1","fire sentence at 2:2","closing formula at 2:3","the formula again at 2:4"],
 device=("The victim of the charge is a foreign king; neither Israel nor Judah is mentioned in the strophe (EXTRACTED). "
  "WEB begins a prose paragraph at the head of each of the eight strophes (EXTRACTED from the layout column: \\p before 1:3, 1:6, 1:9, 1:11, 1:13, 2:1, 2:4 and 2:6); here that coincides with its chapter 2."),
 tags=[('2.1','0:3',"messenger formula; onset"),('2.2','0:2',"fire sentence"),('2.3','6:8',"closing formula"),('2.4','0:3',"next onset")])

# ---------------------------------------------------------------- 9
row(a='2.4',b='2.5',unit_type='oracle_against_nations',confidence='high',parent='PA',frontier=True,
 lit="nation strophe (short form): Judah",
 rationale=(
 "Seventh strophe, short form, on Judah. {h 2.4|0:9}: {w 2.4|For three transgressions of Judah, yes, for four, I will not turn away its punishment}. "
 "The charge is of another kind than the six before it. It is not violence against another people but {w 2.4|because they have rejected Yahweh’s law, and have not kept his statutes}, with the lies {w 2.4|after which their fathers walked} (EXTRACTED). "
 "The fire sentence ends the strophe: {hw 2.5|0:3|but I will send a fire on Judah}, {w 2.5|and it will devour the palaces of Jerusalem.} No closing formula follows (EXTRACTED). "
 "2:6 opens with the formula and Israel (EXTRACTED)."),
 evidence=[('o','2.4',"messenger formula and numbered charge: onset"),
           ('w','2.4',"charge: law and statutes rejected"),
           ('o','2.5',"fire sentence ends the strophe; petuha after the verse"),
           ('o','2.6',"the formula again with Israel: next onset")],
 alt=("Join Judah to Israel (2:4-16) as the two strophes on Yahweh's own people, the first leading into the second. "
      "Rejected: the Judah strophe is complete in the short form, as Tyre and Edom are, and 2:6 begins the pattern again with its own name and charge; the petuha after 2:5 divides them (EXTRACTED). "
      "A second rival counts Judah with the six foreign peoples as a group of seven closed before Israel. That is a claim about the design of the cycle, which the parent can carry; it does not change the limits of this strophe (INFERRED)."),
 signals=["messenger formula at 2:4","fire sentence at 2:5","no closing formula","the formula again at 2:6"],
 device=("Yahweh is named in the third person inside his own speech, {h 2.4|10:12} (EXTRACTED). Jerusalem is named in two verses of the book, 1:2 and 2:5 (MEASURED)."),
 tags=[('2.4','0:3',"messenger formula; onset"),('2.4','9:12',"charge: Yahweh's law rejected"),('2.5','0:3',"fire sentence"),('2.6','0:3',"next onset")])

# ---------------------------------------------------------------- 10
row(a='2.6',b='2.16',unit_type='judgment_oracle',confidence='high',parent='PA',frontier=True,
 lit="nation strophe on Israel, expanded: charges, Yahweh's past acts, sentence",
 rationale=(
 "Eighth and last strophe, on Israel, and the one strophe longer than three verses (eleven verses; the other seven have two or three). It opens like the others, {h 2.6|0:9}: {w 2.6|For three transgressions of Israel, yes, for four, I will not turn away its punishment}. "
 "The charge does not stop at one crime: the poor are sold (2:6) and trampled, a girl is abused (2:7), and pledged clothes and fined wine are used at altar and shrine (2:8) (EXTRACTED). "
 "2:9-11 set Yahweh's own acts against this, twice opened with a stressed 'I': {hw 2.9|0:2|Yet I destroyed the Amorite before them}, {hw 2.10|0:2|Also I brought you up out of the land of Egypt}. The speech turns from 'they' (2:6-9) to 'you' at 2:10 and keeps it through 2:13 (EXTRACTED from WEB). "
 "2:11 ends with a question and the utterance formula, and 2:12 answers with the hearers' own act, {w 2.12|But you gave the Nazirites wine to drink}. "
 "The sentence begins only at 2:13, {w 2.13|I will crush you in your place}. There is no fire sentence (MEASURED, series census). 2:14-16 list those who will not escape, and the strophe ends {w 2.16|will flee away naked on that day}, {h 2.16|5:7} (EXTRACTED). "
 "3:1 begins a new summons, {w 3.1|Hear this word} (EXTRACTED). "
 "The strophe is kept whole because the pattern requires it: an opening formula and a charge call for a sentence, and here the sentence stands at 2:13-16. No new opening formula and no Hebrew paragraph mark fall inside (EXTRACTED for both absences; INFERRED for the weight)."),
 evidence=[('o','2.6',"messenger formula and numbered charge: onset"),
           ('w','2.8',"the charge runs on through 2:8"),
           ('o','2.9',"stressed first-person pronoun: Yahweh's acts"),
           ('o','2.11',"utterance formula after a question, in mid-argument"),
           ('o','2.13',"the sentence begins"),
           ('o','2.16',"'on that day' and the utterance formula: close; petuha after the verse"),
           ('o','3.1',"new summons to hear: next onset")],
 alt=("Divide the strophe into three units: charge (2:6-8), Yahweh's acts and Israel's answer (2:9-12), sentence (2:13-16). In favour: the utterance formula at the end of 2:11, the change of person at 2:10, and the new start with {h 2.13|0:1} at 2:13. "
      "Rejected: the formula of 2:11 closes a question that 2:12 goes on to answer, so it falls in mid-argument; the charge of 2:6-8 would be left without a sentence and 2:13-16 without a charge; and the seven strophes before this one fix the form as charge plus sentence within one messenger speech (INFERRED from the forms; the words are EXTRACTED). "
      "A second rival ends the strophe earlier and gives its last part to chapter 3. No formula or mark supports that, and 2:16 carries the closing formula before a petuha (EXTRACTED)."),
 signals=["messenger formula at 2:6","no fire sentence in the strophe","'they' in 2:6-9, 'you' in 2:10-13","utterance formula at 2:11 and 2:16","'on that day' at 2:16","summons to hear at 3:1"],
 device=("Seven figures fail in 2:14-16: the swift, the strong, the mighty, the archer, the swift of foot, the horseman and the stout-hearted (EXTRACTED; counted from the WEB sentences). "
  "The sale {w 2.6|and the needy for a pair of sandals} returns at 8:6, and the participle that opens 2:7, {h 2.7|0:1}, at 8:4 (MEASURED: each in those two verses only). "
  "The bringing up from Egypt recurs at 3:1 and 9:7 (MEASURED on WEB). "
  "The utterance formula appears here for the first time in the book (MEASURED: 21 verses, the first of them 2:11). "
  "The strophe is labelled judgment_oracle and not oracle_against_nations because its addressee is Israel; in form it is the eighth member of the series."),
 tags=[('2.6','0:3',"messenger formula; onset"),('2.9','0:2',"stressed 'I': Yahweh's acts"),('2.11','9:10',"utterance formula in mid-argument"),('2.13','0:3',"the sentence begins"),('2.16','5:7',"'on that day' and utterance formula; close"),('3.1','0:3',"summons; next onset")])
