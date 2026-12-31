# Build the PB W1 ruling. "draft": corrected copy + draft ruling. "final": deliverable + items + cursor.
import json, hashlib, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W1"
MODE = sys.argv[1]
ROWS_SHA = "5ca16193a90a074873b56a58138c2aa6fc0f05de8740024ac8716e9fc8bd54d0"
LENS_SHA = {"L1": "0601a34188427aecc4699fb46543b8e88d38b9b9401a846e347022d2a081e827",
            "L1F": "8d04aa171a7a92108a4e9df8215dc4b3e9a3e51574bc11e8ce2f00fac3abe502",
            "L2": "b87597a42958e70a976ade5dd2de1f4e4e664345be668af0a2fe9b90ea7d8cfa",
            "L2O": "519490423e621c3b286df6a70bdde5031faa396337c5eb8c95248a400d63fb6f"}
def sha(b): return hashlib.sha256(b).hexdigest()
raw = open(OUT + r"\work\W1_rows.jsonl", "rb").read()
assert sha(raw) == ROWS_SHA and b"\r" not in raw
lines = raw.decode("utf-8").split("\n")
rows = {}
for i, l in enumerate(lines):
    if l.strip():
        r = json.loads(l); rows[r["decision_id"]] = (i, r)
lens = {}
for lane in LENS_SHA:
    b = open(SP + r"\Rev\review\landed\lens_%s_W1.json" % lane, "rb").read()
    assert sha(b) == LENS_SHA[lane]
    lens[lane] = json.loads(b.decode("utf-8"))
FIND = {f["id"]: (lane, f) for lane, d in lens.items() for f in d["findings"]}
def ec(fid): return FIND[fid][1]["exact_correction"]
def lrc(lane, row_id, fid):
    for rc in lens[lane]["rows_checked"]:
        if rc["row_id"] == row_id:
            for x in rc.get("layer_recheck", []):
                if x.get("finding_id") == fid: return x["claim"]["field"] + ": " + x["claim"]["text"]
    raise KeyError((lane, row_id, fid))

# ---- corrections: (source finding whose exact text is installed, from_findings, reason)
CORR = [
 ("L1F-W1-001", ["L1-W1-001", "L1F-W1-001", "L2-W1-002", "L2O-W1-002"],
  "The row quotes no RP word of 1:5 as seam evidence; its one RP quotation at 1:5 stands in device_notes as the disclosed reading and is not a substring of SBLGNT 1:5, with or without signs (s04_measure.py). The three RP quotations at 1:4 used as seam evidence are byte substrings of SBLGNT 1:4 with no sign inside. The sentence is true of 1:4 alone."),
 ("L2-W1-001", ["L2-W1-001", "L2O-W1-001"],
  "The verb of the speech formula of 1:8 is third person in both parsings (rp:Rev.1.8:7 V-PAI-3S; sbl:Rev.1.8:7 V- 3PAI-S--; REPORTED); the first person stands in the saying (rp:Rev.1.8:0 P-1NS, rp:Rev.1.8:1 V-PAI-1S; REPORTED). The label is corrected; the rejection of the rival is unchanged."),
 ("L1F-W1-002", ["L1-W1-002", "L1F-W1-002", "L2-W1-003", "L2O-W1-004"],
  "rev_device_inventory.json holds ALPHA_OMEGA at 1:8 and no speech formula there: the formula keys naming Rev.1.8 are six, none a speech formula, the *_PAIRS families naming 1:8 are ALPHA_OMEGA and DIVINE_TITLE_HO_ON, and the file does not contain the first two words of the formula (s04_measure.py). Under §8 rule 3 the person label and the speech-formula reading are INFERRED, as the row's own boundary_rationale tags them."),
 ("L1F-W1-003", ["L1-W1-003", "L1F-W1-003", "L2O-W1-005"],
  "pmarks_Rev.json bears the pilcrow at 1:8 only (rp_paragraph_starts in chapter 1: 1:4, 1:8, 1:9). The change of person and the speech formula are readings (§8 rule 3) and take INFERRED; the mark clause keeps EXTRACTED."),
 ("L1F-W1-004", ["L1F-W1-004", "L2O-W1-006"],
  "Same measurement as correction 3: the inventory bears ALPHA_OMEGA at 1:8 and no speech formula. The person label and the speech-formula reading take INFERRED (§8 rule 3); the device hit keeps EXTRACTED. The smaller of the two proposed edits is installed."),
 ("L2O-W1-007", ["L2O-W1-007"],
  "The inventory records the ALPHA_OMEGA hit at 1:8 and no grammatical person; the person label takes INFERRED (§8 rule 3). rp:Rev.1.8:0 P-1NS and rp:Rev.1.8:1 V-PAI-1S (REPORTED) agree with the label."),
 ("L1-W1-004", ["L1-W1-004", "L1F-W1-006", "L2O-W1-009"],
  "pmarks_Rev.json bears the pilcrow at 1:9 only; the person label and 'begins narrative' are readings and take INFERRED (§8 rule 3). §8 rule 9 orders a row to say what it concludes from the mark on the verse after its last; the conclusion installed is the one rows W1-001 to W1-003 state for their marks and that §2 ruling 5 allows (a pilcrow informs and never decides)."),
 ("L1F-W1-005", ["L1-W1-005", "L1F-W1-005", "L2O-W1-008"],
  "pmarks_Rev.json bears the pilcrow at 1:8 only; the change of grammatical person and the speech formula are readings and take INFERRED (§8 rule 3)."),
 ("L1-W1-007", ["L1-W1-007", "L2O-W1-012"],
  "pmarks_Rev.json rp_paragraph_starts holds Rev.1.9, the row's first verse; the row states the mark three times and concludes nothing from it, against §8 rule 9 ('say what you conclude from each separately'). The conclusion installed is the one rows W1-001 and W1-002 state for the mark at 1:4."),
 ("L1F-W1-007", ["L1-W1-006", "L1F-W1-007"],
  "That 1:12 returns to first-person narrative is a person reading (§8 rule 3) and takes INFERRED; EXTRACTED stays on what §8 rule 6 says. rp:Rev.1.12:2 V-AAI-1S and sbl:Rev.1.12:1 V- 1AAI-S-- (REPORTED) agree with the label."),
 ("L1F-W1-008", ["L1F-W1-008", "L2O-W1-010"],
  "That the voice stays the object of the verb is a reading of case and syntax and takes INFERRED (§8 rule 3); pmarks_Rev.json bears only that 1:12 is no RP paragraph start. Only the tier is corrected: the row may weigh the absence of a pilcrow at 1:12, which is not a chapter's first verse (see the dismissal of L2-W1-004)."),
 ("L1-W1-008", ["L1-W1-008", "L2O-W1-013"],
  "The person label stands under the strategy citation's EXTRACTED; it takes INFERRED (§8 rule 3). The smaller edit is installed; whether 'opens with' should be reworded, the verb being RP's third word and SBLGNT's second, is wording and changes no fact."),
 ("L2-W1-005", ["L1F-W1-009", "L2-W1-005", "L2O-W1-014"],
  "RP 1:13-1:16 holds one finite verb, rp:Rev.1.16:25 V-PAI-3S (twin sbl:Rev.1.16:25 V- 3PAI-S--; REPORTED); the other verb-coded tokens of 1:13-1:16 are five participles in each witness and 1:14 has none (s04_measure.py). 'In participles and verbless clauses' was not exact; the second half of the sentence holds (next first-person finite verbs rp:Rev.1.17:2 and rp:Rev.1.17:4, V-2AAI-1S)."),
 ("L1F-W1-011", ["L1-W1-009", "L1F-W1-011", "L2-W1-007", "L2O-W1-020"],
  "pmarks_Rev.json: Rev.2.1 is in rp_paragraph_midverse (41) and rp_paragraph_midverse_without_start and not in rp_paragraph_starts; the first 41 characters of RP 2:1 are the commission words with their comma and space, and character 41 opens TADE_LEGEI (s04_measure.py). The row disclosed the mark and concluded nothing from it, against §8 rule 9. The sentence is installed once, in boundary_rationale."),
]
new_rows = {k: json.loads(json.dumps(v[1], ensure_ascii=False)) for k, v in rows.items()}
corrections = []
for n, (src, froms, reason) in enumerate(CORR, 1):
    lane, f = FIND[src]; e = f["exact_correction"]; rid = f["row_id"]; fld = e["field"]
    cur = new_rows[rid][fld]
    if isinstance(cur, str):
        assert isinstance(e["old"], str) and cur.count(e["old"]) == 1, (n, src, cur.count(e["old"]))
        new_rows[rid][fld] = cur.replace(e["old"], e["new"])
    else:
        assert cur == e["old"], (n, src)
        new_rows[rid][fld] = e["new"]
    corrections.append({"n": n, "row_id": rid, "field": fld, "old": e["old"], "new": e["new"], "from_findings": froms, "reason": reason})
out_lines = list(lines)
changed = []
for rid, (i, r) in rows.items():
    if new_rows[rid] != r:
        out_lines[i] = json.dumps(new_rows[rid], ensure_ascii=False); changed.append(rid)
corr_bytes = "\n".join(out_lines).encode("utf-8")
assert b"\r" not in corr_bytes
open(OUT + r"\work\W1_rows_corrected.jsonl", "wb").write(corr_bytes)
EXPECT = sha(corr_bytes)
cn = {}
for c in corrections:
    for fid in c["from_findings"]: cn[fid] = c["n"]

DISMISS = {
 "L2-W1-004": "Ruled as the finding asks. §8 rule 9 bars a conclusion from an absent pilcrow only 'at a chapter's first verse'; 1:7, 1:12 and 1:17 are not chapter-first verses. §2 ruling 5 (strategy line 89) says an RP pilcrow informs and never decides, and the strategy's own §5 table lists 'no pilcrow' in its against cells (lines 160-191, s04_measure.py). The rows' denials are true on pmarks_Rev.json (rp_paragraph_starts of chapter 1: 1:4, 1:8, 1:9) and each stands disclosed. Weighing an absent mark as one reason for a medium grade, or listing it against the row's own close, decides no seam. No correction; the tier point in the same sentence is corrected under L1F-W1-008.",
 "L2O-W1-003": "The denial 'no RP pilcrow at 1:7' is true on pmarks_Rev.json and 1:7 is not a chapter's first verse, so §8 rule 9 does not bar weighing it; §2 ruling 5 lets a pilcrow inform. The confidence sentence decides no seam on the absence. Same ground as the dismissal of L2-W1-004.",
 "L2O-W1-016": "No RP pilcrow stands at 1:12 or 1:17 (pmarks_Rev.json); neither is a chapter's first verse, so §8 rule 9 does not bar the row from giving the absence as one reason for a medium grade; §2 ruling 5 lets a pilcrow inform. Same ground as the dismissal of L2-W1-004.",
}
ENDREV = {
 "L1-W1-010": ("unit_type of W1-007 (interpretation, typed from 1:20 alone of four verses; rivals vision_report and oracle).", "A typing judgment that no byte fact fixes (§6 lines 214-222 give all three definitions); the row marks the type contested at medium. Not corrected and not ordered: the end review weighs it with W1-005's own audition against vision_report question."),
 "L1F-W1-010": ("unit_type of W1-007: §6 names 1:20 alone as the interpretation example; 1:17 opens in narrated action, 1:17-1:18 hold a first-person self-declaration, 1:19 a command (parses REPORTED in the finding).", "Same question as L1-W1-010: a choice among §6 types that the bytes do not decide. The row carries no end-review question of its own, so this entry carries it."),
 "L2-W1-006": ("W1-007 strongest_rejected_alternative reads the first noun of 1:20 as the object of the command of 1:19 (INFERRED); both editions parse it nominative (rp:Rev.1.20:0 T-NSN, rp:Rev.1.20:1 N-NSN; sbl:Rev.1.20:0 RA ----NSN-, sbl:Rev.1.20:1 N- ----NSN-; REPORTED), the form serves both cases, and the coordinated noun rp:Rev.1.20:14 is N-APF in both. RP ends 1:19 on a raised stop and SBLGNT on a full stop.", "A divided reading of case and syntax: this ruling adjudicates none. The row's tier (INFERRED) is the right tier for its own reading; whether the sentence should disclose the two REPORTED parses, or drop the object claim (the rejection stands without it: no new speaker and no narrative verb head 1:20), is for the end review."),
 "L2O-W1-019": ("Same claim as L2-W1-006, with the proposal to replace the object reading by the running speech.", "Same divided reading; not adjudicated here. Both proposed wordings travel to the end review."),
 "L2O-W1-011": ("W1-005 does not name RP's adverb at 1:12 (rp:Rev.1.12:1 ADV, REPORTED; no SBLGNT twin, MEASURED) among the evidence against its close 1:11/1:12.", "§8 rule 10 is met, as the finding itself says: the words W1-005 quotes from 1:12 are byte substrings of SBLGNT 1:12 without a sign. That the adverb looks back and binds the seam is one lens's reading (INFERRED) that the other Greek lens did not make; adding it is a new argument, not the correction of a fact."),
 "L2O-W1-015": ("W1-006 says 1:12 'opens with first-person narrative verbs' while RP's first two words are the conjunction and the adverb (rp:Rev.1.12:0 CONJ, rp:Rev.1.12:1 ADV; the verb is rp:Rev.1.12:2); the difference is disclosed in device_notes only.", "§8 rule 10 is met by device_notes. Whether 'opens with' should be reworded and whether the adverb's force belongs in the onset argument is wording plus a reading (INFERRED) on which the two Greek lenses differ; no fact of the row is false on the bytes."),
 "L2O-W1-017": ("W1-006: 'No morphology layer is staged, so these grammatical labels are readings of the bytes (INFERRED).' The original-language layer is now installed and this part's extract parses every word of 1:12-1:17 (945 word rows).", "The sentence repeats the binding strategy's own §8 rule 3 ('no morphology layer is staged'), which was true of what the writer was given; the other Greek lens holds it no finding. A change belongs to the strategy's next version and one sweep over all parts (§10, section 5 item 5), not to one row here."),
 "L2O-W1-018": ("W1-006 strongest_rejected_alternative: a reading ('closes before a new narrative verb and a new speaker's words begin at 1:17') stands under the lone EXTRACTED of a strategy citation.", "The clause carries no grammatical label (mood, tense, person, case), so §8 rule 3's named class does not fix the correction; it belongs to the class L1F reports unfiled (readings without a grammatical label under a lone EXTRACTED: W1-001 strongest_rejected_alternative, W1-003 device_notes, W1-005 and W1-006 strongest_rejected_alternative). The class goes to the end review as one question (C9's annotation form is UNAVAILABLE to the strategy)."),
}
rulings, dismissed, ffer, items = [], [], [], []
for fid in [f["id"] for lane in ("L1", "L1F", "L2", "L2O") for f in lens[lane]["findings"]]:
    lane = FIND[fid][0]
    if fid in cn:
        c = corrections[cn[fid] - 1]
        extra = ""
        if fid == "L2-W1-007": extra = " The finding named device_notes; the same fact is installed once, in boundary_rationale."
        if fid == "L2O-W1-002": extra = " The added sentence on 1:6 is not installed: the row already names the paired signs at 1:6 and writes that site's content UNAVAILABLE, and 1:6 is no difference verse, so §8 rule 10 asks no more."
        if fid == "L2O-W1-010": extra = " Upheld as to the tier only; the part that would bar weighing the absent pilcrow is dismissed on the ground given for L2-W1-004."
        if fid in ("L2O-W1-013",): extra = " The rewording of 'opens with' is not installed (wording)."
        if fid in ("L1F-W1-009", "L2O-W1-014"): extra = " The wording installed is L2's, which adds no Greek."
        if fid in ("L1-W1-009", "L2O-W1-020"): extra = " The wording installed is L1F's."
        if fid in ("L2O-W1-001",): extra = " The wording installed is L2's."
        if fid in ("L2O-W1-006",): extra = " The wording installed is L1F's."
        if fid in ("L1F-W1-006",): extra = " The wording installed is L1's, which also states the conclusion from the mark."
        r = {"finding_id": fid, "lane": lane, "disposition": "correction", "ref": c["n"], "reason": c["reason"] + extra}
    elif fid in DISMISS:
        r = {"finding_id": fid, "lane": lane, "disposition": "dismissed", "ref": None, "reason": DISMISS[fid]}
        dismissed.append({"finding_id": fid, "lane": lane, "reason": DISMISS[fid]})
    else:
        what, why = ENDREV[fid]
        r = {"finding_id": fid, "lane": lane, "disposition": "for_fable_end_review", "ref": None, "reason": why}
        ffer.append({"finding_id": fid, "lane": lane, "what": what, "why": why})
    rulings.append(r); items.append(r)
assert len(rulings) == 48 and len({r["finding_id"] for r in rulings}) == 48

def claim_ascii(rid, fld, text):
    v = rows[rid][1][fld]
    v = v if isinstance(v, str) else "\n".join(v)
    assert text in v, (rid, fld, text)
    return fld + ": " + text
P8 = "rp:Rev.1.8:0 P-1NS, rp:Rev.1.8:1 V-PAI-1S, rp:Rev.1.8:7 V-PAI-3S; sbl:Rev.1.8:1 V- 1PAI-S--, sbl:Rev.1.8:7 V- 3PAI-S-- (REPORTED; s04_measure.py)"
layer_rulings = [
 {"lane": "both", "row_id": "W1-002", "claim": lrc("L2", "W1-002", "L2-W1-001"), "what": "CONFLICTS", "ruling": "upheld", "finding_ids": ["L2-W1-001", "L2O-W1-001"],
  "reason": "Re-measured: " + P8 + ". The formula's verb is third person in both editions. The lenses differ on kind (wording against DEFECT row) and on the new wording; ruled a label error, corrected with L2's wording (correction 2)."},
 {"lane": "both", "row_id": "W1-006", "claim": lrc("L2", "W1-006", "L2-W1-005"), "what": "CONFLICTS", "ruling": "upheld", "finding_ids": ["L2-W1-005", "L2O-W1-014", "L1F-W1-009"],
  "reason": "Re-measured: rp:Rev.1.16:25 V-PAI-3S and sbl:Rev.1.16:25 V- 3PAI-S-- (REPORTED); verb-coded tokens of 1:13-1:16 are rp:Rev.1.13:9, rp:Rev.1.13:12, rp:Rev.1.15:9, rp:Rev.1.16:1, rp:Rev.1.16:17 (participles) and rp:Rev.1.16:25, with six twins of the same kinds in SBLGNT. Correction 13."},
 {"lane": "both", "row_id": "W1-007", "claim": lrc("L2", "W1-007", "L2-W1-006"), "what": "CONFLICTS", "ruling": "for_fable_end_review", "finding_ids": ["L2-W1-006", "L2O-W1-019"],
  "reason": "Re-measured: rp:Rev.1.20:0 T-NSN, rp:Rev.1.20:1 N-NSN, sbl:Rev.1.20:0 RA ----NSN-, sbl:Rev.1.20:1 N- ----NSN-; rp:Rev.1.20:12 T-APF, rp:Rev.1.20:14 N-APF, sbl twins APF (REPORTED). The conflict between the row's INFERRED object reading and both REPORTED parses is real; choosing between them adjudicates a divided reading, so it goes to the end review with both lenses' wordings."},
 {"lane": "L2O", "row_id": "W1-002", "claim": claim_ascii("W1-002", "boundary_rationale", "Confidence is medium because the close has no RP mark and two rivals stay open (INFERRED)."), "what": "DISAGREEMENT", "ruling": "dismissed", "finding_ids": ["L2O-W1-003", "L2-W1-004"],
  "reason": "L2O gives a correction, L2 asks for a ruling. No layer row bears on a mark; pmarks_Rev.json rp_paragraph_starts of chapter 1 is 1:4, 1:8, 1:9. §8 rule 9 bars the conclusion only at a chapter's first verse; dismissed."},
 {"lane": "L2O", "row_id": "W1-003", "claim": lrc("L2O", "W1-003", "L2O-W1-005"), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2O-W1-005"],
  "reason": "L2 gave no finding on this field. " + P8 + ": the label holds on the layer, and pmarks_Rev.json bears the pilcrow only, so the lone EXTRACTED is other than the evidence of the reading. Correction 4."},
 {"lane": "L2O", "row_id": "W1-004", "claim": lrc("L2O", "W1-004", "L2O-W1-006"), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2O-W1-006", "L1F-W1-004"],
  "reason": "L2 wrote 'No tier above its evidence' for this row; L2O found the refs entry. " + P8 + "; the inventory's six formula keys at Rev.1.8 hold no speech formula (s04_measure.py). Correction 5."},
 {"lane": "L2O", "row_id": "W1-004", "claim": lrc("L2O", "W1-004", "L2O-W1-007"), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2O-W1-007"],
  "reason": "L2 gave no finding. The label holds on the layer (" + P8 + ") and the inventory records no person. Correction 6."},
 {"lane": "L2O", "row_id": "W1-004", "claim": lrc("L2O", "W1-004", "L2O-W1-008"), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2O-W1-008"],
  "reason": "L2 gave no finding. The label holds on the layer (" + P8 + "); pmarks_Rev.json bears the pilcrow only. Correction 8."},
 {"lane": "L2O", "row_id": "W1-004", "claim": claim_ascii("W1-004", "boundary_rationale", "RP sets a pilcrow at 1:9 by pmarks_Rev.json (EXTRACTED)."), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2O-W1-009"],
  "reason": "L2 held the mark read in the right direction and gave no finding; L2O found no stated conclusion from the mark at 1:9. No layer row bears on a mark; pmarks_Rev.json holds Rev.1.9 in rp_paragraph_starts; §8 rule 9. Correction 7. The first-person reading in the same sentence: rp:Rev.1.9:0 P-1NS, rp:Rev.1.9:17 V-2ADI-1S, sbl:Rev.1.9:16 V- 1AMI-S-- (REPORTED)."},
 {"lane": "both", "row_id": "W1-005", "claim": claim_ascii("W1-005", "boundary_rationale", "the voice of 1:10 stays the object of the verb at 1:12"), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2O-W1-010", "L1F-W1-008"],
  "reason": "Both lenses' re-checks say HOLDS (rp:Rev.1.12:5 N-ASF, sbl:Rev.1.12:4 N- ----ASF-; REPORTED); L2O alone finds the reading under a lone EXTRACTED. Upheld as to the tier. Correction 11."},
 {"lane": "both", "row_id": "W1-005", "claim": claim_ascii("W1-005", "boundary_rationale", "there is no RP pilcrow at 1:12 according to pmarks_Rev.json (EXTRACTED)"), "what": "DISAGREEMENT", "ruling": "dismissed", "finding_ids": ["L2-W1-004", "L2O-W1-010"],
  "reason": "L2 asks whether an absent mark may be weighed; L2O would move it out of the against sentence. No layer row bears on a mark. The denial is true on pmarks_Rev.json; 1:12 is not a chapter's first verse; §8 rule 9 and §2 ruling 5 allow the weighing. Dismissed."},
 {"lane": "L2O", "row_id": "W1-005", "claim": claim_ascii("W1-005", "boundary_rationale", "1:12 returns to first-person narrative"), "what": "DISAGREEMENT", "ruling": "for_fable_end_review", "finding_ids": ["L2O-W1-011"],
  "reason": "L2 read the adverb (rp:Rev.1.12:1 ADV, REPORTED; twin null, MEASURED) and judged the row's account sufficient; L2O would add it to the evidence against the close. The layer gives the word's class and the lexicon its place sense (G1563, TBESG gloss 'there', REPORTED); that it binds the seam is a reading (INFERRED). Not a fact to correct; to the end review."},
 {"lane": "L2O", "row_id": "W1-005", "claim": claim_ascii("W1-005", "boundary_rationale", "RP pilcrow at 1:9 according to pmarks_Rev.json (EXTRACTED)."), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2O-W1-012", "L1-W1-007"],
  "reason": "L2 gave no finding. No layer row bears on a mark; pmarks_Rev.json holds Rev.1.9; §8 rule 9 asks for the conclusion. Correction 9."},
 {"lane": "L2O", "row_id": "W1-005", "claim": lrc("L2O", "W1-005", "L2O-W1-013"), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2O-W1-013", "L1-W1-008"],
  "reason": "L2 gave no finding. rp:Rev.1.12:2 V-AAI-1S, sbl:Rev.1.12:1 V- 1AAI-S-- (REPORTED): the label holds and is the row's reading, so it takes INFERRED. Correction 12 (tier only)."},
 {"lane": "L2O", "row_id": "W1-006", "claim": claim_ascii("W1-006", "boundary_rationale", "1:12 opens with first-person narrative verbs, "), "what": "DISAGREEMENT", "ruling": "for_fable_end_review", "finding_ids": ["L2O-W1-015"],
  "reason": "L2 says HOLDS and gives no finding; L2O says HOLDS and adds a row concern. rp:Rev.1.12:0 CONJ, rp:Rev.1.12:1 ADV (no twin), rp:Rev.1.12:2 V-AAI-1S, rp:Rev.1.12:12 V-2AAI-1S (REPORTED). The verbs are as the row says; the two words before the first verb are not named in the onset sentence. Wording and a reading; to the end review."},
 {"lane": "L2O", "row_id": "W1-006", "claim": claim_ascii("W1-006", "boundary_rationale", "Confidence is medium because neither edge carries an RP mark and both rest on a narrative verb (INFERRED)."), "what": "DISAGREEMENT", "ruling": "dismissed", "finding_ids": ["L2O-W1-016", "L2-W1-004"],
  "reason": "Same ground as the W1-002 confidence sentence: no layer row bears; pmarks_Rev.json holds neither 1:12 nor 1:17; neither is a chapter's first verse."},
 {"lane": "L2O", "row_id": "W1-006", "claim": claim_ascii("W1-006", "boundary_rationale", "No morphology layer is staged, so these grammatical labels are readings of the bytes (INFERRED)."), "what": "DISAGREEMENT", "ruling": "for_fable_end_review", "finding_ids": ["L2O-W1-017"],
  "reason": "L2 records the sentence as stale and no finding; L2O files a tier concern. The extract header counts 945 word rows for 1:1-1:20, so a layer exists now; the sentence repeats §8 rule 3's own words. A class matter for every part; to the end review."},
 {"lane": "L2O", "row_id": "W1-006", "claim": lrc("L2O", "W1-006", "L2O-W1-018"), "what": "DISAGREEMENT", "ruling": "for_fable_end_review", "finding_ids": ["L2O-W1-018"],
  "reason": "L2 gave no finding. rp:Rev.1.17:4 V-2AAI-1S, sbl:Rev.1.17:4 V- 1AAI-S-- (REPORTED): the verb is as the row says. The clause carries no grammatical label, so it falls in the unfiled class sent to the end review."},
 {"lane": "both", "row_id": "W1-007", "claim": claim_ascii("W1-007", "boundary_rationale", "after the RP pilcrow mid-verse at 2:1 following pmarks_Rev.json (EXTRACTED)."), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2-W1-007", "L2O-W1-020"],
  "reason": "The lenses agree on the defect and differ on the field (device_notes against boundary_rationale) and the conclusion's wording. No layer row bears (2:1 lies outside this part's extract); pmarks_Rev.json and the RP bytes of 2:1 were re-measured (offset 41 opens TADE_LEGEI). Correction 14, in boundary_rationale."},
 {"lane": "both", "row_id": "W1-005", "claim": lrc("L2O", "W1-005", None) if False else claim_ascii("W1-005", "strongest_rejected_alternative", "1:12 makes the voice the object of the seer's turning, "), "what": "DISAGREEMENT", "ruling": "dismissed", "finding_ids": [],
  "reason": "L2O's re-check says UNAVAILABLE on this claim; L2 says HOLDS on the sister claim of boundary_rationale. rp:Rev.1.12:5 N-ASF and sbl:Rev.1.12:4 N- ----ASF- (REPORTED) give the case; which verb governs the noun is syntax the layer does not carry. The row tags the claim INFERRED, the right tier; neither lens raises a finding and none is made."},
 {"lane": "both", "row_id": "W1-002", "claim": claim_ascii("W1-002", "device_notes", "The RP words quoted at 1:4 and 1:5 as seam evidence stand contiguously and without a sign in SBLGNT's verses, per Rev_sbl.txt (EXTRACTED)."), "what": "DISAGREEMENT", "ruling": "upheld", "finding_ids": ["L2-W1-002", "L2O-W1-002"],
  "reason": "The lenses agree on 1:5 and differ on kind (wording against DEFECT byte) and on whether to add a sentence on 1:6. No layer row is needed: the row's RP quotation at 1:5 is no substring of SBLGNT 1:5; its 1:6 doxology quotation matches SBLGNT 1:6 only with the paired signs removed (s04_measure.py), a site the row already names. Correction 1 without the 1:6 sentence."},
]
PD = "The two editions label the one form differently; both are cited and neither is chosen. Parse codes REPORTED (A:REV.csv; B:87-Re-morphgnt.txt), re-read by s04_measure.py."
end_review = [
 {"rule": "parse_disagreement", "row_id": "W1-001", "tokens": ["rp:Rev.1.2:11", "sbl:Rev.1.2:11"], "from": ["L2O"], "what": "K-APN against RR ----APN-: part-of-speech label only; no case, gender or number value differs. " + PD},
 {"rule": "parse_disagreement", "row_id": "W1-003", "tokens": ["rp:Rev.1.7:0", "sbl:Rev.1.7:0"], "from": ["L2", "L2O"], "what": "V-2AMM-2S against X- --------: a verb form against a particle. W1-002 and W1-003 quote the word; no claim rests on its class. " + PD},
 {"rule": "parse_disagreement", "row_id": "W1-003", "tokens": ["rp:Rev.1.7:23", "sbl:Rev.1.7:23"], "from": ["L2O"], "what": "PRT against X- --------: part-of-speech label only. " + PD},
 {"rule": "parse_disagreement", "row_id": "W1-005", "tokens": ["rp:Rev.1.10:10", "sbl:Rev.1.10:9", "rp:Rev.1.10:13", "sbl:Rev.1.10:13"], "from": ["L2O"], "what": "ADV against P- --------, and ADV against C- --------: part-of-speech labels only. " + PD},
 {"rule": "parse_disagreement", "row_id": "W1-006", "tokens": ["rp:Rev.1.14:8", "sbl:Rev.1.14:8", "rp:Rev.1.14:11", "sbl:Rev.1.14:11", "rp:Rev.1.14:17", "sbl:Rev.1.14:17", "rp:Rev.1.15:6", "sbl:Rev.1.15:6", "rp:Rev.1.15:14", "sbl:Rev.1.15:14", "rp:Rev.1.16:22", "sbl:Rev.1.16:22"], "from": ["L2O"], "what": "Six pairs, each ADV against C- --------: part-of-speech label only. " + PD},
 {"rule": "parse_disagreement", "row_id": "W1-007", "tokens": ["rp:Rev.1.17:1", "sbl:Rev.1.17:1"], "from": ["L2O"], "what": "ADV against C- --------: part-of-speech label only; the row calls the clause temporal under either label. L2 names the same pair in its unresolved uncertainty and did not list it. " + PD},
 {"rule": "parse_disagreement", "row_id": "W1-007", "tokens": ["rp:Rev.1.18:7", "sbl:Rev.1.18:7"], "from": ["L2", "L2O"], "what": "V-2AMM-2S against X- --------: a verb form against a particle; no claim of the row rests on the choice. " + PD},
 {"rule": "parse_disagreement", "row_id": "W1-007", "tokens": ["rp:Rev.1.17:9", "sbl:Rev.1.17:9", "rp:Rev.1.17:19", "sbl:Rev.1.17:19"], "from": ["L2O"], "what": "ADV against C- --------, and PRT-N against D- --------: part-of-speech labels only. " + PD},
]
target_answers = [
 {"target": "1:1-8 title, beatitude and epistolary opening; 1:9-20 inaugural vision", "rows": ["W1-001", "W1-002", "W1-003", "W1-004", "W1-005", "W1-006", "W1-007"], "follows_disposition": True,
  "evidence": "Spans end at 1:3, 1:6, 1:7, 1:8, 1:11, 1:16, 1:20: W1-001 is P01, W1-002 to W1-004 tile P02, W1-005 to W1-007 tile P03, and no row straddles 1:3/1:4 or 1:8/1:9 (check_tiling.py and the part validator on the corrected copy, see verification). W1-001/W1-002 and W1-004/W1-005 cite grade B for the parent seam they meet. W1-003 (1:7) and W1-004 (1:8) are medium_low; W1-003 writes its speaker contested (John or God) and W1-004 names God on the quoted speech formula. 1:3 closes W1-001 and is no row of its own. The corrections change tiers, two labels and three mark conclusions and move none of this."},
 {"target": "hymns as unit closers at every candidate seam; the four 'in the Spirit' markers", "rows": ["W1-002", "W1-005", "W1-007"], "follows_disposition": True,
  "evidence": "No row of the part is typed hymn (unit_type values: title, epistolary_frame, oracle, oracle, audition, vision_report, interpretation), so no hymn opens a parent. The doxology and amen of 1:6 close W1-002 inside P02; the amen and duration phrase of 1:18 are held interior to a speech that goes on (§8 rule 6). The marker of 1:10 is interior to W1-005, whose first verse is 1:9; the row calls it corroboration of P03 that opens nothing by itself. The four lenses agree (REPORTED) and the row text bears it (read whole)."},
 {"target": "Majority-text vs NA28 readings disclosed at every affected row", "rows": ["W1-002", "W1-005", "W1-006", "W1-007"], "follows_disposition": True,
  "evidence": "pmarks_Rev.json rp_sbl_differences holds ten verses of the part: 1:4, 1:5, 1:9, 1:10, 1:12, 1:13, 1:15, 1:16, 1:18, 1:20 (s04_measure.py). The seven RP quotations that are no substring of SBLGNT's verse at a difference verse (1:4, 1:5, 1:10, 1:12, 1:13, 1:18, 1:20) each stand in device_notes beside an sbl: slice of the same verse. At 1:5, the reading the target names, W1-002 quotes RP, discloses SBLGNT's signed wording and gives the WEB as following RP's verb (REPORTED from §3). No row names the Nestle-Aland text. The one false sentence about 1:5 is corrected (correction 1)."},
]
ruling = {
 "attempt_id": "rev_review_pb_w1_a1", "execution_id": "rev_review_pb_w1_a1#e1", "book": "Rev", "lane": "PB", "part": "W1",
 "rows_file": {"path": "Rev/writer_landed/W1/W1_rows.jsonl", "sha256": ROWS_SHA},
 "lens_inputs": [{"lane": l, "path": "Rev/review/landed/lens_%s_W1.json" % l, "sha256": LENS_SHA[l]} for l in ("L1", "L1F", "L2", "L2O")],
 "verdict": "ACCEPT_WITH_CORRECTIONS",
 "rulings": rulings, "corrections_in_order": corrections, "expected_rows_sha256_after": EXPECT, "fixup_orders": [],
 "dismissed": dismissed, "for_fable_end_review": ffer, "layer_rulings": layer_rulings, "end_review": end_review,
 "target_answers": target_answers,
}
def dump(path, obj):
    b = json.dumps(obj, ensure_ascii=False, indent=1).encode("utf-8") + b"\n"
    assert b"\r" not in b
    open(path, "wb").write(b); return sha(b)
if MODE == "draft":
    d = dump(OUT + r"\work\ruling_draft.json", dict(ruling, verification=[], unresolved_uncertainty=[], e19_selfreport="draft", limit="draft"))
    print("draft sha", d, "| corrections", len(corrections), "| rows changed", changed, "| expected", EXPECT)
    print("dispositions:", {k: sum(1 for r in rulings if r["disposition"] == k) for k in ("correction", "dismissed", "for_fable_end_review")}, "| layer_rulings", len(layer_rulings), "| end_review", len(end_review))
    for c in corrections:
        if isinstance(c["new"], str): print(" C%d %s.%s NEW: %s" % (c["n"], c["row_id"], c["field"], c["new"]))
        else: print(" C%d %s.%s LIST changed entries: %s" % (c["n"], c["row_id"], c["field"], [b for a, b in zip(c["old"], c["new"]) if a != b]))
    sys.exit(0)
# ---- final
tr = json.load(open(OUT + r"\work\tool_results.json", encoding="utf-8"))
assert tr["applier_digest"] == EXPECT, (tr["applier_digest"], EXPECT)
def T(k): return tr["runs"][k]
ruling["verification"] = [
 {"claim": "31 of 31 pinned inputs match their sha256; the private rows copy equals the pin and has 0 CR bytes.", "how": "work/s01_pins.py over the exact pinned paths", "result": "confirmed"},
 {"claim": "Every Greek run in the seven rows is a byte substring of the witness verse it cites.", "how": "work/s04_measure.py on work/W1_rows.jsonl against Rev_rp.txt and Rev_sbl.txt: 122 runs, 0 not found, 0 uncited", "result": "confirmed"},
 {"claim": "W1-002 quotes RP words of 1:4 and 1:5 as seam evidence that stand contiguously and without a sign in SBLGNT.", "how": "work/s04_measure.py: the one rp:Rev.1.5 quotation of the row is in device_notes and is no substring of SBLGNT 1:5, with or without signs; the three rp:Rev.1.4 seam quotations are byte substrings of SBLGNT 1:4", "result": "refuted"},
 {"claim": "rev_device_inventory.json records the speech formula of 1:8.", "how": "work/s04_measure.py: formula keys naming Rev.1.8 are ho_on_kai_ho_en_kai_ho_erchomenos, ho_on_kai_ho_en_short, pantokrator_any, alpha_omega, ego_eimi_to_alpha, rom_ego_eimi; *_PAIRS naming 1:8 are DIVINE_TITLE_HO_ON_PAIRS and ALPHA_OMEGA_PAIRS; the file does not contain the formula's first two words", "result": "refuted"},
 {"claim": "The speech formula of 1:8 is first person.", "how": "extract rows rp:Rev.1.8:7 V-PAI-3S and sbl:Rev.1.8:7 V- 3PAI-S-- (REPORTED), read by work/s04_measure.py", "result": "refuted"},
 {"claim": "1:13-1:16 run wholly in participles and verbless clauses.", "how": "extract, verb-coded tokens of Rev.1.13 to Rev.1.16 per witness (work/s04_measure.py): five participles and one finite verb, rp:Rev.1.16:25 V-PAI-3S, sbl:Rev.1.16:25 V- 3PAI-S--", "result": "refuted"},
 {"claim": "RP paragraph starts in chapter 1 are 1:4, 1:8 and 1:9 only; 2:1 has a mid-verse pilcrow at offset 41 and no verse-start pilcrow; offset 41 opens TADE_LEGEI after the commission words.", "how": "work/s04_measure.py over pmarks_Rev.json and Rev_rp.txt Rev.2.1 (first 41 characters, then the next ten)", "result": "confirmed"},
 {"claim": "The first noun of 1:20 is parsed nominative in both editions, and the coordinated noun of the same verse accusative.", "how": "extract rows rp:Rev.1.20:0, rp:Rev.1.20:1, rp:Rev.1.20:12, rp:Rev.1.20:14 and their twins (REPORTED), read by work/s04_measure.py", "result": "confirmed"},
 {"claim": "No twin pair of the part differs in a decoded case, gender, number, person or mood value.", "how": "work/s04_measure.py over the 460 twin pairs of the extract, comparing parse_decoded values present in both", "result": "confirmed"},
 {"claim": "Every token pair carried in end_review shows the two parse codes the lenses report.", "how": "work/s04_measure.py printed both codes for each of the 17 pairs", "result": "confirmed"},
 {"claim": "No Abbott-Smith entry that a lens cites is keyed K_AS_LEMMA_UNNUMBERED.", "how": "work/s04_measure.py: the twelve lemma rows the lenses cite (G1063, G5034, G2540, G1451, G3068, G2064, G3483, G0281, G3004, G1125, G3753, G1563) each hold one Abbott-Smith entry keyed K_AS_STRONG; one lemma row of the extract, of kind sbl_lemma_unlinked, holds an entry keyed K_AS_LEMMA_UNNUMBERED and no lens cites it", "result": "confirmed"},
 {"claim": "The strategy bars a conclusion from an absent pilcrow only at a chapter's first verse and itself lists absent pilcrows in against cells.", "how": "§8 rule 9 as copied in the brief; book_strategy_Rev.md lines 89 and 160-191 printed by work/s04_measure.py", "result": "confirmed"},
 {"claim": "The 14 corrections each match exactly once in order and give rows at the expected digest.", "how": "work/s05_build.py (own application, asserting each match) and SP/Rev/review/apply_part_ruling.py --part W1 --ruling work/ruling_draft.json --digest-only: rc=%d, verdict DIGEST_ONLY, writes nothing, 14 corrections each with matches 1, the one sha256 it printed is %s" % (tr["applier_rc"], tr["applier_digest"]),"result": "confirmed"},
 {"claim": "The corrected rows pass the pinned tools as the landed rows do.", "how": "work/s06_tools.py on work/W1_rows_corrected.jsonl: " + "; ".join("%s rc=%s %s" % (k, T(k)["rc"], T(k)["summary"]) for k in tr["order"] if k.startswith("corrected:")), "result": "confirmed" if all(T(k)["rc"] == 0 for k in tr["order"]) else "refuted"},
 {"claim": "The landed rows pass the pinned tools (the lenses' reports, REPORTED until measured).", "how": "work/s06_tools.py on work/W1_rows.jsonl: " + "; ".join("%s rc=%s %s" % (k, T(k)["rc"], T(k)["summary"]) for k in tr["order"] if k.startswith("landed:")), "result": "confirmed" if all(T(k)["rc"] == 0 for k in tr["order"]) else "refuted"},
]
ruling["unresolved_uncertainty"] = [
 {"what": "A class of sentences stays unswept: a reading without a grammatical label under a lone EXTRACTED (L1F names them in W1-001 strongest_rejected_alternative, W1-003 device_notes, W1-005 and W1-006 strongest_rejected_alternative; L2O-W1-018 is one). Only instances carrying a person, case or speech-formula label were corrected.", "why_it_matters": "C9's annotation form is UNAVAILABLE in the strategy; if the end review reads one trailing tier word as covering the whole sentence, these need the same edit in one sweep over all parts."},
 {"what": "The suite's triage members (universals, register) flag the landed and the corrected rows alike; the flags were not opened one by one. Several denials stand inside longer sentences, against §8 rule 3's 'Give each denial its own sentence'; no lens raised it as a finding and none is made here.", "why_it_matters": "A triage flag is a question; the hard members are GREEN, but a class ruling on embedded denials may still be wanted."},
 {"what": "The scope of the parse-disagreement rule. L2 lists two pairs (a verb form against a particle); L2O lists seventeen, fifteen of them part-of-speech labels only; L2 also names 13 numeral and letter-name tokens that RP codes indeclinable and SBLGNT codes with a case. All of L2's and L2O's entries are carried; the 13 tokens are not, because no decoded value differs.", "why_it_matters": "Whether a label-only difference is 'parsing an identical form differently' is the end review's to say; no claim of any row rests on these tokens."},
 {"what": "Rev 2:1 lies outside this part's extract (verse range 1:1 to 1:20), so the far side of the parent seam 1:20/2:1 was tested on bytes, marks and the device inventory only.", "why_it_matters": "No parse of 2:1 is cited or filled from memory."},
 {"what": "Three RP seam quotations differ from SBLGNT's bytes in letter case or a sign only (the opening words of 1:10, the first words of 1:19, the amen of 1:6); the lenses report them contiguous on the skeleton, which this lane did not recompute.", "why_it_matters": "The rows' contiguity sentences for 1:9-1:10 and 1:18-1:20 rest on the skeleton measure (REPORTED from the lenses), not on this lane's byte test."},
 {"what": "L2 and L2O report that the WEB of 1:12 has no word for RP's adverb and that the WEB of 1:13 has no numeral with the lamp stands; this lane did not re-measure the WEB lines.", "why_it_matters": "Neither is a departure of person, number or speaker (§8 rule 10) and no row argues from it; offered to the end review for disclosure at W1-006."},
 {"what": "items.jsonl and cursor.json were written in one pass by work/s05_build.py after all findings were judged, not finding by finding.", "why_it_matters": "A resume from them would have found nothing saved before the build; the run was not interrupted."},
 {"what": "The deliverable carries a target_answers field, which the brief orders and its schema block does not list.", "why_it_matters": "A strict schema check may want it elsewhere; the content is the brief's requirement."},
]
ruling["end_review"].append({"rule": "abbott_smith_attachment", "row_id": "W1-006", "tokens": tr.get("unnumbered_tokens", []), "from": ["PB"],
 "what": "One lemma row of the part's extract (kind sbl_lemma_unlinked) holds an Abbott-Smith entry keyed K_AS_LEMMA_UNNUMBERED: REPORTED text, INFERRED attachment. No lens cites it and no claim of a row rests on it; listed so that it is never cited as a REPORTED attachment. The tokens are the word rows whose lexeme_keys name that lemma row (s06_tools.py)."})
ruling["e19_selfreport"] = "I ran no listing and no glob: no directory listing, no Glob call, no wildcard, no recursive search and no existence check. Every Read and every script opened one exact file path named in the brief or written by me under OUT. I ran no git, wrote no receipt, wrote only under my OUT directory, and opened no transcript, no .output file and no compaction summary; where the harness persisted a tool output to its own file I did not open it and re-ran the script into OUT\\work instead."
ruling["limit"] = "one BOSS ruling on one part; candidate-only, non-authorizing research"
# Greek collation of the finished deliverable
def tsv(name):
    d = {}
    for line in open(SP + "\\Rev\\" + name, encoding="utf-8"):
        line = line.rstrip("\n")
        if "\t" in line:
            k, v = line.split("\t", 1); d[k] = v
    return d
RP, SBL = tsv("Rev_rp.txt"), tsv("Rev_sbl.txt")
G = r"[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F⸀⸁⸂⸃⸄⸅’᾽]"
RUN = re.compile(G + r"+(?:[ ,;·.]+" + G + r"+)*")
def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from strings(x)
    elif isinstance(o, dict):
        for x in o.values(): yield from strings(x)
n = bad = 0
for s in strings(ruling):
    for m in RUN.finditer(s):
        n += 1
        g = m.group(0)
        if not (any(g in v for v in RP.values()) or any(g in v for v in SBL.values())):
            bad += 1; print("GREEK NOT FOUND:", g)
assert bad == 0
ruling["greek_collation"] = {"strings_checked": n, "all_found": True, "method": "work/s05_build.py: every Greek-script run in every string of this deliverable, at any depth, tested as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt. No Greek here was typed: every run stands inside an old or new value copied by script from a lens's exact_correction, each of which was asserted against the row's current value before use, or inside a claim text copied by script from a lens's layer_recheck record."}
order = ["attempt_id", "execution_id", "book", "lane", "part", "rows_file", "lens_inputs", "verdict", "rulings", "corrections_in_order", "expected_rows_sha256_after", "fixup_orders", "dismissed", "for_fable_end_review", "layer_rulings", "end_review", "target_answers", "verification", "unresolved_uncertainty", "greek_collation", "e19_selfreport", "limit"]
final = {k: ruling[k] for k in order}
assert set(final) == set(ruling)
d = dump(OUT + r"\ruling_PB_W1.json", final)
with open(OUT + r"\work\items.jsonl", "wb") as f:
    for it in items: f.write(json.dumps(it, ensure_ascii=False).encode("utf-8") + b"\n")
open(OUT + r"\work\cursor.json", "wb").write(json.dumps({"next": "DONE", "saved": len(items)}).encode("utf-8") + b"\n")
print("deliverable sha256", d, "| greek runs", n, "| expected", EXPECT, "| verification refuted-tools?", [v["result"] for v in ruling["verification"][-2:]])
