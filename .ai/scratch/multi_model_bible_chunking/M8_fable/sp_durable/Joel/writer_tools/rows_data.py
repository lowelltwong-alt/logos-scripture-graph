# Joel writer a1: row content. Mini-language (expanded and verified by build.py):
#   {w C.V|text}        exact WEB substring of that verse, rendered with its web: cite
#   {h C.V|a:b}         Hebrew tokens a..b-1 of that WEB verse's MT line, rendered with its oshb: cite (MT numbering)
#   {hw C.V|a:b|text}   both
#   {r C.V} / {r C.V-C.V}  reference, with the MT number added inside the versification zone
PARENTS={
 'PA':"PA (Superscription and the locust lament, 1:1-1:20)",
 'PB':"PB (The day of Yahweh against Zion: alarm and call to return, 2:1-2:17)",
 'PC':"PC (Yahweh's answer and the restoration of the land, 2:18-2:27)",
 'PD':"PD (Afterward: the Spirit, the nations judged and Zion secure, {r 2.28-3.21})",
}
ROWS=[]
def row(**kw): ROWS.append(kw)

# ---------------------------------------------------------------- 1
row(a='1.1',b='1.1',unit_type='superscription',confidence='high',parent='PA',frontier=False,
 lit="prophetic book superscription (word-event title naming the prophet and his father)",
 rationale=(
 "The unit is the single title verse: {h 1.1|0:5}, {w 1.1|Yahweh’s word that came to Joel, the son of Pethuel.} "
 "It names the word, its recipient and his father and nothing else: the verse holds no king, no date, no place and no address to an audience (EXTRACTED from the verse). "
 "The next verse begins the speech itself with a command to listeners, {hw 1.2|0:2|Hear this, you elders} (EXTRACTED). "
 "The title speaks about Joel in the third person; from 1:2 an audience is addressed in the second person plural, so the title ends where the address begins (INFERRED from the two openings)."),
 evidence=[('o','1.1',"word-event title: recipient and father only"),
           ('w','1.1',"the whole verse is the title"),
           ('o','1.2',"plural command to hear: onset of the first speech"),
           ('w','1.2',"elders and inhabitants addressed in the second person")],
 alt=("Fold 1:1 into 1:2-4 as the heading of the opening summons. Rejected: the title has no syntactic link to 1:2, it is not addressed to the elders, and it stands over the whole book and not over the first speech alone (INFERRED from the forms read at 1:1 and 1:2, EXTRACTED)."),
 signals=["word-event title at 1:1","no date, king or place in the title","plural imperative address begins at 1:2"],
 device=("Title of the 'word of Yahweh that came to' type, here without a regnal synchronism (EXTRACTED). WEB sets 1:1 as its one prose paragraph and sets every later verse of the book as poetry lines (MEASURED from the layout column: \\p at 1:1 only); that is translation layout and it agrees with the seam without deciding it. "
  "Book-level check of the two received layers against the seams of this draft (MEASURED from the working view): the Hebrew marks six places (after 1:12, 1:20, 2:14, 2:27, {r 3.8} and {r 3.17}); five are seams here and one (after 1:12) is interior to a unit. WEB sets a stanza break before six verses (2:1, 2:23, {r 2.28}, {r 3.1}, {r 3.4} and {r 3.9}); five are seams here and one (before 2:23) is interior. Eight of the thirteen seams between units have no WEB stanza break."),
 tags=[('1.1','0:5',"word-event title"),('1.2','0:2',"command to hear; next onset")])

# ---------------------------------------------------------------- 2
row(a='1.2',b='1.4',unit_type='summons_to_hear',confidence='high',parent='PA',frontier=False,
 lit="summons to hear and to hand on: the unheard-of locust disaster",
 rationale=(
 "Opens with a double call to attention, {hw 1.2|0:6|Hear this, you elders, and listen, all you inhabitants of the land!} (EXTRACTED). "
 "Three steps follow. A question denies any precedent: {w 1.2|Has this ever happened in your days, or in the days of your fathers?} "
 "A command sends the report down the generations: {hw 1.3|0:3|Tell your children about it}. "
 "Then the event is stated, in three clauses built alike, each passing what one swarm left to the next: {hw 1.4|0:4|What the swarming locust has left, the great locust has eaten.} (EXTRACTED). "
 "The pronoun 'this' stands twice in 1:2 ({h 1.2|0:1} and {h 1.2|6:8}) with nothing yet named; 1:4 is what it points to, so the unit cannot stop before 1:4 (INFERRED). "
 "It closes there because 1:5 turns to a new group with a new kind of command, {hw 1.5|0:3|Wake up, you drunkards, and weep!}: the verbs of 1:2-3 are hear, listen and tell, and the verbs of weeping and wailing begin at 1:5 (EXTRACTED for the verbs, INFERRED for the seam)."),
 evidence=[('o','1.2',"double call to attention; onset"),
           ('w','1.2',"question of precedent"),
           ('w','1.3',"command to tell the generations"),
           ('o','1.4',"the event named: four locust terms in three matched clauses; close"),
           ('o','1.5',"new addressees, first command to weep: next onset")],
 alt=("Read 1:2-14 as one summons, since 1:14 names again {w 1.14|the elders and all the inhabitants of the land} whom 1:2 addressed. Rejected: 1:2-4 commands hearing and retelling and names the disaster once, while 1:5-14 is a series of commands to mourn addressed to particular groups; the return of the elders at 1:14 shows that the two units belong to one composition, which the parent records (EXTRACTED for the words, INFERRED for the weight). "
      "A second rival ends the summons at 1:3 and lets 1:4 open the lament. Rejected: 1:4 has no addressee and no command, and it supplies the content that 'this' in 1:2 lacks (EXTRACTED)."),
 signals=["call to attention at 1:2","elders and inhabitants of the land at 1:2 (again at 1:14)","four locust terms at 1:4 (again at 2:25)","no command to mourn before 1:5"],
 device=("The four Hebrew locust terms of 1:4 return at 2:25 in another order: the first term of 1:4, {h 1.4|1:2}, stands last at 2:25, {h 2.25|8:9} (EXTRACTED). WEB gives its four English names in one and the same order in both verses, so the change of order shows only in the Hebrew (EXTRACTED). "
  "Whether the four terms are species or growth stages is not argued here and no boundary rests on it. The chain of generations, {w 1.3|and their children, another generation}, has its counterpart in the question about the fathers at 1:2 (INFERRED)."),
 tags=[('1.2','0:6',"double call to attention; onset"),('1.2','6:8',"'has this happened': the event not yet named"),
       ('1.3','0:3',"command to tell"),('1.4','0:4',"first of three matched clauses"),('1.5','0:3',"next onset")])

# ---------------------------------------------------------------- 3
row(a='1.5',b='1.14',unit_type='call_to_lament',confidence='medium',parent='PA',frontier=True,
 lit="call to communal lament in four addresses (drinkers, an unnamed feminine addressee, farmers, priests), ending in the command to proclaim a fast",
 rationale=(
 "Opens with the first command to mourn, {hw 1.5|0:3|Wake up, you drunkards, and weep!} (EXTRACTED). One form then recurs four times: a command to lament, and the loss that grounds it. "
 "(1) 1:5-7, the drinkers: {w 1.5|Wail, all you drinkers of wine}, because {hw 1.6|0:3|For a nation has come up on my land}. "
 "(2) 1:8-10, a command with no addressee named, {hw 1.8|0:3|Mourn like a virgin dressed in sackcloth}; the Hebrew command is singular and, as the writer reads the form, feminine (INFERRED); the ground is the end of the offerings and the ruin of the field (1:9-10). "
 "(3) 1:11-12, the farmers: {hw 1.11|0:4|Be confounded, you farmers! Wail, you vineyard keepers}, because {w 1.11|the harvest of the field has perished}. "
 "(4) 1:13-14, the priests: {hw 1.13|0:3|Put on sackcloth and mourn, you priests!}, because {w 1.13|the meal offering and the drink offering are withheld from your God’s house} (EXTRACTED). "
 "The fourth address goes beyond mourning: the priests are to convene everyone, {hw 1.14|0:3|Sanctify a fast. Call a solemn assembly.}, and the series ends on its goal, {hw 1.14|11:13|and cry to Yahweh.} (EXTRACTED). "
 "The unit closes there. 1:15 is no longer a command to anyone: it is the cry itself, {hw 1.15|0:2|Alas for the day!}, and the voice that follows says 'our' ({w 1.16|before our eyes}) (EXTRACTED for the words, INFERRED for the seam). "
 "The setuma after 1:12 is interior: it falls between the third and the fourth address. It is disclosed and not followed, because 1:13 continues the same form with the same verb of wailing and takes up the offerings of 1:9 (INFERRED)."),
 evidence=[('o','1.5',"first command to weep and wail; onset"),
           ('w','1.6',"ground of the first address: the invading nation"),
           ('o','1.8',"second address: singular command, no addressee named"),
           ('w','1.9',"meal offering and drink offering cut off"),
           ('o','1.11',"third address: farmers and vineyard keepers"),
           ('o','1.12',"setuma after this verse: interior, between the third and fourth address"),
           ('o','1.13',"fourth address: priests; same verb of wailing; offerings again"),
           ('o','1.14',"fast, assembly and the cry to Yahweh; close"),
           ('o','1.15',"the cry itself, no command: next onset")],
 alt=("Cut at the setuma: 1:5-12 as the call to lament and 1:13-14 as a separate call to the priests to proclaim a fast. This is the strongest rival, because the Hebrew mark stands there and 1:14 moves from mourning to an act of worship. Rejected at medium confidence: 1:13 is built exactly as 1:5 and 1:11 are (plural commands to mourn, the group named, a ground), {w 1.13|Wail, you ministers of the altar.} repeats the verb of 1:5 and 1:11, and its ground repeats 1:9 (EXTRACTED); the turn to the fast comes inside the address to the priests, at 1:14, and not at the mark (INFERRED). "
      "A second rival makes four units, one for each address. Rejected: they are members of one series of two or three verses each, and the second has no named addressee to stand on (EXTRACTED for the forms, INFERRED for the judgement)."),
 signals=["commands to mourn at 1:5, 1:8, 1:11, 1:13","WEB 'Wail' at 1:5, 1:11 and 1:13","meal offering and drink offering at 1:9 and 1:13","fast and assembly commands at 1:14 (again at 2:15)","elders and all inhabitants of the land at 1:14 (as at 1:2)","first person plural begins at 1:16"],
 device=("The speaker says 'my' of the land, the vine and the fig tree ({w 1.6|on my land}, {w 1.7|He has laid my vine waste}) and 'my God' at 1:13; whether that voice is the prophet's or Yahweh's is not decided here and no boundary rests on it (EXTRACTED for the words). "
  "The locusts are pictured as an invading people with a lion's teeth (1:6); the same adjective for 'strong' stands at 1:6 and is used of the host at 2:2, 2:5 and 2:11 (EXTRACTED: {h 1.6|3:4}, {h 2.2|11:12}, {h 2.5|11:12}, {h 2.11|10:11}). "
  "The verb 'cut off' links the drinkers' wine (1:5) to the offerings (1:9) and, in the next unit, to food (1:16) (EXTRACTED: {h 1.5|8:9}, {h 1.9|0:1}, {h 1.16|4:5}). "
  "The grain, the wine and the oil whose loss 1:10 reports are the three products that the answer restores at 2:19 (EXTRACTED). The received Hebrew paragraph that begins after the setuma runs from 1:13 to 1:20; this draft divides it at 1:14/1:15 on form, and says so in the next row."),
 tags=[('1.5','0:3',"onset: first command to weep"),('1.8','0:3',"second address; singular command"),
       ('1.11','0:4',"third address"),('1.13','0:3',"fourth address, directly after the setuma"),
       ('1.14','0:3',"fast and assembly"),('1.14','11:13',"cry to Yahweh; close"),('1.15','0:2',"next onset: the cry")])

# ---------------------------------------------------------------- 4
row(a='1.15',b='1.20',unit_type='communal_lament',confidence='medium',parent='PA',frontier=True,
 lit="lament over the day of Yahweh and the ruined land, passing from the community's 'our' to a single voice praying",
 rationale=(
 "Opens with a cry and its ground: {hw 1.15|0:2|Alas for the day!}, {hw 1.15|2:6|For the day of Yahweh is at hand} (EXTRACTED). No one is commanded and no group is named, which sets the verse apart from the four addresses of 1:5-14 (EXTRACTED). "
 "The voice is the community's: {w 1.16|before our eyes}, {w 1.16|the house of our God} (EXTRACTED). The lament then describes the damage, seed and stores (1:17) and the cattle and sheep (1:18). "
 "At 1:19 one voice turns to God in prayer, {hw 1.19|0:3|Yahweh, I cry to you}, and 1:20 adds the wild animals, which {w 1.20|pant to you} (EXTRACTED). "
 "The unit closes on a line said twice: {w 1.19|the fire has devoured the pastures of the wilderness} stands in 1:19 and again as the last words of 1:20, {h 1.20|8:12} (EXTRACTED). "
 "A petuha follows 1:20, and 2:1 begins again with a command, {hw 2.1|0:3|Blow the trumpet in Zion} (EXTRACTED). "
 "The front seam is argued from form alone: the Hebrew has no mark between 1:14 and 1:15 (INFERRED for the seam; the absence is EXTRACTED)."),
 evidence=[('o','1.14',"the commands end with 'cry to Yahweh'; no mark after this verse"),
           ('o','1.15',"cry of woe with the day of Yahweh as ground; onset"),
           ('w','1.16',"first person plural: 'our eyes', 'our God'"),
           ('w','1.18',"the animals groan"),
           ('o','1.19',"first person singular prayer to Yahweh"),
           ('o','1.20',"the fire line repeated; close"),
           ('o','1.20',"petuha after this verse: end seam"),
           ('o','2.1',"trumpet command: next onset")],
 alt=("Keep 1:15-20 with 1:5-14 as one unit, or keep the received Hebrew paragraph 1:13-20 whole. The case is real: no mark divides 1:14 from 1:15, and 1:15-20 can be heard as the very cry that 1:14 commands. Rejected at medium confidence: at 1:15 the commands to named groups stop and do not return in the chapter, the speech becomes lament in the first person and then prayer, and the phrase 'day of Yahweh' appears for the first time in the book (EXTRACTED for each; INFERRED for the weight). "
      "A second rival cuts at 1:18/1:19, where 'our' gives way to 'I': 1:15-18 as lament and 1:19-20 as the prophet's prayer. Rejected: the prayer continues the description. The animals of 1:18 return at 1:20, the same particle (WEB {w 1.20|Yes,}) opens the last clause of 1:18 and the first of 1:20 ({h 1.18|9:10}, {h 1.20|0:1}), and no mark stands between (EXTRACTED)."),
 signals=["cry of woe at 1:15","'day of Yahweh' at 1:15 (first of five WEB occurrences: 1:15, 2:1, 2:11, {r 2.31}, {r 3.14})","first person plural at 1:16","first person singular at 1:19","address to Yahweh at 1:19 and 1:20","fire line at 1:19 and 1:20","no MT mark between 1:14 and 1:15"],
 device=("The ground clause of 1:15 returns word for word in the Hebrew at {r 3.14}: {h 1.15|2:6} and {h 3.14|4:8} (MEASURED: the two slices are equal). WEB renders the first as {w 1.15|For the day of Yahweh is at hand} and the second as {w 3.14|For the day of Yahweh is near}. "
  "WEB's {w 1.15|destruction from the Almighty} renders two Hebrew words of like sound, {h 1.15|6:8} (EXTRACTED for the words; that the likeness is intended is INFERRED). "
  "Fire and drought (1:19-20) stand beside the locusts of 1:4; whether they are a second disaster or a figure for the first is not argued and no boundary rests on it. "
  "The animals and the wilderness pastures of this prayer are answered at 2:22 (EXTRACTED: {h 1.20|0:2}, {h 2.22|1:3})."),
 tags=[('1.15','0:2',"cry of woe; onset"),('1.15','2:6',"ground clause: the day is near"),('1.16','0:3',"'before our eyes': community voice"),
       ('1.19','0:3',"prayer in the first person singular"),('1.20','8:12',"fire line, second time; close"),('2.1','0:3',"next onset")])

# ---------------------------------------------------------------- 5
row(a='2.1',b='2.11',unit_type='alarm_oracle',confidence='high',parent='PB',frontier=False,
 lit="alarm in Zion and description of Yahweh's advancing host on the day of Yahweh",
 rationale=(
 "Opens with the alarm, {hw 2.1|0:3|Blow the trumpet in Zion}, {w 2.1|and sound an alarm in my holy mountain!}, and gives its ground at once: {hw 2.1|10:14|for the day of Yahweh comes, for it is close at hand} (EXTRACTED). "
 "After these commands no one is addressed again in the unit; 2:2-11 describes (EXTRACTED). First the day, {w 2.2|A day of darkness and gloominess}; then the host, {hw 2.2|9:12|a great and strong people}, with fire before and behind it (2:3), like horses and chariots (2:4-5), over wall, city and houses (2:7-9); then the sky itself, {w 2.10|The heavens tremble.} "
 "The description reaches its end when the commander is named: {hw 2.11|0:5|Yahweh thunders his voice before his army} (EXTRACTED). "
 "The unit closes on the day it opened with, {hw 2.11|13:19|for the day of Yahweh is great and very awesome, and who can endure it?}: the day of Yahweh at 2:1 and at 2:11 frames it, and a question with no answer ends it (EXTRACTED for the words, INFERRED for the frame). "
 "2:12 begins something else: a word of Yahweh, marked as such for the only time in the book, and a command to return (see the next row)."),
 evidence=[('o','1.20',"petuha after this verse: front seam"),
           ('o','2.1',"trumpet command with the day of Yahweh as ground; onset"),
           ('w','2.2',"the host introduced as a people"),
           ('w','2.9',"the host in the city"),
           ('o','2.10',"earth and heavens shake before it"),
           ('o','2.11',"Yahweh at the head of his army; day of Yahweh; closing question"),
           ('o','2.12',"utterance formula and command to return: next onset")],
 alt=("Follow the received Hebrew paragraph and keep 2:1-14 together: the next mark after the petuha at 1:20 is the petuha after 2:14, and 2:12 begins with a connective, {h 2.12|0:1}. Rejected: 2:11 closes the frame that 2:1 opened and ends on a question; at 2:12 the speech changes from description without addressee to a quoted word of Yahweh with plural commands (EXTRACTED for the forms, INFERRED for the seam). The call answers the question of 2:11, and the parent holds the two together. "
      "A finer rival, 2:1-2 as alarm and 2:3-11 as description, is rejected: WEB 2:1 ends with a colon and the sentence runs on into 2:2, and in the Hebrew 2:2 stands in apposition to the day named at the end of 2:1 (EXTRACTED for WEB; INFERRED for the Hebrew syntax)."),
 signals=["trumpet command at 2:1 (again at 2:15)","'day of Yahweh' at 2:1 and 2:11","inhabitants of the land at 2:1 (as at 1:2 and 1:14)","no addressee after 2:1","WEB sentence runs from 2:1 into 2:2","closing question at 2:11","utterance formula at 2:12, only here in Joel"],
 device=("The host is spoken of in the singular in the Hebrew, as the writer reads the forms, where WEB has 'them' ({h 2.3|0:1}, {w 2.3|A fire devours before them}) (EXTRACTED for the words, INFERRED for the number). 'Before it' recurs through the description: {h 2.3|0:1}, {h 2.6|0:1}, {h 2.10|0:1}, and last of Yahweh, {h 2.11|3:5} (EXTRACTED). "
  "Comparisons carry the picture: {w 2.4|as the appearance of horses}, {w 2.5|Like the noise of chariots}, {w 2.7|like mighty men}, {w 2.9|like thieves} (EXTRACTED). "
  "Whether the host is the locust swarm of chapter 1 seen again, a human army, or a host beyond both is not decided here; no boundary rests on it. Links back to chapter 1 are read in the text: the fire and flame of 1:19 at 2:3, and the word for 'strong' of 1:6 at 2:2, 2:5 and 2:11 (EXTRACTED). "
  "The second half of 2:10 returns at {r 3.15}: the same six Hebrew words, with different accents (MEASURED by comparing {h 2.10|5:11} with {h 3.15|0:6})."),
 tags=[('2.1','0:3',"alarm; onset"),('2.1','10:14',"the day comes, it is near"),('2.2','9:12',"the host named"),
       ('2.11','0:5',"Yahweh before his army"),('2.11','13:19',"day of Yahweh and closing question"),('2.12','0:2',"next onset")])

# ---------------------------------------------------------------- 6
row(a='2.12',b='2.14',unit_type='call_to_repentance',confidence='medium',parent='PB',frontier=True,
 lit="call to return: a word of Yahweh, the prophet's exhortation grounded in Yahweh's character, and a 'who knows'",
 rationale=(
 "Opens with a turn of time and the only utterance formula in the book: {h 2.12|0:2}, in WEB {w 2.12|Yet even now} and {w 2.12|says Yahweh} (EXTRACTED; the formula word is found in 2:12 alone, MEASURED by a search of the Hebrew column). "
 "Yahweh speaks in the first person, {hw 2.12|2:5|turn to me with all your heart}; from 2:13 the call goes on about him in the third person, {hw 2.13|3:6|and turn to Yahweh, your God}, and gives the reason in his character, {w 2.13|for he is gracious and merciful} (EXTRACTED). "
 "The unit is held together by two verbs. 'Turn' is asked of the people at 2:12 and 2:13 and hoped of God at 2:14; 'relent' is said of God at the end of 2:13 and again at 2:14: {hw 2.14|0:4|Who knows? He may turn and relent} (EXTRACTED). "
 "It closes with the hoped-for blessing, named as {hw 2.14|7:11|a meal offering and a drink offering to Yahweh, your God}: the offerings that 1:9 and 1:13 reported lost (EXTRACTED; the word for meal offering stands at 1:9, 1:13 and 2:14 only, MEASURED). "
 "A petuha follows 2:14, and 2:15 starts again with the opening command of 2:1 (EXTRACTED)."),
 evidence=[('o','2.11',"closing question; no mark after this verse"),
           ('o','2.12',"'yet even now' with utterance formula; onset"),
           ('w','2.12',"first person: turn to me"),
           ('o','2.13',"third person of Yahweh in the call; ground in his character"),
           ('o','2.14',"'who knows': turn and relent; the offerings; close"),
           ('o','2.14',"petuha after this verse: end seam"),
           ('o','2.15',"trumpet command repeated: next onset")],
 alt=("Keep 2:12-17 as one call to repentance, as it is often read: the fasting, weeping and mourning asked at 2:12 are what the assembly of 2:15-17 carries out. Rejected at medium confidence: the petuha stands after 2:14; 2:15 makes a new beginning by repeating the first words of 2:1; 2:12-14 is complete in itself, running from the call to turn to the hope that God will turn; and the two parts differ in kind, an appeal for inward return with its reason against instructions for a public rite with its prayer (EXTRACTED for the mark and the words, INFERRED for the judgement). The parent keeps both under one head. "
      "A second rival cuts after 2:12, where the first person ends and WEB closes its speech mark. Rejected: 2:13 opens with 'and' and a further command in the same chain, and repeats the verb 'turn' (EXTRACTED)."),
 signals=["'Yet even now' at 2:12","utterance formula at 2:12 (only occurrence in Joel)","first person at 2:12, third person of Yahweh at 2:13-14","'turn' at 2:12, 2:13, 2:14","'relent' at 2:13 and 2:14","meal offering and drink offering at 2:14 (as at 1:9, 1:13)","no MT mark between 2:11 and 2:12"],
 device=("WEB closes its speech mark at the end of 2:12 and opens none in 2:13-14, which matches the change of person in the Hebrew; the change is interior to the unit (EXTRACTED). "
  "{w 2.13|Tear your heart and not your garments} sets inward against outward mourning. The description of Yahweh at 2:13 is a formula of confession; its occurrences in other books are outside the working view and are not argued from here. "
  "{w 2.14|and leave a blessing behind him} uses 'behind him', which at 2:3 was said of the host, behind which lay a desert: {h 2.14|5:6}, {h 2.3|3:4} (EXTRACTED for the words, INFERRED for the echo)."),
 tags=[('2.12','0:2',"'and even now', utterance of Yahweh; onset"),('2.12','2:5',"turn to me"),('2.13','3:6',"call repeated in the third person"),
       ('2.14','0:4',"'who knows': both verbs taken up"),('2.14','7:11',"offerings; close"),('2.15','0:3',"next onset")])

# ---------------------------------------------------------------- 7
row(a='2.15',b='2.17',unit_type='call_to_lament',confidence='medium',parent='PB',frontier=True,
 lit="summons to a fast assembly of the whole people, with the prayer the priests are to say",
 rationale=(
 "Opens after the petuha with {hw 2.15|0:3|Blow the trumpet in Zion!}, the three Hebrew words that open 2:1, {h 2.1|0:3} (EXTRACTED). There the horn warned of the host; here it convenes: the next words are {hw 2.15|3:6|Sanctify a fast. Call a solemn assembly.}, the two commands of 1:14, {h 1.14|0:3} (EXTRACTED). "
 "Seven plural commands fill 2:15-16 (in WEB: Blow, Sanctify, Call, Gather, Sanctify, Assemble, Gather) (EXTRACTED and counted). The assembly is to leave no one out: elders, children, infants at the breast, {w 2.16|Let the bridegroom go out of his room} (EXTRACTED). "
 "2:17 gives the priests their place and their words, {hw 2.17|8:11|Spare your people, Yahweh}, and the unit ends when the quoted prayer ends, on the nations' taunt {w 2.17|Where is their God?} (EXTRACTED). "
 "2:18 is no longer command or prayer. It reports: {hw 2.18|0:3|Then Yahweh was jealous for his land} (EXTRACTED). The change from what the people are to do to what Yahweh did is the end seam, and it is the turning point of the book (INFERRED). "
 "The Hebrew has no mark after 2:17; the seam rests on the change of form (EXTRACTED for the absence, INFERRED for the seam)."),
 evidence=[('o','2.14',"petuha after this verse: front seam"),
           ('o','2.15',"trumpet command of 2:1 repeated; fast and assembly as at 1:14; onset"),
           ('w','2.16',"the whole people gathered"),
           ('o','2.17',"priests' prayer; closes on the quoted taunt"),
           ('o','2.18',"report of Yahweh's response: next onset; no mark before it")],
 alt=("Join 2:15-17 to 2:12-14 as one call to repentance (2:12-17). Rejected at medium confidence for the reasons given in the previous row: the petuha after 2:14, the fresh start with the words of 2:1, and the difference between an appeal to return and the ordering of a rite (EXTRACTED for mark and words, INFERRED for the judgement). "
      "A second rival follows the received Hebrew paragraph, which runs unmarked from the petuha after 2:14 to the setuma after 2:27, and reads summons and answer together. Rejected: 2:18 changes speaker, form and time, from commands about what is to be done to a report and a promise (EXTRACTED for the forms, INFERRED for the seam)."),
 signals=["trumpet command at 2:15 (as at 2:1)","fast and assembly commands at 2:15 (as at 1:14)","seven plural commands in 2:15-16","quoted prayer at 2:17","quoted taunt inside the prayer at 2:17","report form begins at 2:18","no MT mark after any verse from 2:15 to 2:26"],
 device=("The prayer's two requests are taken up by the answer: {w 2.17|don’t give your heritage to reproach} is met by {w 2.19|I will no more make you a reproach among the nations} (EXTRACTED; the Hebrew word for reproach stands at 2:17 and 2:19 only, MEASURED). "
  "WEB renders {h 2.17|14:16} as {w 2.17|that the nations should rule over them}; the Hebrew can also be read as 'a byword among the nations'. The alternative is noted and nothing is argued from it. "
  "The priests bear the same Hebrew title as at 1:9 ({h 2.17|5:7}, {h 1.9|7:9}; WEB {w 2.17|the ministers of Yahweh}). 'Your people' and 'your heritage' (2:17) return as 'my people' and 'my heritage' in Yahweh's mouth at {r 3.2} (EXTRACTED)."),
 tags=[('2.15','0:3',"trumpet in Zion; onset"),('2.15','3:6',"fast and assembly"),('2.17','8:11',"spare your people"),
       ('2.17','19:21',"'where is their God': close"),('2.18','0:3',"next onset: report")])

# ---------------------------------------------------------------- 8
row(a='2.18',b='2.20',unit_type='salvation_oracle',confidence='medium',parent='PC',frontier=True,
 lit="report of Yahweh's change toward land and people, with his answer: food restored, reproach ended, the northerner removed",
 rationale=(
 "Opens with a report in the past, {hw 2.18|0:3|Then Yahweh was jealous for his land}, {hw 2.18|3:5|and had pity on his people.}, and a speech introduction, {h 2.19|0:4}, {w 2.19|Yahweh answered his people} (EXTRACTED). "
 "The answer is Yahweh's own speech in the first person. It gives back what chapter 1 lost, {hw 2.19|4:10|I will send you grain, new wine, and oil} (the three products of 1:10); it grants the priests' prayer, {w 2.19|I will no more make you a reproach among the nations}; and it removes the enemy, {w 2.20|But I will remove the northern army far away from you} (EXTRACTED). "
 "The unit closes when the speech closes. WEB ends its speech mark after {w 2.20|and its bad smell will rise.}, and a short clause of comment follows, {hw 2.20|17:20|Surely he has done great things.} (EXTRACTED). "
 "2:21 is a new address by another voice: {hw 2.21|0:2|Land, don’t be afraid.} The one addressed is now the land and no longer the people, and Yahweh is spoken of, {w 2.21|for Yahweh has done great things} (EXTRACTED for the words, INFERRED for the seam). "
 "Neither seam has a Hebrew mark; both rest on form."),
 evidence=[('o','2.17',"quoted prayer ends; no mark after this verse"),
           ('o','2.18',"report: Yahweh jealous for his land, pity on his people; onset"),
           ('o','2.19',"speech introduction and first-person answer"),
           ('w','2.19',"the three products restored; reproach ended"),
           ('o','2.20',"the northerner removed; speech ends; comment clause; close"),
           ('o','2.21',"address to the land, Yahweh in the third person: next onset")],
 alt=("Keep 2:18-27 as one answer of Yahweh. This is the strongest rival and the received layers favour it: the Hebrew has no mark until the setuma after 2:27, the first-person promises of 2:25-27 continue those of 2:19-20, and the report of 2:18 names both {w 2.18|his land} and {w 2.18|his people}, which 2:19-20 (people) and 2:21-22 (land and animals) then take in turn. Rejected at medium confidence: at 2:21 the addressee changes (land, animals, then the children of Zion), the voice changes (Yahweh in the third person through 2:23), and the form changes to a threefold 'do not fear / be glad' with reasons; 2:20 ends a speech (EXTRACTED for each, INFERRED for the weight). The parent holds the two units as one answer."),
 signals=["report form at 2:18","speech introduction at 2:19","first person of Yahweh at 2:19-20","grain, new wine, oil at 2:19 (as at 1:10)","'reproach' at 2:19 (as at 2:17)","WEB speech mark closes inside 2:20","'has done great things' at the end of 2:20 and of 2:21","no MT mark after 2:17 or 2:20"],
 device=("The clause that ends 2:20 returns as the ground of 2:21 with Yahweh named as subject: {h 2.20|17:20} and {h 2.21|4:7} (EXTRACTED; the verb stands in these two verses only, MEASURED). In 2:20 the subject is unnamed; WEB's 'he' may be read of the northerner or of Yahweh. The identification is not decided here; the repetition joins the two units as a catchword whichever is meant (INFERRED). "
  "{w 2.20|the northern army} renders one Hebrew word, 'the northerner', {h 2.20|0:1}; who is meant is not argued. The two seas of 2:20 are in the Hebrew the 'front' and the 'hinder' sea, which WEB renders eastern and western (EXTRACTED: {h 2.20|8:10}, {h 2.20|11:13}). "
  "Whether 2:18 reports a past response or should be read as a promise is a known question; this draft follows the past sense that WEB also gives and argues the seam from the change from command to report, which holds under either reading."),
 tags=[('2.18','0:3',"report; onset"),('2.19','0:4',"speech introduction: 'answered and said to his people'"),('2.19','4:10',"grain, new wine, oil"),
       ('2.20','0:1',"'the northerner'"),('2.20','17:20',"comment clause after the speech; close"),('2.21','0:2',"next onset")])

# ---------------------------------------------------------------- 9
row(a='2.21',b='2.27',unit_type='salvation_oracle',confidence='medium',parent='PC',frontier=True,
 lit="call to fearlessness and joy addressed to land, animals and the children of Zion, passing into Yahweh's promise of restitution and closing on the recognition formula",
 rationale=(
 "Opens with the first of three addresses built alike, each with a reason introduced by 'for'. To the land: {hw 2.21|0:2|Land, don’t be afraid.}, {w 2.21|for Yahweh has done great things}. To the animals: {hw 2.22|0:3|Don’t be afraid, you animals of the field}, {w 2.22|for the pastures of the wilderness spring up}. To the people: {h 2.23|0:4}, {w 2.23|Be glad then, you children of Zion}, {w 2.23|for he gives you the early rain in just measure} (EXTRACTED). "
 "The third address does not stop. Its plural 'you' is still the addressee in 2:25, 2:26 and 2:27 (EXTRACTED), while the voice passes from speech about Yahweh to Yahweh's own: {hw 2.25|0:3|I will restore to you the years}. In 2:26 both voices stand in one verse, {w 2.26|the name of Yahweh, your God} and {w 2.26|my people} (EXTRACTED). "
 "The unit closes on the recognition formula, {hw 2.27|0:5|You will know that I am among Israel}, and on a refrain: {h 2.27|10:13}, {w 2.27|and my people will never again be disappointed.}, the same Hebrew clause that ends 2:26 (MEASURED: the two slices are equal). "
 "A setuma follows 2:27, and {r 2.28} opens with a new formula of time, {hw 2.28|0:2|It will happen afterward} (EXTRACTED)."),
 evidence=[('o','2.20',"Yahweh's speech ends; no mark after this verse"),
           ('o','2.21',"address to the land: do not fear, be glad; onset"),
           ('o','2.22',"address to the animals"),
           ('o','2.23',"address to the children of Zion; plural 'you' begins"),
           ('o','2.25',"first person of Yahweh: restitution for the locust years"),
           ('o','2.26',"refrain, first time"),
           ('o','2.27',"recognition formula and refrain; close"),
           ('o','2.27',"setuma after this verse: end seam"),
           ('o','2.28',"'it will happen afterward': next onset")],
 alt=("Cut at 2:24/2:25, where Yahweh begins to speak in the first person: 2:21-24 as the prophet's song and 2:25-27 as a divine promise. Rejected at medium confidence: the 'you' addressed from 2:23 is the same through 2:27; 2:25 begins with 'and' and a verb that continues the promises of 2:24 (the writer's reading of {h 2.25|0:1}, INFERRED); and 2:26 mixes the two voices, so no clean line between them can be drawn (EXTRACTED). "
      "The other rival is to join the unit to 2:18-20 as one answer (2:18-27), weighed in the previous row. WEB's stanza break and opening speech mark before 2:23 are not followed: they fall between the second and third of the three matched addresses, and 2:23 speaks of Yahweh in the third person (EXTRACTED for the layout, INFERRED for the weight)."),
 signals=["'do not fear' at 2:21 and 2:22","'be glad and rejoice' at 2:21 and 2:23","three addressees: land, animals, children of Zion","'for' reason in each of 2:21, 2:22, 2:23","first person of Yahweh from 2:25","four locust terms at 2:25 (as at 1:4)","recognition formula at 2:27 (again at {r 3.17})","refrain at the end of 2:26 and 2:27","WEB speech mark opens at 2:23"],
 device=("The unit reverses chapter 1 point by point (EXTRACTED for the words, INFERRED for the design): the land that mourned ({w 1.10|The land mourns}) is told to be glad; the field animals that panted (1:20) are told not to fear, and the wilderness pastures burned at 1:19-20 turn green; vine and fig tree, ruined at 1:7 and withered at 1:12, {w 2.22|yield their strength}; the vats hold {w 2.24|new wine and oil}; and the four locust terms of 1:4 are named once more as {w 2.25|my great army, which I sent among you}. "
  "The pair of verbs 'be glad and rejoice' stands at 2:21 in the feminine singular and at 2:23 in the plural, as the writer reads the forms ({h 2.21|2:4}, {h 2.23|2:4}); the matching nouns stood at 1:16, where joy had been cut off, {h 1.16|7:9} (EXTRACTED for the words, INFERRED for the forms). "
  "WEB's {w 2.23|the early rain in just measure} renders {h 2.23|8:10}, which has also been read as 'the teacher for righteousness'; the alternative is noted and nothing is argued from it. "
  "WEB opens a speech mark at 2:23 and does not close it before it opens the next at {r 2.28}; translation layout (EXTRACTED)."),
 tags=[('2.21','0:2',"'do not fear, land'; onset"),('2.22','0:3',"'do not fear, animals of the field'"),('2.23','0:4',"'children of Zion, be glad and rejoice'"),
       ('2.25','0:3',"first person: 'I will repay you the years'"),('2.27','0:5',"recognition formula"),('2.27','10:13',"refrain; close"),('2.28','0:2',"next onset")])

# ---------------------------------------------------------------- 10
row(a='2.28',b='2.32',unit_type='salvation_oracle',confidence='high',parent='PD',frontier=False,
 lit="promise for the time after: the Spirit poured out on all, signs before the day of Yahweh, and rescue on Zion for those who call",
 rationale=(
 "Opens with a formula that sets what follows later than the restoration just promised: {hw 2.28|0:2|It will happen afterward} (EXTRACTED). "
 "Three steps follow. The Spirit: {hw 2.28|2:5|I will pour out my Spirit on all flesh}, with the same clause repeated as the last words of {r 2.29}, {h 2.29|5:7}, so that the two verses are framed by it (EXTRACTED). "
 "The signs: {w 2.30|I will show wonders in the heavens and in the earth}, the sun dark and the moon blood, {hw 2.31|5:11|before the great and terrible day of Yahweh comes.} "
 "The rescue, introduced by a second 'it will happen', {h 2.32|0:1}: {w 2.32|whoever will call on Yahweh’s name shall be saved} (EXTRACTED). "
 "The unit closes on {hw 2.32|14:18|and among the remnant, those whom Yahweh calls.}; the verb 'call' stands near the start of {r 2.32} with the people as subject and is its last word with Yahweh as subject (EXTRACTED: {h 2.32|2:3}, {h 2.32|17:18}). "
 "The next verse sets a new frame of time, {hw 3.1|0:6|For, behold, in those days, and in that time}, and turns from Judah's own people to {w 3.2|all nations} (EXTRACTED for the words, INFERRED for the seam). "
 "The span is the whole of MT chapter 3; the chapter numbers of neither witness are used as evidence."),
 evidence=[('o','2.27',"setuma after this verse: front seam"),
           ('o','2.28',"'it will happen afterward'; outpouring of the Spirit; onset"),
           ('o','2.29',"the outpouring clause repeated"),
           ('w','2.30',"wonders in heaven and earth"),
           ('o','2.31',"before the day of Yahweh"),
           ('o','2.32',"second 'it will happen'; rescue on Zion; 'call' at start and end; close"),
           ('o','3.1',"new formula of time with 'behold': next onset; no mark before it")],
 alt=("Join {r 2.28-2.32} to {r 3.1-3.3}, or to all that follows: {r 3.1} begins with 'For', and its {w 3.1|in those days} takes up the same phrase of {r 2.29} (the Hebrew phrase stands in these two verses only, MEASURED), and the Hebrew has no mark after {r 2.32}. Rejected: {r 2.32} is rounded off by the verb 'call' and by the promise of escape; {r 3.1} has its own full opening with 'behold' and a doubled phrase of time; and the subject changes from the gift to Israel's sons and daughters to the trial of the nations (EXTRACTED for the words, INFERRED for the judgement). The connection is kept by the parent. "
      "A finer rival, {r 2.28-2.29} (Spirit) and {r 2.30-2.32} (signs and rescue), is rejected: the first-person chain runs on into {r 2.30} with 'and', and all three steps lead to the day of Yahweh named at {r 2.31} (EXTRACTED)."),
 signals=["'It will happen afterward' at {r 2.28}","outpouring clause at {r 2.28} and {r 2.29}","'in those days' at {r 2.29} (again at {r 3.1})","'day of Yahweh' at {r 2.31}","second 'It will happen' at {r 2.32}","'call' twice in {r 2.32}","first person of Yahweh at {r 2.28-2.30}; Yahweh in the third person at {r 2.31-2.32}"],
 device=("Versification: WEB {r 2.28-2.32} (MEASURED from the working view). The speaker is Yahweh in the first person through {r 2.30}; {r 2.31} and {r 2.32} speak of him in the third person, with the reference {w 2.32|as Yahweh has said}. The change is interior and no cut is made there (EXTRACTED for the persons, INFERRED for the weight). "
  "The word for those who escape, {h 2.32|10:11}, is the word denied to the land before the host at 2:3, {h 2.3|12:13}; it stands in these two verses only (MEASURED). "
  "Sun and moon are darkened in the description at 2:10 and here are changed, sun to darkness and moon to blood, as signs before the day (EXTRACTED). "
  "WEB opens a speech mark at {r 2.28} and does not close it within the unit; translation layout (EXTRACTED). The use of this passage in other books is outside the working view and is not argued from."),
 tags=[('2.28','0:2',"'and it will be afterward'; onset"),('2.28','2:5',"outpouring on all flesh"),('2.29','5:7',"outpouring clause repeated"),
       ('2.31','5:11',"before the day of Yahweh"),('2.32','0:6',"'and it will be: everyone who calls on the name of Yahweh will escape'"),
       ('2.32','14:18',"'whom Yahweh calls'; close"),('3.1','0:6',"next onset")])

# ---------------------------------------------------------------- 11
row(a='3.1',b='3.3',unit_type='oracle_against_nations',confidence='medium',parent='PD',frontier=True,
 lit="announcement of judgment on all nations in the valley of Jehoshaphat, with the charge against them",
 rationale=(
 "Opens with a full formula of time, {hw 3.1|0:6|For, behold, in those days, and in that time}, continued by a clause that names the occasion, {w 3.1|when I restore the fortunes of Judah and Jerusalem} (EXTRACTED). WEB {r 3.1} ends with a comma: the frame of time has its main clause in {r 3.2}, {hw 3.2|0:5|I will gather all nations, and will bring them down into the valley of Jehoshaphat}, and both verses are inside the unit (EXTRACTED). "
 "The announcement is followed by its ground, {w 3.2|and I will execute judgment on them there for my people}, and by the charge: Israel scattered, the land divided, lots cast for the people, children traded (EXTRACTED). "
 "Throughout, the nations are 'they' and 'them'; no one is addressed (EXTRACTED). "
 "The unit closes with the last item of the charge, {hw 3.3|6:10|and sold a girl for wine, that they may drink.} "
 "{r 3.4} then speaks to named peoples in the second person, {hw 3.4|0:5|Yes, and what are you to me, Tyre and Sidon} (EXTRACTED). The change from all nations in the third person to three named regions addressed directly is the end seam (INFERRED). "
 "Neither seam has a Hebrew mark; both rest on formula and address."),
 evidence=[('o','3.1',"formula of time with 'behold'; onset; no mark before it"),
           ('w','3.1',"verse ends with a comma: the sentence continues in the next verse"),
           ('o','3.2',"gathering of all nations; valley of Jehoshaphat; judgment"),
           ('o','3.3',"charge completed; nations in the third person; close"),
           ('o','3.4',"direct address to Tyre, Sidon and Philistia: next onset; no mark before it")],
 alt=("Keep {r 3.1-3.8} as one unit, announcement and a particular case. The case is real: the Hebrew has no mark between {r 3.3} and {r 3.4}, {r 3.4} opens with a connective ({h 3.4|0:1}), and the selling of children at {r 3.3} is the offence charged again at {r 3.6}. Rejected at medium confidence: the person changes from 'they' to 'you' and stays so through {r 3.8}; the addressees change from all nations to Tyre, Sidon and Philistia; {r 3.4-3.8} has its own closing formula; and the gathered nations of {r 3.2} and their valley return at {r 3.12}, after the address to the three regions and not within it (EXTRACTED for each, INFERRED for the weight). "
      "A second rival joins {r 3.1-3.3} to {r 2.28-2.32}, weighed in the previous row."),
 signals=["formula of time at {r 3.1}","'in those days' at {r 3.1} (as at {r 2.29})","WEB sentence runs from {r 3.1} into {r 3.2} and from {r 3.2} into {r 3.3}","valley of Jehoshaphat at {r 3.2} (again at {r 3.12})","nations in the third person in {r 3.2-3.3}","second person address begins at {r 3.4}","no MT mark after {r 2.32} or {r 3.3}"],
 device=("Versification: WEB {r 3.1-3.3} (MEASURED from the working view). The name of the valley and the verb of judging stand side by side and share a root, as the writer reads them: {h 3.2|3:6} (EXTRACTED for the words, INFERRED for the wordplay); the place is not identified and nothing is argued from its location. "
  "'My people' and 'my heritage' ({w 3.2|for my people, and for my heritage, Israel}) take up the priests' 'your people' and 'your heritage' at 2:17 (EXTRACTED). "
  "WEB {r 3.2} ends with a comma after {w 3.2|They have divided my land,} and {r 3.3} continues the sentence; the unit keeps both verses together (EXTRACTED). "
  "In the Hebrew column the word at position 8 of {r 3.1} stands without vowel points ({h 3.1|7:8}); this is a variant site in the witness, named here and not rendered or argued from."),
 tags=[('3.1','0:6',"formula of time; onset"),('3.2','0:5',"gathering of all nations to the valley"),('3.2','3:6',"valley name beside the verb of judging"),
       ('3.3','6:10',"last item of the charge; close"),('3.4','0:5',"next onset: direct address")])

# ---------------------------------------------------------------- 12
row(a='3.4',b='3.8',unit_type='oracle_against_nations',confidence='high',parent='PD',frontier=False,
 lit="address to Tyre, Sidon and Philistia: challenge, charge and a sentence in kind, closed by 'for Yahweh has spoken'",
 rationale=(
 "Opens with a challenge to named peoples: {hw 3.4|0:8|Yes, and what are you to me, Tyre and Sidon, and all the regions of Philistia?} (EXTRACTED). They are addressed as 'you' in each of the five verses: {w 3.4|Will you repay me?}, {w 3.5|you have taken my silver and my gold}, {w 3.6|that you may remove them far from their border}, {w 3.7|where you have sold them}, {w 3.8|your sons and your daughters} (EXTRACTED). "
 "The form is challenge ({r 3.4}), charge ({r 3.5-3.6}: the treasures carried off, the people of Judah and Jerusalem sold to the Greeks) and sentence ({r 3.7-3.8}: the sold are roused, the sellers' children are sold in turn) (EXTRACTED for the content, INFERRED for the form). "
 "A repeated clause binds challenge and sentence, {w 3.4|return your repayment on your own head}, in {r 3.4} and again in {r 3.7}: {h 3.4|18:20}, {h 3.7|7:9} (EXTRACTED). "
 "The unit closes on a formula of divine speech, {hw 3.8|10:13|for Yahweh has spoken it.}; WEB closes its speech mark there and a setuma follows (EXTRACTED). "
 "{r 3.9} begins with a plural command to unnamed heralds about the nations at large, {hw 3.9|0:2|Proclaim this among the nations} (EXTRACTED)."),
 evidence=[('o','3.3',"charge against all nations ends; no mark after this verse"),
           ('o','3.4',"direct address to Tyre, Sidon and Philistia; onset"),
           ('w','3.6',"Judeans sold to the Greeks"),
           ('o','3.7',"sentence begins; repayment clause repeated"),
           ('o','3.8',"sellers' children sold; 'for Yahweh has spoken'; close"),
           ('o','3.8',"setuma after this verse: end seam"),
           ('o','3.9',"command to proclaim among the nations: next onset")],
 alt=("Join {r 3.4-3.8} to {r 3.1-3.3} as one unit ({r 3.1-3.8}), on the grounds weighed in the previous row: no Hebrew mark at the front seam, a connective at {r 3.4}, and the shared offence of selling children. Rejected: second person address to three named regions through all five verses, a form complete in itself, and a closing formula with a setuma (EXTRACTED for each, INFERRED for the judgement). "
      "The passage is often judged a prose expansion that interrupts {r 3.1-3.3} and {r 3.9-3.17}; that is a judgement about the book's growth (REPORTED from general scholarship, not checked here), and a tiling of the received text keeps the verses where they stand as their own unit."),
 signals=["direct address to Tyre, Sidon, Philistia at {r 3.4}","second person plural in each of {r 3.4}, {r 3.5}, {r 3.6}, {r 3.7}, {r 3.8}","repayment clause at {r 3.4} and {r 3.7}","'sell' at {r 3.6}, {r 3.7}, {r 3.8} (and {r 3.3})","closing formula 'for Yahweh has spoken' at {r 3.8}","WEB speech mark opens at {r 3.4} and closes at {r 3.8}","no MT mark after {r 3.3}"],
 device=("Versification: WEB {r 3.4-3.8} (MEASURED from the working view). The punishment mirrors the offence: those who sold Judah's children far off to the Greeks ({r 3.6}) have their own children sold through Judah {w 3.8|to a faraway nation}; the same root for 'far', as the writer reads the two forms, stands in both verses ({h 3.6|8:9}, {h 3.8|9:10}) (EXTRACTED for the words, INFERRED for the root and the design). "
  "WEB sets these verses as poetry lines like the rest of the book; the long clauses of {r 3.5-3.8} read as prose to many, a point of translation layout on which no boundary rests here. "
  "WEB {r 3.5} ends with a comma and {r 3.7} with a semicolon; the sentences continue inside the unit (EXTRACTED). "
  "The Hebrew verb behind 'stir up' at {r 3.7}, {h 3.7|1:2}, returns in the summons at {r 3.9}, {h 3.9|4:5}, and {r 3.12}, {h 3.12|0:1} (EXTRACTED; that it links the units is INFERRED)."),
 tags=[('3.4','0:8',"challenge to Tyre, Sidon, Philistia; onset"),('3.4','17:20',"repayment clause, first time"),('3.7','6:9',"repayment clause, second time"),
       ('3.8','10:13',"'for Yahweh has spoken'; close"),('3.9','0:2',"next onset")])

# ---------------------------------------------------------------- 13
row(a='3.9',b='3.17',unit_type='oracle_against_nations',confidence='medium',parent='PD',frontier=True,
 lit="the nations summoned to war and judged in the valley: summons, harvest command, the day of Yahweh at the valley of decision, Yahweh's roar from Zion and the recognition formula",
 rationale=(
 "Opens after the setuma with a command to heralds, {hw 3.9|0:2|Proclaim this among the nations}, and returns to the scene announced at {r 3.2}: all the nations, gathered to one valley (EXTRACTED). "
 "One scene unfolds in four steps. (1) {r 3.9-3.11}, the summons to arms: {hw 3.9|2:4|Prepare for war!}, {w 3.10|Beat your plowshares into swords}, with a short prayer set beside it, {hw 3.11|5:9|Cause your mighty ones to come down there, Yahweh.} "
 "(2) {r 3.12-3.13}, Yahweh's own word: {w 3.12|for there I will sit to judge all the surrounding nations}, and the command to reap and tread, {hw 3.13|0:5|Put in the sickle; for the harvest is ripe.} "
 "(3) {r 3.14-3.16}, the day itself: {hw 3.14|0:4|Multitudes, multitudes in the valley of decision!}, the lights of heaven dark, {hw 3.16|0:3|Yahweh will roar from Zion}, and shelter for his people. "
 "(4) {r 3.17}, the outcome: {hw 3.17|0:5|So you will know that I am Yahweh, your God} (EXTRACTED). "
 "The place holds the steps together: the valley is named at {r 3.12} and twice at {r 3.14}, and the nations 'round about' stand at {r 3.11} and {r 3.12} (EXTRACTED). "
 "The unit closes as 2:21-27 closed. The recognition formula stands in the book at 2:27 and {r 3.17} only (MEASURED by a search of the Hebrew column); each time a setuma follows, and each time the next verse opens with 'it will happen', {h 2.28|0:1} and {h 3.18|0:1} (EXTRACTED). The last words are {w 3.17|and no strangers will pass through her any more.}"),
 evidence=[('o','3.8',"setuma after this verse: front seam"),
           ('o','3.9',"command to proclaim; summons to war; onset"),
           ('o','3.11',"nations round about gathered; prayer aside"),
           ('o','3.12',"valley of Jehoshaphat; Yahweh sits to judge"),
           ('o','3.13',"harvest and winepress commands"),
           ('o','3.14',"exclamation over the crowds; valley of decision; the day near"),
           ('o','3.16',"Yahweh roars from Zion; refuge for his people"),
           ('o','3.17',"recognition formula; Jerusalem holy; close"),
           ('o','3.17',"setuma after this verse: end seam"),
           ('o','3.18',"opening formula 'in that day': next onset")],
 alt=("Cut at {r 3.13}/{r 3.14}: {r 3.9-3.13} as the summons, carried by commands and ending with WEB's closing speech mark, and {r 3.14-3.17} as the description of the day, opening with an exclamation that has no verb. This is the strongest rival. Rejected at medium confidence: the valley and the gathered nations continue across the cut, and the multitudes of {r 3.14} are most naturally the nations summoned in {r 3.11-3.12} (INFERRED); the Hebrew has marks before {r 3.9} and after {r 3.17} and none between (EXTRACTED); and {r 3.9-3.13} already holds changes of voice as large as the one at {r 3.14} (the prayer of {r 3.11}, the first person of {r 3.12}), so that change alone does not mark a new unit (INFERRED). "
      "A second rival ends the unit at {r 3.16} and begins the last unit at {r 3.17}: WEB opens a speech mark at {r 3.17} that closes only at {r 3.21}, the first person returns there, and 'dwelling in Zion' at {r 3.17} would answer the last line of the book. Rejected: the knowing of {r 3.17} is the result of the acts of {r 3.16} and is joined to them by 'and'; the same formula closes a unit at 2:27; the setuma stands after {r 3.17}; and {r 3.18} has its own opening formula (EXTRACTED for the words and the mark, INFERRED for the judgement)."),
 signals=["command to proclaim at {r 3.9}","valley of Jehoshaphat at {r 3.12}; valley of decision twice at {r 3.14}","'surrounding nations' at {r 3.11} and {r 3.12}","'day of Yahweh' at {r 3.14}","recognition formula at {r 3.17} (as at 2:27)","WEB speech marks: open {r 3.9}, close {r 3.11}; open {r 3.12}, close {r 3.13}; open {r 3.17}","first person of Yahweh at {r 3.12} and {r 3.17}","WEB {r 3.10} carries no line mark at its start (it continues the line of {r 3.9})"],
 device=("Versification: WEB {r 3.9-3.17} (MEASURED from the working view). The summons turns the language of the fast upside down: the verb of {w 3.9|Prepare for war!} is the verb of 'sanctify a fast' at 1:14 and 2:15 ({h 3.9|2:3}, {h 1.14|0:1}, {h 2.15|3:4}) (EXTRACTED). "
  "Harvest words that stood for plenty now stand for judgment: the overflowing vats of 2:24 return at {r 3.13} with the same verb and noun, {h 2.24|3:5} and {h 3.13|9:11} (EXTRACTED for the words, INFERRED for the turn). "
  "{r 3.14} repeats the ground clause of 1:15 exactly (MEASURED: {h 3.14|4:8} equals {h 1.15|2:6}), and {r 3.15} repeats the second half of 2:10 in the same six words (MEASURED). The day that threatened Zion in 1:15 and 2:1-11 here falls on the nations (INFERRED). "
  "Who is commanded at {r 3.13} is not stated; the mighty ones asked for at {r 3.11} are a likely reading (INFERRED) and nothing rests on it. Sayings in other books that resemble {r 3.10} and {r 3.16} are outside the working view and are not argued from. "
  "{w 3.17|dwelling in Zion, my holy mountain} takes up {w 2.1|in my holy mountain} from the alarm, and the same two Hebrew words for 'dwelling in Zion' end the book at {r 3.21} ({h 3.17|5:7}, {h 3.21|4:6}) (EXTRACTED)."),
 tags=[('3.9','0:2',"command to proclaim; onset"),('3.9','2:4',"'sanctify war'"),('3.12','3:5',"valley of Jehoshaphat"),
       ('3.13','0:5',"sickle and harvest"),('3.14','0:4',"exclamation: crowds, valley of decision"),('3.14','4:8',"ground clause, as at 1:15"),
       ('3.16','0:3',"Yahweh roars from Zion"),('3.17','0:5',"recognition formula; close"),('3.18','0:3',"next onset")])

# ---------------------------------------------------------------- 14
row(a='3.18',b='3.21',unit_type='salvation_oracle',confidence='high',parent='PD',frontier=True,
 lit="closing promise 'in that day': the land flowing, Egypt and Edom desolate, Judah inhabited for ever, Yahweh dwelling in Zion",
 rationale=(
 "Opens after the setuma with {hw 3.18|0:3|It will happen in that day}; the phrase 'in that day' stands here alone in the book (MEASURED by a search of the Hebrew column and of WEB). "
 "The promise is built as a contrast. Judah's land flows: {w 3.18|the mountains will drop down sweet wine}, {w 3.18|all the brooks of Judah will flow with waters}, and a spring comes from Yahweh's house ({r 3.18}). Egypt and Edom are laid waste for violence done to Judah ({r 3.19}). Then, set against them, {hw 3.20|0:3|But Judah will be inhabited forever} (EXTRACTED). "
 "The unit and the book close on a last word of Yahweh in the first person and its ground: {w 3.21|I will cleanse their blood}, {hw 3.21|3:6|for Yahweh dwells in Zion.} (EXTRACTED). "
 "The front seam has both received layers and the form on its side: the setuma after {r 3.17}, the opening formula, and the close of the preceding unit on the recognition formula (EXTRACTED for the mark and the words, INFERRED for the seam)."),
 evidence=[('o','3.17',"recognition formula closes the preceding unit; setuma after this verse: front seam"),
           ('o','3.18',"opening formula 'in that day'; the land flowing; onset"),
           ('o','3.19',"Egypt and Edom a desolation"),
           ('o','3.20',"Judah and Jerusalem inhabited for ever"),
           ('o','3.21',"'Yahweh dwells in Zion'; close of unit and book")],
 alt=("Begin the unit at {r 3.17}: WEB opens there a speech mark that it closes at the end of {r 3.21}, Yahweh speaks in the first person at {r 3.17} and again at {r 3.21}, and 'dwelling in Zion' would then stand in the first and the last verse. Rejected: the setuma stands after {r 3.17} and not before it; {r 3.17} begins with 'and you will know', which depends on what precedes it; the same formula ends a unit at 2:27, where a setuma and an 'it will happen' follow just as they do here; and {r 3.18} has the fuller opening (EXTRACTED for the mark and the words, INFERRED for the judgement). The two statements that Yahweh dwells in Zion are read as matching closes of two adjacent units. "
      "A finer rival, {r 3.18} alone and {r 3.19-3.21}, is rejected: {r 3.19} has no formula or address of its own, and {r 3.20} needs {r 3.19} as its foil (EXTRACTED for the absence, INFERRED for the contrast)."),
 signals=["opening formula at {r 3.18} (the only 'in that day' in Joel)","contrast: Judah's land ({r 3.18}), Egypt and Edom ({r 3.19}), Judah ({r 3.20})","first person of Yahweh at {r 3.21}","'Yahweh dwells in Zion' at {r 3.21} (as at {r 3.17})","WEB speech mark opened at {r 3.17} closes at {r 3.21}"],
 device=("Versification: WEB {r 3.18-3.21} (MEASURED from the working view). The ending answers the beginning of the book (EXTRACTED for the words, INFERRED for the design): the sweet wine cut off from the drinkers at 1:5 drips from the mountains ({h 1.5|6:7}, {h 3.18|5:6}; the word stands in these two verses only, MEASURED); the brooks dried up at 1:20 run with water ({h 1.20|6:8}, {h 3.18|9:13}; likewise these two verses only, MEASURED); and the house of Yahweh, emptied of offerings at 1:9, is the source of a spring. "
  "The 'desolate wilderness' left behind the host at 2:3 is now Edom's lot: {h 2.3|10:12}, {h 3.19|4:6} (EXTRACTED). 'From generation to generation' at {r 3.20} uses the words that end 2:2 ({h 3.20|4:6}, {h 2.2|20:22}) (EXTRACTED). "
  "{r 3.21} is difficult: WEB's {w 3.21|that I have not cleansed} follows the Hebrew as it stands ({h 3.21|0:3}); other readings exist and nothing is argued from the verse beyond its last clause. Where the 'valley of Shittim' lies is not argued."),
 tags=[('3.18','0:3',"'and it will be in that day'; onset"),('3.18','3:6',"mountains drip sweet wine"),('3.19','0:3',"Egypt a desolation"),
       ('3.20','0:3',"Judah inhabited for ever"),('3.21','3:6',"'and Yahweh dwells in Zion'; close of the book")])
