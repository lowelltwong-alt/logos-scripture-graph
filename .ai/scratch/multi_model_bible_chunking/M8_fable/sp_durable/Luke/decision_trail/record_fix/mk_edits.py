"""Corrections to Luke's hand-written entries after the record readers K1, K2 and K3. Writes edits.json: [{n, id, field, old, new, because}]. An old text of None means: add at the end.
A = readers' findings whose own wording is taken; the rest is worded here. usage: mk_edits.py READERS_DIR OUT"""
import json, sys
F = {x["id"]: x for k in ("K1", "K2", "K3") for x in json.load(open("%s/record_%s/record_check_%s.json" % (sys.argv[1], k, k), encoding="utf-8"))["findings"]}; W = {"ruling/reason": "reason"}; out = []
def add(i, f, old, new, why): out.append({"n": len(out) + 1, "id": i, "field": f, "old": old, "new": new, "because": why})
A = "K1-01 K1-02 K1-03 K1-04 K1-06 K1-09 K1-10 K1-11 K1-14 K1-15 K1-16 K1-18 K1-21 K1-22 K1-23 K1-24 K1-26 K1-27 K1-28 K1-29 K2-05 K2-06 K2-07 K2-08 K2-09 K2-10 K2-13 K2-15 K2-18 K2-26 K2-27 K2-29 K2-31 K2-32 K2-36 K2-37 K2-38 K2-39 K3-04 K3-15 K3-16 K3-18 K3-19 K3-21".split()
for q in A:
    x = F[q]
    for f in x["fixes"]: add(x["decision_id"][-3:], W.get(x["where"], x["where"]), f["old"], f["new"], q)
# readers' findings followed in other words
add("010", "story", None, "Where 2:21 belongs was sent on to the end review, and the passage that holds that verse tells of it.", "K1-08")
add("044", "story", "so they do not tie these two places alone", "though in the singular they stand only at 8:1 and 8:4", "K2-04")
add("052", "still_open", "Nothing.", "Only that the Sonnet reader first listed 9:10/9:11, inside the passage, as unsure, and that a confirm reader, before it saw our passages, called 9:11 close. Both blind readers then called the passage clear.", "K2-16")
add("052", "story", "The only rival was to begin the feeding at evening, at 9:12.", "The rival that both readers weighed was to begin the feeding at evening, at 9:12; the Sonnet reader had also first listed 9:10/9:11 as unsure.", "K2-17")
add("056", "still_open", None, "Also whether a verse that divides in the middle, as 9:43 does, should go whole to the healing or to the saying; both blind readers sent that on.", "K2-19")
add("057", "still_open", "The line at 9:42/9:43, with the end review.", "The line at 9:42/9:43, with the end review, and whether the whole of 9:43, which divides in the middle, should go to the healing or stay here; both blind readers sent that on.", "K2-23")
add("057", "story", None, "The line at 9:42/9:43, and the side to which the divided verse belongs, were sent on to the end review.", "K2-24")
D = "The row's doubt: "
add("051", "reason", None, D + "the notice is short and has no date, and a reader may fairly hear it as the echo of the mission.", "K2-01")
add("054", "reason", None, D + "the front edge rests on an audience that is named but not brought on stage, so the five verses could be read on from 9:18-22.", "K2-02")
add("056", "reason", None, D + "the natural line is in the middle of 9:43, where no passage can end, so one neighbour must hold half a verse that belongs to the other.", "K2-03")
add("058", "reason", None, D + "no scene is set at 9:46, so the passage is marked off by its subject alone, and a reader could run it on from 9:43-45 as the disciples' second failure.", "K2-20")
add("060", "reason", None, D + "the opening rests on a man speaking up, since time, road and company are unchanged.", "K2-21")
add("061", "reason", None, D + "10:13-15 could be lifted out without leaving a gap between 10:12 and 10:16.", "K2-22")
add("060", "still_open", "The question sent on is about one sentence of our plan", "How firm the front edge at 9:56/9:57 is, since only a man speaking up marks it; the confidence is medium for that. The question sent on is about one sentence of our plan", "K2-21")
add("064", "still_open", "No question was sent on.", "Also the front edge at 10:24/10:25, which gives no time or place and which the row calls not a strong one. No question was sent on.", "K2-28")
add("072", "reason", None, "The row says that the answer keeps to the Pharisees through the woes at 11:42, 11:43 and 11:44. That is loose at 11:44: in RP that woe names scribes and Pharisees, and in SBLGNT it names no one. The row's own notes say so and rest the change of hearers on the lawyer's own words at 11:45.", "K2-30, K2-33")
add("072", "story", None, "One sentence of the row is loose, since it says that the answer keeps to the Pharisees through 11:44; in the main Greek edition that verse already names scribes as well, and in the second it names no one. The row's notes say this, and how the sentence should be worded was sent on too.", "K2-30, K2-33")
add("072", "still_open", None, "Also how the row's sentence on the woe at 11:44 should be worded; that was sent on.", "K2-30, K2-33")
add("073", "story", "Both readers agreed with that.", "Both readers agreed with that, though the Sonnet reader had first listed 11:52/11:53 as unsure. The front line at 11:44/11:45 and the difference between the editions at 11:53 were sent on to the end review.", "K2-34")
add("077", "still_open", None, "Also the front edge at 12:34/12:35, which has the form alone to show for itself; the confidence is medium for that.", "K2-35")
add("083", "still_open", "No question was sent on.", "The Fable reader's question on how firm this line is in each edition was sent on.", "K3-03")
add("084", "would_change_it", None, "For the front edge the writer said that a named audience at 13:18 would strengthen it, and that a word about the healed woman inside 13:19-21 would weaken it.", "K3-05")
add("084", "story", "and the Sonnet reader noted that the row sends the question on. The writer asked that the end review say whether it is.", "and the Sonnet reader itself asked the end review for a ruling on it, as the writer had. The front edge at 13:17/13:18 also stays open: the Sonnet reader had first listed it as unsure, and the Fable reader asked the end review about it, since it is firmer in the main edition than in the second.", "K3-06, K3-07")
add("085", "story", "The Sonnet reader was unsure whether the two are one stage of the journey, since Jerusalem and the prophets are named in both. The Fable reader had drawn the line.", "Both blind readers had drawn the line between them. The Sonnet reader had also listed it as unsure, since Jerusalem and the prophets are named in both and they could be one stage of the journey, and it asked the end review about it.", "K3-10")
add("085", "still_open", "Whether 13:22-35 is one stage of the road.", "Whether 13:22-35 is one stage of the road; the question was sent on.", "K3-08")
add("087", "story", "The passage is listed only because a question about this place was sent on for the end review.", "The passage is listed only because a question about our plan was sent on to the end review: the plan ties the scenes of this meal together by a rule that no longer names them. It does not ask where this line falls.", "K3-11")
add("090", "story", "It is listed because its front edge is part of the question about the three verses before it.", "It is listed because its front edge is part of the question about the three verses before it, and because a question about how our plan ties this meal together was sent on with every passage of 14:1-24.", "K3-12")
add("091", "reason", "has no speaker, no new hearer and no introduction", "brings no new speaker, no new hearer and no introduction", "K3-13")
add("091", "still_open", "Nothing.", "Only that the Sonnet reader first listed 14:26/14:27, inside the passage, as unsure; it kept the passage whole and called it clear, and its review does not come back to that place.", "K3-14")
add("095", "still_open", None, "The confidence is also held down because 16:16, 16:17 and 16:18 hang together loosely. A start at 16:15, which would leave the sneer with the steward's passage, is a second rival.", "K3-17")
add("096", "story", None, "Whether 16:14-31 is one passage was sent on to the end review. A sentence of the row that put SBLGNT's sign at 16:23 on Hades, when it stands on the verb for seeing, was false and was corrected.", "K3-20")
add("105", "still_open", "The question was sent on; no one asked for another edge.", "The question was sent on; no one asked for another edge. The Sonnet reader first listed 18:27/18:28, inside the passage, as unsure, and then refused a fresh start there, since leaving everything answers what the ruler would not do.", "K3-22")
add("113", "still_open", "That was sent on. Nothing is open about the boundary.", "That was sent on. The Sonnet reader's question about pairing the summary at 19:47-48, just before this passage, with the one at 21:37-38 was also sent on. No one asked for another edge here.", "K3-23")
add("113", "story", "The next sentence of the notes gives both editions rightly, so nothing was changed.", "The next sentence of the notes gives both editions rightly, so nothing was changed. That question was sent on, and so was the Sonnet reader's question about pairing the summary at 19:47-48 with the one at 21:37-38.", "K3-24")
add("018", "story", "No reader asked for another boundary, though", "Two points of wording were sent on to the end review; no reader asked for another boundary, though", "K1-13")
add("049", "still_open", None, "The Sonnet reader also sent on the opening word at 8:40 that only RP prints: the edge rests on wording that both editions print, and the owner's grading question remains open.", "K2-12")
add("084", "still_open", "The question sent on is whether our exception to the rule on new verbs of speaking is right here.", "The Fable reader's question on how firm that edge is in each edition was sent on, and so was the question whether our exception to the rule on new verbs of speaking is right here.", "K3-07")
H = "the entry said nothing, though a reader had first listed a place as unsure"
add("107", "still_open", "Nothing.", "Only that the Sonnet reader first listed the front edge, at 19:1, as unsure, and then kept the passage and called it close.", H)
add("125", "still_open", "Nothing.", "Only that the Fable reader first listed 22:3, inside the passage, as unsure, and then kept the passage and called it close.", H)
X = "the M8 parent, 2026-12-21: the readers' brief showed 7:30/7:31 as its example"
add("042", "story", "Both readers had marked that place as unsure. All refused the cut", "Both readers had marked that place as unsure, but our instructions to them had shown this very place as the example of how to write an answer, so their shared doubt can't count as independent. All refused the cut", X)
Y = "the M8 parent, 2026-12-21: a line at a place the reader had been shown is not independent"
add("020", "story", "The Fable reader had drawn the same line before it saw ours, and both kept it.", "The Fable reader had drawn the line at 4:16 before it saw ours, and both kept it.", Y)
add("039", "story", "Both readers had drawn the same line before they saw ours.", "Both readers had drawn the same line, but a new packet of their text began there, so that agreement isn't independent.", Y)
add("046", "story", "Both readers had drawn it themselves.", "Both readers had drawn the line at 8:19 themselves.", Y)
add("135", "story", "Both readers had drawn both edges and called the passage clear.", "Both readers had drawn both edges and called the passage clear, though a new packet of their text began at 23:1, so only the front edge was theirs alone.", Y)
add("107", "still_open", "the Sonnet reader first listed the front edge, at 19:1, as unsure", "the Sonnet reader, in a second look at the joins, listed the closing edge, at 19:1, as unsure", "found by the orchestrator, 2026-12-21: 19:1 is where the next passage begins")
Z = "the M8 parent, 2026-12-21: the record says that the question is with Lowell"
add("049", "still_open", "and the owner's grading question remains open.", "and the owner's question, how to grade a passage with such words, is with Lowell since 2026-12-21.", Z)
add("127", "still_open", "that question is the owner's and was sent on, and no edge rests on them.", "that question is the owner's, was sent on, and is with Lowell since 2026-12-21; no edge rests on them.", Z)
add("131", "still_open", "that is the owner's question, and it was sent on.", "that is the owner's question; it was sent on, and is with Lowell since 2026-12-21.", Z)
add("148", "still_open", "which is the owner's question and was sent on; no edge rests on them.", "which is the owner's question, was sent on, and is with Lowell since 2026-12-21; no edge rests on them.", Z)
# the same classes, found by script over every entry
G = "a grade word that is not the row's grade"; N = "the story did not say that a question was sent on"
add("079", "story", "said that the low confidence is right", "said that the medium-low confidence is right", G)
add("104", "story", "gave the same reason for a low confidence", "gave the same reason for a medium-low confidence", G)
add("128", "story", "listed only for its low confidence", "listed only for its medium-low confidence", G)
add("104", "story", "which now says only that the use of these verses is disputed", "which now says that the use of these verses is disputed", "the note says more than that")
add("021", "still_open", "Only a question about our plan of the book was sent on", "The front edge at 4:15/4:16, which parts a summary of two verses from the visit it leads into; the confidence is medium for that. A question about our plan of the book was sent on", "the row's own doubt was not named")
add("029", "still_open", "Whether 5:27-39 should be one passage.", "Whether 5:27-39 should be one passage; the question was sent on.", "K1-19")
add("037", "still_open", "since 6:46 has no word of the narrator.", "since 6:46 has no word of the narrator; the question was sent on.", "K1-25")
add("010", "still_open", "Where 2:21 belongs, which is treated with that verse.", "Where 2:21 belongs, which is treated with that verse; the question was sent on.", "K1-08")
add("108", "still_open", "No question was sent on.", "The one question sent on is how a note on SBLGNT's words at 19:5 should be worded.", "the entry said that no question was sent on")
T = {"009": "The one question sent on to the end review is how a note on the word firstborn at 2:7 should be worded.", "015": "A question about 3:18, in the next passage, was sent on to the end review.", "029": "Whether 5:27-39 should be one passage was sent on to the end review.",
     "033": "Whether 6:17-19 belongs with this scene was sent on to the end review.", "039": "The question was sent on to the end review.", "067": "That front line was sent on to the end review.", "086": "Whether 13:22-35 is one stage of the road was sent on to the end review.",
     "098": "The front line was sent on to the end review.", "101": "The front line was sent on to the end review.", "103": "How that note should be worded was sent on to the end review.", "104": "Whether 18:15-30 should be one passage was sent on to the end review.",
     "108": "The one question sent on to the end review is how a note on SBLGNT's words at 19:5 should be worded.", "118": "Whether 20:45-21:4 should be one passage was sent on to the end review.", "121": "Whether 21:12 should begin a passage and 21:10 should not was sent on to the end review.",
     "122": "Whether 21:25 should begin a passage was sent on to the end review.", "123": "Whether a cut inside a speech may rest on form alone was sent on to the end review.", "149": "Whether three verses with no word of the narrator should stand alone was sent on to the end review.",
     "127": "How to grade a passage that holds those bracketed words is the owner's question, and it was sent on to the end review.", "129": "How to weigh such a line was sent on to the end review.", "133": "The line was sent on to the end review as a close question.",
     "134": "Whether these verses stand alone was sent on to the end review.", "140": "Whether it should begin at 23:32 or 23:33, and whether 23:39 starts a scene of its own, were sent on to the end review.", "143": "Whether it should begin at 23:55 or at 24:1 was sent on to the end review.",
     "145": "The front line was sent on to the end review.", "146": "Whether 24:36-49 should be one passage was sent on to the end review.", "147": "The line was sent on to the end review.", "148": "How to treat the bracketed words of 24:51-52 is the owner's question, and it was sent on to the end review."}
T.update({"006": "Whether 1:39-56 should be one passage was sent on to the end review.", "012": "Whether 2:21 belongs here and whether 2:39 should start a passage were sent on to the end review.", "016": "Whether 3:18 belongs with John's preaching or here was sent on to the end review.",
     "051": "The one question sent on to the end review is what kind of passage this is.", "063": "The line at 10:20/10:21 was sent on to the end review.", "094": "Whether the parable stops at 16:7 or at 16:8 was sent on to the end review.",
     "095": "Whether 16:14-31 should be one passage was sent on to the end review.", "105": "The front line at 18:17/18:18 was sent on to the end review."})
for i, s in T.items(): add(i, "story", None, s, N)
add("011", "story", "so their later agreement does not settle it.", "so their later agreement does not settle it, and the question was sent on to the end review.", N)
add("100", "story", "The confidence is medium-low, and neither reader drew the line first.", "The confidence is medium-low, and since neither reader drew the line first, it was sent on to the end review.", N)
add("119", "story", "Both readers called the front line very close.", "Both readers called the front line very close, and it was sent on to the end review.", N)
json.dump(out, open(sys.argv[2], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print("edits", len(out), "| findings answered by an edit:", len({q for e in out for q in e["because"].split(", ") if q in F}), "of", len(F), "| the others:", [q for q in F if q not in {z for e in out for z in e["because"].split(", ")}])
