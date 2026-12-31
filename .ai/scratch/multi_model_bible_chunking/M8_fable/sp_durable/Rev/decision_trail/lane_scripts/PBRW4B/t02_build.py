import json, hashlib, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW4B"

def rows(p):
    d = {}
    for ln in open(p, "rb").read().decode("utf-8").split("\n"):
        if ln.strip():
            r = json.loads(ln); d[r["decision_id"]] = r
    return d
acc = rows(SP + r"\Rev\review\accepted\W4_rows.jsonl")
mine = rows(OUT + r"\work\W4_rows_corrected.jsonl")
s1 = OUT + r"\ruling_PBRW4B.json"
s1sha = hashlib.sha256(open(s1, "rb").read()).hexdigest()
assert s1sha == "176cec63e2d21ec12cf64eb3fdafa6108d68ff0b12be93427fdf3cefa3361cf5"

V = {"W4-007": "7:1-7:8", "W4-008": "7:9-7:12", "W4-009": "7:13-7:17", "W4-010": "8:1-8:1", "W4-011": "8:2-8:5"}
same = []
for b, v in [("6:17/7:1", "6:17-7:1"), ("7:8/7:9", "7:8-7:9"), ("7:12/7:13", "7:12-7:13"), ("7:17/8:1", "7:17-8:1"), ("8:1/8:2", "8:1-8:2"), ("8:5/8:6", "8:5-8:6")]:
    same.append({"subject": "boundary " + b, "verses": v})
for f, r in [("L1F-W4-005", "W4-007"), ("L1F-W4-007", "W4-010"), ("L2-W4-005", "W4-007"), ("L2-W4-006", "W4-007"), ("L2-W4-007", "W4-007"), ("L2-W4-009", "W4-010"), ("L2O-W4-013", "W4-007"), ("L2O-W4-014", "W4-007"), ("L2O-W4-015", "W4-007"), ("L2O-W4-016", "W4-007"), ("L2O-W4-017", "W4-007"), ("L2O-W4-018", "W4-008"), ("L2O-W4-020", "W4-009"), ("L2O-W4-021", "W4-009"), ("L2O-W4-022", "W4-009"), ("L2O-W4-023", "W4-010"), ("L2O-W4-024", "W4-010"), ("L2O-W4-025", "W4-010"), ("L2O-W4-027", "W4-011"), ("L2O-W4-028", "W4-011")]:
    same.append({"subject": f, "verses": V[r]})
same.append({"subject": "parse disagreement listed for the end review, tokens rp:Rev.7.11:5 and sbl:Rev.7.11:5", "verses": "7:11-7:11"})
same.append({"subject": "target answer on the seals with the seventh seal at 8:1 (follows the disposition)", "verses": "7:1-8:1"})
same.append({"subject": "target answer on the trumpets, as far as 8:2-8:5 (follows the disposition)", "verses": "8:2-8:5"})
same.append({"subject": "verdict on the writer's rows: accept with corrections", "verses": "7:1-8:5"})

def D(subject, verses, kind, first, fresh, cause, stands, why, change, part="W4"):
    return {"subject": subject, "part": part, "verses": verses, "kind": kind, "first_ruling": first, "fresh_ruling": fresh, "cause": cause, "which_stands": stands, "why": why, "would_change_it": change}

diffs = [
D("L1-W4-001", "8:1-8:2", "disposition",
  "Sent to the end review with no change to the row for 8:1. It said that no byte fact in the row's sentences was found false, and that the reviewer's citations of the strategy were carried as reported and not re-measured.",
  "Two corrections in the row for 8:1: restore the words 'sixth and seventh' in the row's citation of the strategy (my correction 13), and replace the sentence that rejects the rivals 8:1-8:2 and 8:1-8:5 as 'a containment claim' with a sentence resting on the seeing formula and new participants of 8:2 (my correction 14).",
  "partial read", "merged",
  "The two halves must be parted. The citation is a byte fact: the row says, under the tier EXTRACTED, that section 1 of book_strategy_Rev.md leaves open whether a septet contains what stands 'between its members', and line 11 of that file reads 'between its sixth and seventh members' (re-measured in this step by sed on line 11). The first ruling did not open that line, and its own reason for another finding repeats the same shortened wording of rule 12; so on this half my ruling stands and the accepted row still needs the restored words. The other half is different. The sentence that rejects the rivals is tiered INFERRED, it is the writer's own reasoning, and it concerns which way 8:1 faces, a question strategy_plan_Rev.json reserves for the end review with three rivals at 8:1, 8:1-8:2 and 8:1-8:5. Once the citation is exact the weakness of the ground is visible on the page, and a weak inference is not a false statement. Replacing the writer's ground with a reviewer's ground went further than a boss ruling should on a reserved question; on this half my step-one ruling was wrong and the first ruling stands. My replacement text goes to the end review as a candidate.",
  "A rule that a boss ruling may rewrite the ground on which a row sets a recorded rival aside would restore my correction 14; a showing that line 11 of the strategy reads otherwise than measured would undo the citation fix."),
D("L1-W4-002", "8:2-8:5", "disposition",
  "Sent to the end review with no change to the row for 8:2-8:5; the weighing of the rival (8:2 joined to 8:1, then 8:3-8:5) was left as landed.",
  "Three corrections in the row for 8:2-8:5: restore 'sixth and seventh' in the citation of section 1 (my correction 18), restore 'between members' in the citation of section 8 rule 12 (my correction 19), and replace the rejection sentence with one resting on the seeing formula of 8:2 and the lack of an onset family at the head of 8:3 (my correction 20).",
  "partial read", "merged",
  "Same division as for the row of 8:1. Both citations stand under EXTRACTED and both drop the words that limit them: line 11 of book_strategy_Rev.md reads 'between its sixth and seventh members' and line 287 (section 8 rule 12) reads 'It does not say what the series contains between members' (both re-measured in this step). Without those words the two rules are made to reach 8:2, which stands after the seventh seal and not between members. The first ruling did not re-measure these lines, so corrections 18 and 19 stand and the accepted row still needs them. The rejection sentence itself is INFERRED reasoning on the reserved question of which way 8:1 and 8:2-8:5 face; its second ground (that the rival parts 8:2 from 8:6) is weak, since this row also ends at 8:5, but it is not false. Replacing it was beyond what the ruling needed; there my step-one ruling was wrong and the first ruling stands. My replacement goes to the end review as a candidate.",
  "The same two things as for L1-W4-001."),
D("L1F-W4-006", "7:8-7:13", "disposition",
  "Sent to the end review: no change ordered, because the confidence word is a judgement and the reviewer gave no exact replacement; it asked the end review whether the grounding sentence should be reworded and whether 'high' may stand beside the 'medium' of the neighbouring rows.",
  "One correction in the row for 7:9-7:12: the sentence that grounds 'high' is rewritten so that it describes each edge as the files show it (my correction 6). The confidence stays 'high'.",
  "judgement", "merged",
  "The sentence in the accepted row says that each edge has 'a formula or an amen on one side and a new participant or speaker with an RP pilcrow on the other'. That is true of 7:12/7:13 and not true of 7:8/7:9: there the two formulae, the new participant and the RP pilcrow all stand on 7:9, and 7:8 has only the end of the tribe list. The first ruling states these same facts in its own entry and still leaves the sentence. A description of where the signals stand is a matter of fact, not of confidence, and a boss may write the replacement when the reviewer gives none; so the sentence is corrected. The first ruling is right on its second point, and I keep it: whether 'high' may stand here beside 'medium' for 7:1-7:8 is a rule for several rows and goes to the end review. Step one left that question only in my list of uncertainties.",
  "A reading of 'on one side ... on the other' under which 7:8/7:9 fits the sentence; I do not see one."),
D("L2-W4-010", "8:5-8:5", "disposition",
  "Sent to the end review: the supplied object is a reading, not a conflict with a layer row, and it sits in the close sentence of a row whose close a neighbouring part cites; left as landed.",
  "One correction in the row for 8:2-8:5: 'the angel casts the censer down' becomes 'the angel throws to the earth' (my correction 16).",
  "judgement", "fresh",
  "In both witnesses the verb of throwing in 8:5 (rp:Rev.8.5:15) has no written object; the only accusatives after it are the two words of 'to the earth' (rp:Rev.8.5:17 and :18), and the censer is the object of the first verb of the verse. The two rulings agree on these bytes. The accepted row states the supplied object in its own voice inside a sentence whose tier is EXTRACTED, which is the same fault (a reading under a tier stronger than its evidence) that the first ruling itself corrected in four other sentences of these rows. The first ruling's own entry says a neutral wording would remove the question, and the replacement is that neutral wording. Its concern for the neighbouring part does not hold on the bytes: the packet with the accepted rows for 8:6 and 8:7 does not contain the word 'censer' (grep in this step), and the close rests on the storm list of 8:5, which is untouched. I must add that my own step-one boundary ruling on 8:5/8:6 used the same supplied object ('the casting of the censer to the earth'); that wording of mine was wrong for the same reason.",
  "A rule that a row may supply an unwritten object where the translations supply one."),
D("L2O-W4-026", "8:1-8:3", "disposition",
  "Dismissed: 'following the RP layout' for the rival 8:1-8:2 claims nothing about 8:1, and the next two sentences of the row state the marks it rests on (no RP pilcrow at 8:2, one at 8:3).",
  "Sent to the end review as wording that may over-suggest that RP opens a unit at 8:1.",
  "judgement", "first",
  "Both rulings leave the row unchanged and agree that no fact in it is wrong. The phrase is explained by the two sentences that follow it in the row for 8:1, each true of pmarks_Rev.json, and after the correction of the paragraph-extent sentence the row asserts nothing about a paragraph at 8:1. Nothing remains for the end review to decide, so the dismissal is the better disposition and my sending it on was needless.",
  "Nothing in the bytes; only a wish to tidy the phrase."),
D("L2-W4-008 and L2O-W4-019 (the replacement text)", "7:17-8:1", "correction",
  "Corrected: the quotation of 8:1 keeps EXTRACTED, and a new sentence says 'I read a narrative verb with a new subject there' under INFERRED. It does not choose which verb of 8:1 carries the signal.",
  "Corrected with the longer text of one reviewer: the first verb leaves its subject unexpressed, and the narrative verb with a new subject is taken from the main clause, whose subject is the silence (INFERRED).",
  "judgement", "first",
  "Both texts cure the fault the two reviewers found in the row for 7:13-7:17, one EXTRACTED over a quotation and a grammatical reading. The accepted text is true: at 8:1 there is a narrative verb with a new subject (the main clause, whose only nominative is rp:Rev.8.1:8), and it is tiered INFERRED. My text is more exact about which verb, but it puts a syntactic analysis in the writer's mouth that the word-study extract, which has no syntax, cannot carry, and the accepted row does not need it. The accepted text stands. What mine adds, that the opening verb of 8:1 has no written subject, is evidence for the open question of which way 8:1 faces and is already in my end-review point on that question.",
  "A rule that the row must name the verb that carries a speech-ending signal."),
D("PBR-W4B-01 ('framing participle' under EXTRACTED in the evidence entries at 7:8)", "7:8-7:9", "end_review",
  "Named in its list of uncertainties as a class not corrected (the entries of the rows for 7:1-7:8 and 7:9-7:12), with a call for one tier sweep.",
  "Sent to the end review as a point of its own.",
  "wording only", "merged",
  "Same substance in two places of the two files: neither ruling corrects it and both want it looked at once for all rows. It stays on the end-review list.",
  "Nothing."),
D("PBR-W4B-06 (tier of 'a narrative verb with a new subject' at 7:11 and 7:13)", "7:11-7:13", "end_review",
  "Named in its list of uncertainties as a class not corrected, for the row of 6:1-6:2 and the row of 7:9-7:12.",
  "Sent to the end review as a class rule, for the rows of 7:9-7:12 and 7:13-7:17 (the accepted row for 7:13-7:17 still has the description under EXTRACTED at 7:13).",
  "wording only", "merged",
  "Same class, different lists of rows because the first ruling covered the whole part and mine only 7:1-8:5. The end review should take the union: 7:11 and 7:13 from my rows and the row the first ruling names outside them.",
  "Nothing."),
D("PBR-W4B-02 (where the elder's answer ends, 7:14 or 7:17)", "7:14-7:17", "added",
  "No entry; the row for 7:13-7:17 itself asks the end review.",
  "Carried to the end review as a point of the ruling.",
  "wording only", "fresh",
  "The row already carries the request in its own text, so the first ruling loses nothing by not repeating it; listing it in the ruling only makes sure it is not overlooked. No fact differs.",
  "Nothing."),
D("PBR-W4B-03 (which way 8:1 faces: alone, 8:1-8:2 or 8:1-8:5)", "8:1-8:5", "end_review",
  "Carried under the two L1 findings and in its answer to the first target: the question stays open and no rival is decided.",
  "Carried as a point of its own, with the byte evidence on each side.",
  "wording only", "merged",
  "The same open question, filed under different headings. After this comparison the two L1 findings go to the end review for the rejection sentences as the first ruling had them, and my point adds the evidence (the unwritten subject of the opening verb of 8:1, the seeing formula of 8:2, the RP pilcrow at 8:3 and none at 8:2).",
  "Nothing."),
D("PBR-W4B-04 ('What stands behind it is UNAVAILABLE' for the SBLGNT sign at 8:1)", "8:1-8:1", "added",
  "No entry. It corrected the like sentence in the rows for 7:9-7:12, 7:13-7:17 and 8:2-8:5, each on a reviewer's finding; no finding named the sentence in the row for 8:1, and the accepted row still has it.",
  "Sent to the end review as wording: the sign at 8:1 stands on the word where SBLGNT and RP differ and the row prints both forms, so only the manuscripts are unavailable.",
  "judgement", "fresh",
  "The first ruling worked from the findings and this sentence had none. The sentence can be read as true (of the manuscripts) or as too wide (of the reading), so it is wording and not a fact error, and it goes to the end review and not into a correction. RP reads one conjunction at the head of 8:1 and SBLGNT another behind a sign; the row for 8:1 quotes both.",
  "A decision to sweep all such sentences to the wording 'which manuscripts stand behind it'."),
D("PBR-W4B-05 (parent seam at 8:5/8:6, or 8:2-8:6 as one unit)", "8:2-8:6", "added",
  "No separate entry; its answer to the second target says the close and its recorded rival are left as landed, and the row itself asks the end review.",
  "Carried to the end review as a point of the ruling.",
  "wording only", "fresh",
  "The row for 8:2-8:5 already asks the question in its own text; the two rulings do not differ on any fact or on the boundary.",
  "Nothing."),
D("boundary rulings as such (six boundaries from 6:17/7:1 to 8:5/8:6)", "6:17-8:6", "added",
  "The first ruling has no section of boundary rulings; it changed no span, and the accepted rows have the spans of the landed rows (measured: the span of each of the five rows is equal in the landed, accepted and my corrected copies).",
  "Six boundary rulings, each 'holds', with a case for, a case against and a confidence (high, high, medium, high, medium_low, medium_low).",
  "wording only", "merged",
  "No boundary is decided differently: both rulings leave every edge of 7:1-7:8, 7:9-7:12, 7:13-7:17, 8:1 and 8:2-8:5 where the writer put it. Mine adds reasons the first did not write down. One sentence of mine was loose: on 8:1/8:2 I wrote 'low confidence' in the reason and 'medium_low' in the field; the field is what I meant.",
  "Nothing in this comparison; the end review's answer on which way 8:1 faces could move 8:1/8:2."),
D("the strategy's own line on the missing pilcrows at 8:1 and 8:2", "8:1-8:2", "missed",
  "Listed as an uncertainty: line 171 of book_strategy_Rev.md counts 'no pilcrow at 8:1 or 8:2' against the seam, while section 8 rule 9 forbids concluding from the absence at a chapter's first verse; the strategy's next version may need the same care.",
  "No such note. I reconciled the two lines in my reason on L2-W4-009 (read with line 145, the absence counts for 8:2 and is only a disclosure for 8:1) and did not flag the strategy's wording.",
  "judgement", "merged",
  "The two readings agree on what the row may do; the first ruling also saw that the strategy's own sentence invites the mistake the row made. That note is worth keeping for the strategy's next version, and I missed it.",
  "Nothing."),
D("SBLGNT sign sites without a difference from RP", "7:4-7:16", "missed",
  "Measured all 41 sign sites of the part by a token alignment of its own: 39 meet a difference at or beside the signed word; those without are in 7:4 and 7:16.",
  "Checked the signs of 7:9, 7:14-7:17 and 8:3 only, because those were under a finding; found 7:16 to be the one without a difference there.",
  "partial read", "first",
  "The first ruling's sweep was wider than mine. On 7:4 my reading of the two witness lines in this step differs slightly: RP has a connective and another spelling of 'forty' right after the first signed word and a genitive where SBLGNT has a nominative at the second, so whether a 7:4 site counts as 'without a difference' depends on how 'beside' is measured. No sentence of the row for 7:1-7:8 rests on it: the accepted row says only that the manuscripts behind the signs cannot be derived, which is true either way.",
  "Nothing in the rows."),
D("one-sided decodes not listed for the end review", "7:5-8:2", "end_review",
  "Reports 16 twin pairs in the part whose decoded case, gender or number differ only because one scheme gives none; not re-measured, not listed.",
  "Reports for my rows the numeral 'twelve' of 7:5-7:8 (twelve times), 'seven' in 8:2 (twice) and the vocative of 7:14; not listed.",
  "wording only", "merged",
  "The same class and the same decision (not on the end-review list unless a rule says so). The counts differ because the first ruling counts the whole part and I count 7:1-8:5; neither count was re-measured against the other.",
  "A declared rule on one-sided decodes."),
D("layer rulings and checks (count and form)", "7:1-8:5", "disposition",
  "Ten layer rulings for the part; the one on 'casts the censer down' (8:5) is carried to the end review and the one on 'following the RP layout' (8:1) is dismissed. Validator suite on its corrected copy: GREEN, 495 triage flags.",
  "Fourteen layer rulings for 7:1-8:5; the one on 8:5 is upheld and the one on the RP layout goes to the end review. Validator suite on my corrected copy: GREEN, 497 triage flags.",
  "wording only", "merged",
  "The two differing layer rulings follow the dispositions of L2-W4-010 and L2O-W4-026 and stand as decided there (mine for 8:5, the first for 8:1). My four extra entries record points where only one Greek reviewer filed a finding and no layer row was in question; they add no decision. The flag counts differ because the two corrected copies differ in wording; flags are questions and neither ruling read them one by one. Every token parse both rulings cite is the same (7:3, 7:5, 7:8, 7:11, 7:15-7:17, 8:1, 8:5).",
  "Nothing."),
]

def C(n, row, field, old, new, frm, reason):
    a = acc[row][field]
    assert isinstance(a, str) and a.count(old) == 1, (n, a.count(old))
    assert not re.search(r"[\u0370-\u03ff\u1f00-\u1fff]", old + new)
    return {"n": n, "part": "W4", "row_id": row, "field": field, "old": old, "new": new, "from": frm, "reason": reason}

corr = [
C(1, "W4-008", "boundary_rationale",
  "Each edge carries a formula or an amen on one side and a new participant or speaker with an RP pilcrow on the other, which is why the row stands at high (INFERRED).",
  "The onset has its formulae, its new participant and its RP pilcrow all on 7:9, after a list that 7:8 closes, and the close has an amen at 7:12 on one side and a new speaker with an RP pilcrow at 7:13 on the other, which is why the row stands at high (INFERRED).",
  ["L1F-W4-006"],
  "In the row for 7:9-7:12 the sentence that grounds the confidence says each edge has a formula or an amen on one side and a new participant or speaker with a pilcrow on the other. That is true of 7:12/7:13 and false of 7:8/7:9, where the two formulae, the new participant and the RP pilcrow all stand on 7:9 and 7:8 has only the end of the list (device inventory and pmarks_Rev.json). The replacement states each edge as the files show it. The confidence value is not changed; whether 'high' may stand beside the 'medium' of 7:1-7:8 stays with the end review."),
C(2, "W4-010", "strongest_rejected_alternative",
  "whether a septet contains what stands between its members",
  "whether a septet contains what stands between its sixth and seventh members",
  ["L1-W4-001"],
  "The row for 8:1 cites section 1 of the strategy under EXTRACTED. Line 11 of book_strategy_Rev.md reads 'between its sixth and seventh members'; the shortened wording makes the sentence reach 8:2, which stands after the seventh seal. The file's own words are restored. The rejection sentence that follows is left as it is for the end review."),
C(3, "W4-011", "boundary_rationale",
  "the angel casts the censer down, ",
  "the angel throws to the earth, ",
  ["L2-W4-010"],
  "In 8:5 the verb of throwing (rp:Rev.8.5:15) has no written object in either witness; the only accusatives after it are the two words of 'to the earth', and the censer is the object of the first verb of the verse. The row names the censer as the thing thrown in a sentence tiered EXTRACTED. The replacement glosses only the words the row quotes. No boundary rests on it."),
C(4, "W4-011", "strongest_rejected_alternative",
  "what a septet contains between its members",
  "what a septet contains between its sixth and seventh members",
  ["L1-W4-002"],
  "The row for 8:2-8:5 cites section 1 of the strategy under EXTRACTED; line 11 of book_strategy_Rev.md reads 'between its sixth and seventh members'. The file's words are restored so that the citation does not reach past the seventh seal of 8:1."),
C(5, "W4-011", "strongest_rejected_alternative",
  "keeps a series row from saying what the series contains (EXTRACTED)",
  "keeps a series row from saying what the series contains between members (EXTRACTED)",
  ["L1-W4-002"],
  "The same sentence cites section 8 rule 12, whose words in book_strategy_Rev.md (line 287) are that such a row 'does not say what the series contains between members'. The two dropped words are restored; without them the rule is made to cover 8:2, which stands after the seventh seal and not between members."),
]
# apply on a private copy and compare with my step-one corrected copy where the whole field should now agree
new = {k: dict(v) for k, v in acc.items()}
for c in corr:
    new[c["row_id"]][c["field"]] = new[c["row_id"]][c["field"]].replace(c["old"], c["new"])
chk = {
 "W4-008 boundary_rationale equals my step-one text": new["W4-008"]["boundary_rationale"] == mine["W4-008"]["boundary_rationale"],
 "W4-011 boundary_rationale equals my step-one text": new["W4-011"]["boundary_rationale"] == mine["W4-011"]["boundary_rationale"],
}
gre = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff]+")
chk["Greek runs per row unchanged"] = all(sorted(gre.findall(json.dumps(new[k], ensure_ascii=False))) == sorted(gre.findall(json.dumps(acc[k], ensure_ascii=False))) for k in acc)
body = "".join(json.dumps(new[k], ensure_ascii=False) + "\n" for k in acc).encode("utf-8")
open(OUT + r"\work\W4_accepted_plus5.jsonl", "wb").write(body)
chk["private copy sha256"] = hashlib.sha256(body).hexdigest()

items = [{"t": "same", **s} for s in same] + [{"t": "difference", **d} for d in diffs] + [{"t": "correction", **c} for c in corr]
open(OUT + r"\work\step2_items.jsonl", "wb").write("".join(json.dumps(i, ensure_ascii=False) + "\n" for i in items).encode("utf-8"))

doc = {
 "attempt_id": "rev_review_pbr_w4b_a1", "step": 2,
 "step_one_files": [{"path": s1, "sha256": s1sha}],
 "same": same, "differences": diffs, "boundary_changes": [], "corrections_on_accepted": corr,
 "verdict_on_the_first_ruling": "stands_with_changes",
 "summary": "The two rulings agree on every boundary of 7:1-8:5: none moves, and the first ruling's accepted rows have the writer's spans. They agree on 20 of the 27 findings in disposition and in the exact correction, on the parse disagreement at 7:11 and on both target answers. They differ on five dispositions and on the wording of one correction. On three of the five the accepted rows still need a change: the sentence grounding 'high' for 7:9-7:12 misdescribes the edge 7:8/7:9, the row for 8:2-8:5 names an object for the throwing in 8:5 that neither witness writes, and the rows for 8:1 and 8:2-8:5 cite two strategy rules without the words that limit them (five small corrections in all). On the other points the first ruling stands: I was wrong in step one to replace the writer's reasons for setting aside the rivals at 8:1/8:2, which belong to the end review, my longer text for the far side of 7:17/8:1 is not needed, and the phrase 'following the RP layout' is rightly dismissed. My own step-one boundary ruling on 8:5/8:6 repeated the supplied object I corrected in the row, and that wording of mine was wrong. No correction contains Greek and no boundary change is proposed.",
 "unresolved_uncertainty": [
  {"what": "The five corrections were applied by script to a private copy of the accepted rows (work\\W4_accepted_plus5.jsonl); each old text occurs exactly once in its field, and the Greek runs of every row are unchanged. I did not run the pinned validators or the applier on that copy in this step. The same five replacement texts were inside the corrected copy that passed every validator in step one.",
   "why_it_matters": "The orchestrator applies and byte-verifies; a validator run on the accepted rows with these five changes is still owed before they are taken."},
  {"what": "The Greek-run and quotation counts that the rows state about themselves were not re-run; none of the five corrections adds or removes a Greek run or a WEB quotation.",
   "why_it_matters": "A row's own count would go stale only if a quotation changed, and none does."},
  {"what": "I compared the first ruling from the two reading packets, which hold its entries on 7:1-8:5; its entries on 6:1-6:17 and any part-wide statement outside those packets were not read. From the ruling file I read by script only its top-level key names and its count of corrections (22).",
   "why_it_matters": "A part-wide decision of the first ruling that bears on my rows from outside the packets (for example the 'near side' wording one reviewer raised for all eleven rows) is not weighed here."},
  {"what": "Whether 'high' for 7:9-7:12 may stand beside 'medium' for 7:1-7:8 remains a judgement; both rulings leave the value and the first ruling's question to the end review stands.",
   "why_it_matters": "A rule for rows whose onset signals all stand on their own first verse could lower it; no boundary would move."},
  {"what": "The division I draw for the two L1 findings (restore the cited words now, leave the rejection sentences to the end review) rests on my judgement of what a boss ruling may rewrite. After the citation fixes the rows for 8:1 and 8:2-8:5 still call the rivals 'a containment claim' beside rules that visibly do not reach 8:2.",
   "why_it_matters": "If the coordinator holds that such a sentence is a fact error and not a weak inference, my step-one corrections 14 and 20 are the candidate texts; they are in the step-one file."},
  {"what": "The neighbour test for the censer wording used only the packet with the accepted rows for 8:6 and 8:7 (no occurrence of 'censer'). I did not open any other accepted part.",
   "why_it_matters": "If another accepted row quotes the phrase 'casts the censer down' from the row for 8:2-8:5, it would need the same change."},
 ],
 "e19_selfreport": "I ran no listing and no glob, no existence check and no recursive search. Every Read, grep, sed, hash and script call named one exact file path given in the brief or in the step-two message, or a file of my own under OUT; no call named a directory or used a wildcard. I opened no transcript, .output file, tool-result file or compaction summary. Every file I wrote is under OUT. The six step-two packets were each opened whole with the file-reading tool after their digests matched.",
 "limit": "one BOSS comparison; candidate-only, non-authorizing research",
}
doc["checks"] = chk
txt = json.dumps(doc, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in txt and not gre.search(txt)
p = OUT + r"\comparison_PBRW4B.json"
open(p, "wb").write(txt.encode("utf-8"))
b = open(p, "rb").read()
json.loads(b.decode("utf-8"))
print("sha256", hashlib.sha256(b).hexdigest(), "bytes", len(b), "CR", b.count(b"\r"))
print("same", len(same), "differences", len(diffs), "corrections", len(corr), "boundary_changes 0")
print(chk)
