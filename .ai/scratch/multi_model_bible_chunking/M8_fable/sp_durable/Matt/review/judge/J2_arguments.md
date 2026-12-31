# J2. The arguments

Open this only after your own division is saved. The divisions of a place are numbered in a shuffled order; the order means nothing. Each reason is an exact excerpt of what someone wrote about that division, cut where it spoke of something else; tags that show how a statement was sourced are taken out. A long list is not a stronger case. A division without a reason was not argued by anyone and is there because the text allows it. The arguments were written by different hands and can be wrong: the facts under each place are checked, the reasoning is yours to test. Nothing here says which division is in use or how many argued for one, and you need not guess. You may also choose a division nobody proposed.

# How to write your ruling: DRAFT.json now, RULING.json in step 3

```
{"formula_rule": "<the one rule you applied to 7:28, 11:1, 13:53, 19:1 and 26:1, and the evidence for it>",
 "formula_exceptions": "<only if one of the five is treated otherwise: which, and why from the text>",
 "places": [{"place": "A", "division": ["Matt.C.V-Matt.C.V", "Matt.C.V-Matt.C.V"], "closeness": "clear | close | very close",
             "why": "<the reasons from the text, on both sides of each edge>",
             "words": [{"ref": "C:V", "words": "<the words your reason leans on most>"}, {"ref": "C:V", "words": "..."}],
             "against": "<the strongest other division, and why it loses>",
             "would_change": "<what, if it were shown, would change this ruling>",
             "own_first": "<how this compares with your own division in FIRST.json, and why it moved if it did>",
             "changed_after_rows": "<RULING.json only, and only where it differs from DRAFT.json>"}],
 "rows_false": [{"decision_id": "M8-Matt-nnn", "text": "<exact words>", "why": "..."}],
 "open_questions": [{"verse": "C:V", "what": "..."}]}
```

The thirteen places are A, B, C, D, E, F, G, H, I, J, K1, K2 and L, each once; a place's letter is its passage in J1. `division` lists the units of the place in
order, without a gap; it may run on past the place's end where your ruling needs it, but in step 3 it must then reach the end of the last row it touches. A
division of one unit is a list of one. `words` are copied from J1, two entries or more, and the checker refuses words that do not stand in that verse. `closeness`:
`clear`, no other division is a serious one; `close`, a real rival, and you can say why it loses; `very close`, you could have gone the other way. `rows_false`
belongs to step 3 and names only statements that are false about the text; an empty list is a good answer.

# Part 1. The five closing formulas, to be ruled on together (7:28, 11:1, 13:53, 19:1, 26:1)

At the end of each of the five long speeches Matthew writes that Jesus had finished. The question is one: does that sentence stay with the speech's last sayings, stand as a unit of its own, or open what follows? Rule on all five by one rule, or give the textual reason why one of them differs.

*What this book's own plan says (ours; it does not decide the text, and it is quoted so that you can weigh it as one argument):*
- D1 DISCOURSE_ENDING (7:28, 11:1, 13:53, 19:1, 26:1) closes the discourse before it and stays with it; it never opens a parent or a row. Where the closure's own clause governs the next verse, that verse stays with it: 7:29 (a γὰρ clause on the crowds' astonishment), 19:2 (kept with the closure as INFERRED from the closure's tier-1 status; its ἐκεῖ refers to the region 19:1 reaches, so it is not evidence for the tie; rival 18:35/19:1, §5 a2 note) and 26:2 (the speech that 26:1's main verb εἶπεν introduces). So the closure seams are 7:29/8:1, 11:1/11:2, 13:53/13:54, 19:2/19:3 and 26:2/26:3.
- C1 device onsets: no row starts at a verse of cal_no_onset.verses_web; a row containing 4:17 or 16:21 starts there unless its rationale names the rival and grade C. Must-fail: a row starting at 26:1, or at 2:23.
- C7 discourse closures: 7:28-29, 11:1, 13:53, 19:1-2 and 26:1-2 each end the row that holds them, inside the discourse's parent. Must-fail: a row 26:1-26:5.
- Granularity: a row is the smallest unit with a text-signalled onset and, on its far side, a closing or a change of speaker, addressee, place or time. Working target: 2 to 8 verses a row (ASSUMED; a target, not a gate). A one-verse row is allowed for a discourse closure (11:1, 13:53) and a summary statement.
- Note: the first of these forbids a row that opens on the formula, while the last allows a row that is the formula alone.

For reference, how the narrator opens the first of the five speeches:

## 5:1
RP: Ἰδὼν δὲ τοὺς ὄχλους, ἀνέβη εἰς τὸ ὄρος· καὶ καθίσαντος αὐτοῦ, προσῆλθον αὐτῷ οἱ μαθηταὶ αὐτοῦ·
SBL: Ἰδὼν δὲ τοὺς ὄχλους ἀνέβη εἰς τὸ ὄρος· καὶ καθίσαντος αὐτοῦ προσῆλθαν αὐτῷ οἱ μαθηταὶ αὐτοῦ·
WEB: Seeing the multitudes, he went up onto the mountain. When he had sat down, his disciples came to him.

## 5:2
RP: καὶ ἀνοίξας τὸ στόμα αὐτοῦ, ἐδίδασκεν αὐτούς, λέγων,
SBL: καὶ ἀνοίξας τὸ στόμα αὐτοῦ ἐδίδασκεν αὐτοὺς λέγων·
WEB: He opened his mouth and taught them, saying,

## Place B: 7:24-7:29

**Division B-1: 7:24-7:29**
- ... the phrase for these words is in 7:24, 7:26 and 7:28, said twice by the speaker and then by the narrator, so the comparison and the formula are tied by wording ...

**Division B-2: 7:24-7:27 | 7:28-7:29**
- The comparison of the builders is speech and ends at 7:27 on the fall of the house; at 7:28 the narrator returns with Matthew's closing formula (Καὶ ἐγένετο ὅτε συνετέλεσεν ὁ Ἰησοῦς τοὺς λόγους τούτους) and its reason in 7:29.
- ... that phrase at 7:28 names the whole speech from 5:3, not the builders, and the narrator's formula closes the speech as 5:1-5:2 opened it.

*Checked by script (facts, for no side):*
- Paragraph marks from 7:24 to 8:1: RP starts paragraphs at 7:28 (inside a verse: none); WEB at 7:24, 7:28, 8:1 (inside a verse: none).
- "These words" (τοὺς λόγους τούτους) stands at 7:24, 7:26 and 7:28, and also in the formula at 19:1 and 26:1.

## Place C: 10:40-11:1

**Division C-1: 10:40-11:1**
- ... it names the twelve of 10:1-5 and the orders they were given, so it ends what 10:5 began ...
- With 11:2 the person, the place and the question are new, "Ὁ δὲ Ἰωάννης ἀκούσας ἐν τῷ δεσμωτηρίῳ" (11:2).

**Division C-2: 10:40-10:42 | 11:1-11:6**
- (no reason was written for this one)

**Division C-3: 10:40-10:42 | 11:1**
- At 11:1 the narrator returns with Matthew's closing formula (Καὶ ἐγένετο ὅτε ἐτέλεσεν ὁ Ἰησοῦς διατάσσων τοῖς δώδεκα μαθηταῖς αὐτοῦ) and a departure (μετέβη ἐκεῖθεν).
- ... what 11:1 looks back on is the whole speech from 10:5, not the three sayings on welcome, and the voice changes from speaker to narrator.
- The sayings on welcome are speech and end on the amen of 10:42 (οὐ μὴ ἀπολέσῃ τὸν μισθὸν αὐτοῦ).

*Checked by script (facts, for no side):*
- Paragraph marks from 10:40 to 11:2: RP starts paragraphs at 10:40, 11:2 (inside a verse: none); WEB at 10:40, 11:1, 11:2 (inside a verse: none).

*From this book's own plan (ours; it does not decide the text):*
- ... a one-verse row is small.

## Place E: 13:51-13:58

**Division E-1: 13:51-13:52 | 13:53 | 13:54-13:58**
- (no reason was written for this one)

**Division E-2: 13:51-13:52 | 13:53-13:58**
- 'μετῆρεν ἐκεῖθεν' runs straight into 'καὶ ἐλθὼν', RP pilcrow at 13:53, WEB breaks there too ...
- RP's pilcrow is at 13:53 and not at 13:54.
- In RP 13:53 ends with a raised point and 13:54 runs on with 'and coming' ...

**Division E-3: 13:51-13:53 | 13:54-13:58**
- ... the closing formula Καὶ ἐγένετο ὅτε ἐτέλεσεν closes its speech at 7:28, 11:1, 19:1 and 26:1.
- 13:53/13:54 falls between leaving, 13:53 "μετῆρεν ἐκεῖθεν", and arriving, 13:54 "καὶ ἐλθὼν εἰς τὴν πατρίδα αὐτοῦ" ...
- 'these parables' looks back ...

*Checked by script (facts, for no side):*
- Paragraph marks from 13:51 to 13:54: RP starts paragraphs at 13:51, 13:53 (inside a verse: none); WEB at 13:52, 13:53 (inside a verse: 13:51).

## Place H: 18:23-19:9

**Division H-1: 18:23-18:35 | 19:1-19:2 | 19:3-19:9**
- (no reason was written for this one)

**Division H-2: 18:23-19:2 | 19:3-19:9**
- ... the formula's 'these words' does look back.

**Division H-3: 18:23-18:35 | 19:1-19:9**
- 19:1-2 is narrative, moves Jesus to Judea and sets the crowds and the place for the testers of 19:3, and WEB starts a paragraph at 19:1.

*Checked by script (facts, for no side):*
- Paragraph marks from 18:23 to 19:3: RP starts paragraphs at none (inside a verse: none); WEB at 18:28, 18:29, 19:1, 19:3 (inside a verse: none).

*From this book's own plan (ours; it does not decide the text):*
- The closure belongs with the discourse it ends and cannot head a unit ...

## Place L: 25:41-26:2

**Division L-1: 25:41-26:2**
- ... the formula looks back and its main verb governs the saying of 26:2; ...
- 25:46 is the last sentence of the speech and continues the chain of future verbs of 25:41-45 ...

**Division L-2: 25:41-25:46 | 26:1-26:2**
- 25:46 is Jesus' own closing sentence of the scene he is narrating (οὗτοι, the left group of 25:41, set against οἱ δίκαιοι) and carries no onset marker of its own (καὶ-connected, no RP pilcrow, no WEB paragraph); the change of voice and the closing formula come at 26:1.
- 26:1 says in so many words that the speech ended before it.
- The twofold outcome naming οἱ δίκαιοι as well does not change that: the scene's last sentence stays with the scene.

**Division L-3: 25:41-25:46 | 26:1-26:5**
- (no reason was written for this one)

**Division L-4: 25:41-25:45 | 25:46-26:2**
- The left-hand speech ends "οὐδὲ ἐμοὶ ἐποιήσατε" (25:45), and 25:46 states the outcome for both groups at once, "Καὶ ἀπελεύσονται οὗτοι εἰς κόλασιν αἰώνιον" (25:46) and "οἱ δὲ δίκαιοι εἰς ζωὴν αἰώνιον" (25:46), a closing sentence for the judgment scene.
- 25:46 gives the outcome for both groups, "Καὶ ἀπελεύσονται οὗτοι εἰς κόλασιν αἰώνιον" (25:46) and "οἱ δὲ δίκαιοι εἰς ζωὴν αἰώνιον" (25:46), so it answers the whole scene and not just the left-hand speech.
- ... the verdict ends the scene, the formula ends the speech, and the prediction looks ahead to the passion ...

*Checked by script (facts, for no side):*
- Paragraph marks from 25:41 to 26:3: RP starts paragraphs at none (inside a verse: none); WEB at 25:44, 25:45, 26:1, 26:3 (inside a verse: none).
- 25:46 reads οἱ δὲ δίκαιοι.

*From this book's own plan (ours; it does not decide the text):*
- The strategy itself defines the closure row as the DISCOURSE_ENDING verse with what it governs, 26:1-2 ...

# Part 2. The other places

## Place D: 12:22-12:30; if you join it, say also how far the joined unit runs: to 12:30, 12:32 or 12:37

**Division D-1: 12:22-12:37**
- (no reason was written for this one)

**Division D-2: 12:22-12:24 | 12:25-12:30**
- Speaker and mode change together, from a cure reported by the narrator to a reasoned defence in Jesus' own voice.
- ... the cure with its two verdicts is a complete report ...
- ... the cured man and the crowd drop out after 12:24 and 12:25 opens a new speaker with a new verb of knowing ...
- Matthew has told this sequence before and stopped it at the same point: at 9:32-9:34 a mute demoniac is brought, the crowds marvel, the Pharisees name the ruler of the demons, and the scene ends without a reply.

**Division D-3: 12:22-12:30**
- ... at 9:34 no reply follows, while here 12:25 answers at once and cannot be read without 12:24.
- RP sets no pilcrow between 12:22 and 12:38.
- 12:31 "Διὰ τοῦτο λέγω ὑμῖν" turns from rebutting the accusation to ruling on the words that made it ...
- ... no narrator's break, change of place or new audience stands at 12:25.
- The cut at 12:24/12:25 parts a charge from its direct answer.
- 12:25 opens with the reply bound to 12:24 by its pronouns (τὰς ἐνθυμήσεις αὐτῶν εἶπεν αὐτοῖς: whose thoughts, and to whom, only 12:24 says), and the reply argues in the charge's own words: Beelzebul and casting out demons return at 12:27.

*Checked by script (facts, for no side):*
- Paragraph marks from 12:22 to 12:38: RP starts paragraphs at 12:22, 12:38 (inside a verse: none); WEB at 12:22, 12:25, 12:30, 12:33, 12:38 (inside a verse: none).

## Place K2: 25:1-25:13

**Division K2-1: 25:1-25:5 | 25:6-25:13**
- ... the cry at midnight starts the action that ends at the shut door ...
- 25:6 then breaks the night with "Μέσης δὲ νυκτὸς κραυγὴ γέγονεν" (25:6), a time phrase and an event that set the plot moving.
- ... a time phrase, an event and a quoted cry wake the sleepers, and from here the story moves by speech and action ...

**Division K2-2: 25:1-25:13**
- One cast, one night, and the closing command draws the lesson of the whole.
- ... nothing at 25:5 closes (the verse ends mid-story with the ten asleep), 25:6 continues with δέ, and neither WEB nor RP marks a paragraph at 25:6; the unit with a text-marked beginning (the PARABLE_INTRO at 25:1) and a text-marked end (the closing command at 25:13 with οὖν, then a new Ὥσπερ γὰρ parable at 25:14) is 25:1-13.

*Checked by script (facts, for no side):*
- Paragraph marks from 25:1 to 25:14: RP starts paragraphs at 25:14 (inside a verse: none); WEB at 25:1, 25:14 (inside a verse: none).

*From this book's own plan (ours; it does not decide the text):*
- The strategy's own unit definition (§6: a parable with its introduction) points the same way.

## Place I: 20:1-20:16

**Division I-1: 20:1-20:16**
- The second half cannot be read without the first: the lord's reply 'οὐχὶ δηναρίου συνεφώνησάς μοι' (20:13) refers to 'συμφωνήσας ... ἐκ δηναρίου' (20:2), and the order 'ἀπὸ τῶν ἐσχάτων ἕως τῶν πρώτων' (20:8) presupposes the hours of 20:1-6. 'Ὀψίας δὲ γενομένης' at 20:8 continues the sequence of hours inside the story.
- RP prints no pilcrow anywhere in the parable.
- ... its opening has no subject or setting of its own (the lord, the vineyard, the workers and their hours are all given in 20:1-7) and its closing maxim answers 19:30 and the formula of 20:1.
- ... the hiring is only the set-up: nothing is resolved at 20:7, and the comparison of 20:1 is not made good until the payment and the maxim.

**Division I-2: 20:1-20:7 | 20:8-20:16**
- At 20:8 the time changes to evening, "Ὀψίας δὲ γενομένης" (20:8), and the lord speaks to someone new, his steward, so the payment begins its own scene there.
- WEB starts paragraphs at 20:7, within that verse as well, and at 20:8 ...
- The order of payment, "ἀρξάμενος ἀπὸ τῶν ἐσχάτων ἕως τῶν πρώτων" (20:8), sets up the complaint of 20:11-12 and the reversal at the close, so the unit runs from the command to the maxim that answers it.
- The verb of hiring brackets the unit, "μισθώσασθαι" (20:1) at 20:1 and "ἐμισθώσατο" (20:7) at 20:7, the 2 verses of Matthew's RP text that use it.

*Checked by script (facts, for no side):*
- Paragraph marks from 20:1 to 20:17: RP starts paragraphs at none (inside a verse: none); WEB at 20:1, 20:7, 20:8, 20:13, 20:17 (inside a verse: 20:7).

*From this book's own plan (ours; it does not decide the text):*
- Sixteen verses is over the target size; size does not license a seam.

## Place A: 1:1-1:17

**Division A-1: 1:1-1:11 | 1:12-1:17**
- 1:11/1:12 is the only inner seam with text on both faces (ἐπὶ τῆς μετοικεσίας / Μετὰ δὲ τὴν μετοικεσίαν) ...

**Division A-2: 1:1-1:6 | 1:7-1:11 | 1:12-1:17**
- The tally follows in the narrator's own voice, "Πᾶσαι οὖν αἱ γενεαὶ" (1:17), and its third stage names this unit's limits, "ἀπὸ τῆς μετοικεσίας Βαβυλῶνος ἕως τοῦ χριστοῦ" (1:17).
- So 1:11/1:12 passes from the exile as a date to the years beyond it, and the tally names that event as the end of its second stage, "καὶ ἀπὸ Δαυὶδ ἕως τῆς μετοικεσίας Βαβυλῶνος" (1:17).
- What changes across 1:6/1:7 is the kind of name, from households before the monarchy to the kings who came after David.
- 1:17 itself names three stages and 1:11-1:12 mark the second seam in the text's own words ...
- At 1:6 that chain reaches a man who is given a title, "Ἰεσσαὶ δὲ ἐγέννησεν τὸν Δαυὶδ τὸν βασιλέα" (1:6), and the tally at 1:17 counts its opening stage to exactly that man, "ἀπὸ Ἀβραὰμ ἕως Δαυὶδ" (1:17).

**Division A-3: 1:1-1:17**
- Evidence: the heading Βίβλος γενέσεως (1:1) opens it and the all-embracing tally Πᾶσαι οὖν αἱ γενεαὶ (1:17) closes it, and 1:18 opens a new heading clause; inside, the chain formula repeats with no seam marker except the exile hinge.
- David turns from son to father inside 1:6, between "Δαυὶδ τὸν βασιλέα" (1:6) and "ἐγέννησεν τὸν Σολομῶνα" (1:6), and a seam between verses cannot divide him ...
- ... the tally is a closing summary of the whole chain, not of the third group only ...
- 1:6/1:7 has no marker on the 1:7 side and no verse-level close on the 1:6 side ...

*Checked by script (facts, for no side):*
- Paragraph marks from 1:1 to 1:18: RP starts paragraphs at 1:2, 1:12, 1:17, 1:18 (inside a verse: 1:6); WEB at 1:1, 1:2, 1:12, 1:17, 1:18 (inside a verse: none).

## Place G: 16:13-16:20

**Division G-1: 16:13-16:20**
- One place (16:13), one set of hearers, one RP paragraph (pilcrows at 16:13 and 16:21 only), and a close at 16:20 that takes up the title of 16:16.
- WEB's break at 16:17 is one of five turn-of-speech breaks in the scene and marks nothing more.
- 16:17 opens with 'answering' and 'to him', so it is the reply the confession calls for, and the scene's close is the charge of 16:20, which repeats the title of 16:16 to the disciples of 16:13.
- The seam 16:16/16:17 parts a confession from the answer it draws: 16:17 opens 'Καὶ ἀποκριθεὶς ὁ Ἰησοῦς εἶπεν αὐτῷ' (SBLGNT '⸂ἀποκριθεὶς δὲ⸃ ὁ Ἰησοῦς εἶπεν αὐτῷ'), and 16:18 'Κἀγὼ δέ σοι λέγω ὅτι σὺ εἶ Πέτρος' mirrors Peter's 'Σὺ εἶ ὁ χριστὸς'.

**Division G-2: 16:13-16:16 | 16:17-16:20**
- WEB paragraph at 16:17 as Jesus answers Peter.
- The form changes from question and answer to a beatitude with promises, spoken in the singular, 16:18 "Κἀγὼ δέ σοι λέγω".
- ... speaker and form change at 16:17, from the disciples' answer to a beatitude for one man, and because 16:13-16:16 is complete as question and answer ...

*Checked by script (facts, for no side):*
- Paragraph marks from 16:13 to 16:21: RP starts paragraphs at 16:13, 16:21 (inside a verse: none); WEB at 16:13, 16:14, 16:15, 16:16, 16:17, 16:21 (inside a verse: none).
- Of WEB's five paragraph starts, the one at 16:13 is also the start of the scene.

## Place K1: 24:36-24:44

**Division K1-1: 24:36-24:42 | 24:43-24:44**
- The stretch ends with an inference and a command, "Γρηγορεῖτε οὖν, ὅτι οὐκ οἴδατε" (24:42), whose not knowing answers the no one knows of 24:36, a frame of knowing around the Noah comparison and the pairs taken and left.
- The opening words of 24:42 stand in RP Matthew at 2 verses, 24:42 and 25:13, where they close the parable of the virgins.
- 24:43 then begins a new illustration with a call to know, "Ἐκεῖνο δὲ γινώσκετε" (24:43), with a householder and a thief as its figures.

**Division K1-2: 24:36-24:44**
- Both faces of the new close are evidenced: 24:44 applies and grounds; 24:45 opens with Τίς ἄρα and a new figure, where WEB starts its next paragraph.
- The seam 24:42/24:43 has no closing on its right face that the text marks as an onset: Ἐκεῖνο δὲ γινώσκετε is a contrast with οὐκ οἴδατε (24:42); ποίᾳ ... ἔρχεται is repeated from 24:42; ᾔδει and ἐγρηγόρησεν ἄν take up the two verbs of 24:42; and 24:44 (Διὰ τοῦτο καὶ ὑμεῖς γίνεσθε ἕτοιμοι, ὅτι ᾗ ὥρᾳ οὐ δοκεῖτε ὁ υἱὸς τοῦ ἀνθρώπου ἔρχεται) is the second statement of the command of 24:42 and returns to the hour of 24:36 and the coming of the Son of Man of 24:37 and 24:39.
- ... at 25:14 a new story follows, but here 24:43 is bound to 24:42 word by word ...

**Division K1-3: 24:36-24:41 | 24:42-24:44**
- 24:42 and 24:44 both end with ὥρᾳ ... ἔρχεται and 24:43 (εἰ ᾔδει ... ἐγρηγόρησεν ἄν) is the ground of the command of 24:42, so the seam divides a command from its illustration.

*Checked by script (facts, for no side):*
- Paragraph marks from 24:36 to 24:45: RP starts paragraphs at none (inside a verse: none); WEB at 24:36, 24:45 (inside a verse: none).

*From this book's own plan (ours; it does not decide the text):*
- Nine verses pass the working size by one, which the strategy calls a target and not a gate.
- A two-verse row (comparison and application) is allowed by the strategy.

## Place J: 24:1-24:8

**Division J-1: 24:1-24:2 | 24:3-24:8**
- ... its question names the coming and the end of the age, words that return only inside the answer ...
- 24:3/24:4 parts a question from its answer at Καὶ ἀποκριθεὶς ...
- Evidence on both faces of 24:2/24:3: left, the amen-saying of 24:2 ends the temple exchange; right, 24:3 has a genitive absolute of new posture and place (Καθημένου δὲ αὐτοῦ ἐπὶ τοῦ ὄρους τῶν Ἐλαιῶν), a second approach of the disciples (προσῆλθον αὐτῷ οἱ μαθηταὶ, the run that opens discourses at 5:1 and 13:36) and κατ’ ἰδίαν.
- ... a back-reference across a scene change does not make one scene ...
- ... the formula is a participle of answering and the question it answers stands in 24:3 with its own setting.

**Division J-2: 24:1-24:3 | 24:4-24:8**
- The disciples ask "πότε ταῦτα ἔσται" (24:3), and the demonstrative points back to Jesus' saying "Οὐ βλέπετε πάντα ταῦτα" (24:2), and the answer then starts with its own speech formula, "Καὶ ἀποκριθεὶς ὁ Ἰησοῦς εἶπεν αὐτοῖς" (24:4), a turn from the questioners to the one who answers.
- 24:3 is the disciples' turn, not the answering speaker's.
- Departure, the saying about the buildings and the question on the mount are held as one exchange, because the question has nothing to refer to without the saying.

*Checked by script (facts, for no side):*
- Paragraph marks from 24:1 to 24:9: RP starts paragraphs at 24:3 (inside a verse: none); WEB at 24:1, 24:3, 24:4, 24:9 (inside a verse: none).
- The word for "coming" (παρουσία) stands at 24:3 and again at 24:27, 24:37 and 24:39. The word in "end of the age" (συντέλεια) does not return in the answer: after 24:3 it stands next at 28:20. The answer speaks of "the end" (τὸ τέλος) at 24:6 and 24:14.
- "The disciples came to him" (προσῆλθον αὐτῷ οἱ μαθηταὶ, in these words) stands at 5:1, 13:36, 14:15 and 24:3; at 14:15 it opens no speech.

## Place F: 14:22-14:33

**Division F-1: 14:22-14:27 | 14:28-14:33**
- The speaker changes from Jesus to Peter, and the action narrows from the whole boat to one disciple on the water.
- Inside the unit the episode runs as appeal, permission, walk, fear and sinking, cry and rescue, the cry 14:30 "Κύριε, σῶσόν με" as he sinks, and after the rescue the question put to him, 14:31 "Ὀλιγόπιστε, εἰς τί ἐδίστασας".
- The unit ends on the word that answers that fear, 14:27 "Θαρσεῖτε· ἐγώ εἰμι· μὴ φοβεῖσθε", in which "ἐγώ εἰμι" is the self-identification that ends the terror of 14:26; ...
- WEB paragraph at 14:28 as Peter takes the word.

**Division F-2: 14:22-14:33**
- RP has one paragraph from 14:22 to 14:34; only WEB breaks at 14:28, as it does at every turn of speech here (14:29, 14:31).
- The story begun at 14:22 (disciples sent ahead, Jesus alone, 14:24 'ἦν γὰρ ἐναντίος ὁ ἄνεμος') has its outcome only at 14:32-33: both board, 'ἐκόπασεν ὁ ἄνεμος', and those in the boat worship.
- ... nothing set in motion at 14:22-24 is finished at 14:27: Jesus is still on the water, the boat is still against the wind, and the disciples have not answered.
- The seam at 14:27/14:28 falls between a saying and its answer: 14:28 opens 'Ἀποκριθεὶς δὲ αὐτῷ ὁ Πέτρος', and Peter's 'εἰ σὺ εἶ' takes up 'ἐγώ εἰμι' of 14:27.
- ... the wind of 14:24 abates only at 14:32 and the fear of 14:26 is answered by the worship of 14:33 ...

*Checked by script (facts, for no side):*
- Paragraph marks from 14:22 to 14:34: RP starts paragraphs at 14:22, 14:34 (inside a verse: none); WEB at 14:22, 14:28, 14:29, 14:31, 14:34 (inside a verse: 14:29).

*From this book's own plan (ours; it does not decide the text):*
- 12 verses is over the 2-8 working target.
- Twelve verses is over the target size, but length does not license a seam.
