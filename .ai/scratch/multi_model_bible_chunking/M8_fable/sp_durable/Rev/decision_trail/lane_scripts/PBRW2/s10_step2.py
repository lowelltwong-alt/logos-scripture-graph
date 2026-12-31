import hashlib, json, re
OUTD = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW2"
W = OUTD + r"\work"
V = {"W2-003": "2:12-2:17", "W2-006": "3:1-3:6", "W2-007": "3:7-3:13"}
same = []
for fid, v, note in [
    ("L1-W2-006", "2:12-2:17", "length sentence: end review in both"),
    ("L1-W2-015", "3:1-3:6", "length sentence: end review in both"),
    ("L1-W2-017", "3:7-3:13", "length sentence: end review in both"),
    ("L1-W2-007", "2:12-2:17", "coming-soon entry at 2:16 added to the signal list in both"),
    ("L1F-W2-005", "2:12-2:17", "same correction in both"),
    ("L2-W2-004", "2:12-2:17", "same correction in both"),
    ("L2O-W2-007", "2:12-2:17", "same correction in both"),
    ("L2O-W2-008", "2:12-2:17", "far-side wording at 2:11: end review in both"),
    ("L1-W2-016", "3:7-3:13", "tier of the 3:11 reading corrected to EXTRACTED with the file named in both"),
    ("L1F-W2-013", "3:7-3:13", "same correction in both"),
    ("L2-W2-006", "3:7-3:13", "same correction in both"),
    ("L2O-W2-014", "3:7-3:13", "same correction in both"),
    ("2:11/2:12", "2:12-2:17", "boundary kept: the accepted span is unchanged and my ruling is 'holds'"),
    ("2:17/2:18", "2:12-2:17", "boundary kept"),
    ("2:29/3:1", "3:1-3:6", "boundary kept"),
    ("3:6/3:7", "3:1-3:13", "boundary kept"),
    ("3:13/3:14", "3:7-3:13", "boundary kept"),
    ("end_review parse_disagreement rp:Rev.3.4:11 / sbl:Rev.3.4:11", "3:1-3:6", "carried by both, neither parsing chosen"),
    ("end_review parse_disagreement, six tokens at 3:8 and 3:9", "3:7-3:13", "carried by both, neither parsing chosen"),
    ("layer ruling on L2O-W2-008", "2:12-2:17", "disagreement between the Greek lenses sent to the end review in both"),
    ("layer ruling on the word-class pairs of 3:8 and 3:9", "3:7-3:13", "sent to the end review in both, with the same caution about undeclared harmonisation"),
    ("verdict", "2:12-2:17, 3:1-3:6, 3:7-3:13", "ACCEPT_WITH_CORRECTIONS in both; no order and no dismissal on these rows in either"),
]:
    same.append({"subject": fid, "verses": v, "note": note})
D = lambda **k: k
diffs = [
D(subject="correction to the tier sentence at 3:11 (first ruling's correction 16, my correction 2)", part="W2", verses="3:7-3:13", kind="correction",
  first_ruling="Replaced the whole sentence that gives the formula's wording at 3:11, Greek included, with the same sentence ending 'per Rev_rp.txt (EXTRACTED)'.",
  fresh_ruling="Replaced only the tail of that sentence, the citation and the tier word, leaving the quoted Greek untouched.",
  cause="wording only", which_stands="first",
  why="The two corrections produce the same bytes: s09_cmp.py finds no field in which the accepted row for Revelation 3:7-3:13 differs from the row my own corrections produce. The first ruling's form is already applied, so it stands; nothing further is needed.",
  would_change_it="Nothing; the results are byte-identical."),
D(subject="boundary rulings 2:11/2:12, 2:17/2:18, 2:29/3:1, 3:6/3:7, 3:13/3:14", part="W2", verses="2:12-3:13", kind="added",
  first_ruling="Wrote no separate ruling on any boundary of these rows; it answered the plan's question on the seven proclamations with the measured fact that every proclamation opens on a commission verse and closes on a hearing verse, and it changed no span.",
  fresh_ruling="Ruled each of the five boundaries separately, before opening the reviews, with the case for, the case against and what would change it; all five hold at high confidence.",
  cause="wording only", which_stands="merged",
  why="No decision differs: the accepted rows keep the spans 2:12-2:17, 3:1-3:6 and 3:7-3:13 (s09_cmp.py), and my rulings keep them too, on the same evidence the first ruling measured (a hearing formula on the verse before each seam and a commission on the verse after it, the same words in both Greek witnesses). The fresh ruling adds the written reasons and the strongest counter-case for each seam, including that the Byzantine edition prints no verse-start paragraph mark at 3:1 and that the strategy forbids concluding anything from that. The first ruling's decision stands and the fresh reasons are added to the record.",
  would_change_it="Nothing in the staged witnesses."),
D(subject="PBR-W2-003-01 and PBR-W2-007-01 (new points): the recorded mid-verse offset of the paragraph mark", part="W2", verses="2:12-2:17 and 3:7-3:13", kind="added",
  first_ruling="Its entries on these passages say nothing of the offsets; the rows' sentences were left as they are.",
  fresh_ruling="Left the rows as they are and sent to the end review the point two lenses raised without a finding: the recorded offsets at 2:12 (48) and 3:7 (52) fall one character inside the first word of the speech formula when used as an index into Rev_rp.txt, while at 3:1 (48) the offset falls exactly before it.",
  cause="judgement", which_stands="merged",
  why="Both rulings leave the rows unchanged, and rightly: the rows say 'recorded offset' and cite pmarks_Rev.json, which is what that file records, and the mark does stand before the speech formula in the edition. I measured the one-character shift at 2:12 and 3:7 on the verse lines of Rev_rp.txt (s03_row.py). The brief for the fresh ruling asks that a problem a step note reports without a finding be ruled, so the point is added to the end-review list; it asks for one note for the whole part or a clearer description in the mark file, not for a row change.",
  would_change_it="If the end review decides the rows should name the text the offset counts in, the sentences at all seven commission verses would be reworded together."),
D(subject="PBR-W2-006-01: the denial 'No verse-start pilcrow at 3:1'", part="W2", verses="3:1-3:6", kind="end_review",
  first_ruling="Recorded it under unresolved uncertainty: the form is outside the T3B denial list, the row says something true, the gap is in the binding's list and should go to the binding's next version. No ruling entry and no end-review entry.",
  fresh_ruling="Gave it a ruling entry of its own and an end-review entry, with the same substance: the row is true and is left standing, the bound list has no form that is both allowed and true for a verse with a mid-verse mark and no verse-start mark.",
  cause="wording only", which_stands="merged",
  why="Both rulings reach the same conclusion on the same measurements (no verse-start mark at 3:1 and a mid-verse mark recorded at offset 48 in pmarks_Rev.json; the T3B list of six denial forms). They differ only in where the point is filed. The row for 3:1-3:6 is unchanged in both. Filing it as an end-review item makes sure it is carried forward, so the fresh filing is added to the first ruling's note.",
  would_change_it="A new version of the binding that lists a form for this case."),
D(subject="layer rulings on these rows (coverage and grade differences between the two Greek lenses)", part="W2", verses="2:12-2:17, 3:1-3:6, 3:7-3:13", kind="added",
  first_ruling="Two layer rulings on these rows: the far-side wording at 2:11 (one Greek lens files it, the other does not) and the word-class pairs of 3:8 and 3:9; both to the end review.",
  fresh_ruling="The same two, with the same rulings, and five more that record where the two Greek lenses differ only in grade (the coming-soon omission at 2:16; the tier word at 3:11) or in how many claims each re-checked (2:14 and 2:16; 3:3 and 3:4; 3:11 and 3:12), each re-measured in the word-study extract and each upheld with no finding.",
  cause="wording only", which_stands="merged",
  why="The five extra entries change no verdict: in each the two lenses agree on HOLDS or on the same correction, and the extract rows I re-measured (the imperatives at 2:16 and 3:3, the second-person verb at 3:4, the verb and adverb at 3:11, the participle at 3:12) conflict with nothing the rows say. They are a fuller record of the same state, so they may be merged or dropped without effect.",
  would_change_it="Nothing; no claim of the rows depends on them."),
D(subject="end_review entry for the six tokens at 3:8 and 3:9: the sentence describing the kind of difference", part="W2", verses="3:7-3:13", kind="end_review",
  first_ruling="Describes the kind as twins that differ in part-of-speech label, 'verb against particle, or adverb against preposition'.",
  fresh_ruling="Describes all six tokens as verb on the Byzantine side against particle on the SBLGNT side.",
  cause="wording only", which_stands="merged",
  why="The tokens, the codes cited and the decision (carried to the end review, neither parsing chosen) are the same in both. Measured in the extract (s06_more.py xparse): all three pairs at 3:8 word 4 and 3:9 words 0 and 17 are V-2AMM-2S against X- --------; none is an adverb against a preposition. The first ruling's phrase reads as a general description shared with other rows' entries and misstates nothing about the codes it lists; the fresh wording is the exact one for these six tokens.",
  would_change_it="Nothing."),
D(subject="target_answers: the plan's question on the seven proclamations", part="W2", verses="2:12-2:17, 3:1-3:6, 3:7-3:13", kind="missed",
  first_ruling="Answered it: each of the seven proclamations opens on a commission verse and ends on a hearing verse, seven of seven, and no row ends on a victor verse that a hearing verse follows.",
  fresh_ruling="Left target_answers empty, as the make-up brief orders ('the plan's questions are not yours').",
  cause="wording only", which_stands="first",
  why="This is a difference of assignment, not of finding. For my three rows I measured the same facts the answer rests on: commission at 2:12, 3:1 and 3:7; hearing formula at 2:17, 3:6 and 3:13; the victor promise before the hearing formula at 3:5 and 3:12 and after it inside 2:17. Nothing in my reading contradicts the first ruling's answer as far as it concerns these rows; I did not measure the other four proclamations.",
  would_change_it="Nothing on these rows."),
D(subject="grounds given for the coming-soon correction at 2:16", part="W2", verses="2:12-2:17", kind="disposition",
  first_ruling="Corrects, on the measured fact that of the 60 inventory pairs inside the eight spans this is the one no signal list names.",
  fresh_ruling="Corrects, on the measured inventory pair at 2:16 and the three words of the verse, and records as an uncertainty that no rule I read requires the list to be complete.",
  cause="wording only", which_stands="merged",
  why="Same disposition and the same resulting list (the accepted row equals the row my correction produces). I did not count the 60 pairs; that figure is the first ruling's measurement and two lenses report the same. My added caution does not weaken the correction: the entry is true of Revelation 2:16 in both witnesses and matches the practice of the part's other rows.",
  would_change_it="A rule stating that the signal list is meant to be selective would make the entry optional rather than required; it would still be true."),
]
D2 = {"attempt_id": "rev_review_pbr_w2_a1", "step": 2,
 "step_one_files": [{"path": OUTD + r"\ruling_PBRW2.json", "sha256": hashlib.sha256(open(OUTD + r"\ruling_PBRW2.json", "rb").read()).hexdigest()}],
 "same": same, "differences": diffs, "boundary_changes": [], "corrections_on_accepted": [],
 "verdict_on_the_first_ruling": "stands_with_changes",
 "summary": "On Revelation 2:12-2:17, 3:1-3:6 and 3:7-3:13 the fresh ruling and the first ruling agree on every one of the twelve findings, on both corrections and on both parse-disagreement entries. The accepted rows for these three passages are byte-identical to the rows my own corrections produce, so the accepted rows need no further correction. No boundary changes: all five seams hold, each on a hearing formula before and a commission after in words common to both Greek witnesses. The differences are additions and filing: the fresh ruling writes out a ruling for each boundary, files the denial-form gap at 3:1 as an end-review item where the first ruling noted it as an uncertainty, and adds one end-review point the first ruling's entries do not carry, the one-character shift of the recorded mid-verse offsets at 2:12 and 3:7. The 'changes' in the verdict are these additions to the record and the end-review list only. I found nothing in my step-one ruling that the comparison shows to be wrong, and nothing in the first ruling's entries on these passages that its partial read made wrong.",
 "unresolved_uncertainty": [
  {"what": "I read the two comparison packets whole. The first ruling's own file I opened by script only, for counts: it holds further entries on other rows whose text mentions my rows in passing (the script counted 15 rulings, 7 corrections, 6 end-review items and 5 layer rulings that name one of my row ids anywhere in their text, against 12, 2, 4 and 2 shown in the packet); I did not read those extra entries.", "why_it_matters": "An entry on a neighbouring row could carry a remark about one of my passages that the packet does not show. The byte comparison of the accepted rows covers every field of my three rows, so no correction to them can be hidden there."},
  {"what": "The first ruling's figure of 60 inventory pairs with one unnamed was not re-measured by me, and I did not measure the opening and closing verses of the four proclamations outside my rows.", "why_it_matters": "It bears only on the grounds stated for a correction both rulings make and on a plan question that was not assigned to me."},
  {"what": "Whether the first ruling records the mid-verse offset point somewhere outside its entries on my passages (for example among its nine uncertainty notes, of which the packet shows the one that names my rows) I do not know.", "why_it_matters": "If it does, the point is 'same' rather than 'added'; the end-review item is harmless either way."}],
 "e19_selfreport": "I ran no listing and no glob, and no existence check or recursive search; every file was opened by the exact path given in the brief or in the step-two message. Nothing was written outside the lane's OUT directory.",
 "limit": "one BOSS comparison; candidate-only, non-authorizing research"}
txt = json.dumps(D2, ensure_ascii=False, indent=1) + "\n"
assert not re.search(r"[\u0370-\u03ff\u1f00-\u1fff]", txt)
with open(W + r"\step2_items.jsonl", "wb") as f:
    for e in [{"kind": "same", **s} for s in same] + [{"kind": "difference", **d} for d in diffs]:
        f.write((json.dumps(e, ensure_ascii=False) + "\n").encode("utf-8"))
b = txt.encode("utf-8"); assert b"\r" not in b
open(OUTD + r"\comparison_PBRW2.json", "wb").write(b)
print("sha256", hashlib.sha256(b).hexdigest(), "bytes", len(b), "same", len(same), "differences", len(diffs), "greek runs 0")
