import json, os, sys, re, hashlib
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W4"
W = os.path.join(OUT, "work")
mode = sys.argv[1]
st = json.load(open(os.path.join(W, "build_state.json"), encoding="utf-8"))
pins = json.load(open(os.path.join(W, "pins.json"), encoding="utf-8"))
C, V, after = st["C"], st["V"], st["after"]
corr_of = {}
for c in C:
    for f in c["from_findings"]: corr_of[f] = c["n"]
SIGN = ("Strategy section 8 rule 10 keeps UNAVAILABLE for a sign that stands without a difference, and TOOLKIT.md lines 76-78 say that what no staged file gives is which manuscripts stand behind a sign. In this row's span at least one sign site meets a token difference between Rev_sbl.txt and Rev_rp.txt (measured: 39 of the part's 41 sites do), and %s So the readings are on the page and only the manuscript support is unavailable; the tier word is kept and its object corrected. No seam rests on a sign. The same ground decides L2O-W4-003, 004, 006, 012, 018, 022 and 028.")
RE = {2: SIGN % "the row itself prints both witnesses' wording at 6:3 and 6:4.",
      3: SIGN % "both pinned witnesses print the two forms at the sites of 6:5 and 6:6, so the sentence that the variant cannot be recovered from the witness texts is not true of them.",
      6: SIGN % "the row itself quotes SBLGNT's wording at 6:7 and 6:8.",
      8: SIGN % "the row's next sentence prints the SBLGNT and RP wording at the sign of 6:17.",
      14: SIGN % "pmarks_Rev.json sbl_variant_sites gives Rev.7.9 three sign sites where the row writes of one (re-measured), so the count is corrected too.",
      17: SIGN % "the row prints the readings at 7:14 and 7:17; of its span only the site at 7:16 stands without a difference.",
      22: SIGN % "both forms at the one sign of 8:3 stand in the pinned witnesses.",
      12: "7:3 orders the four angels not to harm (rp:Rev.7.3:2, V-AAS-2P) and names the sealing in a first-person plural clause (rp:Rev.7.3:13, V-AAS-1P), both REPORTED and parsed alike by the two editions, so 7:3 orders no sealing. The rejection of the rival at 7:3/7:4 does not need the order, and no seam rests on the label. The neutral verb is installed. L2-W4-005 and L2O-W4-014 rest on the same two word rows."}
ADD = {1: " No seam of the row rests on the word.",
       10: " The two editions parse the form alike, and no seam rests on the label: the tie of 7:3 to 7:4 stands on the shared sealing stem.",
       16: " The witnesses differ at the two verbs of 7:17 (present in RP, future in SBLGNT, which the row discloses for the first); no seam rests on them, since the rival at 7:14/7:15 is rejected on the absence of a narrative verb or speech formula."}
for c in C:
    if c["n"] in RE: c["reason"] = RE[c["n"]]
    if c["n"] in ADD: c["reason"] += ADD[c["n"]]
SETTLE = {"L1-W4-001": "What would settle it: the end review's decision on where 8:1 faces; the rejection sentence can then be rewritten to the ground that decision uses.",
 "L1-W4-002": "What would settle it: the same decision on P15's rivals; the second ground can then be dropped or replaced by one that tells this row from the rival.",
 "L1-W4-003": "What would settle it: one decision on which convention the prose follows, then a mechanical swap of two labels in each of the 11 rows (and of one derived sentence in W4-007).",
 "L1-W4-005": "What would settle it: a decision to name the speakers by the list of 6:15, applied in the six places at once.",
 "L1F-W4-006": "What would settle it: one rule for the confidence of a row whose onset signals all stand on its own first verse, applied alike to W4-006, W4-007 and W4-008.",
 "L2-W4-003": "The close does not rest on the pronoun's number: it rests on the end of the grant and on the SEAL formula of 6:9, which both witnesses print. What would settle it: adding the disclosure with a fresh count from the writer's script.",
 "L2O-W4-002": "No seam rests on the word. What would settle it: a rule on whether a title follows the WEB face or RP where the two differ; an apparatus, which is not staged, would be needed to say more of RP's spelling.",
 "L2O-W4-007": "What would settle it: quoting the last words of 6:8 instead, or saying that the grant runs on to the verse end.",
 "L2O-W4-008": "What would settle it: quoting the clause of 6:14 that names the sky, or naming the mountains and islands in the gloss.",
 "L2O-W4-020": "What would settle it: adding the disclaimer clause that W4-001, W4-006, W4-007 and W4-010 already carry.",
 "L2-W4-010": "The close does not rest on the object: it rests on the catalogue that ends 8:5 and on the resumption at 8:6. What would settle it: a decision whether a row may supply an unwritten object; a neutral wording would remove the question."}
SETTLE["L1F-W4-001"] = SETTLE["L2-W4-001"] = SETTLE["L1-W4-003"]
SETTLE["L2O-W4-009"] = SETTLE["L2O-W4-013"] = SETTLE["L1-W4-005"]
SETTLE["L2O-W4-005"] = SETTLE["L2-W4-003"]
ER = {}   # finding -> (what, why)
ER["L1-W4-001"] = ("W4-010 strongest_rejected_alternative rejects the rivals 8:1-8:2 and 8:1-8:5 as a containment claim. Lens L1 reads section 1 item 1 and section 8 rule 12 of the strategy as bounding only what stands between members, while 8:2 follows the seventh, and offers a rewrite that rests the rejection on the VISION formula of 8:2.",
  "Where 8:1 faces is the open row question of P15 with three recorded rivals (target 1). The strength of a ground for setting a recorded rival aside is a judgement on that divided question, which no boss ruling adjudicates; the sentences are tiered INFERRED and no byte fact in them was found false. The lens's line citations of the strategy are REPORTED here, not re-measured.")
ER["L1-W4-002"] = ("W4-011 strongest_rejected_alternative rejects the rival 8:1-8:2 then 8:3-8:5 on the same containment ground and on the ground that it would part 8:2 from 8:6; lens L1 notes that the row's own span also ends before 8:6, so the second ground does not discriminate.",
  "Same open question of P15 as L1-W4-001. The span fact is measured (the row ends at 8:5); how the rival is weighed is left to the end review. This ruling leaves the row's close and its recorded rival 8:2-8:6 as landed.")
onset = ("In all 11 rows the prose of boundary_rationale calls the verse before the row the onset's near side and the row's first verse its far side, while boundary_evidence_refs tags them the other way round; the close labels agree. Three lenses report it, each by its own script.",
  "Wording class over every row of the part: no fact changes, role_tokens is GREEN on the landed and on the corrected copy, and which convention governs the prose (the strategy's section 5 header or the role tokens, which the carried W5-001 row follows in its prose) is one sweep for the end review (OW-40).")
for f in ("L1-W4-003", "L1F-W4-001", "L2-W4-001"): ER[f] = onset
kings = ("W4-006 and W4-007 name the speakers of 6:16-6:17 as the kings. In Rev_rp.txt the speech verb of 6:16 has no subject of its own and follows the whole list of 6:15, which the kings head (measured on the RP lines). The shorthand stands in six places: W4-006 boundary_rationale, boundary_evidence_refs entries 3 and 9 and literature_type_guess; W4-007 boundary_rationale and boundary_evidence_refs entry 2.",
  "Wording that narrows and states nothing false (the kings are among the speakers); section 8 rule 5 asks for the text's words. A one-field correction would leave five other places, so it is one sweep for the end review (OW-40).")
for f in ("L1-W4-005", "L2O-W4-009", "L2O-W4-013"): ER[f] = kings
ER["L1F-W4-006"] = ("W4-008 holds high and grounds it in a sentence that puts a formula or an amen on one side of each edge and a new participant with an RP pilcrow on the other. At the onset edge every signal stands on 7:9 (VISION pair, new participant, RP pilcrow) and 7:8 has only the end of the list; the inventory lists no closing-family pair at 7:8 (AMEN pairs in range: 5:14 and 7:12).",
  "The confidence word is a judgement, not a byte fact, and the lens gives no exact correction. The measured signals (VISION at 7:9, RP pilcrows at 7:9 and 7:13, AMEN and DOXOLOGY at 7:12) can bear high, so no change is ordered; whether the grounding sentence should be reworded, and whether high stands beside the medium of W4-006 and W4-007 for a like edge, goes to the end review. The lens's remarks on the verb of 7:13 and the robe stem were made without the word-study extract and are carried as REPORTED.")
disc = ("W4-004 rests its close on the fourth rider's grant of authority and quotes RP; at that grant RP has a singular pronoun (rp:Rev.6.8:20, P-DSM) and SBLGNT a signed plural (sbl:Rev.6.8:23, RP ----DPM-), both REPORTED. device_notes disclose SBLGNT's wording for the opening of 6:8 and not for the recipient.",
  "Both Greek lenses agree that the letter of section 8 rule 10 is met: the quoted words carry no sign and are contiguous in SBLGNT. The fuller disclosure adds two Greek quotations and would make stale the row's own MEASURED count of its Greek runs, which only the writer's script may restate; it is not exact here and goes to the end review. The same grant serves W4-005's onset.")
ER["L2-W4-003"] = disc; ER["L2O-W4-005"] = disc
ER["L2O-W4-002"] = ("W4-002 literature_type_guess names the red horse. The colour word is SBLGNT's (sbl:Rev.6.4:4, adjective, REPORTED) and the WEB's; RP's word is parsed as a genitive noun under G4442 (rp:Rev.6.4:4, REPORTED).",
  "The title stands on the WEB face, where the WEB has the colour word, so no fact is false; whether a title should follow RP there, and whether RP's spelling is a by-form of the adjective, the layer does not say. No reading is chosen here.")
ER["L2O-W4-007"] = ("W4-005 boundary_rationale sets beside the words that the grant ends 6:8 a quotation that stands mid-verse (tokens 22 to 26 of the RP verse by the lens's count).",
  "The fact stated holds (the grant runs to the end of 6:8 in Rev_rp.txt) and the quotation is byte-exact; only its placement is loose. Wording, no fact changes (OW-40).")
ER["L2O-W4-008"] = ("W4-006 boundary_rationale says the sky and the earth's people answer the sixth seal and quotes the clause of 6:14 that names every mountain and island; the clause that names the sky stands earlier in the same verse and is not quoted.",
  "Both clauses stand in rp 6:14 (measured), so nothing false is stated; the gloss and the quotation do not match. Wording (OW-40).")
ER["L2O-W4-020"] = ("W4-009 boundary_rationale joins the absence of an RP pilcrow at 8:1 to the grade C in one sentence and omits the disclaimer that the other rows write at a chapter's first verse.",
  "Both statements are true and EXTRACTED (no chapter's first verse is among the 65 RP starts; re-measured) and the sentence draws no conclusion from the absence, so section 8 rule 9 is not broken by its letter. Adding the disclaimer is wording (OW-40).")
ER["L2-W4-010"] = ("W4-011 boundary_rationale says the angel casts the censer down beside a quotation whose verb has no written object (rp:Rev.8.5:15, V-2AAI-3S; the accusatives after it are the two words of the phrase to the earth).",
  "The layer has no syntax, so both Greek lenses record UNAVAILABLE and only L2 files a finding. The supplied object is a reading, not a conflict with a layer row; it sits in the close sentence of the row whose close a neighbouring part cites, and is left as landed for the end review.")
DIS = {"L2O-W4-026": "W4-010 strongest_rejected_alternative says the rival 8:1-8:2 follows the RP layout. Its next two sentences state the marks that phrase rests on, each EXTRACTED and each re-measured in pmarks_Rev.json: no RP pilcrow at 8:2 and one at 8:3. The phrase claims nothing of 8:1, so section 8 rule 9 is not touched; after correction 19 the row no longer asserts a paragraph extent across 8:1."}
ER = {k: (a, b + " " + SETTLE[k]) for k, (a, b) in ER.items()}
lens = {}
for L in ("L1", "L1F", "L2", "L2O"):
    lens[L] = json.load(open(os.path.join(SP, "Rev", "review", "landed", "lens_%s_W4.json" % L), encoding="utf-8"))
rulings = []; dismissed = []; ffer = []
for L in ("L1", "L1F", "L2", "L2O"):
    for f in lens[L]["findings"]:
        fid = f["id"]
        if fid in corr_of:
            c = C[corr_of[fid] - 1]
            extra = ""
            if fid == "L2-W4-002": extra = " The gloss in literature_type_guess, which this finding also names, is carried under L2O-W4-002 to the end review."
            if fid not in (c["from_findings"][0],): extra = " Installed in the wording of %s." % c["from_findings"][0] + extra
            rulings.append({"finding_id": fid, "lane": L, "disposition": "correction", "ref": "correction %d" % c["n"], "reason": c["reason"] + extra})
        elif fid in ER:
            rulings.append({"finding_id": fid, "lane": L, "disposition": "for_fable_end_review", "ref": None, "reason": ER[fid][1]})
            ffer.append({"finding_id": fid, "lane": L, "what": ER[fid][0], "why": ER[fid][1]})
        elif fid in DIS:
            rulings.append({"finding_id": fid, "lane": L, "disposition": "dismissed", "ref": None, "reason": DIS[fid]})
            dismissed.append({"finding_id": fid, "lane": L, "reason": DIS[fid]})
        else:
            raise SystemExit("unruled " + fid)
assert len(rulings) == 50 and len({r["finding_id"] for r in rulings}) == 50
LR = [
 ("both", "W4-002", "boundary_rationale: the row's gloss of the RP words of 6:4 as the red horse", "CONFLICTS", "upheld", ["L2-W4-002", "L2O-W4-001"], "rp:Rev.6.4:4 N-GSN under G4442 (REPORTED, no W1 twin); sbl:Rev.6.4:4 adjective under G4450 by an INFERRED link; lemma row G4450 book_occurrences rp 0, sbl 2 (MEASURED in the layer). L2 graded it wording with no correction and L2O a defect with one: decided on the bytes, correction 1 installs the neutral wording and chooses no reading."),
 ("L2O", "W4-002", "literature_type_guess: the red horse", "CONFLICTS", "for_fable_end_review", ["L2O-W4-002", "L2-W4-002"], "rp:Rev.6.4:4 N-GSN under G4442 against sbl:Rev.6.4:4, an adjective under G4450 by an INFERRED link (both parses REPORTED). The title stands on the WEB face, where the WEB has the colour word, so it states nothing false; L2 folded it into its one finding. No seam rests on the word. Not corrected; a rule on titles where the WEB and RP differ would settle it."),
 ("both", "W4-007", "boundary_rationale: the quoted clause of 7:3 called the command", "CONFLICTS", "upheld", ["L2-W4-005", "L2O-W4-014"], "rp:Rev.7.3:13 V-AAS-1P with twin sbl:Rev.7.3:12 V- 1AAS-P--; rp:Rev.7.3:2 V-AAS-2P (all REPORTED). L2 graded it wording and L2O a defect: a label that conflicts with a layer row is corrected (correction 10, L2's shorter text)."),
 ("both", "W4-007", "strongest_rejected_alternative: 7:4 counts the sealed whom 7:3 orders to be sealed", "CONFLICTS", "upheld", ["L2-W4-006", "L2O-W4-016"], "rp:Rev.7.3:2 V-AAS-2P is the order (not to harm) and rp:Rev.7.3:13 V-AAS-1P names the sealing in the first person plural (REPORTED), so 7:3 orders no sealing. The editions parse alike and no seam rests on the label. Correction 12 (L2O's neutral verb)."),
 ("L2O", "W4-009", "strongest_rejected_alternative: 7:15-7:17 with verbs I read as future", "CONFLICTS", "upheld", ["L2O-W4-021"], "RP: rp:Rev.7.15:2, 7.15:9, 7.17:8 and 7.17:11 are V-PAI; rp:Rev.7.15:24, 7.16:1, 7.16:4 and 7.17:18 are V-FAI (REPORTED); eight indicatives in all. L2 filed nothing on this claim. Correction 16."),
 ("both", "W4-004", "boundary_rationale and boundary_evidence_refs: the fourth rider is given authority (one recipient)", "DISAGREEMENT", "for_fable_end_review", ["L2-W4-003", "L2O-W4-005"], "Both read rp:Rev.6.8:20 P-DSM against sbl:Rev.6.8:23 RP ----DPM- (REPORTED) alike; L2 gives no correction and L2O one that adds Greek and stales a MEASURED count. Rule 10's letter is met, and the close does not rest on the pronoun's number: it rests on the end of the grant and on the SEAL formula of 6:9, which both witnesses print. Carried; the disclosure with a fresh count from the writer's script would settle it."),
 ("both", "W4-009", "boundary_rationale: a narrative verb with a new subject (EXTRACTED)", "DISAGREEMENT", "upheld", ["L2-W4-008", "L2O-W4-019"], "rp:Rev.8.1:2 V-AAI-3S; the only nominative of rp 8:1 is rp:Rev.8.1:8 N-NSF (REPORTED). L2 records UNAVAILABLE and no correction, L2O a correction that names the main clause as the signal. Correction 15 parts the tiers and does not choose the verb."),
 ("both", "W4-011", "boundary_rationale: the angel casts the censer down", "DISAGREEMENT", "for_fable_end_review", ["L2-W4-010"], "rp:Rev.8.5:15 V-2AAI-3S; rp:Rev.8.5:17 and :18 are the only accusatives right after it; rp:Rev.8.5:5 N-ASM belongs to the first verb. Both lenses record UNAVAILABLE (no syntax in the layer); only L2 files a finding. Carried."),
 ("L2O", "W4-006", "boundary_rationale: the kings speak", "DISAGREEMENT", "for_fable_end_review", ["L2O-W4-009", "L2O-W4-013"], "L2O records UNAVAILABLE from the layer and files a wording finding from the witness bytes; L2 files none. Measured on Rev_rp.txt 6:15-6:16; carried as one wording sweep."),
 ("both", "W4-006", "boundary_evidence_refs entry 7: plural verb and pronoun (EXTRACTED)", "DISAGREEMENT", "upheld", ["L2-W4-004", "L2O-W4-010"], "rp:Rev.6.14:15 P-GPN and rp:Rev.6.14:16 V-API-3P (REPORTED). The two lenses give the same correction and differ only in grade (concern, defect). Correction 9."),
 ("L2O", "W4-007", "boundary_rationale: the same participle ... (MEASURED)", "DISAGREEMENT", "upheld", ["L2O-W4-015"], "rp:Rev.7.5:5 and rp:Rev.7.8:15 carry the same token, V-RPP-NPF at REPORTED; a skeleton match measures identity only. L2 files nothing. Correction 11."),
 ("L2O", "W4-002", "device_notes of W4-002, W4-003, W4-004, W4-006, W4-008, W4-009 and W4-011: the reading or content behind a sign called UNAVAILABLE", "DISAGREEMENT", "upheld", ["L2O-W4-003", "L2O-W4-004", "L2O-W4-006", "L2O-W4-012", "L2O-W4-018", "L2O-W4-022", "L2O-W4-028"], "Not a layer claim: measured on Rev_sbl.txt against Rev_rp.txt (41 sign sites in the part, 39 at a token difference, at least one in each of the seven rows) and on TOOLKIT.md lines 76-78. L2 files nothing on these sentences. Corrections 2, 3, 6, 8, 14, 17 and 22."),
 ("L2O", "W4-010", "boundary_rationale and boundary_evidence_refs entry 3: the seal's content; W4-011 boundary_rationale: the setting kept (MEASURED)", "DISAGREEMENT", "upheld", ["L2O-W4-023", "L2O-W4-025", "L2O-W4-027"], "Not layer claims: tier words measured against Rev_rp.txt (the quoted clause ends rp 8:1; the phrase of 8:2 ends 8:4 and is not in 8:3). L2 files nothing. Corrections 18, 20 and 21."),
 ("L2O", "W4-005", "wording findings on W4-005, W4-006 and W4-009 that L2 does not give", "DISAGREEMENT", "for_fable_end_review", ["L2O-W4-007", "L2O-W4-008", "L2O-W4-020"], "No layer row is in question; each sentence states nothing false on the witness and mark files. Carried."),
 ("L2O", "W4-010", "strongest_rejected_alternative: following the RP layout", "DISAGREEMENT", "dismissed", ["L2O-W4-026"], "No layer row is in question; pmarks_Rev.json has no RP pilcrow at 8:2 and one at 8:3, which the row states. L2 files nothing."),
 ("both", "W4-010", "boundary_rationale: the RP paragraph of 7:13 runs on through 8:2 (EXTRACTED)", "DISAGREEMENT", "upheld", ["L2-W4-009", "L2O-W4-024", "L1F-W4-007"], "Both grade it a defect and give different corrections. No layer row is in question; pmarks_Rev.json re-measured. Correction 19 installs L1F's wording, which keeps the row's weighing of its close."),
 ("both", "W4-008", "end_review: the twin pair at 7:11 word 5", "DISAGREEMENT", "for_fable_end_review", [], "rp:Rev.7.11:5 N-DSM against sbl:Rev.7.11:5 P- -------- (REPORTED, W1 twins). L2 lists the pair as a parse disagreement; L2O lists none, counting only pairs where both editions give a case, gender, number, person or mood. Carried in end_review; neither parsing is chosen. No boundary and no claim of W4-008 rests on the word. A declared rule on whether a part-of-speech difference with a one-sided decode counts as a parse disagreement would settle which list is right."),
]
layer_rulings = [{"lane": a, "row_id": b, "claim": c, "what": d, "ruling": e, "finding_ids": f, "reason": g} for a, b, c, d, e, f, g in LR]
end_review = [{"rule": "parse_disagreement", "row_id": "W4-008", "tokens": ["rp:Rev.7.11:5", "sbl:Rev.7.11:5"], "from": ["L2"], "what": "The two editions parse the form at 7:11 word 5 differently: rp:Rev.7.11:5 N-DSM (REPORTED, A:REV.csv) and sbl:Rev.7.11:5 P- -------- (preposition; REPORTED, B:87-Re-morphgnt.txt). They disagree; neither is chosen. No claim of W4-008 rests on the word. L2O's end_review is empty. No abbott_smith_attachment entry: no lemma row of the extract carries an entry attached by K_AS_LEMMA_UNNUMBERED (re-measured)."}]
targets = [
 {"target": "6:1-8:1 seals with the 7:1-17 interlude and the 8:1 seventh seal", "rows": ["W4-001", "W4-002", "W4-003", "W4-004", "W4-005", "W4-006", "W4-007", "W4-008", "W4-009", "W4-010", "W4-011"], "follows_disposition": True,
  "evidence": ["check_tiling.py --range Rev.6.1-Rev.8.5 and _validate_writer_part_rev.py --part W4 are GREEN on the corrected private copy: 11 rows, tiling exact; the spans end at 6:17, 7:17 and 8:5, so no row straddles 6:17/7:1 or 7:17/8:1, and parent_collection reads P13 for W4-001 to W4-006, P14 for W4-007 to W4-009 and P15 for W4-010 and W4-011.",
   "SEAL_PAIRS of rev_device_inventory.json in range are 6:1 6:3 6:5 6:7 6:9 6:12 8:1, the first verses of the seven septet_member rows (measured).",
   "Where 8:1 faces stays a row question: W4-010 holds 8:1 alone at medium_low and names its rivals; W4-011 holds low; W4-009 on the C-graded seam holds medium_low. Corrections 18, 19 and 20 remove the row's own statements of what the seventh seal holds and its use of the absent pilcrow at 8:1; no span changes and no rival is decided here (L1-W4-001 and L1-W4-002 are carried to the end review)."]},
 {"target": "8:2-11:19 trumpets with the 10:1-11:14 interlude and 11:15-19 seventh trumpet", "rows": ["W4-011"], "follows_disposition": True,
  "evidence": ["The target's parents lie in parts W5 and W6; the one W4 row inside 8:2-11:19 is W4-011 (8:2-8:5), in the transition parent P15, typed vision_report, ending at 8:5 so that it does not cross the parent seam 8:5/8:6.",
   "Both sides of 8:5/8:6: the row ends on the catalogue that ends rp 8:5 and names the recorded rival 8:2-8:6 as the strongest reading against its close; the carried W5-001 row opens at 8:6 and weighs the same rival from its side. This ruling changes neither the close nor the rival of W4-011.",
   "The other points of the disposition (9:12, 11:14, 10:11/11:1, 8:12/8:13, 11:19) lie outside this part and are not answered here."]}]
UU = [
 {"what": "W4-011 (8:2-8:5): its span, its close sentences and its recorded rival 8:2-8:6 are as landed. Corrections 21 and 22 touch an interior sentence about the setting and a sign note. W4-010's sentences on the seam 8:1/8:2 are changed by corrections 19 and 20 (the mark sentence and refs entry 3).", "why_it_matters": "A neighbouring row that cites the 8:2-8:5 row or its rival need not be re-read for this ruling; one that cites W4-010's mark sentence would."},
 {"what": "Whether RP's spelling at rp:Rev.6.4:4 is a by-form of the colour adjective. The layer's one parse is a genitive noun (REPORTED), with no alternative parse and no twin.", "why_it_matters": "Correction 1 only removes the gloss from the row's own voice; the title of W4-002 still says red, on the WEB face (L2O-W4-002, carried)."},
 {"what": "L1F-W4-002: a voice not named before does speak at 6:6, so the new-speaker arm of the strategy's AUDITION test may be met; correction 4 parts the tiers and does not say whether the rival at 6:5/6:6 is live.", "why_it_matters": "The row's rejection now rests on a sentence tiered INFERRED; the end review may want the rival weighed."},
 {"what": "Classes named by the lenses and given no separate finding: one EXTRACTED over a file statement and the row's reading in the strongest_rejected_alternative of W4-005, W4-006 and W4-007 (L1F); the label framing participle at EXTRACTED in boundary_evidence_refs of W4-007 entry 3 and W4-008 entry 2 (L2O); descriptions such as a narrative verb with a new subject at EXTRACTED in W4-001 and W4-008 (L2O).", "why_it_matters": "They are the same tier class as corrections 5, 11 and 15 and were not corrected, since no finding and no re-measured exact text covers them."},
 {"what": "book_strategy_Rev.md line 171 lists no pilcrow at 8:1 or 8:2 under against for P15, while section 8 rule 9 bars a row from concluding from the absence at a chapter's first verse.", "why_it_matters": "Correction 19 follows rule 9 for the row; the strategy's own line may need the same care in its next version."},
 {"what": "Lens L1F's deliverable carries no layer_recheck. None of its findings installed here rests on a lemma or grammar claim; its remarks on Greek words in L1F-W4-006 were not re-measured against the extract.", "why_it_matters": "They are carried as REPORTED and no correction rests on them."},
 {"what": "L2 reports 16 twin pairs whose decoded case, gender or number differ only because one scheme gives none (15 indeclinable numerals and the vocative at 7:14); not re-measured here and not listed in end_review.", "why_it_matters": "If the end review counts one-sided decodes as disagreements, they belong on its list."},
 {"what": "If the disclosure of L2O-W4-005 is later added to W4-004, the row's MEASURED sentence on its Greek runs (15 of 15) becomes stale.", "why_it_matters": "The count must be measured again by whoever installs it."},
 {"what": "Process: the per-finding records in work/items.jsonl were written in one batch when the ruling was built, not after each finding; the lens deliverables were read whole as to findings, summaries, tool runs and uncertainties, and their per-row checks through a script view cut at 700 characters a field.", "why_it_matters": "A resume from items.jsonl before the build would have found no saved unit; the deliverable is complete."},
]
USET = ["Nothing is open here; it is stated so that a re-reader knows which sentences moved.",
 "What would settle it: an apparatus or a lexicon entry that records the spelling; none is staged.",
 "What would settle it: the end review weighing the rival at 6:5/6:6 under both arms of the AUDITION test.",
 "What would settle it: one tier sweep over the named sentences, each re-measured.",
 "What would settle it: a wording change in the strategy's next version.",
 "What would settle it: re-running those remarks against the extract.",
 "What would settle it: a declared rule on one-sided decodes.",
 "What would settle it: a re-run of the writer's script on the changed row.",
 "Nothing further is needed for this ruling."]
assert len(USET) == len(UU)
for u, s in zip(UU, USET): u["why_it_matters"] += " " + s
for v in V:
    if "K_AS_LEMMA_UNNUMBERED" in v["claim"]:
        v["claim"] = "no lemma row of the extract carries an Abbott-Smith entry attached by K_AS_LEMMA_UNNUMBERED: the two lines that hold the string (the lemma row G6063 and one sbl_lemma_unlinked row) hold it only in a lexicon_unresolved_abbott_smith note"
def rel(p): return p.replace("\\", "/")
D = {"attempt_id": "rev_review_pb_w4_a1", "execution_id": "rev_review_pb_w4_a1#e1", "book": "Rev", "lane": "PB", "part": "W4",
     "rows_file": {"path": "Rev/writer_landed/W4/W4_rows.jsonl", "sha256": pins["Rev\\writer_landed\\W4\\W4_rows.jsonl"]},
     "lens_inputs": [{"lane": L, "path": "Rev/review/landed/lens_%s_W4.json" % L, "sha256": pins["Rev\\review\\landed\\lens_%s_W4.json" % L]} for L in ("L1", "L1F", "L2", "L2O")],
     "verdict": "ACCEPT_WITH_CORRECTIONS", "rulings": rulings, "corrections_in_order": C, "expected_rows_sha256_after": after,
     "fixup_orders": [], "dismissed": dismissed, "for_fable_end_review": ffer, "layer_rulings": layer_rulings, "end_review": end_review,
     "target_answers": targets, "verification": V, "unresolved_uncertainty": UU,
     "e19_selfreport": "I ran no listing and no glob, no existence check and no recursive search. Every file was opened by the exact path the brief names; every Read and Grep call named one exact file; no shell command carried a wildcard. Every file I wrote is under the lane's OUT directory (the validator suite wrote its report beside the private copy in OUT\\work).",
     "limit": "one BOSS ruling on one part; candidate-only, non-authorizing research"}
def wit(name):
    return [ln.split("\t", 1)[1] for ln in open(os.path.join(SP, "Rev", name), encoding="utf-8").read().split("\n") if "\t" in ln]
def collate(D):
    lines_ = wit("Rev_rp.txt") + wit("Rev_sbl.txt")
    G = "\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e05\u02bc\u2019"
    runs = []
    def walk(o):
        if isinstance(o, str):
            for m in re.finditer("[%s]+(?:[ ,\u00b7;.]+[%s]+)*" % (G, G), o):
                s = m.group(0).strip("\u2019\u02bc")
                if re.search("[\u0370-\u03ff\u1f00-\u1fff]", s): runs.append(s)
        elif isinstance(o, list):
            for x in o: walk(x)
        elif isinstance(o, dict):
            for x in o.values(): walk(x)
    walk(D)
    bad = [s for s in runs if not any(s in l for l in lines_)]
    return len(runs), bad
if mode == "draft":
    n, bad = collate(D)
    D["greek_collation"] = {"strings_checked": n, "all_found": not bad, "method": "s5.py: every Greek-script run in every string of this deliverable (Greek and Greek Extended blocks, combining marks, the SBLGNT signs and elision marks, joined across spaces and punctuation) tested as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt with no normalisation; every run stands inside text copied by script from the rows or from a lens's exact_correction, and none was typed"}
    b = json.dumps(D, ensure_ascii=False, indent=1).encode("utf-8")
    assert b"\r" not in b
    open(os.path.join(W, "ruling_draft.json"), "wb").write(b)
    with open(os.path.join(W, "items.jsonl"), "w", encoding="utf-8", newline="\n") as f:
        for r in rulings: f.write(json.dumps({"reviewer_id": "PB_W4", "execution_id": D["execution_id"], "rows_sha256": D["rows_file"]["sha256"], "accepted": False, "item": r}, ensure_ascii=False) + "\n")
    with open(os.path.join(W, "cursor.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"next": "DONE", "saved": len(rulings)}))
    print("draft", len(b), "greek runs", n, "bad", bad[:5], "rulings", len(rulings), "corr", len(C), "dismissed", len(dismissed), "ffer", len(ffer), "layer", len(layer_rulings))
else:
    D0 = json.load(open(os.path.join(W, "ruling_draft.json"), encoding="utf-8"))
    rc = dict(l.split("=") for l in open(os.path.join(W, "tool_rc.txt"), encoding="utf-8").read().split())
    def js(name):
        t = open(os.path.join(W, name), encoding="utf-8").read()
        return json.loads(t[t.find("{"):])
    ap = js("tool_applier.txt"); til = js("tool_tiling.txt"); cit = js("tool_cit.txt"); mk = js("tool_marks.txt"); pt = js("tool_part.txt")
    rep = json.load(open(os.path.join(W, "W4_rows_corrected.jsonl.validator_report.json"), encoding="utf-8"))
    def findk(o, k):
        if isinstance(o, dict):
            if k in o: return o[k]
            for v in o.values():
                r = findk(v, k)
                if r is not None: return r
        return None
    summ = {"applier": {"rc": rc["applier"], "out": ap}, "suite": {"rc": rc["suite"], "hard_status": findk(rep, "hard_status"), "triage_flags": findk(rep, "triage_flags")},
            "tiling": {"rc": rc["tiling"], "status": til.get("status")}, "citation_sweep": {"rc": rc["cit"], "status": cit.get("status")},
            "check_marks": {"rc": rc["marks"], "status": mk.get("status"), "flags": mk.get("flag_count")}, "part": {"rc": rc["part"], "verdict": pt.get("verdict"), "problems": pt.get("problems"), "warnings": pt.get("warnings")}}
    print(json.dumps(summ, ensure_ascii=False)[:1800])
    ok = ap.get("equals_expected") is True and all(rc[k] == "0" for k in rc) and summ["suite"]["hard_status"] == "GREEN" and til.get("status") == "GREEN" and cit.get("status") == "GREEN" and mk.get("status") == "GREEN" and pt.get("verdict") == "GREEN"
    if not ok: raise SystemExit("NOT FINALISED")
    D0["verification"].append({"claim": "the 22 corrections apply in order, each old matching exactly once (or the whole value), and the result is at expected_rows_sha256_after", "how": "Rev/review/apply_part_ruling.py --part W4 --ruling work/ruling_draft.json --digest-only (rc 0, equals_expected true), and s4.py's own application to work/W4_rows_corrected.jsonl at the same digest", "result": "confirmed"})
    D0["verification"].append({"claim": "the corrected rows pass the pinned validators", "how": "on work/W4_rows_corrected.jsonl: run_validator_suite.py hard_status GREEN (triage_flags %s); check_tiling.py --range Rev.6.1-Rev.8.5 GREEN; citation_sweep.py GREEN; check_marks.py GREEN; _validate_writer_part_rev.py --part W4 GREEN with no problem and no warning; each rc 0" % summ["suite"]["triage_flags"], "result": "confirmed"})
    D0["verification"].append({"claim": "all 32 pinned inputs are at the brief's digests", "how": "s1.py: sha256 of each exact path; 32 of 32 match", "result": "confirmed"})
    n, bad = collate(D0)
    assert not bad
    D0["greek_collation"]["strings_checked"] = n
    b = json.dumps(D0, ensure_ascii=False, indent=1).encode("utf-8")
    assert b"\r" not in b
    open(os.path.join(OUT, "ruling_PB_W4.json"), "wb").write(b)
    print("FINAL sha256", hashlib.sha256(b).hexdigest(), "bytes", len(b), "greek", n, "expected_after", D0["expected_rows_sha256_after"])
