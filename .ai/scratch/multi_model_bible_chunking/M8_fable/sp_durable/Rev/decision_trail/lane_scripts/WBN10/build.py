"""Build notes_WBN10.json from the saved step files plus the final resolutions below. LF only."""
import json, hashlib, os, re, sys, unicodedata
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN10"
W = OUT + r"\work"
ROWS = ["W10-%03d" % i for i in range(1, 11)]
def step(row, n):
    return json.load(open(os.path.join(W, "step_%s_%d.json" % (row.replace("-", "_"), n)), encoding="utf-8"))[0]
C = "corrected by the first ruling"
E = "sent to the end review by the first ruling"
# (row, index) -> updates; "why" replaces, "add" appends to the step-1 reason.
R = {
 ("W10-001", 0): {"handled_by": None, "add": "No finding was filed on the row and none is needed."},
 ("W10-002", 0): {"handled_by": "L1-W10-001, L1F-W10-001, L1F-W10-002, L2-W10-001, L2-W10-002, L2O-W10-001 (corrections 1 and 2 of the first ruling)", "add": "The first judge corrected both the signal and the rationale."},
 ("W10-002", 1): {"handled_by": None, "add": "No finding was filed on it."},
 ("W10-002", 2): {"true_on_the_bytes": "yes", "still_true_of_the_accepted_text": "yes", "handled_by": "L1F-W10-004 (%s)" % E, "outcome": "nothing_changes",
   "why": "The accepted row for 21:15-21:21 names only a split at 21:17/21:18 as its rival and the row for 21:22-21:27 only the merge forward to 22:5; one row 21:15-21:27 is named in neither. The first judge saw this as finding L1F-W10-004, let the seam 21:21/21:22 stand at medium_low and sent the question to the end review, because weighing the rival is new argued prose and adopting it would merge rows. The unseen notes add nothing against that: L2 step 4 on 21:22-21:27 measured no first-person verb in RP 21:15-21:21, which supports the seam, and L2O calls the seam weak, which the rows' confidence already says."},
 ("W10-002", 3): {"true_on_the_bytes": "yes", "still_true_of_the_accepted_text": "yes", "handled_by": "L2-W10-003 (%s)" % E, "outcome": "nothing_changes",
   "why": "In the accepted rationale for 21:15-21:21 the sentence that says the guide is given a new object 'with a purpose clause' at 21:15 still ends on EXTRACTED. L2O's note that the purpose-clause label is tagged INFERRED is not true of that sentence; it is true of the sentence on the verb of seeing at 21:22. The layer gives rp:Rev.21.15:9 as CONJ and rp:Rev.21.15:10 as V-AAS-3S at tier REPORTED (work/tok.py), which fits the label, so the label is right and only its tier word is in question. The first judge saw this through finding L2-W10-003 and sent it to the end review as a class-level question on the annotation form; the unseen notes add no new fact."},
 ("W10-002", 4): {"handled_by": None, "outcome": "for_end_review", "add": "The first-ruling packet for 21:15-21:21 shows no entry for this token, so it is listed here; if the first ruling already listed it, this is a harmless duplicate."},
 ("W10-003", 0): {"handled_by": "L1-W10-002, L1F-W10-003, L2-W10-005, L2O-W10-003 (correction 3 of the first ruling)"},
 ("W10-003", 1): {"handled_by": "L1-W10-002, L2-W10-005 (correction 3 of the first ruling)"},
 ("W10-003", 2): {"handled_by": "L1-W10-003, L2-W10-004 (corrections 4 and 5 of the first ruling)"},
 ("W10-003", 3): {"handled_by": "L1F-W10-004 (%s)" % E, "outcome": "nothing_changes",
   "why": "True: the accepted rows on both sides of 21:21/21:22 name other rivals (a split at 21:17/21:18; a merge forward 21:22-22:5) and neither names one row 21:15-21:27. The first judge ruled on it as finding L1F-W10-004: the seam stands at medium_low on the first-person verb of seeing at the head of 21:22 and the turn of subject, with no onset family and no RP pilcrow there, and the question whether that is enough for a row seam inside the parent goes to the end review. The unseen notes give no new fact against the seam (L2 measured that no first-person verb stands in RP 21:15-21:21, so the verb at 21:22 is the narrator's return)."},
 ("W10-003", 4): {"handled_by": None},
 ("W10-004", 0): {"handled_by": "L1-W10-004, L2-W10-007 (correction 7 of the first ruling)"},
 ("W10-004", 1): {"handled_by": "L1-W10-005, L2-W10-006, L2O-W10-002 (correction 6 of the first ruling)"},
 ("W10-004", 2): {"handled_by": "L2-W10-008 (%s)" % E, "outcome": "nothing_changes",
   "why": "In the accepted rival field for 22:1-22:5 the sentence that quotes 22:8 'with the showing participle' still ends on EXTRACTED. The first judge re-measured both editions' parses of that word (rp:Rev.22.8:20 V-PAP-GSM, its twin a participle too, both REPORTED), found the label right and only its tier word stronger than a label may carry, and sent it to the end review as one class with the like sentences of the part. The unseen notes add no new fact, so nothing changes here."},
 ("W10-005", 0): {"handled_by": "L1-W10-006 (correction 8 of the first ruling)"},
 ("W10-005", 1): {"handled_by": "L1-W10-008 (%s; L1's step note calls it L1-W10-007)" % E, "outcome": "nothing_changes",
   "why": "True: the accepted rival sentence for 22:6-22:7 rejects one row 22:6-22:9 only because 22:8 carries a self-naming that the strategy plan's list names as an onset verse, while the plan's own rule says the device alone never decides. The other grounds for the seam 22:7/22:8 stand in the rationale (the self-naming quoted from RP at the head of 22:8, an RP pilcrow at 22:8, measured here). The first judge saw this as finding L1-W10-008, let the seam stand and sent the thin sentence to the end review, since adding the grounds is authored wording that changes no fact. Nothing new in the unseen notes."},
 ("W10-005", 2): {"true_on_the_bytes": "yes", "handled_by": "L2O-W10-004 (correction 11 of the first ruling)",
   "why": "Measured by work/cnt.py: the three opening words of rp:Rev.22.6 stand byte-exact at the head of RP 22:9 too, while SBLGNT opens 22:6 with a signed different second word and has the RP wording at 22:9 once case is folded. So the identity the speaker signal leans on is RP's only. The accepted sentence now says the formula at 22:9 is 'identical only in RP, since SBLGNT prints a different second word at 22:6'. The speaker stays contested and no seam rests on the difference: a speech formula opens 22:6 in either witness."},
 ("W10-005", 3): {"true_on_the_bytes": "yes", "still_true_of_the_accepted_text": "no", "handled_by": "L2O-W10-006 (correction 10 of the first ruling)", "outcome": "nothing_changes",
   "why": "The row for 22:6-22:7 first reported from strategy §5 that the rival makes 22:6 the close of the city account. Read here in book_strategy_Rev.md line 193: the recorded rivals at 22:5/22:6 are that the epilogue opens at 22:6 and runs on, or that the city vision runs to 22:9 as 17:1-19:10 runs to its refusal. The accepted sentence now reports the second rival in the file's own words, so the REPORTED sentence no longer gives the file words it does not hold."},
 ("W10-005", 4): {"handled_by": "L2-W10-009 (%s)" % E, "outcome": "nothing_changes",
   "why": "The accepted rival field for 22:6-22:7 still says 22:8 'carries a first-person self-naming' in a sentence ending on EXTRACTED. The first judge re-measured rp:Rev.22.8:0 as P-1NS-K at REPORTED, found the label right and only its tier word at issue, and sent it to the end review with the same class of sentences across the part. The unseen notes add nothing."},
 ("W10-006", 0): {"handled_by": "L1-W10-007 (correction 9 of the first ruling)"},
 ("W10-006", 1): {"true_on_the_bytes": "no", "still_true_of_the_accepted_text": "no", "handled_by": "L1-W10-010 (dismissed by the first ruling)", "outcome": "nothing_changes",
   "why": "Read here in book_strategy_Rev.md: line 258 expects low for 22:6-22:7 and 22:18-22:19 and medium_low elsewhere in the two last parents, which covers 22:8-22:9 and is what the row carries; line 270 expects low for a row that takes 22:6-22:9 with a neighbour's argument, that is, gives the transition parent to a neighbour. The row for 22:8-22:9 stays inside the transition parent, records the 13-word run with 19:10 as a measurement and names the no-seam rival at 22:9/22:10. L1's reading of line 270 does not hold, L1F's unseen note reads the section as the first judge did, and the dismissal stands."},
 ("W10-006", 2): {"handled_by": "L1-W10-009 (%s)" % E, "outcome": "nothing_changes",
   "why": "True: the accepted rival sentence for 22:8-22:9 rejects one row 22:6-22:9 on the list membership of 22:8 alone. The rationale of the same row holds the other grounds (an RP pilcrow at 22:8 and the first-person narrative verbs of 22:8). The first judge saw this as finding L1-W10-009, let the seam 22:7/22:8 stand and sent the sentence to the end review as authored wording that changes no fact."},
 ("W10-006", 3): {"handled_by": "L2-W10-010, L2O-W10-009 (%s)" % E, "outcome": "nothing_changes",
   "why": "True and still true: four sentences of the row for 22:8-22:9 carry person or mood labels (first-person self-naming and narration at 22:8, the other form of the verb of falling, the imperative of 22:9) under EXTRACTED. The layer parses agree with every label at REPORTED (L2 step 8: 7 HOLDS). The first judge saw both findings and sent the tier word to the end review as the part-wide class question; nothing new in the unseen notes."},
 ("W10-006", 4): {"handled_by": "L2O-W10-005 (correction 12 of the first ruling)"},
 ("W10-007", 0): {"handled_by": "L1-W10-011 (%s)" % E, "outcome": "nothing_changes", "add": "The first judge saw the point and sent it to the end review; choosing one of the two records would be a ruling on a divided reading, which this lane may not make either."},
 ("W10-007", 1): {"still_true_of_the_accepted_text": "yes", "handled_by": "L1-W10-012, L1F-W10-005 (%s)" % E, "outcome": "nothing_changes",
   "why": "True and still true: the accepted device_notes for 22:10-22:15 name Jesus 'at 22:12', then say of the title at 22:13 that a reader may hear God and that this rival 'is recorded, not decided', and give 22:13 no speaker of its own from the closed list. No speech formula stands between 22:12 and 22:13 in RP, and strategy §7 (line 258) does not list 22:13 among the contested verses. The first judge saw both findings and tied the point to the end review's ruling on who speaks the coming saying; writing 'contested' here would be a new speaker record on a divided reading."},
 ("W10-007", 2): {"handled_by": "L1F-W10-006 (correction 13 of the first ruling)"},
 ("W10-007", 3): {"handled_by": "L2-W10-011 (dismissed by the first ruling)", "add": "The first judge dismissed the finding on the same rule."},
 ("W10-007", 4): {"handled_by": "L2-W10-012, L2O-W10-010 (%s)" % E, "outcome": "nothing_changes", "add": "The first judge re-measured that the word after the article at 22:14 is a participle with no person and that the verse's finite verbs are third person, so 'third-person' is a reading of the clause; it sent both sentences to the end review as the class tier-form question."},
 ("W10-007", 5): {"handled_by": None, "outcome": "for_end_review",
   "why": "True and still true: the accepted row for 22:10-22:15 says only that the seam 22:9/22:10 is graded C in the strategy; the rival of no seam there is named in the row for 22:8-22:9 alone, and L2's statement that the row 'says so' does not hold for this row. Measured by work/cnt.py: the three-word speech formula stands byte-exact at the head of RP 22:9 and 22:10 and SBLGNT has it at both verses, with no named subject in either, which is why L2 reads the Greek as neutral to against a seam. No rule is broken (medium_low is not above medium, so convention C12 is met) and no byte is wrong, so there is no correction; naming and weighing the rival here would be new argued prose. No finding was filed, so the first judge did not see it; it goes to the end review with the question of which way the transition parent 22:6-22:9 faces. A ruling on that parent seam would settle it."},
 ("W10-008", 0): {"handled_by": "L1-W10-013, L2O-W10-007 (correction 14 of the first ruling)"},
 ("W10-008", 1): {"handled_by": "L2-W10-013, L2O-W10-011 (%s)" % E, "outcome": "nothing_changes", "add": "The first judge saw both findings and sent the tier word to the end review as the part-wide class question."},
 ("W10-009", 0): {"still_true_of_the_accepted_text": "no", "handled_by": "L1-W10-014, L1F-W10-007 (correction 15 of the first ruling)", "outcome": "nothing_changes",
   "why": "The rival field for 22:18-22:20 first said the participle of 22:20 names the one who testifies in 22:18, which would fix a speaker the row's own record leaves contested (Jesus or John). The accepted sentence now says only that the participle 'takes up the verb of 22:18'. Measured: rp:Rev.22.18:0 is V-PAI-1S and rp:Rev.22.20:2 is V-PAP-NSM, both REPORTED (work/tok.py); the bytes bear a shared verb, not an identity of persons. Corrected before; nothing further."},
 ("W10-009", 1): {"handled_by": "L1-W10-015, L1F-W10-008, L2-W10-014 (%s)" % E, "outcome": "nothing_changes", "add": "The first judge saw all three findings: a sentence of conclusion is wording that changes no fact and the same silence stands at 13 disclosed marks of the part, so it is one sweep for the end review; and the under-stated rival at 22:19/22:20 went to the end review with both signals named (the pilcrow and the speech formula with a named subject), the span standing at low. The unseen notes add no further fact."},
 ("W10-009", 2): {"handled_by": "L2-W10-015, L2O-W10-012 (%s)" % E, "outcome": "nothing_changes", "add": "Sent to the end review by the first judge as the class tier-form question."},
 ("W10-009", 3): {"handled_by": None, "outcome": "for_end_review", "add": "The first-ruling packet for 22:18-22:20 shows no entry for these tokens, so they are listed here; a duplicate is harmless."},
 ("W10-009", 4): {"true_on_the_bytes": "yes", "handled_by": "L2-W10-015 (%s; its reason names the ASSUMED case element)" % E, "outcome": "nothing_changes",
   "why": "Measured by work/tok.py: rp:Rev.22.20:7 carries the code HEB with no decode (tier UNRESOLVED); rp:Rev.22.20:10 and :11 are N-VSM at REPORTED; their twins sbl:Rev.22.20:9 and :10 carry the code N- ----VSM- and the decode gives no case value, the case element the layer marks ASSUMED. The row's signal for 22:20 says the saying is 'answered by a vocative that names Jesus' under EXTRACTED. The label agrees with the RP parse; on the SBLGNT side it rests on an ASSUMED element. The first judge's reason on finding L2-W10-015 already records this and sent the sentence to the end review with the class; no speaker or seam turns on the case label, since the name itself is printed in both witnesses."},
 ("W10-010", 0): {"handled_by": "L1F-W10-010, L2O-W10-008 (%s)" % E, "outcome": "nothing_changes", "add": "The first judge saw both findings and sent the point to the end review as a question that reaches every frame verse of the book: whether a frame verse with no speech form needs a speaker signal inside the verse. Rule 7's alternative needs a second candidate, which the bytes of 22:21 do not supply. No seam rests on the speaker."},
 ("W10-010", 1): {"handled_by": "L1F-W10-009 (dismissed by the first ruling)", "outcome": "nothing_changes", "add": "The first judge dismissed it: line 258 states an expectation and not a cap, convention C12 binds only rows on a C-graded parent seam, which 22:20/22:21 is not, and the onset has a closing_candidate formula at the head of the verse with an RP pilcrow (both measured here). L1F's own note grants that the expectation is not a rule. The dismissal stands; if the end review reads the expectation as binding the value becomes medium_low and nothing else moves."},
 ("W10-010", 2): {"handled_by": "L2-W10-016, L2O-W10-013 (%s)" % E, "outcome": "nothing_changes", "add": "The first judge saw both findings and sent the sentence to the end review with the class; a layer that is silent is no evidence against the reading."},
 ("W10-010", 3): {"handled_by": None},
}
pins = json.load(open(os.path.join(W, "pin_hashes.json"), encoding="utf-8"))
passages, settled = [], []
for row in ROWS:
    s1, s2 = step(row, 1), step(row, 2)
    probs = []
    for i, p in enumerate(s1["problems"]):
        p = dict(p)
        u = dict(R[(row, i)])
        add = u.pop("add", None)
        p.update(u)
        if add:
            p["why"] = p["why"].rstrip() + " " + add
        if p["handled_by"] == "PENDING_STEP_2":
            raise SystemExit("unresolved handled_by %s %d" % (row, i))
        probs.append({k: p[k] for k in ("note", "what", "true_on_the_bytes", "still_true_of_the_accepted_text", "handled_by", "outcome", "why")})
    passages.append({"packet_row": row, "verses": s1["verses"], "problems": probs,
                     "boundaries_in_doubt_before_the_ruling": s1["boundaries_in_doubt_before_the_ruling"],
                     "conclusion": s2["conclusion"]})
    settled.extend(s2["settled_points"])
fer = [
 {"row_id": "W10-002", "verses": "21:15-21:21", "what": "Parse disagreement between the two editions on one identical form: rp:Rev.21.15:8 is parsed A-ASM (masculine) and its twin sbl:Rev.21.15:8 is parsed A- ----ASN- (neuter), both tier REPORTED in the word-study extract (the adjective 'golden' after the two nouns for the measuring reed).", "why": "The layer rule requires each such token on the end-review list, with both parsings cited and neither chosen. Measured by work/tok.py. No claim of the row for 21:15-21:21 rests on the gender, and RP and SBLGNT print the same word here. The first-ruling packet shows no entry for it.", "from": ["L2, step 8", "L2O, step 8"]},
 {"row_id": "W10-009", "verses": "22:18-22:20", "what": "Parse disagreements between the two editions on two identical forms in 22:19: rp:Rev.22.19:29 T-GPN against sbl:Rev.22.19:29 RA ----GPM-, and rp:Rev.22.19:30 V-RPP-GPN against sbl:Rev.22.19:30 V- -XPPGPM- (neuter against masculine; the article and participle of 'the things written in this book'), all tier REPORTED.", "why": "The layer rule requires each such token on the end-review list, with both parsings cited and neither chosen. Measured by work/tok.py. The row for 22:18-22:20 quotes neither token and no claim rests on them. 22:19 is a verse where the witnesses differ elsewhere (pmarks_Rev.json), but these two forms are printed alike. The first-ruling packet shows no entry for them.", "from": ["L2, step 8", "L2O, step 8"]},
 {"row_id": "W10-007", "verses": "22:10-22:15", "what": "The row on the far side of the C-graded parent seam 22:9/22:10 does not name the rival of no seam there; only the row for 22:8-22:9 does. L2 reads the Greek at 22:10 as neutral to against a seam: a second speech formula with the same unexpressed subject as 22:9.", "why": "Measured by work/cnt.py: the three-word speech formula stands byte-exact at the head of RP 22:9 and 22:10, and SBLGNT has it at both verses; an RP pilcrow stands at 22:10 (work/facts.py). No rule is broken and no byte is wrong, so it is no correction, and a row cannot cross a parent seam. It belongs with the end review's open question of which way the transition parent 22:6-22:9 faces; a sentence naming the rival in this row, or a ruling on the parent seam, would settle it. No finding was filed on it, so the first judge did not see it.", "from": ["L1, step 5", "L2, step 4", "L2O, step 4 (on 22:8-22:9)"]},
]
n_prob = sum(len(p["problems"]) for p in passages)
n_unh = sum(1 for p in passages for q in p["problems"] if q["handled_by"] is None)
doc = {
 "attempt_id": "rev_review_wbn10_a1", "execution_id": "rev_review_wbn10_a1#e1", "book": "Rev", "lane": "WBN10", "parts": ["W10"],
 "rows_files": [{"path": "Rev/review/accepted/W10_rows.jsonl", "sha256": pins["SP\\Rev\\review\\accepted\\W10_rows.jsonl"]["got"]}],
 "passages": passages, "settled_points": settled, "corrections_on_accepted": [], "boundary_changes": [], "for_end_review": fer,
 "accepted_rows_sha256_after": {},
 "summary": "All ten passages of part 10 (21:9-22:21) were read in both packets, the unseen notes first. The notes report %d problems or doubts; %d of them had been filed as findings and were corrected, dismissed or sent to the end review by the first judge, and the accepted text carries every correction the notes call for. Of the %d that were never filed, four need nothing (the row already says it, or no rule is touched) and three go to the end review: the parse disagreements at 21:15 and 22:19, which the layer rule sends there, and the unnamed no-seam rival in the row for 22:10-22:15 at the C-graded seam 22:9/22:10. None of the nine points settled between the two Greek reviewers changes: in each case the silent reviewer's unseen notes are silent or agree on the bytes. No correction and no boundary change is made, so the accepted rows file is unchanged and no validator was run. The seams the notes call weak (21:21/21:22, 22:5/22:6, 22:9/22:10, 22:19/22:20) are already disclosed as weak by the rows or are already with the end review." % (n_prob, n_prob - n_unh, n_unh),
 "unresolved_uncertainty": [
  {"what": "I could not see the first ruling's own end-review list, only its per-row dispositions in the packets.", "why_it_matters": "The three parse-disagreement tokens (21:15 token 8; 22:19 tokens 29 and 30) may already be on that list; if so my two entries are duplicates."},
  {"what": "The first judge's seam decisions (named seam_decision_21:21_21:22, 22:7_22:8, 22:11_22:12 and 22:19_22:20 in its reasons) are not in the packets and I did not read them.", "why_it_matters": "I judged those four seams from the rows, the notes and the first judge's finding reasons only."},
  {"what": "I did not re-measure the skeleton-run counts the rows cite (12 words 21:9 with 17:1; 13 words 22:9 with 19:10; 9 words 22:6 with 1:1; 3 words 22:5 with 21:25) or the count of the testimony stem at 22:16, 22:18 and 22:20.", "why_it_matters": "Three or four reviewers reproduced each and no decision of mine rests on them; they stay REPORTED to me."},
  {"what": "Of the strategy I read §8, §10 and §11 as copied in the brief, lines 256-270 of §7 and the lines a search returned for the P37 seam (among them line 193). I did not read §5 or §6 whole, strategy_plan_Rev.json, TOOLKIT.md, or the T1B, T3B and FXB rulings, and I ran none of the pinned tools.", "why_it_matters": "Claims that a verse is in the plan's onset list, or that §6 names 22:21 a one-verse candidate, rest on the reviewers' notes and the first judge's reasons. With no correction made, no validator run was required."},
  {"what": "The word-study extract was read only through scripts, for the tokens named in my reasons and for a sweep of twin pairs whose decoded case, gender or number differ.", "why_it_matters": "The sweep found three disagreeing pairs in the part, the same three the reviewers report; a pair whose decode lacks a value on one side (for example the SBLGNT case-V tokens at 22:20) is not caught by it."},
  {"what": "L1's step notes on 22:6-22:7 and 22:8-22:9 cite the finding ids L1-W10-007 and L1-W10-008 the other way round from the landed file.", "why_it_matters": "I matched notes to findings by content and by the landed file's row and field (work/lens_ids.py), not by the id in the note."},
  {"what": "The count of 4 RP verses for the last two words of the coming saying at 22:7 holds with case folded; byte-exact it is 3 (22:7, 22:12, 22:20), because 3:11 prints a capital.", "why_it_matters": "No reviewer raised it and nothing rests on the capital; I record it so that a later byte test is not surprised."}],
 "greek_collation": None,
 "e19_selfreport": "I ran no listing, no glob and no existence check. Every file was opened by its exact path from the brief; no tool call carried a glob parameter or a directory path. Two early script outputs were diverted by the harness to a tool-results file that I did not open; I re-ran those scripts with smaller output instead. I opened no transcript or .output file. I wrote only under my OUT directory (the deliverable and files under work), ran no git, wrote no receipt and touched no registry.",
 "limit": "one BOSS reading of notes; candidate-only, non-authorizing research"}
txt0 = json.dumps(doc, ensure_ascii=False)
greek = re.findall(r"[\u0370-\u03ff\u1f00-\u1fff]+", txt0)
doc["greek_collation"] = {"greek_script_runs_in_this_deliverable": len(greek), "checked_by": "work/build.py, a regex over the Greek and Greek Extended blocks of the finished JSON", "result": "no Greek string is written in this deliverable; every place is named by verse and token position, so nothing needed collating" if not greek else "RUNS PRESENT: %r" % greek[:5]}
txt = json.dumps(doc, ensure_ascii=False, indent=1) + "\n"
assert "PENDING" not in txt, "PENDING left"
assert "\r" not in txt
for p in passages:
    for q in p["problems"]:
        assert q["outcome"] in ("nothing_changes", "correction", "for_end_review", "boundary"), q
        assert q["true_on_the_bytes"] in ("yes", "no", "partly") and q["still_true_of_the_accepted_text"] in ("yes", "no", "partly"), (p["packet_row"], q["note"])
for s in settled:
    assert s["after_reading_the_notes"] in ("stands", "changes")
path = OUT + r"\notes_WBN10.json"
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(txt)
b = open(path, "rb").read()
json.loads(b.decode("utf-8"))
print("sha256", hashlib.sha256(b).hexdigest(), "bytes", len(b), "CR", b.count(b"\r"))
print("passages", len(passages), "problems", n_prob, "not_handled_before", n_unh, "settled", len(settled), "settled_changes", sum(1 for s in settled if s["after_reading_the_notes"] == "changes"), "corrections 0 boundary_changes 0 end_review", len(fer), "greek_runs", len(greek))
print("outcomes", {o: sum(1 for p in passages for q in p["problems"] if q["outcome"] == o) for o in ("nothing_changes", "for_end_review", "correction", "boundary")})
