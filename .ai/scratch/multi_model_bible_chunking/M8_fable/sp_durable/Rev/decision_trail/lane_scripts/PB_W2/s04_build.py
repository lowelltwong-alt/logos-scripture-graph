# -*- coding: utf-8 -*-
"""Build the PB W2 ruling. usage: s04_build.py draft | final
draft: applies the corrections to a private copy, writes work/W2_rows_corrected.jsonl and work/ruling_draft.json.
final: reads the tool outputs saved under work, adds the verification entries, collates every Greek run and writes
       the deliverable, items.jsonl and cursor.json. No Greek is typed here: every Greek string is copied from a lens
       deliverable's exact_correction (itself collated below against the witness files)."""
import hashlib, json, os, re, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W2"
WORK = OUT + r"\work"
ROWS_SHA = "e0df9368edd03594eeaffa26d6cc305d6b027774ecf28995341ff390e8b53526"
LENS_SHA = {"L1": "15303e9afeed696368ed96e22a2b5980a626f067f9ee883b7d00120f1245a54b",
            "L1F": "20513f65d29a42d9dbc871b6ceec91ee51e7c7beed9dfd79e00cdc1f99b55c26",
            "L2": "8b3010e24444b8e0b967b61267ed52555496cd511b86126f79080f1d21ab3028",
            "L2O": "6952f8593e333390501d14220dd0509c9e589df5d1773f29410a2add99404009"}
mode = sys.argv[1]
sha = lambda b: hashlib.sha256(b).hexdigest()


def wr(path, text):
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))


L, F, LANE = {}, {}, {}
for ln in LENS_SHA:
    b = open(SP + "\\Rev\\review\\landed\\lens_%s_W2.json" % ln, "rb").read()
    assert sha(b) == LENS_SHA[ln], ln
    L[ln] = json.loads(b.decode("utf-8"))
    for f in L[ln]["findings"]:
        F[f["id"]] = f
        LANE[f["id"]] = ln
base = open(WORK + r"\W2_rows.jsonl", "rb").read()
assert sha(base) == ROWS_SHA

# ---- corrections: (source finding whose exact_correction is installed, from_findings, reason)
S3 = "work/s03_measure.py"
CORR = [
 ("L2O-W2-001", ["L2O-W2-001"], "RP 1:17 narrates before the speech opens: the two narrative verbs the finding names stand at character offsets 21 and 60 of the verse line and the speech-introducing participle the row quotes at 97 (%s section 3); the sentence's natural reading, that no narrative verb stands before that speech, is false of the bytes, and the row's own boundary_rationale states the true fact (none between the speech's opening and 4:1)." % S3),
 ("L2O-W2-002", ["L2O-W2-002"], "Measured on the accent-stripped lines of both witnesses (%s section 4): the star and lampstand stems stand in 1:20 and 2:1 and in none of 1:17, 1:18, 1:19. So 1:17-1:19 interpret neither, and 2:1 takes up the images of 1:20: a link across the B-graded seam that the row did not disclose (OW-3: the seam is argued from both sides). Both quoted runs are exact in RP 2:1." % S3),
 ("L1-W2-001", ["L1-W2-001", "L1F-W2-002", "L2-W2-002", "L2O-W2-003"], "The quoted words are byte-exact in RP 2:4 (%s section 1). A reading sliced from the witness file is EXTRACTED with the file named (strategy section 8 rule 3); INFERRED was other than the evidence." % S3),
 ("L1F-W2-001", ["L1F-W2-001", "L2-W2-001", "L2O-W2-004"], "rev_device_inventory.json formulae.coming_soon_any.witness_disagreements lists Rev.2.5 with rp true and sbl false; its rp_quote is exact in RP 2:5 and the quote's last word is absent from SBLGNT 2:5 (%s section 2). The inventory's how_these_are_used line asks that such a hit be quoted from RP with the SBLGNT reading disclosed. The fact is installed once, in boundary_evidence_refs, with the RP words and an sbl: entry." % S3),
 ("L2O-W2-005", ["L1-W2-003", "L1F-W2-003", "L2-W2-003", "L2O-W2-005"], "The rival at 2:9/2:10 was rejected on a verse count alone, which strategy section 8 rule 14 bars ('Length and balance are never reasons', line 289). The count is replaced by a ground in the bytes: the same noun form stands in RP 2:9 and RP 2:10 (%s section 5) and the second person singular runs across the verse line (rp:Rev.2.9:12 V-PAI-2S, rp:Rev.2.10:1 V-PNM-2S, rp:Rev.2.10:3 V-PAI-2S; tier REPORTED, decoded by C:TEGMC). The row's next sentence (no device family at the head of 2:10) stays; no family pair stands at 2:10 (section 2)." % S3),
 ("L1-W2-004", ["L1-W2-004", "L1F-W2-004"], "Field mirror of correction 5: the refs entry gave 'two-verse halves' as the reason, a verse count (strategy section 8 rule 14)."),
 ("L1-W2-007", ["L1-W2-007", "L1F-W2-005", "L2-W2-004", "L2O-W2-007"], "COMING_SOON_PAIRS holds [2, 16]; of the 60 inventory pairs inside the eight spans this is the one that no signals list names (%s section 2). The inventory's rp_quote for the family is exact in RP 2:16 and its last word stands in SBLGNT 2:16 too, so no witness disclosure is owed." % S3),
 ("L1-W2-008", ["L1-W2-008", "L1F-W2-006"], "The word 'ceiling' occurs 0 times in book_strategy_Rev.md, and line 229 gives three to nine verses 'As guidance only' (%s section 7); the sentence carried EXTRACTED for a limit the file does not hold. L1's deletion is installed rather than L1F's rewording, so that no verse-count comparison stays under the EXTRACTED tag; what remains (twelve verses; P07 and P10 may take three rows) is what line 229 says." % S3),
 ("L2O-W2-010", ["L2O-W2-010", "L2-W2-005"], "The second person plural begins before the seam: rp:Rev.2.23:22 P-2DP and rp:Rev.2.23:27 P-2GP, with twins sbl:Rev.2.23:22 and sbl:Rev.2.23:27 dative plural and genitive plural; every second-person token of 2:18-2:22 is singular (%s section 6; tier REPORTED, A:REV.csv decoded by C:TEGMC, and F:morphgnt_sblgnt_README). What 2:24 adds is rp:Rev.2.24:1 CONJ, rp:Rev.2.24:2 V-PAI-1S and the dative plural group at rp:Rev.2.24:3-5. The row now discloses this." % S3),
 ("L1F-W2-007", ["L1-W2-009", "L1F-W2-007"], "The first reason against the one-row rival was a verse count (strategy section 8 rule 14). L1F's wording is installed: it also drops 'clear', which the plural of 2:23 does not bear (correction 9)."),
 ("L1F-W2-008", ["L1-W2-010", "L1F-W2-008"], "Field mirror of correction 10: the refs entry answered the merge rival with 'above the nine-verse guidance' under an EXTRACTED tag."),
 ("L1F-W2-010", ["L1F-W2-010", "L2O-W2-011"], "One tier word covered a denial and an inference. No family pair stands at 2:24 (%s section 2), which is what the inventory supports; that the onset rests on the change of addressee is the row's reading and is INFERRED (strategy section 8 rule 3: each denial its own sentence). L1F and L2O give the identical correction." % S3),
 ("L2O-W2-012", ["L2O-W2-012"], "The far-side mirror of correction 9: this row rests its onset on the turn at 2:24, and the clause it quotes from 2:23 already has the plural (rp:Rev.2.23:22 P-2DP, rp:Rev.2.23:27 P-2GP; REPORTED). The quoted run is exact in RP 2:24."),
 ("L2O-W2-013", ["L1-W2-011", "L1F-W2-011", "L2O-W2-013"], "The merge rival was rejected on a verse count alone (strategy section 8 rule 14). L2O's wording is installed: it names the Greek the row itself rests the seam on, exact in RP 2:24, and agrees with corrections 9 and 13."),
 ("L1F-W2-012", ["L1-W2-012", "L1F-W2-012"], "Field mirror of correction 14: the refs entry gave 'above the nine-verse guidance' as the reason."),
 ("L1-W2-016", ["L1-W2-016", "L1F-W2-013", "L2-W2-006", "L2O-W2-014"], "The quoted words are byte-exact in RP 3:11 (%s section 1); a reading sliced from the witness file is EXTRACTED with the file named (strategy section 8 rule 3)." % S3),
 ("L2-W2-007", ["L2-W2-007", "L2O-W2-015"], "The inventory's formulae.meta_tauta_eidon entry (1580 characters) holds none of 'first', '1st', '1sg' (%s section 2), so the person label is not EXTRACTED from it; a grammatical label is the row's reading and INFERRED (strategy section 8 rule 3), as the row's own boundary_rationale tiers it. Rev.4.1 lies outside the W2 extract (UNAVAILABLE there)." % S3),
]
corrections = []
src_of = {}
for n, (src, ff, why) in enumerate(CORR, 1):
    ec = F[src]["exact_correction"]
    corrections.append({"n": n, "row_id": F[src]["row_id"], "field": ec["field"], "old": ec["old"], "new": ec["new"], "from_findings": ff, "reason": why})
    for x in ff:
        assert x not in src_of, x
        src_of[x] = n

# ---- apply, exactly as apply_part_ruling.py does
lines = base.decode("utf-8").split("\n")
trail = lines[-1] == ""
body = lines[:-1] if trail else lines
rows = [json.loads(x) for x in body]
ids = [r["decision_id"] for r in rows]
for c in corrections:
    at = [k for k, x in enumerate(ids) if x == c["row_id"]]
    assert len(at) == 1, c["n"]
    r = rows[at[0]]
    v = r[c["field"]]
    if isinstance(v, str):
        assert v.count(c["old"]) == 1, (c["n"], v.count(c["old"]))
        r[c["field"]] = v.replace(c["old"], c["new"], 1)
    else:
        assert v == c["old"], c["n"]
        r[c["field"]] = c["new"]
    body[at[0]] = json.dumps(r, ensure_ascii=False)
result = ("\n".join(body) + ("\n" if trail else "")).encode("utf-8")
assert b"\r" not in result
wr_b = open(WORK + r"\W2_rows_corrected.jsonl", "wb")
wr_b.write(result)
wr_b.close()
EXPECT = sha(result)

# ---- rulings on every finding
END = {
 "L1-W2-002": "W2-001 boundary_rationale: the sentence saying that seven verses fit the granularity range.",
 "L1-W2-005": "W2-002 boundary_rationale: the sentence joining 'both edges carry the full formula' to the four-verse fit, under one EXTRACTED tag naming the strategy.",
 "L1-W2-006": "W2-003 boundary_rationale: the sentence saying that six verses fit the granularity range.",
 "L1-W2-015": "W2-006 boundary_rationale: the sentence saying that six verses fit the granularity range.",
 "L1-W2-017": "W2-007 boundary_rationale: the sentence saying that seven verses fit the granularity range.",
 "L1-W2-018": "W2-008 boundary_rationale: the sentence saying that nine verses stand at the top of the range and that the guidance allows up to three rows.",
 "L1-W2-013": "W2-005 observed_substrate_signals: the label 'speech formula 2:24 (onset)'; W2-004 carries the twin label 'speech formula 2:24 (far side)'.",
 "L2O-W2-006": "W2-002 boundary_rationale, onset far side: '2:7 ends the prior proclamation with the hearing formula', where the victor promise follows the formula in the same verse.",
 "L2O-W2-008": "W2-003 boundary_rationale, onset far side: the same wording at 2:11.",
 "L2O-W2-009": "W2-004 boundary_rationale, onset far side: the same wording at 2:17.",
 "L1F-W2-009": "Whether P07 is better one row (2:18-2:29) or the two rows W2-004 and W2-005, and why the turn at 2:24 divides P07 while the turn at 3:19/3:20 stays inside W2-008.",
}
LENGTHFIT = "A wording finding that changes no fact (OW-40). The sentence states that the span's verse count fits the granularity guidance of strategy line 229; it rejects no rival, and neither seam of the row rests on it: both stand on formula families measured in the inventory (LETTER_OPENING on the first verse and HEARING on the last verse of every parent, %s section 2). Strategy section 8 rule 14 bars length as a reason; whether a sentence of fit reads as one is a question of wording for the end review." % S3
ENDWHY = {
 "L1-W2-002": LENGTHFIT, "L1-W2-005": LENGTHFIT, "L1-W2-006": LENGTHFIT, "L1-W2-015": LENGTHFIT, "L1-W2-017": LENGTHFIT, "L1-W2-018": LENGTHFIT,
 "L1-W2-013": "A wording finding that changes no fact (OW-40). No family pair stands at 2:24 (%s section 2), and the row's prose already says that its opening verse belongs to no onset family (made a sentence of its own by correction 12); the label is the rows' own name for the first-person verb of speaking at rp:Rev.2.24:2 (V-PAI-1S, REPORTED). W2-004 carries the twin label, which no lens corrected, so a one-row change would leave the pair uneven." % S3,
 "L2O-W2-006": "A wording finding that changes no fact (OW-40). 2:7 is the last verse of P04 and holds the HEARING family, which is all the sentence's EXTRACTED tag claims; VICTOR also has a pair at 2:7 (%s section 2) and W2-001 names both at its own close. That the formula is not the verse's last word is a precision of wording." % S3,
 "L2O-W2-008": "A wording finding that changes no fact (OW-40): as L2O-W2-006, at 2:11, where HEARING and VICTOR both have a pair (%s section 2) and W2-002 names both at its own close." % S3,
 "L2O-W2-009": "A wording finding that changes no fact (OW-40): as L2O-W2-006, at 2:17, where HEARING and VICTOR both have a pair (%s section 2) and W2-003 names both at its own close." % S3,
 "L1F-W2-009": "Measured (%s sections 2, 6 and 8): no family pair at 2:23 or 2:24; Rev.2.24 is not among the RP paragraph starts; the second person plural begins at rp:Rev.2.23:22 and :27, before the seam. The seam stands in this ruling at the rows' own medium confidence: strategy line 229 lets P07 take up to three rows, C14 holds for P07, and 2:24 carries a particle, a first-person verb of speaking and a named dative plural group (rp:Rev.2.24:1 CONJ, :2 V-PAI-1S, :3-5; REPORTED). The plural of 2:23 is now disclosed in both rows (corrections 9 and 13) and the verse-count reasons are struck (corrections 8, 10, 11, 14, 15). What is left is a choice between two shapes the strategy permits; a merge would need a writer, no byte of either row is wrong, and both rows already name this seam as an end-review question. It is not sent to the fix-up." % S3,
}
DISMISS = {
 "L1-W2-014": "The row tiers the departure line EXTRACTED with its file named, which is what strategy section 8 rule 3 asks of a value taken from another file, and the line stands verbatim in rev_web_departures.v1.json (%s section 9). The proposed sentence would add that no morphology layer is staged; for this review one is installed, and it reports rp:Rev.2.27:11 as V-2FPI-3S and rp:Rev.2.27:8 as N-NPN (tier REPORTED, C:TEGMC), which bears the line's labels; both Greek lenses record HOLDS for them. Installing the sentence would put a statement into the row that the review's own inputs contradict." % S3,
}
NOTE = {
 "L1-W2-003": "Installed in L2O's wording (correction 5), which names the Greek link; L1's wording remedies the same defect.",
 "L1F-W2-003": "Installed in L2O's wording (correction 5); the row's sentence on the absent device family, which L1F kept as the reason, stays in the row.",
 "L2-W2-003": "L2 offered the Greek facts and no wording; L2O's exact correction on the same rival is installed (correction 5).",
 "L1F-W2-004": "Installed in L1's wording (correction 6), which agrees with the reason of correction 5.",
 "L1F-W2-006": "Installed as L1's deletion (correction 8) rather than the rewording to 'guidance'.",
 "L1-W2-009": "Installed in L1F's wording (correction 10), which also drops 'clear'.",
 "L1-W2-010": "Installed in L1F's wording (correction 11).",
 "L1-W2-011": "Installed in L2O's wording (correction 14).",
 "L1F-W2-011": "Installed in L2O's wording (correction 14).",
 "L1-W2-012": "Installed in L1F's wording (correction 15).",
 "L2-W2-001": "The same fact as L1F-W2-001; L1F's form is installed (correction 4) because it also quotes RP, as the inventory's usage line asks.",
 "L2O-W2-004": "The same fact as L1F-W2-001, proposed for device_notes; it is installed once, in boundary_evidence_refs (correction 4), and a second sentence would repeat it.",
 "L2-W2-005": "L2 offered the fact and no wording; L2O's exact correction on the same sentence is installed (correction 9).",
 "L2O-W2-015": "The same defect as L2-W2-007; L2's wording is installed (correction 17).",
}
order = [f["id"] for ln in ("L1", "L1F", "L2", "L2O") for f in L[ln]["findings"]]
assert len(order) == 53 and len(set(order)) == 53
rulings, dismissed, endrev = [], [], []
for fid in order:
    ln = LANE[fid]
    if fid in src_of:
        n = src_of[fid]
        why = NOTE.get(fid, "") + (" " if fid in NOTE else "") + corrections[n - 1]["reason"]
        rulings.append({"finding_id": fid, "lane": ln, "disposition": "correction", "ref": "correction %d" % n, "reason": why})
    elif fid in END:
        rulings.append({"finding_id": fid, "lane": ln, "disposition": "for_fable_end_review", "ref": None, "reason": ENDWHY[fid]})
        endrev.append({"finding_id": fid, "lane": ln, "what": END[fid], "why": ENDWHY[fid]})
    elif fid in DISMISS:
        rulings.append({"finding_id": fid, "lane": ln, "disposition": "dismissed", "ref": None, "reason": DISMISS[fid]})
        dismissed.append({"finding_id": fid, "lane": ln, "reason": DISMISS[fid]})
    else:
        raise SystemExit("unruled " + fid)
assert len(rulings) == 53

# ---- layer rulings: no CONFLICTS record exists in either Greek lens (counted below); these are the disagreements
nconf = {ln: sum(1 for rc in L[ln]["rows_checked"] for lr in rc.get("layer_recheck", []) if lr["verdict"] == "CONFLICTS") for ln in ("L2", "L2O")}
nrec = {ln: sum(len(rc.get("layer_recheck", [])) for rc in L[ln]["rows_checked"]) for ln in ("L2", "L2O")}
LR = [
 ("W2-001", "strongest_rejected_alternative: the clause saying the speech of 1:17-1:20 has no narrative verb before it", "upheld", ["L2O-W2-001"], "L2O gives a finding; L2 gives none on this clause. Rev.1.17 lies outside the W2 extract, so the layer is UNAVAILABLE to both; decided on the RP bytes: two narrative verbs at offsets 21 and 60 of RP 1:17 precede the speech-introducing participle at 97, and all three strings stand in SBLGNT 1:17 (s03 section 3). Correction 1."),
 ("W2-001", "strongest_rejected_alternative: the clause saying 1:17-1:20 interpret the vision of stars and lampstands", "upheld", ["L2O-W2-002"], "L2O gives a finding; L2 gives none. Not a layer claim (1:17-1:20 lie outside the extract); decided on the witness lines: both stems stand in 1:20 and 2:1 and in none of 1:17-1:19, in RP and in SBLGNT (s03 section 4). Correction 2."),
 ("W2-001", "boundary_evidence_refs and observed_substrate_signals: COMING_SOON at 2:5 named with no SBLGNT disclosure", "upheld", ["L2-W2-001", "L2O-W2-004", "L1F-W2-001"], "Both lenses give the fact and differ in the field and wording of the remedy (L2 an sbl: refs entry; L2O a device_notes sentence). The fact is measured in the inventory and both witness lines (s03 section 2); it is installed once, in the refs (correction 4). No word row was needed."),
 ("W2-002", "strongest_rejected_alternative: the rejection of the 2:9/2:10 rival on two-verse halves", "upheld", ["L2-W2-003", "L2O-W2-005"], "Different verdicts on one claim: L2 a CONCERN with no correction, L2O a DEFECT with one. Re-measured: rp:Rev.2.9:12 V-PAI-2S, rp:Rev.2.10:1 V-PNM-2S, rp:Rev.2.10:3 V-PAI-2S, rp:Rev.2.10:22 V-PNM-2S (REPORTED, C:TEGMC); the noun form of RP 2:9 returns byte-identical in RP 2:10 (s03 sections 5 and 6). The lemma row L2O cites for that noun was not re-read here; the ruling rests on the witness bytes and the parse rows. Correction 5."),
 ("W2-002", "boundary_rationale: '2:7 ends the prior proclamation with the hearing formula'", "for_fable_end_review", ["L2O-W2-006"], "L2O gives a wording finding; L2 gives none. HEARING and VICTOR both have a pair at 2:7 (s03 section 2); L2O's own layer record on the claim is HOLDS (rp:Rev.2.7:3). No fact of the row is false; the order inside the verse is a precision of wording."),
 ("W2-003", "boundary_rationale: '2:11 ends the prior proclamation with' the hearing formula", "for_fable_end_review", ["L2O-W2-008"], "As at 2:7: L2O alone; HEARING and VICTOR both have a pair at 2:11 (s03 section 2); wording."),
 ("W2-004", "boundary_rationale: '2:17 ends the prior proclamation with' the hearing formula", "for_fable_end_review", ["L2O-W2-009"], "As at 2:7: L2O alone; HEARING and VICTOR both have a pair at 2:17 (s03 section 2); wording."),
 ("W2-004", "boundary_rationale: '2:24 turns ... to new addressees'", "upheld", ["L2-W2-005", "L2O-W2-010"], "Both lenses record HOLDS for the named group and both give the fact that the plural begins in 2:23; L2 gives no correction and L2O gives one. Re-measured: rp:Rev.2.23:22 P-2DP, rp:Rev.2.23:27 P-2GP, sbl:Rev.2.23:22 dative plural, sbl:Rev.2.23:27 genitive plural, rp:Rev.2.24:0 P-2DP, rp:Rev.2.24:1 CONJ, rp:Rev.2.24:2 V-PAI-1S, rp:Rev.2.24:4 A-DPM; the second-person tokens of 2:18-2:22 are all singular (REPORTED; s03 section 6). The twins agree in case and number. Correction 9."),
 ("W2-004", "strongest_rejected_alternative: '2:24 carries a clear change of addressee'", "upheld", ["L2O-W2-010", "L1F-W2-007"], "L2O's record on this clause is UNAVAILABLE; L2 has no record on it and HOLDS on the rationale's sister clause. L2O's reading is the accurate one: the word rows give person, case and number on both sides of the seam and no referent, so a change of addressee as such is not a layer fact. The word 'clear' is removed by correction 10 and the sentence stays INFERRED."),
 ("W2-005", "boundary_rationale: the sentence joining 'no onset family' and 'the onset rests on that change of addressee' under EXTRACTED", "upheld", ["L2O-W2-011", "L1F-W2-010"], "L2O gives a tier finding; L2 gives none. No family pair at 2:24 in the inventory (s03 section 2); the inference is the row's own. Correction 12."),
 ("W2-005", "boundary_rationale, onset far side: the 2:23 clause quoted with no word on its plural", "upheld", ["L2O-W2-012"], "L2O gives a finding on this row; L2 files the fact on W2-004 only. The same rows as the W2-004 entry above (rp:Rev.2.23:22, rp:Rev.2.23:27 and twins; REPORTED). Correction 13."),
 ("W2-005", "strongest_rejected_alternative: the merge rival rejected 'as above the nine-verse guidance'", "upheld", ["L2O-W2-013"], "L2O gives a finding; L2 names the matter under unresolved_uncertainty and files none. Not a layer claim; strategy section 8 rule 14 (line 289) decides it. Correction 14."),
 ("W2-005", "device_notes: 'RP has a 3sg passive verb whose subject is the neuter-plural vessels of the simile'", "dismissed", [], "Different verdicts on one claim: L2 HOLDS on the whole sentence; L2O HOLDS on the two labels and UNAVAILABLE on the subject relation. Re-measured: rp:Rev.2.27:11 V-2FPI-3S, rp:Rev.2.27:8 N-NPN, sbl:Rev.2.27:8 nominative plural neuter, sbl:Rev.2.27:11 third singular present passive (REPORTED). L2O's narrower verdict is the accurate one, since the layer carries no syntax; neither lens files a finding and the row tiers the line EXTRACTED from rev_web_departures.v1.json, where it stands verbatim. No change to the row."),
]
layer_rulings = [{"lane": "both", "row_id": a, "claim": b, "what": "DISAGREEMENT", "ruling": c, "finding_ids": d, "reason": e} for a, b, c, d, e in LR]

# ---- end_review: both lenses' entries carried, each token re-measured from the extract
W = {}
with open(SP + r"\Rev\review\extracts\W2_word_study.v1.jsonl", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i and '"id"' in line[:8]:
            o = json.loads(line)
            W[o["id"]] = o


def pcode(t):
    o = W[t]
    return "%s %s (%s, %s)" % (t, o["parse_code"]["value"], o["parse_decoded"].get("summary") or "/".join(str(x) for x in (o["parse_decoded"].get("value") or {}).values()), o["parse_code"]["tier"])


er = {}
for ln in ("L2", "L2O"):
    for e in L[ln].get("end_review", []):
        assert e["rule"] == "parse_disagreement"
        k = e["row_id"]
        er.setdefault(k, {"tokens": [], "from": []})
        for t in e["tokens"]:
            if t not in er[k]["tokens"]:
                er[k]["tokens"].append(t)
        er[k]["from"].append(ln)
end_review = []
for k in sorted(er):
    kind = "the twins' decoded gender differs (neuter against masculine); case and number agree" if k == "W2-006" else "the twins differ in part-of-speech label on an identical form (verb against particle, or adverb against preposition); L2 did not list such pairs, holding that no harmonisation of the two schemes is staged, and L2O listed them"
    end_review.append({"rule": "parse_disagreement", "row_id": k, "tokens": er[k]["tokens"], "from": er[k]["from"],
                       "what": "Both parsings cited, neither chosen: " + "; ".join(pcode(t) for t in er[k]["tokens"]) + ". Kind: " + kind + ". No claim of the row rests on these tokens' parse."})
    if k != "W2-006":
        layer_rulings.append({"lane": "both", "row_id": k, "claim": "end_review: whether twin pairs of this row that differ in part-of-speech label are parse disagreements", "what": "DISAGREEMENT", "ruling": "for_fable_end_review", "finding_ids": [],
                              "reason": "L2O lists " + ", ".join(er[k]["tokens"]) + "; L2 lists none for this row and says why under unresolved_uncertainty. Re-measured from the extract: the codes are as L2O gives them (see end_review). The layer rule on undeclared harmonisation names tense and voice labels, not part of speech, and the parse-disagreement rule sends every identical form parsed differently to the end review; the pairs are carried there and neither parsing is chosen."})

target_answers = [{"target": "2:1-3:22 seven proclamations: the seven-part formula as the tier-1 seam law", "rows": ids, "follows_disposition": True, "evidence": [
 "C14 re-measured (%s section 2, on the rows and the LETTER_OPENING and HEARING pair sets of rev_device_inventory.json): for each of P04 to P10 the first row opens on a LETTER_OPENING verse and the last row ends on a HEARING verse, 7 of 7. P07 alone has two rows (W2-004, W2-005); six parents are one row each. The corrections change no span, so this holds after them." % S3,
 "VICTOR pairs in chapters 2 and 3: 2:7 2:11 2:17 2:26 3:5 3:12 3:21; HEARING pairs: 2:7 2:11 2:17 2:29 3:6 3:13 3:22 (same script). No row ends on a VICTOR verse that a HEARING verse follows. The four lenses' counts of the parts standing in all seven and in some are REPORTED here and agree with one another.",
 "check_tiling.py on the corrected copy: see verification. The grades (P04 B, P05 to P10 A) are EXTRACTED from the strategy by the lenses and REPORTED here; W2-001, on the B-graded seam, is medium and names its rival, now with the counterevidence of 2:1 disclosed (correction 2).",
 "Limit: the disposition rules the commission and hearing edges. The one row seam inside a proclamation, 2:23/2:24, rests on no formula family; it stands at medium with the plural of 2:23 disclosed, and the one-row alternative goes to the end review (L1F-W2-009).",
]}]

doc = {"attempt_id": "rev_review_pb_w2_a1", "execution_id": "rev_review_pb_w2_a1#e1", "book": "Rev", "lane": "PB", "part": "W2",
       "rows_file": {"path": "Rev/writer_landed/W2/W2_rows.jsonl", "sha256": sha(base)},
       "lens_inputs": [{"lane": ln, "path": "Rev/review/landed/lens_%s_W2.json" % ln, "sha256": LENS_SHA[ln]} for ln in ("L1", "L1F", "L2", "L2O")],
       "verdict": "ACCEPT_WITH_CORRECTIONS", "rulings": rulings, "corrections_in_order": corrections,
       "expected_rows_sha256_after": EXPECT, "fixup_orders": [], "dismissed": dismissed, "for_fable_end_review": endrev,
       "layer_rulings": layer_rulings, "end_review": end_review, "target_answers": target_answers}

if mode == "draft":
    wr(WORK + r"\ruling_draft.json", json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
    print("draft written; corrections", len(corrections), "rulings", len(rulings), "end", len(endrev), "dismissed", len(dismissed), "layer_rulings", len(layer_rulings), "end_review", len(end_review))
    print("expected", EXPECT, "| CONFLICTS", nconf, "records", nrec)
    raise SystemExit(0)

# ---- final: tool outputs
def jload(name):
    t = open(WORK + "\\" + name, encoding="utf-8").read()
    i = t.find("{")
    return json.loads(t[i:])


suite = jload("t_suite.txt")  # the suite's stdout summary (its report file beside the copy has another shape)
tiling, cit, marks, part, appl = jload("t_tiling.txt"), jload("t_citation.txt"), jload("t_marks.txt"), jload("t_part.txt"), jload("t_apply.txt")
assert appl["result_sha256"] == EXPECT and appl["equals_expected"] is True


def brief(o, keys):
    return {k: o.get(k) for k in keys if k in o}


ver = [
 {"claim": "Every pinned input is at its brief digest (31 of 31) and the private rows copy is at the pinned digest with 0 CR bytes.", "how": "work/s01_pins.py over the 31 paths of PINNED INPUTS", "result": "confirmed"},
 {"claim": "Neither Greek lens holds a CONFLICTS record: L2 %d of %d layer_recheck records, L2O %d of %d." % (nconf["L2"], nrec["L2"], nconf["L2O"], nrec["L2O"]), "how": "work/s02_dump.py and this script, counting verdict == CONFLICTS in rows_checked[].layer_recheck[] of both deliverables", "result": "confirmed"},
 {"claim": "The quoted readings at 2:4 and 3:11 are byte-exact in Rev_rp.txt.", "how": S3 + " section 1", "result": "confirmed"},
 {"claim": "COMING_SOON has pairs at 2:5, 2:16 and 3:11; the 2:5 hit is RP's alone (inventory witness_disagreements; the rp_quote's last word is absent from SBLGNT 2:5 and present in SBLGNT 2:16); of 60 inventory pairs inside the eight spans only COMING_SOON 2:16 is missing from a signals list.", "how": S3 + " section 2 on rev_device_inventory.json, Rev_rp.txt, Rev_sbl.txt and the rows", "result": "confirmed"},
 {"claim": "No family pair stands at 2:10, 2:23, 2:24 or 1:20; 4:1 holds KAI_IDOU, VISION and VISION_META_TAUTA; the meta_tauta_eidon entry carries no person label.", "how": S3 + " section 2", "result": "confirmed"},
 {"claim": "RP 1:17 has two narrative verbs before the participle that opens the speech (offsets 21, 60, 97).", "how": S3 + " section 3, the strings taken from L2O-W2-001's evidence and the row", "result": "confirmed"},
 {"claim": "The star and lampstand stems stand in 1:20 and 2:1 and not in 1:17-1:19, in both witnesses.", "how": S3 + " section 4, accent-stripped search with stems cut from the runs of L2O-W2-002", "result": "confirmed"},
 {"claim": "The second person plural begins at rp:Rev.2.23:22 and rp:Rev.2.23:27; all second-person RP tokens of 2:18-2:22 are singular; the SBLGNT twins agree in case and number.", "how": S3 + " section 6 on W2_word_study.v1.jsonl (tier REPORTED: A:REV.csv, C:TEGMC, F:morphgnt_sblgnt_README)", "result": "confirmed"},
 {"claim": "book_strategy_Rev.md holds no 'ceiling'; line 229 gives the range as guidance only and lets P07 and P10 take three rows; line 289 holds 'Length and balance are never reasons.'", "how": S3 + " section 7", "result": "confirmed"},
 {"claim": "Rev.2.24 is not an RP paragraph start or mid-verse site in pmarks_Rev.json; Rev.2.1 and Rev.3.1 are mid-verse sites without a verse start.", "how": S3 + " section 8 (a walk of the file for the verse keys)", "result": "confirmed"},
 {"claim": "W2-005's departure line stands verbatim in rev_web_departures.v1.json, whose only entry in chapters 2 and 3 is Rev.2.27.", "how": S3 + " section 9", "result": "confirmed"},
 {"claim": "The 17 corrections each match exactly once in order and give rows at " + EXPECT + ".", "how": "apply_part_ruling.py --part W2 --ruling work/ruling_draft.json --digest-only: " + json.dumps(brief(appl, ["verdict", "writes", "result_sha256", "equals_expected"])), "result": "confirmed"},
 {"claim": "The corrected rows pass the validator suite's hard checks.", "how": "run_validator_suite.py work/W2_rows_corrected.jsonl: " + json.dumps({k: suite.get(k) for k in ("hard_status", "triage_flags", "dead_members", "per_check") if k in suite}, ensure_ascii=False)[:900], "result": "confirmed" if suite.get("hard_status") == "GREEN" else "refuted"},
 {"claim": "The corrected rows tile 2:1-3:22 exactly.", "how": "check_tiling.py work/W2_rows_corrected.jsonl --range Rev.2.1-Rev.3.22: " + json.dumps(brief(tiling, ["status", "verses_expected", "verses_covered", "decisions", "problems"]), ensure_ascii=False)[:300], "result": "confirmed" if tiling.get("status") == "GREEN" else "refuted"},
 {"claim": "The corrected rows pass the citation sweep.", "how": "citation_sweep.py work/W2_rows_corrected.jsonl: status " + str(cit.get("status")), "result": "confirmed" if cit.get("status") == "GREEN" else "refuted"},
 {"claim": "The corrected rows pass the mark checker.", "how": "check_marks.py work/W2_rows_corrected.jsonl: " + json.dumps(brief(marks, ["status", "rows_checked", "flag_count", "warn_count"])), "result": "confirmed" if marks.get("status") == "GREEN" else "refuted"},
 {"claim": "The corrected rows pass the writer-part validator, the check the applier runs at landing.", "how": "_validate_writer_part_rev.py work/W2_rows_corrected.jsonl --part W2: verdict %s, problems %d, warnings %d" % (part.get("verdict"), len(part.get("problems") or []), len(part.get("warnings") or [])), "result": "confirmed" if part.get("verdict") == "GREEN" else "refuted"},
]
doc["verification"] = ver
doc["unresolved_uncertainty"] = [
 {"what": "The P07 seam at 2:23/2:24 rests on INFERRED signals only (a particle, a verb of speaking and a named group at 2:24), with no formula family and no RP paragraph start; L2O also notes that the Greek does not settle whom the plural of 2:23 names.", "why_it_matters": "The seam stands at medium and the one-row alternative is sent to the end review; a later merge would change two rows."},
 {"what": "The WEB quotations of W2-005 and W2-008 were not re-collated by a script of mine (my lookup of the WEB file by verse key failed on its key form and I did not repair it); they are covered by the suite's web_quotes member on the corrected copy, and no correction touches a WEB quotation.", "why_it_matters": "A WEB-quote claim here rests on the tool, not on a second measurement."},
 {"what": "The three phase-0 ruling keys (T1B writer_brief_rules, T3B and FXB writer_brief_bindings) were not read by me; their enforcement is taken from the writer-part validator's GREEN on the corrected rows.", "why_it_matters": "A binding the validator does not test would not have been caught here; three lenses report the T3B denial-form gap below."},
 {"what": "Three lenses record that W2-001, W2-005 and W2-006 write 'No verse-start pilcrow at ...', a form outside the T3B denial list, and that the listed forms are false or tool-flagged at 2:1 and 3:1, which carry mid-verse pilcrows (confirmed here: both are in rp_paragraph_midverse_without_start). No lens filed a finding and the rows say something true.", "why_it_matters": "The gap is in the binding's list, not in the rows; it should go to the binding's next version."},
 {"what": "Two lenses measured that the recorded mid-verse offsets fall one character inside the TADE_LEGEI word of Rev_rp.txt at the five verses that also carry a verse-start pilcrow. I did not re-measure it; the rows say 'recorded offset', which is true of pmarks_Rev.json.", "why_it_matters": "A consumer who slices Rev_rp.txt by the offset is one character late at five verses."},
 {"what": "L1 notes that strategy section 2 gives OIDA the role of a row onset 'only in the longer' proclamations (line 39, confirmed) and that neither P07's nor P10's rows weigh an OIDA-onset rival (2:18/2:19, 3:14/3:15). No lens filed it as a finding and I made none.", "why_it_matters": "Such a rival would leave a one-verse commission row; whether the rows owe the sentence is a strategy-wording question."},
 {"what": "All eight rows carry 'dump3.py counted 0 wj markers in Rev_web_clean.txt (MEASURED)'; the script is not pinned to this lane. L1 and L2O each report a count of 0 by their own scripts (REPORTED here).", "why_it_matters": "The tier rests on a script this lane cannot see; it bears on no seam."},
 {"what": "The corrections install lens-written sentences tiered INFERRED (corrections 2, 5, 9, 13, 14). Their byte facts were re-measured; their wording is a judgment the deterministic tools pass in form only.", "why_it_matters": "The end review may reword them; no fact in them is unmeasured."},
 {"what": "chunk_index_in_book runs 1 to 8 on rows that open at 2:1 (L1's note); whether the field is part-local cannot be checked from this part alone.", "why_it_matters": "A book-level index would need renumbering at merge."},
]
doc["e19_selfreport"] = "I ran no listing and no glob, and no existence check or recursive search: every Read, script open and tool argument named one exact file path given in the brief or a file of my own under OUT\\work; no directory was passed as a path and no shell wildcard was used. The harness persisted one oversized stdout of my own s01_pins.py to a tool-results file; I did not open it."
doc["limit"] = "one BOSS ruling on one part; candidate-only, non-authorizing research"

# ---- Greek collation of the finished deliverable
GR = "\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E0F\u2019\u02BC"
RUN = re.compile("[%s]+(?:[ ,\u00B7;.]+[%s]+)*" % (GR, GR))
CITE = re.compile(r"\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
PRE = re.compile(r"^(rp|sbl):Rev\.(\d+)\.(\d+) ")
WIT = {}
for w, name in (("rp", "Rev_rp.txt"), ("sbl", "Rev_sbl.txt")):
    WIT[w] = {}
    for line in open(SP + "\\Rev\\" + name, encoding="utf-8").read().split("\n"):
        if "\t" in line:
            k, v = line.split("\t", 1)
            WIT[w][k] = v
stat = {"runs": 0, "cited": 0, "any": 0, "missing": 0}
missing = []


def coll(s):
    for m in RUN.finditer(s):
        g = m.group(0).strip(" ,.;\u00B7")
        if not re.search("[\u0370-\u03FF\u1F00-\u1FFF]", g):
            continue
        stat["runs"] += 1
        c = CITE.search(s, m.end())
        p = PRE.match(s)
        key = None
        if p:
            key = (p.group(1), "Rev.%s.%s" % (p.group(2), p.group(3)))
        elif c:
            key = (c.group(1), "Rev.%s.%s" % (c.group(2), c.group(3)))
        if key and g in WIT[key[0]].get(key[1], ""):
            stat["cited"] += 1
        elif any(g in t for w in WIT for t in WIT[w].values()):
            stat["any"] += 1
        else:
            stat["missing"] += 1
            missing.append(g)


def walk(o):
    if isinstance(o, str):
        coll(o)
    elif isinstance(o, list):
        for x in o:
            walk(x)
    elif isinstance(o, dict):
        for x in o.values():
            walk(x)


walk(doc)
assert stat["missing"] == 0, missing
doc_order = ["attempt_id", "execution_id", "book", "lane", "part", "rows_file", "lens_inputs", "verdict", "rulings", "corrections_in_order", "expected_rows_sha256_after", "fixup_orders", "dismissed", "for_fable_end_review", "layer_rulings", "end_review", "target_answers", "verification", "unresolved_uncertainty", "greek_collation", "e19_selfreport", "limit"]
doc["greek_collation"] = {"strings_checked": stat["runs"], "all_found": True, "found_in_cited_verse": stat["cited"], "found_in_another_verse_of_a_witness": stat["any"],
                          "method": "work/s04_build.py: every Greek-script run in every string of this deliverable is tested as an exact substring of the verse named by the entry's leading rp:/sbl: token or by the next (rp:Rev.C.V)/(sbl:Rev.C.V) citation after it, in Rev_rp.txt or Rev_sbl.txt; a run not found there is tested against every verse line of both files. No Greek was typed: every Greek string in this file stands inside a correction's old or new value, copied by script from a lens deliverable's exact_correction or from the row."}
final = {k: doc[k] for k in doc_order}
text = json.dumps(final, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in text
wr(OUT + r"\ruling_PB_W2.json", text)
wr(WORK + r"\items.jsonl", "".join(json.dumps(dict(r, reviewer_id="PB", execution_id="rev_review_pb_w2_a1#e1", rows_sha256=ROWS_SHA, accepted=False), ensure_ascii=False) + "\n" for r in rulings))
wr(WORK + r"\cursor.json", json.dumps({"next": "DONE", "saved": len(rulings)}) + "\n")
print("deliverable sha256", sha(text.encode("utf-8")), "bytes", len(text.encode("utf-8")))
print("collation", stat, "| verification", [(i + 1, v["result"]) for i, v in enumerate(ver) if v["result"] != "confirmed"] or "all confirmed", len(ver))
