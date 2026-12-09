# Amos writer a1: row content, part 4 (rows 31-40). Executed by rows_data.py.
# ---------------------------------------------------------------- 31
row(a='7.7',b='7.9',unit_type='vision_report',confidence='high',parent='PD',frontier=True,
 lit="third vision report: the Lord by the wall, dialogue, verdict without reprieve",
 rationale=(
 "Third vision report, of a different build from the first two. The formula is shorter and has no divine name, {hw 7.7|0:3|Thus he showed me: behold}. "
 "The sight is the Lord standing by a wall with an object in his hand. The object's name stands four times in two verses ({h 7.7|6:7}, {h 7.7|8:9}, {h 7.8|7:8}, {h 7.8|12:13}; MEASURED: in 7:7 and 7:8 only); WEB renders it 'plumb line'. "
 "A dialogue takes the place of the plea: {hw 7.8|3:6|Amos, what do you see?}, a one-word answer, and the verdict, {hw 7.8|16:20|I will not again pass by them any more.} (EXTRACTED). "
 "7:9 carries the verdict out in three clauses: the high places, the sanctuaries, and {hw 7.9|6:10|and I will rise against the house of Jeroboam with the sword.} WEB keeps 7:9 inside the quotation opened in 7:8 and closes it at the end of 7:9 (EXTRACTED). "
 "A petuha follows. 7:10 changes speaker and kind: a narrative verb, and Amos in the third person (EXTRACTED)."),
 evidence=[('o','7.7',"vision formula without divine name: onset"),
           ('o','7.8',"dialogue and verdict"),
           ('o','7.9',"the verdict carried out; the house of Jeroboam: close; petuha after the verse"),
           ('w','7.9',"WEB closes the quotation at the end of the verse"),
           ('o','7.10',"narrative verb with Amaziah as subject: next onset")],
 alt=("Join the vision to the narrative as 7:7-17, because the narrative is told on account of this verdict: Amaziah's report in 7:11 turns the words of 7:9 about Jeroboam and the sword into a charge. "
      "Rejected: the vision is complete with its verdict; the petuha stands between; and 7:10-17 is told by another voice about Amos, where 7:7-9 is told by him (EXTRACTED; INFERRED). "
      "A second rival ends the vision at 7:8 and gives 7:9 to the narrative as its bridge. Rejected: 7:9 continues Yahweh's speech without a break, and the fourth vision has the same shape, a verdict sentence followed by one verse of consequences (8:2, then 8:3) (EXTRACTED; INFERRED)."),
 signals=["vision formula without divine name at 7:7","dialogue at 7:8","verdict 'not again' at 7:8","house of Jeroboam at 7:9","narrative verb at 7:10"],
 device=("The question and the verdict sentence are repeated in the fourth vision ({w 8.2|Amos, what do you see?}; {w 8.2|I will not again pass by them any more.}; MEASURED on WEB: the verdict sentence in 7:8 and 8:2 only). "
  "'Isaac' as a name for the people stands in 7:9 and 7:16 and in no other verse of the book, and the word 'sanctuary' in 7:9 and 7:13 only (MEASURED); both tie the verse to the narrative that follows. "
  "No boundary depends on what the object in the Lord's hand is."),
 tags=[('7.7','0:3',"vision formula; onset"),('7.7','6:7',"the object's name"),('7.8','3:6',"the question to the prophet"),('7.8','16:20',"verdict"),('7.9','6:10',"Jeroboam's house and the sword; close"),('7.10','0:2',"narrative verb; next onset")])

# ---------------------------------------------------------------- 32
row(a='7.10',b='7.17',unit_type='prophetic_narrative',confidence='high',parent='PD',frontier=True,
 lit="third-person narrative: Amaziah of Bethel and Amos, with an oracle against the priest",
 rationale=(
 "The narrative about Amos. A narrative verb opens it, {hw 7.10|0:4|Then Amaziah the priest of Bethel sent}; Amos is spoken of in the third person, where the visions on either side are told in his own first person (EXTRACTED). "
 "It has three speeches. Amaziah reports to the king and quotes Amos (7:10-11). Amaziah orders Amos out, {hw 7.12|3:6|You seer, go, flee away}, with the reason {w 7.13|for it is the king’s sanctuary, and it is a royal house!} (7:12-13). Amos answers (7:14-17), first about himself, {hw 7.14|4:8|I was no prophet, neither was I a prophet’s son}, then with an oracle against the priest under a messenger formula, {hw 7.17|0:3|Therefore Yahweh says:} (EXTRACTED). "
 "One sentence frames the narrative. Amaziah's quotation ends {hw 7.11|6:11|and Israel shall surely be led away captive out of his land.}, and Amos's oracle ends with the same words, {h 7.17|17:22} (EXTRACTED; the two Hebrew clauses were compared by check_claims.py and are identical). "
 "A setuma follows 7:17, and 8:1 resumes the vision formula (EXTRACTED). "
 "The narrative is kept as a unit of its own and is not attached to the third vision, for the reasons given at that row. Its place here is explained by words it shares with 7:8-9: Jeroboam (7:9, 7:10, 7:11), the sword (7:9, 7:11, 7:17), Isaac (7:9, 7:16), sanctuary (7:9, 7:13) and 'not again' (7:8, 7:13) (MEASURED for the verse lists; INFERRED for the placing)."),
 evidence=[('o','7.10',"narrative verb; Amos in the third person: onset"),
           ('o','7.11',"Amaziah's quotation ends on the exile sentence; setuma after the verse, interior"),
           ('o','7.13',"end of Amaziah's order; setuma after the verse, interior"),
           ('o','7.14',"Amos's answer begins"),
           ('o','7.17',"oracle ends on the same exile sentence: close; setuma after the verse"),
           ('o','8.1',"vision formula resumes: next onset")],
 alt=("Divide the narrative at its two interior setuma marks into three units (7:10-11, 7:12-13, 7:14-17). "
      "Rejected: the marks fall at the changes of speaker within one scene; the second and third speeches open with {w 7.12|Amaziah also said to Amos} and {w 7.14|Then Amos answered Amaziah}, neither of which can begin a unit; and the frame sentence of 7:11 and 7:17 holds the whole (EXTRACTED; INFERRED). "
      "The rival that joins the narrative to the third vision is weighed at that row."),
 signals=["narrative verb at 7:10","Amos in the third person","three speeches divided by setuma marks","exile sentence at 7:11 and 7:17","vision formula at 8:1"],
 device=("Amaziah's quotation does not repeat 7:9 exactly: the vision spoke of the house of Jeroboam, and the priest says {w 7.11|Jeroboam will die by the sword} (EXTRACTED). "
  "The oracle of 7:17 names five fates: the wife, the children, the land, the priest himself, and Israel (EXTRACTED). "
  "WEB's layout follows the three speeches with paragraph marks at 7:10, 7:12 and 7:14 (EXTRACTED from the layout column), as the Hebrew marks do; neither is taken as a seam. "
  "The prohibition quoted in 7:16 has its counterpart at 2:12 ({w 2.12|Don’t prophesy!})."),
 tags=[('7.10','0:4',"narrative opening; onset"),('7.11','6:11',"exile sentence, first time"),('7.12','3:6',"'seer, go, flee'"),('7.14','4:8',"'no prophet I, and no prophet's son'"),('7.17','0:3',"'therefore' with messenger formula"),('7.17','17:22',"exile sentence, second time; close"),('8.1','0:4',"vision formula; next onset")])

# ---------------------------------------------------------------- 33
row(a='8.1',b='8.3',unit_type='vision_report',confidence='high',parent='PD',frontier=True,
 lit="fourth vision report: the basket of summer fruit and the end",
 rationale=(
 "Fourth vision report, the twin of the third. Formula: {hw 8.1|0:5|Thus the Lord Yahweh showed me: behold}; the sight is named in two words, {hw 8.1|5:7|a basket of summer fruit}. "
 "The dialogue is that of 7:8, {w 8.2|Amos, what do you see?}, and the verdict turns on the sound of a word: the 'summer fruit' ({h 8.1|6:7}) becomes 'the end' ({h 8.2|11:12}), {w 8.2|The end has come on my people Israel.} The verdict sentence of the third vision follows unchanged, {hw 8.2|14:18|I will not again pass by them any more.} (EXTRACTED). "
 "8:3 carries it out, as 7:9 did after 7:8: the temple songs become wailing 'in that day' with the utterance formula ({h 8.3|3:8}), corpses lie everywhere, and the last word is silence ({h 8.3|12:13}) (EXTRACTED). "
 "A petuha follows 8:3. 8:4 is a new summons to a named group, {w 8.4|Hear this, you who desire to swallow up the needy} (EXTRACTED)."),
 evidence=[('o','8.1',"vision formula: onset"),
           ('o','8.2',"dialogue, wordplay and verdict"),
           ('o','8.3',"'in that day' with utterance formula; corpses and silence: close; petuha after the verse"),
           ('o','8.4',"summons 'hear this' to a named group: next onset"),
           ('o','7.17',"setuma after 7:17: front seam")],
 alt=("End the report at 8:2 and let 8:3 open the 'that day' sayings (8:3, 8:9, 8:13). In favour: 'in that day' in 8:3, and WEB leaves the quotation that opens in the middle of 8:3 unclosed until the end of 8:6 (EXTRACTED). "
      "Rejected: 8:3 follows the verdict as 7:9 follows 7:8; the petuha stands after 8:3 and not after 8:2; and 8:4 has its own call to hear. WEB's open quotation is translation punctuation (EXTRACTED; INFERRED)."),
 signals=["vision formula at 8:1","dialogue at 8:2","wordplay summer fruit / end","verdict 'not again' at 8:2","'in that day' with utterance formula at 8:3","summons at 8:4"],
 device=("'In that day' stands in five verses of the book: 2:16, 8:3, 8:9, 8:13 and 9:11 (MEASURED). "
  "The fourth report has the full formula with the divine name, which the third lacks (EXTRACTED). "
  "The chapter number before 8:1 falls where the vision resumes after the narrative; the setuma after 7:17 and the formula mark that seam without it."),
 tags=[('8.1','0:5',"vision formula; onset"),('8.1','6:7',"'summer fruit'"),('8.2','11:12',"'the end'"),('8.2','14:18',"verdict"),('8.3','12:13',"'hush'; close"),('8.4','0:1',"summons; next onset")])

# ---------------------------------------------------------------- 34
row(a='8.4',b='8.8',unit_type='judgment_oracle',confidence='high',parent='PD',frontier=True,
 lit="judgment oracle on the grain dealers: summons, their own words, oath, the land's trembling",
 rationale=(
 "A summons to the grain dealers, their own words, an oath and its effect. The call {hw 8.4|0:3|Hear this, you who desire to swallow up the needy} names its hearers by what they do. "
 "8:5-6 quote them: they are impatient for the holy days to end so that they can sell with false measures, down to {w 8.6|and sell the sweepings with the wheat}. "
 "Then comes the oath, {hw 8.7|0:4|Yahweh has sworn by the pride of Jacob}, that none of their deeds will be forgotten, and in 8:8 the land's answer, first as a question, {w 8.8|Won’t the land tremble for this}, then in the picture of the Nile rising and sinking (EXTRACTED). "
 "'For this' in 8:8 points back to the deeds of 8:4-7, so 8:8 belongs with them (INFERRED). "
 "A setuma follows 8:8, and 8:9 begins with a new formula, {w 8.9|It will happen in that day} (EXTRACTED)."),
 evidence=[('o','8.4',"summons 'hear this' with participle: onset"),
           ('w','8.6',"end of the dealers' quoted words"),
           ('o','8.7',"oath of Yahweh"),
           ('w','8.8',"'for this': the land trembles; close"),
           ('o','8.8',"setuma after the verse"),
           ('o','8.9',"'in that day' with utterance formula: next onset")],
 alt=("Keep 8:4-14 as one unit: the sayings of 8:9-14 would unfold what the oath of 8:7 holds in store, and WEB carries the quotation that opens in 8:7 through to the end of 8:14, interrupted only by its two speech tags (EXTRACTED for the punctuation). "
      "Rejected: 8:4-8 has all its parts (summons, charge, oath, effect) and a setuma after it; 8:9 and 8:11 each start with their own time formula and utterance formula (EXTRACTED; INFERRED). "
      "A narrower rival moves 8:8 to 8:9-10 as the first of the signs in nature. Rejected because of 'for this' and the setuma."),
 signals=["summons at 8:4","quoted speech of the dealers in 8:5-6","oath at 8:7","'for this' at 8:8","'in that day' formula at 8:9"],
 device=("The charge takes up the Israel strophe: the participle of 2:7 ({h 2.7|0:1}; {h 8.4|1:2}) and the needy sold for sandals ({h 2.6|12:15}; {h 8.6|3:6}) (MEASURED: each in those two verses only). "
  "The oath is the third of three (MEASURED: 4:2, 6:8, 8:7). The Nile picture of 8:8 returns in the hymn at 9:5 (EXTRACTED). "
  "The Hebrew lines of 8:4 and 8:8 each contain a word printed without vowels in the working view (a written-and-read variant site); those words are not quoted here."),
 tags=[('8.4','0:3',"summons with participle; onset"),('8.6','3:6',"the needy sold for sandals"),('8.7','0:4',"oath by Jacob's pride"),('8.8','0:4',"the question about the land's trembling"),('8.9','2:4',"'in that day'; next unit")])

# ---------------------------------------------------------------- 35
row(a='8.9',b='8.10',unit_type='judgment_oracle',confidence='medium',parent='PD',frontier=True,
 lit="'in that day' saying: darkness at noon and feasts turned to mourning",
 rationale=(
 "A 'that day' saying of darkness and mourning. It opens with its own formula, {h 8.9|0:7}, {w 8.9|It will happen in that day}, and makes two announcements in the first person: the sun set at noon (8:9), and festival turned to funeral (8:10), {hw 8.10|0:5|I will turn your feasts into mourning, and all your songs into lamentation} (EXTRACTED). "
 "The mourning rites are listed, sackcloth and shaved heads, and the saying ends on a comparison and a last word about time: {hw 8.10|10:16|I will make it like the mourning for an only son, and its end like a bitter day.} (EXTRACTED). "
 "8:11 begins with a different time formula, {w 8.11|Behold, the days come}, and a different subject, hunger for the word (EXTRACTED). "
 "The unit has a setuma in front (after 8:8) and no Hebrew mark behind it (EXTRACTED); the end rests on the new formula at 8:11 (INFERRED)."),
 evidence=[('o','8.9',"'and it shall be in that day' with utterance formula: onset"),
           ('o','8.10',"feasts turned to mourning; the bitter end: close"),
           ('o','8.11',"'behold, days are coming' with utterance formula: next onset"),
           ('o','8.8',"setuma after 8:8: front seam")],
 alt=("Join 8:9-14 as one unit of sayings about the coming time: no Hebrew mark stands between the setuma after 8:8 and the setuma after 8:14, and 8:13 has 'in that day' again (EXTRACTED). "
      "Rejected: 8:9-10 and 8:11-14 each begin with a full time formula and the utterance formula, and their subjects differ, public mourning here and the lost word there (EXTRACTED; INFERRED). Confidence is medium because the two sayings are short and adjacent and can be read together."),
 signals=["'in that day' with utterance formula at 8:9","first-person announcements in 8:9-10","'its end' at 8:10","'days are coming' formula at 8:11"],
 device=("Feasts and songs were rejected at 5:21 and 5:23; here they are turned into their opposite, with the verb of 5:7 and 5:8 ({h 8.10|0:1}; EXTRACTED). "
  "'Lamentation' is the word of 5:1 (MEASURED: 5:1 and 8:10 only). The darkened day recalls 5:18-20 (INFERRED)."),
 tags=[('8.9','0:7',"time formula with utterance formula; onset"),('8.10','0:5',"feasts into mourning, songs into lament"),('8.10','13:16',"the bitter end; close"),('8.11','0:7',"next time formula; next onset")])

# ---------------------------------------------------------------- 36
row(a='8.11',b='8.14',unit_type='judgment_oracle',confidence='medium',parent='PD',frontier=True,
 lit="'days are coming' saying: famine of the word, and the fall of the swearers by the shrines",
 rationale=(
 "A saying about a famine of the word and those who perish in it. Formula: {h 8.11|0:7}, {w 8.11|Behold, the days come}. The famine is defined by two denials and one affirmation, {w 8.11|not a famine of bread, nor a thirst for water, but of hearing Yahweh’s words.} "
 "8:12 shows the search: people stagger between the seas and do not find (EXTRACTED). "
 "8:13 adds 'in that day' without an utterance formula and returns to the thirst of 8:11: {hw 8.13|0:2|In that day}, {h 8.13|6:7} (the word for thirst in 8:11 and 8:13 only, MEASURED). "
 "8:14 says who they are, {w 8.14|Those who swear by the sin of Samaria}, quotes two oaths, and ends {hw 8.14|10:13|they will fall, and never rise up again.} (EXTRACTED). "
 "A setuma follows 8:14. 9:1 begins the last vision, {w 9.1|I saw the Lord standing beside the altar} (EXTRACTED)."),
 evidence=[('o','8.11',"'behold, days are coming' with utterance formula: onset"),
           ('w','8.11',"famine and thirst for the words of Yahweh"),
           ('o','8.13',"'in that day' without utterance formula; thirst again"),
           ('o','8.14',"those who swear; 'fall and not rise': close; setuma after the verse"),
           ('o','9.1',"'I saw the Lord': next onset")],
 alt=("Divide 8:11-12 from 8:13-14: 'in that day' could open a new saying, the thirst of 8:13 is bodily where 8:11 set bodily thirst aside, and 8:14 turns to false worship. "
      "Rejected: 8:13 has no formula of divine speech, unlike 8:9 and 8:11; the thirst word links it to 8:11; and the participle that opens 8:14 has its verb only at the end of that verse and its nearest antecedent in 8:13 (EXTRACTED; INFERRED). Confidence is medium because the link between 8:12 and 8:13 is by catchword only."),
 signals=["'days are coming' with utterance formula at 8:11","thirst at 8:11 and 8:13","'in that day' without formula at 8:13","'fall and not rise' at 8:14","vision opening at 9:1"],
 device=("The first verb of 8:12 is the first verb of 4:8, where the thirsty cities stagger ({h 4.8|0:1}; {h 8.12|0:1}; MEASURED: this form in these two verses only). "
  "Beersheba returns from 5:5 (MEASURED: 5:5 and 8:14 only). "
  "Like 5:2, the last line speaks of a fall without a rising (EXTRACTED)."),
 tags=[('8.11','0:7',"time formula with utterance formula; onset"),('8.11','14:19',"'but for hearing the words of Yahweh'"),('8.13','0:2',"'in that day'"),('8.13','6:7',"'with thirst'"),('8.14','10:13',"'and they shall fall and not rise again'; close"),('9.1','0:4',"next onset")])

# ---------------------------------------------------------------- 37
row(a='9.1',b='9.6',unit_type='vision_report',confidence='medium',parent='PD',frontier=True,
 lit="fifth vision: the Lord at the altar and the inescapable judgment, with a closing hymn (9:5-6)",
 rationale=(
 "The fifth vision and the hymn that follows it. The vision has no 'showed me' formula and no dialogue: {hw 9.1|0:4|I saw the Lord standing beside the altar}, and the Lord at once commands a blow on the building and announces that no one will get away (EXTRACTED). "
 "Five conditional sentences then close every refuge (Sheol, heaven, the top of Carmel, the sea floor, captivity), each with 'from there' (MEASURED: the conditional particle five times in 9:2-4, and 'from there' five times, twice each in 9:2 and 9:3 and once in 9:4). "
 "The speech reaches its summary in {hw 9.4|8:14|I will set my eyes on them for evil, and not for good.} (EXTRACTED). "
 "9:5-6 turn from 'I' to 'he': the Lord is described in participles (toucher of the land, builder in the heavens, caller of the waters) down to the name formula, {hw 9.6|11:13|Yahweh is his name.} (EXTRACTED). "
 "The hymn is kept with the vision for four reasons. It begins with a connective and a title, {h 9.5|0:3}, and with no formula. No Hebrew paragraph mark stands after 9:4. WEB makes the link causal, {w 9.5|For the Lord, Yahweh of Armies, is he who touches the land and it melts}. And its places answer the vision's: heaven (9:2 and 9:6) and the sea (9:3 and 9:6) are where the fugitives go and where he commands (EXTRACTED for the words; INFERRED for the attachment). "
 "9:7 begins a different speech, a question put to the hearers in the second person (EXTRACTED). No mark stands after 9:6 either; the next mark after the setuma of 8:14 is the petuha after 9:12 (EXTRACTED)."),
 evidence=[('o','9.1',"the Lord seen standing at the altar: onset"),
           ('o','9.2',"first two of five conditional sentences"),
           ('o','9.4',"'my eye on them for evil': summary of the speech"),
           ('o','9.5',"connective and divine title open the hymn; no mark before it"),
           ('o','9.6',"name formula: close"),
           ('o','9.7',"question to the children of Israel in the second person: next onset"),
           ('o','8.14',"setuma after 8:14: front seam")],
 alt=("Make the hymn a row of its own (9:1-4 and 9:5-6). In favour: the change from first-person threat to third-person praise, the strong ending of 9:4, and the standing of 9:5-6 as the third hymnic piece with the name formula. This is the strongest rival, and confidence is medium because of it. "
      "Rejected: the piece opens with 'and', has no mark and no formula before it, and reuses the vision's places; and the two earlier hymnic pieces are also bound to their context in this draft, so the three are treated alike (INFERRED). "
      "A second rival carries the unit on to 9:10, since WEB sets 9:1-12 as one prose paragraph and closes the quotation opened in 9:1 only inside 9:7. Rejected: 9:7 addresses 'you', which 9:1-6 does not (MEASURED on WEB: no 'you' or 'your' in 9:1-6), and WEB's paragraph is translation layout."),
 signals=["'I saw' without vision formula at 9:1","five conditional sentences in 9:2-4","'eyes ... for evil' at 9:4","hymn in participles at 9:5-6","name formula at 9:6","second-person question at 9:7"],
 device=("9:5 repeats 8:8 closely: the mourning of those who live in the land, and the rising like the Nile ({h 8.8|7:10}; {h 9.5|9:12}) (EXTRACTED). "
  "The sea line of 9:6 is that of 5:8 (see the 5:7-13 row). "
  "The participle 'standing' links this vision to the third (MEASURED: 7:7 and 9:1 only), and the serpent that bites in 9:3 has its counterpart at 5:19 ({w 5.19|and a snake bit him}; {w 9.3|and it will bite them}). "
  "The Hebrew line of 9:6 contains a word printed without vowels in the working view (a written-and-read variant site); it is not quoted here. In the working view the Hebrew line of 9:5 has no verse-end sign (EXTRACTED)."),
 tags=[('9.1','0:4',"vision opening; onset"),('9.4','8:14',"the eye set on them for harm"),('9.5','0:3',"connective and title: the hymn begins"),('9.6','11:13',"name formula; close"),('9.7','0:7',"question; next onset")])

# ---------------------------------------------------------------- 38
row(a='9.7',b='9.10',unit_type='judgment_oracle',confidence='medium',parent='PD',frontier=True,
 lit="disputation on Israel's standing among the nations, and the sifting of the sinful kingdom",
 rationale=(
 "A disputation about Israel's standing, and the sentence that follows from it. Two questions with the same opening word put Israel beside other peoples, {hw 9.7|0:7|Are you not like the children of the Ethiopians to me, children of Israel?}, and the exodus beside two other migrations, {w 9.7|and the Philistines from Caphtor, and the Syrians from Kir} (EXTRACTED). "
 "9:8 draws the consequence, {hw 9.8|0:7|Behold, the eyes of the Lord Yahweh are on the sinful kingdom}, with a limit, {w 9.8|except that I will not utterly destroy the house of Jacob}. "
 "9:9 explains the limit, opening with 'for, behold' ({h 9.9|0:3}): the house of Israel is shaken as in a sieve. 9:10 says who falls, {hw 9.10|0:5|All the sinners of my people will die by the sword}, and quotes their confidence (EXTRACTED). "
 "'Sinful' in 9:8 and 'sinners' in 9:10 hold the sentence together ({h 9.8|6:7}; {h 9.10|3:4}) (EXTRACTED; one root on the writer's reading). "
 "9:11 turns from death to rebuilding, with 'in that day' (EXTRACTED). No Hebrew paragraph mark stands at either end of the unit; both seams rest on address and content (INFERRED)."),
 evidence=[('o','9.7',"two questions to the children of Israel, with utterance formula: onset"),
           ('o','9.8',"Yahweh's eyes on the kingdom; exception clause; utterance formula"),
           ('o','9.9',"'for, behold': the sifting"),
           ('o','9.10',"sinners die by the sword: close"),
           ('o','9.11',"time formula and promise to raise up: next onset")],
 alt=("Divide 9:7-8 from 9:9-10 at the utterance formula that ends 9:8, or 9:7 from 9:8-10 because 9:7 is a question and 9:8 an announcement. "
      "Rejected: 9:9 begins with 'for' and explains the exception stated in 9:8; 9:8 has no opening formula, and its 'sinful kingdom' follows directly on the levelling of Israel with the nations in 9:7 (INFERRED from the sequence; the words are EXTRACTED). "
      "The backward rival (9:1-10) is weighed at the previous row. A forward rival joins 9:8-10 to the restoration because the exception of 9:8 prepares it. Rejected: 9:10 ends in death by the sword, and 9:11 starts with its own time formula (EXTRACTED)."),
 signals=["two questions at 9:7","utterance formula at 9:7 and 9:8","'for, behold' at 9:9","'sinful' at 9:8 and 'sinners' at 9:10","'in that day' at 9:11"],
 device=("Kir returns from the Damascus strophe (MEASURED on WEB: Kir in 1:5 and 9:7 only) and the Philistines from the Gaza strophe (1:8), so the last oracle of judgment looks back to the first two. "
  "The 'eyes' of 9:8 take up 9:4 ({h 9.4|9:10}; {h 9.8|1:2}) (EXTRACTED). "
  "The utterance formula stands twice, in the middle of 9:7 and at the end of 9:8 (EXTRACTED)."),
 tags=[('9.7','0:7',"first question; onset"),('9.8','0:7',"eyes on the sinful kingdom"),('9.8','12:17',"exception clause"),('9.9','0:3',"'for, behold, I am commanding'"),('9.10','0:5',"sinners die by the sword; close"),('9.11','0:3',"time formula and promise; next onset")])

# ---------------------------------------------------------------- 39
row(a='9.11',b='9.12',unit_type='salvation_oracle',confidence='high',parent='PE',frontier=True,
 lit="salvation oracle: the fallen booth of David raised",
 rationale=(
 "First saying of restoration. It opens with 'in that day' and a first-person promise, {hw 9.11|0:6|In that day I will raise up the tent of David who is fallen}, followed by three more verbs of repair (close up, raise up, build) and the measure {w 9.11|as in the days of old}. "
 "9:12 gives the purpose, possession of what is left of Edom and of the nations that bear Yahweh's name, and ends on the utterance formula in an extended form, {hw 9.12|8:11|says Yahweh who does this.} (EXTRACTED). "
 "WEB makes 9:11-12 one sentence (9:11 ends with a comma) (EXTRACTED). "
 "A petuha follows 9:12, and 9:13 begins with another time formula, {w 9.13|Behold, the days come} (EXTRACTED). "
 "In front there is no Hebrew mark. The seam after 9:10 rests on the reversal from the sword to rebuilding and on the time formula (INFERRED)."),
 evidence=[('o','9.11',"time formula and promise to raise up: onset"),
           ('w','9.11',"the verse ends with a comma: one sentence with 9:12"),
           ('o','9.12',"purpose clause and extended utterance formula: close; petuha after the verse"),
           ('o','9.13',"'behold, days are coming': next onset"),
           ('w','9.10',"the previous unit ends in death by the sword")],
 alt=("Keep 9:11-15 as one unit, the epilogue of restoration. In favour: both parts promise rebuilding, and nothing but hope follows 9:10. "
      "Rejected: the two parts have different time formulas; the first ends on its own closing formula before a petuha; and their subjects differ, the house of David and the nations in the first, the land's fertility and the people's return in the second (EXTRACTED; INFERRED). The two stay together in the parent. "
      "A backward rival joins 9:11-12 to 9:7-10, because the Hebrew layer has no mark after 9:10 and WEB continues its prose paragraph through 9:12. Rejected: 'in that day' opens a promise with no word of judgment in it (EXTRACTED; INFERRED)."),
 signals=["'in that day' at 9:11","four first-person verbs of repair in 9:11","extended utterance formula at 9:12","'days are coming' at 9:13"],
 device=("'Fallen' and 'raise up' reverse the dirge of 5:2, where the fallen one has none to lift her ({h 5.2|7:9}; {h 9.11|2:3}, {h 9.11|5:6}) (EXTRACTED; INFERRED as an echo). "
  "WEB sets 9:1-12 as one prose paragraph and begins poetry lines at 9:13 (EXTRACTED from the layout column: a paragraph mark at 9:1, none at 9:2-12, a poetry mark at 9:13); three seams of this draft fall inside that paragraph, so the layout decides nothing here."),
 tags=[('9.11','0:6',"time formula and promise for David's fallen booth; onset"),('9.12','0:4',"purpose: the remnant of Edom"),('9.12','8:11',"extended utterance formula; close"),('9.13','0:4',"next onset")])

# ---------------------------------------------------------------- 40
row(a='9.13',b='9.15',unit_type='salvation_oracle',confidence='high',parent='PE',frontier=False,
 lit="salvation oracle: fertility, return and permanent planting; close of the book",
 rationale=(
 "Second saying of restoration and the end of the book. Formula: {h 9.13|0:4}, {w 9.13|Behold, the days come}. Three promises follow. "
 "The seasons overlap in abundance, {w 9.13|that the plowman shall overtake the reaper} (9:13). "
 "The people's fortunes are restored, {hw 9.14|0:4|I will bring my people Israel back from captivity}, and they rebuild, plant and eat (9:14). "
 "They are planted for good, {hw 9.15|0:2|I will plant them on their land}, never to be pulled up (9:15) (EXTRACTED). "
 "The book ends on a closing formula found in this form here only, {hw 9.15|10:13|says Yahweh your God.} (MEASURED: a closing 'says Yahweh' followed by 'your God' in 9:15 only). "
 "The unit begins after the petuha that follows 9:12, at the new time formula (EXTRACTED)."),
 evidence=[('o','9.13',"'behold, days are coming' with utterance formula: onset"),
           ('o','9.14',"restoration of the people's fortunes"),
           ('o','9.15',"planting, and the closing formula: close; book end"),
           ('o','9.12',"petuha after 9:12: front seam")],
 alt=("Join it to 9:11-12 (weighed at that row), or divide 9:13 from 9:14-15, the fertility saying from the return. "
      "Rejected: 9:14 has no formula of its own and continues the first-person speech, and the planting and the wine of 9:14 lead into the planting of the people in 9:15 (EXTRACTED; INFERRED)."),
 signals=["'days are coming' with utterance formula at 9:13","first-person promises in 9:14-15","closing formula with 'your God' at 9:15","book end"],
 device=("The promises undo earlier sentences: {w 9.14|and they will plant vineyards, and drink wine from them} against {w 5.11|You have planted pleasant vineyards, but you shall not drink their wine.} "
  "The 'days are coming' formula is used here for good, where 4:2 and 8:11 use it for disaster (MEASURED: the formula in 4:2, 8:11 and 9:13 only). "
  "The 'your' of the last word is in a form the writer reads as singular ({h 9.15|12:13})."),
 tags=[('9.13','0:4',"time formula with utterance formula; onset"),('9.14','0:4',"'I will restore the fortunes of my people Israel'"),('9.15','0:2',"the planting of the people"),('9.15','10:13',"closing formula; book end")])
