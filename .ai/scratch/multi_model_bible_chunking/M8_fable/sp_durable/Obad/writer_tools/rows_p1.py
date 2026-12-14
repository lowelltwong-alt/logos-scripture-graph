# Obadiah writer (obad_writer_opus_a1): row content (rows 1-6). Executed by rows_data.py.
# ---------------------------------------------------------------- 1
row(a='1.1',b='1.4',unit_type='oracle_against_nations',confidence='medium',parent='PA',frontier=True,
 lit="book title and messenger formula over the opening strophe of the oracle on Edom: the nations summoned against her, and Edom's pride brought down from its heights",
 rationale=(
 "The book opens with a two-word title, {hw 1.1|0:2|The vision of Obadiah.} (EXTRACTED). The verse does not stop there: it goes on with the messenger formula and its object, {hw 1.1|2:6|This is what the Lord Yahweh says about Edom.}, then with a report, {hw 1.1|6:10|We have heard news from Yahweh}, and with the envoy's call to the nations, {hw 1.1|13:17|Arise, and let’s rise up against her in battle.} (EXTRACTED). "
 "Spans are whole verses, so the title cannot be cut away from the poem that begins in the same verse. The choice is between a one-verse unit that would end in the middle of the opening poem and a unit that keeps the title on the strophe it heads; this draft takes the second (INFERRED). "
 "From 1:2 Yahweh speaks to Edom in the first person and addresses Edom in the second person masculine singular: {hw 1.2|0:4|Behold, I have made you small among the nations.} (EXTRACTED; person and number from the OSHB morphology tags of Obad.xml, EXTRACTED). The envoy sent {h 1.1|11:12} and the Edom made small {h 1.2|3:4} stand under the same word, and in WEB the phrase {w 1.2|among the nations} stands in 1:1 and 1:2 only (MEASURED, writer_tools/check_claims.py). "
 "1:3 names the fault and quotes the boast, {hw 1.3|0:3|The pride of your heart has deceived you}, {hw 1.3|9:12|‘Who will bring me down to the ground?’} (EXTRACTED). 1:4 answers the boast with the verb of the boast, {hw 1.4|6:8|I will bring you down from there}: the lemma of that verb stands in 1:3 and 1:4 only (MEASURED from the OSHB lemma attribute). The strophe closes on the utterance formula, {hw 1.4|8:9|says Yahweh.} (EXTRACTED). "
 "WEB opens a quotation at the envoy's call in 1:1 and closes it after the words of 1:4 quoted above, so its quotation marks span 1:1-4 (MEASURED, writer_tools/check_claims.py). "
 "The same sequence stands as one block in Jeremiah: {jw 49.14|I have heard news from Yahweh, and an ambassador is sent among the nations}, then {jw 49.15|I have made you small among the nations}, then Jer 49:16, which ends as Obad 1:4 ends, {jh 49.16|14:17} (EXTRACTED from the raw WEB zip and the pinned OSHB Jer.xml; the consonantal identity of the last three words is MEASURED). The Jeremiah block begins with the report and not with the title or the messenger formula, and it ends on the utterance formula of Obad 1:4 (EXTRACTED). That the two books transmit 1:1-4, from the report on, as one piece is the writer's reading (INFERRED). "
 "The unit ends at 1:4. The next verse begins a new image with a conditional, {hw 1.5|0:2|If thieves came to you}, and WEB opens a new quotation there (EXTRACTED)."),
 evidence=[('o','1.1',"two-word title, messenger formula 'about Edom', report and summons in one verse"),
           ('w','1.1',"WEB opens a quotation at the envoy's call"),
           ('o','1.2',"Yahweh's first-person word to Edom in the second person; 'among the nations' again"),
           ('o','1.3',"the pride and the boast; the verb 'bring down'"),
           ('o','1.4',"the answer with the same verb; utterance formula: close"),
           ('w','1.4',"WEB closes the quotation opened in 1:1"),
           ('w','Jer.49.14',"parallel block Jer 49:14-16 begins with the report"),
           ('o','Jer.49.16',"parallel block ends on the same utterance formula"),
           ('o','1.5',"conditional 'if thieves': next onset")],
 alt=("Set 1:1 apart as the superscription, as the title verses of Joel and Amos were set apart in this lane. In favour: 1:1 names the book's vision and its prophet, and 1:2 brings a new speaker and a new addressee (EXTRACTED). "
      "Rejected: the title of Joel and of Amos filled its verse, while here the title is two of the seventeen space-separated words of the MT line of 1:1 (MEASURED). The rest of the verse is the messenger formula and the first lines of the poem, and Jeremiah has those lines and the wording of Obad 1:2-4 in three consecutive verses, Jer 49:14-16 (EXTRACTED). A one-verse unit would therefore cut the strophe after its first lines and inside WEB's open quotation (EXTRACTED for the punctuation, INFERRED for the weight). "
      "A division inside 1:1, between the title and the oracle, cannot be represented at verse level; this row records it rather than forcing it. "
      "Confidence is medium because the house practice of a separate title row is a defensible rival; the end of the unit at 1:4 is not in doubt."),
 signals=["two-word title at 1:1","messenger formula with 'about Edom' at 1:1","summons of the nations against 'her' at 1:1","second-person singular address to Edom from 1:2","verb of 'bring down': 1:3, 1:4","utterance formula at 1:4 (again only at 1:8)","WEB quotation opened in 1:1, closed in 1:4","parallel block in Jer 49:14-16"],
 device=("Title of the 'vision of N' type, without a date or a father's name (EXTRACTED). The name Obadiah stands in 1:1 only; the name Edom stands in 1:1 and 1:8 only; the name Esau stands in 1:6, 1:8, 1:9, 1:18 (twice), 1:19 and 1:21 (MEASURED, writer_tools/check_claims.py, on the Hebrew consonants). "
  "The summons speaks of Edom as 'her' (the suffix on {h 1.1|15:16} is tagged third person feminine singular, EXTRACTED), and 1:2 turns to 'you' masculine singular (EXTRACTED); the turn marks the passage from report to address inside the strophe, not a seam (INFERRED). "
  "The boast and its answer share the verb 'bring down' and the strophe sets the heights against it: the rock clefts, the eagle and the stars (EXTRACTED). "
  "@@STATS@@"),
 tags=[('1.1','0:2',"title"),('1.1','2:6',"messenger formula with its object"),('1.1','6:10',"the report"),('1.1','13:17',"the envoy's summons"),('1.2','0:4',"Yahweh's address to Edom"),('1.3','9:12',"Edom's boast"),('1.4','6:9',"the answer and the utterance formula; close"),('1.5','0:2',"conditional; next onset")])

# ---------------------------------------------------------------- 2
row(a='1.5',b='1.7',unit_type='oracle_against_nations',confidence='medium',parent='PA',frontier=True,
 lit="oracle against Edom: stripped bare beyond any thief or grape picker, and betrayed by its allies",
 rationale=(
 "Opens with two conditional questions in the second person: {hw 1.5|0:2|If thieves came to you}, {w 1.5|wouldn’t they only steal until they had enough?}, and {hw 1.5|9:12|If grape pickers came to you}, {w 1.5|wouldn’t they leave some gleaning grapes?} (EXTRACTED). "
 "Even a thief and a grape picker leave something; 1:6 says that Esau will keep nothing: {hw 1.6|0:3|How Esau will be ransacked!} and {w 1.6|How his hidden treasures are sought out!} (EXTRACTED for the words; the contrast is the writer's reading, INFERRED). "
 "1:7 names the agents: {w 1.7|All the men of your alliance have brought you on your way, even to the border.}; the men at peace with Edom {hw 1.7|5:6|have deceived you}, and the verse ends on a comment in the third person, {hw 1.7|14:17|There is no understanding in him.} (EXTRACTED). "
 "1:5 and 1:7 address Edom in the second person singular, and 1:6 between them speaks of Esau in the third person (EXTRACTED from the OSHB morphology tags: second-person forms in 1:5 and 1:7, none in 1:6). No verb in 1:5-7 has Yahweh as a first-person subject (MEASURED from the tags: no first-person singular form in 1:5-7). WEB opens a quotation at 1:5 and closes it at the end of 1:7 (MEASURED). "
 "The front seam is the utterance formula that closes 1:4. The end seam: 1:8 opens with a question, the time phrase and the utterance formula, {h 1.8|0:4}, {w 1.8|Won’t I in that day}, and Yahweh is again the first-person subject, {hw 1.8|4:7|destroy the wise men out of Edom} (EXTRACTED). WEB begins a paragraph and a new quotation at 1:8 (EXTRACTED)."),
 evidence=[('o','1.5',"two conditional questions in the second person: onset"),
           ('o','1.6',"exclamation over Esau in the third person"),
           ('o','1.7',"the allies' betrayal; 'no understanding in him': close"),
           ('w','1.7',"WEB closes the quotation opened in 1:5"),
           ('o','1.8',"question, 'in that day' and utterance formula; first-person verb of Yahweh: next onset"),
           ('w','1.8',"WEB paragraph and new quotation"),
           ('w','Jer.49.9',"the two images of 1:5, in the other order, five verses before the block parallel to 1:1-4")],
 alt=("Carry the unit on through 1:8-9. In favour: the last clause of 1:7 and the first line of 1:8 share the word 'understanding', {h 1.7|15:16} and {h 1.8|7:8}, and that word stands in 1:7 and 1:8 only (MEASURED); 1:8-9 goes on with Edom's ruin (INFERRED). "
      "Rejected: 1:8 has an onset of its own (question, 'in that day', utterance formula) and puts Yahweh back as the subject of the first-person verb, which 1:5-7 lacks (EXTRACTED); the shared word is a catchword across the seam, disclosed here (INFERRED). "
      "A second rival joins 1:5-7 to 1:1-4 as one oracle on Edom's fall. Rejected: 1:4 closes on the utterance formula, WEB closes its quotation there, and in Jeremiah the images of 1:5 stand at Jer 49:9, apart from the block that parallels 1:1-4 (EXTRACTED: {jw 49.9|If grape gatherers came to you}). "
      "A third rival takes 1:5-6 apart from 1:7. Rejected: 1:7 continues the second-person address of 1:5, and its 'have deceived you' takes up the verb of 1:3 (the hiphil of that root stands in 1:3 and 1:7 only, MEASURED); alone it would have no opening of its own (INFERRED)."),
 signals=["conditional questions at 1:5","exclamation over Esau at 1:6","second-person singular address in 1:5 and 1:7, none in 1:6","no first-person form of Yahweh in 1:5-7","'deceived': 1:3, 1:7","'understanding': 1:7, 1:8","WEB quotation opened in 1:5, closed in 1:7"],
 device=("Two images of what is left behind (thieves who take only what they need, grape pickers who leave gleanings) set against total loss (EXTRACTED for the images, INFERRED for the contrast). "
  "The pronouns of 1:5 shift: {h 1.5|1:2} has a masculine suffix and {h 1.5|11:12} a feminine one (EXTRACTED from the OSHB morphology tags, Sp2ms and Sp2fs); no boundary rests on it. "
  "Jer 49:9 gives the grape gatherers before the thieves and Obad 1:5 the thieves before the grape pickers (MEASURED on the WEB wording of both verses). "
  "The deception by the allies in 1:7 takes up the deception by pride in 1:3, and the closing 'no understanding' prepares the destruction of understanding in 1:8 (EXTRACTED for the words, INFERRED for the design)."),
 tags=[('1.5','0:2',"first conditional; onset"),('1.5','9:12',"second conditional"),('1.6','0:3',"exclamation over Esau"),('1.7','5:6',"the allies have deceived you"),('1.7','14:17',"no understanding in him; close"),('1.8','0:4',"question, time phrase and utterance formula; next onset")])

# ---------------------------------------------------------------- 3
row(a='1.8',b='1.9',unit_type='oracle_against_nations',confidence='medium',parent='PA',frontier=True,
 lit="oracle against Edom for 'that day': the wise destroyed and the warriors of Teman dismayed",
 rationale=(
 "Opens with a rhetorical question that carries the time phrase and the utterance formula, {h 1.8|0:4}, {w 1.8|Won’t I in that day}, and puts Yahweh back as the subject of a first-person verb: {hw 1.8|4:7|destroy the wise men out of Edom}, {hw 1.8|7:10|and understanding out of the mountain of Esau?} (EXTRACTED). "
 "1:9 completes the pair with the warriors: {hw 1.9|0:3|Your mighty men, Teman, will be dismayed}, and the result, {hw 1.9|3:8|to the end that everyone may be cut off from the mountain of Esau by slaughter.} (EXTRACTED). The wise and the mighty, and the same Hebrew phrase at the end of 1:8 and inside 1:9, {h 1.8|8:10} and {h 1.9|5:7}, bind the two verses (EXTRACTED for the words, INFERRED for the pairing). "
 "The unit announces Edom's fall and gives no ground for it. The end seam: 1:10 opens with a causal phrase that names a wrong for the first time, {hw 1.10|0:3|For the violence done to your brother Jacob} (EXTRACTED). No verse before 1:10 names Jacob, Judah, Jerusalem or Israel (MEASURED: Jacob in 1:10, 1:17, 1:18; Judah in 1:12; Jerusalem in 1:11, 1:20; Israel in 1:20). The front seam is WEB's paragraph opening and new quotation at 1:8, and the closing comment of 1:7 (EXTRACTED). "
 "WEB's quotation opened at 1:8 is still open at the end of 1:9; it runs to 1:18 (MEASURED). The cut divides one long speech of Yahweh between sayings, at the end of a WEB sentence and at a verse-end sign in the MT line (EXTRACTED), not a quotation from its introduction."),
 evidence=[('o','1.8',"question, 'in that day', utterance formula; first-person verb of Yahweh: onset"),
           ('w','1.8',"WEB paragraph and new quotation"),
           ('o','1.9',"warriors of Teman dismayed; everyone cut off 'by slaughter': close"),
           ('w','1.9',"WEB sentence ends; WEB quotation stays open"),
           ('o','1.10',"causal phrase: the violence to 'your brother Jacob': next onset")],
 alt=("Run the unit to 1:10. This is the strongest rival. In favour: 1:10 ends with the sentence {hw 1.10|5:7|and you will be cut off forever.}, which takes up the 'cut off' of 1:9; the verb with that lemma stands in 1:9, 1:10 and 1:14 only (MEASURED from the OSHB lemma attribute). 1:8-10 would then run from Edom's ruin to its final verdict (INFERRED). "
      "Rejected: the verdict of 1:10 comes with its ground, and the ground is what 1:11-14 unfolds: 'your brother' stands in 1:10 and 1:12 only (MEASURED), and the 'cut off' of 1:10 is answered in 1:14 by Edom's own deed, {w 1.14|to cut off those of his who escape} (EXTRACTED). 1:10 therefore heads the indictment, and the verb it shares with 1:9 is a link across the seam (INFERRED). "
      "A second rival keeps the last word of 1:9, {h 1.9|7:8} ('by slaughter'), with 1:10 ('because of slaughter, because of violence'). The MT line places it before the verse-end sign of 1:9 (EXTRACTED); the ancient versions are not staged in this evidence, so how they divide is UNAVAILABLE here. Even read with 1:10, the word would move the seam inside 1:9, not to another verse (INFERRED)."),
 signals=["'in that day' with the utterance formula at 1:8","first-person verb of Yahweh at 1:8","'mountain of Esau': 1:8, 1:9 (again 1:19, 1:21)","Teman at 1:9 only","'cut off': 1:9, 1:10, 1:14","first naming of Jacob at 1:10","WEB quotation open at the end of 1:9 (opened in 1:8, closed in 1:18)"],
 device=("Wisdom and strength as the two things taken from Edom (EXTRACTED for the words, INFERRED for the pairing). 'That day' here is a day of Edom's ruin still to come; in 1:11-14 the word 'day' turns to the day of Jerusalem's disaster, and in 1:15 to the day of Yahweh (EXTRACTED for the words: the word 'day' stands in 1:8 once, in 1:11-14 ten times and in 1:15 once, MEASURED on the Hebrew consonants). "
  "Whether {h 1.9|7:8} closes 1:9 or opens the clause of 1:10 is a question of colon division that this evidence cannot settle (UNAVAILABLE: no ancient version is staged); the row follows the MT verse division and rests no boundary on the question."),
 tags=[('1.8','0:4',"question, time phrase and utterance formula; onset"),('1.8','4:7',"first-person verb: destroy the wise"),('1.9','0:3',"warriors of Teman dismayed"),('1.9','3:8',"everyone cut off 'by slaughter'; close"),('1.10','0:3',"causal phrase; next onset")])

# ---------------------------------------------------------------- 4
row(a='1.10',b='1.14',unit_type='judgment_oracle',confidence='medium',parent='PA',frontier=True,
 lit="indictment of Edom for the day of Jerusalem's disaster: the charge of violence against the brother, the recollection of that day, and eight prohibitions",
 rationale=(
 "Opens with the charge, set before its verb: {hw 1.10|0:3|For the violence done to your brother Jacob}, and the sentence, {hw 1.10|3:7|shame will cover you, and you will be cut off forever.} (EXTRACTED). "
 "1:11 recalls the day of the wrong: {hw 1.11|0:3|In the day that you stood on the other side}, the day when strangers took his wealth {w 1.11|and cast lots for Jerusalem}, and it ends {hw 1.11|13:16|even you were like one of them.} (EXTRACTED). "
 "1:12-14 is a series of eight prohibitions. Each has the negative particle with a verb that the OSHB morphology tags as jussive; there are eight such particles and eight jussive tags in the book, all in 1:12-14 (three, three and two) (MEASURED from the OSHB lemma and morphology attributes). The series begins {hw 1.12|0:2|But don’t look down on your brother in the day of his disaster} and ends {hw 1.14|4:8|Don’t deliver up those of his who remain in the day of distress.} (EXTRACTED). "
 "The phrase for 'day of distress' stands in two verses of the book, at the end of 1:12 and at the end of 1:14 (MEASURED), and so frames the prohibitions (INFERRED); the word 'day' stands ten times in 1:11-14 (MEASURED). "
 "The last prohibition, {hw 1.14|2:4|to cut off those of his who escape}, uses the verb of Edom's own sentence in 1:10 (the lemma of 'cut off' stands in 1:9, 1:10 and 1:14 only, MEASURED): the deed is named in the terms of the penalty (INFERRED). "
 "The end seam: 1:15 has no prohibition and no jussive (MEASURED); it opens with a causal particle and announces another day, {hw 1.15|0:3|For the day of Yahweh is near all the nations!} (EXTRACTED). The front seam is the close of 1:9 (row 3). "
 "WEB's quotation opened at 1:8 is still open at the end of 1:14 (MEASURED); the cut falls between two sayings of one speech, at the end of a WEB sentence."),
 evidence=[('o','1.10',"causal phrase: the violence to 'your brother Jacob'; sentence: onset"),
           ('o','1.11',"'in the day': the recollection of Jerusalem's disaster"),
           ('o','1.12',"first prohibitions; 'day of distress' ends the verse"),
           ('o','1.13',"three prohibitions; 'my people' (first-person suffix)"),
           ('o','1.14',"last two prohibitions; 'day of distress' ends the verse: close"),
           ('o','1.15',"causal particle; the day of Yahweh announced: next onset")],
 alt=("End the unit at 1:15. In favour: 1:15 opens with a causal particle that can give the ground of the prohibitions, and its second half still speaks to Edom in the singular with the sentence that fits the crimes, {hw 1.15|3:7|As you have done, it will be done to you.} (EXTRACTED; second-person singular forms tagged in 1:15, EXTRACTED). "
      "Rejected: 1:15 is one verse and cannot be divided here; its first clause brings in the day of Yahweh and 'all the nations', which 1:16 takes up ('all the nations' stands in 1:15 and 1:16 only, MEASURED), and its 'as you have done' is matched by 1:16's {w 1.16|For as you have drunk on my holy mountain} (the word 'as' stands in 1:15 and 1:16 only, MEASURED). The frame 'day of distress' has already closed the prohibitions at 1:14 (MEASURED for the phrase, INFERRED for the frame). "
      "A second rival begins the indictment at 1:11 and keeps 1:10 with 1:8-9 (weighed at row 3)."),
 signals=["causal phrase naming the wrong at 1:10","first naming of Jacob at 1:10","'your brother': 1:10, 1:12","'day' ten times in 1:11-14","eight prohibitions with jussive in 1:12-14","'day of distress' ends 1:12 and 1:14","'cut off': 1:9, 1:10, 1:14","ketiv/qere at 1:11","WEB quotation open at the end of 1:14 (opened in 1:8, closed in 1:18)"],
 device=("Ketiv/qere (EXTRACTED from the pinned OSHB Obad.xml, the one ketiv/qere site of the book, MEASURED): at 1:11 the running text has the ketiv {h 1.11|9:10}, tagged as a singular noun ('his gate'), and the note gives the qere @@QERE@@, tagged as a plural ('his gates'). WEB's {w 1.11|and foreigners entered into his gates} has the plural of the qere (EXTRACTED). No boundary rests on the site. "
  "In 1:13 the third prohibition, {h 1.13|9:10}, is tagged second person feminine plural in a series otherwise tagged masculine singular (EXTRACTED from the morphology tags); no boundary rests on it. "
  "'My people' in 1:13 has a first-person suffix (EXTRACTED); that it makes Yahweh the speaker of the prohibitions is the writer's reading (INFERRED). The phrase 'even you' stands in 1:11 and 1:13 only (MEASURED). "
  "The escaped and the survivors of 1:14 return reversed in the next unit: escape on Mount Zion in 1:17 and no survivor for the house of Esau in 1:18 (the two Hebrew words stand in 1:14, 1:17 and 1:14, 1:18 only, MEASURED)."),
 tags=[('1.10','0:3',"causal phrase: the violence to the brother; onset"),('1.10','5:7',"cut off forever"),('1.11','0:3',"in the day you stood aloof"),('1.11','9:10',"ketiv (running text)"),('1.12','0:2',"first prohibition"),('1.12','10:12',"frame: day of distress"),('1.14','2:4',"to cut off his escaped"),('1.14','6:8',"frame: day of distress; close"),('1.15','0:3',"day of Yahweh on all the nations; next onset")])

# ---------------------------------------------------------------- 5
row(a='1.15',b='1.18',unit_type='oracle_against_nations',confidence='medium',parent='PB',frontier=True,
 lit="day-of-Yahweh oracle: retribution on Edom and on all the nations, escape on Mount Zion, and the house of Jacob as fire to the stubble of Esau",
 rationale=(
 "Opens with the announcement of the day: {hw 1.15|0:3|For the day of Yahweh is near all the nations!} The phrase 'day of Yahweh' stands in 1:15 only (MEASURED). The verse then turns to Edom with the rule of the day, {hw 1.15|3:7|As you have done, it will be done to you.}, {hw 1.15|7:10|Your deeds will return upon your own head.} (EXTRACTED). "
 "1:16 widens the rule to the nations with the same 'as ... so': {hw 1.16|0:5|For as you have drunk on my holy mountain}, {hw 1.16|5:8|so all the nations will drink continually.}, ending {hw 1.16|10:13|and will be as though they had not been.} (EXTRACTED). The verb 'you have drunk' is tagged second person masculine plural; second-person plural forms stand only at 1:1 (an imperative to the nations) and 1:16 (MEASURED from the morphology tags). "
 "1:17 sets Zion against the nations: {hw 1.17|0:6|But in Mount Zion, there will be those who escape, and it will be holy.}, and {w 1.17|The house of Jacob will possess their possessions.} (EXTRACTED). The holy mountain of 1:16 and the holiness of Mount Zion in 1:17 share one root, which stands in 1:16 and 1:17 only (MEASURED); the drinking of the nations and the escape on Zion form one antithesis (INFERRED). "
 "1:18 turns the antithesis on Esau: {w 1.18|The house of Jacob will be a fire, the house of Joseph a flame, and the house of Esau for stubble.}, {hw 1.18|12:16|There will not be any remaining to the house of Esau.} (EXTRACTED). The unit closes on {hw 1.18|16:19|Indeed, Yahweh has spoken.}, a formula that stands in 1:18 only (MEASURED), and WEB closes there the quotation it opened at 1:8 (MEASURED). "
 "The front seam is the frame that closes the prohibitions at 1:14 (row 4). The end seam: 1:19 begins a WEB paragraph and opens with the verb 'possess' and a list of regions, {hw 1.19|0:4|Those of the South will possess the mountain of Esau} (EXTRACTED)."),
 evidence=[('o','1.15',"day of Yahweh announced over the nations; the rule 'as you have done': onset"),
           ('o','1.16',"'as you have drunk ... so the nations will drink'"),
           ('o','1.17',"'but in Mount Zion': escape and holiness"),
           ('o','1.18',"fire and stubble; no survivor for Esau; 'for Yahweh has spoken': close"),
           ('w','1.18',"WEB closes the quotation opened in 1:8"),
           ('w','1.19',"WEB paragraph; list of regions to be possessed: next onset")],
 alt=("Divide at 1:16/1:17: 1:15-16 as the day on the nations and 1:17-18 (or 1:17-21) as the deliverance of Zion. This is the strongest rival. In favour: the second-person address of the book ends at 1:16 and no verse of 1:17-21 has a second-person form (MEASURED from the morphology tags); 1:16 ends on the nations' extinction and 1:17 turns to Zion (EXTRACTED). "
      "Rejected: 1:17 opens with a conjunction and the contrast 'but in Mount Zion', which defines itself against the holy mountain of 1:16, so the cut would separate an antithesis from its foil (INFERRED); and 1:17 has no formula of its own, while 1:18 ends on 'for Yahweh has spoken', which stands in 1:18 only (MEASURED). The change of person is disclosed here as an interior turn, from address to announcement. "
      "A second rival ends the indictment at 1:15 (weighed at row 4). A third keeps 1:15-21 as one unit; it is rejected because the closing formula of 1:18 and WEB's paragraph at 1:19 mark a seam that the list of 1:19-21 does not cross (EXTRACTED for the marks, INFERRED for the weight)."),
 signals=["'day of Yahweh' at 1:15 only","'all the nations': 1:15, 1:16","'as ... so': 1:15, 1:16","second-person plural perfect at 1:16","no second-person form in 1:17-21","'holy': 1:16, 1:17","escape and survivor words reversed from 1:14 at 1:17 and 1:18","'for Yahweh has spoken' at 1:18 only","WEB quotation opened in 1:8 closed in 1:18"],
 device=("Who 'you' plural is in 1:16, Edom with its allies or Judah, is not decided here, and no boundary rests on it (INFERRED). In 1:15 the suffix of {h 1.15|6:7} is tagged feminine singular, while the other second-person forms of the verse are tagged masculine singular (EXTRACTED from the morphology tags); the second suffix of 1:5 is tagged the same way (EXTRACTED). No boundary rests on it. "
  "The reversal of 1:14: the escaped whom Edom cut off at the crossroads become 'those who escape' on Mount Zion, and the survivors Edom handed over are answered by 'no survivor' for the house of Esau (EXTRACTED for the words, INFERRED for the design). "
  "Jacob and Joseph together (1:18) name the whole people (INFERRED); Joseph stands in 1:18 only (MEASURED)."),
 tags=[('1.15','0:3',"day of Yahweh on all the nations; onset"),('1.15','3:7',"talion: as you have done"),('1.16','0:5',"as you have drunk ... my holy mountain"),('1.17','0:4',"but on Mount Zion: escape"),('1.18','12:16',"no survivor for the house of Esau"),('1.18','16:19',"for Yahweh has spoken; close")])

# ---------------------------------------------------------------- 6
row(a='1.19',b='1.21',unit_type='salvation_oracle',confidence='high',parent='PB',frontier=True,
 lit="promise of the land repossessed, region by region, and of Yahweh's kingship over Mount Zion and the mountain of Esau",
 rationale=(
 "Opens with the verb of possession and a list of regions and their new holders: {hw 1.19|0:4|Those of the South will possess the mountain of Esau}, the lowland, the Philistines; then the fields of Ephraim and Samaria; and {w 1.19|Benjamin will possess Gilead.} (EXTRACTED). "
 "1:20 adds the exiles, of Israel as far as Zarephath and of Jerusalem {w 1.20|who are in Sepharad}, who {hw 1.20|10:14|will possess the cities of the Negev.} (EXTRACTED). The verb 'possess' stands in 1:17, 1:19 (twice) and 1:20, and 1:17 also has the noun 'possessions' of the same root (MEASURED from the OSHB lemma attribute); the list spells out the 'possessions' of 1:17 (INFERRED). "
 "1:21 ends the unit and the book: {hw 1.21|0:4|Saviors will go up on Mount Zion}, {h 1.21|4:7}, to judge the mountain of Esau, {hw 1.21|7:10|and the kingdom will be Yahweh’s.} (EXTRACTED). 1:19 and 1:21 open with the same verb form, a conjunction with a perfect tagged as consecutive (EXTRACTED from the morphology tags), which ties the last verse to the list (INFERRED). "
 "The whole unit is in the third person; no first- or second-person form stands in 1:19-21 (MEASURED from the morphology tags). The front seam is the closing formula of 1:18, {h 1.18|16:19}, after which WEB closes its quotation and begins a new paragraph at 1:19 (EXTRACTED). The end is the end of the book."),
 evidence=[('o','1.18',"'for Yahweh has spoken': the formula that closes the previous unit"),
           ('w','1.19',"WEB paragraph; 'will possess': onset"),
           ('o','1.19',"list of regions and holders"),
           ('o','1.20',"the exiles take the Negev cities"),
           ('o','1.21',"saviors on Mount Zion; the kingdom Yahweh's: close and book end")],
 alt=("Read 1:17-21 as one unit on Zion restored. In favour: Mount Zion stands in 1:17 and 1:21 only (MEASURED) and so frames 1:17-21, and the root 'possess' joins 1:17 to 1:19-20 (MEASURED). "
      "Rejected: 1:18 closes with the one formula of its kind in the book and WEB closes its quotation there (MEASURED), and 1:17-18 belongs with 1:15-16 as the antithesis of the nations and Zion (row 5). The frame of 'Mount Zion' and the root 'possess' are links across the seam, disclosed here (INFERRED). "
      "A second rival sets 1:21 apart as the book's closing word on the kingdom. Rejected: 1:21 begins with the same consecutive form as 1:19 and takes up its object, the mountain of Esau, {h 1.21|5:7} (EXTRACTED); a one-verse unit would cut the promise from its list (INFERRED)."),
 signals=["'possess' at 1:17, 1:19, 1:20","list of regions in 1:19-20","'Negev': 1:19, 1:20","Mount Zion: 1:17, 1:21","'mountain of Esau': 1:19, 1:21 (also 1:8, 1:9)","consecutive-perfect openings at 1:19 and 1:21","no second-person form in 1:19-21","book end at 1:21"],
 device=("Place names of 1:19-20, from the Negev to Gilead and from Zarephath to Sepharad, map the land's repossession (EXTRACTED for the names). "
  "The mountain of Esau of 1:8-9 returns in 1:19 and 1:21; in 1:21 WEB has the plural {w 1.21|the mountains of Esau} where the Hebrew has the singular, {h 1.21|5:7} (EXTRACTED). "
  "The book ends on Yahweh's kingship (EXTRACTED)."),
 tags=[('1.19','0:4',"the South takes Esau's mountain; onset"),('1.20','10:14',"the exiles take the Negev cities"),('1.21','0:4',"saviors on Mount Zion"),('1.21','7:10',"the kingdom Yahweh's; close and book end")])
