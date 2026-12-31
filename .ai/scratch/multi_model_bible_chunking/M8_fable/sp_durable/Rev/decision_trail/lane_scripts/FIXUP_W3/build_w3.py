"""build_w3.py: carries out FX-W3-01..10 on a copy of the landed rows. Every Greek string is sliced by word index."""
import json, re, hashlib, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W3"
W = OUT + r"\work"
def load(fn):
    d = {}
    for l in open(SP + "\\" + fn, encoding="utf-8"):
        if "\t" in l:
            k, t = l.rstrip("\n").split("\t", 1); d[k] = t
    return d
import sys
sys.path.insert(0, SP + "\\tools")
import rev_lib
RP, SBL = load("Rev_rp.txt"), load("Rev_sbl.txt")
WEB = {"Rev.%d.%d" % k: t for k, t in rev_lib.load_web_clean().items()}
pm = json.load(open(SP + r"\pmarks_Rev.json", encoding="utf-8"))
def cut(T, v, i, j):
    s = " ".join(T["Rev." + v].split(" ")[i:j + 1]).rstrip(",.;\u00b7\u0387 ")
    assert s and s in T["Rev." + v], (v, i, j)
    return s
rp = lambda v, i, j: cut(RP, v, i, j)
sb = lambda v, i, j: cut(SBL, v, i, j)
R = lambda v, i, j: rp(v, i, j) + " (rp:Rev.%s)" % v
S = lambda v, i, j: sb(v, i, j) + " (sbl:Rev.%s)" % v

raw = open(W + r"\landed_copy.jsonl", encoding="utf-8", newline="").read()
lines = raw.split("\n")[:-1]
old = [json.loads(l) for l in lines]
assert all(json.dumps(r, ensure_ascii=False) == l for r, l in zip(old, lines)), "serialization differs"
A, B, C, D = [json.loads(l) for l in lines]
BS = "book_strategy_Rev.md"

# ---------------------------------------------------------------- merged row
m = json.loads(lines[0])
m["span"] = "Rev.4.1-Rev.4.11"
m["boundary_rationale"] = " ".join([
 f"Onset, near side (4:1): the VISION_META_TAUTA formula {R('4.1',0,2)} stands at the head of the verse (EXTRACTED) per rev_device_inventory.json, and 4:1 is in the cal_no_onset list of strategy_plan_Rev.json (EXTRACTED).",
 f"A new place is named, {R('4.1',5,5)} in heaven, and a voice summons the seer, {R('4.1',23,24)} (EXTRACTED) from Rev_rp.txt.",
 f"Onset, far side (3:22): the HEARING formula {R('3.22',0,3)} stands in the verse per rev_device_inventory.json, and {BS} §5 reads it as the end of the seventh proclamation (EXTRACTED).",
 f"In {BS} §5 the parent seam 3:22/4:1 is graded A (EXTRACTED).",
 f"Against the onset: the text calls the voice {R('4.1',11,16)} (EXTRACTED) from Rev_rp.txt, and {BS} §5 records that the voice of 1:10 returns in 4:1 (REPORTED).",
 f"Interior, 4:2: EN_PNEUMATI stands in the verse, {R('4.2',2,4)}, and opens nothing by itself, as the cal_no_onset entry of strategy_plan_Rev.json states (EXTRACTED).",
 f"The word {R('4.2',1,1)} stands there in both witnesses, in SBLGNT with a sign, {S('4.2',0,0)} (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt.",
 "As an adverb it binds 4:2 to the summons of 4:1 (INFERRED).",
 f"Interior, 4:8: the words that {R('4.8',23,23)} introduces stand from {R('4.8',24,26)} to {R('4.8',32,39)} at the end of the verse (EXTRACTED) from Rev_rp.txt.",
 f"Interior, 4:9-4:10: {R('4.9',0,2)} stands at the head of 4:9, where SBLGNT reads {S('4.9',0,2)} (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt.",
 f"It is read as a temporal clause that has the creatures of 4:8 for its subject, {R('4.9',3,4)}, and its main verbs in 4:10 (INFERRED).",
 f"In 4:10 the elders are a new subject, {R('4.10',0,4)}, and their response, a response by another group under §8 rule 6, ends the speech of 4:8 (INFERRED).",
 "The main verbs of 4:10 are read as futures, and the words of §8 rule 6 do not settle whether such a future counts as its narrative verb with a new subject, so the end of that speech rests here on the response by another group (INFERRED).",
 f"Why one row: {BS} §6 makes a hymn a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it, and otherwise leaves it in the row of the scene it answers (EXTRACTED).",
 f"Ruling 3 of {BS} §2 likewise keeps a hymn, with its speech-introduction verse, in the row of the scene it answers (EXTRACTED).",
 "No legein form stands in 4:9 in either witness (MEASURED) by measure_w3.py on Rev_rp.txt and Rev_sbl.txt.",
 "One stands in 4:10, at the end of the verse, in both witnesses (MEASURED) by measure_w3.py on the same files.",
 "The introduction of the hymn of 4:11 is therefore 4:10, inside a sentence that 4:9 begins, and the hymn stays with the throne scene it answers (INFERRED).",
 "Unit statement: the row runs eleven verses, above the guidance of three to nine in §6, and it is one unit, in which the throne and those around it are described, the creatures speak and the elders respond (INFERRED).",
 f"Close, near side (4:11): the elders' words follow {R('4.10',28,28)}, with the HYMN_AXIOS formula {R('4.11',0,1)} at their head, per rev_device_inventory.json and Rev_rp.txt (EXTRACTED).",
 f"They stand as far as {R('4.11',23,30)} at the end of the verse (EXTRACTED) from Rev_rp.txt.",
 f"They address the seated one in the second person, {R('4.11',19,21)} (INFERRED).",
 f"Close, far side (5:1): the VISION formula {R('5.1',0,1)} stands at the head of the verse, with a new object, {R('5.1',10,11)} (EXTRACTED) per rev_device_inventory.json and Rev_rp.txt.",
 "The formula is read as a narrative verb in the first person, an end signal of §8 rule 6 for the elders' speech (INFERRED).",
 f"In {BS} §5 the parent seam 4:11/5:1 is graded B, with the same throne and seated figure recorded against it, and §7 leaves one scene or two to Fable (EXTRACTED).",
 f"Against the close: the seated figure continues into 5:1, {R('5.1',2,9)} (EXTRACTED) from Rev_rp.txt.",
 "Confidence is one step below medium: the onset seam is strong, but the close is a parent seam whose question of one scene or two is for Fable, and whether the elders' response with its hymn is a row of its own is a class question that stays open for the end review (INFERRED).",
])
m["boundary_evidence_refs"] = [
 A["boundary_evidence_refs"][0], A["boundary_evidence_refs"][1], A["boundary_evidence_refs"][2], A["boundary_evidence_refs"][3],
 f"rp:Rev.4.2 [QUOTE] {rp('4.2',1,1)}, the adverb both witnesses print, binds the verse to the summons before it, a reading of Rev_rp.txt (INFERRED).",
 A["boundary_evidence_refs"][5],
 f"rp:Rev.4.8 [DISCLOSURE-device] TRISAGION {rp('4.8',24,26)} and DIVINE_TITLE_HO_ON {rp('4.8',32,39)} stand in the words that {rp('4.8',23,23)} introduces, row-internal, per rev_device_inventory.json and Rev_rp.txt (EXTRACTED).",
 f"rp:Rev.4.9 [QUOTE] {rp('4.9',0,2)} stands at the head of the verse, per Rev_rp.txt (EXTRACTED).",
 f"rp:Rev.4.9 [DISCLOSURE-note] {rp('4.9',0,4)} is read as a temporal clause with the creatures of 4:8 for its subject and its main verbs in 4:10 (INFERRED).",
 A["boundary_evidence_refs"][8],
 B["boundary_evidence_refs"][4],
 f"rp:Rev.4.10 [QUOTE] {rp('4.10',0,4)} stands at the head of the verse and {rp('4.10',28,28)} at its end, per Rev_rp.txt (EXTRACTED).",
 f"rp:Rev.4.10 [DISCLOSURE-note] {rp('4.10',0,4)} is read as giving the clause begun at 4:9 a main verb with a new subject, a response by another group (INFERRED).",
 f"rp:Rev.4.11 [WARRANT-close:near] HYMN_AXIOS {rp('4.11',0,1)} opens the words of the elders, which stand as far as {rp('4.11',23,30)}, per rev_device_inventory.json and Rev_rp.txt (EXTRACTED).",
 f"rp:Rev.5.1 [WARRANT-close:far] VISION {rp('5.1',0,1)} at the head of the verse with a new object, {rp('5.1',10,11)}, per rev_device_inventory.json and Rev_rp.txt (EXTRACTED).",
 "web:Rev.4.1-Rev.4.11 [ANCHOR] the span of the row on the WEB face, per verse_inventory.json (EXTRACTED).",
]
FAM12 = "LETTER_OPENING, VISION, VISION_META_TAUTA, DEURO_DEIXO, SIGN_OPHTHE, SEAL, TRUMPET, BOWL, EPISTOLARY_FRAME, KAGO_IOANNES, LETTER_COMMISSION and TADE_LEGEI"
m["strongest_rejected_alternative"] = " ".join([
 "A seam at 4:8/4:9, with 4:1-4:8 and 4:9-4:11 as two rows (INFERRED).",
 f"For it, near side (4:8): the creatures' words end with their verse, and another group responds to them, {R('4.10',0,4)}, a signal of §8 rule 6 (INFERRED).",
 f"For it, far side (4:9): the elders' words have an introduction of their own, {R('4.10',28,28)}, and a narrative verb in the first person follows them, {R('5.1',0,1)} (INFERRED).",
 f"The verbs also turn from the present of 4:8, {R('4.8',17,22)}, to the future of 4:10, {R('4.10',11,12)}, though §8 rule 6 does not say that such a future is its narrative verb (INFERRED).",
 f"Against it, near side: the creatures of 4:8 are the subject of 4:9, {R('4.9',3,5)}, so 4:9 takes up the act of 4:8, and the elders of 4:10 are already in the scene at 4:4 (INFERRED).",
 f"Against it, far side: none of these 12 onset families, {FAM12}, has a pair in 4:2-4:11 (MEASURED) by measure_w3.py on rev_device_inventory.json.",
 "In a sweep of all 39 families, DOXOLOGY, a closing candidate, is the one family with a pair at 4:9 (MEASURED) by measure_w3.py on rev_device_inventory.json.",
 "The verse 4:9 is absent from the 67 verses_web of the cal_no_onset entry (MEASURED) by measure_w3.py on strategy_plan_Rev.json.",
 f"Under {BS} §6 a hymn is a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it, and otherwise it stays in the row of the scene it answers (EXTRACTED).",
 "The second row of this rival would open at 4:9 while the introduction stands in 4:10, so the first of the two conditions fails, and the default of §6 gives one row (INFERRED).",
 f"The like construction at 5:8, {R('5.8',0,4)}, opens no row either (INFERRED).",
 f"A second rival, 4:1 as a row alone, is rejected because the adverb {R('4.2',1,1)}, which SBLGNT prints as {S('4.2',0,0)}, binds 4:2 to 4:1 (INFERRED), and EN_PNEUMATI opens nothing by itself under strategy_plan_Rev.json (EXTRACTED).",
 f"A third rival, an opening at 4:10, is rejected because the temporal clause that {R('4.9',1,1)} opens, a word both witnesses print, has its main verbs in 4:10, so 4:9 and 4:10 are one sentence (INFERRED).",
 f"A fourth rival, 4:9-4:11 joined to 5:1, would straddle the parent seam 4:11/5:1, which a row never does under {BS} §8 rule 1 (EXTRACTED).",
])
m["literature_type_guess"] = "apocalyptic throne vision with the acclamation of the creatures and the answering hymn of the elders"
m["confidence"] = "medium_low"
m["observed_substrate_signals"] = A["observed_substrate_signals"][:8] + [
 "DOXOLOGY member at 4:9 and 4:10 (duration phrase)", "HYMN_AXIOS at 4:11", "HEARING at 3:22 (far side of the onset)", "VISION at 5:1 (far side of the close)",
 "legein form at 4:1, 4:8 and 4:10", "temporal clause at the head of 4:9 (no device)", "no RP pilcrow at 4:1-5:1", "SBLGNT signs at eight verses of the span", "WEB paragraph starts (not evidence)"]
def span4(L): return [v for v in ("4:%d" % n for n in range(1, 12)) if "Rev." + v.replace(":", ".") in L]
sites, diffs = span4(pm["sbl_variant_sites"]), span4(pm["rp_sbl_differences"])
assert len(sites) == 8
assert not [v for v in pm["rp_paragraph_starts"] + list(pm["rp_paragraph_midverse"]) if re.fullmatch(r"Rev\.4\.\d+|Rev\.5\.1", v)]
assert [v for v in pm["web_paragraph_starts"] if re.fullmatch(r"Rev\.4\.\d+|Rev\.5\.1", v)] == ["Rev.4.1", "Rev.4.2", "Rev.4.9", "Rev.5.1"]
def sent(dn, start, end):
    i = dn.index(start); j = dn.index(end, i) + len(end); assert dn.count(start) == 1; return dn[i:j]
head = A["device_notes"][:A["device_notes"].index("SBLGNT sign verses in this span")]
webq = "After these things I looked and saw a door opened in heaven"; assert webq in WEB["Rev.4.1"]
dn = head + " ".join([
 f"SBLGNT sign verses in this span: {', '.join(sites)} (EXTRACTED) from pmarks_Rev.json sbl_variant_sites.",
 f"RP/SBLGNT difference verses in this span: {', '.join(diffs)} (EXTRACTED) from pmarks_Rev.json rp_sbl_differences.",
 "At 4:1 the witnesses differ at the participle of the door, and this row quotes neither form of that word (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt.",
 "There is no SBL sign at 4:1 (EXTRACTED) in Rev_sbl.txt.",
 sent(A["device_notes"], "At 4:2 RP reads", "from Rev_rp.txt and Rev_sbl.txt."),
 sent(B["device_notes"], "At 4:11 SBLGNT reads", "from Rev_sbl.txt and Rev_rp.txt."),
 sent(B["device_notes"], "This row quotes no RP words at that site of 4:11", "from Rev_rp.txt."),
 "RP pilcrows, per pmarks_Rev.json: no RP pilcrow at 4:1, the initial verse of the row (EXTRACTED).",
 "No RP pilcrow stands at any interior verse 4:2-4:11, and no RP pilcrow stands mid-verse in the span (EXTRACTED) per pmarks_Rev.json.",
 "No RP pilcrow at 5:1, the verse after the row's end (EXTRACTED) per pmarks_Rev.json.",
 f"Since 4:1 and 5:1 each open a chapter, nothing is concluded from the absence there under §8 rule 9 of {BS} (EXTRACTED).",
 f"From the absence inside the row nothing is concluded for a seam either, since a mark informs and never decides under {BS} §2 ruling 5 (INFERRED).",
 "WEB paragraph starts at 4:1, 4:2, 4:9 and 5:1 are recorded in pmarks_Rev.json web_paragraph_starts and are not evidence (EXTRACTED).",
 f"Voices and extents under §8 rule 6: the voice of 4:1 speaks after {R('4.1',22,22)}, from {R('4.1',23,24)} on, and two ends of its words are possible (INFERRED).",
 f"One end is the close of 4:1, after {R('4.1',28,32)}, and its signal is the narrative verb in the first person that follows in 4:2, {R('4.2',2,2)} (INFERRED).",
 f"The other end is earlier in 4:1, after {R('4.1',28,30)}, and its signal is the same verb in the first person, with {R('4.1',31,32)} read as the opening of its clause (INFERRED).",
 f"As to the pointing, RP prints its full stop after {R('4.1',28,32)}, and SBLGNT prints a full stop after {S('4.1',28,30)} (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt.",
 f"SBLGNT prints no stop after {S('4.1',31,32)} at the end of its 4:1, and it opens 4:2 at {S('4.2',0,1)} without the conjunction of RP (EXTRACTED) from Rev_sbl.txt and Rev_rp.txt.",
 "An edition's punctuation is disclosed here and is no seam evidence, this row chooses neither end, and both verses lie inside it (INFERRED).",
 f"The creatures speak after {R('4.8',23,23)}, their words run to {R('4.8',32,39)} at the end of 4:8, and the elders respond in 4:10 (INFERRED).",
 f"The elders speak from {R('4.11',0,1)} to the end of 4:11, and their speech ends where {R('5.1',0,1)} opens 5:1 with a narrative verb in the first person (INFERRED).",
 f"The creatures speak of God in the third person at 4:8, and the elders address the seated one in the second person at 4:11, {R('4.11',19,21)}, a change of person and of addressee between two speeches (INFERRED).",
 "Parse labels, as ruling_PB_W3.json gives them from W3_word_study.v1.jsonl: the verb of 4:9 is an aorist subjunctive in RP (A:REV.csv, decoded by C:TEGMC) and a future indicative in SBLGNT (B:87-Re-morphgnt.txt), and the three main verbs of 4:10 are future indicatives in both witnesses (REPORTED).",
 f"The WEB face opens the row with \u201c{webq}\u201d (web:Rev.4.1), and WEB wording is a face and not evidence (EXTRACTED) from Rev_web_clean.txt.",
 f"Words-of-Jesus layer: considered, and the text gives the speaker of 4:1 no name beyond {R('4.1',11,16)}, so no words in this row are assigned to Jesus (INFERRED).",
 f"Devices weighed, per rev_device_inventory.json: VISION_META_TAUTA, VISION and KAI_IDOU at 4:1, EN_PNEUMATI and KAI_IDOU at 4:2, THEOPHANY_CATALOGUE at 4:5 with {R('4.5',5,9)}, TRISAGION, PANTOKRATOR_TITLE and DIVINE_TITLE_HO_ON at 4:8, the DOXOLOGY member {R('4.9',17,21)} at 4:9 and again at 4:10, HYMN_AXIOS at 4:11, and VISION at 5:1 across the close (EXTRACTED).",
 "Cap disclosure: the span is the whole of WEB chapter 4, 11 verses per verse_inventory.json, and a row on a whole chapter is capped below medium: TOOLKIT.md says that cap_sweep.py asks it for a confidence of medium_low or low, the Fable flag and this disclosure (EXTRACTED).",
 "That cap is a disclosure and no reason for this row or against any rival (INFERRED).",
]) + " Quotation check: @@G@@ Greek and @@E@@ WEB quotations in this row were re-checked against Rev_rp.txt, Rev_sbl.txt and Rev_web_clean.txt (MEASURED) by check_fix_w3.py."
m["device_notes"] = dn
G = "\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03\u0300-\u036f\u2019\u02bc"
QRUN = re.compile("[%s]+(?:[ ,.;\u00b7\u0387]+[%s]+)*" % (G, G))
def strs(r):
    for k, v in r.items():
        for x in (v if isinstance(v, list) else [v]):
            if isinstance(x, str): yield k, x
def counts(r): return sum(len(QRUN.findall(x)) for _, x in strs(r)), sum(len(re.findall("\u201c[^\u201d]*\u201d", x)) for _, x in strs(r))
ng, ne = counts(m)
m["device_notes"] = m["device_notes"].replace("@@G@@", str(ng)).replace("@@E@@", str(ne))

# ---------------------------------------------------------------- rewrites in the two kept rows
changes = []
def rep(row, landed, field, order, before, after, tier, ev, idx=None):
    tgt = row[field] if idx is None else row[field][idx]
    assert tgt.count(before) == 1, (landed, field, order, tgt.count(before))
    new = tgt.replace(before, after)
    if idx is None: row[field] = new
    else: row[field][idx] = new
    changes.append({"row_id": landed, "field": field, **({"entry": idx} if idx is not None else {}), "order": order, "before": before, "after": after, "tier": tier, "evidence": ev})
def repent(row, landed, order, idx, after, tier, ev): rep(row, landed, "boundary_evidence_refs", order, row["boundary_evidence_refs"][idx], after, tier, ev, idx)
bld = "build_w3.py slices by word index; check_fix_w3.py collates; "
# FX-W3-06
repent(C, "W3-003", "FX-W3-06", 7, f"rp:Rev.5.7 [QUOTE] {rp('5.7',0,3)} prints no object for its verb of taking, and the scroll, as what is taken, is read from 5:8 (INFERRED), per Rev_rp.txt.", "INFERRED", bld + "measure_w3.py: no word of Rev.5.7 begins with the stem of the scroll's noun in either witness ([] and [])")
repent(C, "W3-003", "FX-W3-06", 8, f"rp:Rev.5.8 [QUOTE] {rp('5.8',0,4)} stands at the head of the verse, and the creatures and elders {rp('5.8',13,13)}, per Rev_rp.txt (EXTRACTED). That its opening takes up the act of 5:7 is a reading (INFERRED).", "INFERRED", bld + "the same reading stands at INFERRED in this row's strongest_rejected_alternative")
repent(C, "W3-003", "FX-W3-06", 11, f"rp:Rev.5.9 [QUOTE] {rp('5.9',17,21)} is read as carrying a first person plural object (INFERRED), per Rev_rp.txt.", "INFERRED", bld + "one tier word; the label is also REPORTED in the order's fact for rp:Rev.5.9 word 21")
# FX-W3-07
line = "RP has a 3pl object pronoun and a 3pl verb where the WEB has 'us' and 'we'; SBLGNT agrees with RP in person (signs at the noun and at the verb mark other wording). Quote RP and argue from the third person."
dep = json.load(open(SP + r"\rev_web_departures.v1.json", encoding="utf-8"))
def find(o):
    if isinstance(o, dict):
        if o.get("ref") == "Rev.5.10" and "disclosure_line" in o: return o["disclosure_line"]
        o = list(o.values())
    if isinstance(o, list):
        for x in o:
            r = find(x)
            if r: return r
assert find(dep) == line
rep(C, "W3-003", "device_notes", "FX-W3-07", line, line + " Those two sentences are the disclosure line that rev_web_departures.v1.json gives for 5:10, as to the words of that file (EXTRACTED).", "EXTRACTED", "build_w3.py asserts the line equals the disclosure_line of the entry Rev.5.10 in rev_web_departures.v1.json; the line itself is kept byte for byte")
# FX-W3-08
s59 = C["device_notes"]; i = s59.index("At 5:9 RP has the first person plural object,"); j = s59.index("Rev_web_clean.txt.", i) + len("Rev_web_clean.txt.")
b59 = s59[i:j]
a59 = b59.replace("At 5:9 RP has the first person plural object, ", "At 5:9 RP reads ", 1) + " The pronoun that RP prints there is read as a first person plural object (INFERRED)."
rep(C, "W3-003", "device_notes", "FX-W3-08", b59, a59, "INFERRED", bld + "the quotations and the SBLGNT disclosure keep EXTRACTED unchanged")
# consequence of FX-W3-01 in the 5:1-5:10 row
rep(C, "W3-003", "strongest_rejected_alternative", "FX-W3-01", "is weighed in W3-004 (INFERRED)", "is weighed in W3-003 (INFERRED)", "INFERRED", "the row 5:11-5:14 is W3-003 once the rows are numbered in span order (writer brief schema; orchestrator's clarification)")
# FX-W3-09
bE = f"The elders then act with narrative verbs, RP {R('5.14',7,12)} and SBLGNT {S('5.14',6,11)} (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt."
aE = f"The same verse goes on with the elders, RP {R('5.14',7,12)} and SBLGNT {S('5.14',6,11)} (EXTRACTED) from Rev_rp.txt and Rev_sbl.txt. These are narrative verbs with a new subject, the elders (INFERRED)."
rep(D, "W3-004", "boundary_rationale", "FX-W3-09", bE, aE, "INFERRED", bld + "the two quotations keep EXTRACTED; the labels carry INFERRED")
repent(D, "W3-004", "FX-W3-09", 7, f"rp:Rev.5.14 [WARRANT-close:near] AMEN per rev_device_inventory.json, in the words {rp('5.14',0,6)} per Rev_rp.txt (EXTRACTED). The elders' verbs follow, {rp('5.14',7,12)}, per Rev_rp.txt (EXTRACTED). That these are narrative verbs with a new subject is a reading (INFERRED).", "INFERRED", bld + "measure_w3.py: the family pairs at 5:14 are ['AMEN']")
# FX-W3-10
b1 = "Against it: 5:11 carries two families at its head after a completed song, with new participants, so the device-onset rule of strategy_plan_Rev.json lets it open a row (EXTRACTED)."
b2 = "Such a row would hold the whole of chapter 5, which cap_sweep.py treats as a whole-chapter fallback unit capped below medium (EXTRACTED), so it would claim no more than this row (INFERRED)."
a1 = " ".join([
 f"The hymn rules weigh for it too: {BS} §2 ruling 3 keeps a hymn in the row of the scene it answers, with its speech-introduction verse, and §6 lets one be a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it, and otherwise leaves it in that scene's row (EXTRACTED).",
 "No legein form stands in 5:11 in either witness (MEASURED) by measure_w3.py on Rev_rp.txt and Rev_sbl.txt.",
 "So if the acclamations of 5:12 and 5:13 answer the scene of 5:1-5:10, those rules keep them in its row (INFERRED).",
 "Against it: in a sweep of all 39 families 5:11 carries VISION and AUDITION, and 5:6 carries VISION alone (MEASURED) by measure_w3.py on rev_device_inventory.json.",
 f"The device-onset rule of {BS} §2 allows a family at the head of its verse to open a row when what stands ahead of it has closed, as by a completed speech or a change of participant, and §2 lets AUDITION open one only with a new speaker or scene (EXTRACTED).",
 "At 5:11 the song of 5:9-5:10 is complete and a new group is heard, which meets those conditions, and they permit a seam and do not decide it (INFERRED).",
 "This row therefore reads 5:12 and 5:13 as answering within the scene that 5:11 opens, and it is typed throne_scene and not hymn (INFERRED).",
 f"The verse 5:6, which the row of 5:1-5:10 keeps inside it, is named as row-internal in {BS} §2 limit (a) (EXTRACTED).",
 f"That limit does not name 5:11 (EXTRACTED) in {BS}.",
 "It gives its verses as examples, so its silence on 5:11 settles nothing by itself (INFERRED).",
 "At 5:6 the question of 5:2 still waits for the song that answers it, and at 5:11 that song has been given, so the two verses are treated differently (INFERRED).",
 "Whether a response with its acclamations inside one scene is a row of its own stays a class question for Fable (INFERRED).",
])
rep(D, "W3-004", "strongest_rejected_alternative", "FX-W3-10", b1 + " " + b2, a1, "INFERRED", "book_strategy_Rev.md lines 46, 87, 93 and 229 read; measure_w3.py: fam 5:6 ['VISION'], fam 5:11 ['AUDITION','VISION'], legein 5:11 [] in both witnesses; the cap_sweep.py sentence is removed")

# ---------------------------------------------------------------- numbering in span order
new = [m, C, D]
for n, r in enumerate(new, 1):
    r["decision_id"] = "W3-%03d" % n; r["chunk_index_in_book"] = n; r["writer_decision_id"] = "W3-%d" % n
data = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in new).encode("utf-8")
assert b"\r" not in data
open(W + r"\new_rows.jsonl", "wb").write(data)
json.dump({"changes": changes, "merged_counts": [ng, ne]}, open(W + r"\part_changes.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("built", len(new), "rows", len(data), "bytes sha", hashlib.sha256(data).hexdigest()[:16], "merged quotes", ng, ne, "| kept rows quotes", counts(C), counts(D))
