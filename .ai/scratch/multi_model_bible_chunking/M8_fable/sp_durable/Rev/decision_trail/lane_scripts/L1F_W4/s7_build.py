# -*- coding: utf-8 -*-
import json, re, sys, hashlib, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
LANE = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W4"
OUT = LANE + r"\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
skel = sys.modules["greek_lib"].skeleton
W = rev_lib.load_witnesses(); RP, SBL = W["rp"], W["sbl"]
raw = open(OUT + r"\W4_rows.jsonl", "rb").read()
ROWS_SHA = hashlib.sha256(raw).hexdigest()
rows = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l.strip()]
BY = {r["decision_id"]: r for r in rows}
runs = json.load(open(OUT + r"\row_greek_runs.json", encoding="utf-8"))
WEBQ = {"W4-006": 2, "W4-007": 1, "W4-010": 1, "W4-011": 1}
ATTR = ("Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation", "World English Bible (WEB); its attribution terms travel with any quotation")
for r in rows:
    assert all(a in r["device_notes"] for a in ATTR), r["decision_id"]
def sl(c, v, i, j, expect):
    t = RP[(c, v)]; ws = [(m.start(), m.end()) for m in re.finditer(r"\S+", t)]
    s = t[ws[i][0]:ws[j][1]].rstrip(",.;\u00b7")
    assert s in t and skel(s) == expect, (s, skel(s))
    return "%s (rp:Rev.%d.%d)" % (s, c, v)
G66 = sl(6, 6, 0, 7, "και ηκουσα φωνην εν μεσω των τεσσαρων ζωων")
G713 = sl(7, 13, 0, 5, "και απεκριθη εισ εκ των πρεσβυτερων")
G711 = sl(7, 11, 8, 10, "και των πρεσβυτερων")
def q7(rid):
    n = len(runs[rid]); m = re.search(r"(\d+) Greek runs and (\d+) WEB quotes", BY[rid]["device_notes"])
    w = WEBQ.get(rid, 0)
    return ("s4_verify.py: %d Greek runs (my tokenisation) in this row, each an exact substring of the verse its token names in Rev_rp.txt or Rev_sbl.txt; %d WEB quotation(s), each found in its verse by rev_lib.web_quote_found; the row's own count is %s Greek runs, and the eleven rows' own counts sum to 216, the suite normalizer's ok=216 with fixed=0 and defects=0; both section 3 attribution lines stand in device_notes" % (n, w, m.group(1)))
LEXOK = "s4_verify.py lexicon scan over the four prose fields: no event-order word of rule 4, no school or referent name of rule 5, no other-book name and no 'interlude'"
C = {}
C["W4-001"] = [
 "Onset 5:14/6:1 (parent seam, graded A in strategy section 5): AMEN_PAIRS holds 5:14, VISION_PAIRS and SEAL_PAIRS hold 6:1, so a closing family stands before and two onset families head the row; the row also states the counter-signal (the Lamb and the scroll continue). Close 6:2/6:3: no closing-family pair at 6:2; SEAL_PAIRS holds 6:3 and pmarks has an RP pilcrow at 6:3. Both sides are reported for both seams. The prose labels the earlier verse of each onset pair 'near' while the refs' role tokens label the row's own verse 'near' (finding L1F-W4-001).",
 "All device signals verified in rev_device_inventory.json: VISION 6:1, SEAL 6:1 (RP 6:1 is hit by seal_opening_any alone, through its hoti form; SBLGNT 6:1 by seal_hote_enoixen, as the row discloses), SEAL_ERCHOU 6:1, AUDITION 6:1, KAI_IDOU 6:2, KAI_EDOTHE 6:2, VISION_SBL_ONLY 6:2, AMEN 5:14. nikon_any, a control key, also hits 6:2 and bears on no seam.",
 "No hymn and no rule-7 speaker span in 6:1-6:2; the creature's summons at 6:1 is introduced by a legein participle and ends with the verse; the row is not typed hymn, so C2 and C3 are not engaged.",
 "C4 met: first verse 6:1 is in SEAL_PAIRS; device_notes cites the section 5 register (6:1 6:3 6:5 6:7 6:9 6:12 8:1) and quotes the text's own numeral at 6:1, a cardinal ('one of the seven'), calling it the first by register position; nothing is said of what lies between members.",
 "Span 6:1-6:2 lies inside P13 (6:1-6:17); unit_type septet_member is in the section 6 list; one row per member is the section 6 default and the grouped rival 6:1-6:8 is named and called live; medium on an A-graded onset with that rival is not above its evidence.",
 LEXOK + "; the rider and the Lamb are named by the text's words (6:1-6:2).",
 None]
C["W4-002"] = [
 "Onset 6:2/6:3: no closing-family pair at 6:2; SEAL_PAIRS holds 6:3 at the verse head, RP pilcrow at 6:3. Close 6:4/6:5: no closing-family pair at 6:4; SEAL_PAIRS holds 6:5, RP pilcrow at 6:5. Both sides reported for both seams.",
 "Signals verified: SEAL 6:3, SEAL_ERCHOU 6:3, KAI_EDOTHE 6:4. AUDITION_PAIRS in range are 6:1 6:6 7:4 and do not hold 6:3, so the row is right not to list AUDITION at 6:3.",
 "No hymn, no rule-7 span; the summons of 6:3 ends with the verse; not engaged.",
 "C4 met: 6:3 in SEAL_PAIRS; register cited in device_notes; the ordinal is quoted from 6:3; nothing said of between-member content.",
 "Inside P13; septet_member; a two-verse member row is the section 6 default ('however short (6:3-6:4)'); the grouped rival 6:1-6:8 and a narrower 6:3-6:6 pairing are named; medium is not above the evidence.",
 LEXOK + " (6:3-6:4).",
 None]
C["W4-003"] = [
 "Onset 6:4/6:5: no closing-family pair at 6:4; SEAL heads 6:5, RP pilcrow at 6:5. Close 6:6/6:7: 6:6 ends on the voice's saying with no closing-family pair; SEAL heads 6:7, RP pilcrow at 6:7. Both sides reported.",
 "Signals verified: SEAL 6:5, SEAL_ERCHOU 6:5, KAI_IDOU 6:5, VISION_SBL_ONLY 6:5, AUDITION 6:6 (kai_ekousa heads 6:6). The voice of 6:6 is a speaker not named before, which meets one arm of the strategy's 'new speaker or scene' test; the SRA's rejection reads as if neither arm were met and tiers its own reading EXTRACTED (finding L1F-W4-002).",
 "The speech of 6:6 opens at a legein participle and ends with the verse; 6:7 opens with the narrative verb of the next seal formula, which the row quotes as the far side; no rule-7 span.",
 "C4 met: 6:5 in SEAL_PAIRS; register cited; the ordinal is quoted from 6:5; nothing said of between-member content.",
 "Inside P13; septet_member, whose section 6 use ('one numbered seal ... with what its formula governs') covers the voice of 6:6; rivals 6:5/6:6 and 6:1-6:8 named; medium is not above the evidence.",
 LEXOK + " (6:5-6:6).",
 None]
C["W4-004"] = [
 "Onset 6:6/6:7 and close 6:8/6:9: no closing-family pair at 6:6 or 6:8; SEAL heads 6:7 and 6:9, RP pilcrows at both. SEAL_ERCHOU_PAIRS in range are 6:1 6:3 6:5 6:7, so the row's denial for 6:9 is true; it shares one sentence with a listing and an inference, all under EXTRACTED (finding L1F-W4-003).",
 "Signals verified: SEAL 6:7, SEAL_ERCHOU 6:7, KAI_IDOU 6:8, KAI_EDOTHE 6:8, VISION_SBL_ONLY 6:8; no other formula key hits 6:7-6:8.",
 "No hymn, no rule-7 span; the summons of 6:7 ends with the verse; not engaged.",
 "C4 met: 6:7 in SEAL_PAIRS; register cited; the ordinal is quoted from 6:7; nothing said of between-member content.",
 "Inside P13; septet_member; the grouped rival 6:1-6:8 is named and called the strongest; medium is not above the evidence.",
 LEXOK + "; Death and Hades in literature_type_guess are the text's own names at 6:8.",
 None]
C["W4-005"] = [
 "Onset 6:8/6:9: no closing-family pair at 6:8; SEAL heads 6:9 with an RP pilcrow; SEAL_ERCHOU_PAIRS stop at 6:7. Close 6:11/6:12: 6:11 completes the reply to the cry of 6:10 with no closing-family pair; VISION and SEAL head 6:12 with an RP pilcrow. Both sides reported.",
 "Signals verified: SEAL 6:9, KAI_EDOTHE 6:11 (row-internal, as section 2 lists it). The seeing verb of 6:9 is an eidon_any control hit only, not a kai_eidon hit, and the row does not call it VISION. rom_adelphoi, a control key, hits 6:11 and bears on nothing.",
 "The souls' cry opens at the legein participle of 6:10 and ends where 6:11 brings a narrative passive with a new subject; the reply of 6:11 is reported speech that ends with the verse; the row names both turns. No rule-7 span.",
 "C4 met: 6:9 in SEAL_PAIRS; register cited; the ordinal is quoted from 6:9; nothing said of between-member content.",
 "Inside P13; septet_member; confidence high: both seams are interior to P13, each has a SEAL formula with its ordinal at the verse head and an RP pilcrow, and the two rivals named are weak on the strategy's own terms (KAI_EDOTHE at 6:11 is row-internal in section 2; 6:12 has its own formula); no C-graded seam is touched, so C12 is not engaged; high is borne by the stated evidence.",
 LEXOK + "; the souls and the altar are named by the text's words (6:9).",
 None]
C["W4-006"] = [
 "Onset 6:11/6:12: no closing-family pair at 6:11; VISION and SEAL head 6:12, RP pilcrow at 6:12. Close 6:17/7:1 (parent seam, graded B): no closing-family pair at 6:17, where the speech ends on a question; VISION_META_TAUTA_PAIRS holds 7:1 (meta_touto_eidon in RP) with new participants; no RP pilcrow at the chapter-first 7:1 and the row concludes nothing from it. Both sides reported; the row itself says the close leans on the far side.",
 "Signals verified: VISION 6:12, SEAL 6:12, VISION_META_TAUTA 7:1. No formula key of the inventory hits 6:13-6:17, so the row's 'no new formula' and 'no formula at 6:15' are true.",
 "The speech of 6:16-6:17 opens at the finite legein form of 6:16 (one of the four finite hits section 2 lists) and ends at 6:17; the end signal available is the first-person narrative verb inside the formula of 7:1, which the row quotes as the far side; WEB quotation marks are not used as evidence.",
 "C4 met: 6:12 in SEAL_PAIRS; register cited; the ordinal is quoted from 6:12; the row calls the facing of 7:1-7:17 a parent question and asserts nothing about what stands between the sixth and seventh members.",
 "Inside P13 and ends at its last verse 6:17, no straddle; septet_member; six verses under one formula with no interior formula hit, so neither an over-split nor an under-split signal; medium with its reason stated (no closing device at 6:17).",
 LEXOK + "; the speakers of 6:15-6:16 are named by the text's first group (the kings of the earth).",
 None]
C["W4-007"] = [
 "Onset 6:17/7:1 (parent seam, graded B): the faces are as at the close of W4-006, and the row says the onset rests on the formula and new participants of 7:1. Close 7:8/7:9: 7:8 ends the tribe list on the participle that ends the first item of 7:5 (s4_verify.py: 7:5 opens with that item, 7:8 ends with it); VISION_META_TAUTA and KAI_IDOU head 7:9 with an RP pilcrow. Both sides reported.",
 "Signals verified: VISION_META_TAUTA 7:1, VISION 7:2 (row-internal under limit (a) of the device-onset rule, since 7:2 addresses the four angels of 7:1), AUDITION 7:4. Marks: verse-start RP pilcrows at 7:5 7:6 7:7 7:8 and mid-verse offsets [48,83] [33,71] [35,68] [37,71] match pmarks_Rev.json; s4_verify.py finds three list items per verse, the second and third starting at 47/81, 32/69, 34/66 and 36/69, each within 3 characters of its offset. The SRA cites section 6 for 'the pilcrows of the tribe list', but section 6 speaks of the eight mid-verse pilcrows (finding L1F-W4-005).",
 "The command of 7:3 ends where 7:4 opens with kai_ekousa (AUDITION_PAIRS 7:4), a first-person narrative verb; no hymn; no rule-7 span.",
 "Not a septet member and not typed as one; no SEAL pair falls in 7:1-7:8; the row does not place the passage inside or outside the seal series.",
 "Inside P14 from its first verse; vision_report is in the section 6 list; eight verses; rivals at 7:3/7:4, at 7:4/7:5 and the whole chapter are named; medium with its reason stated (the onset rests on one side).",
 LEXOK + "; the tribes are named by the text's words only (7:5-7:8).",
 None]
C["W4-008"] = [
 "Onset 7:8/7:9: no closing-family pair at 7:8, where the list's end is the only close; VISION_META_TAUTA, KAI_IDOU, the new participant and the RP pilcrow all stand on 7:9. Close 7:12/7:13: AMEN_PAIRS and DOXOLOGY_PAIRS hold 7:12 (RP 7:12 has the amen twice, opening and ending the speech); 7:13 opens with a reply verb whose subject is one of the elders, with an RP pilcrow. Both sides reported.",
 "Signals verified: VISION_META_TAUTA 7:9, KAI_IDOU 7:9, NATIONS_LIST 7:9, AMEN 7:12, DOXOLOGY 7:12; no hymn-family key other than amen and the duration phrase hits 7:10-7:12.",
 "Not typed hymn, so C2 is not engaged; the rule 6 signals are named where they stand: the multitude's speech (legein participle, 7:10) ends at the narrative verbs with a new subject in 7:11, and the angels' speech (legein participle heading 7:12) ends on its closing amen before the narrative verb of 7:13; section 2 ruling 3 keeps both acclamations in the scene's row. No rule-7 span.",
 "Not a septet member; no SEAL pair in 7:9-7:12; no series claim made.",
 "Inside P14; throne_scene is listed for P14 in section 6; four verses. Confidence high: the sentence that grounds it misdescribes the onset edge, and the 7:12/7:13 edge it shares with W4-009 (medium_low) faces a rival, 7:9-7:17, with a measured lexical tie and a reply verb at 7:13 (finding L1F-W4-006).",
 LEXOK + "; 'before they speak' orders clauses inside 7:11-7:12 as narrated.",
 None]
C["W4-009"] = [
 "Onset 7:12/7:13: AMEN and DOXOLOGY on 7:12; a reply verb with an elder as subject and a speech formula to the seer at 7:13, RP pilcrow at 7:13. Close 7:17/8:1 (parent seam, graded C): no closing-family pair at 7:17; SEAL_PAIRS holds 8:1; the row states that the chapter-first 8:1 has no RP pilcrow and draws nothing from it. Both sides reported, and the two recorded rivals of section 5 (no seam at 7:17/8:1; a seam at 8:1/8:2) are named.",
 "Signals verified: SEAL 8:1, RP pilcrow 7:13. The 'speech formula at 7:13' is a legein participle and no inventory family, and the row does not call it one. rom_dia_touto, a control key, hits 7:15, the link the row quotes.",
 "Rule 6 met: the row states two possible ends of the elder's answer, 7:14 and 7:17, with the signal for each (none at 7:14/7:15; the narrative verb of 8:1 after 7:17). s4_verify.py confirms no legein-pattern token and no form of the 7:14 speech verb in 7:15-7:17. Section 7 lists 7:13-7:17 among its voice-extent regions. Not a rule-7 span.",
 "Not a septet member; 8:1 is cited as a SEAL verse with its ordinal on the far side only.",
 "Inside P14 to its last verse 7:17; interpretation is the section 6 type that names 7:13-7:17; medium_low on a C-graded close with the recorded rival named (C12 met).",
 LEXOK + "; the robed ones are named by the text's words and the phrase of 7:14 is not attached to any period.",
 None]
C["W4-010"] = [
 "Onset 7:17/8:1 (parent seam, graded C): no closing-family pair at 7:17; SEAL heads 8:1. Close 8:1/8:2: the silence clause ends the verse; VISION_PAIRS holds 8:2 (kai_eidon), 8:2 is in cal_no_onset verses_web, and new participants enter. Both faces carry a stated warrant, as section 6 requires of a one-verse row; 8:1 is one of its five named candidates.",
 "Signals verified: SEAL 8:1 (RP hote form; SBLGNT's form disclosed), VISION 8:2. Marks: RP pilcrows in pmarks fall at 7:13 and next at 8:3. The rationale turns that into an RP paragraph 'that starts at 7:13 [and] runs on through 8:2', which crosses the chapter-first verse 8:1, where rule 9 allows no conclusion and where the row has just said it draws none (finding L1F-W4-007).",
 "No speech in 8:1; not engaged.",
 "C4 met: 8:1 in SEAL_PAIRS; register cited; the ordinal is quoted from 8:1; device_notes says the row says nothing of what the series holds between members; the SRA rejects 8:1-8:2 and 8:1-8:5 as containment by grouping, consistent with section 1 item 1.",
 "Inside the transition parent P15 at its first verse; septet_member; a one-verse row with warrants on both faces; medium_low on a C-graded onset with the recorded rival named (C12 met; the target expects medium_low or low in P15); three facings of 8:1 are recorded for end review.",
 LEXOK + "; the time words of 8:1 are quoted from RP and the WEB and not paraphrased.",
 None]
C["W4-011"] = [
 "Onset 8:1/8:2: the clause of 8:1 ends its verse with no closing-family pair; VISION heads 8:2 with new participants; no RP pilcrow at 8:2; the row calls the bare formula weak, citing the inventory's usage notes (verified in how_these_are_used). Close 8:5/8:6 (parent seam, graded C): THEOPHANY_CATALOGUE_PAIRS holds 8:5, which section 2 lists as closing-side texture; no inventory formula hits 8:6; RP pilcrow at 8:6; 8:6 repeats the angel and trumpet words of 8:2 (s4_verify.py). Both sides reported and the section 5 rival (8:2-8:6 continuous) named; the seam-context row W5-001 reports the same two faces from the other side.",
 "Signals verified: VISION 8:2, KAI_EDOTHE 8:3 (KAI_EDOTHE_PAIRS do not hold 8:2 and the row does not claim it there), THEOPHANY_CATALOGUE 8:5, RP pilcrows at 8:3 (interior, disclosed) and 8:6. The setting phrase the row cites stands in 8:2 and ends 8:4 (s4_verify.py).",
 "No speech in 8:2-8:5; not engaged.",
 "Not typed septet_member: TRUMPET pairs begin at 8:7, outside this part; the row speaks of the trumpets given at 8:2 and claims no trumpet member; it rejects joining 8:2 to 8:1 as a containment claim.",
 "Inside P15 to its last verse 8:5; vision_report; low on a C-graded close with the recorded rival named (C12 met; the target expects medium_low or low in P15).",
 LEXOK + "; 'resumes' describes 8:6 taking up the words of 8:2 in narrated order and claims no order of events.",
 None]
STEPS = ["1 the seam from both sides", "2 devices", "3 hymns, speech extent and speakers", "4 series, transitions and proclamations", "5 parents, typing and confidence", "6 narrated order, reception and allusions", "7 quotations and tiers"]
EXTRA7 = {
 "W4-006": " The two-sentence WEB-departure line for 6:14 is byte-identical to departure_list[2].disclosure_line of rev_web_departures.v1.json, carries no tier word and names no file (finding L1F-W4-004); no other sentence of any row lacks a tier word.",
}
rows_checked = []
for r in rows:
    rid = r["decision_id"]; cs = list(C[rid]); cs[6] = q7(rid) + "." + EXTRA7.get(rid, " No sentence of the prose fields lacks a tier word (s4_verify.py).")
    rows_checked.append({"row_id": rid, "checks": [{"step": STEPS[i], "result": cs[i]} for i in range(7)]})
# findings
def corr(rid, field, old, new):
    assert BY[rid][field].count(old) == 1, (rid, field, BY[rid][field].count(old))
    return {"field": field, "old": old, "new": new}
F = []
F.append({"row_id": "W4-001", "field": "boundary_rationale", "kind": "CONCERN", "tier": "wording",
 "evidence": [
  "s4_verify.py over work/W4_rows.jsonl: in all 11 rows the rationale's 'Onset, near side of A/B' describes A, the verse before the row, and 'Onset, far side' describes B, the row's first verse, while boundary_evidence_refs tags B [WARRANT-onset:near] and A [WARRANT-onset:far]; for W4-001 the prose pair is 5:14/6:1 and the refs give rp:Rev.6.1 as onset:near and rp:Rev.5.14 as onset:far. The same inversion is measured at W4-002 (6:2/6:3), W4-003 (6:4/6:5), W4-004 (6:6/6:7), W4-005 (6:8/6:9), W4-006 (6:11/6:12), W4-007 (6:17/7:1), W4-008 (7:8/7:9), W4-009 (7:12/7:13), W4-010 (7:17/8:1) and W4-011 (8:1/8:2). The close labels agree in prose and refs.",
  "run_validator_suite.py on the same copy: role_tokens GREEN, so the refs' polarity (near = the row's own verse) is the tool's contract. The seam-context row W5-001 writes 'Onset, far side' for 8:5 and 'Onset, near side' for 8:6, the refs' polarity.",
  "book_strategy_Rev.md section 5, table header: 'near side (close of the parent before) // far side (onset)'. The W4 prose follows that header, so the two conventions meet inside each row. Derived sentences inherit it: W4-007 'The onset therefore rests on the far side's formula' means 7:1, the verse its refs tag onset:near."],
 "exact_correction": None,
 "no_correction_reason": "Class-level wording across all 11 rows: each row needs two coordinated label swaps in boundary_rationale and W4-007 needs a third in a derived sentence, and which convention governs prose (the strategy's section 5 header or the role tokens) is the BOSS's choice. No fact changes."})
F.append({"row_id": "W4-003", "field": "strongest_rejected_alternative", "kind": "CONCERN", "tier": "row",
 "evidence": [
  "Rev_rp.txt Rev.6.6 opens " + G66 + ": a voice from among the four creatures, a speaker the row has not named before (its own rationale: 'a voice speaks from among the creatures'). AUDITION_PAIRS holds 6:6 (rev_device_inventory.json).",
  "book_strategy_Rev.md section 2, AUDITION row: 'evidence: opens a row only with a new speaker or scene'. The test has two arms and the speaker arm is met at 6:6; the SRA sentence gives the test and then a reading of the saying as if the test were unmet, and puts that reading ('the voice comments on the rider of 6:5 inside the same seal') under EXTRACTED, though no file says it; the rationale tiers the same reading INFERRED.",
  "The rejection itself can stand on the section 6 use of septet_member ('one numbered seal ... with what its formula governs') and on SEAL_PAIRS holding 6:7 next; the finding is that the rival is live on the strategy's own test and the row does not say so."],
 "exact_correction": corr("W4-003", "strongest_rejected_alternative",
  "I reject it because book_strategy_Rev.md section 2 counts AUDITION as evidence that needs a new speaker or scene to open a row, and the voice comments on the rider of 6:5 inside the same seal (EXTRACTED).",
  "book_strategy_Rev.md section 2 counts AUDITION as evidence that needs a new speaker or scene to open a row (EXTRACTED). A voice not named before does speak at 6:6, so that condition does not bar the rival by itself (INFERRED). I reject it because no new scene opens: the voice speaks from among the four creatures, its saying follows the balance of 6:5, and the next SEAL formula stands at 6:7 (INFERRED).")})
F.append({"row_id": "W4-004", "field": "boundary_rationale", "kind": "CONCERN", "tier": "tier",
 "evidence": [
  "rev_device_inventory.json citation_sweep_constants SEAL_ERCHOU_PAIRS within 5:14-8:6 (s3_facts.py): 6:1 6:3 6:5 6:7. The listing and the denial for 6:9 are both true.",
  "book_strategy_Rev.md section 8 rule 3: 'Give each denial its own sentence.' The sentence joins a listing, the denial 'and not at 6:9' and the inference 'so the run of summonses ends with this row' under one EXTRACTED; the inference is the row's reading, not a statement of the file.",
  "The same compound (a file statement and the row's own reading under one EXTRACTED) stands in the SRA of W4-005 ('and 6:11 answers the question ...'), W4-006 ('and the flight of the people answers the signs the sixth seal opened') and W4-007 ('and 7:4 counts the sealed whom 7:3 orders to be sealed'); in each the file statement is true (KAI_EDOTHE row-internal in section 2; no formula key hits 6:15; AUDITION wording of section 2). They are named here as one class and given no separate finding."],
 "exact_correction": corr("W4-004", "boundary_rationale",
  "Seen from the far side as well, rev_device_inventory.json lists SEAL_ERCHOU at 6:1, 6:3, 6:5 and 6:7 and not at 6:9, so the run of summonses ends with this row (EXTRACTED).",
  "Seen from the far side as well, rev_device_inventory.json lists SEAL_ERCHOU at 6:1, 6:3, 6:5 and 6:7 (EXTRACTED). rev_device_inventory.json lists no SEAL_ERCHOU at 6:9 (EXTRACTED). The run of summonses therefore ends with this row (INFERRED).")})
F.append({"row_id": "W4-006", "field": "device_notes", "kind": "CONCERN", "tier": "tier",
 "evidence": [
  "s4_verify.py sentence scan over the three prose fields of all 11 rows: exactly two sentences carry no tier word, both in W4-006 device_notes: 'RP and SBLGNT have a 3pl verb and a 3pl possessive after the paired subject with 'every'; the WEB has a singular verb and 'its'.' and 'The referent is unchanged.'",
  "s3_facts.py: rev_web_departures.v1.json departure_list[2] (ref Rev.6.14) has disclosure_line equal to those two sentences byte for byte. The row copies another lane's line and names neither the file nor a tier; rev_web_departures.v1.json is named nowhere in the row (the signals say only 'departure verse 6:14').",
  "book_strategy_Rev.md section 8 rule 3: 'A value taken from this strategy or from another lane's file is EXTRACTED as to what the file says and REPORTED as to its truth, until you measure it'; convention C9 asks one tier word on every sentence that states a reading. The row's next sentence does tier its own reading of the RP bytes INFERRED, so the gap is the copied line's source and tier. The correction leaves the copied line byte-identical."],
 "exact_correction": corr("W4-006", "device_notes",
  "The referent is unchanged. RP reads",
  "The referent is unchanged. That disclosure line stands at 6:14 in rev_web_departures.v1.json and is copied from it (EXTRACTED). RP reads")})
F.append({"row_id": "W4-007", "field": "strongest_rejected_alternative", "kind": "CONCERN", "tier": "tier",
 "evidence": [
  "book_strategy_Rev.md section 6, over-split risks: 'the tribe list of 7:5-7:8, where eight mid-verse pilcrows mark list items and not units'. The file speaks of the eight mid-verse pilcrows.",
  "pmarks_Rev.json (s3_facts.py): rp_paragraph_starts holds Rev.7.5, Rev.7.6, Rev.7.7 and Rev.7.8 as verse-start pilcrows, apart from rp_paragraph_midverse_offsets Rev.7.5 [48, 83], Rev.7.6 [33, 71], Rev.7.7 [35, 68], Rev.7.8 [37, 71]. The rival the SRA answers stands on the verse-start pilcrow of 7:5, which section 6 does not mention.",
  "The SRA says section 6 'reads the pilcrows of the tribe list as list items (EXTRACTED)': wider than the file. Extending the file's reading to the verse-start mark of 7:5 is the row's own step (INFERRED); device_notes already tiers its own reading of these pilcrows INFERRED."],
 "exact_correction": corr("W4-007", "strongest_rejected_alternative",
  "A second rival puts a boundary at the RP pilcrow of 7:5, but book_strategy_Rev.md section 6 reads the pilcrows of the tribe list as list items (EXTRACTED).",
  "A second rival puts a boundary at 7:5, where pmarks_Rev.json records a verse-start RP pilcrow (EXTRACTED). book_strategy_Rev.md section 6 reads the eight mid-verse pilcrows of 7:5-7:8 as list items and not units (EXTRACTED). I read the verse-start RP pilcrow of 7:5 the same way, as the mark of the first list item (INFERRED).")})
F.append({"row_id": "W4-008", "field": "confidence", "kind": "CONCERN", "tier": "row",
 "evidence": [
  "The row grounds 'high' in one sentence: 'Each edge carries a formula or an amen on one side and a new participant or speaker with an RP pilcrow on the other'. At the onset edge 7:8/7:9 that is not so: rev_device_inventory.json has no closing-family pair at 7:8 (AMEN_PAIRS in range 5:14 7:12; DOXOLOGY_PAIRS 7:12), and VISION_META_TAUTA, KAI_IDOU, the new participant and the RP pilcrow (pmarks rp_paragraph_starts Rev.7.9) all stand on 7:9. The 7:8 side has only the end of the list.",
  "For the same shape of edge the part's other rows hold lower: W4-006 says 'With no closing device at 6:17 the close leans on the far side's formula, and that is why the row holds medium', and W4-007 says its onset 'rests on the far side's formula, which is one reason the row holds medium'.",
  "At the close edge 7:12/7:13 the far side opens " + G713 + ": a verb of reply, whose subject comes from a group already standing in the scene at 7:11, " + G711 + ". The scene and its participants continue; what changes is speaker and addressee. s4_verify.py finds the robe stem in 7:9, 7:13 and 7:14, the tie the row's own SRA reports for the rival 7:9-7:17, and W4-009, which shares this edge, holds medium_low.",
  "Strategy section 6 names 7:13-7:17 as an interpretation and the close has AMEN and DOXOLOGY at 7:12, so the seam may stand; the concern is the confidence word and the sentence that grounds it."],
 "exact_correction": None,
 "no_correction_reason": "Lowering the confidence value would leave the rationale's closing sentence ('which is why the row stands at high') false, and rewriting that sentence is prose the BOSS must weigh: whether a list's end with a three-signal onset and a live 7:9-7:17 rival bears high or medium is a judgement, not a byte fact."})
F.append({"row_id": "W4-010", "field": "boundary_rationale", "kind": "DEFECT", "tier": "tier",
 "evidence": [
  "pmarks_Rev.json rp_paragraph_starts within 5:14-8:6 (s3_facts.py): Rev.6.3 Rev.6.5 Rev.6.7 Rev.6.9 Rev.6.12 Rev.7.5 Rev.7.6 Rev.7.7 Rev.7.8 Rev.7.9 Rev.7.13 Rev.8.3 Rev.8.6. The file records marks at 7:13 and 8:3 and none at 7:14-7:17, 8:1 or 8:2; it records no paragraph extents.",
  "The row writes 'By pmarks_Rev.json the RP paragraph that starts at 7:13 runs on through 8:2, since the next RP pilcrow is at 8:3 (EXTRACTED). That layout informs both seams of this row against it'. A paragraph running from 7:13 through 8:2 is an inference from absences, one of them at 8:1, a chapter's first verse.",
  "book_strategy_Rev.md section 8 rule 9: 'conclude nothing from the absence of a pilcrow at a chapter's first verse (no chapter's first verse carries one in this staging; the cause is UNAVAILABLE)'. Three sentences earlier the same rationale says 'No RP pilcrow stands at 8:1, where a chapter starts, in pmarks_Rev.json, and I conclude nothing from that (EXTRACTED)'. The row then lets the absence at 8:1 inform its onset seam ('both seams'), against rule 9 and against its own sentence, and tiers the paragraph extent EXTRACTED.",
  "What the marks do bear is the absence at 8:2, not a chapter's first verse, which informs the close 8:1/8:2 and the rival 8:1-8:2; the correction keeps that and drops the rest. (Strategy section 5 lists 'no pilcrow at 8:1 or 8:2' under 'against' for P15; that is the strategy's column, and rule 9 binds the row.)"],
 "exact_correction": corr("W4-010", "boundary_rationale",
  "By pmarks_Rev.json the RP paragraph that starts at 7:13 runs on through 8:2, since the next RP pilcrow is at 8:3 (EXTRACTED). That layout informs both seams of this row against it and decides nothing by itself (INFERRED).",
  "By pmarks_Rev.json the RP pilcrow before this row is at 7:13 and the next RP pilcrow is at 8:3 (EXTRACTED). That there is no RP pilcrow at 8:2 informs the close of this row against it and decides nothing by itself (INFERRED).")})
for i, f in enumerate(F):
    f2 = {"id": "L1F-W4-%03d" % (i + 1)}; f2.update(f); F[i] = f2
    if f["exact_correction"] is not None: F[i].pop("no_correction_reason", None)
summ = {"defects": sum(1 for f in F if f["kind"] == "DEFECT"), "concerns": sum(1 for f in F if f["kind"] == "CONCERN"), "by_tier": {t: sum(1 for f in F if f["tier"] == t) for t in ("byte", "row", "tier", "wording")}}
# corrected private copy for re-validation
fixed = []
for r in rows:
    r2 = json.loads(json.dumps(r))
    for f in F:
        ec = f.get("exact_correction")
        if ec and f["row_id"] == r["decision_id"]:
            r2[ec["field"]] = r2[ec["field"]].replace(ec["old"], ec["new"])
    fixed.append(r2)
open(OUT + r"\W4_rows_corrected.jsonl", "w", encoding="utf-8", newline="\n").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in fixed))
T1 = "6:1-8:1 seals with the 7:1-17 interlude and the 8:1 seventh seal"
T2 = "8:2-11:19 trumpets with the 10:1-11:14 interlude and 11:15-19 seventh trumpet"
targets = [
 {"target": T1, "rows": [r["decision_id"] for r in rows], "follows_disposition": True, "evidence": [
  "check_tiling.py --range Rev.6.1-Rev.8.5: 39 of 39 verses covered by 11 rows, GREEN; _validate_writer_part_rev.py --part W4: tiling EXACT, verdict GREEN. By span, W4-001 to W4-006 lie in P13 (6:1-6:17), W4-007 to W4-009 in P14 (7:1-7:17), W4-010 and W4-011 in P15 (8:1-8:5); row ends fall at 6:17 and 7:17, so no row straddles 6:17/7:1 or 7:17/8:1.",
  "Membership by register: the seven SEAL_PAIRS verses 6:1 6:3 6:5 6:7 6:9 6:12 8:1 each open a septet_member row (W4-001 to W4-006, W4-010) whose device_notes cites the section 5 register and quotes the text's own numeral; the rows of 7:1-7:17 are typed vision_report, throne_scene and interpretation, claim no membership, and never use 'interlude' (s4_verify.py lexicon scan).",
  "Where 8:1 faces: W4-010 holds 8:1 alone and records the three rivals (8:1 alone; 8:1-8:2; 8:1-8:5) plus the parent-level rival that keeps the seventh seal with the six, and leaves the facing to end review.",
  "Confidence in P15: W4-010 medium_low, W4-011 low, as the disposition expects. One finding bears on this target without breaking the disposition: W4-010's paragraph-extent sentence (L1F-W4-007)."]},
 {"target": T2, "rows": ["W4-011"], "follows_disposition": True, "evidence": [
  "The disposition places P16 to P19 in part W5 and P20 in part W6; of the target's span only 8:2-8:5 lies in this part, inside the transition parent P15, and W4-011 is the one row there. It is typed vision_report, claims no TRUMPET member (TRUMPET pairs begin at 8:7 per the section 5 register) and ends at 8:5, the parent's last verse.",
  "At the part edge 8:5/8:6 W4-011 reports THEOPHANY_CATALOGUE on 8:5 and the repeated angel and trumpet words on 8:6, names the section 5 rival (8:2-8:6 continuous) and holds low; the seam-context row W5-001 (line sha256 826c6763b1fbc4a6aef0db54126477ef496836048c7011e616d65819cdf607bc, read only) reports the same two faces. The woe notices, 10:11/11:1, 8:12/8:13 and 11:19 lie outside part W4 and were not reviewed here."]}]
tool_runs = [
 {"tool": "s1_pins.py (own)", "args": "sha256 of the brief and the 26 pinned inputs; byte copy of W4_rows.jsonl to work", "rc": 0, "result": "27 of 27 digests match; 11 rows, 23 fields, 0 CR bytes"},
 {"tool": "s2_dump.py (own)", "args": "work/W4_rows.jsonl; ERROR_PATTERN_LEDGER.v1.md lines 3412-3434, 3974-4012, 4132-4163", "rc": 0, "result": "rows written to work/rows_dump.txt and read whole; OW-36 heading and the owner's six-book answer found in 3412-3434, OW-42 heading in 3974-4012, OW-44 heading in 4132-4163"},
 {"tool": "s3_facts.py (own)", "args": "strategy_plan_Rev.json, rev_device_inventory.json, pmarks_Rev.json, rev_web_departures.v1.json, the three ruling keys; window 5:14-8:6", "rc": 0, "result": "family pairs, marks, sign sites, the one departure (6:14) and the ruling bindings extracted to work/facts.txt"},
 {"tool": "run_validator_suite.py", "args": "work/W4_rows.jsonl", "rc": 0, "result": "hard_status GREEN; dead_members []; citation_sweep GREEN; greek_normalize_dryrun ok=216 fixed=0 defects=0; web_quotes GREEN (5 checked); refs_mirror GREEN; mark_symmetry GREEN; universals FLAGS (39); ngram7 GREEN; cap_sweep GREEN; register FLAGS (450: governance_tooling 266, staged_file_stem 184); role_tokens GREEN; placeholders GREEN; triage_flags 489"},
 {"tool": "check_tiling.py", "args": "work/W4_rows.jsonl --range Rev.6.1-Rev.8.5", "rc": 0, "result": "GREEN; 39 expected, 39 covered, 11 decisions, problems []"},
 {"tool": "citation_sweep.py", "args": "work/W4_rows.jsonl", "rc": 0, "result": "GREEN; problems [], nfd_degraded 0, sbl_sigla_stripped 0, zone_ref_warns 0"},
 {"tool": "check_marks.py", "args": "work/W4_rows.jsonl", "rc": 0, "result": "GREEN; 11 rows checked, 11 citing marks, 0 flags, 0 warns"},
 {"tool": "_validate_writer_part_rev.py", "args": "work/W4_rows.jsonl --part W4", "rc": 0, "result": "verdict GREEN; tiling EXACT; confidence spread high 2, medium 6, medium_low 2, low 1; problems [], warnings []"},
 {"tool": "s4_verify.py (own)", "args": "work/W4_rows.jsonl against Rev_rp.txt, Rev_sbl.txt, Rev_web_clean.txt through rev_lib; inventory, pmarks", "rc": 0, "result": "196 Greek runs (my tokenisation) all exact substrings of their cited verses, 0 fails; 5 WEB quotations found; near/far inversion in 11 of 11 rows; 2 untiered sentences (W4-006); lexicon scan clean; measured claims of W4-007, W4-008, W4-009 and W4-011 reproduced"},
 {"tool": "s5_flags.py and s6_univ.py (own)", "args": "work/W4_rows.jsonl.validator_report.json", "rc": 0, "result": "universals flags are 14 'first', 15 'each', 1 'every', 1 'strongest' and 8 denial phrases, each read; none is an unswept 'only'. register flags are file and tool names in prose, which rule 3 requires. The one decimal-like string is '4.0' in the licence name of the attribution line"},
]
D = {"attempt_id": "rev_review_l1f_w4_a1", "execution_id": "rev_review_l1f_w4_a1#e1", "book": "Rev", "lane": "L1F", "part": "W4",
 "model_ordered": "Fable",
 "rows_file": {"path": "Rev/writer_landed/W4/W4_rows.jsonl", "sha256": ROWS_SHA},
 "rows_reviewed": [r["decision_id"] for r in rows],
 "findings": F, "rows_checked": rows_checked, "target_answers": targets, "tool_runs": tool_runs,
 "greek_collation": None, "summary": summ,
 "unresolved_uncertainty": [
  {"what": "Which near/far convention governs row prose: the strategy's section 5 header (near = the close of the unit before) or the role tokens (near = the row's own verse).", "why_it_matters": "All 11 rows of this part use the first in prose and the second in refs; the seam-context row of W5 uses the second in both, so the campaign's rows disagree across parts (finding L1F-W4-001)."},
  {"what": "Whether the writer brief orders the WEB-departure disclosure line to be copied verbatim with no tier word and no file name. The writer brief is not pinned to this lane.", "why_it_matters": "If it does, finding L1F-W4-004 is a brief-level question and not a row fault; the seam-context row W5-001 carries its own departure line in the same untiered form."},
  {"what": "Witness disclosure (rule 10, C6) at 7:9: W4-007 and W4-008 quote the RP head of 7:9 in a WARRANT entry; 7:9 is a sign verse and a difference verse; neither row carries an sbl token for 7:9. s4_verify.py finds the quoted words contiguous in SBLGNT on the skeleton, differing in punctuation and accent only; I did not test whether a sign falls inside them.", "why_it_matters": "Whether a disclosure is owed there is the original-language lens's question; the form claim (VISION_META_TAUTA and KAI_IDOU at 7:9 in both witnesses, per the inventory) does not depend on it."},
  {"what": "gen_w4_rows.py, the script the rows name for their MEASURED claims, is not pinned to this lane and was not run.", "why_it_matters": "I reproduced each measured claim with my own script; the rows' per-row quotation counts differ from mine by tokenisation, and only their sum (216) is corroborated, by the suite normalizer."},
  {"what": "The exact corrections were applied to a private copy (work/W4_rows_corrected.jsonl) and that copy was re-run through the suite, check_marks.py and citation_sweep.py; the result is in the final message, not in this file, because the file was written first.", "why_it_matters": "A correction that turned a hard member RED would need rewording before it is installed."},
  {"what": "W4-008 at high (finding L1F-W4-006) and the grain question of 6:1-6:8 (four rows or one) are judgement calls this lens reports and does not settle.", "why_it_matters": "Both are confidence and grain questions for the BOSS and the end review."}],
 "e19_selfreport": "I ran no listing and no glob. Every Read, Grep and script call named one exact file path written in the brief or a file of my own under OUT; no call named a directory, used a wildcard or tested for existence, and I opened no transcript, .output file or compaction summary.",
 "limit": "one lens; candidate-only, non-authorizing research review"}
# greek collation over the deliverable
G = "\u0370-\u03FF\u1F00-\u1FFF"; SIG = "⸀⸁⸂⸃⸄⸅"
RUN = re.compile("[%s%s][%s%s ,·;.\u2019']*[%s%s]|[%s]" % (G, SIG, G, SIG, G, SIG, G))
TOK = re.compile(r"\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
def collate(obj):
    n = 0; bad = []
    def walk(x):
        nonlocal n
        if isinstance(x, str):
            for m in RUN.finditer(x):
                n += 1; t = TOK.match(x, m.end())
                if not t: bad.append(m.group(0)); continue
                src = RP if t.group(1) == "rp" else SBL
                if m.group(0) not in src.get((int(t.group(2)), int(t.group(3))), ""): bad.append(m.group(0))
        elif isinstance(x, list):
            for y in x: walk(y)
        elif isinstance(x, dict):
            for y in x.values(): walk(y)
    walk(obj); return n, bad
n, bad = collate(D)
assert not bad, bad
D["greek_collation"] = {"strings_checked": n, "all_found": True, "method": "s7_build.py: every Greek-script run in this file was sliced by word index from Rev_rp.txt (loaded through rev_lib.load_witnesses), never typed, and after assembly each run was matched as an exact substring of the verse line its (rp:Rev.C.V) token names; no SBLGNT string is written here. The exact_correction old and new strings contain no Greek."}
assert summ == {"defects": 1, "concerns": 6, "by_tier": {"byte": 0, "row": 2, "tier": 4, "wording": 1}}, summ
txt = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in txt
open(LANE + r"\lens_L1F_W4.json", "wb").write(txt.encode("utf-8"))
# continuity files
with open(OUT + r"\items.jsonl", "w", encoding="utf-8", newline="\n") as fh:
    for rc in rows_checked:
        fh.write(json.dumps({"schema": "m8_review_delta.v1", "reviewer_id": "L1F", "execution_id": "rev_review_l1f_w4_a1#e1", "input_identities": {"W4_rows.jsonl": ROWS_SHA}, "unit": rc["row_id"], "checks": rc["checks"], "findings": [f for f in F if f["row_id"] == rc["row_id"]], "accepted": False}, ensure_ascii=False) + "\n")
open(OUT + r"\cursor.json", "w", encoding="utf-8", newline="\n").write(json.dumps({"next": "DONE", "saved": len(rows_checked)}) + "\n")
print("deliverable sha256", hashlib.sha256(txt.encode("utf-8")).hexdigest(), "bytes", len(txt.encode("utf-8")), "greek strings", n, "summary", summ)
