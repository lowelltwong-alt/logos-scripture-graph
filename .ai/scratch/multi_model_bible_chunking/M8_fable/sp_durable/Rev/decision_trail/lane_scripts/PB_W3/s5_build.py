import json, re, hashlib, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUTD = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W3"
W = OUTD + r"\work"
def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()
def load_w(name):
    d = {}
    for line in open(SP + "\\Rev\\" + name, encoding="utf-8"):
        line = line.rstrip("\n").rstrip("\r")
        if "\t" in line:
            k, v = line.split("\t", 1)
            d[k] = v
    return d
rp = load_w("Rev_rp.txt"); sbl = load_w("Rev_sbl.txt")
S = {s["tag"]: s["text"] for s in json.load(open(W + r"\spans.json", encoding="utf-8"))}
rows = [json.loads(l) for l in open(W + r"\W3_rows.jsonl", encoding="utf-8").read().splitlines() if l.strip()]
R = {r["decision_id"]: r for r in rows}
S30 = "At 5:9 RP has the first person plural object,"
assert R["W3-003"]["device_notes"].count(S30) == 1
# strategy sentences copied by script
strat = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
l229 = strat[228]; l87 = strat[86]; l46 = strat[45]
a = l229.index("A hymn is a row of its own"); b = l229.index("answers.", a) + len("answers.")
Q6 = l229[a:b]
a = l87.index("A hymn stays"); b = l87.index("verse.", a) + len("verse.")
Q2 = l87[a:b]
assert "opens a row only with a new speaker or scene" in l46
assert "(a) kai eidon inside a scene whose participants continue is row-internal (for example 5:2, 5:6, 15:2, 20:12)" in strat[92]
# 4:1 last five words equal after dropping punctuation
def last5(s):
    return [re.sub(r"[.,;·\u2E00-\u2E05]", "", w) for w in s.split()][-5:]
assert last5(rp["Rev.4.1"]) == last5(sbl["Rev.4.1"])
assert rp["Rev.4.1"].endswith(".") and not sbl["Rev.4.1"].rstrip().endswith(".")
assert sbl["Rev.4.1"].split()[-3].endswith(".")

LANES = [("L1", 9), ("L1F", 8), ("L2", 10), ("L2O", 15)]
PINS = {"L1": "160f731f007a1e987343262b9c67a3a1cf60a9f478a456108aae11f9b1ae5894", "L1F": "5c6daece5a8bafb7a3fa9c926b489cf468df7d8d35f572a2304107494070ac6e",
        "L2": "f097e19ead52d479a1c3d100c9298c2b3c991b5e4e47bfaae756bbc84bb273d1", "L2O": "902ee01e4f397b3544cdb817c1b7a0fce212894113d8ccd500ca4c241c56a502"}
lens_inputs = []
for lane, _ in LANES:
    p = SP + r"\Rev\review\landed\lens_%s_W3.json" % lane
    h = sha(p); assert h == PINS[lane]
    lens_inputs.append({"lane": lane, "path": "Rev/review/landed/lens_%s_W3.json" % lane, "sha256": h})
rows_sha = sha(SP + r"\Rev\writer_landed\W3\W3_rows.jsonl")
assert rows_sha == "026d5f8865e28e02c89b8eddc38308326c2cc8df827d373447a05a98fd77ad32"

SEAM = ("The seam 4:8/4:9 does not stand. Strategy §6 (line 229) and §2 ruling 3 (line 87) keep a hymn in the row of the scene it answers unless its introduction verse opens the row; "
        "convention C2 reads the introduction verse as the verse with the speech-introducing form, and the extract has lexeme key G3004 at Rev.4.10 word 28 in both witnesses and at no word of Rev.4.9 (s4_measure.py). "
        "Rev.4.9 carries no onset family (its one family pair is DOXOLOGY, a closing_candidate), is outside cal_no_onset verses_web, and its clause has the subject of 4:8 (key G2226 at rp:Rev.4.8:3 and rp:Rev.4.9:4). "
        "The main verbs of 4:10 are future indicatives in both editions (REPORTED). W3-003 holds the same construction at 5:8 row-internal. The remedy merges two rows and needs a writer.")
T_SYN = ("Upheld on §8 rule 3: the one tier word EXTRACTED covers what the named file prints (bytes, a device hit); a reading of syntax or person under it is over-tiered, and the rows give the same readings INFERRED elsewhere "
         "(W3-002 boundary_evidence_refs[0]; W3-001 boundary_rationale). The sentence is rewritten in the fix-up, so the exact correction is folded into the order.")
rul = []
def r(fid, disp, ref, reason):
    lane = fid.split("-")[0]
    rul.append({"finding_id": fid, "lane": lane, "disposition": disp, "ref": ref, "reason": reason})
FO, ER = "fixup_order", "for_fable_end_review"
r("L1-W3-001", FO, "FX-W3-01", SEAM)
r("L1-W3-002", ER, None, "Wording that changes no fact (OW-40): the row quotes the text's own words for the voice at 4:1 beside the paraphrase; §8 rule 4 asks that time words be quoted, not paraphrased. The sentence lies in a row that FX-W3-01 has rewritten, and the rewrite is bound by rule 4 in any case.")
r("L1-W3-003", ER, None, "Wording that changes no fact (OW-40): the denial holds (Rev_sbl.txt Rev.4.1 has 0 characters of U+2E00-U+2E05, s4_measure.py); only its form departs from T3B writer_brief_bindings[1], which allows 'no SBL sign'. The rewrite under FX-W3-01 is bound by T3B in any case.")
r("L1-W3-004", FO, "FX-W3-01", "Upheld: W3-002 gives §6 as a permission and drops its first condition and its default clause, under the tier EXTRACTED; line 229 was re-read by script. The row's own measurement (no speech-introducing form at 4:9) is confirmed on the extract. The sentence falls with the merge, and the merged row cites §6 whole.")
r("L1-W3-005", FO, "FX-W3-01", "Upheld, as L1-W3-004: the same shortened §6 is given against the one-row rival, which is the shape §6's default clause points to. The sentence falls with the merge.")
r("L1-W3-006", FO, "FX-W3-05", "Upheld as a fact of citation, not of wording alone: the no-straddle rule is tiered EXTRACTED from §5, and the stem 'straddl' stands at lines 7 (§1), 276 (§8 rule 1) and 293 (§9) only; §5 is lines 151-205 (s3_probe.py).")
r("L1-W3-007", FO, "FX-W3-07", "Upheld on §8 rule 3: the disclosure_line of rev_web_departures.v1.json at Rev.5.10 stands verbatim once in W3-003 device_notes (s4_measure.py) with no tier word, no file and no verse. The line stays verbatim; a sentence beside it names its source.")
r("L1-W3-008", FO, "FX-W3-10", "The seam 5:10/5:11 stands, and the row owes the weighing the finding asks. Unlike 4:9, Rev.5.11 carries VISION and AUDITION at its head, is in cal_no_onset verses_web, opens on two first-person aorists (rp:Rev.5.11:1 and rp:Rev.5.11:3, REPORTED) after a completed song, and a new group is heard; §2 limit (a) names 5:2 and 5:6 and not 5:11. The device-onset rule lets such a verse open a row; it does not decide the class question, which is recorded in unresolved_uncertainty.")
r("L1-W3-009", ER, None, "Wording that changes no fact (OW-40): 'before them' can be read of narrated order (5:7 is narrated before 5:12-5:13), and §8 rule 4 prefers the narrated order to be stated as such.")
r("L1F-W3-001", FO, "FX-W3-02", "Upheld as a disclosure gap under §8 rule 6 (two endings possible): Rev_rp.txt Rev.4.1 has its full stop after the last of its final five words, Rev_sbl.txt Rev.4.1 after the third of them and none at the verse end; the five words are the same after punctuation is dropped (s5_build.py). No seam is touched and no reading is chosen.")
r("L1F-W3-002", FO, "FX-W3-01", "Upheld: tier EXTRACTED on a restatement that is not what line 229 says. On the question the lens leaves to the BOSS: the two-verse sentence of 4:9-4:10 does not count as the introduction verse, because C2 tests the verse that holds the speech-introducing form, which is 4:10.")
r("L1F-W3-003", FO, "FX-W3-01", "Upheld, as L1F-W3-002.")
r("L1F-W3-004", FO, "FX-W3-01", SEAM)
r("L1F-W3-005", FO, "FX-W3-05", "Upheld, as L1-W3-006.")
r("L1F-W3-006", FO, "FX-W3-05", "Upheld as a matter of argument, not of wording alone: a tool's cap on a span that equals a WEB chapter is given as a reason against a rival, and §8 rule 9 makes chapter numbers no evidence while §6 says length and balance license nothing. With the merge the rival becomes the row; the cap disclosure that cap_sweep.py tests (TOOLKIT.md line 230) is then owed as a disclosure and is not a reason.")
r("L1F-W3-007", FO, "FX-W3-10", "Upheld, as L1F-W3-006, for the chapter-5 sentence of W3-004.")
r("L1F-W3-008", ER, None, "The finding touches §8 rule 5 (identifying a figure): the sentence ties the words-of-Jesus denial to the silence of the Lamb. This ruling identifies no figure and orders no wording on that point; it is routed to the end review.")
r("L2-W3-001", FO, "FX-W3-03", T_SYN)
r("L2-W3-002", ER, None, "As L1-W3-003: the denial holds and only its form departs from T3B writer_brief_bindings[1]; wording that changes no fact (OW-40).")
r("L2-W3-003", FO, "FX-W3-02", "Upheld, as L1F-W3-001.")
r("L2-W3-004", FO, "FX-W3-03", T_SYN)
r("L2-W3-005", FO, "FX-W3-03", T_SYN + " In the 5:1 sentence the person label is the over-tiered part (rp:Rev.5.1:1 V-2AAI-1S, twin sbl:Rev.5.1:1, REPORTED); 'a new object' may stand, since key G0975 first occurs in the part at Rev.5.1.")
r("L2-W3-006", FO, "FX-W3-01", SEAM + " The parses the lens supplies were re-measured: rp:Rev.4.9:2 V-2AAS-3P; sbl:Rev.4.9:2 V- 3FAI-P--; rp:Rev.4.10:0 V-FNI-3P, rp:Rev.4.10:12 and rp:Rev.4.10:21 V-FAI-3P, their twins future indicative.")
r("L2-W3-007", FO, "FX-W3-06", "Upheld: no word of Rev.5.7 carries key G0975 in either witness and neither verse line holds the noun's stem (s4_measure.py), so entry [7] states at EXTRACTED an object the verse does not print; entry [8] gives at EXTRACTED a reading the row's strongest_rejected_alternative gives INFERRED; entry [11] carries two tier words.")
r("L2-W3-008", FO, "FX-W3-07", "Upheld, as L1-W3-007.")
r("L2-W3-009", FO, "FX-W3-08", "Upheld in part. The person label of the 5:9 sentence of device_notes stands under EXTRACTED alone (rp:Rev.5.9:21 P-1AP is REPORTED in the layer and has no twin). Not upheld as to 'a new object' at 5:1: 'object' there is no label of mood, tense, person or case, and key G0975 first occurs in the part at Rev.5.1 (s4_measure.py).")
r("L2-W3-010", FO, "FX-W3-09", T_SYN + " The only family pair at 5:14 is AMEN, so the refs entry credits the verbs to a file that does not carry them.")
r("L2O-W3-001", FO, "FX-W3-02", "Upheld as a rule 6 disclosure gap, not as a byte defect: every quotation of the sentence is exact, and 'end with the verse' is true of RP as printed. As L1F-W3-001.")
r("L2O-W3-002", FO, "FX-W3-03", T_SYN)
r("L2O-W3-003", FO, "FX-W3-03", T_SYN)
r("L2O-W3-004", FO, "FX-W3-03", T_SYN + " Here the reading is that the speech of 4:8 has ended on rule 6 signals, which the row's boundary_rationale gives INFERRED.")
r("L2O-W3-005", FO, "FX-W3-01", SEAM + " The lemma row G3752 carries an Abbott-Smith entry under K_AS_STRONG (REPORTED) that lists Re 4:9; what it says is that lexicon's claim.")
r("L2O-W3-006", FO, "FX-W3-04", "Upheld in the narrow form: the rival is rejected with a three-word RP phrase whose first word SBLGNT does not print at Rev.4.2, while the ground the rationale names is the adverb, which both print (rp:Rev.4.2:1, twin sbl:Rev.4.2:0, key G2112). §8 rule 2 is kept by resting the rejection on the adverb.")
r("L2O-W3-007", FO, "FX-W3-03", T_SYN)
r("L2O-W3-008", FO, "FX-W3-03", T_SYN + " As L2-W3-005 for the 5:1 sentence.")
r("L2O-W3-009", FO, "FX-W3-01", SEAM)
r("L2O-W3-010", FO, "FX-W3-01", "Upheld, as L1-W3-004.")
r("L2O-W3-011", FO, "FX-W3-01", "Upheld, as L1-W3-005.")
r("L2O-W3-012", FO, "FX-W3-05", "Upheld, as L1-W3-006.")
r("L2O-W3-013", FO, "FX-W3-07", "Upheld, as L1-W3-007; ruled as a tier matter (an untiered witness reading), not as wording.")
r("L2O-W3-014", FO, "FX-W3-09", T_SYN + " rp:Rev.5.14:10 V-2AAI-3P and rp:Rev.5.14:12 V-AAI-3P are REPORTED.")
r("L2O-W3-015", FO, "FX-W3-09", T_SYN + " The only family pair at 5:14 is AMEN (s4_measure.py).")
ids = [x["finding_id"] for x in rul]
exp = ["%s-W3-%03d" % (l, i) for l, n in LANES for i in range(1, n + 1)]
assert sorted(ids) == sorted(exp) and len(set(ids)) == 42, (set(exp) ^ set(ids))
def ff(ref):
    return [x["finding_id"] for x in rul if x["ref"] == ref]
FAM12 = "LETTER_OPENING, VISION, VISION_META_TAUTA, DEURO_DEIXO, SIGN_OPHTHE, SEAL, TRUMPET, BOWL, EPISTOLARY_FRAME, KAGO_IOANNES, LETTER_COMMISSION, TADE_LEGEI"
orders = [
 {"id": "FX-W3-01", "row_id": "W3-001", "fields": ["span", "boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative", "device_notes", "observed_substrate_signals", "literature_type_guess", "confidence"],
  "order": "Merge W3-001 and W3-002 into one row for the parent unit P11 with span Rev.4.1-Rev.4.11; the row seam 4:8/4:9 is removed and no other seam moves. Rewrite the prose fields from the bytes: the onset 3:22/4:1 as W3-001 argues it, the close 4:11/5:1 as W3-002 argues it (grade B, the seated figure continuing into 5:1, one scene or two left to Fable). The seam 4:8/4:9 becomes the strongest rejected alternative and is weighed from both sides. The sentences that give §6 as a permission, and the sentence that begins a new speech 'with its introduction at 4:9', are not carried; §6 is cited whole. unit_type stays throne_scene and parent_collection P11; confidence is no higher than medium_low; the row carries the whole-chapter cap disclosure that cap_sweep.py tests (TOOLKIT.md line 230). Row ids, chunk_index_in_book and the mention of W3-004 inside W3-003's strongest_rejected_alternative follow the writer brief's schema after the merge; this order fixes none of those values. Every quotation is sliced and the quotation counts are re-measured.",
  "exact_spans": [S["s01"], S["s02"], S["s13"], S["s14"], S["s16"]],
  "fact": "(1) book_strategy_Rev.md line 229 (§6): '" + Q6 + "' Line 87 (§2 ruling 3): '" + Q2 + "' (2) Speech-introducing form: lexeme key G3004 stands at Rev.4.8 word 23 and Rev.4.10 word 28 and at no word of Rev.4.9, in both witnesses (MEASURED on W3_word_study.v1.jsonl by s4_measure.py). (3) No onset family at 4:9: the 12 families " + FAM12 + " each have a _PAIRS entry in citation_sweep_constants of rev_device_inventory.json with family_role onset_candidate, and none has a pair in 4:2-4:11; the only family pair at 4:9 and at 4:10 is DOXOLOGY, a closing_candidate; 4:9 is not among the 67 verses_web of cal_no_onset in strategy_plan_Rev.json (MEASURED by s4_measure.py). The row names the families of any sweep it counts. (4) The clause at the head of 4:9 has the subject of 4:8: key G2226 at rp:Rev.4.8:3 and rp:Rev.4.9:4. (5) Layer parses, each REPORTED: rp:Rev.4.9:2 V-2AAS-3P (A:REV.csv, decoded by C:TEGMC as aorist subjunctive); sbl:Rev.4.9:2 V- 3FAI-P-- (B:87-Re-morphgnt.txt, future indicative); rp:Rev.4.10:0 V-FNI-3P, rp:Rev.4.10:12 V-FAI-3P and rp:Rev.4.10:21 V-FAI-3P, with their twins future indicative. Whether such a future is the 'narrative verb with a new subject' of §8 rule 6 the rule's words do not settle; the row says so and rests the end of the speech of 4:8 on the response by another group. (6) W3-003 holds the like construction at 5:8 row-internal.",
  "verse": "4:9"},
 {"id": "FX-W3-02", "row_id": "W3-001", "fields": ["device_notes"],
  "order": "In the merged row, state both possible ends of the speech of the voice of 4:1 under §8 rule 6, name the signal for each and choose neither. Quote each witness by slicing and give the pointing as EXTRACTED from its file; an edition's punctuation is disclosed and is no seam evidence.",
  "exact_spans": [S["s03"]],
  "fact": "Rev_rp.txt Rev.4.1 prints its full stop after the last of its final five words. Rev_sbl.txt Rev.4.1 prints a full stop after the third of those five words and none at the end of the verse, and Rev_sbl.txt Rev.4.2 opens at the signed adverb without the conjunction RP prints. The five words are the same in both witnesses once punctuation is dropped (MEASURED by s5_build.py). Both verses lie inside the row, so no seam rests on the point.",
  "verse": "4:1"},
 {"id": "FX-W3-03", "row_id": "W3-001", "fields": ["boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative"],
  "order": "In the merged row, wherever one tier word EXTRACTED stands over both a byte quotation or device hit and a reading of syntax or person (a temporal clause, a main verb, a new subject, 'binds', a narrative verb in the first person, a speech that has ended), part them: the quotation and the device hit keep EXTRACTED with their file; the reading carries INFERRED (§8 rule 3), or REPORTED with the layer row and its source where the label is copied from W3_word_study.v1.jsonl. Never a tier above the evidence.",
  "exact_spans": [S["s04"], S["s05"], S["s06"], S["s07"], S["s08"], S["s11"], S["s12"]],
  "fact": "The same readings stand at INFERRED in W3-002 boundary_evidence_refs[0] and in W3-001 boundary_rationale. Layer rows, each REPORTED: rp:Rev.4.9:1 CONJ (key G3752); rp:Rev.4.2:1 ADV; rp:Rev.5.1:1 V-2AAI-1S with twin sbl:Rev.5.1:1 V- 1AAI-S--. Key G0975 first occurs in the part at Rev.5.1, so 'a new object' there may stand as written.",
  "verse": "4:9"},
 {"id": "FX-W3-04", "row_id": "W3-001", "fields": ["strongest_rejected_alternative"],
  "order": "In the merged row, rest the rejection of the rival '4:1 as a row alone' on the adverb of 4:2, which both witnesses print, and not on a phrase whose first word SBLGNT lacks (§8 rule 2); keep the SBLGNT disclosure at 4:2.",
  "exact_spans": [S["s09"]],
  "fact": "rp:Rev.4.2:1 (ADV, key G2112) has the twin sbl:Rev.4.2:0; Rev_sbl.txt Rev.4.2 opens at that adverb, signed, and prints no conjunction before it (MEASURED by s4_measure.py).",
  "verse": "4:2"},
 {"id": "FX-W3-05", "row_id": "W3-001", "fields": ["strongest_rejected_alternative", "boundary_rationale", "device_notes"],
  "order": "In the merged row: (a) wherever the no-straddle rule is cited, cite book_strategy_Rev.md §8 rule 1; (b) give no cap of cap_sweep.py on a whole-chapter row as a reason for or against any rival; the cap disclosure the tool tests is stated as a disclosure only.",
  "exact_spans": [S["s15"], S["s10"]],
  "fact": "The stem 'straddl' stands in book_strategy_Rev.md at lines 7 (§1), 276 (§8 rule 1) and 293 (§9) and nowhere in §5, lines 151-205 (MEASURED by s3_probe.py). §8 rule 9 makes chapter and verse numbers no evidence, and line 229 says length and balance license nothing. TOOLKIT.md line 230: a row whose span is one whole WEB chapter must carry confidence medium_low or low, frontier_flag_considered true and a cap disclosure (the chapter's verse count and a cap phrase) in boundary_rationale, device_notes or strongest_rejected_alternative.",
  "verse": "4:11"},
 {"id": "FX-W3-06", "row_id": "W3-003", "fields": ["boundary_evidence_refs"],
  "order": "Rewrite three entries. Entry [7]: say that Rev.5.7 prints no object for its verb of taking and that the scroll is read from 5:8, at INFERRED. Entry [8]: the reading 'takes up the act of 5:7' carries INFERRED, as in the row's strongest_rejected_alternative. Entry [11]: one tier word; the person label carries INFERRED, or REPORTED with the layer row and its source.",
  "exact_spans": [S["s17"], S["s18"], S["s19"]],
  "fact": "No word row of Rev.5.7 carries key G0975 in either witness, and neither verse line holds the noun's stem; the key stands at 5:1, 5:2, 5:3, 5:4, 5:5, 5:8 and 5:9 (MEASURED by s4_measure.py). rp:Rev.5.7:3 is V-2RAI-3S, key G2983 (REPORTED). rp:Rev.5.9:21 is P-1AP, decoded first person accusative plural (REPORTED, A:REV.csv and C:TEGMC), and has no twin.",
  "verse": "5:7"},
 {"id": "FX-W3-07", "row_id": "W3-003", "fields": ["device_notes"],
  "order": "Keep the departure disclosure line byte for byte and add beside it one sentence that names its verse (5:10) and its file, rev_web_departures.v1.json, with the tier EXTRACTED as to the file's words; its person labels stay INFERRED, as the row already says.",
  "exact_spans": [S["s20"]],
  "fact": "The span equals the disclosure_line of the departure_list entry Rev.5.10 of rev_web_departures.v1.json and occurs once in device_notes (MEASURED by s4_measure.py). Read without its verse it does not hold of 5:9, where rp:Rev.5.9:21 is a first-person pronoun (REPORTED).",
  "verse": "5:10"},
 {"id": "FX-W3-08", "row_id": "W3-003", "fields": ["device_notes"],
  "order": "In the sentence on 5:9, give the person label its own tier: INFERRED, or REPORTED with rp:Rev.5.9:21 and its source; the quotations and the SBLGNT disclosure keep EXTRACTED.",
  "exact_spans": [S30],
  "fact": "rp:Rev.5.9:21 P-1AP (REPORTED, A:REV.csv; decoded by C:TEGMC); no twin, since SBLGNT prints no such word at that place.",
  "verse": "5:9"},
 {"id": "FX-W3-09", "row_id": "W3-004", "fields": ["boundary_rationale", "boundary_evidence_refs"],
  "order": "Part the quotations from the readings: the words of 5:14 keep EXTRACTED from Rev_rp.txt and Rev_sbl.txt; 'narrative verbs' and 'a new subject' carry INFERRED, or REPORTED with the layer rows. In entry [7] credit rev_device_inventory.json with the AMEN hit only and the elders' verbs to Rev_rp.txt.",
  "exact_spans": [S["s21"], S["s22"]],
  "fact": "The only family pair at 5:14 in citation_sweep_constants is AMEN (MEASURED by s4_measure.py). rp:Rev.5.14:10 V-2AAI-3P (no twin) and rp:Rev.5.14:12 V-AAI-3P (twin sbl:Rev.5.14:11), each REPORTED.",
  "verse": "5:14"},
 {"id": "FX-W3-10", "row_id": "W3-004", "fields": ["strongest_rejected_alternative"],
  "order": "The seam 5:10/5:11 stands. (a) Add to the weighing of the one-row rival what §2 ruling 3 and §6 say of a hymn and the scene it answers, for the acclamations of 5:12 and 5:13, and say on what the row treats 5:11 otherwise than 5:6, which W3-003 keeps row-internal; the counter-evidence already in the row stays. (b) Remove the cap_sweep.py sentence as a reason against the rival.",
  "exact_spans": [S["s24"], S["s23"]],
  "fact": "book_strategy_Rev.md line 87: '" + Q2 + "' Line 229: '" + Q6 + "' Families at 5:11: VISION and AUDITION; at 5:6: VISION alone; 5:6 and 5:11 are both in cal_no_onset verses_web (MEASURED by s4_measure.py). §2 (line 46) says AUDITION opens a row only with a new speaker or scene; the limit (a) of the device-onset rule (line 93) names 5:2, 5:6, 15:2 and 20:12. rp:Rev.5.11:1 V-2AAI-1S and rp:Rev.5.11:3 V-AAI-1S (REPORTED). Key G3004 stands at 5:12 word 0, 5:13 word 26 and 5:14 word 4 and at no word of 5:11, so the row is no hymn row and C2 tests none.",
  "verse": "5:11"},
]
for o in orders:
    o["from_findings"] = ff(o["id"])
    assert o["from_findings"], o["id"]
    for t in o["exact_spans"]:
        hit = [rid for rid in R for f in o["fields"] if f in R[rid] and ((t in R[rid][f]) if isinstance(R[rid][f], list) else (isinstance(R[rid][f], str) and R[rid][f].count(t) == 1))]
        assert hit, (o["id"], t[:40])
er = [
 {"finding_id": "L1-W3-002", "lane": "L1", "what": "W3-001 boundary_rationale paraphrases the text's own time word for the voice of 4:1 ('" + S["s27"] + "') beside the quotation.", "why": "Wording that changes no fact; §8 rule 4. The lens's replacement is on file in lens_L1_W3.json."},
 {"finding_id": "L1-W3-003", "lane": "L1", "what": "W3-001 device_notes writes a denial as '" + S["s26"] + "', outside the six forms of T3B writer_brief_bindings[1].", "why": "The denial is true (0 sign characters in Rev_sbl.txt Rev.4.1); only the form departs. Wording that changes no fact."},
 {"finding_id": "L2-W3-002", "lane": "L2", "what": "The same denial form as L1-W3-003.", "why": "As L1-W3-003."},
 {"finding_id": "L1-W3-009", "lane": "L1", "what": "W3-004 strongest_rejected_alternative: '" + S["s28"] + "'.", "why": "Wording under §8 rule 4 (narrated order); no fact changes."},
 {"finding_id": "L1F-W3-008", "lane": "L1F", "what": "W3-003 device_notes rests its words-of-Jesus denial on '" + S["s29"] + "'.", "why": "The finding touches §8 rule 5; a BOSS ruling identifies no figure and orders no wording on the point. The names of Jesus and Christ are not measured here; the lens reports 0 tokens of either stem in RP 4:1-5:14 (REPORTED)."},
]
lr = [
 {"lane": "both", "row_id": "W3-001", "claim": "all layer_recheck records of all four rows", "what": "CONFLICTS", "ruling": "dismissed", "finding_ids": [], "reason": "Neither lens files a CONFLICTS record: L2 gives 57 HOLDS and 1 UNAVAILABLE over 58 claims, L2O 37 HOLDS and 5 UNAVAILABLE over 42 (counted by s2_dump.py). There is none to rule on."},
 {"lane": "both", "row_id": "W3-001", "claim": "boundary_rationale and strongest_rejected_alternative: the verb of 4:10 as 'a narrative verb with a new subject'", "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2-W3-006", "L2O-W3-005", "L2O-W3-009"], "reason": "L2 counts the tense reading HOLDS and files a concern without wording; L2O counts the claim UNAVAILABLE and files corrections. Re-measured: rp:Rev.4.10:0 V-FNI-3P, rp:Rev.4.10:12 and rp:Rev.4.10:21 V-FAI-3P, twins future indicative; rp:Rev.4.9:2 V-2AAS-3P against sbl:Rev.4.9:2 V- 3FAI-P-- (two forms, no twin). The layer has no category 'narrative verb'; L2O's UNAVAILABLE is the exact status. Folded into FX-W3-01."},
 {"lane": "both", "row_id": "W3-001", "claim": "device_notes: the words of the voice of 4:1 'end with the verse'", "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2-W3-003", "L2O-W3-001"], "reason": "L2 files a CONCERN, L2O a DEFECT. Witness lines re-measured (s4_measure.py, s5_build.py): the full stop stands at the verse end in RP and after the third of the last five words in SBLGNT. A rule 6 disclosure gap, not a byte defect. FX-W3-02."},
 {"lane": "both", "row_id": "W3-001", "claim": "strongest_rejected_alternative: the rival '4:1 as a row alone' rejected on the three-word head of RP 4:2", "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2O-W3-006"], "reason": "L2 step 2 says no rival is rejected on a word SBLGNT lacks; L2O files the rejection. Re-measured: rp:Rev.4.2:0 has no SBLGNT counterpart at the verse head, and rp:Rev.4.2:1 (ADV, G2112) has the twin sbl:Rev.4.2:0. The ground is the adverb; the quoted phrase includes a word SBLGNT lacks. Upheld in the narrow form, FX-W3-04."},
 {"lane": "both", "row_id": "W3-001", "claim": "strongest_rejected_alternative: the end of the speech of 4:8 on rule 6 signals, tiered EXTRACTED", "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2O-W3-004"], "reason": "Given by L2O alone. The row's boundary_rationale gives the same conclusion INFERRED (read in the rows' dump). FX-W3-03."},
 {"lane": "both", "row_id": "W3-001", "claim": "device_notes: the denial form at 4:1", "what": "DISAGREEMENT", "ruling": "for_fable_end_review", "finding_ids": ["L2-W3-002"], "reason": "Given by L2 alone among the Greek lenses. 0 sign characters in Rev_sbl.txt Rev.4.1 (s4_measure.py); form only."},
 {"lane": "both", "row_id": "W3-002", "claim": "boundary_rationale: the 5:1 sentence, 'a narrative verb in the first person' under EXTRACTED", "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2-W3-005", "L2O-W3-008"], "reason": "L2 files a CONCERN without wording, L2O a DEFECT with wording. rp:Rev.5.1:1 V-2AAI-1S, twin sbl:Rev.5.1:1 V- 1AAI-S-- (REPORTED): the label is right and its tier word is not. FX-W3-03."},
 {"lane": "both", "row_id": "W3-002", "claim": "boundary_rationale and strongest_rejected_alternative: §6 given as a permission; the no-straddle rule cited to §5", "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2O-W3-010", "L2O-W3-011", "L2O-W3-012"], "reason": "Given by L2O alone among the Greek lenses. Lines 229, 276 and the §5 range re-read by script; G3004 at Rev.4.10 word 28 and not in Rev.4.9. FX-W3-01 and FX-W3-05."},
 {"lane": "both", "row_id": "W3-003", "claim": "boundary_evidence_refs[7]: 'narrates the taking of the scroll' at EXTRACTED", "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2-W3-007"], "reason": "Given by L2 alone. No word row of Rev.5.7 carries G0975 in either witness; rp:Rev.5.7:3 V-2RAI-3S, key G2983. FX-W3-06."},
 {"lane": "both", "row_id": "W3-003", "claim": "device_notes and boundary_evidence_refs: the object pronoun of 5:10 as third person", "what": "DISAGREEMENT", "ruling": "dismissed", "finding_ids": [], "reason": "L2 counts the claim HOLDS, L2O UNAVAILABLE. Re-measured: rp:Rev.5.10:2 P-APM and its twin sbl:Rev.5.10:2 RP ----APM- carry case, number and gender and no person element; the lemma key is G0846. The layer is silent on person, as L2O says; the row tiers its person labels INFERRED, so no defect follows."},
 {"lane": "both", "row_id": "W3-003", "claim": "device_notes: the 5:9 sentence, 'the first person plural object' under EXTRACTED", "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2-W3-009"], "reason": "L2 files it; L2O step 7 finds the person labels tiered in the sentence or beside it. The row's sentence 'The person labels are INFERRED' stands at the 5:10 argument; the 5:9 sentence carries EXTRACTED alone. rp:Rev.5.9:21 P-1AP (REPORTED). Upheld for that label only, FX-W3-08."},
 {"lane": "both", "row_id": "W3-003", "claim": "device_notes: the pasted departure disclosure line", "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2-W3-008", "L2O-W3-013"], "reason": "L2 rules it a tier matter, L2O wording; the corrections differ. An untiered witness reading is a tier matter (§8 rule 3). rp:Rev.5.10:10 V-FAI-3P is REPORTED third person plural. FX-W3-07."},
 {"lane": "both", "row_id": "W3-004", "claim": "boundary_rationale and boundary_evidence_refs[7]: 'narrative verbs with a new subject' at 5:14 under EXTRACTED", "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2-W3-010", "L2O-W3-014", "L2O-W3-015"], "reason": "One finding without wording in L2, two with wording in L2O. rp:Rev.5.14:10 V-2AAI-3P, rp:Rev.5.14:12 V-AAI-3P (REPORTED); the only family at 5:14 is AMEN. FX-W3-09."},
 {"lane": "both", "row_id": "W3-001", "claim": "boundary_evidence_refs[4], [7], [9] and the close sentence of boundary_rationale under EXTRACTED", "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2-W3-001", "L2-W3-004", "L2O-W3-002", "L2O-W3-003"], "reason": "Same findings, different replacement wording ('per Rev_rp.txt (INFERRED)' against 'read in Rev_rp.txt (INFERRED)'), and L2 gives no wording for the rationale sentence. rp:Rev.4.9:1 CONJ, rp:Rev.4.2:1 ADV (REPORTED); the layer has no row for clause structure. The fix-up writer words it under FX-W3-03."},
]
PD = {"rp:Rev.5.6:15": "N-ASN", "sbl:Rev.5.6:15": "N- ----NSN-", "rp:Rev.5.6:16": "V-RAP-ASN", "sbl:Rev.5.6:16": "V- -XAPNSN-", "rp:Rev.5.6:18": "V-RPP-ASN", "sbl:Rev.5.6:18": "V- -XPPNSN-"}
words = {}
with open(SP + r"\Rev\review\extracts\W3_word_study.v1.jsonl", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i and '"id"' in line[:8]:
            o = json.loads(line)
            if o["id"] in PD:
                words[o["id"]] = o
for k, v in PD.items():
    assert words[k]["parse_code"]["value"] == v and words[k]["parse_code"]["tier"] == "REPORTED", k
endrev = []
for n in (15, 16, 18):
    a, b = "rp:Rev.5.6:%d" % n, "sbl:Rev.5.6:%d" % n
    assert words[a]["twin"]["value"] == b
    endrev.append({"rule": "parse_disagreement", "row_id": "W3-003", "tokens": [a, b], "from": ["L2", "L2O"],
                   "what": "Twin pair by rule W1 at word %d of Rev.5.6: %s has parse code %s (REPORTED, A:REV.csv; decoded accusative by C:TEGMC) and %s has %s (REPORTED, B:87-Re-morphgnt.txt; decoded nominative by F:morphgnt_sblgnt_README). The two parsings disagree in case; neither is chosen. W3-003 quotes the phrase and rests no claim on its case. Re-measured by s5_build.py." % (n, a, PD[a], b, PD[b])})
ver = [
 {"claim": "All 31 pinned inputs match their sha256; the rows copy equals the pin.", "how": "work/s1_pins.py", "result": "confirmed"},
 {"claim": "No speech-introducing form (key G3004) in Rev.4.9 in either witness; one at Rev.4.10 word 28 in each.", "how": "work/s4_measure.py on W3_word_study.v1.jsonl", "result": "confirmed"},
 {"claim": "The rows' 'sweep of 12 onset families over 4:2-4:11' finds none: 12 named families each have a _PAIRS entry with role onset_candidate and no pair in 4:2-4:11.", "how": "work/s4_measure.py on rev_device_inventory.json citation_sweep_constants; the 12 names were supplied by the coordinator's message and tested here; the writer's own script is not pinned to this lane", "result": "confirmed"},
 {"claim": "Family pairs: 4:9 DOXOLOGY; 4:10 DOXOLOGY; 4:11 HYMN_AXIOS; 5:1 VISION; 5:6 VISION; 5:8 none; 5:11 AUDITION and VISION; 5:14 AMEN. family_role: 14 onset_candidate, 19 evidence, 6 closing_candidate.", "how": "work/s4_measure.py", "result": "confirmed"},
 {"claim": "cal_no_onset verses_web (67) holds 4:1, 5:1, 5:6, 5:11 and not 4:9 or 5:14.", "how": "work/s4_measure.py on strategy_plan_Rev.json", "result": "confirmed"},
 {"claim": "Main verbs of 4:10 are future indicative in both editions; the verb of 4:9 is aorist subjunctive in RP and future indicative in SBLGNT (all REPORTED).", "how": "work/s4_measure.py, word rows rp/sbl Rev.4.9:2, Rev.4.10:0, :12, :21", "result": "confirmed"},
 {"claim": "Rev.5.7 names no scroll in either witness.", "how": "work/s4_measure.py: key G0975 by verse; stem test on both verse lines", "result": "confirmed"},
 {"claim": "RP 4:1 ends its speech words at the verse end; SBLGNT prints a full stop before the last two words and none after; the last five words agree.", "how": "work/s4_measure.py tails; asserts in work/s5_build.py", "result": "confirmed"},
 {"claim": "Rev_sbl.txt Rev.4.1 holds no sign character.", "how": "work/s4_measure.py, U+2E00-U+2E05 count 0", "result": "confirmed"},
 {"claim": "The no-straddle rule stands in §8 rule 1 (line 276), not in §5 (lines 151-205).", "how": "work/s3_probe.py line scan of book_strategy_Rev.md", "result": "confirmed"},
 {"claim": "W3-002's two §6 sentences match line 229 of the strategy.", "how": "work/s5_build.py copies the sentence of line 229; compared with spans s13 and s14 by reading", "result": "refuted"},
 {"claim": "T3B writer_brief_bindings[1] allows 'no SBL sign' among six denial forms.", "how": "work/s3_probe.py", "result": "confirmed"},
 {"claim": "The departure disclosure_line of Rev.5.10 stands verbatim once in W3-003 device_notes.", "how": "work/s4_measure.py", "result": "confirmed"},
 {"claim": "Three twin pairs of Rev.5.6 (words 15, 16, 18) disagree in case between the editions.", "how": "work/s4_measure.py and asserts in work/s5_build.py", "result": "confirmed"},
 {"claim": "The pronoun of 5:10 has no person element in either parse code.", "how": "work/s4_measure.py: P-APM; RP ----APM-", "result": "confirmed"},
 {"claim": "Every exact span of every order occurs in the landed row field it names (once, for a string field).", "how": "work/s4_measure.py section I (29 spans, 0 bad) and asserts in work/s5_build.py", "result": "confirmed"},
 {"claim": "The landed rows pass the five pinned tools.", "how": "run_validator_suite.py, check_tiling.py, citation_sweep.py, check_marks.py, _validate_writer_part_rev.py on work/W3_rows.jsonl", "result": "confirmed"},
]
ta = [
 {"target": "4:1-5:14 throne and scroll as one or two", "rows": ["W3-001", "W3-002", "W3-003", "W3-004"], "follows_disposition": True,
  "evidence": ["Two parents in one part: W3-001 and W3-002 carry P11 and tile 4:1-4:11, W3-003 and W3-004 carry P12 and tile 5:1-5:14; no row crosses 4:11/5:1 (check_tiling.py GREEN, 25 of 25; _validate_writer_part_rev.py tiling EXACT).",
               "W3-002 and W3-003 report the seam 4:11/5:1 from both sides, cite the grade B of §5 and leave one scene or two to Fable; neither decides the class question and both are medium_low.",
               "FX-W3-01 removes a row seam inside P11 only; the parent seam 4:11/5:1 and the two-parent shape stay as the disposition has them."]},
 {"target": "hymns as unit closers at every candidate seam; the four 'in the Spirit' markers", "rows": ["W3-001", "W3-002", "W3-003", "W3-004"], "follows_disposition": False,
  "evidence": ["W3-003 and W3-004 follow it: each hymn stands in a row with its speech-introducing form (G3004 at 5:9 word 4, 5:12 word 0, 5:13 word 26, 5:14 word 4), each end names a rule 6 signal, and no hymn opens a parent.",
               "W3-001 follows it for the hymn of 4:8 (G3004 at 4:8 word 23) and for the marker of 4:2, which stands on the second verse of P11, is said to open nothing and bears no seam.",
               "W3-002 does not follow the extent rule the disposition names (§8 rule 6 with C2, and §6): the row is the hymn of 4:11 with its introduction, it opens at 4:9, a verse with no speech-introducing form, and it supports itself with §6 cited in half. FX-W3-01 returns the hymn to the row of the scene it answers.",
               "No row is typed hymn, so C2 tests none; the typing is not the defect."]},
]
unres = [
 {"what": "Whether a response-and-acclamation group that follows a hymn inside one scene (4:9-4:11; 5:11-5:14) is a row of its own is a class question. This ruling decides the two sites on the strategy's own rules (no device and no introduction verse at 4:9; two families, first-person verbs and a new group at 5:11) and not on a general answer.", "why_it_matters": "A different class answer at the end review would move the seam 5:10/5:11 or restore 4:8/4:9; both rows stay medium_low meanwhile."},
 {"what": "Whether a future indicative that answers a whenever-clause is the 'narrative verb with a new subject' of §8 rule 6. The strategy does not define the term and the layer has no such category.", "why_it_matters": "It was one of two signals for the removed seam 4:8/4:9; the merged row must not lean on it without saying so."},
 {"what": "The writer's scripts gen_rows_w3.py and check_w3.py are not pinned to this lane. The 12 family names were given by the coordinator's message and tested here against the pinned inventory; that the writer's script used exactly that list is REPORTED.", "why_it_matters": "The denial holds on the 12 names and on all 39 families (the only pair at 4:9 is DOXOLOGY); the count's provenance inside the writer's script is not measured by this lane."},
 {"what": "sbl:Rev.5.10:10 is coded V- 3FAI-P-- (future, REPORTED) while SBLGNT's printed form there differs from RP's by one letter; the two tokens are not twins. Both Greek lenses note it and neither adjudicates; nor does this ruling.", "why_it_matters": "No row rests a claim on SBLGNT's tense at 5:10; a later step should not cite the layer for a shared future there without saying so."},
 {"what": "W3-001 says no morphology layer is staged, as §8 rule 3 of the pinned strategy does; the word-study layer is now installed.", "why_it_matters": "The fix-up writer needs to be told which statement governs the merged row; this ruling lets layer labels be cited as REPORTED with their rows."},
 {"what": "The suite's register member reports FLAGS (triage); this lane did not read the individual flags. cap_sweep.py is not pinned; its contract was read from TOOLKIT.md line 230 only. That the part validator requires the departure line verbatim is REPORTED by lens L2O and was not measured here.", "why_it_matters": "FX-W3-05 and FX-W3-07 rest on those contracts as reported; the fix-up validators will show whether they hold."},
 {"what": "Grammar claims about 3:22 and 6:1 lie outside the part's extract (4:1-5:14).", "why_it_matters": "W3-004's first-person verb at 6:1 is UNAVAILABLE on the layer here; the bytes were collated by all four lenses."},
]
E19 = "I ran no listing and no glob: no directory listing, no existence check, no shell wildcard and no recursive search. Every Read, grep, sed and script open named one exact file path given in the brief or a file this lane wrote under its own OUT. I opened no transcript, no .output file and no other lane's work."
D = {"attempt_id": "rev_review_pb_w3_a1", "execution_id": "rev_review_pb_w3_a1#e1", "book": "Rev", "lane": "PB", "part": "W3",
     "rows_file": {"path": "Rev/writer_landed/W3/W3_rows.jsonl", "sha256": rows_sha},
     "lens_inputs": lens_inputs, "verdict": "FIXUP", "rulings": rul, "corrections_in_order": [], "expected_rows_sha256_after": None,
     "fixup_orders": orders, "dismissed": [], "for_fable_end_review": er, "layer_rulings": lr, "end_review": endrev,
     "target_answers": ta, "verification": ver, "unresolved_uncertainty": unres, "e19_selfreport": E19,
     "limit": "one BOSS ruling on one part; candidate-only, non-authorizing research"}
assert sorted(x["finding_id"] for x in er) == sorted(x["finding_id"] for x in rul if x["disposition"] == ER)
# Greek collation
G = r"\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E05"
RUN = re.compile("[%s](?:[%s ,·]*[%s])?" % (G, G, G))
rng = [k for k in rp if (k == "Rev.3.22" or k.startswith("Rev.4.") or k.startswith("Rev.5.") or k == "Rev.6.1")]
stats = {"checked": 0, "bound": 0, "fallback": 0, "missing": []}
def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)
for s in strings(D):
    lead = re.match(r"(rp|sbl):Rev\.(\d+)\.(\d+) \[", s)
    for m in RUN.finditer(s):
        g = m.group(0); stats["checked"] += 1
        nx = re.match(r"\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)", s[m.end():])
        b = nx or None
        ok = False
        if b:
            src = rp if b.group(1) == "rp" else sbl
            ok = g in src.get("Rev.%s.%s" % (b.group(2), b.group(3)), "")
            if ok: stats["bound"] += 1
        if not ok and lead:
            src = rp if lead.group(1) == "rp" else sbl
            ok = g in src.get("Rev.%s.%s" % (lead.group(2), lead.group(3)), "")
            if ok: stats["bound"] += 1
        if not ok:
            ok = any(g in rp[k] for k in rng) or any(g in sbl.get(k, "") for k in rng)
            if ok: stats["fallback"] += 1
        if not ok:
            stats["missing"].append(g)
assert not stats["missing"], stats["missing"][:5]
D["greek_collation"] = {"strings_checked": stats["checked"], "all_found": True,
    "method": "work/s5_build.py: every Greek-script run in every string of this deliverable was tested as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt: %d runs in the verse and witness named by the ref token that follows or leads them, %d runs in a verse of 3:22-6:1 of one of the two witnesses; 0 not found. Every run stands inside an exact span copied by work/s4a_spans.py from the landed rows; this lane typed and assembled no Greek." % (stats["bound"], stats["fallback"])}
order_keys = ["attempt_id", "execution_id", "book", "lane", "part", "rows_file", "lens_inputs", "verdict", "rulings", "corrections_in_order", "expected_rows_sha256_after", "fixup_orders", "dismissed", "for_fable_end_review", "layer_rulings", "end_review", "target_answers", "verification", "greek_collation", "unresolved_uncertainty", "e19_selfreport", "limit"]
D = {k: D[k] for k in order_keys}
blob = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in blob
with open(W + r"\items.jsonl", "wb") as f:
    for x in rul:
        f.write((json.dumps(x, ensure_ascii=False) + "\n").encode("utf-8"))
with open(W + r"\cursor.json", "wb") as f:
    f.write((json.dumps({"next": "DONE", "saved": len(rul)}) + "\n").encode("utf-8"))
target = W + r"\ruling_PB_W3.draft.json" if "--draft" in sys.argv else OUTD + r"\ruling_PB_W3.json"
with open(target, "wb") as f:
    f.write(blob)
from collections import Counter
print("wrote", target, "bytes", len(blob), "sha256", hashlib.sha256(blob).hexdigest())
print("rulings", len(rul), dict(Counter(x["disposition"] for x in rul)), "orders", len(orders), "end_review_items", len(er), "layer_rulings", len(lr), "parse_disagreements", len(endrev))
print("greek", stats["checked"], "bound", stats["bound"], "fallback", stats["fallback"])
print("Q6:", Q6); print("Q2:", Q2)
