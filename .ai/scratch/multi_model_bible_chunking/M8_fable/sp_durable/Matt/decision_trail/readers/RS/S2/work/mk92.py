import json
OUT = "C:/Users/lowel/AppData/Local/Temp/claude/s/114047245999/scratchpad/matt_rv/reader_S2/R92.json"
def r(i, cl, rival, checked):
    return {"decision_id": "M8-Matt-%03d" % i, "verdict": "keep", "closeness": cl, "strongest_rival": rival,
            "checked": [{"claim": c, "ref": ref, "words": w} for (c, ref, w) in checked]}
rows = [
 r(142, "very close",
   "Read 22:1-22:14 as one wedding parable (the guest without a garment is one of those gathered at 22:10, and the maxim of 22:14 judges the whole invitation). Seen here with the rows on both sides in one packet, this rival is no weaker than in packet 08: I made no seam at 22:10/22:11 in my blind pass. The row's cut rests on the king's new purpose at 22:11 and a WEB paragraph there, with no RP pilcrow; its other rival (22:7/22:8) loses because the speech of 22:8-9 argues from the refusal. Near edge 21:46/22:1: WEB paragraph and πάλιν ἐν παραβολαῖς, no RP pilcrow.",
   [("The row says 22:1 has a WEB paragraph and no RP pilcrow, 22:8 a WEB paragraph inside the span and 22:11 one after it. pmarks confirms all three WEB marks and the absence of RP marks anywhere from 22:1 to 22:14, with the next RP pilcrow at 22:15.", "22:1", "Καὶ ἀποκριθεὶς ὁ Ἰησοῦς πάλιν εἶπεν αὐτοῖς ἐν παραβολαῖς, λέγων"),
    ("The row says the servants' invitation story completes at 22:10 when the hall is filled, and that the οὖν of 22:9 grounds the third sending in the refusal. I opened 22:9-22:10: the οὖν and the closing clause are as said.", "22:10", "καὶ ἐπλήσθη ὁ γάμος ἀνακειμένων")]),
 r(143, "very close",
   "Join to 22:1-22:10 as one parable (same rival from the far side). With the whole of 22:1-22:33 in view the guest scene still reads as its own scene: the king enters with a new purpose, the sentence goes to attendants named by a different word from the servants, and 22:14 ends it before the Pharisees' plot at 22:15, where RP pilcrow and WEB paragraph both start (firm far edge, matches my seam).",
   [("The row says the king enters to view the guests at 22:11 (WEB paragraph, no RP pilcrow) and the sentence goes to other attendants than the servants of 22:3-22:10. I opened 22:11 and 22:13: the attendants are named διακόνοις, the servants earlier δούλους.", "22:13", "τοῖς διακόνοις"),
    ("The row says 22:14 repeats the RP-only clause of 20:16 and 22:15 carries RP pilcrow and WEB paragraph. pmarks confirms both marks at 22:15 and I opened 22:14: the maxim is there.", "22:14", "Πολλοὶ γάρ εἰσιν κλητοί, ὀλίγοι δὲ ἐκλεκτοί")]),
 r(144, "clear",
   "Cut at 22:17/22:18 (the question from the reply) - loses because the reply opens at 22:18 and the tax question is not answered until 22:21. Both edges are firm: RP pilcrow and WEB paragraph at 22:15 (new actors after the banquet maxim) and at 22:23 (a day marker and the Sadducees). This matches my own seams at 22:14/22:15 and 22:22/22:23.",
   [("The row says RP has a pilcrow at 22:15 and 22:23 and none inside the tax exchange, and WEB starts paragraphs at 22:15, 22:18, 22:20, 22:21 and 22:22 with mid-verse starts in 22:19 and 22:21. pmarks confirms every one of these.", "22:15", "Τότε πορευθέντες οἱ Φαρισαῖοι"),
    ("The row says the question about tax is answered at 22:21 and the questioners withdraw at 22:22. I opened both verses and they read as said; the SBLGNT verb form at 22:22 (ἀπῆλθαν) differs from RP's ἀπῆλθον as the row states.", "22:21", "Ἀπόδοτε οὖν τὰ Καίσαρος Καίσαρι")]),
 r(145, "clear",
   "Seam at 22:28/22:29 (case and reply as two rows) - loses because the case ends on an open question and the reply resolves it. Near edge 22:22/22:23: RP pilcrow, WEB paragraph and a day marker with the Sadducees. Far edge 22:33/22:34: the crowd's amazement closes it and RP pilcrow and WEB paragraph start at 22:34 with the Pharisees regrouping. The row notes a parse difference at 22:27 (πάντων, masculine in RP, neuter in SBLGNT) on which no claim rests.",
   [("The row says the unit opens with the day marker and the Sadducees at 22:23 with RP pilcrow and WEB paragraph, and a WEB paragraph at the reply 22:29 and the crowd verse 22:33. pmarks confirms those, plus the RP pilcrow at 22:34.", "22:23", "Ἐν ἐκείνῃ τῇ ἡμέρᾳ"),
    ("The row says the unit closes with the crowd's amazement, the same four words that follow the mountain discourse at 7:28. I opened 22:33 and the verse 7:28 by the verse lookup: ἐξεπλήσσοντο ἐπὶ τῇ διδαχῇ αὐτοῦ stands in both.", "22:33", "ἐξεπλήσσοντο ἐπὶ τῇ διδαχῇ αὐτοῦ"),
    ("The row says the levirate case ends on an open question at 22:28 which the reply at 22:29 resolves. I opened both verses and 22:29 begins Jesus' answer.", "22:28", "τίνος τῶν ἑπτὰ ἔσται γυνή")]),
]
out = {"packet": 92, "rows": rows, "open_end_rulings": [],
 "end_review": [
  {"verse": "22:10", "what": "Rows 142/143 versus 22:1-22:14 as one parable; no RP pilcrow at 22:11, WEB paragraph only; the guest is among those gathered at 22:10."},
  {"verse": "22:27", "what": "πάντων at 22:27 is parsed masculine in RP and neuter in SBLGNT; no edge of rows 144 or 145 leans on it."}],
 "cosmetic": []}
json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(rows))
