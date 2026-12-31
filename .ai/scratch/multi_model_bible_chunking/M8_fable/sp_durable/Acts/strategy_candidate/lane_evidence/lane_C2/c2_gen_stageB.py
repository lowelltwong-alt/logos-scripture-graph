"""Lane C2 Stage B generator: writes strategy_check_c2.json (LF) and rewrites final_message.md with both digests."""
import json, hashlib
from c2_finds import FINDS, REPLACES
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_C2"
MD = r"SP\Acts\strategy_candidate\book_strategy_Acts.a1.md"
a_bytes = open(OUT + r"\c2_independent_reading.json", "rb").read()
A_SHA = hashlib.sha256(a_bytes).hexdigest()
assert A_SHA == "8b121395465e848dcd94f66659b56755854e2cbba03176a7ba7caab074f308eb"   # recorded before Stage B; file unchanged
meas = json.load(open(OUT + r"\c2_stageB_measure.json", encoding="utf-8"))
SPA = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Acts"
def verse(name, ref):
    for ln in open(SPA + "\\" + name, encoding="utf-8").read().split("\n"):
        if ln.startswith(ref + "\t"):
            return ln.split("\t", 1)[1]
SBL1940_TAIL = " ".join(verse("Acts_sbl.txt", "Acts.19.40").split()[-5:])
RP1941 = verse("Acts_rp.txt", "Acts.19.41")
assert all(v["md_count"] == 1 for v in meas["uniqueness"].values())

G = [  # parent seam, grade, rival (or ""), md names the rival (True/False/None), note
("1:14/1:15","ARGUABLE","1:11/1:12: 'Then they returned to Jerusalem from the mountain called Olivet' (time word + travel and place change) is the stronger onset in my reading",True,"md keeps 1:11/1:12 inside P01 for the rows"),
("1:26/2:1","SUPPORTED","",None,"lot outcome / Pentecost time notice"),
("2:47/3:1","SUPPORTED","",None,"growth clause / new time, place, cast; the phrase shift is disclosed"),
("4:22/4:23","SUPPORTED","",None,"release / return to their own company"),
("5:16/5:17","SUPPORTED","",None,"'they were all healed' / the high priest rises"),
("5:42/6:1","SUPPORTED","",None,"daily-teaching close / 'in those days' + complaint"),
("6:7/6:8","SUPPORTED","5:42/6:1 as the Stephen cycle's start",True,"growth notice / new protagonist"),
("8:3/8:4","ARGUABLE","7:60/8:1: 8:1 holds both Saul's consent (close) and the persecution (open)",True,"md lists 8:1 among contested closures and expects medium_low at 8:1-3"),
("8:25/8:26","SUPPORTED","",None,"resumptive return notice / angel's command and new road"),
("8:40/9:1","SUPPORTED","",None,"Philip reaches Caesarea / return to Saul"),
("9:31/9:32","SUPPORTED","",None,"churches notice / Peter travelling; the notice's scope (9:1-30 or 8:4-9:31) is not discussed"),
("9:43/10:1","SUPPORTED","",None,"stay notice / new man and place"),
("10:48/11:1","SUPPORTED","",None,"request to stay / report reaches Judea"),
("11:18/11:19","SUPPORTED","",None,"hearers' reaction / resumptive phrase of 8:4"),
("11:30/12:1","SUPPORTED","",None,"relief sent / 'about that time' + Herod"),
("12:24/12:25","ARGUABLE","12:25/13:1: 12:25 completes the errand of 11:29-30; 13:1 opens a new place and cast list",True,"Fable item 3"),
("13:12/13:13","SUPPORTED","",None,"proconsul believes / sailing from Paphos"),
("13:52/14:1","SUPPORTED","",None,"closing state of the disciples / 'In Iconium'; arrival at Iconium is already told at 13:51 (not mentioned by the md)"),
("14:28/15:1","SUPPORTED","",None,"stay notice / new cast and dispute"),
("15:35/15:36","SUPPORTED","",None,"stay notice / 'after some days' + proposal"),
("16:5/16:6","ARGUABLE","the notice falls inside one running journey (16:1-10); the stronger onsets are the vision and sailing at 16:9-16:11",False,"md records only the participle/finite-verb difference at 16:6"),
("16:15/16:16","SUPPORTED","",None,"Lydia's hospitality / on the way to prayer, a new character"),
("16:40/17:1","SUPPORTED","",None,"departure / travel to Thessalonica"),
("17:15/17:16","SUPPORTED","",None,"escort departs / Paul waiting at Athens"),
("17:34/18:1","SUPPORTED","",None,"converts named / departure to Corinth"),
("18:23/18:24","ARGUABLE","18:22/18:23 (journey shape) and 18:28/19:1 (return to Paul with a time link to Apollos)",None,"md names 18:22/18:23 (Fable item 9) but not 18:28/19:1"),
("19:7/19:8","ARGUABLE","18:28/19:1: time link to Apollos, return to Paul, arrival at Ephesus; the close at 19:7 is a head-count and 19:8 keeps place and protagonist",False,"the text links 18:24-28 and 19:1-7 (John's baptism at 18:25 and 19:3), which supports P27, but the md argues P27 only from the number notice and the synagogue onset"),
("19:20/19:21","SUPPORTED","19:22/19:23: the resolve looks back ('after these things had ended') and 19:23 returns to Ephesus 'about that time'",False,"growth notice / resolve; hinge not discussed"),
("19:41/20:1","SUPPORTED","",None,"dismissal / 'after the uproar had ceased'"),
("20:16/20:17","SUPPORTED","",None,"purpose notice / summons from Miletus"),
("20:38/21:1","SUPPORTED","",None,"escort to the ship / departure by sea"),
("21:16/21:17","ARGUABLE","21:14/21:15: 'After these days we ... went up to Jerusalem' tells the going-up before the arrival",False,"md cites 21:17's own onset only"),
("21:26/21:27","SUPPORTED","",None,"purification completed / the seven days + Jews from Asia"),
("22:29/22:30","SUPPORTED","",None,"the commander's fear / next day, council summoned"),
("23:11/23:12","ARGUABLE","23:10/23:11: the Lord's night appearance as a hinge or as the opener of what follows",False,"md cites 23:11 as a close via NARRATIVE_TRANSITION; no rule says whether an appearance may close a unit"),
("23:35/24:1","SUPPORTED","",None,"custody order / 'after five days'"),
("25:12/25:13","SUPPORTED","",None,"ruling on the appeal / Agrippa and Bernice"),
("26:32/27:1","SUPPORTED","",None,"verdict / decision to sail"),
("27:44/28:1","ARGUABLE","27:1-28:16 as one voyage parent (the diasoth- chain across the seam)",True,"md records the chain as counterevidence"),
("28:16/28:17","SUPPORTED","",None,"arrival and custody in Rome / 'after three days'"),
]
seams = {"graded": [{"seam": s, "grade": g, "rival": r, "md_names_rival": n, "note": t} for s, g, r, n, t in G],
         "counts": {"SUPPORTED": sum(1 for x in G if x[1] == "SUPPORTED"), "ARGUABLE": sum(1 for x in G if x[1] == "ARGUABLE"), "UNSUPPORTED": 0},
         "scope": "all 40 parent seams; the 29 internal part seams of plan.parts and the 11 part boundaries are all among them",
         "unsupported_defects": "none: every parent seam has a text signal on both sides"}

comparison = {
 "mine_not_in_candidate": [
  {"seam": "1:12", "md_argues": True, "how": "internal rival inside P01, for the rows"},
  {"seam": "4:32", "md_argues": True, "how": "contested closure 4:31/4:32 left inside P05"},
  {"seam": "5:12", "md_argues": True, "how": "contested closure 5:11/5:12 left inside P05"},
  {"seam": "13:1", "md_argues": True, "how": "rival to 12:25, Fable item 3"},
  {"seam": "15:30", "md_argues": False, "how": "P20 runs on through the letter's farewell and the envoys' travel to Antioch without comment"},
  {"seam": "17:10", "md_argues": False, "how": "P24 joins Thessalonica and Beroea; night departure and new place not discussed"},
  {"seam": "19:1", "md_argues": False, "how": "P27 joins Apollos and the Ephesian twelve; rival not named"},
  {"seam": "19:23", "md_argues": False, "how": "P29 joins the resolve and the riot; 'about that time' not discussed"},
  {"seam": "25:1", "md_argues": True, "how": "24:27 left inside P37, Fable item 10"},
  {"seam": "28:11", "md_argues": False, "how": "P40 joins Malta and the voyage to Rome; 'after three months' + departure not discussed"},
  {"seam": "28:30", "md_argues": True, "how": "the open ending closes by position; last-row scope expected medium_low"}],
 "candidate_not_in_mine": [
  {"seam": "12:25", "md_argues": True, "how": "panel rule; rival named; Fable item 3"},
  {"seam": "1:15, 16:16, 18:24, 19:8", "md_argues": True, "how": "I had these only as subsection seams; the md argues 1:15 (time notice), 16:16 (new character), 18:24 (against 18:22/18:23), 19:8 (number notice and synagogue onset)"}],
 "finding": "The md's parent criterion (a change of time, place, cast or audience) is met at 15:30, 17:10, 19:1, 19:23 and 28:11 without a parent seam, while 19:8, where place and protagonist stay, is a parent seam. Parents may hold several scenes, so this is not a defect, but the md should say why these five stay inside.",
 "stage_a_changes_of_mind": [
  "The text links 18:24-28 with 19:1-7 (both concern John's baptism: 18:25 and 19:3), which supports the md's P27 join; my Stage A did not record that link.",
  "My shift measure (c2_shift.py) found 3 of the md's 8 verse-division shift pairs; my method matched only exact head/tail skeleton runs, so the md's wider count is not contradicted (the other lane re-measures counts)."]}

macro = {
 "rivals_tested_both_ways": "yes: geographic (1:8; for 1:8, 8:1, 13:47; against: 13:47 inside a speech, Jerusalem a scene after 8), two protagonists (overlap 8-12, Peter at 15), journeys (partly adopted), speech-keyed (rejected for parents), first-person plural (feature, not shape)",
 "adopted_argued_from_text": "yes: the five notices' formulae in both witnesses (λόγος with ηὔξανεν; the churches with μὲν οὖν) and the onsets that follow; weaknesses recorded (selection INFERRED, 28:31 no formula, unequal panels, 12:25)",
 "boundary_inside_a_verse": "no parent seam and no shape seam falls inside a verse on any face; at row level see DEFECT D (19:40-41)",
 "gaps": ["16:5 stands inside one running journey (16:1-10); this weakness of the frame is not recorded.",
          "Panel VI (324 verses) holds seams as strong as the panel seams in my reading (21:17, 27:1); the frame under-describes the last third of the book, which the md records only as inequality of length."],
 "weighing_panel_VI": "The parts do not follow the panels, so panel VI's length burdens no single reviewer; it bears on the frame's adequacy, which is already a Fable item (2)."}

not_seg = {
 "flags": ["C3 and section 6 fix row seams: the interruptions 4:1, 10:44, 22:22, 26:24 are each a row's first verse, and every reaction or interruption opens the next row (DEFECT A).",
           "Section 7 fixes 'row opens at 7:2' and the device item fixes the speech row's first verse at the verse holding the introduction and address (DEFECT B).",
           "C5 fixes the retold accounts as speech rows with exact spans 11:4-17, 22:6-16, 26:12-18, and C5 is not in for_fable_end_review (DEFECT C)."],
 "good_practice": ["Every contested closure (2:41/2:42, 4:31/4:32, 4:37/5:1, 5:11/5:12, 8:1, 13:3/13:4, 18:22/18:23, 24:27) is left inside a parent for the rows.",
                   "C2 makes the rows state a notice's scope from both sides; C4 and C6 constrain containment without fixing spans."],
 "class_questions_settled_outside_fable": ["Texture-only class for SPIRIT_FILLING, WITNESS, RESURRECTION_KERYGMA, VISION, ANGEL, CITATION: covered for opening by Fable item 1, silent on closing (see device_onsets).",
                   "The five device-inventory review items are said to be 'carried to Fable unchanged' but sit in plan.device_review_items, not in for_fable_end_review; whether the end review reads that key is not stated in my inputs."]}

speech = {
 "how_writers_decide": "frame verbs and introductions, interruptions (genitive absolutes at 4:1, 10:44, 26:24; 22:22), audience reactions, 'having said these things' closes (19:41, 20:36), letter formulae (greeting, farewell); C3, C4, C6 and cal_no_onset rules 4 and 6",
 "evidence_is_the_texts": "yes: section 8 item 5 and section 2 exclude WEB paragraphs, quotation marks, punctuation and capitals",
 "contested_extents_disclosed": ["15:18 (quotation or comment, per witness): disclosed, C4 keeps 15:15-18 in one row", "23:30 farewell in RP only: disclosed", "5:39/5:40 assent clause shift: disclosed", "19:41 numbering: disclosed, but the row seam is not barred (DEFECT D)"],
 "settled_not_disclosed": ["speech end against reaction/interruption (DEFECT A)", "speech start at 7:2 against 7:1 (DEFECT B)"],
 "speech_keyed_rival": "rejected for parents precisely because it would cut speeches from frames; but the row rules of C3 and section 6 cut the reaction close from the speech row and the 7:1 question from the 7:2 answer",
 "not_addressed": ["1:18-19: the passage on Judas's death inside Peter's speech (speaker's or narrator's)", "22:2: the narrator's aside inside Paul's speech", "1:4: the shift from report to direct speech inside a verse", "introduction and address in different verses: 7:1/7:2, 13:15/13:16, 21:40/22:1, 26:1/26:2 (the rule 'the verse that holds its introduction and address' does not say which verse opens the row)"]}

reception = {
 "adoption_found": "none: a sweep of the md for 30 contested-reading terms (c2_stageB_probe.py grep) found only neutral topic labels (section 4 lines 205-224), witness facts (section 7: 20:28 'of the Lord and God' against 'of God'; 17:26 'blood') and text facts (P23 'household baptized')",
 "seam_moved_by_reading": "none: every parent seam rests on frame changes; section 4 forbids a reading to move a seam",
 "attribution": "Section 4 says each contested reading is 'attributed to its tradition', but only one line names traditions (Pentecostal and cessationist); the others are topic labels with no tradition (DEFECT E)"}

xtrad = {
 "metadata_only": "yes in section 4: Western text and Codex Bezae, other witnesses' 8:37, 15:34, 24:6b-8a and 28:29, decree wording in other witnesses, other directions at 12:25, SBLGNT apparatus and other critical editions, ancient versions, source and composition theories (itinerary, first-person source, Luke-Acts unity), patristic and later reception",
 "luke": "P01 and section 7 disclose the Luke 24:36-53 overlap as REPORTED and say Luke is not staged",
 "gap": "Section 11 proposes pinning Luke 24:36-53, Gal 1:15-2:14, Rom 15:25-32 and 1 Cor 16:1-4 for the third lane without saying those slices stay metadata, never boundary evidence or counterevidence, and that the 1:1-14 overlap is never measured (DEFECT F)"}

lowconf = {
 "prepared_targets": "all 15 present in section 7 with a disposition; no expected confidence is stated for 8:26-40, the triple account, 10:1-11:18, 12:25/13:13-52, 15:1-35, 16:6-17, 17:16-34 and 19:1-7/20:17-38",
 "omitted_regions": [
  {"region": "1:15-26", "why": "the Judas passage (1:18-19) inside Peter's speech and the double Psalm citation (1:20): speech extent"},
  {"region": "2:36-41", "why": "speech end at 2:36 against the dialogue 2:38-40 and the summary 'many other words'"},
  {"region": "3:26-4:4", "why": "the temple speech ends by interruption (4:1) and runs straight into the arrest"},
  {"region": "7:1-2", "why": "the question that the speech answers (7:1) against the frame verb and address (7:2)"},
  {"region": "9:19-20", "why": "the healing closes and the Damascus stay opens inside 9:19 (RP mid-verse pilcrow)"},
  {"region": "9:31", "why": "the notice closes 9:1-30 or the whole of 8:4-9:31"},
  {"region": "10:23-24", "why": "the lodging closes and the departure opens inside 10:23 (RP mid-verse pilcrow)"},
  {"region": "16:5-16:11", "why": "a panel notice inside one running journey; vision and we-onset follow"},
  {"region": "18:24-19:8", "why": "19:1's return to Paul against the 19:7/19:8 parent seam"},
  {"region": "19:21-19:23", "why": "the resolve looks back and forward; 19:23 returns to Ephesus"},
  {"region": "19:35-19:41", "why": "the clerk's speech end and the dismissal lie inside one SBLGNT verse"},
  {"region": "21:15-21:17", "why": "the going-up and the arrival are told twice"},
  {"region": "21:37-22:2", "why": "frame and address across a chapter division; the narrator's aside at 22:2"},
  {"region": "23:10-23:12", "why": "the Lord's night appearance as close, hinge or opener"},
  {"region": "25:23-26:2", "why": "Festus's presentation, the permission and the gesture before the defence"}],
 "basis": "my Stage A hard_places (c2_independent_reading.json) and the readiness record's prepared targets"}

register = {"register_ok": "plain planning-record register for scholars; no adoption of readings",
            "self_contained": False,
            "dangling": ["item 2: 'the attribution lines of §3' (R2)", "item 3: '(C10)' with the tier rules for negative and mark-layer claims left in section 10 (R3)", "item 4: 'token rules follow §3' (R4)", "item 6: 'A contested reading (§4)' with the list left in section 4 (R6)", "item 7: '(C13)' and the zone verses and shift pairs left in section 3 (R7)", "item 8: '(C11)' with the placeholder list left in section 10 (R8)", "item 9: '(C12)' with the run lengths left in section 10 (R9)"],
            "other": "section 2 cites 'phase0_defects', a record not among the pinned inputs (outside section 8; finding only)"}

part_plan = {"measured_load": meas["part_load"],
             "load_basis": "c2_stageB_measure.py: internal parent seams from plan.parts; prepared-target pieces from the readiness record; section 7 'Regions found by this lane'; zone verses",
             "concentration": "W08 (17:1-19:41, 103 verses) carries the most internal parent seams (5) and the highest load sum (9): 17:16-34 and 19:1-7 (prepared targets), the 18:18-23 itinerary, the panel seam 19:20/19:21, the 19:40-41 zone, and the unnamed rivals 18:28/19:1 and 19:22/19:23. The md calls W08 a part with 'fewer cruxes' (DEFECT H). W11 (load 8) is heavy but kept together on stated purpose.",
             "part_count": "12 parts, mean about 84 verses, no part breaks a parent, every part boundary is a parent seam, at most 3 lanes at a time: justified apart from W08",
             "panel_VI": "the last panel (324 verses) is spread over W08-W12, so its length burdens no single part"}

device = {"rule_stated": True, "where": "section 2 'Device-onset decision' and plan.cal_no_onset",
          "drawn_from_text": "partly: rule 2 rests on the five notices' formulae and the onsets after them (both witnesses); rules 1 and 3-6 are general and INFERRED, as the md says",
          "verses_on_web_face": "yes: cal_no_onset.verses_web 6:7, 9:31, 12:24, 16:5, 19:20 and the other notices 2:41, 2:47, 4:4, 5:14, 11:21, 11:24 (offset zero; the section 2 table is labelled RP verses, the same refs)",
          "in_for_fable_end_review": "yes: item 1",
          "gap": "the rule is silent on whether a vision, an angel's or the Lord's appearance may close or open a unit, while 23:11 (the Lord's night appearance) ends P35 and 8:26 (an angel's command) opens P10; recommend adding this to Fable item 1 (finding, not a DEFECT)"}

def ex(k, sec, finding, evidence, did):
    return {"id": did, "section": sec, "finding": finding, "evidence": evidence,
            "exact_correction": {"file": MD, "find": FINDS[k], "replace": REPLACES[k]}}
defects = [
 {"id": "A", "kind": "not_a_segmentation", "section": "3, 4", "finding": "C3 and section 6 settle the speech-end question for the rows: the interruptions 4:1, 10:44, 22:22, 26:24 are each a row's first verse, and every reaction or interruption opens the next row. The rival, that the reaction or interruption closes the speech row (the hardness entry's 'audience-reaction close'), is not named for writers; Fable item 4 answers 'Yes' without a rival.",
  "evidence": "md line 292 'The reaction or interruption opens the next row in the same parent.'; md line 408 C3 pattern; plan.for_fable_end_review item 4; hardness entry boundary_risk (lines 242-278)",
  "judgement": {"options": ["Replace the C3 pattern line '" + FINDS["C3P"].strip() + "' with: 'Pattern: at each interruption or reaction verse (4:1, 10:44, 22:22, 26:24; the reactions 2:37, 7:54, 13:42, 17:32) the row weighs two rivals from both sides: the verse closes the speech row, or it opens the next row; no row seam falls inside a verse.' and drop the section 6 sentence or make it a working default with the rival named.",
              "Keep C3 as a working convention, but name the rival in section 6 and in Fable item 4's working answer."]}},
 {"id": "B", "kind": "speech_and_quotation_extent", "section": "4, 3", "finding": "The speech row's first verse is fixed at the verse holding the introduction and address ('row opens at 7:2'), which cuts the question the speech answers (7:1) from the speech; the rule does not cover an introduction and an address in different verses (7:1/7:2, 13:15/13:16, 21:40/22:1, 26:1/26:2).",
  "evidence": "md line 308 '" + FINDS["S7_72"] + "' (also in the plan's scrutiny_targets); plan.device_review_items 'SPEECH_ADDRESS mid-verse'; cal_no_onset rule 4",
  "judgement": {"options": ["Replace '" + FINDS["S7_72"] + "' (md and plan) with: 'The 7:2 address is mid-verse; the speech row opens at 7:1 (the question it answers) or at 7:2 (the frame verb and address), argued by the row from both sides.' and add the same two-rival wording for 13:15/13:16, 21:40/22:1 and 26:1/26:2 to cal_no_onset rule 4.",
              "Keep 7:2 as the working answer and carry the 7:1 rival to Fable item 4."]}},
 ex("C5", "3", "C5 fixes exact row spans for the retold accounts (11:4-17, 22:6-16, 26:12-18) and is not in for_fable_end_review; 11:4-17 is 14 verses against section 6's 4-9 target.",
    "md line 414 (C5 pattern); md line 493 lists C3 and C4, not C5, for Fable; plan.for_fable_end_review has no C5 item", "C"),
 ex("D19_41", "2, 4", "The rows' rule that a reaction or interruption opens the next row, applied to the md's own pair 19:40/19:41, puts a row seam between 19:40 and 19:41, which is inside SBLGNT's 19:40; nothing in the md bars it.",
    "md line 279 lists 19:40/19:41 among the reaction or interruption pairs; md line 292; SBLGNT 19:40 ends «%s» (SBLGNT, CC BY 4.0, sliced by this script); RP 19:41 «%s» (RP, Unlicense, sliced)" % (SBL1940_TAIL, RP1941), "D"),
 {"id": "E", "kind": "reception_neutrality", "section": "5", "finding": "Section 4 says each contested reading is 'reported neutrally and attributed to its tradition', but only the Spirit line names traditions (Pentecostal, cessationist); the baptism, confirmation, succession, diaconate, decree, Sunday, polity, predestination, goods, 5:1-11, restoration and natural-theology lines name none. No adopting sentence was found.",
  "evidence": "md lines 212-224; hardness entry ecclesial_contestedness (line 257) names some traditions (Oneness, Restorationist; Orthodox and Jehovah's Witnesses on the blood clause; primacy debates)",
  "judgement": {"options": ["Replace '" + FINDS["REC"] + "' with: 'Each is reported neutrally, and none is adjudicated or allowed to move a seam. A tradition is named only where the hardness entry names one (REPORTED); where no staged or reported source names it, a row says so rather than supplying one (OW-35):' and add the hardness entry's named traditions to the lines they belong to.",
              "Stage a reception source so that rows can attribute, and keep the sentence.",
              "Keep the sentence and record in for_fable_end_review that attribution is unavailable for most lines."]}},
 ex("XTRAD", "6", "Section 11 proposes pinning Luke 24:36-53 and three Pauline passages for the third lane without fencing them: nothing says they stay metadata, never boundary evidence or counterevidence, or that the 1:1-14 overlap is never measured.",
    "md line 483; plan.lens.reason carries the same proposal (a parallel edit there is the orchestrator's call)", "F"),
]
for k, item in (("R2", "2"), ("R3", "3"), ("R4", "4"), ("R6", "6"), ("R7", "7"), ("R8", "8"), ("R9", "9")):
    defects.append(ex(k, "8", "Section 8 is copied verbatim into every writer brief but item %s points outside it (dangling reference)." % item,
                      "md section 8 item %s (lines 345-355); the referenced content is in section 3, 4 or 10" % item, k))
defects.append({"id": "H", "kind": "part_plan", "section": "9", "finding": "The part plan says W08 carries 'more verses but fewer cruxes', and names W03 and W06 as holding the densest cruxes; by the candidate's own lists W08 carries the heaviest load (5 internal parent seams, 2 prepared targets, 1 section 7 region, 1 zone; sum 9, against W03 3 and W06 6).",
  "evidence": "md line 382; c2_stageB_measure.json part_load",
  "judgement": {"options": ["Split W08 at 17:34/18:1 into 17:1-17:34 (34 verses: P24, P25) and 18:1-19:41 (69 verses: P26-P29), giving 13 parts.",
                            "Split W08 at 18:23/18:24 into 17:1-18:23 (57 verses) and 18:24-19:41 (46 verses).",
                            "Keep W08 and replace '" + FINDS["W08"] + "' with an accurate sentence: W02 and W05 carry more verses but fewer cruxes; W08 carries the heaviest load of any part (17:16-34, 19:1-7, 18:18-23, the panel seam 19:20/19:21 and the 19:40-41 zone)."]}})
for d in defects:
    d.setdefault("kind", {"C": "not_a_segmentation", "D": "speech_and_quotation_extent", "F": "cross_tradition"}.get(d["id"], "register_dangling_reference"))
kinds = {}
for d in defects: kinds[d["kind"]] = kinds.get(d["kind"], 0) + 1
verdict = "not_fit" if defects else "fit_to_accept"

doc = {
 "verdict": verdict, "stage_a_sha256": A_SHA, "seams": seams, "stage_a_comparison": comparison,
 "macro_shape": macro, "not_a_segmentation": not_seg, "speech_and_quotation_extent": speech,
 "reception_neutrality": reception, "cross_tradition": xtrad, "low_confidence_regions": lowconf,
 "register": register, "part_plan": part_plan, "device_onsets": device,
 "defects": defects, "defect_count_by_kind": kinds,
 "what_i_could_not_verify": [
  "Counts and sweeps cited by the md (s03, s04, s05, the device inventory, pmarks tallies): not re-measured; the other lane does that.",
  "Whether the end review reads plan.device_review_items as well as for_fable_end_review.",
  "Whether writer briefs carry sections 3, 4 and 10 besides section 8 (if they do, the R defects shrink to labels).",
  "Tradition attributions: no reception source is staged, so I could not check any attribution beyond the hardness entry's own words.",
  "The md's quotations were not all re-sliced; those I compared (12:25, 15:17-18, 19:40-41, 23:30, 24:6-8, 28:29, 2:47/3:1, 5:39-40) match my slices.",
  "The method record (BIBLE_CHUNKING_METHOD.v9.md) and the validator were not inputs of mine."],
 "e19_selfreport": "I ran no listing, no glob, no directory or recursive search and no existence check. Every file was opened by the exact path the brief gives or written by me in OUT. Shell grep was used only on two named files of mine (a content count on c2_independent_reading.json and a line check on c2_stageB_measure.py); wc -c and sed only on named files of mine. Three md working copies (c2_md_*.txt) were first written by shell redirection with CRLF and then rewritten to LF by c2_stageB_measure.py.",
 "tool_calls_used": 48,
 "limit": "One blind claude-opus-5-5 lane (OW-25 grader_fallback; same weights as the author, so correlated habits are the risk); text-first method; Stage A read every verse through WEB text and RP incipits, with full three-witness slices only at hard places; grades and defects are my judgement and an input to Fable's end review (OW-28), not a substitute for it.",
 "pinned_inputs_verified": "all 16 digests matched before use (c2_digest_check.json)"}
data = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
open(OUT + r"\strategy_check_c2.json", "wb").write(data)
B_SHA = hashlib.sha256(data).hexdigest()
kl = "; ".join("%s %d" % (k, v) for k, v in sorted(kinds.items()))
fm = """# Lane C2 final message (acts_strategy_check_c2_a1#e1) - COMPLETE
- c2_independent_reading.json sha256 (recorded before Stage B, unchanged): %s
- verdict: %s
- DEFECT count by kind (%d in all): %s
- exact corrections: %d (book_strategy_Acts.a1.md, each find unique); judgement: %d
- seams: 40 parent seams graded: %d SUPPORTED, %d ARGUABLE, 0 UNSUPPORTED
- strategy_check_c2.json sha256: %s
- pinned digests: all 16 matched before use
- E-19: I ran no listing and no glob.
""" % (A_SHA, verdict, len(defects), kl, sum(1 for d in defects if "exact_correction" in d), sum(1 for d in defects if "judgement" in d),
       seams["counts"]["SUPPORTED"], seams["counts"]["ARGUABLE"], B_SHA)
open(OUT + r"\final_message.md", "w", encoding="utf-8", newline="\n").write(fm)
open(OUT + r"\c2_stageA_progress.jsonl", "a", encoding="utf-8", newline="\n").write(json.dumps(
    {"execution": "acts_strategy_check_c2_a1#e1", "unit": "stageB_complete", "file": "strategy_check_c2.json", "sha256": B_SHA, "next_cursor": "none"}) + "\n")
print(fm)
