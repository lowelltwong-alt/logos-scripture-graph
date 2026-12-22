# Zephaniah writer (zeph_writer_a1): row content, rows 1-5 (1:1-1:18). Executed by rows_data.py.
# ---------------------------------------------------------------- 1
row(a='1.1',b='1.1',unit_type='superscription',confidence='high',parent='PA',
 lit="book title: the word of Yahweh, the prophet with a descent of four generations, and the reign in which the word came",
 rationale=(
 "The verse is a title and nothing else. It names the word and its receiver: {hw 1.1|0:5|Yahweh’s word which came to Zephaniah} (EXTRACTED). It then gives a descent of four generations and a date by a reign, and WEB sets all of it as one sentence that ends in a full stop (EXTRACTED, MEASURED). "
 "The title speaks about the prophet in the third person. Its one verb is a third-person perfect, and no first-person or second-person form stands in it (MEASURED from the OSHB morphology tags). The prophet's name stands here and nowhere else in the book (lemma 6846, MEASURED, writer_tools/check_claims.py). "
 "The next verse is speech of another kind. Yahweh speaks in the first person, and the verse closes with the utterance formula: {hw 1.2|0:7|I will utterly sweep away everything from the surface of the earth, says Yahweh.} (EXTRACTED). The first first-person form of the book stands in 1:2 (MEASURED). "
 "WEB sets the title apart: it opens a paragraph before 1:1 and the next one before 1:2 (EXTRACTED from the layout column; reported, not followed). No Hebrew paragraph mark follows 1:1 (EXTRACTED)."),
 evidence=[('o','1.1',"title: relative clause in the third person; one verb, a 3ms perfect; no first or second person"),
           ('w','1.1',"one sentence, ending in a full stop; a paragraph of its own"),
           ('o','1.2',"speech onset: first-person verb, utterance formula at the verse end"),
           ('w','1.2',"paragraph opening; one sentence")],
 alt=("Keep 1:1 with 1:2-6 as the heading of the first speech. In favour: no Hebrew mark follows 1:1, and one verse is short for a unit (EXTRACTED for the mark, INFERRED for the weight). "
      "Rejected: the title speaks about the word and 1:2 is the word itself, spoken by Yahweh; the title covers the whole book and not its first speech only; and it is complete in itself, {h 1.1|0:5} with its date (INFERRED). WEB gives it a paragraph of its own (EXTRACTED). A title that fills its verse was set apart in Hosea, Joel, Amos, Micah, Nahum and Habakkuk in this lane (REPORTED from those books' rows; the first span of each is its 1:1, MEASURED by writer_tools/check_claims.py). "
      "No serious rival remains: the one question is whether a one-verse title is a unit, and the lane's practice answers it."),
 signals=["title clause in the third person at 1:1","one verb in 1:1, a 3ms perfect","no first- or second-person form in 1:1","prophet's name at 1:1 only","first first-person form of the book in 1:2","utterance formula at the end of 1:2","WEB sets 1:1 as a paragraph of its own"],
 device=("Heading of the type 'the word of Yahweh which came to' a prophet (INFERRED). The descent has four fathers, and the word 'son' stands five times in the verse, four for the prophet's line and one for the king's (lemma 1121, MEASURED). The last father named is Hezekiah; the verse does not call him a king, and this row makes no claim about who he was (EXTRACTED for the wording). "
  "The first father's name, {h 1.1|5:6}, is one of three related words in the book: the name here (lemma 3570), the people addressed at 2:12 (lemma 3569) and the land at 3:10 (lemma 3568), each standing once (MEASURED). "
  "The utterance formula (lemma 5002) stands five times in the book, at 1:2, 1:3, 1:10, 2:9 and 3:8; the book's last two words are a different formula, with the verb 'say' (lemma 559): {hw 3.20|17:19|says Yahweh.} (MEASURED, EXTRACTED). The messenger formula adverb (lemma 3541) does not occur (MEASURED). "
  "The book has two ketiv/qere sites, at 2:7 and 2:9 (MEASURED from the OSHB notes; the written form is the one in the running text). "
  "@@STATS@@"),
 tags=[('1.1','0:5',"heading: the word of Yahweh and its receiver"),('1.1','5:6',"first father's name, lemma 3570"),('1.1','9:14',"date by the reign of Josiah"),('1.2','0:7',"first speech, whole verse")])
# ---------------------------------------------------------------- 2
row(a='1.2',b='1.6',unit_type='judgment_oracle',confidence='medium',parent='PA',
 lit="first-person announcement by Yahweh: everything swept from the face of the ground, then the hand stretched out against Judah and Jerusalem and a list of those to be cut off",
 rationale=(
 "The unit is one speech of Yahweh in the first person. It opens without a conjunction: {hw 1.2|0:7|I will utterly sweep away everything from the surface of the earth, says Yahweh.} (EXTRACTED). 1:3 spells this out by classes of living things and ends as 1:2 ends. The words {hw 1.2|3:6|from the surface of the earth} return as {hw 1.3|11:14|from the surface of the earth}, and the utterance formula closes both verses (EXTRACTED; the noun of the phrase, lemma 127, stands in 1:2 and 1:3 only, MEASURED). "
 "1:4 goes on with a conjunction and narrows the aim: {hw 1.4|0:3|I will stretch out my hand against Judah} (EXTRACTED). The verb that closes the sweep in 1:3 is the verb that opens the list in 1:4, in the same form: {hw 1.3|9:11|I will cut off man} and {hw 1.4|6:7|I will cut off} (EXTRACTED; the two words are identical in consonants and vowel points, MEASURED). "
 "From there to the end of 1:6 runs one list of objects. Each of 1:5 and 1:6 begins with the conjunction and the object marker, and WEB carries one sentence from the second sentence of 1:4 to the end of 1:6: 1:4 and 1:5 end with commas and 1:6 with a full stop (MEASURED). The list ends with {hw 1.6|3:8|and those who haven’t sought Yahweh nor inquired after him.} (EXTRACTED). So no seam can fall after 1:4 or 1:5 (INFERRED). "
 "First-person forms stand in 1:2 (one), 1:3 (three) and 1:4 (three); 1:5 and 1:6 have none, being the objects of the verb of 1:4 (MEASURED). "
 "1:7 begins differently. It opens with an interjection and speaks of Yahweh in the third person: {hw 1.7|0:4|Be silent at the presence of the Lord Yahweh} (EXTRACTED). Its two finite verbs are third-person perfects, and Yahweh is the subject named (MEASURED). The word 'day' (lemma 3117) does not stand in 1:2-6; it stands in every verse from 1:7 to 1:10 (MEASURED). WEB opens a paragraph before 1:7 (EXTRACTED; reported, not followed). No Hebrew mark follows 1:6, so the end seam rests on the change of form and of theme and not on a mark (EXTRACTED, INFERRED)."),
 evidence=[('o','1.2',"onset: no conjunction; first-person verb; utterance formula at the verse end"),
           ('o','1.3',"three first-person verbs; the phrase and the formula of 1:2 return at the verse end"),
           ('o','1.4',"conjunction and first-person verb; the verb of 1:3 repeated; the list of objects begins"),
           ('w','1.4',"ends with a comma: the sentence runs on"),
           ('w','1.5',"ends with a comma: the sentence runs on"),
           ('w','1.6',"the sentence ends with a full stop"),
           ('o','1.7',"next onset: interjection; Yahweh in the third person; 'day' and 'sacrifice'"),
           ('w','1.7',"paragraph opening")],
 alt=("Two rivals. (a) Divide after 1:3 and read 1:2-3 (all living things) and 1:4-6 (Judah and Jerusalem) as two units. In favour: 1:2 and 1:3 are closed by the same phrase and the same formula, which frames them, and the scope changes from everything on the ground to one kingdom (EXTRACTED, INFERRED). "
      "Rejected, on a weighing: 1:4 begins with a conjunction and a perfect that continues the chain of 1:3 (MEASURED); the closing verb of 1:3 and the list verb of 1:4 are one form, {h 1.4|6:7}, so the saying against Judah is tied to the sweep by its own wording (EXTRACTED); and a first unit of two verses would name no people, while the people named in 1:4 are the point at which the sweep arrives (INFERRED). The frame of 1:2-3 is real and is recorded here as an inner division. "
      "(b) Carry the unit on through 1:7, as a closing call for silence. Rejected: 1:7 brings in the day of Yahweh and the sacrifice, and 1:8 takes up both (lemma 2077 stands at 1:7 and 1:8 only, MEASURED). "
      "Rival (a) is serious; confidence is medium."),
 signals=["first-person verbs in 1:2, 1:3 and 1:4","utterance formula at the end of 1:2 and of 1:3","lemma 127 in 1:2 and 1:3 only","same verb form at 1:3 and 1:4","conjunction at the head of 1:4, 1:5 and 1:6","WEB sentence runs from 1:4 to the end of 1:6","interjection at the head of 1:7","lemma 3117 absent from 1:2-6","no Hebrew mark after 1:6"],
 device=("The classes of 1:3 are named in the order man, animal, birds, fish (EXTRACTED); that this runs against the order of making in the creation account is an observation of this row (INFERRED). "
  "The opening pair {h 1.2|0:2} plays on two like-sounding words. OSHB tags the first under lemma 622 as an infinitive absolute and the second under lemma 5486 as a first-person imperfect; the same written word at the head of 1:3, {h 1.3|0:1}, is tagged under lemma 622 (MEASURED; the two tags for one written form are reported as they stand). Lemma 622 returns at 3:8 and 3:18 (MEASURED). "
  "The last name of 1:5 is printed by WEB as a name, {w 1.5|Malcam}; OSHB tags the word {h 1.5|8:9} as a common noun with a third-person plural suffix (EXTRACTED, MEASURED). "
  "Two words of this unit return later with a changed sense. The verb 'seek' (lemma 1245) stands at 1:6, of those who have not sought, and three times in 2:3, as a command, and nowhere else (MEASURED). The noun 'remnant' of 1:4 (lemma 7605, here only) has a related noun at 2:7, 2:9 and 3:13 (lemma 7611) and a related verb at 3:12 (lemma 7604) (MEASURED). "
  "The stretched-out hand (lemma 5186) stands at 1:4 against Judah and at 2:13 against the north, and nowhere else (MEASURED)."),
 tags=[('1.2','0:2',"opening word pair, lemmas 622 and 5486 in the OSHB tags"),('1.2','3:6',"frame phrase"),('1.3','11:14',"frame phrase repeated"),('1.3','9:11',"closing verb of the sweep"),('1.4','0:3',"the hand against Judah"),('1.4','6:7',"the verb of 1:3 repeated"),('1.6','3:8',"end of the list")])
# ---------------------------------------------------------------- 3
row(a='1.7',b='1.9',unit_type='judgment_oracle',confidence='medium',parent='PA',
 lit="call for silence before Yahweh, whose day is a sacrifice with consecrated guests, and two first-person announcements of punishment on the court and its retainers",
 rationale=(
 "The unit opens with a call for silence and its reasons: {hw 1.7|0:4|Be silent at the presence of the Lord Yahweh}, then {hw 1.7|4:8|for the day of Yahweh is at hand.} and {hw 1.7|8:11|For Yahweh has prepared a sacrifice.} (EXTRACTED). "
 "1:8 takes up the image at once and dates what follows by it: {hw 1.8|0:4|It will happen in the day of Yahweh’s sacrifice} (EXTRACTED; the noun for sacrifice, lemma 2077, stands at 1:7 and 1:8 only, MEASURED). Two announcements follow with one verb in one form, {hw 1.8|4:5|I will punish} and {hw 1.9|0:1|I will punish}, first against the princes and the king's sons, then against those who fill their master's house with violence (EXTRACTED). The second is dated {hw 1.9|4:6|In that day} (EXTRACTED). "
 "The speaker's person changes inside the unit: 1:7 speaks of Yahweh in the third person, and 1:8 and 1:9 have a first-person verb each (MEASURED). This is not treated as a seam, because 1:8 depends on 1:7 for its image and itself names Yahweh in the third person beside its first-person verb (EXTRACTED, INFERRED). "
 "1:9 ends a WEB sentence with a full stop, and a setuma follows it, the first paragraph mark of the book (MEASURED, EXTRACTED). 1:10 then begins again with a date and the utterance formula, {hw 1.10|0:4|In that day, says Yahweh, there will be}, and turns from the court to the quarters of the city (EXTRACTED). WEB opens a paragraph before 1:10 (EXTRACTED; reported, not followed). "
 "The front seam has no Hebrew mark; it rests on the interjection, the change to the third person and the new theme of the day (INFERRED)."),
 evidence=[('o','1.7',"onset: interjection, two reason clauses; Yahweh in the third person"),
           ('w','1.7',"paragraph opening; three sentences"),
           ('o','1.8',"the sacrifice of 1:7 taken up; first-person verb of punishing"),
           ('o','1.9',"the same verb form at the verse head; 'in that day'; setuma after the verse"),
           ('w','1.9',"one sentence, ending in a full stop"),
           ('o','1.10',"next onset: date and utterance formula"),
           ('w','1.10',"paragraph opening")],
 alt=("Two rivals. (a) Read 1:7-13 as one unit. In favour: the verb of punishing (lemma 6485) stands three times in the first person, at 1:8, 1:9 and 1:12, and binds the verses; 1:8, 1:10 and 1:12 all open with the same verb of happening and a date (MEASURED, EXTRACTED). "
      "Rejected, on a weighing: the setuma stands after 1:9 (EXTRACTED); the utterance formula in 1:10, {h 1.10|3:4}, marks a fresh beginning; and the persons aimed at change from the court of 1:8-9 to the traders and the settled men of the city in 1:10-13 (INFERRED). The mark is weighed with these signals and not followed for its own sake. "
      "(b) Give 1:7 to the preceding unit, or set it alone as a heading for all of 1:8-18. Rejected: the sacrifice of 1:7 is named again in 1:8 and nowhere after it, so 1:7 belongs first to 1:8-9 (MEASURED, INFERRED). "
      "Rival (a) is serious; confidence is medium."),
 signals=["interjection at the head of 1:7","lemma 2077 at 1:7 and 1:8 only","first-person verb of punishing at 1:8 and 1:9","Yahweh in the third person in 1:7","setuma after 1:9","date and utterance formula at 1:10","WEB paragraph openings before 1:7 and 1:10"],
 device=("The day is pictured as a sacrificial meal to which guests have been called: {hw 1.7|11:13|He has consecrated his guests.} (EXTRACTED). Who the guests are and who the victim is, the verse does not say (EXTRACTED for the silence; any identification is left open). "
  "The interjection {h 1.7|0:1} stands here only in the book (lemma 2013), and so does the double title of 1:7 (lemmas 136 and 3069, MEASURED). "
  "The nearness of the day, {h 1.7|5:6}, is stated again twice in 1:14, and the word stands nowhere else (lemma 7138, MEASURED). So 1:7 and 1:14 each open a part of the poem of the day (INFERRED). "
  "The verb of punishing (lemma 6485) stands five times in the book: at 1:8, 1:9 and 1:12 against Jerusalem, at 2:7 of Yahweh's care for the remnant, and at 3:7 (MEASURED)."),
 tags=[('1.7','0:4',"call for silence"),('1.7','4:8',"first reason: the day is near"),('1.7','8:11',"second reason: the sacrifice"),('1.8','0:4',"date by the sacrifice"),('1.8','4:5',"verb of punishing, lemma 6485"),('1.9','0:1',"the same verb form"),('1.10','0:4',"next onset")])
# ---------------------------------------------------------------- 4
row(a='1.10',b='1.13',unit_type='judgment_oracle',confidence='medium',parent='PA',
 lit="the day in the quarters of Jerusalem: outcry from gate, quarter and hills, a call to the traders to wail, Yahweh's search of the city with lamps, and the loss of wealth, houses and vineyards",
 rationale=(
 "The unit begins with a date and the utterance formula: {hw 1.10|0:4|In that day, says Yahweh, there will be} (EXTRACTED). 1:10 names three sounds from three places of the city, and 1:11 calls a fourth place to wail: {hw 1.11|0:3|Wail, you inhabitants of Maktesh} (EXTRACTED). That imperative is the one imperative of chapter 1 and the first second-person form of the book (MEASURED). "
 "1:12 dates a further act and returns to the first person: {hw 1.12|0:6|It will happen at that time, that I will search Jerusalem with lamps} and {hw 1.12|6:8|and I will punish the men} (EXTRACTED). 1:10 and 1:11 have no first-person form; 1:12 has two (MEASURED). The men are described by what they say to themselves: {hw 1.12|12:16|Yahweh will not do good, neither will he do evil.} (EXTRACTED). WEB opens and closes that quotation inside 1:12 (MEASURED). "
 "1:13 cannot stand without 1:12. It begins {hw 1.13|0:5|Their wealth will become a plunder, and their houses a desolation.}, and its three third-person plural suffixes have their referent in the men of 1:12 (EXTRACTED, MEASURED). "
 "1:13 ends with a full stop (MEASURED). No Hebrew mark follows it (EXTRACTED). The end seam rests on what begins in 1:14: a clause with no conjunction and no date, {hw 1.14|0:3|The great day of Yahweh is near.}, which takes up the words of 1:7 and turns from the city to the day itself (EXTRACTED, INFERRED). WEB sets 1:10-13 as one paragraph and opens the next before 1:14 (EXTRACTED; reported, not followed). The front seam stands on the setuma after 1:9 and on the formula (EXTRACTED)."),
 evidence=[('o','1.10',"onset: date and utterance formula; three sounds from three places"),
           ('w','1.10',"paragraph opening"),
           ('o','1.11',"plural imperative; no first-person form"),
           ('o','1.12',"new date; two first-person verbs; the saying of the settled men"),
           ('w','1.12',"quotation opened and closed inside the verse"),
           ('o','1.13',"three 3mp suffixes that refer to the men of 1:12"),
           ('w','1.13',"three sentences; ends with a full stop"),
           ('o','1.14',"next onset: no conjunction; the nearness of the day, as in 1:7"),
           ('w','1.14',"paragraph opening")],
 alt=("Divide after 1:11 and read 1:10-11 (the outcry in the trading quarters) and 1:12-13 (the search for the settled men) as two units. In favour: 1:12 opens with a date of its own, {h 1.12|0:3}, as 1:10 does; the first person returns there after two verses without it; and the persons aimed at change (EXTRACTED, MEASURED, INFERRED). "
      "Rejected, on a weighing: no Hebrew mark and no WEB paragraph opening stands between 1:10 and 1:14 (EXTRACTED); each half would be two verses long; and the two halves are held together by their matter, since both pass through Jerusalem and both speak of property, the silver of 1:11 and the wealth, houses and vineyards of 1:13 (INFERRED). The dates of 1:8, 1:10 and 1:12 are three steps of one series, and only the middle one has both the formula and the mark before it (MEASURED). "
      "The rival is serious; confidence is medium."),
 signals=["date and utterance formula at 1:10","setuma before 1:10","one imperative in chapter 1, at 1:11","no first-person form in 1:10-11","new date and first person at 1:12","3mp suffixes of 1:13 refer to 1:12","no Hebrew mark after 1:13","1:14 opens without conjunction","WEB sets 1:10-13 as one paragraph"],
 device=("The places are named from the city's own map: a gate, the second quarter, the hills, and a place that WEB leaves as a name, {w 1.11|Maktesh} (EXTRACTED). The people of 1:11 are called by a name that WEB also keeps, {hw 1.11|5:7|all the people of Canaan}; the parallel line speaks of silver, so traders are probably meant (EXTRACTED for the wording, INFERRED for the sense). "
  "The men of 1:12 and the city of 2:15 are both described by what they say in the heart: the verb 'say' with the noun 'heart' (lemmas 559 and 3824 together) stands at 1:12 and 2:15 only (MEASURED). "
  "1:13 has the form of a futility curse, and its second half stands near a line of Amos: {hw 1.13|9:14|They will plant vineyards, but won’t drink their wine.} beside {xh Amos.5.11|12:17}, {xw Amos.5.11|You have planted pleasant vineyards, but you shall not drink their wine.} (EXTRACTED for the texts, INFERRED for the nearness; no direction of borrowing is claimed). "
  "Silver stands at 1:11 and 1:18 only (lemma 3701, MEASURED): the traders loaded with it are cut off, and it cannot deliver."),
 tags=[('1.10','0:4',"date and utterance formula"),('1.11','0:3',"imperative to the traders' quarter"),('1.12','0:6',"new date and the search"),('1.12','12:16',"saying of the settled men"),('1.13','0:5',"consequence, with 3mp suffixes"),('1.13','9:14',"futility line"),('1.14','0:3',"next onset")])
# ---------------------------------------------------------------- 5
row(a='1.14',b='1.18',unit_type='judgment_oracle',confidence='high',parent='PA',
 lit="poem of Yahweh's great day: its nearness, a litany of what the day is, and the end of all who live in the land, whom silver and gold will not deliver",
 rationale=(
 "The unit begins with a clause that has no conjunction, no date and no formula: {hw 1.14|0:3|The great day of Yahweh is near.} (EXTRACTED). Its first word is the word of 1:7, and it is said twice in 1:14 (lemma 7138 at 1:7 and twice in 1:14 only, MEASURED). So the poem starts again from the nearness of the day and now describes the day itself (INFERRED). WEB opens a paragraph before 1:14 (EXTRACTED; reported, not followed). "
 "1:15 and 1:16 are one litany. It begins {hw 1.15|0:4|That day is a day of wrath}; the word 'day' stands six times in 1:15 and once in 1:16, and WEB carries one sentence across the two verses, since 1:15 ends with a comma (MEASURED). "
 "1:17 goes on with a conjunction and a first-person verb, {hw 1.17|0:2|I will bring such distress on men}, the one first-person form of the unit (EXTRACTED, MEASURED). 1:18 closes by naming the day once more, {hw 1.18|4:7|in the day of Yahweh’s wrath}, with the noun that opened the litany (lemma 5678 at 1:15 and 1:18 only, MEASURED), and by a statement about the whole land and all who live in it (EXTRACTED). "
 "1:18 ends a WEB sentence with a full stop, and a setuma follows it (MEASURED, EXTRACTED). 2:1 begins with two plural imperatives to a nation, {hw 2.1|0:2|Gather yourselves together, yes, gather together} (EXTRACTED); no second-person form stands anywhere in 1:12-18 (MEASURED). WEB opens a paragraph before 2:1 (EXTRACTED). The end seam therefore has a mark, a change of address and a change of mood on it; the front seam has no mark and rests on the fresh beginning of 1:14 (INFERRED)."),
 evidence=[('o','1.14',"onset: no conjunction; the word of nearness twice"),
           ('w','1.14',"paragraph opening; three sentences"),
           ('w','1.15',"ends with a comma: the litany runs into 1:16"),
           ('o','1.16',"last member of the litany"),
           ('o','1.17',"conjunction and first-person verb"),
           ('o','1.18',"the day of wrath named again; the statement about the fire before the atnah; setuma after the verse"),
           ('w','1.18',"one sentence, ending in a full stop"),
           ('o','2.1',"next onset: two plural imperatives"),
           ('w','2.1',"paragraph opening")],
 alt=("Two rivals. (a) Divide after 1:16 and read the litany (1:14-16) and the announcement (1:17-18) as two units. In favour: 1:14-16 describe the day in noun clauses with no first person, and 1:17 turns to verbs and to the first person (MEASURED, INFERRED). "
      "Rejected: 1:17 begins with a conjunction and a perfect that continues what precedes (MEASURED); 1:18 names the day with the first noun of the litany, so the announcement closes the description (MEASURED, INFERRED); and 1:17-18 alone would have no onset. "
      "(b) Read 1:7-18 as one poem of the day, on the strength of the word of nearness at 1:7 and 1:14. Rejected: that span has a setuma and two dated beginnings inside it, and 1:14 starts without any link (EXTRACTED). The link of 1:14 to 1:7 is recorded in the parent collection. "
      "Neither rival is serious for the two seams of this unit; confidence is high."),
 signals=["1:14 opens without conjunction, date or formula","lemma 7138 at 1:7 and 1:14 only","lemma 3117 six times in 1:15 and once in 1:16","WEB sentence runs from 1:15 into 1:16","conjunction and first-person verb at 1:17","lemma 5678 at 1:15 and 1:18 only","setuma after 1:18","plural imperatives at 2:1","no second-person form in 1:12-18"],
 device=("Litany by repetition of one word, with five pairs of nouns after it (EXTRACTED). Two of the pairs stand word for word in Joel: {hw 1.15|10:16|a day of darkness and gloom, a day of clouds and blackness} beside {xh Joel.2.2|0:6}, {xw Joel.2.2|A day of darkness and gloominess, a day of clouds and thick darkness.} (EXTRACTED; the six Hebrew words are identical in consonants, MEASURED; no direction of borrowing is claimed). "
  "The statement about the fire in 1:18, which stands before the atnah and is followed by one more clause, returns in the first person as the last clause of 3:8: {hw 1.18|7:11|but the whole land will be devoured by the fire of his jealousy} and {hw 3.8|18:23|for all the earth will be devoured with the fire of my jealousy.} (EXTRACTED; lemmas 784, 7068 and 398 stand at 1:18 and 3:8 only, MEASURED). WEB renders one Hebrew noun as 'land' in the first and 'earth' in the second (EXTRACTED). "
  "The chapter ends where it began, with mankind and all who live on the land: 'man' (lemma 120) stands twice in 1:3 and once in 1:17, and nowhere else (MEASURED, INFERRED). "
  "The 'mighty man' who cries out in 1:14 (lemma 1368) has his counterpart at 3:17, the one other place of the word, where it is said of Yahweh (MEASURED)."),
 tags=[('1.14','0:3',"onset: the great day is near"),('1.15','0:4',"head of the litany"),('1.15','10:16',"two pairs shared with Joel 2:2"),('1.17','0:2',"first-person verb"),('1.18','4:7',"the day of wrath named again"),('1.18','7:11',"statement about the fire, returned at 3:8"),('2.1','0:2',"next onset")])
