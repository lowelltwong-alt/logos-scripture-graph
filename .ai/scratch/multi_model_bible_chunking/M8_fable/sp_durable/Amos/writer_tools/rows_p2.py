# Amos writer a1: row content, part 2 (rows 11-20). Executed by rows_data.py.
# ---------------------------------------------------------------- 11
row(a='3.1',b='3.2',unit_type='judgment_oracle',confidence='high',parent='PB',frontier=True,
 lit="summons to hear with a two-line oracle: election as the ground of punishment",
 rationale=(
 "A summons and the word it announces. The summons is the first of three with the same wording (MEASURED: 'hear this word' in 3:1, 4:1 and 5:1; the plural 'hear' also at 3:13 and 8:4): {hw 3.1|0:3|Hear this word}. "
 "It names the hearers twice, as {w 3.1|children of Israel} and as {w 3.1|the whole family which I brought up out of the land of Egypt}, and it ends with {hw 3.1|15:16|saying:}, so that 3:2 is its content and cannot be parted from it (EXTRACTED; INFERRED for the consequence). "
 "3:2 is a complete oracle in two lines, ground and sentence: {hw 3.2|0:3|I have only chosen you} and {hw 3.2|6:9|Therefore I will punish you}. WEB closes its quotation at the end of 3:2 (EXTRACTED). "
 "With 3:3 the speech changes in three ways: it is a row of questions, it has no 'you', and it speaks of Yahweh in the third person (EXTRACTED; no 'you' or 'your' in WEB 3:3-8, MEASURED). "
 "No Hebrew paragraph mark stands after 3:2, so the seam rests on form and speaker (INFERRED)."),
 evidence=[('o','3.1',"summons 'hear this word': onset"),
           ('w','3.1',"the verse ends on 'saying:'"),
           ('o','3.2',"ground and sentence joined by 'therefore'"),
           ('w','3.2',"WEB closes the quotation"),
           ('o','3.3',"first of a row of questions: next onset"),
           ('w','3.6',"Yahweh in the third person within the questions")],
 alt=("Read 3:1-8 as one unit: the summons of 3:1 would govern the questions, which end by naming what Yahweh has spoken. In favour: no mark after 3:2, and the verb of 3:1, {h 3.1|4:5}, returns at {h 3.8|7:8}. "
      "Rejected: 3:2 already delivers 'this word' in full, and WEB's quotation ends there; 3:3-8 neither addresses the family of 3:1 nor threatens it, but argues for the prophet's right to speak (INFERRED). The parent holds the two together."),
 signals=["'hear this word' at 3:1 (again at 4:1, 5:1)","3:1 ends on 'saying:'","'therefore' at 3:2","questions without 'you' from 3:3"],
 device=("Inside 3:1 the speaker changes from report to first person: {w 3.1|that Yahweh has spoken against you} and then {w 3.1|which I brought up} (EXTRACTED). "
  "The root of 'punish' in 3:2 returns twice in 3:14 and stands in no other verse of the book (MEASURED: 3:2 and 3:14 only)."),
 tags=[('3.1','0:3',"summons; onset"),('3.1','15:16',"'saying': 3:2 is the content"),('3.2','0:3',"ground: 'you only'"),('3.2','6:9',"sentence under 'therefore'"),('3.3','0:3',"first question; next onset")])

# ---------------------------------------------------------------- 12
row(a='3.3',b='3.8',unit_type='disputation',confidence='high',parent='PB',frontier=False,
 lit="disputation: a chain of cause-and-effect questions ending in the necessity of prophecy",
 rationale=(
 "A chain of questions leading to a conclusion about prophecy. Seven questions run through 3:3-6 (one in 3:3, two each in 3:4, 3:5 and 3:6; EXTRACTED), each expecting the answer no. The chain begins {hw 3.3|0:3|Do two walk together} and reaches Yahweh at its seventh member, {w 3.6|Does evil happen to a city, and Yahweh hasn’t done it?} "
 "3:7 states the rule in a plain sentence, {w 3.7|unless he reveals his secret to his servants the prophets}, and 3:8 draws the conclusion in two short statements, each followed by a question with 'who': {hw 3.8|0:2|The lion has roared.} and {hw 3.8|5:11|The Lord Yahweh has spoken. Who can but prophesy?} (EXTRACTED). "
 "The lion of 3:4 returns in 3:8, and the chain has reached its point there: the unit closes (INFERRED). "
 "3:9 turns to plural commands addressed to unnamed heralds, {hw 3.9|0:1|Proclaim}, on a new subject, Samaria (EXTRACTED)."),
 evidence=[('o','3.3',"first question: onset"),
           ('w','3.6',"seventh question names Yahweh"),
           ('o','3.7',"rule about the prophets"),
           ('o','3.8',"lion and divine speech; two 'who' questions: close"),
           ('o','3.9',"plural command to heralds: next onset")],
 alt=("End the unit at 3:6 and treat 3:7-8 separately, since 3:7 leaves the question form. "
      "Rejected: without 3:8 the questions have no conclusion; 3:8 takes up the lion of 3:4; and 3:7 is tied to 3:6 by its opening particle and by the verb 'do' that ends 3:6 ({h 3.6|9:12}; {h 3.7|0:3}) (EXTRACTED for the words, INFERRED for the weight). "
      "The rival that joins 3:3-8 to 3:1-2 is weighed at that row."),
 signals=["seven questions in 3:3-6","no 'you' in 3:3-8","lion at 3:4 and 3:8","two 'who' questions at 3:8","plural command at 3:9"],
 device=("The Hebrew line opens five questions with the interrogative prefix (3:3, 3:4 twice, 3:5 twice) and two with the conditional particle (3:6 twice) (EXTRACTED from the Hebrew line; the naming of the forms is the writer's reading). "
  "The verb 'roar' stands in three verses of the book, 1:2, 3:4 and 3:8 (MEASURED), so the conclusion of this unit takes up the motto."),
 tags=[('3.3','0:3',"first question; onset"),('3.6','9:12',"'and Yahweh has not done it'"),('3.7','0:3',"rule: 'for he does not do'"),('3.8','0:2',"the lion has roared"),('3.8','5:11',"conclusion; close"),('3.9','0:1',"plural command; next onset")])

# ---------------------------------------------------------------- 13
row(a='3.9',b='3.11',unit_type='judgment_oracle',confidence='medium',parent='PB',frontier=True,
 lit="judgment oracle on Samaria: foreign witnesses summoned, charge, sentence under 'therefore'",
 rationale=(
 "A summons of foreign witnesses, a charge and a sentence. Unnamed heralds are told to call the strongholds of Ashdod and Egypt to Samaria: {hw 3.9|0:3|Proclaim in the palaces at Ashdod}, {w 3.9|Assemble yourselves on the mountains of Samaria}. "
 "3:10 gives the charge, with the utterance formula in mid-verse: {w 3.10|Who hoard plunder and loot in their palaces.} A petuha follows 3:10 (EXTRACTED). "
 "3:11 nevertheless belongs with these verses. It begins {hw 3.11|0:5|Therefore the Lord Yahweh says:}, and a 'therefore' needs the charge it rests on (EXTRACTED for the words, INFERRED for the dependence). "
 "One Hebrew word binds the three verses, the word WEB renders 'palaces' and, at its last occurrence, 'fortresses': it stands twice in 3:9, once in 3:10 and as the last word of 3:11 ({h 3.9|1:2}, {h 3.9|3:4}, {h 3.10|6:7}, {h 3.11|12:13}; MEASURED). "
 "The sentence is complete at the end of 3:11, where WEB closes its quotation. 3:12 starts again with a messenger formula that has no 'therefore', and with a new picture (EXTRACTED)."),
 evidence=[('o','3.9',"plural command to heralds: onset"),
           ('w','3.9',"witnesses called to the mountains of Samaria"),
           ('o','3.10',"charge with utterance formula; petuha after the verse, interior to the unit"),
           ('o','3.11',"'therefore' and messenger formula: the sentence"),
           ('o','3.12',"messenger formula without 'therefore': next onset")],
 alt=("Follow the petuha and divide 3:9-10 from 3:11, taking 3:11 with 3:12 (two messenger formulas in a row) or as a unit of its own. "
      "Rejected: a unit beginning with 'therefore' would have no ground, and 3:9-10 would be a charge without a sentence. The mark is disclosed and weighed, and the syntax across it outweighs it (INFERRED). "
      "A wider rival, 3:9-15 as one scene framed by the two calls to witnesses (3:9 and 3:13), is weighed at the 3:13-15 row. Confidence is medium because a received mark stands inside the unit."),
 signals=["plural commands to heralds at 3:9","stronghold word four times in 3:9-11","utterance formula at 3:10","'therefore' with messenger formula at 3:11","messenger formula without 'therefore' at 3:12"],
 device=("The address shifts inside the unit: the heralds in the plural (3:9), the accused in the third person (3:10), and in 3:11 a 'you' whose Hebrew suffixes the writer reads as feminine singular, which fits the city Samaria named in 3:9 ({h 3.11|8:11}; no morphology layer is staged, so this reading is INFERRED). "
  "Ashdod and Egypt are called as witnesses and are not themselves judged (EXTRACTED)."),
 tags=[('3.9','0:3',"command to heralds; onset"),('3.10','6:7',"'in their strongholds'"),('3.11','0:5',"'therefore' with messenger formula"),('3.11','12:13',"'your strongholds'; close"),('3.12','0:3',"next onset")])

# ---------------------------------------------------------------- 14
row(a='3.12',b='3.12',unit_type='judgment_oracle',confidence='medium',parent='PB',frontier=True,
 lit="single saying under a messenger formula: the shepherd's 'rescue' of scraps from the lion",
 rationale=(
 "One saying under its own messenger formula, {hw 3.12|0:3|Yahweh says:}. It is a single comparison of the 'as ... so' kind: {w 3.12|As the shepherd rescues out of the mouth of the lion two legs, or a piece of an ear}, {w 3.12|so shall the children of Israel be rescued who sit in Samaria} (EXTRACTED). "
 "One verb stands on both sides of the comparison ({h 3.12|4:5}; {h 3.12|13:14}), and what the shepherd 'rescues' is remains only (EXTRACTED; INFERRED for the irony). "
 "The saying has no 'therefore' linking it backward. It speaks of Israel in the third person, where 3:11 said 'you'. In WEB it is one sentence inside its own quotation marks (EXTRACTED). "
 "3:13 begins again with a pair of plural commands and a long divine title (EXTRACTED). "
 "No Hebrew paragraph mark stands before or after the verse, so its limits rest on the formula in front and the new summons behind (INFERRED)."),
 evidence=[('o','3.12',"messenger formula: onset"),
           ('w','3.12',"one 'as ... so' sentence in its own quotation marks"),
           ('w','3.11',"the previous sentence is complete and addressed to 'you'"),
           ('o','3.13',"two plural commands with a long divine title: next onset")],
 alt=("Attach the verse to 3:9-11 as a second word on Samaria (Samaria is named in 3:9 and 3:12; MEASURED: five verses in the book, 3:9, 3:12, 4:1, 6:1, 8:14), or forward to 3:13-15, where the furniture and houses of the rich continue (couch and bed here, {w 3.15|the houses of ivory} there). "
      "Rejected: against the first, 3:11 has already given the sentence for 3:9-10 and 3:12 starts with a fresh formula; against the second, 3:13 has its own summons and its own formula and does not continue the comparison. "
      "Either attachment is possible in substance, which is why confidence is medium (INFERRED)."),
 signals=["messenger formula at 3:12","one 'as ... so' sentence","third person about Israel","plural commands at 3:13"],
 device=("A lion stands in three verses of the chapter, 3:4, 3:8 and 3:12 (MEASURED on WEB: 'lion' in 3:4, 3:8, 3:12 and 5:19). "
  "The last two words of the Hebrew verse are difficult, {h 3.12|20:22}; WEB renders {w 3.12|and on the silken cushions of a bed}. No boundary rests on them."),
 tags=[('3.12','0:3',"messenger formula; onset"),('3.12','4:5',"'rescues'"),('3.12','13:14',"'be rescued'"),('3.13','0:2',"two plural commands; next onset")])

# ---------------------------------------------------------------- 15
row(a='3.13',b='3.15',unit_type='judgment_oracle',confidence='high',parent='PB',frontier=False,
 lit="judgment oracle: witnesses called against Jacob's house; Bethel's altars and the great houses",
 rationale=(
 "A second call to witnesses and a sentence on Bethel and on the great houses. It opens {hw 3.13|0:4|Listen, and testify against the house of Jacob}, with the utterance formula and a four-word divine title, {h 3.13|4:8} (EXTRACTED). "
 "3:14 gives the content, opening with a date clause, {hw 3.14|0:3|For in the day that I visit}. Two targets follow: Bethel's altars (3:14), and the houses, winter house, summer house, {w 3.15|the houses of ivory} and the great houses (3:15). "
 "The unit ends on the utterance formula, {h 3.15|10:11}, and a setuma follows (EXTRACTED). "
 "The next verse is the second 'hear this word', addressed to a new group (4:1) (EXTRACTED)."),
 evidence=[('o','3.13',"two plural commands with utterance formula and long title: onset"),
           ('o','3.14',"date clause on the day of visitation; Bethel's altars"),
           ('w','3.15',"four kinds of houses struck"),
           ('o','3.15',"utterance formula: close; setuma after the verse"),
           ('o','4.1',"'hear this word' to a new group: next onset")],
 alt=("Read 3:9-15 as one unit: two calls to witnesses (3:9, 3:13) would frame a single case against Samaria, and no Hebrew mark separates 3:11, 3:12 and 3:13. "
      "Rejected: 3:11 is a finished sentence under 'therefore'; 3:12 and 3:13 each start afresh with a formula; and the target moves from Samaria's strongholds to Bethel's altars and the houses (EXTRACTED for the formulas, INFERRED for the weight). The parent holds the three rows together."),
 signals=["plural commands at 3:13","four-word divine title at 3:13","date clause of visitation at 3:14","utterance formula at 3:15","'hear this word' at 4:1"],
 device=("'Visit', twice in 3:14, is the root of 'punish' in 3:2; it stands in these two verses only (MEASURED), so the first and the last oracle of the chapter are linked. "
  "Bethel is named here for the first time (MEASURED on WEB: Bethel in 3:14, 4:4, 5:5, 5:6, 7:10 and 7:13). "
  "Four house-words stand in 3:15, two singular and two plural (EXTRACTED)."),
 tags=[('3.13','0:2',"two plural commands; onset"),('3.13','4:8',"utterance formula with four-word title"),('3.14','0:3',"date clause"),('3.15','10:11',"utterance formula; close"),('4.1','0:3',"next onset")])

# ---------------------------------------------------------------- 16
row(a='4.1',b='4.3',unit_type='judgment_oracle',confidence='high',parent='PB',frontier=False,
 lit="judgment oracle on the 'cows of Bashan' of Samaria: charge, oath, deportation",
 rationale=(
 "The second 'hear this word' (MEASURED: 3:1, 4:1, 5:1), addressed to a group named by a figure: {hw 4.1|0:5|Listen to this word, you cows of Bashan}. "
 "Three descriptions follow, each in Hebrew a participle with the article ({h 4.1|8:9}, {h 4.1|10:11}, {h 4.1|12:13}), which WEB gives as three 'who' clauses, {w 4.1|who oppress the poor, who crush the needy, who tell their husbands} (EXTRACTED; the naming of the forms is the writer's reading). "
 "The sentence is sworn, {hw 4.2|0:4|The Lord Yahweh has sworn by his holiness}: they will be dragged off with hooks and leave through the breaches (4:2-3). The unit ends on the utterance formula, {h 4.3|6:7} (EXTRACTED). "
 "4:4 begins a different speech: commands to go to Bethel and Gilgal, addressed in 4:5 to {w 4.5|you children of Israel} (EXTRACTED). "
 "The verbs of 4:3 are in forms the writer reads as feminine plural ({h 4.3|1:2}, {h 4.3|4:5}) and the commands of 4:4 are not (no morphology layer is staged), so the addressees change at the seam (INFERRED)."),
 evidence=[('o','4.1',"'hear this word' with a named group: onset"),
           ('w','4.1',"three 'who' clauses: the charge"),
           ('o','4.2',"oath of Yahweh: the sentence"),
           ('o','4.3',"utterance formula: close"),
           ('o','4.4',"commands to go to Bethel and Gilgal: next onset"),
           ('w','4.5',"the next speech addresses the children of Israel")],
 alt=("Let the summons of 4:1 govern all of 4:1-13 as one 'word' that runs to the next summons at 5:1; no Hebrew paragraph mark stands after 4:3 or after 4:5 (EXTRACTED). "
      "Rejected: 4:1-3 is complete in itself (address, charge, oath, sentence, formula); its addressees are not those of 4:4-5; and WEB closes its quotation in 4:3, just before the formula (EXTRACTED; INFERRED for the weight). "
      "A backward rival joins 4:1-3 to 3:9-15 as words on Samaria. The new summons at 4:1 and the setuma after 3:15 stand against it (EXTRACTED)."),
 signals=["'hear this word' at 4:1","oath of Yahweh at 4:2","'days are coming' at 4:2","utterance formula at 4:3","commands to worship at 4:4"],
 device=("First of three oaths of Yahweh in the book: by his holiness (4:2), by himself (6:8), by Jacob's pride (8:7) (MEASURED: the oath verb in the singular in these three verses). "
  "The first of three 'days are coming' formulas stands in 4:2 (MEASURED: 4:2, 8:11, 9:13). "
  "The last word of 4:3, {h 4.3|5:6}, is obscure; WEB keeps it as a place name, {w 4.3|and you will cast yourselves into Harmon}. No boundary rests on it."),
 tags=[('4.1','0:5',"summons with addressees; onset"),('4.2','0:4',"oath formula"),('4.3','6:7',"utterance formula; close"),('4.4','0:3',"next onset")])

# ---------------------------------------------------------------- 17
row(a='4.4',b='4.5',unit_type='ironic_instruction',confidence='medium',parent='PB',frontier=True,
 lit="ironic call to worship at Bethel and Gilgal",
 rationale=(
 "A call to worship turned into a charge. WEB has seven commands in the two verses (go, sin, sin more, bring, offer, proclaim, brag), and the Hebrew line has seven matching verb forms (EXTRACTED; counted by the writer). "
 "It opens {hw 4.4|0:3|Go to Bethel, and sin} and ends by naming the hearers and their taste, {hw 4.5|6:11|for this pleases you, you children of Israel}, with the utterance formula in its fuller form, {h 4.5|11:14} (EXTRACTED). "
 "The commands are ironic: going to the two shrines is called sinning (INFERRED). "
 "The next verse is of another kind. It begins {hw 4.6|0:2|I also have given you}, a statement of what Yahweh has done, and it is the first of five strophes that end on one refrain (EXTRACTED). "
 "The commands end at 4:5 and the recital begins at 4:6, with the formula of 4:5 between them (EXTRACTED). No Hebrew paragraph mark falls at either seam of this unit, so both rest on form (INFERRED)."),
 evidence=[('o','4.4',"commands to go and sin: onset"),
           ('w','4.5',"the hearers named"),
           ('o','4.5',"utterance formula with double title: close"),
           ('o','4.6',"'and I also': first strophe of the refrain series, next onset"),
           ('w','4.3',"the previous unit ends on its formula and closing quotation mark")],
 alt=("Take 4:4-13 as one composition. In favour: 4:6 begins with a connective, 'and also I', which sets Yahweh's acts against the people's zeal of 4:4-5; no mark divides them; and the meeting with God announced in 4:12 answers the pilgrimages of 4:4. This is the strongest rival in the chapter. "
      "Rejected, at medium confidence: 4:4-5 is a closed piece in command form with its own closing formula, and 4:6-11 is a recital in statement form built on a refrain that 4:4-5 does not share (MEASURED: the refrain in 4:6, 4:8, 4:9, 4:10, 4:11). The connective of 4:6 shows that the recital was placed after the commands; the parent records that (INFERRED)."),
 signals=["seven commands in 4:4-5","Bethel and Gilgal at 4:4","utterance formula at 4:5","'and I also' at 4:6","refrain begins at 4:6"],
 device=("Gilgal is named in two verses, 4:4 and 5:5, each time with Bethel (MEASURED). "
  "The verb 'sin' in 4:4 shares its root with the noun 'transgressions' that heads the nation strophes ({h 4.4|2:3}; compare {h 1.3|4:5}) (EXTRACTED; the root identification is the writer's reading)."),
 tags=[('4.4','0:3',"commands; onset"),('4.5','6:11',"'for so you love, children of Israel'"),('4.5','11:14',"utterance formula; close"),('4.6','0:2',"'and I also'; next onset")])

# ---------------------------------------------------------------- 18
row(a='4.6',b='4.13',unit_type='judgment_oracle',confidence='medium',parent='PB',frontier=True,
 lit="recital of five unheeded blows with refrain, the 'therefore' of 4:12, and a closing hymnic verse",
 rationale=(
 "Five past blows, one refrain, and the conclusion drawn from them. The refrain, {h 4.6|10:13}, {w 4.6|yet you haven’t returned to me}, closes each strophe: famine (4:6), drought (4:7-8), blight and locust (4:9), plague and sword (4:10), an overthrow like Sodom's (4:11) (MEASURED: the refrain in exactly five verses, 4:6, 4:8, 4:9, 4:10 and 4:11, each time at the end of the verse and each time with the utterance formula). "
 "After the fifth, 4:12 turns from past to future, {hw 4.12|0:4|Therefore I will do this to you, Israel}, and commands {hw 4.12|7:10|prepare to meet your God, Israel.} "
 "4:13 gives the reason and says who that God is. It begins {hw 4.13|0:2|For, behold,} and is made of participles (he who forms, creates, declares, makes, treads) down to the name, {hw 4.13|15:18|Yahweh, the God of Armies, is his name.} (EXTRACTED). "
 "5:1 is the third 'hear this word' (EXTRACTED). "
 "Three decisions are made here. First, the five strophes are not separate units: none has an opening formula of its own, each is one or two verses long, the refrain counts them as a series, and the 'therefore' of 4:12 rests on all five together. That is the difference from the nation strophes, each of which opens with a full messenger formula and carries its own sentence (INFERRED from the forms). "
 "Second, 4:12 stays with the recital in spite of the setuma after 4:11, because a 'therefore' needs its ground (INFERRED). "
 "Third, the hymnic verse 4:13 stays with 4:12: it opens with a causal particle, WEB closes its quotation only after it, and its subject is the God whom 4:12 tells Israel to meet (EXTRACTED for the particle and the punctuation; INFERRED for the attachment)."),
 evidence=[('o','4.6',"'and I also' with the first refrain: onset"),
           ('o','4.9',"third refrain; setuma after the verse, interior"),
           ('o','4.11',"fifth refrain; setuma after the verse, interior"),
           ('o','4.12',"'therefore': the conclusion"),
           ('o','4.13',"'for, behold' and the name formula: close; setuma after the verse"),
           ('w','4.13',"WEB closes the quotation after the name"),
           ('o','5.1',"'hear this word': next onset")],
 alt=("Set 4:13 apart as a hymn fragment of its own. In favour: it is one of three hymnic pieces in the book that end on the name (4:13, 5:8-9, 9:5-6); its participle style differs from everything around it; and it speaks of Yahweh in the third person inside a first-person speech. "
      "Rejected: it begins with 'for' and cannot open a unit; alone it would be a single dependent verse; and the command of 4:12 would lose the reason the text gives it (INFERRED). "
      "A second rival follows the two setuma marks and divides 4:6-9, 4:10-11 and 4:12-13. Rejected: the mark after 4:9 falls between the third and fourth members of one refrain series, and the mark after 4:11 separates a 'therefore' from its ground (EXTRACTED for the positions, INFERRED for the weight). "
      "The rival that joins 4:4-5 to this unit is weighed at that row."),
 signals=["refrain at 4:6, 4:8, 4:9, 4:10, 4:11","'therefore' at 4:12","'for, behold' at 4:13","name formula at 4:13","'hear this word' at 5:1"],
 device=("The address is plural through 4:6-11 and singular in 4:12 ({h 4.12|2:3}, {h 4.12|8:9}; the writer's reading of the suffixes, INFERRED). "
  "4:12 does not say what 'this' is; the announced act is left unnamed ({w 4.12|because I will do this to you}; EXTRACTED). "
  "The three hymnic pieces are treated alike in this draft: none is a row of its own, because each is bound to its place, 4:13 by its opening particle, 5:8-9 by a catchword and by WEB's sentence structure, 9:5-6 by its opening connective. "
  "The name formula stands in four verses: 4:13, 5:8, 5:27 and 9:6 (MEASURED). "
  "The verb 'overthrow' of 4:11 ({h 4.11|0:1}) has the root of 'turn' in 5:7, 5:8, 6:12 and 8:10 (MEASURED: the root in those five verses only)."),
 tags=[('4.6','0:2',"'and I also'; onset"),('4.6','10:13',"refrain with utterance formula"),('4.12','0:4',"'therefore thus I will do to you, Israel'"),('4.12','7:10',"command to be ready to meet God"),('4.13','0:2',"'for, behold'"),('4.13','15:18',"name formula; close"),('5.1','0:3',"next onset")])

# ---------------------------------------------------------------- 19
row(a='5.1',b='5.3',unit_type='lament_qinah',confidence='high',parent='PC',frontier=False,
 lit="summons introducing a dirge over the virgin Israel, with its ground in a messenger saying",
 rationale=(
 "The third 'hear this word' introduces a dirge: {hw 5.1|0:3|Listen to this word}, and the word is called a lament, {h 5.1|7:8}, {w 5.1|which I take up for a lamentation over you, O house of Israel}. "
 "The dirge itself is 5:2, sung over the nation as over a dead young woman: {hw 5.2|0:5|The virgin of Israel has fallen; She shall rise no more.} "
 "5:3 gives the ground under a messenger formula, {hw 5.3|0:5|For the Lord Yahweh says:}: the city that marched out with a thousand keeps a hundred, and the one with a hundred keeps ten (EXTRACTED). "
 "'House of Israel' ends 5:1 and ends 5:3 ({h 5.1|8:10}; {h 5.3|14:16}) and so frames the piece (EXTRACTED; INFERRED as a frame). A setuma follows 5:3 (EXTRACTED). "
 "5:4 turns from lament over the dead to an offer of life, {w 5.4|Seek me, and you will live} (EXTRACTED)."),
 evidence=[('o','5.1',"'hear this word' naming a lament: onset"),
           ('o','5.2',"the dirge"),
           ('o','5.3',"'for' with messenger formula: the ground; setuma after the verse"),
           ('w','5.3',"decimation of the city's levy"),
           ('o','5.4',"command to seek and live: next onset")],
 alt=("End the dirge unit at 5:2 and begin the next at 5:3, since 5:3 and 5:4 both open with 'for' and a messenger formula and could be read as a pair. "
      "Rejected: the setuma stands after 5:3 and not after 5:2; 5:3 explains the fall in military terms and repeats the 'house of Israel' of 5:1, while 5:4 changes to commands (EXTRACTED; INFERRED). "
      "A wider rival takes 5:1-17 as one unit, because the lament returns at 5:16-17 and the pieces between are arranged around the hymn of 5:8-9. The arrangement is noted at the rows concerned; as one row it would put a dirge, two exhortations, an accusation, a hymn and a sentence under a single label (INFERRED)."),
 signals=["'hear this word' at 5:1","'lament' named at 5:1","'house of Israel' at the end of 5:1 and 5:3","messenger formula at 5:3","command to seek at 5:4"],
 device=("'Fallen' and 'rise' return at 8:14 ({w 8.14|they will fall, and never rise up again}) and are reversed at 9:11 ({w 9.11|I will raise up the tent of David who is fallen}) (EXTRACTED). "
  "The word 'lament' of 5:1 stands once more in the book, at 8:10 (MEASURED: 5:1 and 8:10 only)."),
 tags=[('5.1','0:3',"summons; onset"),('5.1','7:8',"'lament'"),('5.2','0:5',"the dirge's first line"),('5.3','0:5',"'for' with messenger formula"),('5.3','14:16',"'for Israel's house'; close"),('5.4','6:8',"'seek me and live'; next unit")])

# ---------------------------------------------------------------- 20
row(a='5.4',b='5.6',unit_type='call_to_repentance',confidence='medium',parent='PC',frontier=True,
 lit="exhortation: seek Yahweh and live, not the shrines",
 rationale=(
 "An exhortation framed by its opening and closing command. Yahweh speaks first, {hw 5.4|6:8|Seek me, and you will live}; then the same is said about him, {hw 5.6|0:3|Seek Yahweh, and you will live} (EXTRACTED). "
 "Between the two stands the prohibition of three shrines, {w 5.5|but don’t seek Bethel, nor enter into Gilgal, and don’t pass to Beersheba}, with its reason in a play on the name Gilgal, {h 5.5|10:13} (EXTRACTED). "
 "5:6 adds the threat that makes the command urgent, a fire in Joseph's house that no one can put out, and the unit ends on the name Bethel, {h 5.6|9:10}, the shrine it began by forbidding (EXTRACTED). "
 "The verb 'seek' stands in four verses of the book, 5:4, 5:5, 5:6 and 5:14 (MEASURED), three of them here. "
 "5:7 leaves the command form. It describes a group, {w 5.7|You who turn justice to wormwood}, and its subject, justice, is that of 5:10-12 and not of the shrines (EXTRACTED; INFERRED for the seam)."),
 evidence=[('o','5.4',"'for' with messenger formula and the first 'seek ... live': onset"),
           ('w','5.5',"three shrines forbidden"),
           ('o','5.6',"second 'seek ... live' and the threat; ends on Bethel: close"),
           ('o','5.7',"plural participle describing a group: next onset"),
           ('o','5.3',"setuma after 5:3: front seam")],
 alt=("Extend the unit to 5:7 (5:4-7), reading the participle of 5:7 as a description of those just named, the house of Joseph or Bethel. In favour: 5:7 has no new addressee and no formula, and no mark divides 5:6 from 5:7 (EXTRACTED). "
      "Rejected: the seek-and-live frame is closed at 5:6; 5:7 opens the subject of perverted justice that 5:10-12 continue; and the last verb of 5:7 is one the writer reads as third person ({h 5.7|5:6}), while 5:4-6 address their hearers directly (INFERRED). "
      "A second rival joins 5:4-6 to 5:1-3 because 5:4 begins with 'for'. Rejected: the setuma after 5:3, and the change from dirge to command (EXTRACTED)."),
 signals=["'seek ... live' at 5:4 and 5:6","three shrines at 5:5","wordplay on Gilgal at 5:5","speaker: first person at 5:4, third at 5:6","participle description from 5:7"],
 device=("Three shrines are forbidden in 5:5 and two return in the reason, in reverse order: Bethel, Gilgal, Beersheba; then Gilgal, Bethel (EXTRACTED). "
  "Beersheba is named in two verses of the book, 5:5 and 8:14 (MEASURED). "
  "The call is taken up again at 5:14-15, which is not adjacent and is a row of its own."),
 tags=[('5.4','0:6',"'for' with messenger formula and addressee; onset"),('5.4','6:8',"'seek me and live'"),('5.5','10:13',"play on the name Gilgal"),('5.6','0:3',"'seek Yahweh and live'"),('5.6','9:10',"'for Bethel'; close"),('5.7','0:1',"participle; next onset")])
