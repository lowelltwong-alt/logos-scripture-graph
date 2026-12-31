# s04_build.py -- lane L1F / part W5. Mode "items": save one record per judged row (items.jsonl, cursor.json)
# and write a private corrected copy of the rows. Mode "final": build the deliverable, collate its Greek, check LF.
# Every Greek string is sliced from the witness files or from the rows by this script; none is typed.
import hashlib, importlib.util, json, re, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W5"
WORK = OUT + "\\work"
MODE = sys.argv[1]
ATT, EXE = "rev_review_l1f_w5_a1", "rev_review_l1f_w5_a1#e1"
ROWS_SHA = "f560e0294099c67ca861ccc10261d06b06870ee8fd87fba24cb07a005d73e115"

spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec)
sys.modules["rev_lib"] = rev_lib
spec.loader.exec_module(rev_lib)
W = rev_lib.load_witnesses()
RP, SBL = W["rp"], W["sbl"]
raw = open(WORK + r"\W5_rows.jsonl", "rb").read()
assert hashlib.sha256(raw).hexdigest() == ROWS_SHA
rows = [json.loads(x) for x in raw.decode("utf-8").split("\n") if x.strip()]
BY = {r["decision_id"]: r for r in rows}
DEP = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))


def sl(space, c, v, i, j):
    text = {"rp": RP, "sbl": SBL}[space][(c, v)]
    sp = [(m.start(), m.end()) for m in re.finditer(r"\S+", text)]
    s = text[sp[i][0]:sp[j][1]].rstrip(".,;\u00b7\u0387")
    assert s and s in text
    return "%s (%s:Rev.%d.%d)" % (s, space, c, v)


def once(rid, field, old):
    val = BY[rid][field]
    assert isinstance(val, str) and val.count(old) == 1, (rid, field, val.count(old) if isinstance(val, str) else None, old[:60])
    return old


def stretch(rid, field, a, b):
    val = BY[rid][field]
    assert val.count(a) == 1 and val.count(b) == 1, (rid, field, a[:40], b[:40])
    i, j = val.index(a), val.index(b) + len(b)
    assert i < j
    return val[i:j]


R9 = ("book_strategy_Rev.md section 8 rule 9: 'conclude nothing from the absence of a pilcrow at a chapter's first verse (no chapter's first verse "
      "carries one in this staging; the cause is UNAVAILABLE)'. pmarks_Rev.json rp_paragraph_starts: 0 of its 65 entries is a chapter's first verse "
      "(s02_checks.py); TOOLKIT.md line 84 says the same ('none of them on a chapter's first verse').")
R3 = "book_strategy_Rev.md section 8 rule 3: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED'; convention C9 gives a sentence one tier word."

# ---- exact corrections (old strings checked to occur exactly once) ----
dep87 = [d for d in DEP["departure_list"] if d["ref"] == "Rev.8.7"][0]["disclosure_line"]
assert dep87 in BY["W5-001"]["device_notes"]
A5 = "RP's paragraph thus runs on from the eagle's cry through the fifth sounding, which informs the rival above and decides nothing (INFERRED)."
B5 = " as RP's paragraph does (INFERRED)."
old5 = stretch("W5-005", "device_notes", A5, B5)
new5 = old5.replace(A5, "Read from pmarks_Rev.json: no RP pilcrow at 9:1 (EXTRACTED). Since 9:1 heads chapter 9, this row concludes nothing from that, "
                        "the cause being UNAVAILABLE (UNAVAILABLE).").replace(B5, " (INFERRED).")
assert new5 != old5 and "paragraph" not in new5.replace("rp_paragraph_starts", "")

F = []


def add(row_id, field, kind, tier, evidence, old=None, new=None, why=None):
    f = {"id": "L1F-W5-%03d" % (len(F) + 1), "row_id": row_id, "field": field, "kind": kind, "tier": tier, "evidence": evidence}
    if old is None:
        f["exact_correction"] = None
        f["no_correction_reason"] = why
    else:
        once(row_id, field, old)
        f["exact_correction"] = {"field": field, "old": old, "new": new}
    F.append(f)


add("W5-001", "span", "DEFECT", "row", [
    "book_strategy_Rev.md section 2 ruling 2 (line 86): 'A septet formula opens a septet-member ROW.' Its TRUMPET line (line 54): 'opens septet-member rows'. "
    "Section 6 (line 229): 'A one-verse member row (8:7, 8:12, 16:2 and 16:3 are the candidates) has its own formula and ordinal as its stated warrant', and the "
    "grouping rival it names is 'the first four trumpets in 8:7-8:12'. All three start a row at 8:7; W5-001 starts at 8:6 and holds 8:7 as its second verse.",
    "rev_device_inventory.json: TRUMPET_PAIRS holds 8:7 and no family holds 8:6; strategy_plan_Rev.json cal_no_onset verses_web holds 8:7 and not 8:6 "
    "(s02_checks.py: 'first verse 8:6 in cal_no_onset=False', 'TRUMPET verses in span=[8:7]', 'first-is-TRUMPET=False').",
    "pmarks_Rev.json rp_paragraph_starts holds Rev.8.6 and Rev.8.7 (s02_checks.py: 'RP pilcrows span+next: 8:6, 8:7, 8:8'): the edition sets 8:6 apart from 8:7. The row discloses both marks.",
    "Rev_rp.txt Rev.8.6: the subject is " + sl("rp", 8, 6, 1, 3) + " and the predicate " + sl("rp", 8, 6, 9, 12) + ": the verse tells the readiness of the seven "
    "(INFERRED reading of the bytes), while the rationale calls 8:7 'the sounding it prepares' and so binds the seven's readiness to the first member by grouping.",
    "Typing: unit_type is vision_report, so 8:7, the first verse of the section 5 trumpet register, is the only one of this part's six TRUMPET verses "
    "(8:7 8:8 8:10 8:12 9:1 9:13) that opens no septet_member row. C4 tests rows typed septet_member only, so no check sees it "
    "(_validate_writer_part_rev.py --part W5: problems []). No first-person seeing or hearing form stands in rp 8:6-8:7 (s02_checks.py).",
    "For the row: at 8:7 the ordinal has no noun after it, " + sl("rp", 8, 7, 0, 3) + ", in both witnesses, where the other six TRUMPET verses have the noun "
    "(re-measured by s02_checks.py on Rev_rp.txt and Rev_sbl.txt: holds). The row names the split 8:6 | 8:7 as its first rival and puts the question to Fable's end review."],
    why="the remedy splits the row at 8:6/8:7 (a one-verse row 8:6 and a septet_member row 8:7) or regroups it; either needs new warrants for both faces of 8:6, "
        "a new row and a renumbering of the part, which is a ruling and a writer's prose, not a byte replacement")

add("W5-001", "device_notes", "DEFECT", "tier", [
    "W5-001 device_notes holds two sentences with no tier word: \"RP and SBLGNT have a 3sg passive verb after the paired subject (hail and fire); the WEB has "
    "'they were thrown'.\" and \"The referent is unchanged.\" (s03_flags_tiers.py: the only two sentences of the part's three prose fields without a tier word). "
    "Section 8 rule 3: every witness reading carries its tier word.",
    "The two sentences equal the disclosure_line of Rev.8.7 in rev_web_departures.v1.json byte for byte (s04_build.py asserts the substring), so their tier is "
    "EXTRACTED as to what that file says. The WEB words stand in Rev_web_clean.txt Rev.8.7 (sweep.py --web \"they were thrown\": count 1, Rev.8.7)."],
    old="The referent is unchanged. pmarks_Rev.json lists 8:7",
    new="The referent is unchanged. Those two sentences are the disclosure line of rev_web_departures.v1.json for 8:7 (EXTRACTED). pmarks_Rev.json lists 8:7")

add("W5-005", "device_notes", "DEFECT", "row", [
    R9,
    "W5-005 device_notes: \"" + A5 + "\" The run-on from 8:13 into 9:1-9:12 rests on the lack of a mark at 9:1, which heads chapter 9. The same inference stands "
    "in the question sentence of this field ('as RP's paragraph does') and in the rival's first sentence (L1F-W5-004).",
    "Rows W5-007, W5-008, W5-009 and W5-010 each write the rule's disclaimer for 10:1 or 11:1 (s02_checks.py: 'heads chapter' present=True); W5-005 and W5-006 "
    "write none for 9:1 (present=False).",
    "What the bytes do bear: the boundary_evidence_refs entry at rp:Rev.9.13 is true of the staged list (the entry after Rev.8.13 in rp_paragraph_starts is Rev.9.13); "
    "it says nothing of RP's paragraph across the head of chapter 9."],
    old=old5, new=new5)

add("W5-005", "strongest_rejected_alternative", "DEFECT", "row", [
    R9,
    "W5-005 strongest_rejected_alternative opens \"8:13-9:12 as one row, following RP's paragraphing (INFERRED).\" and goes on \"In pmarks_Rev.json there is no RP "
    "pilcrow at 9:1 (EXTRACTED).\" The rival is thus grounded on the lack of a mark at a chapter's first verse. Its other ground, the woes of 8:13 answered by the "
    "notice of 9:12, stands in the next sentence and is untouched by this correction."],
    old="8:13-9:12 as one row, following RP's paragraphing (INFERRED).", new="8:13-9:12 as one row (INFERRED).")

O6 = "So RP's paragraph begun at the eagle runs through this whole row, which informs the rival that keeps the eagle with it and decides nothing (INFERRED)."
add("W5-006", "device_notes", "DEFECT", "row", [
    R9,
    "W5-006 device_notes: \"pmarks_Rev.json has no RP pilcrow at 9:1, 9:2, 9:3, 9:4, 9:5, 9:6, 9:7, 9:8, 9:9, 9:10, 9:11 or 9:12 (EXTRACTED). " + O6 + "\" "
    "That RP's paragraph was 'begun at the eagle' (8:13) and reaches this row rests on the first of those twelve, 9:1, which heads chapter 9. The other eleven do bear "
    "the reading that no RP paragraph starts inside 9:2-9:12; the row writes no chapter-head disclaimer (s02_checks.py: 'heads chapter' present=False)."],
    old=O6, new="Since 9:1 heads chapter 9, this row concludes nothing from the first of those, the cause being UNAVAILABLE (UNAVAILABLE).")

add("W5-006", "strongest_rejected_alternative", "CONCERN", "tier", [
    "W5-006 strongest_rejected_alternative: one sentence closed by (EXTRACTED) carries the row's own judgment '9:12 has no scene of its own' beside two facts of "
    "book_strategy_Rev.md (s03_flags_tiers.py, tier-scope scan). The judgment is INFERRED; under one tier word it reads as extracted from the strategy.",
    "The two strategy facts hold: section 2 ruling 4 (line 88) and the WOE_DEPARTED line (line 57) make 9:12 the close of P17, and section 6 (line 229) expects "
    "one-verse rows at 8:1, 11:14, 11:19, 15:1 and 22:21, not at 9:12."],
    old="It is set aside because 9:12 has no scene of its own, book_strategy_Rev.md places this notice as the close of the parent that 8:13 begins, and its one-verse candidates name 11:14 and leave 9:12 out (EXTRACTED).",
    new="It is set aside because 9:12 has no scene of its own (INFERRED). book_strategy_Rev.md places this notice as the close of the parent that 8:13 begins, and its one-verse candidates name 11:14 and leave 9:12 out (EXTRACTED).")

add("W5-007", "strongest_rejected_alternative", "CONCERN", "tier", [
    "W5-007 strongest_rejected_alternative, rival one: the sentence ends \", so it stays under the sixth sounding, and rev_device_inventory.json lists no family at 9:20 "
    "(EXTRACTED).\" The conclusion 'so it stays under the sixth sounding' is the row's inference and the reason the cut 9:19/9:20 is refused; it stands under EXTRACTED "
    "(s03_flags_tiers.py).",
    "The denial holds: no *_PAIRS family of rev_device_inventory.json holds 9:20 (s02_checks.py: families in span = 9:13 only)."],
    old=", so it stays under the sixth sounding, and rev_device_inventory.json lists no family at 9:20 (EXTRACTED).",
    new=", so it stays under the sixth sounding (INFERRED). rev_device_inventory.json lists no family at 9:20 (EXTRACTED).")

add("W5-009", "strongest_rejected_alternative", "CONCERN", "tier", [
    "W5-009 strongest_rejected_alternative: the sentence ends \" gives the seer a new object, and the measuring command differs in kind from the charge of 10:11 "
    "(EXTRACTED).\" 'Differs in kind' is the judgment that decides the row seam 10:11/11:1, where book_strategy_Rev.md section 7 (line 254) draws no parent seam "
    "because the seer acts on both sides; it stands under EXTRACTED (s03_flags_tiers.py).",
    "The device fact holds: KAI_EDOTHE_PAIRS of rev_device_inventory.json holds 11:1 (s02_checks.py), a family whose role there is 'evidence'."],
    old=" gives the seer a new object, and the measuring command differs in kind from the charge of 10:11 (EXTRACTED).",
    new=" gives the seer a new object (EXTRACTED). The measuring command also differs in kind from the charge of 10:11 (INFERRED).")

add("W5-010", "strongest_rejected_alternative", "CONCERN", "tier", [
    "W5-010 strongest_rejected_alternative: \"It is set aside because 11:3 turns from measuring to the two witnesses, who then stay the subject through 11:13, and "
    "book_strategy_Rev.md gives 11:1-11:2 as an example of an act laid on the seer (EXTRACTED).\" The turn of subject matter is the judgment that decides the seam "
    "11:2/11:3, which the row itself places inside one speech; it stands under EXTRACTED (s03_flags_tiers.py).",
    "The strategy fact holds: section 6, unit_type prophetic_act: 'an act the seer is told to perform (10:8-10:11, 11:1-11:2)'."],
    old="who then stay the subject through 11:13, and book_strategy_Rev.md gives 11:1-11:2 as an example of an act laid on the seer (EXTRACTED).",
    new="who then stay the subject through 11:13 (INFERRED). book_strategy_Rev.md gives 11:1-11:2 as an example of an act laid on the seer (EXTRACTED).")

add("W5-012", "boundary_rationale", "DEFECT", "tier", [
    R3,
    "W5-012 boundary_rationale: the sentence that begins 'At 11:11 the narration turns to aorists with a new subject' and calls the form at 11:12 'the first-person' "
    "ends \"a narrative verb with a new subject (EXTRACTED).\" A tense label, a person label and two subject readings stand under EXTRACTED (s03_flags_tiers.py: "
    "'aorists', 'first-person', 'narrative verb', 'new subject').",
    "The file fact in that sentence holds: AUDITION_PAIRS of rev_device_inventory.json holds 11:12 (s02_checks.py). The person label agrees with the word-study "
    "extract at the extract's own tier: W5_word_study.v1.jsonl row rp:Rev.11.12:1, parse_code V-AAI-1S (tier REPORTED, src A:REV.csv). The aorists of 11:11 were not "
    "looked up in the extract by this lane."],
    old="a narrative verb with a new subject (EXTRACTED).",
    new="a narrative verb with a new subject (EXTRACTED). The tense, person and subject labels of that sentence are a reading of the bytes (INFERRED).")

add("W5-012", "device_notes", "DEFECT", "tier", [
    R3,
    "W5-012 device_notes: the sentence that begins 'At 11:12 SBLGNT reads' calls SBLGNT's form 'a third-person plural' and RP's 'first person' and ends "
    "\" with RP, as Rev_sbl.txt prints it (EXTRACTED).\" Rev_sbl.txt prints the form and not its person.",
    "W5_word_study.v1.jsonl carries both labels at REPORTED, which is not raised here: row rp:Rev.11.12:1, parse_code V-AAI-1S, parse_decoded summary 'Verb Aorist "
    "Active Indicative 1st Singular' (tier REPORTED, src A:REV.csv, decoded by C:TEGMC); row sbl:Rev.11.12:1, parse_code 'V- 3AAI-P--', person 3rd, number plural "
    "(tier REPORTED, src B:87-Re-morphgnt.txt, decoded by F:morphgnt_sblgnt_README).",
    "The byte facts hold: Rev_rp.txt Rev.11.12 has " + sl("rp", 11, 12, 0, 1) + "; Rev_sbl.txt Rev.11.12 has " + sl("sbl", 11, 12, 0, 1) + "; Rev_web_clean.txt "
    "Rev.11.12 has the words 'I heard' (rev_lib.web_quote_found, s02_checks.py)."],
    old=" with RP, as Rev_sbl.txt prints it (EXTRACTED).",
    new=" with RP, as Rev_sbl.txt prints it (EXTRACTED). The two person labels are a reading of those bytes (INFERRED).")

add("W5-013", "boundary_rationale", "CONCERN", "tier", [
    "W5-013 boundary_rationale: \"book_strategy_Rev.md lists 11:14 among its one-verse candidates, and the notice stands alone here so that the row claims nothing about "
    "how far the second woe reaches (EXTRACTED).\" The purpose clause is the row's own reason for its shape and is INFERRED; it stands under EXTRACTED (s03_flags_tiers.py).",
    "The strategy fact holds: section 6 (line 229): 'the candidates this record expects are 8:1, 11:14, 11:19, 15:1 and 22:21'."],
    old="book_strategy_Rev.md lists 11:14 among its one-verse candidates, and the notice stands alone here so that the row claims nothing about how far the second woe reaches (EXTRACTED).",
    new="book_strategy_Rev.md lists 11:14 among its one-verse candidates (EXTRACTED). The notice stands alone here so that the row claims nothing about how far the second woe reaches (INFERRED).")

add("W5-013", "unit_type", "CONCERN", "row", [
    "unit_type is vision_report; book_strategy_Rev.md section 6 defines it as 'a first-person report of what was seen'. Rev_rp.txt Rev.11.14 opens " + sl("rp", 11, 14, 0, 4) +
    " and holds no first-person seeing or hearing form (s02_checks.py: none in span); rev_device_inventory.json files only WOE and WOE_DEPARTED there.",
    "The row says so itself in device_notes: 'The unit type chosen here is ASSUMED, since no type in the list is made for a notice (ASSUMED).'",
    "The other woe notice, 9:12, takes the type of the septet_member row it closes (W5-006), so the two WOE_DEPARTED verses of the section 5 register carry two "
    "different unit types in this part."],
    why="no value of the section 6 list is made for a notice; choosing one of the fourteen, or adding one, is a ruling on the strategy's vocabulary and not a byte replacement")

# ---- per-row checks ----
S = ["1 seam from both sides", "2 devices", "3 hymns, speech extent and speakers", "4 series, transitions and proclamations",
     "5 parents, typing and confidence", "6 narrated order, reception and allusions", "7 quotations and tiers"]
NO3 = "no hymn; outside the section 8 rule 7 speaker spans (C2, C3 and C14 do not apply)."
C = {
 "W5-001": [
  "Onset 8:5/8:6 is the C-graded parent seam: far side THEOPHANY_CATALOGUE at 8:5 (in the pairs); near side 8:6 carries no family (cal_no_onset: no) and the row rests on the resumed seven angels, with an RP pilcrow at 8:6. Close 8:7/8:8: TRUMPET heads 8:8 with an RP pilcrow. Both sides argued. Inside the row a TRUMPET formula and an RP pilcrow stand at 8:7: L1F-W5-001.",
  "TRUMPET 8:7 and 8:8 and THEOPHANY_CATALOGUE 8:5 are in the inventory pairs; no family holds 8:6, as the row says. The ordinal at 8:7 has no noun after it and the other six TRUMPET verses have one, in both witnesses (re-measured: holds); the burning verb stands three times in rp 8:7 (holds).",
  "No speech form and no speech in 8:6-8:7; " + NO3,
  "Holds the first trumpet at 8:7: its ordinal is quoted from RP and the section 5 register cited; nothing is said of what lies between members. The member verse is the row's second verse and the row is not typed septet_member: L1F-W5-001.",
  "Inside P16 (8:6-8:12), no straddle; vision_report is in the section 6 list; first verse on the C-graded seam 8:5/8:6 at medium_low with the recorded rival 8:2-8:6 named and weighed (C12 met).",
  "Lexicon scan of 8:6-8:7's row: no event-order word, school, referent or book name ('after the ordinal' is a word position).",
  "Greek runs collate to their cited verses (part: 216 of 216); the WEB words 'they were thrown' stand in web 8:7 and the WEB attribution line is present; the copied departure line for 8:7 has no tier word: L1F-W5-002."],
 "W5-002": [
  "Onset 8:7/8:8: far side the last clause of the first sounding in rp 8:7; near side TRUMPET heads 8:8 (cal_no_onset: yes) with an RP pilcrow. Close 8:9/8:10: no family at 8:9; TRUMPET heads 8:10 with an RP pilcrow. Both sides argued.",
  "TRUMPET at 8:8 and 8:10 are in the pairs; no family holds 8:9, so 'no new formula' at 8:9 holds; SBLGNT sign verses 8:8 and 8:9 listed, equal to pmarks.",
  "No speech in 8:8-8:9; " + NO3,
  "septet_member opening at the TRUMPET verse 8:8 (C4 met); the ordinal is quoted from rp 8:8 and the section 5 register cited; nothing said of what lies between members.",
  "Inside P16; neither edge is a parent seam; medium, with its reason for not-high stated (one row per sounding against one row for 8:6-8:12).",
  "Lexicon scan for 8:8-8:9's row: no hit.",
  "Greek runs collate; no WEB quotation; every sentence of the three prose fields carries a tier word."],
 "W5-003": [
  "Onset 8:9/8:10: no family at 8:9; TRUMPET heads 8:10 (cal_no_onset: yes) with an RP pilcrow. Close 8:11/8:12: no family at 8:11; TRUMPET heads 8:12 with an RP pilcrow. Both sides argued.",
  "TRUMPET at 8:10 and 8:12 are in the pairs; 'no family at 8:11' holds; SBLGNT sign verse 8:11 listed, equal to pmarks, its content called UNAVAILABLE.",
  "No speech in 8:10-8:11 (8:11 gives the star's name in a naming clause); " + NO3,
  "septet_member opening at the TRUMPET verse 8:10 (C4 met); ordinal quoted from rp 8:10; register cited; nothing said of what lies between members.",
  "Inside P16; neither edge is a parent seam; medium, reason for not-high stated; the split 8:10 | 8:11 and the grouped rival are named.",
  "Lexicon scan for 8:10-8:11's row: no hit; the star's name at 8:11 is given in the text's word and tied to no other book.",
  "Greek runs collate; no WEB quotation; one rival sentence joins a reading of 8:11 to an inventory denial under EXTRACTED (mild; see unresolved_uncertainty, tier class)."],
 "W5-004": [
  "Onset 8:11/8:12: TRUMPET heads 8:12 (cal_no_onset: yes) with an RP pilcrow. Close 8:12/8:13 is the C-graded parent seam: near side the fourth sounding's last clause in rp 8:12; far side VISION, AUDITION and WOE at 8:13 with an RP pilcrow. The recorded rival (8:13 closing the four, TRUMPET at 9:1 opening) is named and answered from the notice at 9:12.",
  "TRUMPET 8:12, VISION, AUDITION and WOE 8:13, TRUMPET 9:1 and WOE_DEPARTED 9:12 are all in the pairs, as named.",
  "No speech in 8:12; the eagle's cry of 8:13 is quoted only as the far side; " + NO3,
  "septet_member opening at the TRUMPET verse 8:12 (C4 met); ordinal quoted from rp 8:12; register cited; a one-verse member row, which section 6 names as a candidate (8:12).",
  "Inside P16, its last row, ending on the parent seam 8:12/8:13 without straddling it; on a C-graded seam at medium_low with the rival named and the evidence against it (C12 met).",
  "No event-order word in the row's voice: 'before the TRUMPET formula at 9:1' places the cry in the narration, and 'counts off' reports the notice of 9:12.",
  "Greek runs collate; no WEB quotation; every sentence carries a tier word."],
 "W5-005": [
  "Onset 8:12/8:13 is the C-graded parent seam: far side the fourth sounding ends at 8:12; near side VISION heads 8:13 (cal_no_onset: yes) with AUDITION and WOE and an RP pilcrow; the recorded rival is named. Close 8:13/9:1: the cry runs to the verse's end; TRUMPET heads 9:1. Both sides argued. The rival 8:13-9:12 is tied to RP's paragraphing across the head of chapter 9: L1F-W5-003 and L1F-W5-004.",
  "VISION, AUDITION and WOE at 8:13 and TRUMPET and VISION at 9:1 are in the pairs (9:1 also carries KAI_EDOTHE, which this row does not name and which bears on no seam of it).",
  "The cry begins at the speech form quoted from rp 8:13 and ends with the verse; the end signal is named for 9:1 (a narrative verb with a new subject, rule 6). WEB quotation marks are not used as evidence. Not a hymn row.",
  "Holds the announcement of the woes at 8:13: the section 5 register is cited and the row says the text gives the woes no ordinal there; nothing said of what lies between members.",
  "Inside P17, its first row; vision_report with a vision formula at 8:13 (audition would not fit, since a vision formula governs); a one-verse row outside section 6's expected list (validator warning), with a stated warrant on both faces; section 2 line 54 makes 9:1 'a row onset inside P17', which leaves 8:13 alone; C-graded seam at medium_low with the rival named (C12 met).",
  "Lexicon scan for 8:13's row: no event-order word, school or referent; the eagle is named by the text's word.",
  "Greek runs collate; no WEB quotation; every sentence carries a tier word; one sentence joins the end-signal reading of 9:1 to an inventory fact under EXTRACTED (mild; tier class)."],
 "W5-006": [
  "Onset 8:13/9:1: far side the cry ends 8:13; near side TRUMPET heads 9:1 (cal_no_onset: yes). Close 9:12/9:13 is the A-graded parent seam: WOE_DEPARTED at 9:12 as the last verse of the row and of P17 (section 2 ruling 4); TRUMPET heads 9:13 with an RP pilcrow. Both sides argued.",
  "TRUMPET, VISION and KAI_EDOTHE at 9:1, KAI_EDOTHE at 9:3 and 9:5, WOE and WOE_DEPARTED at 9:12 match the pairs; no onset family in 9:2-9:11 holds; the five-months phrase stands in 9:5 and 9:10 and in no other verse of either witness (re-measured).",
  "No direct speech bears on a seam of 9:1-9:12; " + NO3,
  "septet_member opening at the TRUMPET verse 9:1 (C4 met); ordinal quoted from rp 9:1 and the notice's own ordinal from rp 9:12; register cited; the title says 'with the notice that a woe has passed' and does not say what the woe holds.",
  "Inside P17, its last row; 12 verses, above section 6's three-to-nine guidance (validator warning), argued as one numbered sounding with no new formula before the notice; the cut 9:6/9:7 and a separate notice row are named and set aside; medium.",
  "No event-order word in the row's voice: 'after it' places a clause inside 9:12, and the text's own time words there are quoted from RP.",
  "Greek runs collate; device_notes concludes RP's paragraph from the lack of a mark at 9:1: L1F-W5-005; one rival sentence puts a judgment under EXTRACTED: L1F-W5-006."],
 "W5-007": [
  "Onset 9:12/9:13 is the A-graded parent seam: WOE_DEPARTED at 9:12; TRUMPET heads 9:13 (cal_no_onset: yes) with an RP pilcrow. Close 9:21/10:1 is the B-graded parent seam: 9:21 ends a list with no closing family; VISION heads 10:1 with a new participant; no RP pilcrow at 10:1 and the chapter-head disclaimer is written. Both sides argued.",
  "TRUMPET and AUDITION at 9:13 and VISION at 10:1 are in the pairs; a seeing verb stands in rp 9:17 and VISION_PAIRS lacks 9:17, as the row says; no family holds 9:20 or 9:21.",
  "The voice's command: its addressee and command are quoted from rp 9:14 and its end signal named (9:15 narrates with a new subject). " + NO3,
  "septet_member opening at the TRUMPET verse 9:13, which also opens P18 (C4 met); ordinal quoted from rp 9:13; register cited; nothing said of what lies between members.",
  "The whole of P18 (9:13-9:21); seams graded A and B, as the row says; medium, with both rivals (9:13-9:19 | 9:20-9:21; no seam at 9:21/10:1) answered.",
  "Lexicon scan for 9:13-9:21's row: no event-order word in the row's voice ('after which 9:15 narrates' is narrated order); no figure of 9:13-9:21 is identified with a person, period or institution.",
  "Greek runs collate, the SBLGNT wording at 10:1 with its sign; one rival sentence puts the row's conclusion under EXTRACTED: L1F-W5-007."],
 "W5-008": [
  "Onset 9:21/10:1 is the B-graded parent seam: far side a list with no closing family; near side VISION heads 10:1 (cal_no_onset: yes) with a new participant, SBLGNT's different wording disclosed; no RP pilcrow at 10:1, with the chapter-head disclaimer. Close 10:7/10:8: the oath's content ends 10:7; at 10:8 the voice of 10:4 returns and commands the seer. No family holds 10:7 or 10:8. Both sides argued.",
  "VISION 10:1, AUDITION 10:4 and DOXOLOGY 10:6 are in the pairs; the DOXOLOGY hit is described as a duration phrase inside the oath, as section 2 (line 62) treats such hits.",
  "The heavenly voice enters at the audition form of 10:4; the angel's oath runs to the end of 10:7 and the returning voice at 10:8 is the next row's opening. " + NO3,
  "No series member opens here. 10:7 names the seventh angel's coming sounding inside the oath; the row neither quotes those words nor turns them into a sequence (rules 4 and 12 untouched), and TRUMPET_PAIRS has no 10:7.",
  "Inside P19, its first row; vision_report with first-person seeing or hearing forms at 10:1, 10:4 and 10:5; medium_low; rivals 10:4/10:5 and 10:1-10:11 named and answered.",
  "Lexicon scan for 10:1-10:7's row: the angel is named by the text's words; no other book is named for the oath or the scroll.",
  "Greek runs collate, the two SBLGNT readings at 10:1 and 10:2 with their signs; every sentence carries a tier word; 'with a new participant' rides under EXTRACTED once (mild; tier class)."],
 "W5-009": [
  "Onset 10:7/10:8: no family on either side; the row rests on the returning voice of 10:4 and the command laid on the seer. Close 10:11/11:1: the charge ends 10:11; KAI_EDOTHE heads 11:1 with a new object; no RP pilcrow at 11:1, with the chapter-head disclaimer; the row says from the strategy that no parent seam stands here. Both sides argued.",
  "AUDITION 10:4 and KAI_EDOTHE 11:1 are in the pairs; no family holds 10:8-10:11. KAI_EDOTHE's role in the inventory is 'evidence', so the close's far side rests on the new object with it, not on the family alone.",
  "Three voices are named with their forms: the voice from heaven (10:8), the angel (10:9) and unnamed plural speakers (10:11); where the charge ends is called contested, with the speech form at 11:1 named (rule 6). Outside the rule 7 speaker spans.",
  "No series member; no register duty.",
  "Inside P19; prophetic_act, which section 6 exemplifies with 10:8-10:11; medium_low, as section 7 expects at 10:11/11:1; the second rival (join to 10:1-10:7) is named here and answered in W5-008.",
  "Lexicon scan for 10:8-10:11's row: 'speaking again' renders the text's own word at 10:8, which is quoted; no other book is named for the eaten scroll.",
  "Greek runs collate, the SBLGNT reading at 10:8 with its sign; the judgment that decides the seam stands under EXTRACTED in the rival: L1F-W5-008."],
 "W5-010": [
  "Onset 10:11/11:1: KAI_EDOTHE heads 11:1 with a new object and a speech form; no RP pilcrow at 11:1, with the chapter-head disclaimer. Close 11:2/11:3: the row says this seam falls inside one speech, at a change of subject matter with no change of speaker, and holds its confidence below medium for that reason. Both sides argued.",
  "KAI_EDOTHE 11:1 is in the pairs (role 'evidence'); no family holds 11:2 or 11:3.",
  "The speaker of 11:1 is left unnamed, as the text leaves it; the candidate ends of that speech (11:3, 11:6, 11:10) are named; a words-of-Jesus reading is weighed and not adopted because no speaker is named. Outside the rule 7 speaker spans.",
  "No series member; no register duty.",
  "Inside P19; prophetic_act, which section 6 exemplifies with 11:1-11:2; medium_low.",
  "The first-person speaker of 11:3 is identified with no person; the temple, the court and the count of months are tied to no other book and no period.",
  "Greek runs collate; the turn of subject matter that decides 11:2/11:3 stands under EXTRACTED in the rival: L1F-W5-009."],
 "W5-011": [
  "Onset 11:2/11:3: inside the speech begun at 11:1; the row rests on the two witnesses as new participants and calls its opening edge weak. Close 11:6/11:7: 11:6 ends the account of their powers; 11:7 opens with a temporal clause and brings in the beast, in the text's word. No family stands on any of the four faces. Both sides argued.",
  "No inventory family holds 11:3-11:6 and the row names none; SBLGNT sign verses 11:3-11:6 listed, equal to pmarks.",
  "Whether 11:4-11:6 are the unnamed voice's words or the narrator's is called contested; a first-person pronoun stands in rp 11:3 and none in 11:4-11:10 (s02_checks.py, pronoun forms only; verb endings were not parsed), which agrees with the row's 'no first person in 11:4-11:6' as far as it goes. Outside the rule 7 speaker spans.",
  "No series member; no register duty.",
  "Inside P19; sign_narrative, which section 6 assigns to the two-witness narrative; medium_low; rival 11:3-11:13 answered; rival 11:1-11:6 is named with no answer of its own (its answer, the change of subject matter at 11:3, stands in this row's rationale and in W5-010).",
  "The two witnesses are named by the text's words; no other book is named anywhere in the row (C11); a words-of-Jesus reading is named and set aside.",
  "Greek runs collate; no WEB quotation; every sentence carries a tier word, the tense labels of the rival under INFERRED."],
 "W5-012": [
  "Onset 11:6/11:7: a temporal clause and the beast as a new participant. Close 11:13/11:14: 11:13 ends on the survivors' response; WOE_DEPARTED heads 11:14 with an RP pilcrow. Both sides argued.",
  "NATIONS_LIST 11:9, AUDITION 11:12 and WOE_DEPARTED 11:14 are in the pairs. The AUDITION hit at 11:12 rests on RP's form; SBLGNT's different form is disclosed with its sign.",
  "The voice's call at 11:12 is quoted from both witnesses and its end signal named (a narrative verb with a new subject); the latest end of the speech of 11:1 is put at 11:11, with the earlier candidates listed. Outside the rule 7 speaker spans.",
  "No series member in 11:7-11:13; the notice of 11:14 is cited only as the far side.",
  "Inside P19; sign_narrative; medium_low; the cut 11:10/11:11 is named and answered from the days named at 11:9 and 11:11; the rival 11:7-11:14 is passed to the notice's own row.",
  "The beast is named by the text's word and identified with nothing; the city of 11:8 is not named or identified by the row; 'taken up again' ties two phrases inside the row and is no event-order claim.",
  "Greek runs collate; the WEB words 'I heard' stand in web 11:12 and the WEB attribution line is present; tense and person labels stand under EXTRACTED in two sentences: L1F-W5-010 and L1F-W5-011."],
 "W5-013": [
  "Onset 11:13/11:14: far side the response that ends the narrative at 11:13; near side the notice, with an RP pilcrow at 11:14. Close 11:14/11:15 is the A-graded parent seam: the notice is complete in the verse; TRUMPET heads 11:15 with an RP pilcrow. A one-verse row at 11:14 is tested as a close (C1; section 2 limit c) and is the last verse of its row and of P19 (section 2 ruling 4).",
  "WOE and WOE_DEPARTED at 11:14 and TRUMPET at 11:15 are in the pairs. The row tags the WOE_DEPARTED words as its onset warrant by position (the verse's head), where the strategy reads the family as a close; it does not claim that the formula opens a longer unit.",
  "No speech form in 11:14; the notice is the narrator's. " + NO3,
  "Holds a woe notice: the departed woe's ordinal and the next one's are quoted from rp 11:14 and the section 5 register cited; the row stands alone 'so that the row claims nothing about how far the second woe reaches' (rule 12).",
  "Inside P19, its last row; a one-verse row on section 6's expected list (11:14) with a warrant on both faces; unit_type vision_report is declared ASSUMED by the row: L1F-W5-013; medium_low, as section 7 expects at 11:13/11:14.",
  "Lexicon scan for 11:14's row: no event-order word; 'comes quickly' is left in the text's own words, quoted from RP and SBLGNT.",
  "Greek runs collate, SBLGNT's different order at 11:14 with its signs; the row's purpose clause stands under EXTRACTED: L1F-W5-012."],
}
ORDER = [r["decision_id"] for r in rows]
assert ORDER == ["W5-%03d" % i for i in range(1, 14)] and set(C) == set(ORDER) and all(len(v) == 7 for v in C.values())

if MODE == "items":
    with open(WORK + r"\items.jsonl", "a+", encoding="utf-8", newline="\n") as f:
        f.seek(0)
        have = [json.loads(x) for x in f.read().split("\n") if x.strip()]
        saved = len(set(h["row_id"] for h in have))
        for n, rid in enumerate(ORDER):
            rec = {"schema": "l1f_w5_item.v1", "reviewer_id": "L1F", "attempt_id": ATT, "execution_id": EXE, "accepted": False,
                   "input_identities": {"Rev/writer_landed/W5/W5_rows.jsonl": ROWS_SHA}, "row_id": rid, "span": BY[rid]["span"],
                   "checks": [{"step": S[i], "result": C[rid][i]} for i in range(7)], "findings": [x for x in F if x["row_id"] == rid]}
            prior = [h for h in have if h["row_id"] == rid]
            if prior and {k: v for k, v in prior[-1].items() if k != "rev"} == rec:
                continue
            rec["rev"] = len(prior) + 1
            f.seek(0, 2)
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            have.append(rec)
            saved = len(set(h["row_id"] for h in have))
            with open(WORK + r"\cursor.json", "w", encoding="utf-8", newline="\n") as c:
                c.write(json.dumps({"next": ORDER[n + 1] if n + 1 < len(ORDER) else "DONE", "saved": saved}) + "\n")
    if saved == len(ORDER):
        with open(WORK + r"\cursor.json", "w", encoding="utf-8", newline="\n") as c:
            c.write(json.dumps({"next": "DONE", "saved": saved}) + "\n")
    if saved == len(ORDER):
        with open(WORK + r"\cursor.json", "w", encoding="utf-8", newline="\n") as c:
            c.write(json.dumps({"next": "DONE", "saved": saved}) + "\n")
    # private corrected copy, to see that the exact corrections trip no checker
    fixed = []
    for r in rows:
        r2 = json.loads(json.dumps(r))
        for x in F:
            ec = x.get("exact_correction")
            if x["row_id"] == r2["decision_id"] and ec:
                assert r2[ec["field"]].count(ec["old"]) == 1
                r2[ec["field"]] = r2[ec["field"]].replace(ec["old"], ec["new"])
        fixed.append(json.dumps(r2, ensure_ascii=False))
    with open(WORK + r"\W5_rows_corrected.jsonl", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(fixed) + "\n")
    print("items saved:", saved, "| findings:", len(F), "| exact corrections applied:", sum(1 for x in F if x.get("exact_correction")))
    sys.exit(0)

# ---- final ----
items = [json.loads(x) for x in open(WORK + r"\items.jsonl", encoding="utf-8").read().split("\n") if x.strip()]
last = {}
for it in items:
    last[it["row_id"]] = it
assert list(last) == ORDER and json.load(open(WORK + r"\cursor.json", encoding="utf-8"))["next"] == "DONE"
findings = [x for rid in ORDER for x in last[rid]["findings"]]
assert findings == F


def jl(name):
    return json.loads(open(WORK + "\\" + name, encoding="utf-8").read())


c2 = {n: jl(n) for n in ("suite2.out.txt", "tiling2.out.txt", "marks2.out.txt", "wpv2.out.txt", "citation2.out.json")}
SPT = "SP/Rev/tools/"
tool_runs = [
 {"tool": "sha256sum", "args": "BRIEF_L1F_W5.md REVIEWER_CONTINUATION_CONTRACT.v1.md", "rc": 0, "result": "both digests equal the launch message's (aea193f0... and 4577a873...)"},
 {"tool": "work/s01_setup.py", "args": "", "rc": 0, "result": "PINS matched 27 of 27; private copy of W5_rows.jsonl sha f560e029..., 0 CR bytes; W4 line 11 sha dd3c15b5... (W4-011); 13 rows, 23 fields each"},
 {"tool": SPT + "run_validator_suite.py", "args": "work/W5_rows.jsonl", "rc": 0, "result": "hard_status GREEN; dead_members []; triage_flags 326 (universals FLAGS 20, register FLAGS 306: governance_tooling 200, staged_file_stem 106, i.e. file names that rule 3 asks a tier word to carry); citation_sweep, web_quotes, refs_mirror, mark_symmetry, ngram7, cap_sweep, role_tokens, placeholders GREEN; greek_normalize_dryrun ok=226 fixed=0 defects=0"},
 {"tool": SPT + "check_tiling.py", "args": "work/W5_rows.jsonl --range Rev.8.6-Rev.11.14", "rc": 0, "result": "GREEN; 54 of 54 verses covered by 13 decisions; problems []"},
 {"tool": SPT + "citation_sweep.py", "args": "work/W5_rows.jsonl", "rc": 0, "result": "GREEN; problems 0; nfd_degraded 0; sbl_sigla_stripped 0; zone_ref_warns 0"},
 {"tool": SPT + "check_marks.py", "args": "work/W5_rows.jsonl", "rc": 0, "result": "GREEN; rows_checked 13; flags 0; warns 0"},
 {"tool": "SP/Rev/writer_lanes/_validate_writer_part_rev.py", "args": "--rows work/W5_rows.jsonl --part W5", "rc": 0, "result": "verdict GREEN; tiling EXACT; problems []; confidence medium 4, medium_low 9; warnings: 'W5-005: one-verse row at 8:13, outside section 6's candidates; both faces need a stated warrant' and 'W5-006: 12 verses; section 6's guidance is three to nine: confirm one unit'"},
 {"tool": SPT + "sweep.py", "args": "--web \"they were thrown\"", "rc": 0, "result": "web_phrase count 1: Rev.8.7"},
 {"tool": "work/s02_checks.py", "args": "", "rc": 0, "result": "Greek runs 216, exact substring of the cited verse 216, fail 0; WEB quotations 3 of 3 found; every observed_substrate_signals entry true of the inventory or pmarks; SBLGNT sign lists equal pmarks in all 13 rows (three inequalities my script printed for W5-006, W5-009 and W5-012, and seven pilcrow lines for W5-007, came from its own sentence splitter joining a neighbouring sentence, and were cleared by reading the rows); 0 chapter-first verses among 65 RP starts; TRUMPET heads, the five-months phrase and the burning verb re-measured"},
 {"tool": "work/s03_flags_tiers.py", "args": "", "rc": 0, "result": "universals 20 flags (claims_seen 22), register 306 flags; tier-scope scan: 17 segments closed by EXTRACTED or MEASURED that hold a label or judgment word; 2 sentences with no tier word, both in W5-001 device_notes"},
 {"tool": "work/s04_build.py", "args": "items (run twice)", "rc": 0, "result": "first run: 13 row records appended to work/items.jsonl, cursor DONE; second run, after a wording fix to one check each of W5-007 and W5-011: 2 superseding rev 2 records appended (%d lines, the last record per row is the one used), cursor DONE; %d exact corrections applied to a private copy work/W5_rows_corrected.jsonl (sha256 0ae21078fccf38eebf0be350f799cdcbe40c91b0506c3f1c6d2b741ed667c8c3)" % (len(items), sum(1 for x in F if x.get("exact_correction")))},
 {"tool": "work/s04_build.py", "args": "final", "rc": 0, "result": "this file: written only after the script's assertions held (cursor DONE, findings equal to the saved records, every old string found exactly once in its field, every Greek run collated, no CR byte)"},
 {"tool": "run_validator_suite.py, check_tiling.py, citation_sweep.py, check_marks.py, _validate_writer_part_rev.py", "args": "on work/W5_rows_corrected.jsonl (the rows with this lane's exact corrections applied)", "rc": 0,
  "result": "suite hard_status %s, triage_flags %s; tiling %s; citation_sweep %s; check_marks %s flags %s; writer-part validator %s problems %s" % (
      c2["suite2.out.txt"]["hard_status"], c2["suite2.out.txt"]["triage_flags"], c2["tiling2.out.txt"]["status"], c2["citation2.out.json"]["status"],
      c2["marks2.out.txt"]["status"], c2["marks2.out.txt"]["flag_count"], c2["wpv2.out.txt"]["verdict"], c2["wpv2.out.txt"]["problems"])},
]

deliv = {
 "attempt_id": ATT, "execution_id": EXE, "book": "Rev", "lane": "L1F", "part": "W5", "model_ordered": "fable",
 "rows_file": {"path": "Rev/writer_landed/W5/W5_rows.jsonl", "sha256": ROWS_SHA},
 "rows_reviewed": ORDER,
 "findings": findings,
 "rows_checked": [{"row_id": rid, "checks": last[rid]["checks"]} for rid in ORDER],
 "target_answers": [{
   "target": "8:2-11:19 trumpets with the 10:1-11:14 interlude and 11:15-19 seventh trumpet",
   "rows": ORDER, "follows_disposition": True,
   "evidence": [
     "Parents: each of the 13 rows lies inside the parent it names and none straddles 8:12/8:13, 9:12/9:13 or 9:21/10:1 (s02_checks.py against strategy_plan_Rev.json: inside=True and title_match=True for all 13; check_tiling.py GREEN, 54 of 54 verses): P16 = W5-001 to W5-004, P17 = W5-005 and W5-006, P18 = W5-007, P19 = W5-008 to W5-013.",
     "Woe notices: 9:12 is the last verse of W5-006, the last row of P17, and 11:14 is W5-013, the last row of P19; rev_device_inventory.json files WOE_DEPARTED at both and each row names it.",
     "10:11/11:1: W5-009 ends at 10:11 and W5-010 opens at 11:1, both inside P19; W5-009 states that the strategy draws no parent seam there and both rows are medium_low, as section 7 expects.",
     "8:12/8:13 graded C: W5-004 (ending 8:12) and W5-005 (opening 8:13) are both medium_low and both name the recorded rival with the evidence against it (C12).",
     "11:19 and P20 lie in part W6 and are outside these rows; W5-013 cites 11:15 only as its far side.",
     "Outside this disposition, W5-001 departs from section 2 ruling 2 at 8:7 (L1F-W5-001); the disposition itself says nothing of row shape inside P16."]}],
 "tool_runs": tool_runs,
 "greek_collation": None,
 "summary": None,
 "unresolved_uncertainty": [
   {"what": "The rows cite a script w5_measure.py for two MEASURED claims (the noun after the ordinal at six of seven TRUMPET verses; the five-months phrase at 9:5 and 9:10). That script is not pinned to this lane.",
    "why_it_matters": "Both claims were re-measured by work/s02_checks.py on Rev_rp.txt and Rev_sbl.txt and hold, but the writer's script itself was not read, so its method is REPORTED and not checked here."},
   {"what": "Tier class not filed row by row: besides the eight tier findings, s03_flags_tiers.py lists 9 further prose segments where a light reading rides under EXTRACTED or MEASURED beside a file fact (W5-003 rival; W5-005 rationale, 'a narrative verb with a new subject'; W5-006 rationale under MEASURED and rival one; W5-007 rationale twice and rival two; W5-008 rationale; W5-012 rationale, '11:8-11:10 keep the bodies in view'). In boundary_evidence_refs every entry of the part closes a quotation and its gloss with one '(EXTRACTED)' for the slice (for example the person label in W5-010's entry at rp:Rev.11.3).",
    "why_it_matters": "If the BOSS holds every such sentence to one tier, the remedy is one sweep over the part and not five corrections; if the refs convention is ruled sound, nothing follows for that field."},
   {"what": "Why the staging records no RP paragraph start at any chapter's first verse is UNAVAILABLE (rule 9), so whether RP's edition starts a paragraph at 9:1, 10:1 or 11:1 cannot be told from the pinned files.",
    "why_it_matters": "W5-005's rival 8:13-9:12 and W5-006's note lose only their paragraph ground under L1F-W5-003 to -005; the rival keeps its other ground, the woes of 8:13 answered by the notice of 9:12."},
   {"what": "book_strategy_Rev.md is not of one mind on 8:13 and 8:6: section 6's expected one-verse rows omit 8:13 while section 2 makes 9:1 a row onset inside P17, which leaves 8:13 alone; section 6 names 8:7 a one-verse member candidate while no list expects a one-verse row at 8:6.",
    "why_it_matters": "L1F-W5-001 turns on which of these the BOSS reads as binding; the validator's warning on W5-005 is this same gap and is not a finding against the row."},
   {"what": "Where the speech begun at 11:1 ends (11:2, 11:3, 11:6, 11:10 or before 11:11) is not marked in the Greek; the row seams 11:2/11:3 and 11:6/11:7 both fall where that speech may still run.",
    "why_it_matters": "W5-010, W5-011 and W5-012 disclose this and hold medium_low; a different ruling on the speech's extent would regroup 11:1-11:13 and is a question the rows put to Fable's end review."}],
 "e19_selfreport": "I ran no listing and no glob. Every file was opened by its exact path as the brief names it; no existence check, no directory read, no wildcard, and no session or agent transcript was opened.",
 "limit": "one lens; candidate-only, non-authorizing research review",
}
deliv["summary"] = {"defects": sum(1 for x in F if x["kind"] == "DEFECT"), "concerns": sum(1 for x in F if x["kind"] == "CONCERN"),
                    "by_tier": {t: sum(1 for x in F if x["tier"] == t) for t in ("byte", "row", "tier", "wording")}}

# Greek collation of the finished deliverable: every Greek-script run against the witness verse its token names
GL = "\u0370-\u03ff\u1f00-\u1fff"
GW = GL + "\u0300-\u036f\u02bc\u2019"
SG = "\u2e00-\u2e05"
GREEK = re.compile("[%s]*[%s][%s]*(?:[ ,.\u00b7;%s]+[%s][%s]*)*" % (SG, GL, GW, SG, GL, GW))
TOK = re.compile(r"(rp|sbl):Rev\.(\d+)\.(\d+)")
checked, missing = 0, []


def walk(v):
    global checked
    if isinstance(v, str):
        for m in GREEK.finditer(v):
            checked += 1
            t = TOK.search(v, m.end(), min(len(v), m.end() + 45))
            ok = bool(t) and v[m.end():t.start()].strip() == "(" and m.group(0) in {"rp": RP, "sbl": SBL}[t.group(1)].get((int(t.group(2)), int(t.group(3))), "")
            if not ok:
                missing.append(m.group(0))
    elif isinstance(v, list):
        for x in v:
            walk(x)
    elif isinstance(v, dict):
        for x in v.values():
            walk(x)


walk(deliv)
assert not missing, missing
deliv["greek_collation"] = {"strings_checked": checked, "all_found": True,
                            "method": "work/s04_build.py: every Greek-script run in this deliverable (regex of citation_sweep.py's GREEK_QUOTE) is bound to the rp: or sbl: token that follows it and tested as an exact substring of that verse's line in Rev_rp.txt or Rev_sbl.txt (rev_lib.load_witnesses); each run was sliced by script from a witness line or copied inside a row's own text, none typed"}
for x in F:
    assert ("no_correction_reason" in x) == (x["exact_correction"] is None)
data = (json.dumps(deliv, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in data
with open(OUT + r"\lens_L1F_W5.json", "wb") as f:
    f.write(data)
back = open(OUT + r"\lens_L1F_W5.json", "rb").read()
json.loads(back.decode("utf-8"))
print("deliverable bytes", len(back), "CR", back.count(b"\r"), "sha256", hashlib.sha256(back).hexdigest())
print("summary", json.dumps(deliv["summary"]), "| greek strings checked", checked, "| findings", [(x["id"], x["row_id"], x["kind"], x["tier"]) for x in F])
print("corrected-copy tools:", tool_runs[-1]["result"])
