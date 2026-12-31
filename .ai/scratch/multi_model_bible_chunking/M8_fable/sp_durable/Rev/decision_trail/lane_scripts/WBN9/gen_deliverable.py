import json, hashlib, re
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN9"
ROWS_SHA = json.load(open(OUT + r"\work\pin_digests.json", encoding="utf-8"))["SP\\Rev\\review\\accepted\\W9_rows.jsonl"]

def P(note, what, tb, st, hb, outcome, why):
    return {"note": note, "what": what, "true_on_the_bytes": tb, "still_true_of_the_accepted_text": st, "handled_by": hb, "outcome": outcome, "why": why}

NC, ER = "nothing_changes", "for_end_review"
passages = []

passages.append({"packet_row": "W9-001", "verses": "19:11-19:16", "problems": [
 P("L1F step 5; L2 steps 7 and 8; L2O steps 7 and 8",
   "The row's sentence on the rider's verbs in 19:11-19:16 said without limit that they are present or future in form, though the verb of striking in the purpose clause of 19:15 is an aorist subjunctive.",
   "yes", "no", "L1F-W9-001, L2-W9-001, L2O-W9-001 (correction: 'the indicative verbs')", NC,
   "Measured by m1.py and m2.py on the word-study extract: rp:Rev.19.15:12 is V-AAS-3S and its twin sbl:Rev.19.15:11 the same mood and tense (both REPORTED), while rp:Rev.19.11:21, 19.11:23, 19.15:17, 19.15:24 and 19.16:1 are present or future indicatives (REPORTED). The accepted sentence of 19:11-19:16 now speaks of 'the indicative verbs whose subject is the rider', which those five rows bear out; that the rider is their subject stays the row's reading (INFERRED). The Byzantine text and the SBLGNT do not differ in these verb forms, so nothing rests on a witness difference. A layer row giving another indicative with the rider as subject outside present and future would change this; none stands in 19:11-19:16."),
 P("L2 step 4",
   "At 19:11 the 'behold' word after the second kai (rp:Rev.19.11:6) is parsed as a verb form on the Byzantine side and as a particle on the SBLGNT side; the note cites both and chooses neither.",
   "yes", "no", None, ER,
   "Measured by m1.py: rp:Rev.19.11:6 carries V-2AMM-2S (REPORTED) and its twin sbl:Rev.19.11:6 carries 'X- --------', decoded particle (REPORTED), with the SBLGNT side's Strong's number UNRESOLVED for cross-witness disagreement. The row for 19:11-19:16 gives no parse for the word and rests its onset on the KAI_IDOU device pair, so no claim of the row changes. Under the layer's parse-disagreement rule the token is listed for the end review, both parsings cited and neither chosen. The first ruling's packet for these verses does not mention it."),
 P("L2O step 4",
   "The close 19:16/19:17 is said to be borne only weakly by the Greek: kai eidon alone is weak evidence, and the rider stays in view at 19:19 and 19:21.",
   "yes", "yes", None, NC,
   "Measured by m2.py: the lexeme key of the seated one (G2521) stands at 19:11, 19:18, 19:19 and 19:21 in both witnesses, and the vision formula stands at 19:17 and again at 19:19. The accepted row for 19:11-19:16 says the same thing itself: it holds confidence at medium, not high, for that reason and names the parent 19:11-19:21 as one row as its live rival. The note adds no fact the row does not disclose, so the boundary and the confidence stand. A device or mark closing 19:16 would strengthen the seam; none is recorded."),
 P("L2 step 2 against L2O step 2",
   "The two Greek reviewers count differently the RP quotations at difference verses that owe an SBLGNT disclosure in the row for 19:11-19:16 (4 by L2, 7 by L2O); both find every one disclosed.",
   "partly", "no", None, NC,
   "My own test (m2.py: cited RP runs at verses of pmarks_Rev.json rp_sbl_differences, each tested for a contiguous word match in the SBLGNT verse and for a sign inside the match) finds 19 such runs, 7 owing a disclosure and 0 without an sbl: citation at their verse, which equals L2O's count. The two reviewers used different tests, and neither count shows a missing disclosure. Nothing in the accepted text changes."),
 P("L1F step 2; L1 step 5",
   "The notes say the row's list for the seated stem (19:11, 19:18, 19:19, 19:21) was re-measured and found equal.",
   "partly", "yes", None, NC,
   "Measured by m2.py over the whole part 19:11-21:8: the lexeme key G2521 also stands at 20:11 and 21:5, outside the parent 19:11-19:21. The row makes no 'only' claim and argues about the rider inside 19:11-19:21, where its four verses are the full list, so the sentence is true as written. I record the wider list so that no later reader takes the four verses for the part's full count.")],
 "boundaries_in_doubt_before_the_ruling": ["19:16/19:17: L2O step 4 calls the Greek support weak (the formula alone; the rider recurs at 19:19 and 19:21). For the seam: the vision formula with a new participant and an RP pilcrow at 19:17, and the naming words that run from 19:11 to their last instance at 19:16. Against: the same formula stands interior at 19:19, and the seated one is named again at 19:19 and 19:21. The row already carries this at medium with the merge rival named; I leave it."],
 "conclusion": "Nothing changes in the row for 19:11-19:16. One token (the 'behold' word of 19:11) goes to the end review as a parse disagreement between the two editions."})

passages.append({"packet_row": "W9-002", "verses": "19:17-19:21", "problems": [
 P("L1 step 3; L1F step 3",
   "The angel's cry opens at 19:17 with a participle of saying and runs through 19:18; the row named no end signal for it, though the seer's first-person verb of seeing at 19:19 stands inside the row.",
   "yes", "no", "L1-W9-001 and L1F-W9-004 (corrections)", NC,
   "The accepted rationale for 19:17-19:21 now says that the seer's own verb of seeing at 19:19 is a narrative verb in the first person and 'the end signal of the speech begun in 19:17'. The first judge installed this and re-weighed the two-row rival at 19:18/19:19 with all four signals that fall there. The witnesses do not differ in the first two words of 19:19, so nothing rests on a difference."),
 P("L1F step 2",
   "The row carried under MEASURED the statement that the armies of 19:19 'answer' the summons of 19:17, which is spoken to the birds.",
   "yes", "no", "L1F-W9-002 (correction)", NC,
   "The accepted sentence on 19:19 now says the armies 'repeat the stem of the summons', and m2.py confirms the gather key (G4863) at 19:17, 19:19 and 20:8 in both witnesses. That sentence is cured."),
 P("L1F step 2, read against the accepted row",
   "A residue of the same class remains at the close: the sentence that 19:21 'answers' the purpose clause of 19:18, and the evidence entry at 19:21 ('answer the summons, measured by measure_w9.py (MEASURED)'), still end a reading on the tier word MEASURED.",
   "yes", "yes", None, ER,
   "Measured by m2.py: the bird key (G3732) stands at 19:17 and 19:21 and the flesh key (G4561) at 19:18 and 19:21, in both witnesses and nowhere else in 19:11-21:8; that is what is measured. That the filling of the birds in 19:21 answers the summons of 19:17-19:18 is a reading built on those counts (INFERRED), here a well-founded one since the birds are the addressees. The first judge corrected the like sentence about 19:19 and did not reach this one. No fact and no boundary changes, so under the fix-up cap this is tier wording for the end review and no correction of mine."),
 P("L1F step 2",
   "The interior RP pilcrow at 19:19 was disclosed, but nothing was concluded from it separately, though it stands where the row's rejected two-row rival would cut.",
   "yes", "no", "L1F-W9-003 (correction)", NC,
   "pmarks_Rev.json rp_paragraph_starts holds 19:17 and 19:19 and not 20:1 (m2.py). The accepted device_notes say of the mark at 19:19 that it 'stands where the rejected two-row rival would cut, informs that rival and decides nothing'."),
 P("L2 step 8",
   "The first word of the summons at 19:17 is parsed as a verb on the Byzantine side and as an adverb on the SBLGNT side.",
   "yes", "no", "L2's own end-review list, by its step note; not in the first ruling's packet for these verses", ER,
   "Measured by m2.py: rp:Rev.19.17:19 is V-PAM-2P (REPORTED) and its twin sbl:Rev.19.17:20 is 'D- --------', an adverb (REPORTED). The row for 19:17-19:21 calls the word 'its summons' and gives it no parse, so no claim of the row changes. I cite both parsings, choose neither, and list the token for the end review as the layer rule orders."),
 P("L2 step 4; L2O step 4",
   "The vision formula stands at 19:19 inside the row as well as at 19:17 and 20:1, so the formula alone does not rank the seams; L2O adds that no device closes 19:21 and the Greek bears 19:21/20:1 weakly.",
   "yes", "yes", "L1F-W9-004 with the first judge's seam decision for 19:18/19:19; the C grade and recorded rival stand in the row", NC,
   "All of this is on the face of the accepted row for 19:17-19:21: it names the cut at 19:19 as its rival with the formula, the new participants, the end of the speech and the pilcrow, records the C grade of 19:21/20:1 with the rival of 19:19-20:10 as one run, and holds medium_low. The notes add no signal the row or the first ruling left unweighed.")],
 "boundaries_in_doubt_before_the_ruling": [
  "19:18/19:19: for a cut, four signals fall together at 19:19 (the angel's speech ends, the seer's first-person verb of seeing, the vision formula with new participants, an RP pilcrow). Against it, the birds summoned in 19:17-19:18 are filled in 19:21 (bird key at 19:17 and 19:21 only, flesh key at 19:18 and 19:21 only, measured), and the kings whose flesh 19:18 names stand in 19:19. The first judge kept one row and rated the choice moderate; the unseen notes bring no new signal, and I leave it.",
  "19:21/20:1: the strategy grades this parent seam C with the rival of 19:19-20:10 as one run. For the seam: the vision formula at 20:1 with a descent and the abyss's key, and the abyss key in 20:1 and 20:3 and in no verse of 19:11-19:21 (measured). Against: the same formula is interior at 19:19, no pilcrow stands at 20:1 (a chapter's first verse, from which nothing is concluded), and the beast and false prophet of 19:20 return at 20:10. Both rows hold medium_low; I leave it."],
 "conclusion": "No boundary and no fact changes in 19:17-19:21. A tier wording at the close (a reading still ending on MEASURED) and one parse disagreement go to the end review."})

passages.append({"packet_row": "W9-003", "verses": "20:1-20:3", "problems": [
 P("L1 step 1; L1F step 2",
   "The row held the C-graded seam 19:21/20:1 against its rival on the participant of 20:1 being new, without weighing that the same noun, an angel, follows the same formula at 19:17.",
   "yes", "no", "L1-W9-002 and L1F-W9-005 (correction)", NC,
   "Measured by m2.py: the angel key (G0032) stands at 19:17 and 20:1 in the extract, and the abyss key (G0012) at 20:1 and 20:3 and in no verse of 19:11-19:21, in both witnesses. The accepted rationale for 20:1-20:3 now says the participant is new 'by his descent and by the abyss's key he holds, and not by his noun', and keeps that as a reading (INFERRED). The witnesses differ at 19:17, where the SBLGNT has a numeral before the noun at a sign, and not at 20:1; the seam rests on no word on which they part."),
 P("L1F step 5",
   "An evidence entry tokened 19:11-19:18 was glossed 'the parent', but the parent is 19:11-19:21.",
   "yes", "no", "L1F-W9-006 (correction)", NC,
   "strategy_plan_Rev.json gives P32 as 19:11 to 19:21 (m2.py). The accepted entry now reads 'the verses of the parent before the recorded rival's run'."),
 P("L1 step 2",
   "The inventory's meta tauta key hits 20:3 mid-verse, with no verb of seeing and outside the strategy's listed verses for that formula.",
   "yes", "yes", None, NC,
   "The note records a passed check. The row for 20:1-20:3 quotes those words as the text's own time words and rests no onset on them, and the SBLGNT wording of that clause is disclosed in device_notes."),
 P("L2 step 4",
   "The onset signal at 20:1 is the same as at 19:17, so the Greek is neutral on whether the parent seam 19:21/20:1 outranks the row seam 19:16/19:17.",
   "yes", "yes", "the row's C grade, recorded rival and medium_low; the first judge kept both rows at medium_low under L1-W9-002", NC,
   "The row for 20:1-20:3 says as much: it records that the same formula stands at 19:17, 19:19, 20:4 and 20:12 where no parent opens. The rank of the parent seam is the strategy's graded question, not a defect of the row, and the row holds confidence below medium for it."),
 P("L2O step 4",
   "The thousand-years phrase runs across the close 20:3/20:4.",
   "yes", "yes", "the row's second rival (20:1-20:3 joined to 20:4-20:6)", NC,
   "Measured by m2.py: the thousand key (G5507) and the year key (G2094) stand in every verse from 20:2 to 20:7 in both witnesses. The accepted row names the join as its second rival, quotes the completion clause of 20:3 that returns at 20:5, and rejects the rival on the formula and the new participants of 20:4.")],
 "boundaries_in_doubt_before_the_ruling": [
  "19:21/20:1: as for 19:17-19:21; the C-graded parent seam, held at medium_low on both sides.",
  "20:3/20:4: for a join, the thousand-years phrase in every verse 20:2-20:7 and the completion clause of 20:3 returning at 20:5. For the seam: the vision formula at 20:4 with thrones and souls not named in 20:1-20:3, and an RP pilcrow at 20:4. The row names the rival; I leave it."],
 "conclusion": "Nothing changes in the row for 20:1-20:3; both findings on it were corrected by the first judge and the corrected text holds on my measurements."})

passages.append({"packet_row": "W9-004", "verses": "20:4-20:6", "problems": [
 P("L1F step 5; L2 steps 7 and 8",
   "As evidence for the close 20:6/20:7 the row set the futures of 20:7 and 20:8 beside the aorists of 20:4 and passed over the two future forms in its own closing verse, 20:6.",
   "yes", "no", "L2-W9-002 (correction)", NC,
   "Measured by m2.py: rp:Rev.20.6:20 is V-FDI-3P and rp:Rev.20.6:28 V-FAI-3P, rp:Rev.20.7:6 V-FPI-3S, rp:Rev.20.8:1 V-FDI-3S, and rp:Rev.20.4:50 and 20.4:52 are V-AAI-3P (all REPORTED). The accepted rationale for 20:4-20:6 now says that future verbs already stand in 20:6, 'so the tense does not change at the close itself'. The seam keeps its temporal clause and new subject at 20:7."),
 P("L2 step 4",
   "At 20:4 the Byzantine text has an article before the thousand-years phrase (rp:Rev.20.4:56) that the SBLGNT lacks; L2 reads it (INFERRED) as pointing back to the phrase of 20:2-20:3, a word that tells toward joining 20:4-20:6 to 20:1-20:3.",
   "yes", "yes", None, NC,
   "Measured by m2.py: rp:Rev.20.4:56 is T-APN (REPORTED) and has no twin in the SBLGNT rows; 20:4 is a sign verse and a difference verse in pmarks_Rev.json. The accepted row quotes the Byzantine wording with the article, discloses the SBLGNT wording without it, and names the one-row rival 20:1-20:6. The article is a word the SBLGNT lacks, so by the strategy's quotation rule it could not reject a rival, and here it would only favour one the row already names; the seam at 20:3/20:4 rests on the formula and new participants, which both witnesses have."),
 P("L2 step 7",
   "The label 'temporal clause' for the opening of 20:7 rides in a sentence whose tier word is EXTRACTED; L2 did not file it because the tense reading has its own INFERRED sentence.",
   "yes", "yes", None, ER,
   "The strategy makes a grammatical label the row's reading (INFERRED), and EXTRACTED in that sentence covers only the slicing of the quoted words; the same wording stands in the onset sentence of the row for 20:7-20:10. The label itself is sound: the conjunction that opens 20:7 (key G3752) stands in that verse alone in 19:11-21:8, in both witnesses (m2.py). No fact or boundary changes, so it is tier wording for the end review."),
 P("L2O step 4",
   "No device pair stands at 20:7; the close 20:6/20:7 is borne by a temporal clause, a new named subject and an RP pilcrow, without a formula.",
   "yes", "yes", None, NC,
   "The accepted rows on both sides of 20:6/20:7 say this themselves, and the first judge kept medium there and called the case moderate. The note agrees with the row and reports no defect.")],
 "boundaries_in_doubt_before_the_ruling": ["20:3/20:4: as for 20:1-20:3, with one more point for a join in the Byzantine text only, the article before the thousand-years phrase at 20:4. The seam does not rest on that word; I leave it."],
 "conclusion": "Nothing changes in the row for 20:4-20:6. One grammatical label that stands under EXTRACTED goes to the end review as tier wording."})

passages.append({"packet_row": "W9-005", "verses": "20:7-20:10", "problems": [
 P("L1F step 2; L2 steps 4, 7 and 8",
   "The row gave 'the change to future verbs' as a ground of its onset at 20:7 and of its rejection of the rival row 20:4-20:10, but future forms already stand in 20:6.",
   "yes", "no", "L1F-W9-007 and L2-W9-003 (corrections in the rationale and in the rival paragraph)", NC,
   "Measured by m2.py: rp:Rev.20.6:20 and 20.6:28 are futures and rp:Rev.20.5:6 is the last aorist indicative before the seam (REPORTED). The accepted rationale for 20:7-20:10 rests the onset on 'the clause, the new subject and the future verbs of the narration', adds that 'the tense does not change at the seam itself', and its rival paragraph says the tense is no ground for the cut."),
 P("L2 step 8",
   "An evidence entry spoke of 'future verbs in 20:8', where one future form stands.",
   "yes", "no", "L2-W9-004 (correction)", NC,
   "Measured by m2.py: of the verb rows of 20:8, rp:Rev.20.8:1 is V-FDI-3S and rp:Rev.20.8:2 and 20.8:17 are aorist infinitives (REPORTED). The accepted entry reads 'a future verb in 20:8 and aorists in 20:9'."),
 P("L1 step 5; L1F step 5",
   "unit_type vision_report is kept although no verb of seeing stands in 20:7-20:10 and 20:7-20:8 are future in form.",
   "yes", "yes", None, NC,
   "Both reviewers accept the type as the nearest in the strategy's closed list, and the row's literature_type_guess discloses the future and aorist verbs. unit_type must come from that list; no note proposes a better member, and I find none."),
 P("L2 step 2",
   "The row quotes the Byzantine text at 20:6, outside its span, across an SBLGNT sign in a verse where the wording does not differ.",
   "yes", "yes", None, NC,
   "Measured by m2.py: 20:6 is in pmarks_Rev.json sbl_variant_sites and not in rp_sbl_differences, and my own word comparison of the two witness files agrees. The strategy's disclosure duty applies where the witnesses differ, so nothing is owed there; the row for 20:4-20:6 states that the site's content is UNAVAILABLE."),
 P("L2 step 8",
   "The SBLGNT verb of 20:9 reaches lemma row G6059, whose Abbott-Smith entry is attached under K_AS_LEMMA_UNNUMBERED; no record cites that entry.",
   "yes", "no", None, ER,
   "Measured by m2.py: G6059 is the one lemma row of the part's extract whose Abbott-Smith entry carries the key K_AS_LEMMA_UNNUMBERED, and the layer stamps it REPORTED. By the layer rule the text is REPORTED but the attachment is INFERRED, and such rows go to the end review. Neither the row for 20:7-20:10 nor any finding cites the entry, so nothing in the accepted text changes.")],
 "boundaries_in_doubt_before_the_ruling": ["20:6/20:7: for a join, no device pair stands at 20:7, the tense is neutral, and the clause of 20:7 takes up the completion clause of 20:3 and 20:5. For the seam: the one temporal conjunction of its kind in 19:11-21:8 (measured), a new named subject, and an RP pilcrow at 20:7. The row names the rival 20:4-20:10 and holds medium; the first judge rated the case moderate; I leave it."],
 "conclusion": "Nothing changes in the row for 20:7-20:10. One lemma row with an INFERRED Abbott-Smith attachment is listed for the end review."})

passages.append({"packet_row": "W9-006", "verses": "20:11-20:15", "problems": [
 P("L1 steps 3 and 7; L1F step 7; L2 steps 6 and 7; L2O steps 6 and 7",
   "The disclosure of the WEB departure at 20:13 was copied into device_notes as four sentences with no tier word, with WEB words outside the row convention and a lane id.",
   "yes", "partly", "L1-W9-003, L2-W9-005 and L2O-W9-002 (correction: three tier sentences after the copied line); L1F-W9-008 sent what remains inside the copied line to the end review", NC,
   "Measured by m2.py: at 20:13 the judging verb rp:Rev.20.13:22 is V-API-3P and the possessive rp:Rev.20.13:27 is P-GPM, with agreeing SBLGNT twins, beside the singular rp:Rev.20.13:23 (all REPORTED); 20:13 is not a difference verse. The accepted device_notes now state after the copied line that it is the file's line copied whole (EXTRACTED), that its person and number labels are a reading (INFERRED), and that the footnote site is in pmarks_Rev.json (EXTRACTED), which m2.py confirms. The copied sentences still carry no tier word of their own, and that, with the quotation form and the lane id, is already with the end review as one book-wide decision; the notes add nothing to it."),
 P("L2O step 2",
   "20:12 is a verse where the witnesses differ without an SBLGNT sign; 20:14 has a sign without a difference.",
   "yes", "yes", None, NC,
   "Measured by m2.py against pmarks_Rev.json and by my own word comparison of the witness files: both statements hold. The accepted row for 20:11-20:15 discloses the SBLGNT wording at 20:12 and says the content of the site at 20:14 is UNAVAILABLE, as the strategy asks."),
 P("L1 step 2; L1F step 2; L2 step 4; L2O step 4",
   "The vision formula returns at 20:12 inside the row; all four reviewers read it as row-internal.",
   "yes", "yes", "the row's named rival (20:11 alone, then 20:12-20:15) and the strategy's own naming of 20:12", NC,
   "The row quotes the throne of 20:11 continuing in 20:12 and cites the strategy's device-onset rule, which names 20:12 as an instance inside a scene whose participants continue. No note doubts the reading, and a one-verse row at 20:11 lies outside the strategy's one-verse candidates.")],
 "boundaries_in_doubt_before_the_ruling": [],
 "conclusion": "Nothing changes in the row for 20:11-20:15. What remains of the copied 20:13 line was already sent to the end review by the first judge."})

passages.append({"packet_row": "W9-007", "verses": "21:1-21:4", "problems": [
 P("L1 steps 2 and 6; L1F step 2",
   "The row rejected the two-row rival cut at the audition of 21:3 by a strategy rule that the voice of 21:3 in fact satisfies, and spoke of 'the people of the city', which are not the text's words at 21:3.",
   "yes", "no", "L1-W9-005 and L1F-W9-009 (correction), with the first judge's seam decision for 21:2/21:3", NC,
   "book_strategy_Rev.md line 46 reads 'opens a row only with a new speaker or scene' (m2.py), and the hearing key (G0191) stands at 21:3 alone in 19:11-21:8. The accepted rival paragraph for 21:1-21:4 says the rule 'permits this cut and does not reject it' and rests the rejection on the row's own reading, and the phrase about the city's people is gone. The passed-away key (G0565) at 21:1 and 21:4 only, in both witnesses, is the frame the row keeps (measured)."),
 P("L2 steps 3 and 6",
   "The parent's title says 'the voice from the throne', while at 21:3 the Byzantine text and the WEB have the voice out of heaven and the SBLGNT has it from the throne, at a sign.",
   "yes", "yes", "L2-W9-006, sent to the end review by the first judge", NC,
   "Measured by m2.py: rp:Rev.21.3:6 carries the heaven key (G3772) and sbl:Rev.21.3:6 the throne key (G2362), with no twin between them, and the plan's title for P35 is as quoted. The WEB wording I did not re-measure (see unresolved_uncertainty). parent_collection must equal the plan's string, the row's own prose discloses both wordings, and the title is already with the end review; the notes add nothing further."),
 P("L2 step 5",
   "No RP pilcrow stands at 21:5, the verse after the row; the row discloses the absence and does not say what it concludes from it.",
   "yes", "yes", None, ER,
   "Measured by m2.py: pmarks_Rev.json rp_paragraph_starts in 19:11-21:9 are 19:11, 19:17, 19:19, 20:4, 20:7, 20:11 and 21:9, so no RP paragraph opens at 21:5. The strategy asks a row to say what it concludes from each mark separately; device_notes for 21:1-21:4 say 'nothing is concluded' of 21:1 only. 21:5 is not a chapter's first verse, so its lack of a mark is a real datum beside the rival that keeps 21:1-21:8 whole. The absence is disclosed and no fact changes, so the missing sentence is wording for the end review."),
 P("L2 step 7",
   "In the sentence on the audition formula of 21:3 the label 'a speech-introducing participle' rides under that sentence's EXTRACTED.",
   "yes", "yes", None, ER,
   "The strategy makes a grammatical label the row's reading (INFERRED); EXTRACTED there covers the device pair. L2 did not file it. No fact or boundary changes, so it is tier wording for the end review, with the like label in the row for 20:4-20:6."),
 P("L2O step 8",
   "One of L2O's five layer re-checks on this row came back UNAVAILABLE.",
   "yes", "no", "the first judge's settled point on 'The voice speaks of God in the third person'", NC,
   "The first ruling identifies the record: L2O cited only a noun, which carries no person. Measured by m3.py: rp:Rev.21.3:17 is V-FAI-3S and rp:Rev.21.3:29 V-FDI-3S (REPORTED), which support third-person verbs; the claim stays the row's reading (INFERRED), as the row says."),
 P("L1 step 5; L2O step 4",
   "The Greek offers a rival seam at 21:2/21:3: the audition formula, a new speaker and a speech of two verses.",
   "yes", "yes", "L1F-W9-009 and the first judge's seam decision for 21:2/21:3", NC,
   "The accepted row calls the audition 'a live rival seam', names the two-row cut as its strongest rival and holds medium. The first judge weighed both sides and kept one row with the case rated moderate; the unseen notes bring no signal beyond those weighed."),
 P("L1 step 2 (the inventory's idou key at 21:3); my own scan",
   "At 21:3 the 'behold' word (rp:Rev.21.3:8) is parsed as a verb form on the Byzantine side and as a particle on the SBLGNT side.",
   "yes", "no", None, ER,
   "Measured by m2.py and m3.py: rp:Rev.21.3:8 is V-2AMM-2S and its twin sbl:Rev.21.3:8 'X- --------' (both REPORTED). The row for 21:1-21:4 gives the word no parse and rests nothing on it. Both parsings are cited, neither chosen, and the token is listed for the end review under the layer rule.")],
 "boundaries_in_doubt_before_the_ruling": ["21:2/21:3: for a cut, an AUDITION pair with a new speaker at 21:3, which the strategy's rule permits to open a row, and a speech of two verses. Against: the passed-away verb of 21:1 returns at the end of 21:4 and nowhere else in the part (measured), enclosing the four verses, and the next named speaker, at 21:5, is the firmer edge. The witnesses differ at 21:3 on where the voice comes from (heaven in the Byzantine text, the throne in the SBLGNT, at a sign); neither side of the question rests on that word. I leave the row whole at medium with the rival named."],
 "conclusion": "No boundary and no fact changes in 21:1-21:4. Two wording points (the unstated conclusion from the absent pilcrow at 21:5, and a label under EXTRACTED) and one parse disagreement go to the end review."})

passages.append({"packet_row": "W9-008", "verses": "21:5-21:8", "problems": [
 P("L1 step 3",
   "The row called the speaker of the write command in 21:5 contested and yet argued the speaker of 21:6-21:8 from continuity with it.",
   "yes", "no", "L1-W9-006 (correction)", NC,
   "The accepted device_notes for 21:5-21:8 now say that the speaker of the unnamed formula in 21:5 is contested, 'so that continuity is no signal by itself', and rest 21:6-21:8 on the self-naming of 21:6. Measured by m3.py: rp:Rev.21.6:3 is V-2RAI-1S, while sbl:Rev.21.6:3 is a third-plural perfect followed by a first-person pronoun at sbl:Rev.21.6:4 (REPORTED); the row says the signal rests on the verb in the Byzantine text and on the pronoun in the SBLGNT, which is the true state of both. The speaker of the write command stays contested, as the strategy's speaker rule requires where no signal of the Greek decides."),
 P("L1 step 3; L2 step 1",
   "Three Greek speaker signals in device_notes stand inside curly double quotes, which the validator suite keeps for WEB English.",
   "yes", "yes", "L1-W9-007, L2O-W9-004, L2O-W9-005 and L2O-W9-006, all sent to the end review by the first judge", NC,
   "Measured by m2.py: three opening curly quotes stand in the row for 21:5-21:8, and every cited Greek run in the row is an exact substring of its witness verse. The delimiter is a convention question already with the end review; the notes add only that L2 left it open, which changes nothing."),
 P("L2 step 7",
   "The first-person labels at 21:5 and 21:6 rode under EXTRACTED alone.",
   "yes", "no", "L2-W9-007 (correction)", NC,
   "Measured by m3.py: rp:Rev.21.5:10 is V-PAI-1S, rp:Rev.21.6:3 V-2RAI-1S and rp:Rev.21.6:17 V-FAI-1S (REPORTED). The accepted rationale now has its own sentence: 'The first person of the verbs in 21:5 and 21:6 is a reading of the bytes (INFERRED)'."),
 P("L1 step 7; L1F step 7; L2 steps 6 and 7; L2O step 6",
   "The 21:7 disclosure line of the departures file stands in device_notes with no tier word, with an order addressed to a writer and with WEB words outside the convention.",
   "yes", "partly", "L1-W9-004, L2-W9-008 and L2O-W9-003 (correction: two tier sentences after the line); L1F-W9-010 sent the order sentence and the quotation form to the end review", NC,
   "Measured by m3.py: rp:Rev.21.7:2 is V-FAI-3S with twin sbl:Rev.21.7:2 a third-singular future (REPORTED), and 21:7 is neither a sign verse nor a difference verse, so the Greek reading the line reports holds in both witnesses. The accepted device_notes give the line's source (EXTRACTED) and the tier of its labels (INFERRED) after it. The order sentence and the WEB quotation form inside the copied line are already with the end review as a book-wide decision."),
 P("L2 step 5",
   "The row's first verse, 21:5, carries no RP pilcrow; the absence is disclosed, and the words 'nothing is concluded from that absence' stand nowhere in the row.",
   "yes", "yes", None, ER,
   "Measured by m2.py: RP paragraph starts in 19:11-21:9 are 19:11, 19:17, 19:19, 20:4, 20:7, 20:11 and 21:9; none stands at 21:5, and 21:5 is not a chapter's first verse. The strategy asks what is concluded from each mark separately, and here the mark's absence falls at the row's own onset, where its merge rival (21:1-21:8 whole) would have no seam; the row's one sentence on marks speaks only of the pilcrow at 21:9. A mark decides nothing under the strategy, so the seam does not move, but the row should say which rival the absence informs. That is a sentence of wording on a fact already disclosed, so it goes to the end review."),
 P("L2 step 4",
   "At 21:4/21:5 the Greek bears a turn of speaker and no more: no verb of seeing or hearing stands at 21:5, and its 'new' word takes up the stem of 21:1 and 21:2, tying 21:5-21:8 to 21:1-21:4.",
   "yes", "yes", None, ER,
   "Measured by m2.py and m3.py: the new key (G2537) stands at 21:1, 21:2 and 21:5 (rp:Rev.21.5:9, A-APN) in both witnesses; the hearing key stands at 21:3 only; 21:5 is not in the plan's cal_no_onset; rp:Rev.21.5:1 is an aorist of saying with a named subject. Strongest case for the seam: a speech verb with a named subject, a turn from a voice that speaks of God in the third person to speech in the speaker's own person, and the frame of 21:1 and 21:4 closing before it. Strongest case against: no formula and no RP pilcrow at 21:5, the 'new' word of 21:5 answering 21:1-21:2, and a parent of eight verses that the strategy itself lists as a low-confidence region. I keep the seam at medium_low: the named speaker and change of person are signals the strategy's speech rule names, and the rival is recorded. But the row's rival paragraph gives the whole-parent rival only 'its title' as ground and names neither the 'new' stem at 21:5 nor the absent pilcrow; the row for 21:1-21:4 does list the stem at 21:5. Stating the rival's real grounds changes no boundary, so it goes to the end review."),
 P("L2O step 7",
   "L2O filed five findings on this row; its step notes name only the first.",
   "yes", "no", "L2O-W9-003 and L2O-W9-007 (corrections); L2O-W9-004, L2O-W9-005 and L2O-W9-006 (end review)", NC,
   "All five are ruled in the first ruling's packet for 21:5-21:8. book_strategy_Rev.md line 268 names 21:5-21:8 under the low-confidence regions (m2.py), and the accepted confidence sentence now carries EXTRACTED for that clause and INFERRED for the unnamed speaker."),
 P("L2 step 8",
   "Two layer re-checks are UNAVAILABLE because 21:9 and 19:9 lie outside the part's extract; at 21:6 the self-naming verb differs between the witnesses in person and number.",
   "yes", "yes", "the first judge's settled points on the claims resting on 21:9 and 19:9, and on L2-W9-007", NC,
   "Measured by m2.py: the first four words of the Byzantine 19:9 equal a run of four words inside 21:5 after accents and punctuation are set aside, and both verses' quotations in the row are exact substrings of Rev_rp.txt. The layer has no row for 19:9 or 21:9, and nothing was filled from memory. The 21:6 difference is one of wording between the witnesses and is disclosed in the row; my twin scan, which compares only twins of the same letters, rightly does not list it as a parse disagreement."),
 P("L1 step 2 (the inventory's idou key at 21:5); my own scan",
   "At 21:5 the 'behold' word (rp:Rev.21.5:7) is parsed as a verb form on the Byzantine side and as a particle on the SBLGNT side.",
   "yes", "no", None, ER,
   "Measured by m2.py and m3.py: rp:Rev.21.5:7 is V-2AMM-2S and its twin sbl:Rev.21.5:7 'X- --------' (both REPORTED). The row for 21:5-21:8 quotes the word and gives it no parse. Both parsings are cited, neither chosen, and the token is listed for the end review.")],
 "boundaries_in_doubt_before_the_ruling": [
  "21:4/21:5: weighed in full in the problem drawn from L2 step 4 above; the seam stands at medium_low with the whole-parent rival recorded.",
  "21:6/21:7: for a cut, the victor saying heads 21:7 with a third-person verb and no speech formula. Against: the speaker's own person returns within 21:7 (a first-person future, by the row's quotation) and runs to 21:8, so the saying stays inside the speech. The witnesses do not differ at 21:7. The row names the rival; no note doubts the rejection; I leave it."],
 "conclusion": "No boundary and no fact changes in 21:5-21:8. Two points the first ruling did not reach (the unstated conclusion from the absent pilcrow at the row's own onset, and the thin statement of the whole-parent rival) and one parse disagreement go to the end review."})

settled = [
 {"point": "L2-W9-001 against L2O-W9-001: the remedy for the sentence on the rider's verbs in 19:11-19:16", "row_id": "W9-001", "after_reading_the_notes": "stands",
  "why": "The notes of both Greek reviewers on 19:11-19:16 report the same layer row (the aorist subjunctive of 19:15) and nothing else on the point. The installed limit to 'the indicative verbs' is true of all five indicatives I measured (rp:Rev.19.11:21, 19.11:23, 19.15:17, 19.15:24, 19.16:1). Nothing in the notes favours L2O's wider rewrite."},
 {"point": "L2-W9-002: L2 files on what the tense sentence at the close of 20:4-20:6 omits; L2O files nothing", "row_id": "W9-004", "after_reading_the_notes": "stands",
  "why": "L2O's notes on 20:4-20:6 record that 20:6 'ends on a future of reigning', which agrees with L2's finding and does not contest it. The futures of 20:6 hold on my measurement (rp:Rev.20.6:20, 20.6:28)."},
 {"point": "L2-W9-003: 'the change to future verbs' at the onset of 20:7-20:10 (L2 CONFLICTS; L2O HOLDS)", "row_id": "W9-005", "after_reading_the_notes": "stands",
  "why": "L2O's notes on 20:7-20:10 show it tested the futures of 20:7 and 20:8 only, as the first judge said. The claim is about a change at 20:6/20:7, and the futures of 20:6 are measured; L2's verdict remains the right one."},
 {"point": "L2-W9-005 against L2O-W9-002: the remedy for the untiered 20:13 disclosure line", "row_id": "W9-006", "after_reading_the_notes": "stands",
  "why": "Both reviewers' notes on 20:11-20:15 say the row quotes the Byzantine text at 20:13, discloses the WEB wording and rests no edge on it; they differ only on the form of remedy. The plural verb and possessive hold on my measurement. Leaving a pinned file's line whole and tiering it after is still the smaller change."},
 {"point": "'The voice speaks of God in the third person' at 21:3 (L2 HOLDS; L2O UNAVAILABLE)", "row_id": "W9-007", "after_reading_the_notes": "stands",
  "why": "L2O's step note for 21:1-21:4 gives the bare verdict and no further evidence. The third-person futures of 21:3 are measured (rp:Rev.21.3:17, 21.3:29), and the claim stays INFERRED in the row."},
 {"point": "L2-W9-007: person labels at 21:5 and 21:6 under EXTRACTED (L2 files; L2O records HOLDS)", "row_id": "W9-008", "after_reading_the_notes": "stands",
  "why": "L2O's step note for 21:5-21:8 says only that grammatical readings are marked INFERRED, which was not so for these three labels before the correction. The parses hold on my measurement, and the difference at 21:6 is one of wording between the witnesses, not of parsing one form."},
 {"point": "L2O-W9-007: 'lists 21:5-21:8 among its low-confidence regions' under INFERRED (L2O files; L2 files nothing)", "row_id": "W9-008", "after_reading_the_notes": "stands",
  "why": "book_strategy_Rev.md line 268 names 21:5-21:8 (measured by m2.py); L1 and L1F both cite the same section for the row's medium_low. A fact of a pinned file is EXTRACTED."},
 {"point": "L2-W9-008 against L2O-W9-003: the remedy for the untiered 21:7 disclosure line", "row_id": "W9-008", "after_reading_the_notes": "stands",
  "why": "As at 20:13: the notes for 21:5-21:8 agree on the Greek (a third-singular future in both witnesses, measured) and differ only on the form of remedy. L2 adds that the departures file itself routes 21:7 to the end review, which supports leaving the line whole."},
 {"point": "Two claims of the row for 21:5-21:8 that rest on 21:9 and on 19:9 (L2 UNAVAILABLE; L2O records neither)", "row_id": "W9-008", "after_reading_the_notes": "stands",
  "why": "L2's step 8 says the same as the first judge: both verses lie outside the part's extract, which is no evidence against the claims. The witness bytes hold: the shared four-word formula is measured in Rev_rp.txt, and the row's quotation of 21:9 is an exact substring."}]

eri = [
 {"row_id": "W9-001", "verses": "19:11-19:16", "what": "Parse disagreement at 19:11: rp:Rev.19.11:6 V-2AMM-2S (verb form) against its twin sbl:Rev.19.11:6 'X- --------' (particle), both REPORTED.", "why": "The layer rule orders every token the two editions parse differently to be cited both ways, chosen neither way and listed for the end review. The row rests nothing on the parse.", "from": ["L2, step 4"]},
 {"row_id": "W9-002", "verses": "19:17-19:21", "what": "Parse disagreement at 19:17: rp:Rev.19.17:19 V-PAM-2P (verb) against its twin sbl:Rev.19.17:20 'D- --------' (adverb), both REPORTED.", "why": "Same layer rule; L2 says it listed the token itself. The row calls the word a summons and gives it no parse.", "from": ["L2, step 8"]},
 {"row_id": "W9-007", "verses": "21:1-21:4", "what": "Parse disagreement at 21:3: rp:Rev.21.3:8 V-2AMM-2S against its twin sbl:Rev.21.3:8 'X- --------', both REPORTED.", "why": "Same layer rule and the same word as at 19:11; found by my twin scan of the part (m2.py), which lists four such tokens and no disagreement of case, gender, number or person.", "from": ["L1, step 2", "WBN9 scan m2.py"]},
 {"row_id": "W9-008", "verses": "21:5-21:8", "what": "Parse disagreement at 21:5: rp:Rev.21.5:7 V-2AMM-2S against its twin sbl:Rev.21.5:7 'X- --------', both REPORTED.", "why": "Same layer rule and the same word as at 19:11 and 21:3.", "from": ["L1, step 2", "WBN9 scan m2.py"]},
 {"row_id": "W9-002", "verses": "19:17-19:21", "what": "Tier wording at the close: the rationale sentence that 19:21 'answers' the purpose clause of 19:18, and the evidence entry at 19:21 ('answer the summons, measured by measure_w9.py (MEASURED)'), end a reading on MEASURED. Measured are the bird key at 19:17 and 19:21 and the flesh key at 19:18 and 19:21; the 'answer' relation is INFERRED.", "why": "The first judge corrected the same fault in the sentence about 19:19 (L1F-W9-002) and did not reach these two places. No fact or boundary changes, so it is not a correction of mine.", "from": ["L1F, step 2"]},
 {"row_id": "W9-004", "verses": "20:4-20:6", "what": "The label 'temporal clause' for the opening of 20:7 stands in a sentence whose only tier word is EXTRACTED; the same wording stands in the onset sentence of the row for 20:7-20:10 (W9-005).", "why": "A grammatical label is the row's reading (INFERRED) under the strategy; EXTRACTED covers only the sliced words. Wording only.", "from": ["L2, step 7"]},
 {"row_id": "W9-007", "verses": "21:1-21:4", "what": "The label 'a speech-introducing participle' at 21:3 stands under the EXTRACTED of the device-pair sentence.", "why": "Same class as the label at 20:7. Wording only.", "from": ["L2, step 7"]},
 {"row_id": "W9-005", "verses": "20:7-20:10", "what": "Lemma row G6059 (reached from the SBLGNT verb of 20:9) has an Abbott-Smith entry attached under K_AS_LEMMA_UNNUMBERED: REPORTED text, INFERRED attachment, stamped REPORTED by the layer.", "why": "The layer rule sends such rows to the end review. It is the only such row in the part's extract (m2.py), and nothing in the rows or findings cites it.", "from": ["L2, step 8"]},
 {"row_id": "W9-007", "verses": "21:1-21:4", "what": "device_notes disclose that no RP pilcrow stands at 21:5, the verse after the row, and do not say what is concluded from it.", "why": "The strategy asks for the conclusion from each mark separately. RP paragraph starts in the part are 19:11, 19:17, 19:19, 20:4, 20:7, 20:11 and then 21:9 (measured). One sentence would do, naming the whole-parent rival the absence informs and saying it decides nothing.", "from": ["L2, step 5"]},
 {"row_id": "W9-008", "verses": "21:5-21:8", "what": "device_notes disclose that no RP pilcrow stands at 21:5, the row's own first verse, and conclude nothing in words; the one sentence on marks speaks only of the pilcrow at 21:9.", "why": "As for 21:1-21:4, and weightier here because the absence falls at the row's onset. Not a chapter's first verse, so the strategy's blanket caution does not cover it.", "from": ["L2, step 5"]},
 {"row_id": "W9-008", "verses": "21:5-21:8", "what": "The rival that keeps 21:1-21:8 whole is credited only with the parent's title. Its grounds in the text are unstated: the 'new' word of 21:5 (rp:Rev.21.5:9) taking up 21:1 and 21:2 (key G2537 at 21:1, 21:2, 21:5), no verb of seeing or hearing at 21:5, and no RP pilcrow at 21:5.", "why": "A rival should be stated at its strongest. I keep the seam 21:4/21:5 at medium_low on the named speaker and change of person; adding these grounds to the rival paragraph changes no boundary and no confidence.", "from": ["L2, step 4"]},
 {"row_id": "W9-008", "verses": "21:5-21:8", "what": "The departures file classes the WEB wording at 21:7 ('I will give him these things', against the third-person verb of inheriting in both pinned Greek witnesses) as a translation choice. It may instead reflect a different Greek base text behind the WEB. Tier: ASSUMED; this is my recollection and no edition or apparatus is pinned here, so it is not measured and not offered as fact.", "why": "The file already routes 21:7 to the end review. If the class is wrong, the copied disclosure line in the row says too little about why the WEB differs. Only a pinned copy of the WEB's stated Greek base at 21:7 would settle it; nothing in this lane can.", "from": ["L2, step 6"]}]

n_prob = sum(len(p["problems"]) for p in passages)
n_er_prob = sum(1 for p in passages for q in p["problems"] if q["outcome"] == ER)
n_unhandled = sum(1 for p in passages for q in p["problems"] if q["handled_by"] is None and q["outcome"] != NC)

D = {"attempt_id": "rev_review_wbn9_a1", "execution_id": "rev_review_wbn9_a1#e1", "book": "Rev", "lane": "WBN9", "parts": ["W9"],
 "rows_files": [{"path": "Rev/review/accepted/W9_rows.jsonl", "sha256": ROWS_SHA}],
 "passages": passages, "settled_points": settled, "corrections_on_accepted": [], "boundary_changes": [], "for_end_review": eri,
 "accepted_rows_sha256_after": {},
 "summary": "I read all sixteen packets of part 9 (19:11-21:8) whole, each passage's notes before its first ruling, and re-measured by script every byte fact I rely on. The notes report %d problems or doubts across the eight passages; every finding the reviewers filed was ruled by the first judge, and each correction it installed holds on the accepted text and on my measurements. No settled point changes (9 of 9 stand), I make no correction, and I change no boundary. %d problems go to the end review: four tokens that the two editions parse differently (the 'behold' word at 19:11, 21:3 and 21:5 and the first word of the summons at 19:17), one lemma row with an INFERRED Abbott-Smith attachment, and wording points that change no fact, of which the first ruling had not reached a reading still ending on MEASURED at the close of 19:17-19:21, the unstated conclusion from the absent RP pilcrow at 21:5, and the thin statement of the whole-parent rival at 21:4/21:5. The witness-difference and sign lists of pmarks_Rev.json equal my own comparison of the two Greek files for every verse of the part, and all 182 cited Greek runs in the eight rows are exact substrings of their witness verses with no disclosure missing." % (n_prob, n_er_prob),
 "unresolved_uncertainty": [
  {"what": "I did not re-measure the three WEB wordings the rows and the first ruling quote (20:13, 21:3, 21:7): my script did not parse the layout of Rev_web_clean.txt and I did not spend a further run on it.", "why_it_matters": "Those wordings are REPORTED to me from the reviewers' notes and the first ruling. No decision of mine rests on them; the items they touch were already with the end review."},
  {"what": "I did not open the four landed reviewer files, TOOLKIT.md, the three phase-0 rulings, rev_device_inventory.json, the offset map, the verse inventory, rev_lib.py or greek_lib.py; of book_strategy_Rev.md I read the three sections copied in the brief and the lines my script printed (46, 189, 191, 204, 268). All 45 pins were hashed and matched.", "why_it_matters": "Device-pair claims of the rows (VISION, AUDITION and the other families at given verses) are taken from the four reviewers' agreeing notes and not re-measured by me. Whether L2's own end-review list already holds the tokens I list is unknown to me."},
  {"what": "My quotation test covers the 182 Greek runs that are followed by an rp: or sbl: citation. The reviewers count more runs (247 by L2O's rule, 173 tagged by L1F's), since some runs in evidence entries are bound by the entry's head and not by a following citation.", "why_it_matters": "For the uncited runs I rely on four reviewers' byte collations (all report zero failures) and on citation_sweep.py as they ran it; I ran no validator because I make no correction."},
  {"what": "My twin scan compares part of speech (verb against non-verb), case, gender, number and person for twins with the same letters; it does not compare tense or voice labels, for which no harmonisation is staged.", "why_it_matters": "The list of four parse disagreements is complete only for those features. 19:10 and 21:9 lie outside the extract."},
  {"what": "I routed tier and wording points to the end review and made no correction, reading the brief's rule that wording which changes no fact is not a correction. The reading at the close of 19:17-19:21 that still ends on MEASURED is the nearest case to a tier error.", "why_it_matters": "If the orchestrator holds that it is a tier error and not wording, the smallest correction would re-tier the 'answer' relation as INFERRED in two places of that row; I have not drafted or tested one."},
  {"what": "The note on the WEB's Greek base at 21:7 in for_end_review is my recollection, tier ASSUMED.", "why_it_matters": "It must not be read as a measured or sourced fact; no edition of the WEB's base text is pinned here."},
  {"what": "I did not read the ledger range for the OW-36 grant; the brief makes that optional.", "why_it_matters": "The authority line is taken from the launch message as given."}],
 "greek_collation": {"greek_script_runs_in_this_deliverable": 0, "method": "gen_deliverable.py scans the finished JSON text for any character in U+0370-U+03FF or U+1F00-U+1FFF and refuses to write if one is found; every Greek site is named by verse and token position instead of being rendered", "result": "0 runs, nothing to collate"},
 "tool_runs": [
  {"tool": "work/hash_pins.py", "rc": 0, "result": "45 pins hashed, 45 matched, 0 mismatched; W9_rows.jsonl copied to work (59672 bytes, 0 CR, 8 lines)"},
  {"tool": "work/m1.py", "rc": 0, "result": "extract row shapes; parses of rp 19.11:6, 19.15:12, 19.16:1 and twins"},
  {"tool": "work/m2.py", "rc": 1, "result": "all measurements printed; the script then stopped on its last line (WEB file layout not parsed, KeyError), so the three WEB wordings were not tested"},
  {"tool": "work/m3.py", "rc": 0, "result": "17 further parses printed; WEB layout again not parsed (0 of 615 lines), WEB wordings not tested"},
  {"tool": "validators (run_validator_suite.py, _validate_writer_part_rev.py, check_tiling.py, citation_sweep.py, check_marks.py, sweep.py)", "rc": None, "result": "not run: no correction is made, and the brief orders neither validator in that case"}],
 "e19_selfreport": "I ran no listing, no glob, no existence check and no recursive search. Every Read, hash and script opened files by the exact paths the brief names; no tool call carried a glob parameter or a directory path. One Bash call read the harness's own saved copy of my m2.py output (a tool-result file of this run, at the path the harness printed), which is not a transcript and not an input. I wrote only under my OUT directory, ran no git, wrote no receipt and touched no registry.",
 "limit": "one BOSS reading of notes; candidate-only, non-authorizing research"}

txt = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
assert not re.search("[\u0370-\u03ff\u1f00-\u1fff]", txt), "Greek script found"
assert "\r" not in txt
b = txt.encode("utf-8")
open(OUT + r"\notes_WBN9.json", "wb").write(b)
json.loads(open(OUT + r"\notes_WBN9.json", encoding="utf-8").read())
items = open(OUT + r"\work\items.jsonl", "rb").read().count(b"\n")
open(OUT + r"\work\cursor.json", "wb").write((json.dumps({"next": "DONE", "saved": items}) + "\n").encode("utf-8"))
print("sha256", hashlib.sha256(b).hexdigest(), "bytes", len(b), "passages", len(passages), "problems", n_prob, "to_end_review_problems", n_er_prob, "unhandled_before", n_unhandled, "settled", len(settled), "changes", sum(1 for s in settled if s["after_reading_the_notes"] != "stands"), "eri", len(eri), "items", items)
