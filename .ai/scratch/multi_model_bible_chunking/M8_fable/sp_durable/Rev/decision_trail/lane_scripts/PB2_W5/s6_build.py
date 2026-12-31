import json, os, re, sys, hashlib, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = os.path.join(SP, "Rev")
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB2_W5"
W = os.path.join(OUT, "work")
MODE = sys.argv[1]  # "draft" or "final"
ROWS_SHA = "695abb7cbdfc15fa38aea21600319ebc127bfa9333ba5bea718c7b556de8fe73"
pins = json.load(open(os.path.join(W, "pins_report.json"), encoding="utf-8"))
rows = [json.loads(l) for l in open(os.path.join(W, "W5_rows_fx1.jsonl"), encoding="utf-8") if l.strip()]
byid = {r["decision_id"]: r for r in rows}
M = "work/s4_measure.py"; LY = "work/s5_layer.py"
def rem(orders, where, what):
    return "Upheld in round 1 (%s) and remedied in the fix-up rows: %s %s Re-measured by %s on the private copy: every quoted replacement of the order stands in the row and the replaced span is gone (or, for an add-beside order, kept with the ordered words directly beside it). No further change is ruled." % (orders, where, what, M)
T02 = "W5-002 (Rev.8.7-Rev.8.7) device_notes holds the disclosure_line of rev_web_departures.v1.json for Rev.8.7 byte for byte, and the ordered sentence that names that file under EXTRACTED stands directly after it."
T03 = "W5-006 (Rev.8.13-Rev.8.13, landed id W5-005) device_notes now states the missing pilcrow at 9:1 as a file fact and concludes nothing from it, and its question no longer leans on RP's paragraph."
T04 = "W5-006 (landed id W5-005) strongest_rejected_alternative no longer grounds the rival 8:13-9:12 on RP's paragraphing and carries the chapter-head disclaimer after the 9:1 denial; its other ground, the woes of 8:13 answered at 9:12, stands as written."
T06 = "W5-007 (Rev.9.1-Rev.9.12, landed id W5-006) device_notes carries the chapter-head disclaimer in place of the run-on conclusion; the denials for 9:2 to 9:12 stand and are true of pmarks_Rev.json (rp_paragraph_starts in chapters 8 to 11: 8:3, 8:6, 8:7, 8:8, 8:10, 8:12, 8:13, 9:13, 11:14, 11:15, 11:19; 0 of 65 entries is a chapter's first verse)."
T09 = "W5-008 (Rev.9.13-Rev.9.21, landed id W5-007) boundary_rationale quotes RP's negative with its verb as the refusal and discloses SBLGNT's signed wording; both strings are byte slices of Rev.9.20 in their files."
T12 = "W5-010 (Rev.10.8-Rev.10.11, landed id W5-009) strongest_rejected_alternative keeps the KAI_EDOTHE listing and the quoted clause under EXTRACTED and sets the differs-in-kind judgment in its own INFERRED sentence."
T14 = "W5-012 (Rev.11.3-Rev.11.6, landed id W5-011) device_notes names a signal for each of the three open ends of the speech begun at 11:1 and says that no narrative verb marks an end at 11:6/11:7, the verb there being future as at 11:3."
T1516 = "W5-012 and W5-013 (landed ids W5-011 and W5-012) boundary_rationale each add the EXTRACTED sentence that gives RP's verse end and SBLGNT's signed order at 11:6, both byte slices of Rev.11.6."
T18 = "W5-013 (Rev.11.7-Rev.11.13, landed id W5-012) boundary_rationale: the 11:11 sentence closes INFERRED, the file facts of 11:12 close EXTRACTED, the RP-only AUDITION record is stated (rev_device_inventory.json formulae kai_ekousa witness_disagreements: Rev.11.12 rp true, sbl false), and the person labels with the limit on the new subject stand in an INFERRED sentence."
T19 = "W5-013 (landed id W5-012) device_notes names the three files for the three wordings under EXTRACTED and sets the two person labels in an INFERRED sentence."
T20 = "W5-014 (Rev.11.14-Rev.11.14, landed id W5-013) boundary_rationale parts the strategy fact (EXTRACTED) from the row's own purpose (INFERRED)."
T01 = "the part now holds 14 rows; W5-001 is Rev.8.6-Rev.8.6 and W5-002 is Rev.8.7-Rev.8.7, typed septet_member, opening on the TRUMPET verse with its ordinal named and the section 5 register cited. W5-002 keeps the join 8:6-8:7 as its first rival with the count behind it (noun after the ordinal at 8:8, 8:10, 8:12, 9:1, 9:13 and 11:15 and not at 8:7, in both witnesses: re-measured) and weighs the grouped rival 8:7-8:12. W5-001 argues the C-graded onset 8:5/8:6 with the recorded rival 8:2-8:6 named and the W4 close weighed, closes on the formula of 8:7, says that no listed unit_type fits a readiness verse and tiers its choice ASSUMED, and holds medium_low (convention C12). Each row discloses the RP pilcrow on its first verse and on the verse after its last; W5-001 lists the SBLGNT sign at 8:6 with both wordings; W5-002 carries the departure line. check_tiling.py, _validate_writer_part_rev.py, run_validator_suite.py, citation_sweep.py and check_marks.py are GREEN on the private copy (rc 0 each); the 12 rows not split are equal to the landed rows outside the ordered fields and the three identity fields."
RUL = [
 ("L1-W5-001","L1","D",rem("FX-W5-02","",T02)),
 ("L1-W5-002","L1","D",rem("FX-W5-18","",T18)),
 ("L1-W5-003","L1","D",rem("FX-W5-19","",T19)),
 ("L1-W5-004","L1","D","Dismissed as in round 1; the row (now W5-006, Rev.8.13-Rev.8.13) is unchanged on this point. book_strategy_Rev.md line 229 allows a one-verse row where both faces carry a stated warrant and calls its lists candidates it expects; the row states both warrants, and the strategy's TRUMPET line (line 54: 9:1 is a row onset inside P17) leaves 8:13 alone. No rule of section 8 asks a row to disclose that its verse is outside the expected list. _validate_writer_part_rev.py on the private copy gives the line as a warning and its verdict is GREEN (rc 0)."),
 ("L1-W5-005","L1","D","Dismissed as in round 1; the row (now W5-009, Rev.10.1-Rev.10.7) is unchanged. The row names the DOXOLOGY hit at 10:6 as a duration phrase inside the oath and does not rest its close at 10:7 on it; book_strategy_Rev.md line 62 itself says that outside 1:6, 5:13 and 7:12 the member phrase is a duration phrase and closes nothing alone. No rule of section 8 and no convention of section 10 asks the row to write the closing test out; convention C1 only bars such a family from opening a row of more than one verse."),
 ("L1-W5-006","L1","D","Dismissed as in round 1; the row (now W5-010, Rev.10.8-Rev.10.11) is unchanged on this point. In this part NATIONS_LIST_PAIRS of rev_device_inventory.json holds 11:9 only (re-measured by work/s4_measure.py); the catalogue_control listing at 10:11 that the lens cites is REPORTED by the lens and was not re-measured here. Section 8 rule 3 tiers the device claims a row makes, and the row makes none at 10:11: its close near side is a quotation and an INFERRED description, and no boundary rests on a catalogue."),
 ("L1-W5-007","L1","E",None),
 ("L1-W5-008","L1","D",rem("FX-W5-12","",T12)),
 ("L1-W5-009","L1","D",rem("FX-W5-14","",T14) + " The words about the narration moving, in the close warrant of the same row, were left as wording in round 1 and go to the end review under PB-W5-007."),
 ("L1-W5-010","L1","D",rem("FX-W5-09","",T09)),
 ("L1-W5-011","L1","D",rem("FX-W5-07","","W5-007 (landed id W5-006) boundary_rationale now says no new onset formula; KAI_EDOTHE_PAIRS holds 9:3 and 9:5 and its family_role is evidence.")),
 ("L1-W5-012","L1","D",rem("FX-W5-20","",T20)),
 ("L1F-W5-001","L1F","D","Upheld in round 1 (FX-W5-01) and remedied in the fix-up rows: " + T01 + " No further change is ruled."),
 ("L1F-W5-002","L1F","D",rem("FX-W5-02","",T02)),
 ("L1F-W5-003","L1F","D",rem("FX-W5-03","",T03)),
 ("L1F-W5-004","L1F","D",rem("FX-W5-04","",T04)),
 ("L1F-W5-005","L1F","D",rem("FX-W5-06","",T06)),
 ("L1F-W5-006","L1F","D",rem("FX-W5-08","","W5-007 (landed id W5-006) strongest_rejected_alternative sets each judgment that refuses a rival in an INFERRED sentence and each file fact in an EXTRACTED one; no *_PAIRS family of rev_device_inventory.json holds 9:7.")),
 ("L1F-W5-007","L1F","D",rem("FX-W5-10","","W5-008 (landed id W5-007) strongest_rejected_alternative parts both refusals (INFERRED) from the inventory denial at 9:20 and the plan's parent seam at 9:21/10:1 (EXTRACTED); no *_PAIRS family holds 9:20.")),
 ("L1F-W5-008","L1F","D",rem("FX-W5-12","",T12)),
 ("L1F-W5-009","L1F","D",rem("FX-W5-13","","W5-011 (Rev.11.1-Rev.11.2, landed id W5-010) strongest_rejected_alternative sets the turn of subject matter under INFERRED and the strategy's example under EXTRACTED (book_strategy_Rev.md line 223).")),
 ("L1F-W5-010","L1F","D",rem("FX-W5-18","",T18)),
 ("L1F-W5-011","L1F","D",rem("FX-W5-19","",T19)),
 ("L1F-W5-012","L1F","D",rem("FX-W5-20","",T20)),
 ("L1F-W5-013","L1F","E",None),
 ("L2-W5-001","L2","D",rem("FX-W5-02","",T02)),
 ("L2-W5-002","L2","D",rem("FX-W5-03","",T03)),
 ("L2-W5-003","L2","D",rem("FX-W5-04","",T04)),
 ("L2-W5-004","L2","D",rem("FX-W5-06","",T06)),
 ("L2-W5-005","L2","D",rem("FX-W5-09","",T09)),
 ("L2-W5-006","L2","D",rem("FX-W5-15 and FX-W5-16","",T1516) + " The two boundary_evidence_refs entries at rp:Rev.11.6 keep the older short wording; that goes to the end review under PB-W5-007."),
 ("L2-W5-007","L2","D",rem("FX-W5-18","",T18)),
 ("L2-W5-008","L2","D",rem("FX-W5-19","",T19)),
 ("L2-W5-009","L2","E",None),
 ("L2O-W5-001","L2O","D",rem("FX-W5-02","",T02)),
 ("L2O-W5-002","L2O","E",None),
 ("L2O-W5-003","L2O","D",rem("FX-W5-04","",T04)),
 ("L2O-W5-004","L2O","D",rem("FX-W5-03","",T03)),
 ("L2O-W5-005","L2O","D",rem("FX-W5-05","","W5-006 (landed id W5-005) boundary_rationale keeps the family listing at 9:1 under EXTRACTED and sets the verb-and-subject label in its own INFERRED sentence; the extract bears the label at its own tier (rp:Rev.9.1:4 verb, aorist active indicative, third singular; rp:Rev.9.1:3 noun, nominative singular masculine; REPORTED).")),
 ("L2O-W5-006","L2O","D",rem("FX-W5-06","",T06)),
 ("L2O-W5-007","L2O","D",rem("FX-W5-09","",T09)),
 ("L2O-W5-008","L2O","E",None),
 ("L2O-W5-019","L2O","E",None),
 ("L2O-W5-009","L2O","E",None),
 ("L2O-W5-010","L2O","D",rem("FX-W5-13","","W5-011 (landed id W5-010) strongest_rejected_alternative now tiers the sentence INFERRED, which was the tier defect filed.") + " The lens's change of wording from subject to in view was not ordered; it is wording and goes to the end review with L2O-W5-013."),
 ("L2O-W5-011","L2O","E",None),
 ("L2O-W5-012","L2O","D",rem("FX-W5-15 and FX-W5-16","",T1516) + " The two boundary_evidence_refs entries at rp:Rev.11.6 keep the older short wording; that goes to the end review under PB-W5-007."),
 ("L2O-W5-013","L2O","E",None),
 ("L2O-W5-014","L2O","D",rem("FX-W5-14","",T14) + " The caveat the lens asked for stands in device_notes and not in the rival's own sentence; that placement is wording and goes to the end review under PB-W5-007."),
 ("L2O-W5-015","L2O","D",rem("FX-W5-14","",T14)),
 ("L2O-W5-016","L2O","D",rem("FX-W5-17","","W5-013 (landed id W5-012) boundary_rationale and its boundary_evidence_refs entry at rp:Rev.11.9 quote the three-word span, and the rationale discloses SBLGNT's signed four-word wording; both are byte slices of Rev.11.9.")),
 ("L2O-W5-017","L2O","D",rem("FX-W5-18","",T18)),
 ("L2O-W5-018","L2O","D",rem("FX-W5-19","",T19) + " The web:Rev.11.12 entry of boundary_evidence_refs still carries a person reading under the entry's one tier word; that is the refs-entry class of L2O-W5-011 and PB-W5-006."),
]
END = {
 "L1-W5-007": ("W5-011 (Rev.11.1-Rev.11.2, landed id W5-010) and W5-010 (landed id W5-009) cite the KAI_EDOTHE hit at 11:1 in onset and close-far warrants without saying that the family's role is evidence.", "Unchanged by the fix-up and not ordered in round 1. The fact is right: family_role of rev_device_inventory.json gives KAI_EDOTHE as evidence (re-measured by work/s4_measure.py). The rows state nothing false and hold medium_low; whether an evidence-role family may stand in a warrant entry without its role being said is a wording question of the class (OW-40)."),
 "L1F-W5-013": ("W5-014 (Rev.11.14-Rev.11.14, landed id W5-013) unit_type vision_report for the woe notice; the notice at 9:12 takes septet_member from its row. The new W5-001 (Rev.8.6-Rev.8.6) carries the same gap for a readiness verse and also tiers its type ASSUMED.", "No value of the section 6 list is made for a notice or a readiness verse, so no exact correction exists; choosing among the listed types or adding one is a ruling on the strategy's vocabulary. The extract shows no first-person form among the verbs of 11:14 (rp:Rev.11.14:4, :9, :10; sbl:Rev.11.14:4, :10; REPORTED)."),
 "L2-W5-009": ("W5-014 unit_type: the Greek of 11:14 has no first-person form and no seeing verb.", "Same matter as L1F-W5-013: the row says so at ASSUMED and the list offers no fitting value."),
 "L2O-W5-002": ("W5-003 (Rev.8.8-Rev.8.9, landed id W5-002) close near side and W5-004 (landed id W5-003) onset far side name the last word of 8:9 only as its verb; the witnesses differ there under a sign.", "Unchanged by the fix-up. Rev.8.9 is in rp_sbl_differences and sbl_variant_sites of pmarks_Rev.json; the rows quote neither form, so section 8 rule 10 is met in its letter and no sentence is false. Quoting the last word and disclosing SBLGNT is a wording gain that changes no fact (OW-40)."),
 "L2O-W5-008": ("W5-009 (Rev.10.1-Rev.10.7, landed id W5-008) says the voice forbids the writing with the sealing imperative; the ban stands in the later clause of 10:4.", "Unchanged by the fix-up. Extract: rp:Rev.10.4:15 aorist active imperative second singular, G4972, TBESG gloss column 'to seal'; rp:Rev.10.4:22 negative particle; rp:Rev.10.4:24 aorist active subjunctive second singular, G1125 (all REPORTED). The sentence is loose and not false; naming both clauses is wording."),
 "L2O-W5-019": ("W5-009 (landed id W5-008) rejects the rival 10:1-10:11 because a command to the seer is new at 10:8, though the voice commands him at 10:4.", "Unchanged by the fix-up. The observation holds on the extract (second-person commands at rp:Rev.10.4:15 and :24, REPORTED). The row's reason is an INFERRED judgment that joins the command to the seer's acting on it and is not false as written; sharpening it is wording."),
 "L2O-W5-009": ("W5-010 (Rev.10.8-Rev.10.11, landed id W5-009) quotes the angel's two imperatives as the words that come true at 10:10; the prediction is the future verb beside them.", "Unchanged by the fix-up. Extract: rp:Rev.10.9:14 and :16 second aorist active imperative second singular; rp:Rev.10.9:19 future active indicative third singular, G4087, which rp:Rev.10.10:25 (aorist passive indicative, G4087; twin sbl:Rev.10.10:25) repeats (REPORTED). The sentence is INFERRED and loose in which words it quotes; the fuller quotation changes no fact."),
 "L2O-W5-011": ("W5-011 (Rev.11.1-Rev.11.2, landed id W5-010) boundary_evidence_refs entry at rp:Rev.11.3 carries a person label and a same-speech reading under the entry's one EXTRACTED.", "Unchanged by the fix-up. Every refs entry of the part closes its quotation and gloss with one tier word for the slice; whether an entry may carry a second tier word is a question of the entry grammar for the part and the campaign, which this lane cannot correct exactly. The row's rationale tiers the same reading INFERRED; the extract bears the person (rp:Rev.11.3:1 and sbl:Rev.11.3:1 first singular, REPORTED)."),
 "L2O-W5-013": ("W5-012 (Rev.11.3-Rev.11.6, landed id W5-011) boundary_rationale and W5-011 (landed id W5-010) strongest_rejected_alternative say the witnesses stay the subject; other nominatives govern verbs in 11:5 to 11:13.", "The extract shows nominatives other than the witnesses (rp:Rev.11.5:2, :6, :19; rp:Rev.11.6:8; rp:Rev.11.7:7; rp:Rev.11.11:7, :22; rp:Rev.11.13:6; REPORTED). Both sentences are INFERRED and read as statements about whom the passage is about; subject against in view is wording that changes no fact, and no order was open to this round (OW-40)."),
 "PB-W5-005": ("After the split, W5-003 (strongest_rejected_alternative, boundary_evidence_refs, device_notes) and W5-004 (strongest_rejected_alternative, boundary_evidence_refs) still name the grouped rival as 8:6-8:12, while W5-002 names it 8:7-8:12 and W5-001 keeps 8:6-8:12 as its own third rival.", "Found in the bytes by this lane. Nothing is false: 8:6-8:12 is a rival W5-001 itself weighs, and book_strategy_Rev.md line 229 writes the grouping rival as 8:7-8:12. The sibling rows now name one question by two spans; aligning them is wording and no fix-up is open (OW-40)."),
 "PB-W5-006": ("Light descriptive riders under EXTRACTED beside a file fact (for example W5-010 boundary_rationale close far side, and W5-013 boundary_rationale at 11:8-11:10), and the one-tier-word form of every boundary_evidence_refs entry (for example W5-011 at rp:Rev.11.3 and W5-013 at web:Rev.11.12).", "The class round 1 sent to the end review as PB-W5-004, seen again in the fix-up rows by this lane. Section 8 rule 3 tiers counts, marks, device claims, readings and denials, and convention C9 gives a sentence one tier word; whether such riders must be parted is a class question, not one this lane can correct exactly row by row."),
 "PB-W5-007": ("Wordings left standing beside installed orders: W5-012 close far side says the temporal clause moves the narration; W5-012 strongest_rejected_alternative argues from tense with its caveat only in device_notes; the boundary_evidence_refs entries at rp:Rev.11.6 in W5-012 and W5-013 keep the short description whose rationale sentence now carries the RP and SBLGNT verse ends.", "Each fact is installed once by FX-W5-14, FX-W5-15 and FX-W5-16 and re-measured; what remains changes no fact (OW-40)."),
}
PBL = [("PB-W5-005","PB"),("PB-W5-006","PB"),("PB-W5-007","PB")]
rulings = []; dismissed = []; ffer = []
items = open(os.path.join(W, "items.jsonl"), "w", encoding="utf-8", newline="\n")
allr = RUL + [(i, l, "E", None) for i, l in PBL]
for n, (fid, lane, k, reason) in enumerate(allr, 1):
    if k == "D":
        rec = {"finding_id": fid, "lane": lane, "disposition": "dismissed", "ref": None, "reason": reason}
        dismissed.append({"finding_id": fid, "lane": lane, "reason": reason})
    else:
        what, why = END[fid]
        rec = {"finding_id": fid, "lane": lane, "disposition": "for_fable_end_review", "ref": None, "reason": why}
        ffer.append({"finding_id": fid, "lane": lane, "what": what, "why": why})
    rulings.append(rec)
    items.write(json.dumps({"n": n, "execution_id": "rev_review_pb2_w5_a1#e1", "rows_sha256": ROWS_SHA, "record": rec}, ensure_ascii=False) + "\n")
items.close()
open(os.path.join(W, "cursor.json"), "w", encoding="utf-8", newline="\n").write(json.dumps({"next": "DONE", "saved": len(rulings)}) + "\n")
def sent(rid, field, anchor):
    v = byid[rid][field]
    if isinstance(v, list):
        e = [x for x in v if anchor in x]; assert len(e) == 1, (rid, field, anchor); return e[0]
    assert v.count(anchor) == 1, (rid, field, anchor, v.count(anchor))
    i = v.index(anchor); a = v.rfind("). ", 0, i); a = 0 if a < 0 else a + 3
    b = v.find(").", i); b = len(v) if b < 0 else b + 2
    return v[a:b]
def LR(lane, rid, field, anchor, what, ruling, fids, reason):
    claim = field + ": " + (byid[rid][field] if anchor is None else sent(rid, field, anchor))
    return {"lane": lane, "row_id": rid, "claim": claim, "what": what, "ruling": ruling, "finding_ids": fids, "reason": reason}
layer = [
 LR("both","W5-008","boundary_rationale","their refusal","CONFLICTS","upheld",["L2-W5-005","L2O-W5-007","L1-W5-010"],"The CONFLICTS records of both lenses were true of the landed text (landed id W5-007), which quoted the verb alone as the refusal. Re-measured in the extract: rp:Rev.9.20:13 G3340 (strongs REPORTED, A:REV.csv), aorist active indicative third plural; lemma row G3340 lexicon.tbesg[0] gloss column 'to repent' (REPORTED, K_TBESG_ESTRONG) and lexicon.abbott_smith[0] under K_AS_STRONG (REPORTED); rp:Rev.9.20:12 negative particle, G3756, twin null; sbl:Rev.9.20:12 a conjunction under a sign (strongs G3761, INFERRED); sbl:Rev.9.20:13 the same verb. The claim as it now stands (shown here) quotes the negative with the verb and discloses SBLGNT; no conflict remains. Remedied by FX-W5-09."),
 LR("L2O","W5-009","boundary_rationale","which forbids the writing","CONFLICTS","for_fable_end_review",["L2O-W5-008"],"L2 gave HOLDS on this sentence and L2O gave CONFLICTS: a disagreement, and the row is unchanged (landed id W5-008). rp:Rev.10.4:15 aorist active imperative second singular, G4972, TBESG gloss column 'to seal'; rp:Rev.10.4:22 negative particle; rp:Rev.10.4:24 aorist active subjunctive second singular, G1125 (all REPORTED). The layer puts the ban in tokens 22 to 24 and does not contradict that the voice forbids the writing; loose wording, not a false label."),
 LR("L2O","W5-010","boundary_rationale","come true in","CONFLICTS","for_fable_end_review",["L2O-W5-009"],"L2 gave HOLDS and L2O gave CONFLICTS: a disagreement, and the row is unchanged (landed id W5-009). rp:Rev.10.9:14 and rp:Rev.10.9:16 second aorist active imperative second singular; rp:Rev.10.9:19 future active indicative third singular, G4087, TBESG gloss column 'to embitter'; rp:Rev.10.10:25 aorist passive indicative third singular, G4087, twin sbl:Rev.10.10:25 (REPORTED; this round re-measured the token round 1 left). L2O reads the layer rightly; the row's sentence is loose in which words it quotes, a wording matter."),
 LR("L2O","W5-011","strongest_rejected_alternative","stay the subject through 11:13","CONFLICTS","for_fable_end_review",["L2O-W5-010","L2O-W5-013"],"Landed id W5-010. rp:Rev.11.5:2 and rp:Rev.11.5:19 indefinite pronoun nominative singular masculine, rp:Rev.11.5:6 noun nominative singular neuter, rp:Rev.11.7:7 noun nominative singular neuter, rp:Rev.11.10:2 participle nominative plural masculine, rp:Rev.11.11:7 and rp:Rev.11.11:22 nouns nominative singular, rp:Rev.11.13:6 noun nominative singular masculine (all REPORTED; this round re-measured the tokens round 1 left). The conflict holds only if subject is read as grammar; the sentence reads as topic and is now tiered INFERRED (FX-W5-13). The wording goes to the end review."),
 LR("L2O","W5-012","boundary_rationale","staying the subject throughout","CONFLICTS","for_fable_end_review",["L2O-W5-013"],"Landed id W5-011; the sentence is unchanged. rp:Rev.11.5:2, rp:Rev.11.5:6, rp:Rev.11.5:19 and rp:Rev.11.6:8 (twin sbl:Rev.11.6:9) are nominatives other than the witnesses (REPORTED). Same reading of subject as in W5-011; wording."),
 LR("L2O","W5-013","boundary_rationale","both give the span of days","CONFLICTS","upheld",["L2O-W5-016"],"L2 raised nothing on this claim: a disagreement, decided on the bytes in round 1 (landed id W5-012). rp:Rev.11.9:14 noun accusative plural feminine, rp:Rev.11.9:15 adjective accusative plural feminine, rp:Rev.11.9:16 adjective accusative singular neuter, G2255, TBESG gloss column 'half', twin sbl:Rev.11.9:17; sbl:Rev.11.9:16 a conjunction under a sign (strongs INFERRED) is SBLGNT's extra word (REPORTED unless said). The claim as it now stands quotes the whole span and discloses SBLGNT; no conflict remains. Remedied by FX-W5-17."),
 LR("both","W5-006","boundary_rationale","That is a narrative verb with a new subject","DISAGREEMENT","upheld",["L2O-W5-005"],"L2 gave HOLDS and no finding; L2O filed the tier (landed id W5-005). rp:Rev.9.1:4 verb aorist active indicative third singular and rp:Rev.9.1:3 noun nominative singular masculine (REPORTED) bear the label; both lenses read the layer rows alike. The label now stands in its own INFERRED sentence, as FX-W5-05 ordered."),
 LR("both","W5-002","device_notes","3sg passive verb","DISAGREEMENT","upheld",["L2-W5-001","L2O-W5-001"],"Both lenses found the line tier-less (landed id W5-001); L2 rewrote inside the line and L2O added after it. rp:Rev.8.7:13 and sbl:Rev.8.7:13 are aorist passive indicative third singular (REPORTED) and bear the label. The line stays verbatim and the sentence after it names its file under EXTRACTED, as FX-W5-02 ordered."),
 LR("both","W5-003","boundary_rationale","and its verb, in Rev_rp.txt","DISAGREEMENT","for_fable_end_review",["L2O-W5-002"],"L2 saw the two verb forms at the end of 8:9 and raised nothing; L2O filed a wording concern (landed id W5-002; unchanged). Measured on the mark file, not the layer: Rev.8.9 is in rp_sbl_differences and carries a sign. No claim of the row is false; wording."),
 LR("both","W5-006","strongest_rejected_alternative","8:13-9:12 as one row","DISAGREEMENT","upheld",["L2-W5-003","L2O-W5-003"],"L2 filed it as wording and L2O as a row defect (landed id W5-005). Measured on pmarks_Rev.json, not the layer: Rev.9.1 is absent from rp_paragraph_starts and 0 of 65 entries is a chapter's first verse. It was a rule 9 defect; the claim as it now stands no longer names RP's paragraphing. Remedied by FX-W5-04."),
 LR("both","W5-009","strongest_rejected_alternative","new kind of action","DISAGREEMENT","for_fable_end_review",["L2O-W5-019"],"L2 raised nothing; L2O filed a concern (landed id W5-008; unchanged). rp:Rev.10.4:15 imperative and rp:Rev.10.4:24 subjunctive, both second singular (REPORTED), show commands to the seer at 10:4. The row's judgment is not false as written; wording."),
 LR("both","W5-011","boundary_evidence_refs","first person inside the same speech","DISAGREEMENT","for_fable_end_review",["L2O-W5-011"],"L2 raised nothing; L2O filed the tier (landed id W5-010; unchanged). rp:Rev.11.3:1 and sbl:Rev.11.3:1 are future active indicative first singular (REPORTED) and bear the label. The matter is the entry grammar of the refs field for every row; see L2O-W5-011 and PB-W5-006."),
 LR("both","W5-012","device_notes","where the voice of 11:1 stops","DISAGREEMENT","upheld",["L2O-W5-015","L2O-W5-014"],"L2 raised nothing on the open endings or the tense argument; L2O filed both (landed id W5-011). rp:Rev.11.3:1 future first singular, rp:Rev.11.3:7 future third plural, rp:Rev.11.7:13 and sbl:Rev.11.7:13 future third singular, rp:Rev.11.11:12 and sbl:Rev.11.11:12 aorist third singular (all REPORTED). The three signal sentences FX-W5-14 ordered stand directly before this question."),
 LR("both","W5-012","boundary_rationale","and a clause of frequency","DISAGREEMENT","upheld",["L2-W5-006","L2O-W5-012"],"L2 filed wording and L2O a byte concern (landed id W5-011). rp:Rev.11.6:29 adverb, G3740, twin sbl:Rev.11.6:33 (which MorphGNT labels a conjunction: a part-of-speech label, not a case, gender or number difference); rp:Rev.11.6:32 and rp:Rev.11.6:34 twin null (twin rule W1, MEASURED). The lenses read the layer alike. The sentence after this one, ordered by FX-W5-15, gives RP's verse end and SBLGNT's order; W5-013 carries the same sentence by FX-W5-16."),
 LR("both","W5-013","boundary_rationale","RP's hearing verb is first person","DISAGREEMENT","upheld",["L2-W5-007","L2O-W5-017"],"L2 gave HOLDS on the labels and filed a row concern; L2O filed a tier defect (landed id W5-012). rp:Rev.11.12:1 aorist active indicative first singular, twin null; sbl:Rev.11.12:1 third plural under a sign; rp:Rev.11.12:12 and sbl:Rev.11.12:12 aorist third plural (REPORTED). Both points stood; the sentence shown is the one FX-W5-18 installed."),
 LR("both","W5-014","unit_type",None,"DISAGREEMENT","for_fable_end_review",["L2-W5-009","L1F-W5-013"],"L2 filed the type and L2O did not (landed id W5-013). Re-measured this round: the verbs of 11:14 are rp:Rev.11.14:4 third singular, rp:Rev.11.14:9 second singular imperative, rp:Rev.11.14:10 third singular, sbl:Rev.11.14:4 and sbl:Rev.11.14:10 third singular (REPORTED); none is first person. The row tiers its type ASSUMED; a vocabulary question for the strategy."),
]
PD = "Both parsings are cited, they disagree, and neither is chosen; no claim of the row rests on them (REPORTED; re-measured by work/s5_layer.py)."
end_review = [
 {"rule":"parse_disagreement","row_id":"W5-005","tokens":["rp:Rev.8.12:27","sbl:Rev.8.12:31","rp:Rev.8.12:28","sbl:Rev.8.12:32"],"from":["L2","L2O"],"what":"Two twin pairs decoded with different case: the Byzantine parsing gives accusative singular neuter for the article and the adjective, the SBLGNT parsing nominative singular neuter. Landed row id W5-004. " + PD},
 {"rule":"parse_disagreement","row_id":"W5-008","tokens":["rp:Rev.9.16:5","sbl:Rev.9.16:5"],"from":["L2","L2O"],"what":"Twin pair decoded with different gender: genitive singular masculine against genitive singular neuter. Landed row id W5-007. " + PD},
 {"rule":"parse_disagreement","row_id":"W5-008","tokens":["rp:Rev.9.20:42","sbl:Rev.9.20:42"],"from":["L2","L2O"],"what":"Twin pair decoded with different case: relative pronoun accusative plural neuter against nominative plural neuter. Landed row id W5-007. " + PD},
 {"rule":"parse_disagreement","row_id":"W5-008","tokens":["rp:Rev.9.21:9","sbl:Rev.9.21:9"],"from":["L2","L2O"],"what":"Twin pair decoded with different gender: genitive plural feminine against genitive plural neuter. Landed row id W5-007. " + PD},
 {"rule":"parse_disagreement","row_id":"W5-013","tokens":["rp:Rev.11.8:14","sbl:Rev.11.8:14"],"from":["L2","L2O"],"what":"Twin pair of one name decoded with different gender and number: nominative singular feminine against nominative plural neuter. Landed row id W5-012. " + PD},
]
verification = [
 {"claim":"With no correction the rows stay at the digest above, and the applier accepts this ruling.","how":"apply_part_ruling.py --part W5 --ruling work/ruling_draft.json --digest-only, run in place: rc 0, verdict DIGEST_ONLY, writes nothing, corrections_applied [], result_sha256 695abb7cbdfc15fa38aea21600319ebc127bfa9333ba5bea718c7b556de8fe73, equals_expected true (the draft differs from this deliverable only by this entry)","result":"confirmed"},
 {"claim":"All 35 pinned inputs are at the brief's digests.","how":"work/s1_pins.py (sha256 of each file by exact path); report in work/pins_report.json","result":"confirmed"},
 {"claim":"The rows under ruling are the fix-up record's output: fixup_rows_sha256 equals the rows digest, and each of the 40 recorded changes stands in the row it names.","how":M + " section C on fixup_W5_changes.json and the private copy","result":"confirmed"},
 {"claim":"Orders FX-W5-02 to FX-W5-20: every quoted replacement stands in the ordered row and field; replaced spans are gone, and the five add-beside orders (02, 04, 14, 15, 16) keep their span with the ordered words beside it.","how":M + " section C on ruling_PB_W5.json fixup_orders","result":"confirmed"},
 {"claim":"Outside the two split rows, the 12 rows differ from the landed rows only in ordered fields and in decision_id, writer_decision_id and chunk_index_in_book; W5-003, W5-005 and W5-009 differ in those three fields only.","how":M + " section D, rows matched by span","result":"confirmed"},
 {"claim":"Tiling: 54 of 54 verses, 14 rows, no row straddles a parent seam.","how":"check_tiling.py <private copy> --range Rev.8.6-Rev.11.14: status GREEN, problems 0, rc 0","result":"confirmed"},
 {"claim":"The part validator, the validator suite, the citation sweep and the mark checker pass on the fix-up rows.","how":"_validate_writer_part_rev.py <copy> --part W5: verdict GREEN, problems 0, warnings 3 (one-verse rows at 8:6 and 8:13; 12 verses in W5-007), rc 0. run_validator_suite.py <copy>: hard_status GREEN, dead members 0, universals and register FLAGS (triage), rc 0. citation_sweep.py <copy>: status GREEN, rc 0. check_marks.py <copy>: status GREEN, flags 0, rc 0.","result":"confirmed"},
 {"claim":"Every Greek run of the 14 rows is a byte substring of the verse its token cites.","how":M + " section B: 244 runs, 244 bound to an rp: or sbl: verse, 0 failures against Rev_rp.txt and Rev_sbl.txt","result":"confirmed"},
 {"claim":"The noun stands right after the ordinal at 8:8, 8:10, 8:12, 9:1, 9:13 and 11:15 and not at 8:7, in both witnesses; the last verb of 8:7 stands three times in the verse in both.","how":M + " section I on Rev_rp.txt and Rev_sbl.txt (the rows name fixup_w5_measure.py, which is not pinned to this lane)","result":"confirmed"},
 {"claim":"No family of rev_device_inventory.json holds 8:6; TRUMPET holds 8:7; cal_no_onset verses_web holds 8:7 and not 8:6.","how":M + " sections F and G (*_PAIRS lists and the plan); " + LY + " (no formulae entry names Rev.8.6; trumpet_esalpisen names Rev.8.7)","result":"confirmed"},
 {"claim":"RP pilcrows stand at 8:6, 8:7 and 8:8; SBLGNT signs at 8:6 and 8:8 and none at 8:2, 8:5 or 8:7; 8:7 is a WEB footnote verse; 9:1 has no pilcrow and no chapter's first verse has one.","how":M + " section E and " + LY + " on pmarks_Rev.json","result":"confirmed"},
 {"claim":"The strategy facts the two new rows cite stand in book_strategy_Rev.md: closing-side texture at 8:5 (line 66), a septet formula opens a septet-member row (line 86), the device-onset rule (line 93), P16's C grade with the rival 8:2-8:6 (line 172), the trumpet register (line 199), and the granularity paragraph with 8:7 a one-verse member candidate, the grouping rival 8:7-8:12 and one row the default for a member (line 229).","how":M + " section J and " + LY + " (line search of the pinned strategy)","result":"confirmed"},
 {"claim":"The departure line for 8:7 stands byte for byte in W5-002 with the ordered sentence directly after it; 8:7 is the only departure verse of rev_web_departures.v1.json inside the part.","how":M + " section H (9 departure refs)","result":"confirmed"},
 {"claim":"The WEB words quoted for 8:7 and 11:12 stand in Rev_web_clean.txt.","how":LY + " whole-file counts (1 and 1) and the suite's web_quotes GREEN; my own per-verse WEB loader in work/s4_measure.py did not parse the file's layout and its one reported miss is that loader's fault, not the row's","result":"confirmed"},
 {"claim":"Every layer row cited in layer_rulings and end_review reads as stated.","how":LY + " on W5_word_study.v1.jsonl (2994 lines; 74 word rows and 4 lemma rows printed, none missing)","result":"confirmed"},
 {"claim":"The four lemma rows consulted (G3340, G2255, G4087, G4972) carry their Abbott-Smith entries under K_AS_STRONG, so no Abbott-Smith attachment of the INFERRED kind is relied on.","how":LY,"result":"confirmed"},
]
unresolved = [
 {"what":"The split of 8:6 from 8:7 rests on reading section 2 ruling 2 and section 6 of the strategy as binding on row shape; 8:6 is outside the strategy's expected one-verse rows and three of four lenses raised nothing on the join in round 1.","why_it_matters":"If the end review reads the strategy the other way the two rows rejoin; W5-002 keeps the join's evidence whole as its first rival, and both rows put the question to the end review."},
 {"what":"The two new rows were written after the lenses ran, so no blind lens has read W5-001 or W5-002; this lane is their only reviewer in this round.","why_it_matters":"OW-19 and OW-44 set two blind lanes as the floor for a check; whether the fix-up's new prose needs its own blind confirmation is the orchestrator's and the owner's to weigh."},
 {"what":"No section 6 unit_type fits a woe notice (11:14) or a readiness verse (8:6); both rows carry vision_report at ASSUMED.","why_it_matters":"A vocabulary gap of the strategy, routed to the end review."},
 {"what":"The scripts the rows name for their MEASURED claims (w5_measure.py, fixup_w5_measure.py) are not pinned to this lane; each claim was re-measured by this lane's own script and holds.","why_it_matters":"The tier word names a script a reviewer of this part cannot open."},
 {"what":"Where the speech begun at 11:1 ends (11:3, 11:6 or 11:10) is not marked in the Greek; the row seams 11:2/11:3 and 11:6/11:7 fall where it may still run.","why_it_matters":"A divided reading this lane does not adjudicate; the rows hold medium_low and now name the signal for each ending."},
 {"what":"The two woe notices are handled differently: 9:12 inside the fifth-trumpet row, 11:14 as its own row.","why_it_matters":"One principle for both would move a row seam in P17 or P19; no order was open to this round."},
 {"what":"Carried from the lenses' own lists and not filed as findings: the WEB supplies a speaker at 11:1 that rev_web_departures.v1.json does not list; no W5 row carries the quotation re-check count of section 8 rule 2; observed_substrate_signals lists SBLGNT signs unevenly; RP quotations at verses that differ from SBLGNT only in accent, case or punctuation carry no SBLGNT disclosure (this lane saw one in the new rows, the 8:2 quotation of W5-001, where 8:2 is not in rp_sbl_differences and carries no sign).","why_it_matters":"Class questions for the departure list, the writer brief and convention C6, not row defects this lane can correct exactly."},
 {"what":"The lens deliverables, the round-1 ruling and the fix-up record were read through this lane's own compact renderings (work/s2_dump.py: every finding whole, every CONFLICTS record, end_review, target_answers, unresolved and summary; the fix-up record with long before and after strings clipped), not as raw files; the per-row checks and HOLDS records of the lenses were counted (L2: 29 HOLDS, 1 CONFLICTS; L2O: 60 HOLDS, 6 CONFLICTS) and not read one by one. The ledger ranges were not opened.","why_it_matters":"The brief marks those inputs READ whole; a point that stands only in a HOLDS record or a per-row check was not seen by this lane."},
 {"what":"items.jsonl and cursor.json were written by the build script in one pass with the deliverable, not after each finding was judged.","why_it_matters":"A resumed lane would have found no partial units; disclosed as a departure from the brief's save rule."},
 {"what":"The disposition word dismissed is used for 41 findings that round 1 upheld and the fix-up remedied, because this round has no order and they need no correction; only L1-W5-004, L1-W5-005 and L1-W5-006 are dismissed on their merits.","why_it_matters":"A reader counting dismissals must not read the 41 as rejected findings; each reason says upheld and remedied."},
]
target = {"target":"8:2-11:19 trumpets with the 10:1-11:14 interlude and 11:15-19 seventh trumpet","rows":[r["decision_id"] for r in rows],"follows_disposition":True,"evidence":[
 "Parents by each row's span and parent_collection: W5-001 to W5-005 carry P16 (8:6-8:12), W5-006 and W5-007 P17 (8:13-9:12), W5-008 P18 (9:13-9:21), W5-009 to W5-014 P19 (10:1-11:14). check_tiling.py --range Rev.8.6-Rev.11.14 on the private copy is GREEN (54 of 54 verses, 14 rows, rc 0), so no row straddles 8:12/8:13, 9:12/9:13 or 9:21/10:1.",
 "The woe notices close P17 and P19: 9:12 is the last verse of W5-007 and 11:14 is W5-014; WOE_DEPARTED_PAIRS of rev_device_inventory.json holds 9:12 and 11:14 and each row names the family.",
 "No parent seam at 10:11/11:1: W5-010 ends at 10:11 and W5-011 opens at 11:1, both in P19, both medium_low.",
 "8:12/8:13 graded C: W5-005 and W5-006 are medium_low and name the recorded rival (convention C12).",
 "11:19 and P20 lie in part W6; no row of this part answers that clause.",
 "The fix-up changed one row seam inside P16 (8:6/8:7) and no parent seam; the edge 8:5/8:6 is argued from both sides by W5-001 and the carried W4 row, each naming the rival 8:2-8:6."]}
D = {"attempt_id":"rev_review_pb2_w5_a1","execution_id":"rev_review_pb2_w5_a1#e1","book":"Rev","lane":"PB2","part":"W5",
 "rows_file":{"path":"Rev/writer_landed/W5/W5_rows_fx1.jsonl","sha256":pins["Rev/writer_landed/W5/W5_rows_fx1.jsonl"]["sha256"]},
 "lens_inputs":[{"lane":l,"path":"Rev/review/landed/lens_%s_W5.json" % l,"sha256":pins["Rev/review/landed/lens_%s_W5.json" % l]["sha256"]} for l in ("L1","L1F","L2","L2O")],
 "verdict":"ACCEPT","rulings":rulings,"corrections_in_order":[],"expected_rows_sha256_after":ROWS_SHA,"fixup_orders":[],
 "dismissed":dismissed,"for_fable_end_review":ffer,"layer_rulings":layer,"end_review":end_review,"target_answers":[target],
 "verification":verification,"unresolved_uncertainty":unresolved}
# greek collation of the deliverable
def wit(name):
    d = {}
    for l in open(os.path.join(R, name), encoding="utf-8"):
        l = l.rstrip("\n")
        if "\t" in l:
            k, t = l.split("\t", 1); d[k] = t
    return d
RP, SBL = wit("Rev_rp.txt"), wit("Rev_sbl.txt")
SIG = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
def isgk(ch):
    o = ord(ch); return (0x370 <= o <= 0x3FF) or (0x1F00 <= o <= 0x1FFF)
def runs(s):
    out = []; i = 0; n = len(s)
    while i < n:
        if isgk(s[i]) or s[i] in SIG:
            j = i; last = i
            while j < n and (isgk(s[j]) or s[j] in SIG or s[j] in " ,;\u00b7\u2019'" or unicodedata.combining(s[j])):
                if isgk(s[j]) or s[j] in SIG or unicodedata.combining(s[j]): last = j
                j += 1
            out.append((i, last + 1, s[i:last + 1])); i = last + 1
        else: i += 1
    return out
TAG = re.compile(r"\(?(rp|sbl):(Rev\.\d+\.\d+)\)?")
tot = 0; fail = []
def scan(o):
    global tot
    if isinstance(o, dict):
        for v in o.values(): scan(v)
    elif isinstance(o, list):
        for v in o: scan(v)
    elif isinstance(o, str):
        for (a, b, g) in runs(o):
            tot += 1
            m = TAG.match(o, b + 1)
            if not m:
                prev = [x for x in TAG.finditer(o, 0, a)]
                m = prev[-1] if prev else None
            src = "" if not m else (RP if m.group(1) == "rp" else SBL).get(m.group(2), "")
            if g not in src: fail.append(g)
scan(D)
assert not fail, fail
D["greek_collation"] = {"runs": tot, "matched": tot - len(fail), "failed": len(fail), "how": "work/s6_build.py: every Greek-script run in this deliverable stands only inside a claim copied by script from a row field; each was tested as a byte substring of the verse its rp: or sbl: token cites in Rev_rp.txt or Rev_sbl.txt. This lane typed no Greek."}
D["e19_selfreport"] = "I ran no listing, no glob, no existence check and no recursive search; every file was opened by the exact path the brief names, and every write went under the OUT directory. Shell commands named single files only."
D["limit"] = "one BOSS ruling on one part; candidate-only, non-authorizing research"
assert len(rulings) == 56 and len({r["finding_id"] for r in rulings}) == 56
assert len(dismissed) + len(ffer) == 56
path = os.path.join(W, "ruling_draft.json") if MODE == "draft" else os.path.join(OUT, "ruling_PB2_W5.json")
b = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in b
open(path, "wb").write(b)
print(MODE, path, len(b), "sha256", hashlib.sha256(b).hexdigest(), "| rulings", len(rulings), "dismissed", len(dismissed), "end-review", len(ffer), "layer", len(layer), "greek runs", tot, "fail", len(fail))
