import hashlib, json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W5"
W = os.path.join(OUT, "work")
TARGET = sys.argv[1]  # output path
pins = json.load(open(os.path.join(W, "pins.json"), encoding="utf-8"))
rows = {}
for l in open(os.path.join(W, "W5_rows.jsonl"), encoding="utf-8").read().split("\n"):
    if l.strip():
        r = json.loads(l); rows[r["decision_id"]] = r
def wit(rel):
    d = {}
    for l in open(os.path.join(SP, rel), encoding="utf-8").read().split("\n"):
        if "\t" in l:
            k, v = l.split("\t", 1); d[k] = v
    return d
RP = wit(r"Rev\Rev_rp.txt"); SBL = wit(r"Rev\Rev_sbl.txt")
def ws(w, ref, i, j):
    line = w[ref]; toks = line.split(" ")
    s = " ".join(toks[i:j + 1]).rstrip(",.;\u00b7\u0387:")
    assert s and s in line, (ref, i, j)
    return s
def F(rid, field, idx=None):
    v = rows[rid][field]
    return v if idx is None else v[idx]
def sent(text, start, end):
    assert text.count(start) == 1, ("start not unique", start, text.count(start))
    a = text.index(start); b = text.index(end, a) + len(end)
    s = text[a:b]
    assert text.count(s) == 1
    return s
def uniq(text, s):
    assert text.count(s) == 1, ("span count", text.count(s), s[:60])
    return s
def rep1(s, old, new):
    assert s.count(old) == 1, ("rep1", old)
    return s.replace(old, new)

orders = []
def order(rid, fields, order_text, spans, fact, verse, ff):
    oid = "FX-W5-%02d" % (len(orders) + 1)
    orders.append({"id": oid, "row_id": rid, "fields": fields, "order": order_text, "exact_spans": spans, "fact": fact, "verse": verse, "from_findings": ff})
    return oid

# ---- FX-01 split
o1 = order("W5-001", ["span", "boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative", "literature_type_guess", "unit_type", "observed_substrate_signals", "device_notes"],
 "Split this row at the seam 8:6/8:7 into two rows, Rev.8.6-Rev.8.6 and Rev.8.7-Rev.8.7, and rewrite both from the bytes. The row Rev.8.7-Rev.8.7 is the first trumpet's member row: unit_type septet_member, first verse the TRUMPET verse 8:7, its ordinal named as the text gives it, the section 5 register cited, nothing said of what the series holds between members. Its strongest rejected alternative is the join 8:6-8:7 that this row now makes, with that join's evidence kept whole: the ordinal at 8:7 with no noun after it against the six other TRUMPET verses, a count the fix-up re-measures and names its script for; the grouped rival for the four soundings is weighed too. The row Rev.8.6-Rev.8.6 argues both of its faces with a stated warrant: the onset at the C-graded parent seam 8:5/8:6 with the recorded rival 8:2-8:6 named and the W4 close weighed, and the close at 8:6/8:7 on the TRUMPET formula with its ordinal at 8:7. Its unit_type comes from the section 6 list; if no listed type fits a readiness verse, the row says so and tiers the choice ASSUMED, as W5-013 does for its notice. Each row discloses the RP pilcrow on its first verse and on the verse after its last, lists the SBLGNT sign verse 8:6 where it lies, and the row holding 8:7 carries the departure disclosure line of rev_web_departures.v1.json byte for byte, as order FX-W5-02 sets. The part then holds 14 rows; row ids and chunk_index_in_book follow the writer brief's schema.",
 [uniq(F("W5-001", "span"), "Rev.8.6-Rev.8.7")],
 "book_strategy_Rev.md section 2 ruling 2: a septet formula opens a septet-member ROW; its TRUMPET line: opens septet-member rows; section 6: a septet member is by default one row, 8:7 is named a one-verse member candidate, and the grouping rival for the first four trumpets is written 8:7-8:12. rev_device_inventory.json TRUMPET_PAIRS holds 8:7 and no family holds 8:6; strategy_plan_Rev.json cal_no_onset verses_web holds 8:7 and not 8:6; pmarks_Rev.json rp_paragraph_starts holds Rev.8.6, Rev.8.7 and Rev.8.8 (all re-measured by work/s3_rows.py). As landed, 8:7 is the only one of the part's six TRUMPET verses that opens no septet_member row, and the row is typed vision_report though neither 8:6 nor 8:7 is listed under VISION. The part's own row W5-005 parts 8:13 from 9:1 on the ground that a row opening before the formula would hide that member's head; the same ground parts 8:6 from 8:7.",
 "8:7", ["L1F-W5-001"])
# ---- FX-02 departure line tier
o2 = order("W5-001", ["device_notes"],
 "In the row that holds 8:7 after the split, keep the two sentences of the departure disclosure line byte for byte (the part validator's WRB check demands the line verbatim) and add, directly after the exact span, this sentence: \"Those two sentences are the disclosure line of rev_web_departures.v1.json for 8:7 (EXTRACTED).\"",
 [uniq(F("W5-001", "device_notes"), "The referent is unchanged.")],
 "rev_web_departures.v1.json departure_list ref Rev.8.7 disclosure_line equals the two sentences byte for byte (work/s3_rows.py printed the entry); they are the only sentences of the row with no tier word, against section 8 rule 3. A correction that writes inside the line would break the verbatim check, so the tier is carried by a sentence after it.",
 "8:7", ["L1-W5-001", "L1F-W5-002", "L2-W5-001", "L2O-W5-001"])
# ---- FX-03 W5-005 device_notes rule 9
d5 = F("W5-005", "device_notes")
o3 = order("W5-005", ["device_notes"],
 "Replace exact_spans[0] with: \"pmarks_Rev.json has no RP pilcrow at 9:1 (EXTRACTED). Since 9:1 heads chapter 9, this row concludes nothing from that, the cause being UNAVAILABLE (UNAVAILABLE).\" Delete exact_spans[1], so that the question ends \"or leads 9:1-9:12 (INFERRED).\"",
 [sent(d5, "RP's paragraph thus runs on", "decides nothing (INFERRED)."), uniq(d5, " as RP's paragraph does")],
 "pmarks_Rev.json rp_paragraph_starts holds Rev.8.13 and Rev.9.13 and not Rev.9.1; 0 of its 65 entries is a chapter's first verse (work/s3_rows.py). Section 8 rule 9: conclude nothing from the absence of a pilcrow at a chapter's first verse. That RP's paragraph runs from 8:13 through 9:1-9:12 rests only on the absence at 9:1.",
 "9:1", ["L1F-W5-003", "L2-W5-002", "L2O-W5-004"])
a5 = F("W5-005", "strongest_rejected_alternative")
o4 = order("W5-005", ["strongest_rejected_alternative"],
 "Replace exact_spans[0] with: \"8:13-9:12 as one row (INFERRED).\" Directly after exact_spans[1] add: \"Since 9:1 heads chapter 9, this row concludes nothing from that, the cause being UNAVAILABLE (UNAVAILABLE).\" The rival's other ground, the woes of 8:13 answered by the notice of 9:12, stays as written.",
 [uniq(a5, "8:13-9:12 as one row, following RP's paragraphing (INFERRED)."), uniq(a5, "In pmarks_Rev.json there is no RP pilcrow at 9:1 (EXTRACTED).")],
 "As for FX-W5-03: the rival is grounded on RP's paragraphing across the head of chapter 9, which section 8 rule 9 bars.",
 "9:1", ["L1F-W5-004", "L2-W5-003", "L2O-W5-003"])
o5 = order("W5-005", ["boundary_rationale"],
 "Replace exact_spans[0] with: \", listed under TRUMPET and VISION in rev_device_inventory.json (EXTRACTED). That is a narrative verb with a new subject (INFERRED).\"",
 [uniq(F("W5-005", "boundary_rationale"), ", a narrative verb with a new subject, listed under TRUMPET and VISION in rev_device_inventory.json (EXTRACTED).")],
 "Section 8 rule 3: a grammatical label is INFERRED. rev_device_inventory.json lists the families at 9:1 and no verb or subject label. The label itself agrees with the word-study extract at the extract's tier: rp:Rev.9.1:4 parse_code V-AAI-3S and rp:Rev.9.1:3 N-NSM (REPORTED, A:REV.csv), re-measured by work/s4_layer.py.",
 "9:1", ["L2O-W5-005"])
# ---- W5-006
o6 = order("W5-006", ["device_notes"],
 "Replace exact_spans[0] with: \"Since 9:1 heads chapter 9, this row concludes nothing from the first of those, the cause being UNAVAILABLE (UNAVAILABLE).\"",
 [uniq(F("W5-006", "device_notes"), "So RP's paragraph begun at the eagle runs through this whole row, which informs the rival that keeps the eagle with it and decides nothing (INFERRED).")],
 "As for FX-W5-03: the step from 8:13 into this row passes only through the absence at 9:1, a chapter's first verse (section 8 rule 9). The denials for 9:2 to 9:12 are true of pmarks_Rev.json and stand.",
 "9:1", ["L1F-W5-005", "L2-W5-004", "L2O-W5-006"])
o7 = order("W5-006", ["boundary_rationale"],
 "Replace exact_spans[0] with: \"governs 9:1-9:11 with no new onset formula\"",
 [uniq(F("W5-006", "boundary_rationale"), "governs 9:1-9:11 with no new formula")],
 "rev_device_inventory.json KAI_EDOTHE_PAIRS holds 9:3 and 9:5, as the row's own earlier sentence says, so \"no new formula\" is false of 9:1-9:11 and \"no new onset formula\" is what the inventory bears (family_role: KAI_EDOTHE evidence; work/s3_rows.py).",
 "9:3", ["L1-W5-011"])
a6 = F("W5-006", "strongest_rejected_alternative")
o8 = order("W5-006", ["strongest_rejected_alternative"],
 "Replace exact_spans[0] with: \" (INFERRED). rev_device_inventory.json lists no family at 9:7 (EXTRACTED).\" Replace exact_spans[1] with: \"It is set aside because 9:12 has no scene of its own (INFERRED). book_strategy_Rev.md places this notice as the close of the parent that 8:13 begins, and its one-verse candidates name 11:14 and leave 9:12 out (EXTRACTED).\"",
 [uniq(a6, ", and rev_device_inventory.json lists no family at 9:7 (EXTRACTED)."), uniq(a6, "It is set aside because 9:12 has no scene of its own, book_strategy_Rev.md places this notice as the close of the parent that 8:13 begins, and its one-verse candidates name 11:14 and leave 9:12 out (EXTRACTED).")],
 "In both sentences the judgment that sets a rival aside stands under EXTRACTED beside a file fact; under section 8 rule 3 and OW-18 the judgment is INFERRED. The file facts hold: no *_PAIRS family of rev_device_inventory.json holds 9:7; book_strategy_Rev.md section 2 ruling 4 and section 6 (work/s3_rows.py).",
 "9:12", ["L1F-W5-006", "PB-W5-002"])
# ---- W5-007
r7 = F("W5-007", "boundary_rationale")
old9 = sent(r7, "their refusal ", "(rp:Rev.9.20)")
new9 = "their refusal " + ws(RP, "Rev.9.20", 12, 13) + " (rp:Rev.9.20), where SBLGNT reads " + ws(SBL, "Rev.9.20", 12, 13) + " (sbl:Rev.9.20)"
o9 = order("W5-007", ["boundary_rationale"],
 "Replace exact_spans[0] with: \"" + new9 + "\"",
 [old9],
 "Rev_rp.txt Rev.9.20 words 12-13 are the negative and the verb; the row quotes word 13 alone as the refusal. The extract gives rp:Rev.9.20:13 Strong's G3340 (REPORTED, A:REV.csv), TBESG gloss column \"to repent\" (REPORTED), and rp:Rev.9.20:12 PRT-N with no twin; Rev_sbl.txt word 12 differs and carries a sign (work/s3_rows.py, work/s4_layer.py). The refusal stands in the negative, which is also the witness difference, so section 8 rule 10 asks SBLGNT's wording beside it.",
 "9:20", ["L1-W5-010", "L2-W5-005", "L2O-W5-007"])
a7 = F("W5-007", "strongest_rejected_alternative")
o10 = order("W5-007", ["strongest_rejected_alternative"],
 "Replace exact_spans[0] with: \", so it stays under the sixth sounding (INFERRED). rev_device_inventory.json lists no family at 9:20 (EXTRACTED).\" Replace exact_spans[1] with: \" (INFERRED). strategy_plan_Rev.json draws a parent seam at 9:21/10:1 (EXTRACTED).\"",
 [uniq(a7, ", so it stays under the sixth sounding, and rev_device_inventory.json lists no family at 9:20 (EXTRACTED)."), uniq(a7, ", and strategy_plan_Rev.json draws a parent seam at 9:21/10:1 (EXTRACTED).")],
 "As for FX-W5-08: the judgment that refuses each rival stands under EXTRACTED. The file facts hold: no *_PAIRS family holds 9:20; the plan's part facts name the internal parent seam 9:21/10:1.",
 "9:20", ["L1F-W5-007", "PB-W5-003"])
# ---- W5-003 (PB)
o11 = order("W5-003", ["strongest_rejected_alternative"],
 "Replace exact_spans[0] with: \", the star of 8:10 (INFERRED). rev_device_inventory.json lists no family at 8:11 (EXTRACTED).\"",
 [uniq(F("W5-003", "strongest_rejected_alternative"), ", the star of 8:10, and rev_device_inventory.json lists no family at 8:11 (EXTRACTED).")],
 "As for FX-W5-08: the reason that sets the split aside stands under EXTRACTED beside the inventory denial. No *_PAIRS family of rev_device_inventory.json holds 8:11 (work/s3_rows.py).",
 "8:11", ["PB-W5-001"])
# ---- W5-009
o12 = order("W5-009", ["strongest_rejected_alternative"],
 "Replace exact_spans[0] with: \" gives the seer a new object (EXTRACTED). The measuring command also differs in kind from the charge of 10:11 (INFERRED).\"",
 [uniq(F("W5-009", "strongest_rejected_alternative"), " gives the seer a new object, and the measuring command differs in kind from the charge of 10:11 (EXTRACTED).")],
 "The judgment that decides the row seam 10:11/11:1 stands under EXTRACTED; only the KAI_EDOTHE listing at 11:1 and the quoted words are extracted (KAI_EDOTHE_PAIRS holds 11:1; work/s3_rows.py).",
 "11:1", ["L1-W5-008", "L1F-W5-008"])
# ---- W5-010
o13 = order("W5-010", ["strongest_rejected_alternative"],
 "Replace exact_spans[0] with: \"who then stay the subject through 11:13 (INFERRED). book_strategy_Rev.md gives 11:1-11:2 as an example of an act laid on the seer (EXTRACTED).\"",
 [uniq(F("W5-010", "strongest_rejected_alternative"), "who then stay the subject through 11:13, and book_strategy_Rev.md gives 11:1-11:2 as an example of an act laid on the seer (EXTRACTED).")],
 "The turn of subject matter that decides the seam 11:2/11:3 stands under EXTRACTED; no file says it. The strategy fact holds (section 6, prophetic_act). The word \"subject\" is left as written and goes to the end review (L2O-W5-010, L2O-W5-013).",
 "11:3", ["L1F-W5-009", "L2O-W5-010"])
# ---- W5-011
d11 = F("W5-011", "device_notes")
ins13 = ("For an end at 11:3 the signal is the change from first person to third, " + ws(RP, "Rev.11.4", 0, 1) + " (rp:Rev.11.4) (INFERRED). "
         "At 11:6/11:7 a new subject stands, " + ws(RP, "Rev.11.7", 6, 7) + " (rp:Rev.11.7), with a verb still future as at 11:3, " + ws(RP, "Rev.11.7", 13, 13) + " (rp:Rev.11.7), so no narrative verb marks an end there (INFERRED). "
         "For an end at 11:10 the signal is the narrative verb " + ws(RP, "Rev.11.11", 12, 12) + " (rp:Rev.11.11) with a new subject (INFERRED). ")
o14 = order("W5-011", ["device_notes"],
 "Directly before exact_spans[0] add: \"" + ins13.strip() + "\"",
 [uniq(d11, "Question for Fable's end review: where the voice of 11:1 stops, at 11:3, 11:6 or 11:10 (INFERRED).")],
 "Section 8 rule 6: where two endings remain possible, or no signal stands where a speech may end, say so and name the signal for each. The row leaves three ends open and names a signal only at 11:3. The extract bears the labels at its own tier (REPORTED): rp:Rev.11.3:1 V-FAI-1S, rp:Rev.11.7:13 V-FAI-3S (sbl V- 3FAI-S--), rp:Rev.11.11:12 V-2AAI-3S (sbl V- 3AAI-S--); the first narrative verb with a new subject after 11:1 stands at 11:11 (work/s4_layer.py). This also answers the close warrant's \"moves the narration\" and the rival's tense argument, which decide nothing alone.",
 "11:7", ["L2O-W5-015", "L1-W5-009", "L2O-W5-014"])
add116 = (" RP's verse then ends on " + ws(RP, "Rev.11.6", 32, 34) + " (rp:Rev.11.6), where SBLGNT reads " + ws(SBL, "Rev.11.6", 30, 35) + " (sbl:Rev.11.6), as Rev_rp.txt and Rev_sbl.txt print them (EXTRACTED).")
fact116 = "Rev_rp.txt Rev.11.6: after the quoted words (words 26-28) come the clause of frequency (words 29-31) and then three more words that end the verse (words 32-34); Rev_sbl.txt Rev.11.6 sets those three words before the clause of frequency inside a sign span that runs to the verse's end (words 30-35) (work/s3_rows.py). In the extract rp:Rev.11.6:29 (G3740, ADV) has the twin sbl:Rev.11.6:33 and rp:Rev.11.6:32 and rp:Rev.11.6:34 have no twin (work/s4_layer.py). The verse ends on a clause of frequency only in SBLGNT, and the signed difference stands at this seam."
o15 = order("W5-011", ["boundary_rationale"],
 "Directly after exact_spans[0] add: \"" + add116.strip() + "\"",
 [sent(F("W5-011", "boundary_rationale"), "Close, near side: 11:6 closes", "a clause of frequency (INFERRED).")], fact116, "11:6", ["L2-W5-006", "L2O-W5-012"])
r12 = F("W5-012", "boundary_rationale")
o16 = order("W5-012", ["boundary_rationale"],
 "Directly after exact_spans[0] add: \"" + add116.strip() + "\"",
 [sent(r12, "Onset, far side: 11:6 closes", "a clause of frequency (INFERRED).")], fact116 + " This row repeats the seam's description on its far side.", "11:6", ["L2-W5-006", "L2O-W5-012"])
# ---- W5-012 days
old17 = sent(r12, "span of days, ", "(rp:Rev.11.9)")
new17 = "span of days, " + ws(RP, "Rev.11.9", 14, 16) + " (rp:Rev.11.9), in SBLGNT " + ws(SBL, "Rev.11.9", 14, 17) + " (sbl:Rev.11.9),"
ref3 = F("W5-012", "boundary_evidence_refs", 3)
old17b = sent(ref3, ", and ", "(EXTRACTED)")
new17b = ", and " + ws(RP, "Rev.11.9", 14, 16) + " (EXTRACTED)"
o17 = order("W5-012", ["boundary_rationale", "boundary_evidence_refs"],
 "In boundary_rationale replace exact_spans[0] with: \"" + new17 + "\" In boundary_evidence_refs entry 3 (the rp:Rev.11.9 entry) replace exact_spans[1] with: \"" + new17b + "\"",
 [old17, old17b],
 "Rev_rp.txt Rev.11.9 words 14-16 give the span; the row quotes words 14-15 and so cuts off the word that makes it the same span as 11:11, on which the row's answer to the cut at 11:10/11:11 rests. The extract gives rp:Rev.11.9:16 Strong's G2255 (REPORTED, A:REV.csv), TBESG gloss column \"half\" (REPORTED), twin sbl:Rev.11.9:17; Rev_sbl.txt has one more word at index 16 under a sign (work/s3_rows.py, work/s4_layer.py). The cut falls at SBLGNT's sign, so section 8 rule 10 asks its wording.",
 "11:9", ["L2O-W5-016"])
old18 = sent(r12, "At 11:11 the narration turns", "a narrative verb with a new subject (EXTRACTED).")
new18 = rep1(old18, ", and at 11:12 the first-person ", " (INFERRED). At 11:12 ")
new18 = rep1(new18, ", a narrative verb with a new subject (EXTRACTED).", " (EXTRACTED). rev_device_inventory.json records the AUDITION hit at 11:12 for RP and not for SBLGNT (EXTRACTED). RP's hearing verb is first person and SBLGNT's is third-person plural, so the answering verb is a narrative verb whose subject is new in RP and need not be new in SBLGNT (INFERRED).")
o18 = order("W5-012", ["boundary_rationale"],
 "Replace exact_spans[0] with: \"" + new18 + "\"",
 [old18],
 "Section 8 rule 3: tense and person labels are INFERRED; they stand under EXTRACTED. The extract gives rp:Rev.11.12:1 V-AAI-1S with no twin and sbl:Rev.11.12:1 V- 3AAI-P-- under a sign, and both witnesses V-...3P at index 12 (REPORTED; work/s4_layer.py), so the new subject, an end signal of section 8 rule 6, is RP's alone. rev_device_inventory.json formulae kai_ekousa witness_disagreements: Rev.11.12 rp true, sbl false (work/s3_rows.py).",
 "11:12", ["L1-W5-002", "L1F-W5-010", "L2-W5-007", "L2O-W5-017"])
d12 = F("W5-012", "device_notes")
old19 = sent(d12, "At 11:12 SBLGNT reads", "as Rev_sbl.txt prints it (EXTRACTED).")
new19 = rep1(old19, ", a third-person plural where RP's ", " where RP has ")
new19 = rep1(new19, " is first person, and the WEB has ", ", and the WEB has ")
new19 = rep1(new19, " with RP, as Rev_sbl.txt prints it (EXTRACTED).", " with RP, as Rev_sbl.txt, Rev_rp.txt and Rev_web_clean.txt print them (EXTRACTED). SBLGNT's verb there is third-person plural and RP's is first person (INFERRED).")
o19 = order("W5-012", ["device_notes"],
 "Replace exact_spans[0] with: \"" + new19 + "\"",
 [old19],
 "Rev_sbl.txt prints the form and not its person; the one file named cannot carry the RP and WEB wordings quoted beside it. The person labels agree with the extract at REPORTED (rp:Rev.11.12:1 V-AAI-1S; sbl:Rev.11.12:1 V- 3AAI-P--) and in the row they are a reading, INFERRED under section 8 rule 3.",
 "11:12", ["L1-W5-003", "L1F-W5-011", "L2-W5-008", "L2O-W5-018"])
# ---- W5-013
o20 = order("W5-013", ["boundary_rationale"],
 "Replace exact_spans[0] with: \"book_strategy_Rev.md lists 11:14 among its one-verse candidates (EXTRACTED). The notice stands alone here so that the row claims nothing about how far the second woe reaches (INFERRED).\"",
 [uniq(F("W5-013", "boundary_rationale"), "book_strategy_Rev.md lists 11:14 among its one-verse candidates, and the notice stands alone here so that the row claims nothing about how far the second woe reaches (EXTRACTED).")],
 "The purpose clause is the row's own reason and stands under EXTRACTED; the strategy fact holds (section 6: the candidates this record expects are 8:1, 11:14, 11:19, 15:1 and 22:21).",
 "11:14", ["L1-W5-012", "L1F-W5-012"])

by_find = {}
for o in orders:
    for f in o["from_findings"]:
        by_find.setdefault(f, []).append(o["id"])

def lane(fid):
    return fid.split("-")[0]
rul = []
def R(fid, disp, reason, ref=None):
    rul.append({"finding_id": fid, "lane": lane(fid), "disposition": disp, "ref": ref, "reason": reason})
def RO(fid, reason):
    R(fid, "fixup_order", reason, ", ".join(by_find[fid]))
# L1
RO("L1-W5-001", "Upheld. The two sentences of the departure line are the row's only sentences with no tier word (section 8 rule 3). The order keeps the line verbatim and adds one EXTRACTED sentence after it; this lens's two-tier sentence is not installed because convention C9 gives a sentence one tier word.")
RO("L1-W5-002", "Upheld. Tense and person labels stand under EXTRACTED (section 8 rule 3). The order also installs the limit the Greek lenses found: the new subject and the AUDITION hit at 11:12 are RP's alone.")
RO("L1-W5-003", "Upheld. Person labels stand under EXTRACTED and are sourced to a file that prints no parse.")
R("L1-W5-004", "dismissed", "Section 6 allows a one-verse row where both faces carry a stated warrant and calls its lists candidates it expects, none prescribed; W5-005 states both warrants, and the strategy's TRUMPET line makes 9:1 a row onset inside P17, which leaves 8:13 alone. No rule of section 8 asks a row to disclose that its verse is outside the expected list; the validator's line is a warning and its verdict is GREEN (run on the private copy, rc 0).")
R("L1-W5-005", "dismissed", "rev_device_inventory.json records the phrase at Rev.10.6 with positions_rp internal (work/s4_layer.py), and the row names the hit as a duration phrase inside the oath. The inventory's usage note says how a closing_candidate is tested; no rule of section 8 and no convention of section 10 asks the row to write that test out, and convention C1 only bars such a family from opening a row. The row's close at 10:7 does not rest on the phrase.")
R("L1-W5-006", "dismissed", "nations_list_three_of_four is a catalogue_control formula and not the NATIONS_LIST family (NATIONS_LIST_PAIRS holds 11:9 only in this part; work/s3_rows.py). Section 8 rule 3 tiers the device claims a row makes; no rule asks a row to name each control key that hits its verses, and the row makes no device claim at 10:11. The close's near side is a quotation and an INFERRED description, with no boundary rested on a catalogue.")
R("L1-W5-007", "for_fable_end_review", "The fact is right (family_role KAI_EDOTHE is evidence; 11:1 is not in cal_no_onset verses_web; work/s3_rows.py) and the row states nothing false: it names the hit and rests the onset on the new object and the speech form with it, at medium_low as section 7 expects. Whether an evidence-role family may stand in a WARRANT-onset entry without its role being said is a wording question of the class, not a byte, row or tier defect.")
RO("L1-W5-008", "Upheld. The judgment that decides 10:11/11:1 stands under EXTRACTED. The order installs the L1F wording, which keeps the quoted clause with the extracted listing.")
RO("L1-W5-009", "Upheld as to the fact, folded into FX-W5-14: no narrative verb marks an end at 11:6/11:7 (future at 11:7 as at 11:3; extract rp:Rev.11.7:13 V-FAI-3S). The fact is installed once, in device_notes under section 8 rule 6; the words \"moves the narration\" in the close warrant are left to the end review as wording.")
RO("L1-W5-010", "Upheld. The quoted word alone means the opposite of the gloss set on it (extract: G3340, TBESG gloss column \"to repent\", REPORTED); the negative before it is the refusal and the witness difference.")
RO("L1-W5-011", "Upheld. \"No new formula\" is contradicted by the row's own KAI_EDOTHE sentence and by KAI_EDOTHE_PAIRS at 9:3 and 9:5; one word restores the fact.")
RO("L1-W5-012", "Upheld. The purpose clause is the row's reasoning and stands under EXTRACTED.")
# L1F
RO("L1F-W5-001", "Upheld on the binding strategy and the bytes; the lenses split on this row and the split is not counted. Section 2 ruling 2 and the TRUMPET line give a septet formula a member row of its own, section 6 names 8:7 as a one-verse member candidate and writes the grouping rival from 8:7, and 8:7 is in TRUMPET_PAIRS and cal_no_onset while 8:6 is in neither. The row leaves the first member of the trumpet register without a septet_member row and types it vision_report where no vision formula stands. The row's own evidence for the join, the ordinal with no noun at 8:7 (re-measured: 6 of 7 in both witnesses), is real and is kept as the new member row's strongest rejected alternative. The part itself parts 8:13 from 9:1 so as not to hide a member's head. The remedy moves a seam and needs a writer.")
RO("L1F-W5-002", "Upheld; this lens's form of the added sentence is the one installed.")
RO("L1F-W5-003", "Upheld. Section 8 rule 9 bars a conclusion from the absence of a pilcrow at a chapter's first verse; the strategy's own overlay paragraph says such an absence is a disclosure and counts neither way.")
RO("L1F-W5-004", "Upheld on the same rule; the rival keeps its other ground.")
RO("L1F-W5-005", "Upheld on the same rule; the eleven interior denials stand.")
RO("L1F-W5-006", "Upheld. The row's judgment stands under EXTRACTED beside two strategy facts.")
RO("L1F-W5-007", "Upheld. The row's conclusion stands under EXTRACTED beside an inventory denial.")
RO("L1F-W5-008", "Upheld; this lens's wording is installed.")
RO("L1F-W5-009", "Upheld. The turn of subject matter stands under EXTRACTED beside a strategy fact.")
RO("L1F-W5-010", "Upheld; see L1-W5-002.")
RO("L1F-W5-011", "Upheld; see L1-W5-003.")
RO("L1F-W5-012", "Upheld; see L1-W5-012.")
R("L1F-W5-013", "for_fable_end_review", "The fact holds: no first-person seeing or hearing form stands at 11:14 in either witness and the row itself tiers its type ASSUMED. No value of the section 6 list is made for a notice, so no exact correction exists and no writer can supply one; choosing among the listed types or adding one is a ruling on the strategy's vocabulary.")
# L2
RO("L2-W5-001", "Upheld as to the defect. This lens's correction writes inside the copied line, which the part validator's WRB check wants verbatim, so the installed remedy is the sentence after the line.")
RO("L2-W5-002", "Upheld; see L1F-W5-003.")
RO("L2-W5-003", "Upheld as a rule 9 defect and not as wording only: the phrase grounds the rival on the absence at 9:1.")
RO("L2-W5-004", "Upheld; the minimal disclaimer is installed and this lens's further sentence on 9:2-9:12 is not, since the row's denial sentence already carries those verses.")
RO("L2-W5-005", "Upheld; see L1-W5-010.")
RO("L2-W5-006", "Upheld. In RP, the primary witness, the verse does not end on the clause of frequency, and the signed word-order difference stands at the seam; the description is completed by an EXTRACTED sentence in both rows that describe the seam.")
RO("L2-W5-007", "Upheld; this lens's parting of the sentence is the one installed, with the RP-only AUDITION record added.")
RO("L2-W5-008", "Upheld; this lens's wording is installed.")
R("L2-W5-009", "for_fable_end_review", "Same matter as L1F-W5-013: the type does not fit a notice, the row says so at ASSUMED, and the list offers no fitting value.")
# L2O
RO("L2O-W5-001", "Upheld. The line is kept verbatim; the added sentence is the short form, without a second quotation of the verb.")
R("L2O-W5-002", "for_fable_end_review", "The bytes are as the lens says: Rev_rp.txt Rev.8.9 ends on a singular verb and Rev_sbl.txt on a signed plural (work/s3_rows.py). The row quotes neither, so section 8 rule 10 is met in its letter and no sentence of the row is false. Quoting the last word and disclosing SBLGNT at this seam is a wording gain that changes no fact; it goes to the end review with its sibling places in W5-003.")
RO("L2O-W5-003", "Upheld; see L1F-W5-004. This lens's added disclaimer after the 9:1 denial is installed.")
RO("L2O-W5-004", "Upheld; see L1F-W5-003.")
RO("L2O-W5-005", "Upheld. A grammatical label stands under EXTRACTED in the close warrant (section 8 rule 3); the label is right and the tier is wrong.")
RO("L2O-W5-006", "Upheld; see L1F-W5-005.")
RO("L2O-W5-007", "Upheld; see L1-W5-010.")
R("L2O-W5-008", "for_fable_end_review", "Rev_rp.txt Rev.10.4 has the sealing command at word 15 and the ban on writing at words 22-24 (extract: V-AAM-2S; PRT-N and V-AAS-2S; REPORTED). The row's sentence is loose and not false: the voice does forbid the writing, and the quoted word is its first command. Naming both clauses is wording that changes no fact.")
R("L2O-W5-019", "for_fable_end_review", "The observation holds: the voice already commands the seer at 10:4. The row's reason is an INFERRED judgment about a new kind of action and is not false as written, since it joins the command to the seer's acting on it; sharpening the argument is wording.")
R("L2O-W5-009", "for_fable_end_review", "The extract bears the lens (rp:Rev.10.9:14 and rp:Rev.10.9:16 V-2AAM-2S; rp:Rev.10.9:19 V-FAI-3S, G4087). The row quotes the two imperatives where the word that comes true is the future beside them; the sentence is INFERRED and loose, and the fuller quotation changes no fact.")
RO("L2O-W5-010", "Upheld as to the tier: the judgment stands under EXTRACTED. The change of \"stay the subject\" to \"stay in view\" is wording and goes to the end review with L2O-W5-013.")
R("L2O-W5-011", "for_fable_end_review", "Every boundary_evidence_refs entry of the part closes its quotation and gloss with one tier word for the slice, and many glosses carry a reading (this entry's person label among them). Whether an entry may carry a second tier word is a question of the entry grammar for the whole part and campaign, which this lane cannot settle or correct exactly; the row's rationale already tiers the same reading INFERRED.")
RO("L2O-W5-012", "Upheld; see L2-W5-006. The L2 form is installed: the row's sentence stays and an EXTRACTED sentence gives both witnesses' verse ends.")
R("L2O-W5-013", "for_fable_end_review", "The extract shows other nominatives in 11:5 (rp:Rev.11.5:2, rp:Rev.11.5:6). The row's sentence is INFERRED and reads as a statement about whom the passage is about; \"subject\" against \"in view\" is wording.")
RO("L2O-W5-014", "Folded into FX-W5-14: the installed sentence says the verb of 11:7 is still future as at 11:3, which is the caveat this finding asks.")
RO("L2O-W5-015", "Upheld. Section 8 rule 6 asks the signal for each open ending; the installed text follows this lens with the 11:6 candidate stated as carrying no narrative verb.")
RO("L2O-W5-016", "Upheld. The clipped quotation gives a different span from the verse and hides the signed word; the same clip in the refs entry is corrected in the same order.")
RO("L2O-W5-017", "Upheld; see L2-W5-007.")
RO("L2O-W5-018", "Upheld; see L2-W5-008.")
# PB
RO("PB-W5-001", "Found in the bytes by this lane, of the class L1F named in its unresolved list: W5-003's reason for setting the split aside stands under EXTRACTED beside an inventory denial.")
RO("PB-W5-002", "Same class: W5-006 rival one's reason stands under EXTRACTED beside an inventory denial.")
RO("PB-W5-003", "Same class: W5-007 rival two's reason stands under EXTRACTED beside a plan fact.")
R("PB-W5-004", "for_fable_end_review", "The lighter riders L1F listed (a descriptive phrase such as a new participant or a restated seeing beside a file fact under EXTRACTED or MEASURED, in W5-005, W5-006, W5-007, W5-008, W5-009, W5-010 and W5-012 rationales) and the one-tier-word grammar of boundary_evidence_refs entries are not ordered: section 8 rule 3 tiers counts, marks, device claims, readings and denials, and convention C9 gives a sentence one tier word. Whether such riders must be parted is a class question for the end review.")

ids_expected = (["L1-W5-%03d" % i for i in range(1, 13)] + ["L1F-W5-%03d" % i for i in range(1, 14)] + ["L2-W5-%03d" % i for i in range(1, 10)] + ["L2O-W5-%03d" % i for i in range(1, 20)])
got = [r["finding_id"] for r in rul]
assert len(got) == len(set(got)), "dup ruling"
assert set(ids_expected) <= set(got), sorted(set(ids_expected) - set(got))
assert set(got) - set(ids_expected) == {"PB-W5-001", "PB-W5-002", "PB-W5-003", "PB-W5-004"}
for f in by_find: assert f in got, f

dismissed = [{"finding_id": r["finding_id"], "lane": r["lane"], "reason": r["reason"]} for r in rul if r["disposition"] == "dismissed"]
WHAT = {
 "L1-W5-007": "W5-010 and W5-009 cite the KAI_EDOTHE hit at 11:1 in onset and close-far warrants without saying the family's role is evidence.",
 "L1F-W5-013": "W5-013 unit_type vision_report for the woe notice at 11:14; the 9:12 notice takes septet_member from its row.",
 "L2-W5-009": "W5-013 unit_type: the Greek of 11:14 has no first-person form and no seeing verb.",
 "L2O-W5-002": "W5-002 close near side and W5-003 onset far side name the last word of 8:9 only as its verb; the witnesses differ there under a sign.",
 "L2O-W5-008": "W5-008 says the voice forbids the writing with the sealing imperative; the ban stands in the later clause of 10:4.",
 "L2O-W5-019": "W5-008's reason against the rival 10:1-10:11 calls a command to the seer new at 10:8 though the voice commands him at 10:4.",
 "L2O-W5-009": "W5-009 quotes the angel's two imperatives as the words that come true at 10:10; the prediction is the future verb beside them.",
 "L2O-W5-011": "W5-010 boundary_evidence_refs entry 4 carries a person label and a same-speech reading under the entry's one EXTRACTED.",
 "L2O-W5-013": "W5-011 (and W5-010's rival) say the witnesses stay the subject; other nominatives govern verbs in 11:5 to 11:13.",
 "PB-W5-004": "Light descriptive riders under EXTRACTED or MEASURED in seven rows' rationales, and the one-tier-word form of every refs entry.",
}
ffer = [{"finding_id": r["finding_id"], "lane": r["lane"], "what": WHAT[r["finding_id"]], "why": r["reason"]} for r in rul if r["disposition"] == "for_fable_end_review"]

def claim(rid, field, text):
    if text is not None:
        v = rows[rid][field]
        hay = v if isinstance(v, str) else "\n".join(v)
        assert text in hay, (rid, field, text[:40])
    return field + ": " + (text if text is not None else "(whole field)")
LR = [
 {"lane": "both", "row_id": "W5-007", "claim": claim("W5-007", "boundary_rationale", old9), "what": "CONFLICTS", "ruling": "upheld", "finding_ids": ["L2-W5-005", "L2O-W5-007", "L1-W5-010"], "reason": "rp:Rev.9.20:13 strongs G3340 (REPORTED, A:REV.csv), parse_code V-AAI-3P; lemma row G3340 lexicon.tbesg[0] gloss column \"to repent\" (REPORTED, C:TBESG); rp:Rev.9.20:12 PRT-N, G3756, twin null; sbl:Rev.9.20:12 parse_code C- with a different lemma; sbl:Rev.9.20:13 V- 3AAI-P--. Both lenses' records agree with the extract. Order FX-W5-09."},
 {"lane": "L2O", "row_id": "W5-008", "claim": claim("W5-008", "boundary_rationale", sent(F("W5-008", "boundary_rationale"), "which forbids the writing with ", "(rp:Rev.10.4)")), "what": "CONFLICTS", "ruling": "for_fable_end_review", "finding_ids": ["L2O-W5-008"], "reason": "L2 gave HOLDS on the sentence that holds this claim and L2O gave CONFLICTS: a disagreement. rp:Rev.10.4:15 V-AAM-2S, G4972, TBESG gloss column \"to seal\"; rp:Rev.10.4:22 PRT-N; rp:Rev.10.4:24 V-AAS-2S, G1125 (all REPORTED). The layer shows the ban in tokens 22-24 and does not contradict that the voice forbids the writing; the claim is loose wording, not a false label."},
 {"lane": "L2O", "row_id": "W5-009", "claim": claim("W5-009", "boundary_rationale", sent(F("W5-009", "boundary_rationale"), "and the angel's words ", "come true in")), "what": "CONFLICTS", "ruling": "for_fable_end_review", "finding_ids": ["L2O-W5-009"], "reason": "L2 gave HOLDS on the sentence and L2O gave CONFLICTS: a disagreement. rp:Rev.10.9:14 and rp:Rev.10.9:16 V-2AAM-2S; rp:Rev.10.9:19 V-FAI-3S, G4087, TBESG gloss column \"to embitter\" (REPORTED). L2O's token rp:Rev.10.10:25 was not re-measured by this lane. The labels L2O gives are the layer's; the row's sentence is loose in which words it quotes, a wording matter."},
 {"lane": "L2O", "row_id": "W5-010", "claim": claim("W5-010", "strongest_rejected_alternative", "who then stay the subject through 11:13"), "what": "CONFLICTS", "ruling": "for_fable_end_review", "finding_ids": ["L2O-W5-010"], "reason": "rp:Rev.11.5:2 X-NSM and rp:Rev.11.5:6 N-NSN are nominatives other than the witnesses (REPORTED); the other tokens L2O lists were not re-measured. The conflict holds only if \"subject\" is read as grammar; the row's sentence reads as topic. The wording goes to the end review; the tier of the sentence is corrected by FX-W5-13."},
 {"lane": "L2O", "row_id": "W5-011", "claim": claim("W5-011", "boundary_rationale", "the witnesses staying the subject throughout"), "what": "CONFLICTS", "ruling": "for_fable_end_review", "finding_ids": ["L2O-W5-013"], "reason": "rp:Rev.11.5:2 X-NSM, rp:Rev.11.5:6 N-NSN, rp:Rev.11.5:19 X-NSM, rp:Rev.11.6:8 N-NSM with twin sbl:Rev.11.6:9 (REPORTED). Same reading of \"subject\" as in W5-010; wording."},
 {"lane": "L2O", "row_id": "W5-012", "claim": claim("W5-012", "boundary_rationale", old17), "what": "CONFLICTS", "ruling": "upheld", "finding_ids": ["L2O-W5-016"], "reason": "L2 raised nothing on this claim: a disagreement, decided on the bytes. rp:Rev.11.9:14 N-APF, rp:Rev.11.9:15 A-APF, rp:Rev.11.9:16 A-ASN, G2255, TBESG gloss column \"half\", twin sbl:Rev.11.9:17; sbl:Rev.11.9:16 C- (strongs INFERRED) is the extra signed word. The quotation stops before the word the argument needs. Order FX-W5-17."},
 {"lane": "both", "row_id": "W5-005", "claim": claim("W5-005", "boundary_rationale", "a narrative verb with a new subject, listed under TRUMPET and VISION in rev_device_inventory.json (EXTRACTED)"), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2O-W5-005"], "reason": "L2 gave HOLDS and no finding; L2O filed the tier. rp:Rev.9.1:4 V-AAI-3S and rp:Rev.9.1:3 N-NSM (REPORTED) bear the label; both lenses read the layer rows alike. The label is a reading and its tier is INFERRED under section 8 rule 3, so L2O's finding stands. Order FX-W5-05."},
 {"lane": "both", "row_id": "W5-001", "claim": claim("W5-001", "device_notes", "RP and SBLGNT have a 3sg passive verb after the paired subject (hail and fire); the WEB has 'they were thrown'. The referent is unchanged."), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2-W5-001", "L2O-W5-001"], "reason": "Both find the line tier-less; L2 calls it a DEFECT and rewrites inside the line, L2O a CONCERN and adds after it. rp:Rev.8.7:13 V-API-3S and sbl:Rev.8.7:13 V- 3API-S-- (REPORTED) bear the label. The defect stands (section 8 rule 3) and the remedy is L2O's shape, because the line must stay verbatim. Order FX-W5-02."},
 {"lane": "both", "row_id": "W5-002", "claim": claim("W5-002", "boundary_rationale", "and its verb, in Rev_rp.txt (EXTRACTED)"), "what": "DISAGREEMENT", "ruling": "for_fable_end_review", "finding_ids": ["L2O-W5-002"], "reason": "L2 saw the singular and plural verbs at the end of 8:9 and raised nothing; L2O filed a wording concern. Measured on the witness lines, not the layer: Rev_rp.txt Rev.8.9 word 17 against Rev_sbl.txt word 18 under a sign. No claim of the row is false; wording."},
 {"lane": "both", "row_id": "W5-005", "claim": claim("W5-005", "strongest_rejected_alternative", "8:13-9:12 as one row, following RP's paragraphing (INFERRED)."), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2-W5-003", "L2O-W5-003"], "reason": "L2 files it as wording and L2O as a row defect. Measured on pmarks_Rev.json, not the layer: Rev.9.1 is absent from rp_paragraph_starts and 0 of 65 entries is a chapter's first verse. It is a rule 9 defect. Order FX-W5-04."},
 {"lane": "both", "row_id": "W5-008", "claim": claim("W5-008", "strongest_rejected_alternative", "It is set aside because at 10:8 the seer is given a command and acts on it, which is a new kind of action in the narration (INFERRED)."), "what": "DISAGREEMENT", "ruling": "for_fable_end_review", "finding_ids": ["L2O-W5-019"], "reason": "L2 raised nothing; L2O filed a concern. rp:Rev.10.4:15 V-AAM-2S and rp:Rev.10.4:24 V-AAS-2S (REPORTED) show second-person commands at 10:4. The row's judgment is not false as written; wording."},
 {"lane": "both", "row_id": "W5-010", "claim": claim("W5-010", "boundary_evidence_refs", "first person inside the same speech, sliced from Rev_rp.txt (EXTRACTED)"), "what": "DISAGREEMENT", "ruling": "for_fable_end_review", "finding_ids": ["L2O-W5-011"], "reason": "L2 raised nothing; L2O filed the tier. rp:Rev.11.3:1 V-FAI-1S and sbl:Rev.11.3:1 V- 1FAI-S-- (REPORTED) bear the label. The matter is the entry grammar of the refs field for every row; see the ruling on L2O-W5-011."},
 {"lane": "both", "row_id": "W5-011", "claim": claim("W5-011", "device_notes", "Question for Fable's end review: where the voice of 11:1 stops, at 11:3, 11:6 or 11:10 (INFERRED)."), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2O-W5-015", "L2O-W5-014"], "reason": "L2 raised nothing on the row's open endings or its tense argument; L2O filed both. rp:Rev.11.3:1 V-FAI-1S, rp:Rev.11.3:7 V-FAI-3P, rp:Rev.11.7:13 V-FAI-3S (sbl:Rev.11.7:13 V- 3FAI-S--), rp:Rev.11.11:12 V-2AAI-3S (sbl:Rev.11.11:12 V- 3AAI-S--), all REPORTED. Section 8 rule 6 asks the signal for each ending. Order FX-W5-14."},
 {"lane": "both", "row_id": "W5-011", "claim": claim("W5-011", "boundary_rationale", sent(F("W5-011", "boundary_rationale"), "Close, near side: 11:6 closes", "a clause of frequency (INFERRED).")), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2-W5-006", "L2O-W5-012"], "reason": "L2 gave HOLDS on the lemma (G3740) and filed wording; L2O filed a byte concern. rp:Rev.11.6:29 ADV, G3740, twin sbl:Rev.11.6:33; rp:Rev.11.6:32 and rp:Rev.11.6:34 twin null (MEASURED twin rule W1). The lenses read the layer alike and differ only in class; the description is incomplete for RP at the seam. Orders FX-W5-15 and FX-W5-16."},
 {"lane": "both", "row_id": "W5-012", "claim": claim("W5-012", "boundary_rationale", old18), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2-W5-007", "L2O-W5-017"], "reason": "L2 gave HOLDS on the labels and filed a row concern; L2O filed a tier defect. rp:Rev.11.12:1 V-AAI-1S, twin null; sbl:Rev.11.12:1 V- 3AAI-P--; rp:Rev.11.12:12 V-2AAI-3P and sbl:Rev.11.12:12 V- 3AAI-P-- (REPORTED). Both readings of the layer agree; both points stand. Order FX-W5-18."},
 {"lane": "both", "row_id": "W5-013", "claim": claim("W5-013", "unit_type", None), "what": "DISAGREEMENT", "ruling": "for_fable_end_review", "finding_ids": ["L2-W5-009"], "reason": "L2 filed the type and L2O did not. Not re-measured token by token by this lane; the witness line of 11:14 (work/s3_rows.py) shows no first-person form, and the row tiers its type ASSUMED. A vocabulary question for the strategy."},
]
assert rows["W5-013"]["unit_type"] == "vision_report"
ER = [
 {"rule": "parse_disagreement", "row_id": "W5-004", "tokens": ["rp:Rev.8.12:27", "sbl:Rev.8.12:31", "rp:Rev.8.12:28", "sbl:Rev.8.12:32"], "from": ["L2", "L2O"], "what": "Twin pairs parsed with different case: rp T-ASN against sbl RA ----NSN-; rp A-ASN against sbl A- ----NSN- (REPORTED; re-measured, work/s4_layer.py). The word order differs in this verse. Both parsings are cited, they disagree, neither is chosen; no claim of the row rests on them."},
 {"rule": "parse_disagreement", "row_id": "W5-007", "tokens": ["rp:Rev.9.16:5", "sbl:Rev.9.16:5"], "from": ["L2", "L2O"], "what": "Twin pair parsed with different gender: rp T-GSM against sbl RA ----GSN- (REPORTED; re-measured). The next word differs between the witnesses. Neither is chosen; no claim of the row rests on it."},
 {"rule": "parse_disagreement", "row_id": "W5-007", "tokens": ["rp:Rev.9.20:42", "sbl:Rev.9.20:42"], "from": ["L2", "L2O"], "what": "Twin pair parsed with different case: rp R-APN against sbl RR ----NPN- (REPORTED; re-measured). The verb after it differs in number between the witnesses. Neither is chosen; no claim of the row rests on it."},
 {"rule": "parse_disagreement", "row_id": "W5-007", "tokens": ["rp:Rev.9.21:9", "sbl:Rev.9.21:9"], "from": ["L2", "L2O"], "what": "Twin pair parsed with different gender: rp T-GPF against sbl RA ----GPN- (REPORTED; re-measured). The noun it goes with differs between the witnesses. Neither is chosen; no claim of the row rests on it."},
 {"rule": "parse_disagreement", "row_id": "W5-012", "tokens": ["rp:Rev.11.8:14", "sbl:Rev.11.8:14"], "from": ["L2", "L2O"], "what": "Twin pair of one name parsed with different gender and number: rp N-NSF against sbl N- ----NPN- (REPORTED; re-measured). The wording is the same in both witnesses. Neither is chosen; no claim of the row rests on it."},
]
TA = [{"target": "8:2-11:19 trumpets with the 10:1-11:14 interlude and 11:15-19 seventh trumpet",
  "rows": sorted(rows), "follows_disposition": True,
  "evidence": [
   "Parents: W5-001 to W5-004 carry P16 (8:6-8:12), W5-005 and W5-006 P17 (8:13-9:12), W5-007 P18 (9:13-9:21), W5-008 to W5-013 P19 (10:1-11:14), by each row's span and parent_collection (work/s1_pins.py); check_tiling.py --range Rev.8.6-Rev.11.14 on the private copy is GREEN (rc 0), so no row straddles 8:12/8:13, 9:12/9:13 or 9:21/10:1.",
   "The woe notices close P17 and P19: 9:12 is the last verse of W5-006 and 11:14 is W5-013; WOE_DEPARTED_PAIRS holds 9:12 and 11:14 and each row names the family.",
   "No parent seam at 10:11/11:1: W5-009 ends at 10:11 and W5-010 opens at 11:1, both in P19, both medium_low as section 7 expects.",
   "8:12/8:13 graded C: W5-004 and W5-005 are medium_low and name the recorded rival (convention C12).",
   "11:19 and P20 lie in part W6; no row of this part answers that clause.",
   "The disposition says nothing of row shape inside a parent. The fix-up orders touch one row seam inside P16 (8:6/8:7) and no parent seam, so the disposition is followed before and after them."]}]
VER = [
 {"claim": "All 32 pinned inputs match the brief's digests.", "how": "work/s1_pins.py, sha256 of each file by exact path", "result": "confirmed"},
 {"claim": "The rows file holds 13 rows W5-001 to W5-013 and no CR byte.", "how": "work/s1_pins.py on SP/Rev/writer_landed/W5/W5_rows.jsonl", "result": "confirmed"},
 {"claim": "pmarks_Rev.json rp_paragraph_starts: 65 entries, none a chapter's first verse; in chapters 8-11 it holds 8:3, 8:6, 8:7, 8:8, 8:10, 8:12, 8:13, 9:13, 11:14, 11:15, 11:19.", "how": "work/s3_rows.py", "result": "confirmed"},
 {"claim": "TRUMPET_PAIRS holds 8:7 8:8 8:10 8:12 9:1 9:13 11:15; cal_no_onset verses_web holds 8:7 and not 8:6 or 11:1; no *_PAIRS family holds 8:6, 8:9, 8:11, 9:7 or 9:20; KAI_EDOTHE_PAIRS holds 9:1 9:3 9:5 11:1 and its family_role is evidence.", "how": "work/s3_rows.py on rev_device_inventory.json and strategy_plan_Rev.json", "result": "confirmed"},
 {"claim": "The noun follows the ordinal at six of the seven TRUMPET verses and not at 8:7, in both witnesses; the five-months phrase stands at 9:5 and 9:10 only, in both witnesses; the burning verb stands three times in rp 8:7.", "how": "work/s4_layer.py on Rev_rp.txt and Rev_sbl.txt", "result": "confirmed"},
 {"claim": "The departure disclosure line for Rev.8.7 equals the two tier-less sentences of W5-001 device_notes, and the part validator's WRB check wants the line verbatim.", "how": "work/s3_rows.py (entry printed); _validate_writer_part_rev.py line 116 read by exact-path search", "result": "confirmed"},
 {"claim": "Rev.9.20 words 12-13: RP negative and verb; SBLGNT word 12 differs and carries a sign; G3340 TBESG gloss column is \"to repent\".", "how": "work/s3_rows.py and work/s4_layer.py", "result": "confirmed"},
 {"claim": "Rev.11.6: RP ends on three words after the clause of frequency; SBLGNT sets them before it inside a sign span to the verse's end.", "how": "work/s3_rows.py; twins in work/s4_layer.py", "result": "confirmed"},
 {"claim": "Rev.11.9: RP has three words for the span (14-16), SBLGNT four with a signed word at 16; G2255 TBESG gloss column is \"half\".", "how": "work/s3_rows.py and work/s4_layer.py", "result": "confirmed"},
 {"claim": "Rev.11.12: rp word 1 V-AAI-1S with no twin; sbl word 1 V- 3AAI-P-- under a sign; kai_ekousa witness_disagreements records Rev.11.12 rp true, sbl false.", "how": "work/s4_layer.py; work/s3_rows.py", "result": "confirmed"},
 {"claim": "eis_tous_aionas_ton_aionon at Rev.10.6 has positions_rp internal.", "how": "work/s4_layer.py on rev_device_inventory.json", "result": "confirmed"},
 {"claim": "Every L2 and L2O CONFLICTS record is ruled: L2 has 1 and L2O has 6; no claim text is shared by the two lenses' layer_recheck lists (96 distinct keys), so disagreements were matched by row and field.", "how": "work/s4_layer.py", "result": "confirmed"},
 {"claim": "The twelve tokens of the five parse_disagreement groups carry the parse codes the lenses report.", "how": "work/s4_layer.py on W5_word_study.v1.jsonl", "result": "confirmed"},
 {"claim": "Tools on the private copy: check_tiling.py GREEN rc 0; _validate_writer_part_rev.py --part W5 GREEN rc 0 with two warnings (8:13 one-verse, 9:1-9:12 twelve verses); check_marks.py GREEN rc 0; run_validator_suite.py rc 0 with register FLAGS.", "how": "one shell call, outputs under work/t_*.txt", "result": "confirmed"},
 {"claim": "Every exact span of every order occurs exactly once in the field it names.", "how": "work/s5_build.py asserts", "result": "confirmed"},
]
UNC = [
 {"what": "The order to split W5-001 rests on reading section 2 ruling 2 and section 6 as binding on row shape. The strategy's device-onset rule says an onset family may open a row when the row before it has closed, and 8:6 carries no closing device; section 6's expected one-verse rows do not list 8:6. Three of four lenses raised nothing on the join.", "why_it_matters": "If the end review reads the strategy the other way, the two rows rejoin; the join's evidence is kept in the member row's rival so that nothing is lost either way."},
 {"what": "The split adds a row, so row ids and chunk_index_in_book shift inside W5 and, if the index runs across parts, after it.", "why_it_matters": "The renumbering is the fix-up's and the orchestrator's to carry; this lane did not read the writer brief's schema or the later parts."},
 {"what": "No section 6 unit_type fits a woe notice (11:14) or a readiness verse (8:6).", "why_it_matters": "Both rows will carry an ASSUMED type until the strategy's vocabulary is ruled; routed to the end review."},
 {"what": "The two woe notices are handled differently: 9:12 inside the fifth-trumpet row, 11:14 as its own row. The strategy's one-verse expectation (11:14 listed, 9:12 not) licenses it and the rows put the question to the end review.", "why_it_matters": "One principle for both notices would move a row seam in P17 or P19; not ordered here."},
 {"what": "Where the speech begun at 11:1 ends (11:3, 11:6 or 11:10) is not marked in the Greek; the row seams 11:2/11:3 and 11:6/11:7 fall where it may still run.", "why_it_matters": "A divided reading this lane does not adjudicate; the rows hold medium_low and FX-W5-14 installs the signal for each ending."},
 {"what": "w5_measure.py, which the rows name for two MEASURED claims, is not pinned; both claims were re-measured by this lane's own script and hold.", "why_it_matters": "The tier word names a script no reviewer of this part could open."},
 {"what": "L2O reports that the WEB supplies a speaker at 11:1 that neither Greek witness has and that rev_web_departures.v1.json does not list 11:1; L2O also reports that no W5 row carries the quotation re-check count of section 8 rule 2, and that it ran two read-only snippets from a heredoc.", "why_it_matters": "None was filed as a finding; the first two are class questions for the departure list and the writer brief, the third is a method breach of that lane for the orchestrator to weigh."},
 {"what": "Tokens of L2O's CONFLICTS records not re-measured by this lane: rp:Rev.10.10:25, rp:Rev.11.7:7, rp:Rev.11.10:2, rp:Rev.11.11:7, rp:Rev.11.11:22, rp:Rev.11.13:6 and their twins.", "why_it_matters": "The rulings on those claims do not depend on them: each goes to the end review as wording."},
 {"what": "The save-as-you-go files items.jsonl and cursor.json were written by the build script in one pass with the deliverable, not after each finding.", "why_it_matters": "A resumed lane would have found no partial units; disclosed as a departure from the brief's save rule."},
]
doc = {
 "attempt_id": "rev_review_pb_w5_a1", "execution_id": "rev_review_pb_w5_a1#e1", "book": "Rev", "lane": "PB", "part": "W5",
 "rows_file": {"path": "Rev/writer_landed/W5/W5_rows.jsonl", "sha256": pins[r"Rev\writer_landed\W5\W5_rows.jsonl"]},
 "lens_inputs": [{"lane": ln, "path": "Rev/review/landed/lens_%s_W5.json" % ln, "sha256": pins[r"Rev\review\landed\lens_%s_W5.json" % ln]} for ln in ("L1", "L1F", "L2", "L2O")],
 "verdict": "FIXUP",
 "rulings": rul,
 "corrections_in_order": [],
 "expected_rows_sha256_after": None,
 "fixup_orders": orders,
 "dismissed": dismissed,
 "for_fable_end_review": ffer,
 "layer_rulings": LR,
 "end_review": ER,
 "target_answers": TA,
 "verification": VER,
 "unresolved_uncertainty": UNC,
 "greek_collation": None,
 "e19_selfreport": "This lane ran no listing and no glob. Every file was opened or searched by its exact path as the brief names it; no existence check, directory listing, wildcard or recursive search was run, and no transcript or other lane's output was opened.",
 "limit": "one BOSS ruling on one part; candidate-only, non-authorizing research",
}
# greek collation over the whole document
GK = "\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E0F\u02BC\u2019"
RUN = re.compile("[%s][%s ,\u00b7\u0387;.]*[%s]|[%s]" % (GK, GK, GK, GK))
TOK = re.compile(r"\s*\((rp|sbl):(Rev\.\d+\.\d+)\)")
checked = bound = 0; bad = []
def walk(x):
    global checked, bound
    if isinstance(x, str):
        for m in RUN.finditer(x):
            g = m.group(0); checked += 1
            t = TOK.match(x, m.end())
            if t:
                bound += 1
                if g not in (RP if t.group(1) == "rp" else SBL)[t.group(2)]: bad.append((g, t.group(0)))
            else:
                if not any(g in v for w in (RP, SBL) for k, v in w.items() if re.match(r"Rev\.(8|9|10|11)\.", k)): bad.append((g, None))
    elif isinstance(x, list):
        for y in x: walk(y)
    elif isinstance(x, dict):
        for y in x.values(): walk(y)
walk(doc)
assert not bad, bad
doc["greek_collation"] = {"strings_checked": checked, "bound_to_a_token": bound, "all_found": True,
 "method": "work/s5_build.py: every Greek-script run in every string of this deliverable is tested as an exact substring of the verse line its following rp: or sbl: token names (Rev_rp.txt or Rev_sbl.txt), and a run with no token after it as an exact substring of some verse line of chapters 8 to 11 of either file. Every run was sliced by script from a witness line by word index or copied inside a row's own text; none was typed."}
data = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in data
open(TARGET, "wb").write(data)
with open(os.path.join(W, "items.jsonl"), "wb") as f:
    for r in rul:
        f.write((json.dumps(r, ensure_ascii=False) + "\n").encode("utf-8"))
open(os.path.join(W, "cursor.json"), "wb").write((json.dumps({"next": "DONE", "saved": len(rul)}) + "\n").encode("utf-8"))
from collections import Counter
print("written", TARGET, "bytes", len(data), "sha256", hashlib.sha256(data).hexdigest())
print("rulings", len(rul), dict(Counter(r["disposition"] for r in rul)), "orders", len(orders), "layer_rulings", len(LR), "greek runs", checked, "bound", bound)
for s in (new9, ins13, add116, new17, new17b):
    print("NEW:", s)
print("NEW18:", new18)
print("NEW19:", new19)
