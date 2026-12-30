import json
def c(claim,ref,words): return {"claim":claim,"ref":ref,"words":words}
R=[]
def row(n,close,rival,checked,note=""):
    R.append({"decision_id":"M8-Luke-%d"%n,"verdict":"keep","closeness":close,"note":note,"strongest_rival":rival,"checked":checked})
row(136,"close","23:1-23:5 | 23:6-23:12 (cut at 23:5/23:6; my own pre-row division) - loses because 23:6 (Pilate hearing Galilee) answers the accusers' word at 23:5 and the dispatch at 23:7 completes Pilate's hearing; Herod first acts at 23:8, where RP has a pilcrow and WEB a paragraph.",
 [c("G0375 (to send up or back) has three places in RP Luke, 23:7, 23:11, 23:15, as the row says; 23:7 closes Pilate's hearing with it.","23:7","ἀνέπεμψεν αὐτὸν πρὸς Ἡρῴδην"),
  c("Pilate's hearing of Galilee rests on the accusers' word one verse earlier.","23:6","ἀκούσας Γαλιλαίαν"),
  c("The accusers' closing words name the region.","23:5","ἀρξάμενος ἀπὸ τῆς Γαλιλαίας")],
 "My own S11 cut at 23:5/23:6 and put 23:6-7 with Herod. After weighing the row, 23:6 leans on 23:5 and 23:7 is the act that ends the hearing, so I find the row's seam better.")
row(137,"close","23:1-23:12 as one unit of two hearings - loses because the prisoner answers before Pilate and is silent before Herod, and Pilate counts two hearings at 23:14-15; a cut at 23:12/23:13 is shared with the next row and has the aside of 23:12 on the near side.",
 [c("Herod is named at 23:7 before he acts at 23:8, as the row says.","23:7","ὄντα καὶ αὐτὸν ἐν Ἱεροσολύμοις ἐν ταύταις ταῖς ἡμέραις"),
  c("23:13 is Pilate's new act and a new gathering, the same in RP and SBLGNT after accents are set aside.","23:13","Πιλάτος δὲ συγκαλεσάμενος τοὺς ἀρχιερεῖς"),
  c("G0375 closes both hearings (23:7, 23:11).","23:7","ἀνέπεμψεν αὐτὸν πρὸς Ἡρῴδην")])
row(138,"clear","A cut at 23:16/23:17 or 23:17/23:18 parting Pilate's offer from the outcry - loses because the crowd throws the verb back (G0630 stands in 23:16, 23:17, 23:18, 23:20, 23:22, 23:25, six verses of chapter 23) and a cut leaves the appeals of 23:20 and 23:22 without what they repeat; no argument rests on 23:17, which SBLGNT lacks.",
 [c("Pilate's offer ends in the verb of release; the crowd answers with the same verb.","23:16","Παιδεύσας οὖν αὐτὸν ἀπολύσω"),
  c("The shout takes the verb back.","23:18","ἀπόλυσον δὲ ἡμῖν Βαραββᾶν"),
  c("The narrator counts the third appeal; G0159 stands only at 23:4, 23:14, 23:22.","23:22","Ὁ δὲ τρίτον εἶπεν πρὸς αὐτούς"),
  c("23:4 names the chief priests and the crowds; the rulers are not named, so 23:13 widens the audience as the row says.","23:4","τοὺς ἀρχιερεῖς καὶ τοὺς ὄχλους"),
  c("23:13 names rulers and people.","23:13","τοὺς ἀρχιερεῖς καὶ τοὺς ἄρχοντας καὶ τὸν λαόν")])
row(139,"very close","23:26-23:32 (cut at 23:32/23:33; my own pre-row seam) - loses narrowly because 23:32 brings the two men on only so that 23:33 can speak of them as known, and it has no tie with the lament; it wins if arrival at the place (23:33) counts above the new figures, since the leading of 23:32 repeats the march of 23:26 and RP has a pilcrow at both 23:32 and 23:33.",
 [c("The march opens with the verb of leading away; Abbott-Smith (G0520) names leading to trial, prison and death, and Lk 23:26 is in its list.","23:26","Καὶ ὡς ἀπήγαγον αὐτόν"),
  c("The answer to the women ends on a question left open.","23:31","ἐν τῷ ξηρῷ τί γένηται"),
  c("New figures enter in narration.","23:32","Ἤγοντο δὲ καὶ ἕτεροι δύο κακοῦργοι")],
 "I marked 23:32/23:33 as the seam before the rows and 23:31/23:32 as unsure; the row splits the other way. Both ends are arguable. The weight of 23:32 is that it is a narrator's verse with its own RP pilcrow and WEB paragraph, which suits the opening of a unit, so I do not ask for a change.")
row(140,"very close","23:33-23:43 | with 23:32 left to the road (the rival the row discusses and I held before the rows) - loses narrowly for the reason at M8-Luke-139; the second rival, a cut at 23:38/23:39 giving the criminals' exchange its own unit, loses because the taunt of 23:39 repeats the verb of save used at 23:35 and 23:37 (G4982 in 23:35 twice, 23:37, 23:39).",
 [c("The rulers' taunt opens the series of save-verbs.","23:35","σωσάτω ἑαυτόν"),
  c("The soldiers' taunt repeats the verb.","23:37","σῶσον σεαυτόν"),
  c("The criminal's taunt extends the series and adds the second person plural.","23:39","σῶσον σεαυτὸν καὶ ἡμᾶς"),
  c("The promise ends the exchange; both editions print it with the order of the amen formula varying.","23:43","Ἀμὴν λέγω σοι"),
  c("The hour opens the next scene.","23:44","Ἦν δὲ ὡσεὶ ὥρα ἕκτη")],
 "The prayer of 23:34 sits in an SBLGNT sign pair; no edge or argument uses it (working rule kept).")
row(141,"close","A cut at 23:46/23:47 that ends the unit on the death - loses because 23:47-49 are reactions to what happened at 23:44-46 and have nothing to react to alone; the far-edge rival (the women of 23:49 continuing into the burial) loses because Joseph's errand sits between.",
 [c("The unit opens with a darkness and an hour, in both editions.","23:44","καὶ σκότος ἐγένετο"),
  c("Joseph enters as a new party after the watchers.","23:50","ἀνὴρ ὀνόματι Ἰωσήφ")])
row(142,"very close","23:50-23:56 | 24:1-24:12, the chapter-line cut at 23:56/24:1 (my own pre-row seam) - loses narrowly because Joseph's errand is complete at 23:54 and the women take the lead at 23:55 with their own subject and δέ; it wins if the tie of μὲν at 23:56 to δέ at 24:1 and the spices count above the change of actors; chapter numbers never license a seam, and no seam rests on SBLGNT's marks.",
 [c("Joseph enters with name and office (RP pilcrow).","23:50","ἀνὴρ ὀνόματι Ἰωσήφ, βουλευτὴς ὑπάρχων"),
  c("The day notice closes Joseph's errand.","23:54","Καὶ ἡμέρα ἦν Παρασκευή"),
  c("Women become the acting party; G5087 stands at 23:53 and 23:55 only in this passage; G2020 (Abbott-Smith: to dawn) is the verb of 23:54.","23:55","Κατακολουθήσασαι δὲ γυναῖκες")],
 "My own S11 cut at 23:56/24:1 and I flagged it before opening the rows. Weighing the row, the burial's own witnesses at 23:55 are the only thing that would favour joining them to the burial; the spices and sabbath particle favour joining them to the visit. The row's choice stays within the allowed set.")
row(143,"very close","23:55-23:56 with 23:50-23:54, the chapter-line seam at 23:56/24:1 - see M8-Luke-142. The second rival, 24:11/24:12 giving Peter a unit, loses because he runs on the women's report.",
 [c("The sabbath clause is answered by the next-day clause across the chapter line (G3303 at 23:56).","23:56","Καὶ τὸ μὲν σάββατον ἡσύχασαν"),
  c("The answering clause stands after the chapter line.","24:1","Τῇ δὲ μιᾷ τῶν σαββάτων"),
  c("G0759 (spices) occurs only at 23:56 and 24:1, and G2090 stands in both verses.","24:1","ἃ ἡτοίμασαν ἀρώματα"),
  c("The women saw where the body was laid, answered by the empty place at 24:3.","23:55","ὡς ἐτέθη τὸ σῶμα αὐτοῦ")],
 "Verse 24:12 stands whole in an SBLGNT sign pair; the row says so and no edge rests on it (working rule kept).")
row(144,"close","24:13-24:35 as one story (no seam at 24:27/24:28; my own S11 listed it as unsure) - loses because the arrival at 24:28 is a setting of its own and the report of 24:35 itself counts two parts, road and meal; the second rival, 24:24/24:25, loses because it parts an answer from the report that provokes it.",
 [c("Two travellers on the road (RP pilcrow, only one in the story).","24:13","δύο ἐξ αὐτῶν ἦσαν πορευόμενοι"),
  c("Arrival at the village that was the goal of 24:13.","24:28","Καὶ ἤγγισαν εἰς τὴν κώμην"),
  c("The closing report counts road and meal.","24:35","ἐξηγοῦντο τὰ ἐν τῇ ὁδῷ")])
row(145,"close","24:33-24:35 joined to 24:36-24:43 - loses because 24:36 holds in progress the speech of 24:35, which reports road and meal; and 24:32/24:33 would part the return from the table whose hour it keeps.",
 [c("Same-hour return from the table.","24:33","αὐτῇ τῇ ὥρᾳ ὑπέστρεψαν εἰς Ἱερουσαλήμ"),
  c("The report sums the episode.","24:35","ἐγνώσθη αὐτοῖς ἐν τῇ κλάσει τοῦ ἄρτου"),
  c("The next unit opens on the speech in progress.","24:36","Ταῦτα δὲ αὐτῶν λαλούντων")])
row(146,"close","24:33-24:43 (opening at the Jerusalem gathering) - loses because what the company speaks of is the report of 24:35 and Jesus' arrival is the main clause; the end rival, 24:36-24:49 undivided, is the closer one, see M8-Luke-147.",
 [c("His arrival is the main clause.","24:36","αὐτὸς ὁ Ἰησοῦς ἔστη ἐν μέσῳ αὐτῶν"),
  c("The proof ends in an act.","24:43","Καὶ λαβὼν ἐνώπιον αὐτῶν ἔφαγεν"),
  c("The fresh speech has its own introduction.","24:44","Εἶπεν δὲ αὐτοῖς")],
 "SBLGNT prints the whole of 24:40 in brackets; the row says no edge uses it; I agree (working rule kept).")
row(147,"close","24:36-24:49 undivided as one appearance (the row's own strongest rival) - loses narrowly: 24:44 has a speech introduction after a narrated close and a new question (what was written), RP has a pilcrow at 24:44, but WEB has none there and nobody enters or leaves; it would win if a unit needs a change of place or company.",
 [c("The speech states fulfilment; G1163 stands at 24:44 and 24:46.","24:44","ὅτι δεῖ πληρωθῆναι πάντα"),
  c("The speech ends on an order to wait.","24:49","καθίσατε ἐν τῇ πόλει Ἱερουσαλήμ"),
  c("Movement to another place begins at once.","24:50","Ἐξήγαγεν δὲ αὐτοὺς")],
 "I marked 24:43/24:44 as unsure before the rows. The narrator's speech-introduction after a narrated act is exactly the form the strategy allows, so I accept the row.")
row(148,"close","24:44-24:53 as one farewell (no seam at 24:49/24:50) - loses because 24:49 closes the speech on an order and 24:50 begins a journey to a new place with a verb used only here in Luke (G1806 once), RP pilcrow at 24:50; no edge rests on the SBLGNT-bracketed phrases of 24:51-52.",
 [c("Movement out of the city.","24:50","Ἐξήγαγεν δὲ αὐτοὺς ἔξω ἕως εἰς Βηθανίαν"),
  c("The blessing; G2127 stands at 24:50, 24:51, 24:53 (also 24:30).","24:50","ἐπάρας τὰς χεῖρας αὐτοῦ εὐλόγησεν αὐτούς"),
  c("The closing summary is a lasting habit.","24:53","καὶ ἦσαν διὰ παντὸς ἐν τῷ ἱερῷ")])
out={"packet":11,"rows":R,"open_end_rulings":[],
"end_review":[
 {"verse":"23:31","what":"Whether 23:32 belongs with the road (23:26-32) or with the crucifixion (23:32-43). It begins a narrator's verse with new figures, an RP pilcrow and a WEB paragraph. Touches M8-Luke-139 and M8-Luke-140."},
 {"verse":"23:55","what":"Whether the women's story starts at 23:55 (the row) or at 24:1 (chapter line, tied by μὲν/δέ and the spices). Touches M8-Luke-142 and M8-Luke-143; the row's choice keeps the women in one piece."},
 {"verse":"24:43","what":"Whether 24:36-49 is one unit or two (the speech at 24:44). Touches M8-Luke-146 and M8-Luke-147."},
 {"verse":"23:6","what":"My own pre-row seam fell at 23:5/23:6; I accept 23:7/23:8, but the question whether 23:6-7 belongs with Pilate or with Herod is closest here. Touches M8-Luke-136 and M8-Luke-137."},
 {"verse":"24:40","what":"Marks of SBLGNT (24:40, 24:51-52, 23:34) sit inside rows 140, 146 and 148; no edge rests on them; the owner's grading question is still open."}],
"cosmetic":[
 {"decision_id":"M8-Luke-140","note":"the criminal's taunt is called one that 'extends the series' of save-verbs; G4982 in 23:35 appears twice, which the row records correctly."},
 {"decision_id":"M8-Luke-148","note":"G2127 also stands at 24:30; the row says it is parsed at 24:50, 24:51 and 24:53 inside the unit, which is true only as a statement about the unit."}]}
json.dump(out,open(r"C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\reader_S3\R11.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(R))
