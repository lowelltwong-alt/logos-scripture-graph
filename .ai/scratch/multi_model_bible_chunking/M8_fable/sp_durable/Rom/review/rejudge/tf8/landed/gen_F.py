import json, sys, os
O = sys.argv[1]
ch = []
def e(c, rec, field, b, a, l, r, t, chk, ev, v):
    ch.append({"c": c, "record": rec, "field": field, "before_false_or_short": b, "after_true": a,
               "nothing_true_lost": l, "reads_right": r, "tier_right": t, "checked_against": chk,
               "evidence": ev, "verdict": v})
Y = "yes"
e("C087", 36, "story", Y, "unsettled", Y, Y, "none", "the finding",
  "'No reviewer opposed' holds. The only plan question quoted asks whether 13:10/13:11 is a parent seam; the papers lack the plan entry showing it recorded the one-passage rival 13:8-14.", "unsettled")
e("C088", 37, "story", Y, Y, Y, Y, "none", "both",
  "Writer position: one row 14:1-14:9 rejected at 14:4/14:5; earlier break 14:6/14:7 rejected at 14:10. 14:6 returns to eating in RP and SBLGNT.", "confirm")
e("C089", 38, "outcome", Y, Y, Y, Y, "none", "the finding",
  "Finding lists three ruled corrections: run-on sentence, tier parentheses, 14:14 reception note.", "confirm")
e("C090", 38, "before_after", Y, Y, Y, Y, "none", "the finding",
  "Same three corrections as C089; matches the outcome field.", "confirm")
e("C091", 39, "still_open", Y, Y, Y, Y, "none", "both",
  "RP 14:26 begins with the words 'to the only wise God' and ends with the glory formula and amen.", "confirm")
e("C092", 40, "outcome", Y, Y, Y, Y, "none", "the finding",
  "Ruling reason and still_open: the label was left for the end review; no edge moved.", "confirm")
e("C093", 41, "escalation", Y, Y, Y, Y, "none", "the finding",
  "Finding: only the second reviewer wrote that the stated ground was the question for the boss; positions show both challenged the ground.", "confirm")
e("C094", 41, "story", Y, Y, Y, Y, "none", "both",
  "15:13 is an optative wish and 15:14 starts a new address in both editions; positions say neither reviewer disputed the far end.", "confirm")
e("C095", 45, "ruling/reason", Y, Y, Y, Y, "none", "the finding",
  "Finding: the rejection follows the plan's disposition, not a measured byte fact; boss held the writer's ground to be a reading.", "confirm")
e("C096", 45, "ruling/reason", Y, "unsettled", Y, Y, "none", "both",
  "Shared opening, verbless 15:33 and future verb in 16:20 check. 'The only two places in Romans' cannot be checked: the papers hold no whole-book search and the finding does not say it.", "unsettled")
e("C097", 45, "listed_because/2", Y, Y, Y, Y, "none", "the finding",
  "Outcome: 16:21-24 kept its span and 16:20/16:21 did not move.", "confirm")
e("C098", 45, "story", Y, Y, Y, Y, "none", "both",
  "Writer position: 16:21-24 closed on 16:24 with amen; one-verse passage refused because the greetings would have no ending. RP 16:24 agrees.", "confirm")
e("C099", 45, "ruling/reason_written_by", Y, "unsettled", Y, Y, "none", "the finding",
  "Two additions do stand at the end of the reason. The reader's model, date, word-for-word copying and 'no judge wrote them' need the KR8 record-check file, not supplied.", "unsettled")
d = {"part": "F", "files_read_whole": ["TF8_F_witness.md", "TF8_F_records_05.md"], "changes": ch,
     "for_the_end_review": [
       "Record 38: positions and ruling/reason name only the run-on and label corrections; outcome now names a third (the 14:14 note) that neither field mentions.",
       "Record 45 C096: the inserted comparison states an edition reading with no tier tag."]}
json.dump(d, open(os.path.join(O, "part_F.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(ch))
