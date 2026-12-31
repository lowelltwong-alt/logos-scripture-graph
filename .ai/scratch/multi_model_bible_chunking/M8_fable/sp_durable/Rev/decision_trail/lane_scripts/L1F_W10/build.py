import json, re, hashlib, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W10"
def tsv(p):
    d = {}
    for l in open(p, encoding="utf-8").read().split("\n"):
        if "\t" in l:
            r, t = l.split("\t", 1)
            m = re.match(r"Rev\.(\d+)\.(\d+)$", r)
            if m: d[(int(m.group(1)), int(m.group(2)))] = t
    return d
RP = tsv(SP + r"\Rev\Rev_rp.txt"); SBL = tsv(SP + r"\Rev\Rev_sbl.txt")
def w(c, v, i, j):
    s = " ".join(RP[(c, v)].split()[i:j]).rstrip(",.;\u00b7\u0387")
    assert s and s in RP[(c, v)], (c, v, i, j)
    return s
rows_bytes = open(OUT + r"\work\W10_rows.jsonl", "rb").read()
rows_sha = hashlib.sha256(rows_bytes).hexdigest()
assert rows_sha == "a0fb94f416379eb48cf863f73552ec54e6cb1d94fa4bd65ab0bedef72f95e573"
rows = {r["decision_id"]: r for r in (json.loads(l) for l in rows_bytes.decode("utf-8").splitlines() if l.strip())}
def once(rid, field, old):
    assert rows[rid][field].count(old) == 1, (rid, field, old, rows[rid][field].count(old))
    return old
def rx(rid, field, pat):
    m = re.findall(pat, rows[rid][field]); assert len(m) == 1, (rid, pat, m)
    return m[0]
G_2122_head = w(21, 22, 0, 6); G_2122_pk = w(21, 22, 11, 13)
G_2212 = w(22, 12, 0, 3); G_227 = w(22, 7, 0, 4); G_2213 = w(22, 13, 0, 6)
G_2220 = w(22, 20, 0, 4); G_2218 = w(22, 18, 0, 2); G_2221 = w(22, 21, 0, 4); G_2210 = w(22, 10, 0, 3)
F = []
def add(row_id, field, kind, tier, evidence, corr=None, why=None):
    f = {"id": "L1F-W10-%03d" % (len(F) + 1), "row_id": row_id, "field": field, "kind": kind, "tier": tier, "evidence": evidence, "exact_correction": corr}
    if corr is None: f["no_correction_reason"] = why
    F.append(f)
INV = "rev_device_inventory.json citation_sweep_constants (read by work/s4.py)"
# 1
old = rows["W10-002"]["observed_substrate_signals"]
assert old[1] == "no device family at 21:15 or 21:22"
new = [old[0], "no device family at 21:15; PANTOKRATOR_TITLE (21:22), an evidence family, on the verse after the row", old[2]]
add("W10-002", "observed_substrate_signals", "DEFECT", "byte",
    ["%s: PANTOKRATOR_TITLE_PAIRS holds [21, 22], and family_role gives PANTOKRATOR_TITLE as 'evidence'; work/s4.py printed '21:22 [PANTOKRATOR_TITLE]' and no family at 21:15." % INV,
     "Rev_rp.txt Rev.21.22 holds the title, bytes '%s'; the signal entry 'no device family at 21:15 or 21:22' is contradicted at 21:22." % G_2122_pk,
     "Row W10-003 of the same part names the family at 21:22 in its boundary_rationale and in a DISCLOSURE-device entry."],
    {"field": "observed_substrate_signals", "old": old, "new": new})
# 2
o = once("W10-002", "boundary_rationale", "Neither edge of this row carries a device family or an RP pilcrow")
add("W10-002", "boundary_rationale", "DEFECT", "byte",
    ["%s: PANTOKRATOR_TITLE_PAIRS holds [21, 22], the far-side verse of this row's close (Rev_rp.txt Rev.21.22, bytes '%s'); the sentence says neither edge carries a device family." % (INV, G_2122_pk),
     "The same inventory lists no onset_candidate or closing_candidate family at 21:14, 21:15, 21:21 or 21:22 (work/s4.py, families by verse), so the narrowed wording is what the bytes bear."],
    {"field": "boundary_rationale", "old": o, "new": "Neither edge of this row carries an onset or closing device family or an RP pilcrow"})
# 3
o = once("W10-003", "boundary_rationale", "neither edge carries a device family or a mark")
add("W10-003", "boundary_rationale", "DEFECT", "wording",
    ["Row W10-003 boundary_rationale itself states that 21:22, its first verse, carries PANTOKRATOR_TITLE (Rev_rp.txt Rev.21.22, bytes '%s'), 'an evidence family in rev_device_inventory.json'; its last sentence then says neither edge carries a device family. The two sentences of one field contradict each other." % G_2122_pk,
     "%s: [21, 22] is in PANTOKRATOR_TITLE_PAIRS (role evidence); no onset or closing family stands at 21:21, 21:22, 21:27 or 22:1." % INV],
    {"field": "boundary_rationale", "old": o, "new": "neither edge carries an onset or closing device family or a mark"})
# 4
add("W10-003", "strongest_rejected_alternative", "CONCERN", "row",
    ["The seam 21:21/21:22 is the onset of W10-003 and the close of W10-002. Neither row names the rival that there is no seam there: W10-002 weighs only a split at 21:17/21:18, and W10-003 weighs only the merge forward, 21:22-22:5 (both fields read in work/rows_dump.txt).",
     "The seam's evidence in the rows is one first-person verb under negation at the head of Rev_rp.txt Rev.21.22, bytes '%s', with no onset family (%s) and no RP pilcrow at 21:22 (pmarks_Rev.json rp_paragraph_starts in 21:9-22:5 holds only Rev.21.9; work/s4.py). The phrase at the end of those bytes refers back to the city of the verses before." % (G_2122_head, INV),
     "book_strategy_Rev.md section 6 (line 231) names the guide's acts at 21:10 and 22:1 as the turns of P36; 21:22 is neither. OW-3 asks for the seam from both sides with the rival weighed."],
    None, "Naming and weighing the no-seam rival (one row 21:15-21:27) needs new argued prose, and adopting it would merge two rows; neither is an exact replacement I can ground in the bytes.")
# 5
add("W10-007", "device_notes", "CONCERN", "row",
    ["Row W10-007 boundary_rationale keeps 22:12 in the row because 'under section 8 rule 6 a change of person inside a speech that goes on ends nothing by itself', that is, the speech opened at Rev_rp.txt Rev.22.10 ('%s') goes on. Its device_notes then name the speaker of 22:10-22:11 'contested (the angel or Jesus)' and the speaker at 22:12 'Jesus': a change of speaker, which is not a speech that goes on." % G_2210,
     "The signal given for Jesus at 22:12 is the saying '%s' (Rev_rp.txt Rev.22.12) answered at 22:20. Row W10-005 gives the same saying at Rev.22.7 ('%s') with the same 22:20 argument and writes 'contested (Jesus or the angel)'. work/s4.py: the two skeleton words of the saying stand in RP at 3:11, 22:7, 22:12 and 22:20." % (G_2212, G_227),
     "For 22:13 ('%s', Rev_rp.txt Rev.22.13) the notes record a rival speaker, God, as 'recorded, not decided', and write no speaker from the closed list of section 8 rule 7 for that verse; rule 7 writes an undecided pair as contested with its two candidates." % G_2213,
     "book_strategy_Rev.md section 7 (line 258) lists 22:6, 22:7, 22:10-22:11, 22:14-22:15 and 22:18-22:19 as contested and does not list 22:12-22:13, so the row's outcome has the strategy's support; the row's own two arguments do not agree with each other."],
    None, "The remedy is a ruling: either 22:12-22:13 is written contested (and the speech goes on), or the speaker changes at 22:12 (and the rejected split 22:11/22:12 gains a rule 6 signal). Each needs prose and possibly a span change that I cannot fix as one exact replacement.")
# 6
o = rx("W10-007", "device_notes", r"Signal: \S+ \S+ \S+ \(rp:Rev\.22\.14\), a third-person beatitude")
add("W10-007", "device_notes", "CONCERN", "wording",
    ["Row W10-007 device_notes give a verse extent for its first two speakers ('for 22:10-22:11', 'at 22:12') and none for the third, 'contested (Jesus or John)', whose signal is quoted from Rev_rp.txt Rev.22.14 only; 22:15, the last verse of the row, has no stated speaker. Section 8 rule 7 and convention C3 ask for a speaker in every row of 22:6-22:21; book_strategy_Rev.md section 7 (line 258) names 22:14-22:15 together as contested.",
     "Rev_rp.txt Rev.22.15 carries no speech formula and no first-person form at its head (bytes read by work/s4.py), so the extent 22:14-22:15 is what the row's own signal covers."],
    {"field": "device_notes", "old": o, "new": o.replace("(rp:Rev.22.14), a", "(rp:Rev.22.14) for 22:14-22:15, a")})
# 7
o = once("W10-009", "strongest_rejected_alternative", "names the one who testifies in 22:18")
add("W10-009", "strongest_rejected_alternative", "CONCERN", "row",
    ["Row W10-009 device_notes name the speaker of 22:18-22:19 'contested (Jesus or John)' on '%s' (Rev_rp.txt Rev.22.18) and the speaker of the saying in 22:20 'Jesus' on '%s' (Rev_rp.txt Rev.22.20). The rejected alternative says the participle of 22:20 'names the one who testifies in 22:18': if it does, the speaker of 22:18 is the row's Jesus and is not contested. The field asserts an identity that the row's speaker naming leaves open." % (G_2218, G_2220),
     "The boundary_rationale of the same row says only that the participle 'takes up the verb of 22:18'; work/s4.py finds the stem in 22:16, 22:18 and 22:20 within 21:9-22:21. That wording is what the bytes bear."],
    {"field": "strongest_rejected_alternative", "old": o, "new": "takes up the verb of testimony of 22:18"})
# 8
add("W10-009", "strongest_rejected_alternative", "CONCERN", "row",
    ["The rejected seam 22:19/22:20 is weighed on a change of person only. Two further signals stand at 22:20 and are not weighed against the rejection: pmarks_Rev.json rp_paragraph_starts holds Rev.22.20 (work/s4.py; the row discloses the mark in boundary_rationale and concludes nothing from it, against section 8 rule 9), and Rev_rp.txt Rev.22.20 opens with a third-person speech formula with a named subject, bytes '%s', which is the first end signal of section 8 rule 6 (a narrative verb with a new subject) for the first-person speech of 22:18-22:19." % G_2220,
     "The row is already held low, and book_strategy_Rev.md section 6 warns that a turn per RP pilcrow over-splits the epilogue; the concern is that the rival is under-stated, not that the seam is wrong."],
    None, "Weighing the mark and the rule 6 signal needs new argued prose, and adopting the rival would split the row; no exact replacement is grounded in the bytes.")
# 9
assert rows["W10-010"]["confidence"] == "medium"
add("W10-010", "confidence", "CONCERN", "row",
    ["book_strategy_Rev.md section 7 (line 258): 'Expected low for 22:6-22:7 and 22:18-22:19, medium_low elsewhere in P37 and P38'. Row W10-010 is 22:21 in P38 and carries 'medium'; the part validator's confidence_spread counts it among 2 medium rows (work/t_part.txt).",
     "The row's own boundary_rationale says a joint close with 22:20 is 'a live reading', and its speaker is INFERRED from the frame at 1:4, not from a signal in 22:21 (Rev_rp.txt Rev.22.21 opens '%s'; the amen that ends it is RP's alone, SBLGNT printing none at sbl:Rev.22.21, work/s4.py). The row does not say why it stands above the strategy's expectation." % G_2221,
     "For the higher grade: GRACE_BENEDICTION is a closing_candidate family at 22:21, an RP pilcrow stands there, and section 6 names 22:21 a one-verse candidate. The expectation is not a rule, so this is for the BOSS to weigh."],
    {"field": "confidence", "old": "medium", "new": "medium_low"})
# 10
add("W10-010", "device_notes", "CONCERN", "row",
    ["Row W10-010 device_notes write 'Speaker: John (INFERRED)' on the signal '%s' (Rev_rp.txt Rev.22.21). Those bytes are a benediction in the third person: no speech formula, no first-person form and no self-naming stands in Rev.22.21 (verse read by work/s4.py). The naming rests on the sender named at 1:4, which the row itself tiers INFERRED." % G_2221,
     "Section 8 rule 7: 'A speaker inferred from content alone is INFERRED and is written contested unless a signal of the Greek supports it.' Whether the frame's sender at 1:4 is such a signal for 22:21 is a reading the row does not argue; the closed list would otherwise require 'contested' with two candidates."],
    None, "Whether the epistolary frame counts as a rule 7 signal is a ruling; the alternative wording needs a second candidate that I cannot ground in the bytes of 22:21.")
# ---------------- rows_checked
S = ["1 seam from both sides", "2 devices", "3 hymns, speech extent and speakers", "4 series, transitions and proclamations", "5 parents, typing and confidence", "6 narrated order, reception and allusions", "7 quotations and tiers"]
LEXOK = "work/s5.py lexicon sweep: no event-order word of rule 4, no school or referent name of rule 5 and no name of another biblical book in this row; 'before' and 'after' occur only of position in the text."
def q7(n, extra=""):
    return "All %d Greek runs of this row collate byte for byte at the verse each cites (work/s4.py; 163 runs in the part, 0 misses); the row holds no WEB quotation (suite web_quotes: 0 quotes checked) and carries both attribution lines of section 3; every prose sentence but those two lines ends on a tier word (work/s5.py).%s" % (n, extra)
runs = collections.Counter(x[0] for x in json.load(open(OUT + r"\work\row_greek_runs.json", encoding="utf-8")))
C = {
 "W10-001": [
  "21:8/21:9: far side the seated one's speech ends at 21:8 with no formula after it; near side a new participant at the head of 21:9 and DEURO_DEIXO in its speech; 21:9 is in cal_no_onset verses_web (C1 holds). 21:14/21:15: close argued from both sides on a new act and object at 21:15, with no family and no RP pilcrow there; the row says the close is the weaker edge.",
  "DEURO_DEIXO at 21:9 and EN_PNEUMATI at 21:10 are in the inventory pairs; EN_PNEUMATI is used as corroboration one verse inside the row, not as an onset. The 12-word skeleton run shared by 21:9 and 17:1 re-measured: 12 (work/s4.py).",
  "No hymn row. 21:9-21:14 is outside the speaker spans of rule 7; the angel's words at 21:9 are introduced by a participle of speaking inside the verse and the row quotes them as the guide's.",
  "No septet member opens in 21:9-21:14; the seven angels and bowls of 21:9 are named by the text's words and no ordinal or series claim is made. No proclamation.",
  "Parent P36; 21:9 is P36's first verse, seam graded B in strategy section 5; unit_type vision_report is in the section 6 list; confidence medium with a device onset, a pilcrow and a weaker close: not stronger than the stated evidence. Six verses; the rivals 21:10/21:11 and 21:9-21:21 are weighed.",
  LEXOK, q7(runs["W10-001"], " The rp_sbl difference and SBL sign verse lists for 21:9-21:14 equal pmarks_Rev.json.")],
 "W10-002": [
  "21:14/21:15: both sides given (the description ends at 21:14; the guide takes a reed at 21:15). 21:21/21:22: both sides given (the street at 21:21; a first-person seeing verb under negation at 21:22). No row names the rival of no seam at 21:21/21:22 (finding 004 on W10-003).",
  "The row says no device family stands at 21:15 or 21:22. The inventory has none at 21:15 and has PANTOKRATOR_TITLE (role evidence) at 21:22: findings 001 and 002. The 'seventh' of 21:20 is rightly kept out of the series register.",
  "No hymn row; 21:15-21:21 is narration with no speech and outside the rule 7 spans.",
  "No septet member: the ordinals of 21:19-21:20 count foundation stones and the row says so with no series claim (rule 12).",
  "Parent P36; no parent seam touched; unit_type vision_report is listed; confidence medium_low with neither edge on an onset family or a pilcrow. Seven verses; the split 21:17/21:18 is weighed and rejected on stated grounds.",
  LEXOK, q7(runs["W10-002"], " The sign list (21:16, 21:18, 21:19) and difference list (21:16-21:21) equal pmarks_Rev.json; all four RP quotations at difference verses are contiguous in SBLGNT's skeleton.")],
 "W10-003": [
  "21:21/21:22: both sides given; the onset rests on the verb at the head of 21:22 alone. 21:27/22:1: both sides given; the far side is the showing verb at the head of 22:1, which stands in 2 RP verses, 21:10 and 22:1 (re-measured, work/s4.py).",
  "PANTOKRATOR_TITLE at 21:22 is in the inventory and is disclosed as evidence that marks no seam; the last sentence of the rationale then denies any device family at either edge (finding 003). The 3-word skeleton run shared by 22:5 and 21:25 re-measured: 3.",
  "No hymn row; 21:22-21:27 is first-person report with no speech; outside the rule 7 spans.",
  "No septet member, no series word, no proclamation in 21:22-21:27.",
  "Parent P36; unit_type vision_report is listed; confidence medium_low. Six verses. The rejected alternative is the merge forward (21:22-22:5); the rival of no seam at 21:21/21:22 is not named in either row (finding 004).",
  LEXOK, q7(runs["W10-003"], " The quotation of 22:5 in the rejected alternative is not contiguous in SBLGNT and the row discloses the SBLGNT wording with its sign (rule 10).")],
 "W10-004": [
  "21:27/22:1: both sides given (who may enter at 21:27; the second showing at 22:1). 22:5/22:6, a C-graded parent seam: near side the duration phrase at the end of 22:5, far side the speech formula and TRUE_WORDS at 22:6 with an RP pilcrow at 22:6; the recorded rival (the city account open to 22:9) is named and held open.",
  "DOXOLOGY at 22:5 is in the inventory pairs and is read, with strategy section 2, as a duration phrase that closes nothing alone; TRUE_WORDS at 22:6 is in the pairs. Skeleton runs re-measured: 22:9 with 19:10, 13; 22:6 with 1:1, 9 (work/s4.py).",
  "No hymn row: the phrase at the end of 22:5 stands in a prediction and no speech-introducing form precedes it. 22:1-22:5 is outside the rule 7 spans.",
  "No septet member and no proclamation; the row's last verse stands before the transition parent P37 and the row does not cross 22:5/22:6.",
  "Parent P36, last row; unit_type vision_report is listed; confidence medium_low on a C-graded seam with the rival named (C12 holds). Five verses.",
  LEXOK + " The sentence on the account 'opened at 17:1' running 'to its refusal at 19:10' describes narrated extent inside a REPORTED rival and makes no event-order claim.", q7(runs["W10-004"], " The speech formula of 22:6 is quoted from RP with SBLGNT's different verb and sign disclosed.")],
 "W10-005": [
  "22:5/22:6: both sides given; TRUE_WORDS (a closing_candidate family) follows the speech formula at 22:6, the case convention C1 excepts, and 22:6 is not in cal_no_onset (work/s4.py). 22:7/22:8: near side the BEATITUDE that ends 22:7, far side KAGO_IOANNES at the head of 22:8 with an RP pilcrow.",
  "TRUE_WORDS at 22:6; KAI_IDOU, COMING_SOON and BEATITUDE at 22:7; KAGO_IOANNES at 22:8: all in the inventory pairs as the row says. The coming saying's two skeleton words stand in 4 RP verses, 3:11, 22:7, 22:12 and 22:20 (re-measured).",
  "Two speakers, both written contested with two candidates from the closed list (the angel or Jesus at 22:6; Jesus or the angel at 22:7), each with a quoted signal that collates to RP (C3 holds). 22:7 is kept with 22:6 under rule 6 because no speech formula opens it.",
  "First row of the transition parent P37; no septet member; no proclamation.",
  "Parent P37; first verse on the C-graded seam 22:5/22:6; confidence low, as strategy section 7 expects for 22:6-22:7; unit_type epilogue_exchange is listed. Two verses; the splits 22:6/22:7 and the merge 22:6-22:9 are weighed.",
  LEXOK, q7(runs["W10-005"])],
 "W10-006": [
  "22:7/22:8: both sides given; 22:8 is in cal_no_onset verses_web (C1 holds). 22:9/22:10, a C-graded parent seam: near side the imperative that ends 22:9, far side the same three-word speech formula at 22:10 with an RP pilcrow; the recorded rival of no seam is named and answered.",
  "KAGO_IOANNES at 22:8 is in the inventory pairs; the 13-word skeleton run of 22:9 with 19:10 re-measured: 13. The speech formula's skeleton stands at 22:6, 22:9 and 22:10 among 8 RP verses (work/s4.py).",
  "Speakers: John at 22:8 on the first-person self-naming; the angel at 22:9 on the speech formula spoken to the seer before the angel named in 22:8; both from the closed list with quoted signals that collate (C3 holds).",
  "Last row of the transition parent P37; it does not cross 22:9/22:10. No septet member.",
  "Parent P37; last verse on the C-graded seam 22:9/22:10; confidence medium_low with the rival named (C12 holds); strategy section 7 expects medium_low here. unit_type epilogue_exchange is listed. Two verses.",
  LEXOK, q7(runs["W10-006"], " SBLGNT's other form of the verb of falling at 22:8 is disclosed; pmarks has no sign at 22:8 or 22:9 and a difference at 22:8, as the row says.")],
 "W10-007": [
  "22:9/22:10: both sides given (the imperative ending 22:9; the speech formula and a new command at 22:10, RP pilcrow). 22:15/22:16: both sides given (the list of those outside ends 22:15; a first-person self-naming at the head of 22:16 with a plural addressee and an RP pilcrow).",
  "COMING_SOON at 22:12, ALPHA_OMEGA at 22:13 and BEATITUDE at 22:14 are in the inventory pairs; no family at 22:10 or 22:16 in the pairs (a control key of the rom_control family mentions 22:16 and is no family pair). The four imperatives of 22:11 each closed by the same adverb: 4 counted (work/s4.py).",
  "Three speaker statements. 22:10-22:11 contested (the angel or Jesus); 22:12 Jesus; 22:14 contested (Jesus or John). The row keeps 22:12 under rule 6 as a speech that goes on while naming a new speaker there, and leaves 22:13 between Jesus and God without writing contested (finding 005); 22:15 has no stated extent (finding 006).",
  "First row of P38; no septet member; no proclamation; it does not cross 22:9/22:10.",
  "Parent P38; first verse on the C-graded seam 22:9/22:10; confidence medium_low (C12 holds; section 7 expects medium_low). unit_type epilogue_exchange is listed, though the row holds more than one speaker turn by its own naming. Six verses; the splits 22:11/22:12 and 22:13/22:14 are weighed.",
  LEXOK + " The readings of 22:14 are named only in a REPORTED metadata sentence that moves no seam.", q7(runs["W10-007"], " The RP wording of 22:14 is quoted with SBLGNT's wording and signs disclosed (rule 10); signs at 22:11-22:14 and differences at 22:12 and 22:14 equal pmarks_Rev.json.")],
 "W10-008": [
  "22:15/22:16: both sides given. 22:17/22:18: near side the invitation that ends 22:17, far side a first-person verb of testimony at the head of 22:18 with an RP pilcrow.",
  "SEAL_ERCHOU at 22:17 is in the inventory pairs (role evidence) and is listed as a signal; no family pair at 22:16, as the row says. The likeness to KAGO_IOANNES is offered as an analogy, not a device claim. The interior RP pilcrow at 22:17 is disclosed with what the row concludes from it.",
  "Speakers: Jesus at 22:16 on the first-person self-naming; the Spirit and the bride at 22:17 on a speech verb with a named subject; the rest of 22:17 contested (the Spirit and the bride or Jesus). All from the closed list with quoted signals (C3 holds). 22:17 is read as a response by another group, an end signal of rule 6.",
  "No septet member: the imperative of 22:17 belongs to the SEAL_ERCHOU evidence family and the row makes no series claim. No proclamation.",
  "Parent P38; no parent seam touched; unit_type epilogue_exchange is listed; confidence medium_low, with the stated doubt that 22:17 may answer 22:12. Two verses; the seam 22:16/22:17 is weighed.",
  LEXOK, q7(runs["W10-008"], " No sign and no difference at 22:16 or 22:17 in pmarks_Rev.json, as the row says.")],
 "W10-009": [
  "22:17/22:18: both sides given. 22:20/22:21: near side the amen and the response at the end of 22:20, far side GRACE_BENEDICTION at the head of 22:21 with an RP pilcrow.",
  "COMING_SOON, AMEN and SEAL_ERCHOU at 22:20 and GRACE_BENEDICTION at 22:21 are in the inventory pairs. The stem of testimony stands in 22:16, 22:18 and 22:20 within 21:9-22:21 (re-measured). The interior RP pilcrow at 22:20 is disclosed but nothing is concluded from it, and it bears on the rejected seam (finding 008).",
  "Speakers: 22:18-22:19 contested (Jesus or John); the saying of 22:20 Jesus, on the third-person speech formula and the vocative of the response; the amen and response contested (the hearers' response or John). All from the closed list with quoted signals. The rejected alternative says the participle of 22:20 names the testifier of 22:18, which the contested naming leaves open (finding 007).",
  "No septet member; no proclamation; 22:20 holds a closing-family member (AMEN) later in the verse and is not the row's first verse.",
  "Parent P38; no parent seam touched; confidence low, as strategy section 7 expects for 22:18-22:19; unit_type epilogue_exchange is listed. Three verses holding three speaker statements; the seam 22:19/22:20 is weighed on change of person only (finding 008).",
  LEXOK + " The use of 22:18-22:19 in arguments on the canon is named only in a REPORTED metadata sentence that moves no seam.", q7(runs["W10-009"], " The response of 22:20 is quoted from RP with SBLGNT's wording and sign disclosed.")],
 "W10-010": [
  "22:20/22:21: far side the response after the amen at 22:20, near side GRACE_BENEDICTION at the head of 22:21 with an RP pilcrow. Close: 22:21 is the last verse of chapter 22 in the WEB, RP and SBLGNT tables of rev_lib (21, 21, 21; work/s4.py).",
  "GRACE_BENEDICTION and AMEN at 22:21 are in the inventory pairs; the amen is RP's alone (SBLGNT's 22:21 prints none; verse read by work/s4.py). A one-verse row at 22:21 opening on a closing family is the case C1 tests as a close.",
  "Speaker: John, tiered INFERRED, on the grace formula and the sender named at 1:4; the verse holds no speech formula, first-person form or self-naming (finding 010).",
  "No septet member; no proclamation; the last row of the book.",
  "Parent P38; unit_type epistolary_frame, which section 6 assigns to the grace at 22:21; a one-verse row that section 6 lists as a candidate. Confidence medium, above the medium_low that section 7 expects elsewhere in P38 (finding 009). The joint close 22:20-22:21 is weighed.",
  LEXOK, q7(runs["W10-010"], " RP's 22:21 is quoted with SBLGNT's shorter wording and two signs disclosed.")],
}
rows_checked = [{"row_id": rid, "checks": [{"step": S[i], "result": C[rid][i]} for i in range(7)]} for rid in rows]
for rc in rows_checked: assert len(rc["checks"]) == 7
ids = list(rows)
targets = [
 {"target": "21:1-22:5 new creation and city; 22:6-21 epilogue speaker frames", "rows": ids, "follows_disposition": True, "evidence": [
   "check_tiling.py --range Rev.21.9-Rev.22.21 and _validate_writer_part_rev.py --part W10: GREEN, 40 of 40 verses, tiling EXACT; row edges fall on 22:5/22:6 and 22:9/22:10, so no row straddles P36/P37/P38.",
   "Rows W10-005 to W10-010 each name speakers from the closed list of rule 7 with a quoted signal that collates to Rev_rp.txt at its verse (work/s4.py: 163 runs, 0 misses); no WEB quotation mark is used as evidence (0 WEB quotations in the part).",
   "Confidence is low for W10-005 (22:6-22:7) and W10-009 (22:18-22:20), as the disposition expects.",
   "Reservations carried as findings, none of which contradicts the disposition outright: 005 and 006 (speaker naming inside W10-007), 007 and 008 (W10-009), 009 and 010 (W10-010)."]},
 {"target": "hymns as unit closers at every candidate seam; the four 'in the Spirit' markers", "rows": ["W10-001", "W10-004"], "follows_disposition": True, "evidence": [
   "EN_PNEUMATI_PAIRS holds [21, 10] (work/s4.py); W10-001 opens at 21:9, not 21:10, and uses the marker as corroboration of P36's onset in an :interior entry, opening nothing with it.",
   "No row of W10 is typed hymn (part validator unit_types_used: epilogue_exchange, epistolary_frame, vision_report); none of the hymn-family pairs falls in 21:9-22:21. The DOXOLOGY member phrase at 22:5 is read by W10-004 as a duration phrase in a prediction, with no speech-introducing form before it, and opens no parent."]},
 {"target": "Majority-text vs NA28 readings disclosed at every affected row", "rows": ids, "follows_disposition": True, "evidence": [
   "For every row the SBL sign verses and the RP/SBLGNT difference verses it lists equal pmarks_Rev.json sbl_variant_sites and rp_sbl_differences restricted to its span (work/s4.py, per-row table).",
   "Every RP quotation at a difference verse that is not contiguous in SBLGNT's skeleton (21:9, 22:5, 22:6, 22:8, 22:14, 22:20, 22:21) stands in a row that discloses SBLGNT's wording at that verse with its signs kept (work/s4.py, rule 10 table; suite sbl_sigla_stripped 0).",
   "22:14: W10-007 quotes RP and discloses SBLGNT's different wording between its two signs, and argues nothing from either. Rev_web_clean.txt Rev.22.14 reads 'Blessed are those who do his commandments', the RP reading (work/s5.py). No Nestle-Aland reading is cited by any row; rev_web_departures.v1.json has no entry in 21:9-22:21."]},
]
tool_runs = [
 {"tool": "work/s1.py", "args": "sum", "rc": 0, "result": "25 of 25 pinned inputs hashed and matched; rows copied to work/W10_rows.jsonl (0 CR bytes, 10 rows, 23 fields)"},
 {"tool": "work/s2.py", "args": "", "rc": 0, "result": "wrote work/rows_dump.txt; all 10 rows read whole"},
 {"tool": "work/s3.py", "args": "", "rc": 0, "result": "shapes of the inventory, marks, plan, departures; T1B writer_brief_rules (7), T3B writer_brief_bindings (7), FXB writer_brief_bindings (5); TOOLKIT and strategy heading lines"},
 {"tool": "work/s4.py", "args": "", "rc": 1, "result": "all measurement sections printed (163 Greek runs, 0 not found at the cited verse; families, marks, sign and difference lists per row; skeleton runs 12, 13, 9, 3, 6; verse sweeps), then stopped on a KeyError at its WEB line because my own TSV reader does not fit Rev_web_clean.txt; the WEB and lexicon part was re-run in s5.py through rev_lib.load_web_clean"},
 {"tool": "work/s5.py", "args": "", "rc": 0, "result": "WEB 404 verses, 22:14 and 22:21 read; lexicon sweep: no banned word; the only dotted digit pair is the licence version in the attribution line; 0 quotation marks in prose; 20 sentences without a closing tier word, all of them the two attribution lines in 10 rows"},
 {"tool": "run_validator_suite.py", "args": "work/W10_rows.jsonl", "rc": 0, "result": "hard_status GREEN, dead_members []; triage_flags 385 (register 366: governance_tooling 200, staged_file_stem 145, strategy_citation 21; universals 19; refs_mirror worklist 15, reconciled); citation_sweep GREEN; greek_normalize_dryrun ok=175 fixed=0 defects=0; web_quotes GREEN with 0 quotes; mark_symmetry, ngram7, cap_sweep, role_tokens, placeholders GREEN"},
 {"tool": "check_tiling.py", "args": "work/W10_rows.jsonl --range Rev.21.9-Rev.22.21", "rc": 0, "result": "GREEN, 40 of 40 verses, 10 decisions, 0 problems"},
 {"tool": "citation_sweep.py", "args": "work/W10_rows.jsonl", "rc": 0, "result": "GREEN, 0 problems, nfd_degraded 0, sbl_sigla_stripped 0"},
 {"tool": "check_marks.py", "args": "work/W10_rows.jsonl", "rc": 0, "result": "GREEN, 10 rows checked, 10 citing marks, 0 flags, 0 warns"},
 {"tool": "_validate_writer_part_rev.py", "args": "work/W10_rows.jsonl --part W10", "rc": 0, "result": "GREEN, tiling EXACT 40/40, confidence_spread low 2, medium_low 6, medium 2, high 0; 0 problems, 0 warnings"},
 {"tool": "work/s6.py and work/s7.py", "args": "", "rc": 0, "result": "read-outs of the suite report written beside my private copy; no new measurement"},
 {"tool": "work/build.py", "args": "", "rc": 0, "result": "wrote this deliverable, work/items.jsonl and work/cursor.json; asserted every exact_correction old value against the rows and collated every Greek run of the deliverable"},
]
unres = [
 {"what": "sweep.py was not run; my own scripts did the byte, skeleton and verse sweeps through rev_lib and greek_lib.skeleton.", "why_it_matters": "The counts I report as re-measured (12, 13, 9, 3 skeleton words; 2 and 4 verses) come from my script's longest-common-run and word-bounded skeleton match, not from the pinned search tool, and from the writers' w10_measure.py I could not see."},
 {"what": "The ledger ranges (OW-36, OW-42, OW-44) were hash-matched as a file but not read.", "why_it_matters": "The grant was taken from the launch message as the brief allows; I did not verify its wording in the ledger."},
 {"what": "Section 8 rule 9 asks a row to say what it concludes from each mark. Rows W10-004, 005, 006, 007, 009 and 010 record RP pilcrows at their edges with no sentence of conclusion; W10-001 and W10-008 give one. I raised this only where it bears on a rejected seam (finding 008).", "why_it_matters": "Convention C8 is outside this lens's list; if the BOSS holds rule 9 strictly, six rows owe a sentence each."},
 {"what": "In several rows a refs entry tiers a seam-side reading EXTRACTED (for example W10-007 on rp:Rev.22.9, W10-009 on rp:Rev.22.17) where the boundary_rationale tiers the same reading INFERRED.", "why_it_matters": "The quotation is EXTRACTED and the reading INFERRED; whether a refs annotation may carry only the quotation's tier is a campaign convention I could not test."},
 {"what": "Section 6 offers two unit types for the epilogue: oracle ('the first-person turns of the epilogue') and epilogue_exchange ('a speaker turn of 22:6-22:21'). Rows W10-005 to W10-009 all use epilogue_exchange, and W10-005, 007, 008 and 009 each hold more than one speaker statement.", "why_it_matters": "The typing is inside the closed list (C15 holds), but whether a row of several turns is 'a speaker turn', and whether 22:12-22:13 or 22:16 should be oracle, is a class question for the BOSS."},
 {"what": "The suite's 385 triage flags were read by class and by example, not one by one.", "why_it_matters": "They are flags-only members (register, universals, refs_mirror); the register classes name file stems and strategy citations in prose, which the brief's own rule 3 requires. A flag is a question, and I did not answer each."},
 {"what": "The working files items.jsonl and cursor.json were written in one pass by build.py after all ten rows were judged, not row by row.", "why_it_matters": "The efficiency contract asks for early saves; no interruption occurred, so nothing was lost, but the early-write trail does not exist."},
]
by = collections.Counter(f["tier"] for f in F)
deliv = {"attempt_id": "rev_review_l1f_w10_a1", "execution_id": "rev_review_l1f_w10_a1#e1", "book": "Rev", "lane": "L1F", "part": "W10",
 "model_ordered": "Fable (launch message: this lane runs on Fable as a blind CHECKER; the runtime reports model id claude-fable-5-2)",
 "rows_file": {"path": "Rev/writer_landed/W10/W10_rows.jsonl", "sha256": rows_sha},
 "rows_reviewed": ids, "findings": F, "rows_checked": rows_checked, "target_answers": targets, "tool_runs": tool_runs,
 "greek_collation": None,
 "summary": {"defects": sum(f["kind"] == "DEFECT" for f in F), "concerns": sum(f["kind"] == "CONCERN" for f in F), "by_tier": {t: by.get(t, 0) for t in ("byte", "row", "tier", "wording")}},
 "unresolved_uncertainty": unres,
 "e19_selfreport": "I ran no listing and no glob, and no existence check or recursive search: every Read, Grep, script and tool call named one exact file path given in the brief or a file of my own under OUT.",
 "limit": "one lens; candidate-only, non-authorizing research review"}
# exact_correction validation
for f in F:
    ec = f["exact_correction"]
    assert (ec is None) == ("no_correction_reason" in f)
    if ec:
        cur = rows[f["row_id"]][ec["field"]]
        if isinstance(cur, str) and ec["field"] != "confidence": assert cur.count(ec["old"]) == 1
        else: assert cur == ec["old"]
        assert ec["old"] != ec["new"]
# greek collation over the whole deliverable
GK = re.compile(r"[\u2e00-\u2e05]?[\u0370-\u03ff\u1f00-\u1fff](?:[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019\u02bc,.;\u00b7\u0387 \u2e00-\u2e05]*[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e05])?")
def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from strings(x)
    elif isinstance(o, dict):
        for x in o.values(): yield from strings(x)
n = 0; miss = []
for s in strings(deliv):
    for m in GK.finditer(s):
        g = m.group(0); n += 1
        if not (any(g in t for t in RP.values()) or any(g in t for t in SBL.values())): miss.append(g)
assert not miss, miss
deliv["greek_collation"] = {"strings_checked": n, "all_found": True, "method": "work/build.py: every Greek-script run in every string of this deliverable tested as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt; the Greek in evidence was sliced by word index from Rev_rp.txt and the Greek in exact_correction was copied from the row by script; nothing was typed"}
txt = json.dumps(deliv, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in txt
open(OUT + r"\lens_L1F_W10.json", "wb").write(txt.encode("utf-8"))
with open(OUT + r"\work\items.jsonl", "ab") as fh:
    for i, rc in enumerate(rows_checked):
        rec = {"schema": "early_write_item", "reviewer_id": "L1F_W10", "execution_id": "rev_review_l1f_w10_a1#e1", "rows_sha256": rows_sha, "row_id": rc["row_id"], "checks": rc["checks"], "findings": [f for f in F if f["row_id"] == rc["row_id"]], "accepted": False}
        fh.write((json.dumps(rec, ensure_ascii=False) + "\n").encode("utf-8"))
open(OUT + r"\work\cursor.json", "wb").write((json.dumps({"next": "DONE", "saved": len(rows_checked)}) + "\n").encode("utf-8"))
back = json.loads(open(OUT + r"\lens_L1F_W10.json", encoding="utf-8").read())
print("deliverable sha256", hashlib.sha256(txt.encode("utf-8")).hexdigest())
print("findings", len(back["findings"]), back["summary"], "greek", back["greek_collation"]["strings_checked"], "rows_checked", len(back["rows_checked"]))
