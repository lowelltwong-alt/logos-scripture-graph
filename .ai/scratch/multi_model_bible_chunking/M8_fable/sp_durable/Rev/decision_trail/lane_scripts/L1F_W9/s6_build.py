import json, re, hashlib, copy
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W9"
rp = {}; sbl = {}
for d, rel in ((rp, r"\Rev\Rev_rp.txt"), (sbl, r"\Rev\Rev_sbl.txt")):
    for l in open(SP + rel, encoding="utf-8"):
        a, _, b = l.rstrip("\n").partition("\t"); d[a] = b
web = open(SP + r"\Rev\Rev_web_clean.txt", encoding="utf-8").read()
rows_bytes = open(OUT + r"\work\W9_rows.jsonl", "rb").read()
rows_sha = hashlib.sha256(rows_bytes).hexdigest()
rows = {}
for l in rows_bytes.decode("utf-8").split("\n"):
    if l.strip():
        r = json.loads(l); rows[r["decision_id"]] = r
def G(face, ref, key):
    src = rp if face == "rp" else sbl
    line = src[ref]; i = line.find(key)
    assert i >= 0, (face, ref, key)
    return line[i:i + len(key)]
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
dl = {d["ref"]: d["disclosure_line"] for d in dep["departure_list"]}
dep13 = dl["Rev.20.13"] in rows["W9-006"]["device_notes"]
dep7 = dl["Rev.21.7"] in rows["W9-008"]["device_notes"]
m = re.search(r"\[v\] 3 I heard a loud voice out of (\w+)", web)
web213 = m.group(0)[6:] if m else None
webq1 = "each one according to his works" in web
webq2 = "I will give him these things" in web
print("dep13", dep13, "dep7", dep7, "web213", web213, webq1, webq2)

F = []
def add(row, field, kind, tier, evidence, corr=None, reason=None):
    f = {"id": "L1F-W9-%03d" % (len(F) + 1), "row_id": row, "field": field, "kind": kind, "tier": tier, "evidence": evidence, "exact_correction": corr}
    if corr is None: f["no_correction_reason"] = reason
    else:
        cur = rows[row][field]
        if isinstance(cur, str): assert cur.count(corr["old"]) == 1, (row, field, cur.count(corr["old"]))
        else: assert cur == corr["old"]
    F.append(f)

# F1
add("W9-001", "boundary_rationale", "CONCERN", "row", [
 "Row W9-001 boundary_rationale states without limit that 'the verbs whose subject is the rider are present or future in form' and lists four of them.",
 "Rev_rp.txt Rev.19.15 holds " + G("rp", "Rev.19.15", "ἵνα ἐν αὐτῇ πατάξῃ τὰ ἔθνη") + ", a purpose clause whose verb has the rider as subject; W9_word_study.v1.jsonl row rp:Rev.19.15:12 gives parse_code V-AAS-3S (aorist subjunctive), tier REPORTED, src A:REV.csv (read by s4_morph.py).",
 "The same extract gives the four listed verbs and Rev.19.16 index 1 as V-PAI-3S or V-FAI-3S (REPORTED, A:REV.csv), so the statement holds for the indicative verbs only."],
 {"field": "boundary_rationale", "old": "the verbs whose subject is the rider are present or future in form", "new": "the indicative verbs whose subject is the rider are present or future in form"})
# F2
add("W9-002", "boundary_rationale", "CONCERN", "tier", [
 "Row W9-002 reads the kai eidon of 19:19 as row-internal 'because the armies it shows ... answer the summons', and closes that sentence with (MEASURED).",
 "Rev_rp.txt Rev.19.17: the summons " + G("rp", "Rev.19.17", "συνάχθητε") + " is addressed to " + G("rp", "Rev.19.17", "πᾶσιν τοῖς ὀρνέοις") + "; Rev_rp.txt Rev.19.19: " + G("rp", "Rev.19.19", "συνηγμένα") + " is said of the beast, the kings and their armies, gathered " + G("rp", "Rev.19.19", "ποιῆσαι πόλεμον") + ". The addressees of the summons and the subjects of the participle differ.",
 "s3_check.py stems (accent-stripped RP, 19:11-21:8): gather stem in 19:17, 19:19, 20:8. What is measured is the recurrence of the stem; that the armies 'answer' a summons spoken to the birds is a reading (INFERRED), and the third hit at 20:8 lies outside the row, on the side of the recorded rival 19:19-20:10."],
 {"field": "boundary_rationale", "old": "answer the summons", "new": "repeat the stem of the summons"})
# F3
add("W9-002", "device_notes", "CONCERN", "wording", [
 "pmarks_Rev.json rp_paragraph_starts in 19:9-21:10 (s3_check.py marks): Rev.19.11, Rev.19.17, Rev.19.19, Rev.20.4, Rev.20.7, Rev.20.11, Rev.21.9. Row W9-002 discloses the onset pilcrow at 19:17 and the interior pilcrow at 19:19 and concludes from both in one sentence, 'The pilcrows inform and decide nothing (INFERRED).'",
 "Strategy §8 rule 9: 'say what you conclude from each separately'. The interior pilcrow at 19:19 stands at the seam of the row's own rejected rival (two rows cut at 19:18/19:19), and the rival paragraph does not name it.",
 "Row W9-001 device_notes carries the same collective sentence for 19:11 and 19:17; there neither mark stands at a rejected interior seam."],
 {"field": "device_notes", "old": "The pilcrows inform and decide nothing (INFERRED).", "new": "The RP pilcrow at 19:17 informs the onset and decides nothing (INFERRED). The RP pilcrow at 19:19 stands where the rejected two-row rival would cut; it informs that rival and decides nothing (INFERRED)."})
# F4
add("W9-002", "strongest_rejected_alternative", "CONCERN", "row", [
 "Rev_rp.txt Rev.19.17: a speech opens with " + G("rp", "Rev.19.17", "καὶ ἔκραξεν φωνῇ μεγάλῃ, λέγων") + " and runs through Rev.19.18; Rev_rp.txt Rev.19.19 opens " + G("rp", "Rev.19.19", "Καὶ εἶδον") + ", a narrative verb in the first person, which is the first end signal of strategy §8 rule 6.",
 "Row W9-002 names no end for the angel's speech anywhere (boundary_rationale, strongest_rejected_alternative, device_notes read whole). Its rival at 19:18/19:19 is credited only with the VISION formula and new participants; the end of the speech and the RP pilcrow fall at the same verse and go unweighed.",
 "Four signals coincide at 19:19 (speech end, first-person narrative verb, VISION pair, RP pilcrow) against one stated ground for keeping the row whole; the row's medium_low rests on the C grade of 19:21/20:1, not on this interior rival."],
 None, "The remedy is a re-weighing of the rejected rival in prose (and possibly of the split itself), which the bytes do not dictate; the BOSS decides whether the row stands whole.")
# F5
add("W9-003", "boundary_rationale", "CONCERN", "row", [
 "Row W9-003: 'Against the rival, the participant of 20:1 is new to 19:11-19:21' (INFERRED); row W9-002 strongest_rejected_alternative gives the same ground ('20:1 brings a participant new to 19:11-19:21').",
 "Rev_rp.txt Rev.20.1 names him " + G("rp", "Rev.20.1", "ἄγγελον") + " with no word marking him as another; Rev_rp.txt Rev.19.17 has " + G("rp", "Rev.19.17", "ἄγγελον") + " (s3_check.py stems: angel stem in 19:17 and 20:1 inside the part).",
 "That the angel of 20:1 is not the angel of 19:17 is a reading from his place and what he holds; it is the one stated ground against the recorded rival at a C-graded parent seam, and neither row says that the noun recurs."],
 None, "The correction needs a sentence weighing the recurrence of the noun at 19:17, which is prose the bytes do not fix; confidence is already medium_low and may stand.")
# F6
old_refs = rows["W9-003"]["boundary_evidence_refs"]
new_refs = copy.deepcopy(old_refs)
idx = [i for i, e in enumerate(old_refs) if e.startswith("rp:Rev.19.11-Rev.19.18 ")]
assert len(idx) == 1 and old_refs[idx[0]].count("the parent whose participants") == 1
new_refs[idx[0]] = old_refs[idx[0]].replace("the parent whose participants", "the verses of the parent before the recorded rival's run, whose participants")
add("W9-003", "boundary_evidence_refs", "CONCERN", "wording", [
 "Row W9-003 boundary_evidence_refs[%d] is tokened rp:Rev.19.11-Rev.19.18 and annotated 'the parent whose participants the recorded rival carries on'." % idx[0],
 "strategy_plan_Rev.json parents: P32 start 19:11 end 19:21 (11 verses). 19:11-19:18 is P32 less the rival's 19:19-19:21, not the parent."],
 {"field": "boundary_evidence_refs", "old": old_refs, "new": new_refs})
# F7
add("W9-005", "boundary_rationale", "CONCERN", "row", [
 "Row W9-005: 'The onset therefore rests on the clause, the new subject and the change to future verbs'; its strongest_rejected_alternative rejects 20:4-20:10 on 'a change from the aorists of 20:4 to future verbs'.",
 "Rev_rp.txt Rev.20.6, the last verse before the onset, already holds " + G("rp", "Rev.20.6", "ἔσονται") + " and " + G("rp", "Rev.20.6", "βασιλεύσουσιν") + "; W9_word_study.v1.jsonl rows rp:Rev.20.6:20 and rp:Rev.20.6:28 give V-FDI-3P and V-FAI-3P, and rp:Rev.20.7:6 gives V-FPI-3S (each tier REPORTED, src A:REV.csv; read by s4_morph.py).",
 "The row itself quotes the future of 20:6 as its far side. The futures begin inside W9-004 at 20:6, so no change of tense falls at 20:6/20:7; the onset is left with the temporal clause, the new subject and the RP pilcrow. Row W9-004 sets the futures of 20:7 and 20:8 'beside the aorists of the onset' and likewise passes over 20:6."],
 None, "Removing the tense ground changes the weight of the onset and of the rejected 20:4-20:10 rival, and whether medium still holds is a judgment for the BOSS; no byte-fixed replacement sentence exists.")
# F8
add("W9-006", "device_notes", "CONCERN", "tier", [
 "Row W9-006 device_notes holds four sentences with no tier word (s3_check.py lex NOTIER): 'RP and SBLGNT have a 3pl possessive ... the WEB has 'each one according to his works'.', 'The referent is unchanged.', 'Found by reading (WRA1), not by rule.', 'A [fn] marker stands in the WEB verse; its text is not staged.' Strategy §8 rule 3 asks a tier word on every witness reading and mark claim.",
 "The four sentences are the disclosure_line of rev_web_departures.v1.json at Rev.20.13, byte for byte (s6_build.py: %s). 'WRA1' is a lane id of that file's read_by list, not a script, a file or a witness." % dep13,
 "The WEB words are verbatim (Rev_web_clean.txt, 20:13 line: found %s) but stand in straight single quotes with no web: ref; run_validator_suite.py web_quotes flags them a6_web_wording_without_the_convention, and universals flags the word 'each'." % webq1],
 None, "The sentences are a verbatim copy of a pinned file; whether the row or the source line should carry the tier words, and whether a lane id may stand in a row, is a convention question the bytes do not settle.")
# F9
add("W9-007", "strongest_rejected_alternative", "CONCERN", "row", [
 "Row W9-007 rejects a cut at 21:2/21:3 'because book_strategy_Rev.md lists AUDITION as an evidence family that opens a row when a new speaker or scene comes with it'. book_strategy_Rev.md line 46: AUDITION 'opens a row only with a new speaker or scene'.",
 "Rev_rp.txt Rev.21.3: " + G("rp", "Rev.21.3", "Καὶ ἤκουσα φωνῆς μεγάλης ἐκ τοῦ οὐρανοῦ, λεγούσης") + ". No speaker stands in 21:1-21:2 (no speech form there), so the voice is a new speaker and the cited condition is met on its face; the row does not say why it is not.",
 "The row's stated reason is continuity of matter, and it calls those of 21:3 'the people of the city seen in 21:2'; Rev.21.3 reads " + G("rp", "Rev.21.3", "μετὰ τῶν ἀνθρώπων") + " and names no city. The second ground (the passed-away stem in 21:1 and 21:4) is confirmed by s3_check.py stems."],
 None, "The remedy is either a restated reason for keeping 21:3-21:4 with 21:1-21:2 or a split into two rows; both are prose or span decisions for the BOSS.")
# F10
add("W9-008", "device_notes", "CONCERN", "wording", [
 "Row W9-008 device_notes holds 'Quote RP and argue from the third person.', an order addressed to a writer, and before it an untiered witness sentence, 'RP and SBLGNT have a 3sg future verb of inheriting ... the WEB has 'I will give him these things' (a 1sg subject and a 3sg object).' (s3_check.py lex NOTIER). Strategy §8 rule 3 asks a tier word on every witness reading.",
 "Both sentences are the disclosure_line of rev_web_departures.v1.json at Rev.21.7, byte for byte (s6_build.py: %s)." % dep7,
 "The WEB words are verbatim (Rev_web_clean.txt, 21:7 line: found %s) but stand in straight single quotes with no web: ref; run_validator_suite.py web_quotes flags them a6_web_wording_without_the_convention. The row does what the order asks: it quotes Rev_rp.txt Rev.21.7 " % webq2 + G("rp", "Rev.21.7", "Ὁ νικῶν κληρονομήσει ταῦτα") + " and argues from the third person."],
 None, "The text is a verbatim copy of a pinned file; dropping the order or adding tier words departs from that copy, so the convention must be ruled first.")

A = "Attribution lines of §3 stand at the end of device_notes."
def RC(rid, c): return {"row_id": rid, "checks": [{"step": s, "result": t} for s, t in zip(STEPS, c)]}
STEPS = ["1 seam from both sides", "2 devices", "3 hymns, speech extent and speakers", "4 series, transitions and proclamations", "5 parents, typing and confidence", "6 narrated order, reception and allusions", "7 quotations and tiers"]
RCS = [
RC("W9-001", [
 "Onset 19:10/19:11: far side the speech of 19:10 closed by the first-person narrative verb of 19:11; near side VISION and KAI_IDOU at the head of 19:11, which is in cal_no_onset verses_web. Close 19:16/19:17: near side the written name of 19:16, far side VISION at 19:17. Both sides are argued at both edges.",
 "VISION_PAIRS holds 19:11 and 19:17 and KAI_IDOU_PAIRS holds 19:11 (rev_device_inventory.json citation_sweep_constants); no other family has a pair in 19:12-19:16. Name stem at 19:12, 19:13, 19:16, call stem at 19:11, 19:13, seated stem at 19:11, 19:18, 19:19, 19:21 and mouth stem at 19:15, 19:21 re-measured by s3_check.py and equal to the row's lists.",
 "No hymn and no speech inside 19:11-19:16; the row is outside the rule 7 speaker spans. The end of the 19:10 speech is argued from a named rule 6 signal (first-person narrative verb at 19:11).",
 "19:11 is cited as a verse of the kai eidon run of the §5 register with the words 'not a numbered series'; no septet member or proclamation in 19:11-19:16.",
 "P32 (19:11-19:21), no straddle; vision_report is in the §6 list; seam 19:10/19:11 graded B; medium with the rival named (the parent as one row). One statement about the rider's verbs is wider than Rev.19.15 allows: finding L1F-W9-001.",
 "Lexicon scan (s3_check.py lex) finds no rule 4 word, no school or referent name and no other book's name in 19:11-19:16's row; the rider is named by the text's words.",
 "Every tagged Greek quotation is an exact substring of its verse (s3_check.py rule10, part total 173 of 173); sign verses 19:11-19:15 and difference verses 19:11-19:15 equal pmarks_Rev.json; no WEB quotation. " + A]),
RC("W9-002", [
 "Onset 19:16/19:17: far side the name of 19:16, near side VISION at 19:17 (in cal_no_onset) with a new participant and a speech form. Close 19:21/20:1: near side the birds filled at 19:21, far side VISION at 20:1; the C grade and the recorded rival 19:19-20:10 are stated.",
 "VISION_PAIRS holds 19:17, 19:19 and 20:1. Gather stem at 19:17, 19:19, 20:8, flesh stem at 19:18, 19:21 and bird stem at 19:17, 19:21 re-measured and equal. The 'answer' relation at 19:19 is carried under MEASURED: finding L1F-W9-002. The interior RP pilcrow at 19:19 is disclosed but not concluded from separately: finding L1F-W9-003.",
 "A speech opens at 19:17 with a legein participle and runs through 19:18; the row names no end signal for it, and the first-person narrative verb at 19:19 that ends it stands at the rejected rival seam: finding L1F-W9-004. Outside the rule 7 spans.",
 "19:17 and 19:19 cited as verses of the kai eidon run, 'not a numbered series'; no septet member.",
 "P32, no straddle of 19:21/20:1; vision_report in the §6 list; medium_low on the C-graded seam with its rival named, which meets C12 and the §7 expectation (book_strategy_Rev.md line 257: medium_low on both sides of 19:21/20:1).",
 "No rule 4 or rule 5 word: 'and then' at 19:20 gives the order of narration inside one verse; the beast and the false prophet are named by the text's words; no other book named.",
 "Tagged Greek all substring; sign and difference verses 19:17-19:20 equal pmarks_Rev.json; RP starts 19:17 and 19:19 and no start at 20:1 equal pmarks_Rev.json; no WEB quotation. " + A]),
RC("W9-003", [
 "Onset 19:21/20:1: far side the close of 19:21, near side VISION at 20:1 (in cal_no_onset) with the angel and the key; the C grade and both the rival's support and the ground against it are stated. Close 20:3/20:4: near side the time words of 20:3, far side VISION at 20:4.",
 "VISION_PAIRS holds 20:1 and 20:4. False-prophet stem at 19:20, 20:10, beast stem at 19:19, 19:20, 20:4, 20:10, dragon, devil and Satan stems at 20:2, 20:7, 20:10 and the thousand-years phrase at 20:2-20:7 re-measured and equal. The claim that the participant of 20:1 is new does not weigh the same noun at 19:17: finding L1F-W9-005.",
 "No speech and no hymn in 20:1-20:3; outside the rule 7 spans.",
 "20:1 cited as a verse of the kai eidon run, 'not a numbered series'; the row says the formula at 19:17, 19:19, 20:4 and 20:12 opens no parent, which the parent table bears out (P32 to P35 open at 19:11, 20:1, 20:11, 21:1).",
 "P33 (20:1-20:10), no straddle; vision_report in the §6 list; medium_low on the C-graded seam with the rival named (C12 met). One refs annotation calls 19:11-19:18 'the parent': finding L1F-W9-006.",
 "The time words of 20:2 and 20:3 are quoted from RP and not turned into an order of events; no rule 4 or rule 5 word; the dragon is named by the text's words; no other book named.",
 "Tagged Greek all substring; sign and difference verses 20:2, 20:3 equal pmarks_Rev.json; no RP start at 20:1 and an RP start at 20:4 equal pmarks_Rev.json; no WEB quotation. " + A]),
RC("W9-004", [
 "Onset 20:3/20:4: far side the time words of 20:3, near side VISION at 20:4 (in cal_no_onset) with thrones and souls and an RP start. Close 20:6/20:7: near side the beatitude and the reign phrase of 20:6, far side the temporal clause and new subject of 20:7 with an RP start.",
 "VISION_PAIRS holds 20:4 and BEATITUDE_PAIRS holds 20:6. The row's sentence that the beatitude opens no row because no speech formula heads 20:6 matches the cal_no_onset rule ('a BEATITUDE opens a row only where a speech formula heads its verse'). Thousand-years phrase at 20:2-20:6 re-measured and equal.",
 "No speech form in 20:4-20:6; the beatitude of 20:6 has no speech introduction and is kept inside the row; outside the rule 7 spans.",
 "20:4 cited as a verse of the kai eidon run, 'not a numbered series'; no septet member.",
 "P33, no straddle; vision_report in the §6 list (beatitude is a device and no unit_type, book_strategy_Rev.md line 227); medium with the rival 20:1-20:6 named. Its tense contrast for the far side passes over the futures of 20:6 (see finding L1F-W9-007 on W9-005).",
 "The time words of 20:5 and 20:7 are quoted, not paraphrased; no rule 4 or rule 5 word; no other book named.",
 "Tagged Greek all substring; sign verses 20:4, 20:5, 20:6 and difference verses 20:4, 20:5 equal pmarks_Rev.json, and 20:6 is rightly given as a sign verse without a difference (UNAVAILABLE); RP starts 20:4 and 20:7 equal; no WEB quotation. " + A]),
RC("W9-005", [
 "Onset 20:6/20:7: far side the reign phrase of 20:6, near side the temporal clause and new subject of 20:7 with an RP start; 20:7 is not in cal_no_onset and the row claims no device there. Close 20:10/20:11: near side the casting of 20:10 and its duration phrase, far side VISION at 20:11.",
 "No *_PAIRS family holds 20:7 (s3_check.py dev), as the row denies; DOXOLOGY_PAIRS holds 20:10 and the row reads it as a duration phrase that closes nothing by itself, as book_strategy_Rev.md line 190 records. The 'change to future verbs' given as onset ground does not fall at 20:6/20:7: finding L1F-W9-007.",
 "No speech form in 20:7-20:10; outside the rule 7 spans.",
 "No kai eidon verse and no septet member in 20:7-20:10; the row makes no series claim.",
 "P33, no straddle of 20:10/20:11; vision_report is the nearest §6 type although no seeing verb stands in 20:7-20:10 and 20:7-20:8 are future in form, which the row's literature_type_guess says; seam 20:10/20:11 graded B; medium with two rivals named.",
 "The clause of 20:7 is quoted as the text's own time words; no rule 4 or rule 5 word; the names of 20:8 appear only inside an RP and SBLGNT slice and no other book is named.",
 "Tagged Greek all substring; sign and difference verses 20:8, 20:9 equal pmarks_Rev.json; RP starts 20:7 and 20:11 equal; gather stem at 19:17, 19:19, 20:8 re-measured; no WEB quotation. " + A]),
RC("W9-006", [
 "Onset 20:10/20:11: far side the duration phrase of 20:10, near side VISION at 20:11 (in cal_no_onset) with the throne and an RP start. Close 20:15/21:1: near side the lake of 20:14 and 20:15, far side VISION at 21:1.",
 "VISION_PAIRS holds 20:11, 20:12 and 21:1 and DOXOLOGY_PAIRS holds 20:10. Beast, false-prophet and devil stems absent from 20:11-20:15, the judging verb at 20:12 and 20:13, and the lake stem at 19:20, 20:10, 20:14, 20:15, 21:8 re-measured and equal. 20:12 as row-internal follows book_strategy_Rev.md line 93, limit (a), which names 20:12.",
 "No speech form in 20:11-20:15; outside the rule 7 spans.",
 "20:11 and 20:12 cited as verses of the kai eidon run, 'not a numbered series'.",
 "P34 (20:11-20:15), one row, no straddle; vision_report, with throne_scene weighed and declined because §6 assigns it to P11, P12, P14, P31; a one-verse row at 20:11 is outside the candidates of book_strategy_Rev.md line 229 (8:1, 11:14, 11:19, 15:1, 22:21); seams 20:10/20:11 and 20:15/21:1 graded B; medium with the rival named.",
 "No rule 4 or rule 5 word; Death and Hades and the lake are named by the text's words; no other book named.",
 "Tagged Greek all substring; sign verses 20:11, 20:14, 20:15 and difference verses 20:11, 20:12, 20:15 equal pmarks_Rev.json; RP start at 20:11 and none at 21:1 equal. The departure sentences for 20:13 carry no tier word and a WEB quotation without the convention: finding L1F-W9-008. " + A]),
RC("W9-007", [
 "Onset 20:15/21:1: far side the lake of 20:15, near side VISION at 21:1 (in cal_no_onset) with new objects. Close 21:4/21:5: near side the last clause of 21:4, far side the speech formula with a named subject at 21:5 and the change to the speaker's own person.",
 "VISION_PAIRS holds 21:1 and AUDITION_PAIRS holds 21:3. New stem at 21:1, 21:2, 21:5 and passed-away stem at 21:1, 21:4 re-measured and equal. The second verb of seeing at 21:2 is not at the head of its verse and is no VISION pair. The rejection of the 21:2/21:3 rival cites a strategy condition that 21:3 meets on its face: finding L1F-W9-009.",
 "The speech of 21:3-21:4 begins at the legein participle of 21:3; its end is argued from two named rule 6 signals at 21:5 (a narrative verb with a new subject, a change of person). The row is not typed hymn; the voice is left unnamed, and 21:3-21:4 lies outside the rule 7 spans.",
 "21:1 is called the eighth verse of the kai eidon run, which the §5 register lists as eight verses and 'not a numbered series'.",
 "P35 (21:1-21:8), no straddle; vision_report in the §6 list with the audition disclosed as a live rival; seam 20:15/21:1 graded B; medium with two rivals named.",
 "No rule 4 or rule 5 word; the city is named by the text's words; no other book named.",
 "Tagged Greek all substring; sign verses 21:3, 21:4 and difference verses 21:1, 21:3, 21:4 equal pmarks_Rev.json; no RP start at 21:1 or 21:5 equal, and nothing is concluded from the absence at 21:1; no WEB quotation. " + A]),
RC("W9-008", [
 "Onset 21:4/21:5: far side the close of the voice's words at 21:4, near side the speech formula with a named subject at 21:5; 21:5 is not in cal_no_onset and the row claims no device onset. Close 21:8/21:9: near side the last clause of 21:8, far side a narrative verb with a new subject and DEURO_DEIXO at 21:9 with an RP start.",
 "GRAPSON_PAIRS and TRUE_WORDS_PAIRS hold 21:5, ALPHA_OMEGA_PAIRS 21:6, VICTOR_PAIRS 21:7, DEURO_DEIXO_PAIRS 21:9. TRUE_WORDS stands after the head of 21:5, so C1 does not bar the verse, and book_strategy_Rev.md line 70 reads it as row-internal, as the row says.",
 "Three speaker statements, each from the closed list of rule 7 with a quoted RP signal: the one seated on the throne (the named subject of 21:5), contested between the one seated on the throne and the angel for the write command of 21:5 (the same formula at 19:9, confirmed in Rev_rp.txt), the one seated on the throne for 21:6-21:8 (the self-naming of 21:6). The speech's end at 21:8/21:9 is argued from a narrative verb with a new subject, and the row says no amen or response stands there.",
 "No kai eidon verse and no septet member in 21:5-21:8; the VICTOR saying of 21:7 is disclosed as a device inside the speech and no proclamation claim is made.",
 "P35, no straddle of 21:8/21:9; oracle, which §6 names for 21:5-21:8; seam 21:8/21:9 graded B; medium_low, matching §7 (book_strategy_Rev.md line 268 lists 21:5-21:8), with two rivals named.",
 "No rule 4 or rule 5 word; the speaker is named by the text's words at 21:5 and identified with no person; no other book named.",
 "Tagged Greek all substring; sign and difference verses 21:5, 21:6, 21:8 equal pmarks_Rev.json; no RP start at 21:5 and an RP start at 21:9 equal; WJ_SPACE_VERSES is an empty frozenset in rev_lib.py line 122, as the row says. The departure sentences for 21:7 carry no tier word, an order to the writer and a WEB quotation without the convention: finding L1F-W9-010. " + A]),
]
ids = ["W9-%03d" % i for i in range(1, 9)]
assert [x["row_id"] for x in RCS] == ids and sorted(rows) == ids

T1 = "17:1-19:10 Babylon and the 18:9-19 dirge; 19:11-20:15 the seven 'and I saw' visions and the recapitulation question"
T2 = "21:1-22:5 new creation and city; 22:6-21 epilogue speaker frames"
T3 = "Majority-text vs NA28 readings disclosed at every affected row"
TA = [
 {"target": T1, "rows": ids[:7], "follows_disposition": True, "evidence": [
  "P32 to P35 are held in this one part: check_tiling.py GREEN, 34 of 34 verses, 8 rows, no row across 19:21/20:1, 20:10/20:11 or 20:15/21:1. P29 to P31 lie in W8 and were not read.",
  "VISION_PAIRS in 19:11-21:8 (s3_check.py dev): 19:11, 19:17, 19:19, 20:1, 20:4, 20:11, 20:12 and 21:1; each row holding one cites the kai eidon run as a list and not a numbered series, and W9-007 calls 21:1 the eighth.",
  "s3_check.py lex finds none of the rule 4 words (sequel, flashback, recapitulation, parallel account, cycle restart) and no school name in any prose field of the 8 rows; the time words of 20:2-20:7 are quoted from RP. The seam 19:21/20:1 is kept at medium_low on both sides with the rival 19:19-20:10 named, and no row decides the recapitulation question.",
  "Concerns that bear on this target without breaking the disposition: L1F-W9-002, L1F-W9-004, L1F-W9-005, L1F-W9-007."]},
 {"target": T2, "rows": ["W9-007", "W9-008"], "follows_disposition": True, "evidence": [
  "P35 is two rows, 21:1-21:4 and 21:5-21:8; P36 to P38 lie in W10 and were not read.",
  "W9-008 names each speaker from the closed list of rule 7 and quotes an RP signal for each: Rev_rp.txt Rev.21.5 " + G("rp", "Rev.21.5", "Καὶ εἶπεν ὁ καθήμενος ἐπὶ τῷ θρόνῳ") + "; Rev.21.5 " + G("rp", "Rev.21.5", "Καὶ λέγει μοι, Γράψον") + " (written contested); Rev.21.6 " + G("rp", "Rev.21.6", "Γέγονα τὸ Ἄλφα καὶ τὸ Ὦ") + ". WEB quotation marks are not used as evidence in either row.",
  "W9-007 leaves the voice of 21:3 unnamed and argues its end from signals of the Greek at 21:5. Concern L1F-W9-009 bears on the 21:2/21:3 rival, not on the speaker rule."]},
 {"target": T3, "rows": ids, "follows_disposition": True, "evidence": [
  "Each row's list of SBLGNT sign verses and of RP and SBLGNT difference verses equals pmarks_Rev.json for its span (s3_check.py marks; per-row comparison in rows_checked step 7).",
  "s3_check.py rule10: 17 RP quotations in boundary_rationale or strongest_rejected_alternative are not contiguous in SBLGNT at a difference verse, and all 17 have an sbl: slice of the same verse in the row's device_notes. The test is at verse level and on accent-stripped words; whether each slice covers the very words is the original-language lens's check.",
  "21:3, one of the readings the target names: W9-007 discloses Rev_sbl.txt Rev.21.3 " + G("sbl", "Rev.21.3", "ἐκ τοῦ ⸀θρόνου") + " against Rev_rp.txt Rev.21.3 " + G("rp", "Rev.21.3", "ἐκ τοῦ οὐρανοῦ") + ", and the second site " + G("sbl", "Rev.21.3", "⸀λαοὶ") + " against " + G("rp", "Rev.21.3", "λαὸς") + "; Rev_web_clean.txt at 21:3 reads '" + str(web213) + "', the RP reading. 1:5, 13:18, 15:3 and 22:14 lie outside this part. No row names a Nestle-Aland reading."]},
]
TOOLS = [
 {"tool": "s1_pins.py", "args": "(none)", "rc": 0, "result": "26 of 26 pinned digests matched; rows copied to work\\W9_rows.jsonl; 8 rows, 0 CR bytes"},
 {"tool": "s2_dump.py", "args": "shapes | text | rows", "rc": 0, "result": "file shapes, the three rulings' binding keys, RP 19:9-21:10 and the 8 rows written to work files and read whole. The first run printed 20.8KB to stdout and the harness saved that stdout to its own tool-results file outside OUT; rerun with output redirected into work"},
 {"tool": "s3_check.py", "args": "dev marks plan | stems web rule10 lex | morph", "rc": 0, "result": "device pairs, marks, parents, cal_no_onset, departures, 28 stem sweeps, 173 of 173 tagged Greek quotations exact substrings, 43 Greek runs in refs all found, 17 non-contiguous RP quotations all disclosed, lexicon clean, 6 untiered sentences (W9-006 four, W9-008 two)"},
 {"tool": "s4_morph.py", "args": "(none)", "rc": 0, "result": "parse_code with tier and src for RP verbs of 19:11, 19:15, 19:16, 20:6, 20:7, 21:3 from W9_word_study.v1.jsonl (2045 rows: 1798 word rows, 247 lemma rows)"},
 {"tool": "run_validator_suite.py", "args": "work\\W9_rows.jsonl", "rc": 0, "result": "hard_status GREEN; triage_flags 405 (web_quotes 5: two a6 WEB wordings at W9-006 and W9-008, three e15b Greek-in-curly-quotes at W9-008; universals 1 at W9-006; register 399: governance_tooling 247, staged_file_stem 152); citation_sweep, refs_mirror, mark_symmetry, ngram7, cap_sweep, role_tokens, placeholders GREEN; greek_normalize_dryrun ok=247 fixed=0 defects=0"},
 {"tool": "check_tiling.py", "args": "work\\W9_rows.jsonl --range Rev.19.11-Rev.21.8", "rc": 0, "result": "GREEN; 34 of 34 verses, 8 decisions, no problems"},
 {"tool": "citation_sweep.py", "args": "work\\W9_rows.jsonl", "rc": 0, "result": "GREEN; 8 rows, 0 problems, 0 nfd_degraded, 0 sbl_sigla_stripped, 0 zone_ref_warns"},
 {"tool": "check_marks.py", "args": "work\\W9_rows.jsonl", "rc": 0, "result": "GREEN; 8 rows checked, 8 citing marks, 0 flags, 0 warns"},
 {"tool": "_validate_writer_part_rev.py", "args": "work\\W9_rows.jsonl --part W9", "rc": 0, "result": "verdict GREEN; tiling EXACT; confidence medium 5, medium_low 3; unit types oracle, vision_report; 0 problems; warnings: T3B-2 decimal hand-inspect notices on seam tokens in boundary_evidence_refs (each a seam pair such as 19.21/20.1, not a decimal)"},
 {"tool": "s5_report.py", "args": "(none)", "rc": 0, "result": "summary of the suite report's triage members and of the verb parses"},
 {"tool": "s6_build.py", "args": "(none)", "rc": 0, "result": "this deliverable, items.jsonl and cursor.json; exact_correction uniqueness asserted; Greek collation run"},
]
UU = [
 {"what": "measure_w9.py, the script the rows name for every MEASURED stem claim, is not pinned to this lane and was not read.", "why_it_matters": "Each stem list was re-measured by s3_check.py on accent-stripped RP and found equal, but that the named script produced them rests on the rows' word."},
 {"what": "Whether the writer brief ordered the departure disclosure_line to be copied verbatim (findings L1F-W9-008 and L1F-W9-010), and whether the speaker signals of W9-008 were ordered into curly double quotes (three e15b triage flags).", "why_it_matters": "If ordered, the untiered sentences, the lane id, the order to the writer and the curly-quoted Greek are faults of the source line or of two conventions that collide, and not of the rows."},
 {"what": "The grammatical labels behind findings L1F-W9-001 and L1F-W9-007 come from the extract at tier REPORTED (src A:REV.csv); this lane did not raise them.", "why_it_matters": "The original-language lens owns the Greek; the two findings stand or fall with those parses."},
 {"what": "The harness saved the 20.8KB stdout of one early command to C:\\Users\\lowel\\.claude\\projects\\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\\9c1714af-600f-4fcc-bdef-ab98f3be8902\\tool-results\\b6jfdx2vc.txt. No script or tool of this lane wrote it, and this lane did not open it.", "why_it_matters": "It is a file outside OUT that exists because of this lane's command; it holds file shapes, the three rulings' binding keys and RP text of 19:9-21:10."},
 {"what": "Items were saved to work\\items.jsonl and cursor.json in one pass at the end, not after each row.", "why_it_matters": "The continuation contract asks for early writes; an interruption before the build would have left no saved unit."},
]
summ = {"defects": sum(f["kind"] == "DEFECT" for f in F), "concerns": sum(f["kind"] == "CONCERN" for f in F), "by_tier": {t: sum(f["tier"] == t for f in F) for t in ("byte", "row", "tier", "wording")}}
D = {"attempt_id": "rev_review_l1f_w9_a1", "execution_id": "rev_review_l1f_w9_a1#e1", "book": "Rev", "lane": "L1F", "part": "W9",
 "model_ordered": "Fable (the launch message: this lane runs on Fable as a blind CHECKER under OW-42)",
 "rows_file": {"path": "Rev/writer_landed/W9/W9_rows.jsonl", "sha256": rows_sha},
 "rows_reviewed": ids, "findings": F, "rows_checked": RCS, "target_answers": TA, "tool_runs": TOOLS,
 "greek_collation": None, "summary": summ, "unresolved_uncertainty": UU,
 "e19_selfreport": "I ran no listing and no glob, and no existence check or recursive search: every Read, Grep and shell command named one exact file path.",
 "limit": "one lens; candidate-only, non-authorizing research review"}
# Greek collation over every string of the deliverable
runs = []
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e05’ʼ ,·.]*[\u0370-\u03ff\u1f00-\u1fff]|[\u0370-\u03ff\u1f00-\u1fff]")
def walk(v):
    if isinstance(v, str): runs.extend(GR.findall(v))
    elif isinstance(v, list): [walk(x) for x in v]
    elif isinstance(v, dict): [walk(x) for x in v.values()]
walk(D)
lines = list(rp.values()) + list(sbl.values())
miss = [r for r in runs if not any(r in l for l in lines)]
print("greek runs", len(runs), "missing", len(miss), [x.encode("unicode_escape").decode()[:60] for x in miss[:5]])
D["greek_collation"] = {"strings_checked": len(runs), "all_found": not miss, "method": "s6_build.py: every Greek-script run in every string of this deliverable (regex over the Greek and Greek Extended blocks, SBLGNT signs kept) tested as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt; evidence slices were cut from the witness line by G(), and the old and new values of L1F-W9-006 are the row's own list, whose Greek citation_sweep.py binds at byte tier"}
assert not miss
assert summ["defects"] + summ["concerns"] == len(F)
with open(OUT + r"\work\items.jsonl", "w", encoding="utf-8", newline="\n") as fh:
    for rc in RCS:
        fh.write(json.dumps({"reviewer_id": "L1F_W9", "execution_id": D["execution_id"], "rows_sha256": rows_sha, "row_id": rc["row_id"], "checks": rc["checks"], "findings": [f for f in F if f["row_id"] == rc["row_id"]], "accepted": False}, ensure_ascii=False) + "\n")
open(OUT + r"\work\cursor.json", "w", encoding="utf-8", newline="\n").write(json.dumps({"next": "DONE", "saved": len(RCS)}) + "\n")
b = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in b
open(OUT + r"\lens_L1F_W9.json", "wb").write(b)
back = json.loads(open(OUT + r"\lens_L1F_W9.json", "rb").read().decode("utf-8"))
print("deliverable bytes", len(b), "sha256", hashlib.sha256(b).hexdigest(), "findings", len(back["findings"]), summ)
