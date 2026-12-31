import json, sys
p = sys.argv[1]
d = json.load(open(p, encoding="utf-8"))
prop = ["Matt.25.41-Matt.26.2"]
note172 = ("Join this row and M8-Matt-173 as one row 25:41-26:2. The seam 25:45/25:46 is not marked by the text on either face: "
 "25:45 ends an answer, and 25:46 goes on with Καὶ, a future verb in the series ἐρεῖ (25:41), ἀποκριθήσονται (25:44), ἀποκριθήσεται (25:45), "
 "ἀπελεύσονται (25:46), and οὗτοι, which means those addressed in 25:41-45. So 25:46 is the last sentence of the speech this row holds, and a row "
 "that opens on it opens on a connective and a pronoun with nothing to stand on. The strategy's rule D1 and its check C7 want the formula of 26:1 "
 "and the saying of 26:2 to end the row that holds them, inside the discourse's parent, and its check C1 refuses a row that starts at 26:1; a row "
 "25:41-26:2 meets all three: second speech, its closing sentence on both groups, then the narrator's formula and the passion saying. Eight verses "
 "is inside the working size. That 25:46 also names the righteous is true and belongs in the joined row as the reason the verse closes the scene as "
 "well as the speech. Keep the present arrangement (25:46-26:2 as a hinge row) as the stated rival. If the strategy's bar on a row starting at 26:1 "
 "is lifted at the end review, the division the text marks most plainly is 25:41-46 and 26:1-2, since 26:1 says in so many words that the speech "
 "ended before it.")
note173 = ("Fold this row into 25:41-26:2; see the note at M8-Matt-172. As written the row opens at 25:46 on Καὶ ... οὗτοι, a connective and a "
 "demonstrative whose antecedent lies in the row before, and it places the end of the fifth discourse, which the formula of 26:1 itself announces, "
 "after its first verse. The row's own voice note has 25:46 Jesus and 26:1 narrator. Joined to 25:41-45 the closure still ends the row that holds "
 "it (strategy C7) and no row starts at 26:1 (C1). The row's material on the formula, the prediction, the rival 26:1-5 and the divided readings of "
 "25:46 stands and should be carried into the joined row; the low confidence about whether 26:1 closes or opens is honest and may stay.")
for r in d["rows"]:
    if r["decision_id"] == "M8-Matt-172":
        r["proposed"] = prop; r["note"] = note172; r["closeness"] = "close"
        r["strongest_rival"] = ("The row as written, with 25:46 set apart because it names both groups. It loses: 25:46 is the last sentence of the speech "
          "and continues the chain of future verbs of 25:41-45, and its subject is a demonstrative whose antecedent is the group this row addresses. "
          "A second rival, 25:41-46 with 26:1-2 alone, follows the text most plainly but starts a row at 26:1, which the strategy forbids.")
    if r["decision_id"] == "M8-Matt-173":
        r["proposed"] = prop; r["note"] = note173; r["closeness"] = "close"
        r["strongest_rival"] = ("The row as written, a hinge of verdict, formula and prediction. It loses because it starts inside the speech, on the "
          "speech's last sentence, and so sets the plainest seam of the stretch (speaker's last word, then the narrator's formula) one verse inside a row "
          "while cutting where the text marks nothing. For the far edge, the rival 26:1 opening the passion (26:1-5) loses because the formula looks "
          "back and its main verb governs the saying of 26:2; I marked 26:2/26:3 as a doubt blind.")
for e in d["end_review"]:
    if e["verse"] == "26:1":
        e["what"] = ("Whether 26:1-2 closes the fifth discourse or opens the passion (the strategy's own open question), and whether the closure may stand "
          "as a row of its own. This read joins 25:41-26:2 under the strategy's present rule that no row starts at 26:1; the text's plainest line is 25:46/26:1.")
json.dump(d, open(p, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("ok", len(d["rows"]))
