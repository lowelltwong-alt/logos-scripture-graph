"""PB W10: build the draft (mode draft) or the deliverable (mode final) from work/items.jsonl."""
import hashlib, json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W10"
W = os.path.join(OUT, "work"); R = os.path.join(SP, "Rev")
mode = sys.argv[1]
sha = lambda b: hashlib.sha256(b).hexdigest()
G = json.load(open(os.path.join(W, "greek_slices.json"), encoding="utf-8"))
pins = json.load(open(os.path.join(W, "pins.json"), encoding="utf-8"))
items = [json.loads(l) for l in open(os.path.join(W, "items.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
base = open(os.path.join(W, "W10_rows.jsonl"), "rb").read()
assert sha(base) == pins[r"Rev\writer_landed\W10\W10_rows.jsonl"]
lines = base.decode("utf-8").split("\n")
rows = {}
for i, l in enumerate(lines):
    if l.strip():
        r = json.loads(l); rows[r["decision_id"]] = (i, r)
def refs_new(rid, idx, old, new):
    cur = list(rows[rid][1]["boundary_evidence_refs"])
    assert cur[idx].count(old) == 1, (rid, idx)
    out = list(cur); out[idx] = cur[idx].replace(old, new)
    return cur, out
BEAT_OLD = " closes the coming saying (Rev_rp.txt) (EXTRACTED)"
BEAT_NEW = ", an onset_candidate family in rev_device_inventory.json, read here as closing the coming saying (Rev_rp.txt) (INFERRED)"
r3o, r3n = refs_new("W10-003", 4, ", in 2 RP verses by w10_measure.py (MEASURED)", ", its form in 2 RP verses by w10_measure.py (MEASURED)")
r5o, r5n = refs_new("W10-005", 4, BEAT_OLD, BEAT_NEW)
r6o, r6n = refs_new("W10-006", 0, BEAT_OLD, BEAT_NEW)
CORR = [
 ("W10-002", "observed_substrate_signals", ["reed and purpose clause at 21:15", "no device family at 21:15 or 21:22", "SBLGNT signs at 21:16, 21:18, 21:19"],
  ["reed and purpose clause at 21:15", "no device family at 21:15; PANTOKRATOR_TITLE (21:22), an evidence family, on the verse after the row", "SBLGNT signs at 21:16, 21:18, 21:19"],
  "The denial is false for 21:22: PANTOKRATOR_TITLE_PAIRS holds [21, 22] (role evidence) in rev_device_inventory.json; no key or pair stands at 21:15."),
 ("W10-002", "boundary_rationale", "Neither edge of this row carries a device family or an RP pilcrow", "Neither edge of this row carries an onset_candidate or closing_candidate family or an RP pilcrow",
  "21:22, the far edge of the close, carries an evidence family; no onset_candidate or closing_candidate pair stands at 21:14, 21:15, 21:21 or 21:22."),
 ("W10-003", "boundary_rationale", "Its confidence is lowered because neither edge carries a device family or a mark (INFERRED).", "Its confidence is lowered because neither edge carries an onset_candidate or closing_candidate family (INFERRED).",
  "The sentence contradicted the row's own PANTOKRATOR_TITLE sentence and concluded from the absent pilcrow at 22:1, a chapter's first verse (§8 rule 9)."),
 ("W10-003", "boundary_rationale", "which stands in 2 RP verses, 21:10 and 22:1", "whose form stands in 2 RP verses, 21:10 and 22:1",
  "The count 2 is true of the verb's form (byte-identical at 21:10 and 22:1) and false of the verb (stem in 8 RP verses; layer key G1166 rp count 8)."),
 ("W10-003", "boundary_evidence_refs", r3o, r3n, "Refs entry 4 repeats the count of correction 4 and takes the same change."),
 ("W10-004", "boundary_rationale", "a verb that RP prints only at 21:10 and 22:1", "a verb form that RP prints only at 21:10 and 22:1",
  "The 'only' is true of the form and false of the verb, which RP prints in 8 verses, 22:8 among them (cited by the row itself)."),
 ("W10-004", "boundary_rationale", "with no device or mark", "with no device",
  "22:1 is a chapter's first verse; §8 rule 9 bars a conclusion from an absent pilcrow there."),
 ("W10-005", "boundary_evidence_refs", r5o, r5n, "BEATITUDE is an onset_candidate family in the inventory; that it closes the saying at 22:7 is the row's reading, INFERRED (§8 rule 3)."),
 ("W10-006", "boundary_evidence_refs", r6o, r6n, "BEATITUDE is an onset_candidate family in the inventory; that it closes the saying at 22:7 is the row's reading, INFERRED (§8 rule 3)."),
 ("W10-005", "strongest_rejected_alternative", "makes 22:6 the close of the city account, the true-words formula answering the showing (REPORTED)", "keeps the city vision open to 22:9, as 17:1-19:10 runs to its refusal (REPORTED)",
  "book_strategy_Rev.md line 193 (§5, P37 row) records the rival in these words and does not hold the words the row reported."),
 ("W10-005", "device_notes", "and the same formula at 22:9 is spoken by the angel that 22:8 names", "and the same formula at 22:9, identical only in RP, since SBLGNT prints a different second word at 22:6 (Rev_sbl.txt), is spoken by the angel that 22:8 names",
  "The identity of the formula at 22:6 and 22:9 holds in RP only; SBLGNT's second word at 22:6 differs (§8 rule 10)."),
 ("W10-006", "boundary_rationale", "opened by the speech formula of 22:6", "opened by the speech formula that RP prints at 22:6 (SBLGNT prints a different second word there, Rev_sbl.txt)",
  "The identity of the formula at 22:6 and 22:9 holds in RP only, and the row did not disclose it (§8 rule 10)."),
 ("W10-007", "device_notes", "(rp:Rev.22.14), a third-person beatitude", "(rp:Rev.22.14) for 22:14-22:15, a third-person beatitude",
  "The third speaker had no verse extent; 22:15 holds no speech formula and no first-person form, and strategy §7 line 258 names 22:14-22:15 together."),
 ("W10-008", "boundary_rationale", "rev_device_inventory.json lists no family at 22:16 (EXTRACTED)", "rev_device_inventory.json lists no onset, closing or evidence family at 22:16, only the control formula rom_ego_eimi (EXTRACTED)",
  "The control key rom_ego_eimi (family rom_control) lists 22:16; no family pair does."),
 ("W10-009", "strongest_rejected_alternative", "the participle of 22:20 names the one who testifies in 22:18", "the participle of 22:20 takes up the verb of 22:18",
  "The old wording identified the speaker of 22:18, whom the row's speaker record leaves contested; the bytes bear a shared stem only."),
]
from_f = {}
for it in items:
    if it["disposition"] == "correction":
        from_f.setdefault(it["ref"], []).append(it["finding_id"])
from_f.setdefault(5, []).extend(["L1-W10-003", "L2-W10-004"])
corrs = []; work = {k: json.loads(json.dumps(v[1])) for k, v in rows.items()}; touched = set()
for n, (rid, field, old, new, why) in enumerate(CORR, 1):
    cur = work[rid][field]
    if isinstance(cur, str):
        assert isinstance(old, str) and cur.count(old) == 1, (n, cur.count(old))
        work[rid][field] = cur.replace(old, new)
    else:
        assert cur == old, n
        work[rid][field] = new
    touched.add(rid)
    corrs.append(dict(n=n, row_id=rid, field=field, old=old, new=new, from_findings=sorted(set(from_f[n])), reason=why))
out_lines = list(lines)
for rid in touched:
    out_lines[rows[rid][0]] = json.dumps(work[rid], ensure_ascii=False)
after = "\n".join(out_lines).encode("utf-8")
open(os.path.join(W, "W10_rows_corrected.jsonl"), "wb").write(after)
exp = sha(after)
# extra measurements
verbs = 0; n2221 = 0
with open(os.path.join(R, "review", "extracts", "W10_word_study.v1.jsonl"), encoding="utf-8") as f:
    for line in f:
        if '"rp:Rev.22.21:' in line[:40]:
            r = json.loads(line); n2221 += 1
            if str((r.get("parse_code") or {}).get("value", "")).startswith("V"): verbs += 1
web = {}; ch = None; curk = None
for line in open(os.path.join(R, "Rev_web_clean.txt"), encoding="utf-8").read().split("\n"):
    mh = re.match(r"=+ REVELATION (\d+) =+", line)
    mv = re.match(r"\[v\] (\d+) (.*)", line)
    if mh: ch = int(mh.group(1)); curk = None
    elif mv: curk = "Rev.%d.%s" % (ch, mv.group(1)); web[curk] = mv.group(2)
    elif curk: web[curk] += " " + line
web_cmd = "commandments" in web["Rev.22.14"]
pm = json.load(open(os.path.join(R, "pmarks_Rev.json"), encoding="utf-8"))
plan = json.load(open(os.path.join(R, "strategy_plan_Rev.json"), encoding="utf-8"))
cno = plan["cal_no_onset"]["verses_web"]
def vv(ref):
    c, v = ref.split("."); return int(c), int(v)
sign_ok = []
for rid, (i, r) in sorted(rows.items()):
    a, b = [vv(x.replace("Rev.", "")) for x in r["span"].split("-")]
    want = sorted(vv(k.replace("Rev.", "")) for k in pm["sbl_variant_sites"] if a <= vv(k.replace("Rev.", "")) <= b)
    m = re.search(r"SBLGNT sign verses in this span \(pmarks_Rev\.json\): ([0-9:, ]+)", r["device_notes"])
    got = sorted(tuple(int(x) for x in s.strip().split(":")) for s in m.group(1).split(",")) if m else []
    sign_ok.append((rid, got == want, len(want)))
M = dict(verbs2221=verbs, tokens2221=n2221, web_cmd=web_cmd, cno_219="21:9" in cno, cno_228="22:8" in cno, cno_2110="21:10" in cno,
         sign_ok=all(x[1] for x in sign_ok), sign_total=sum(x[2] for x in sign_ok), sign_rows=[x[0] for x in sign_ok if not x[1]])
rulings = [dict(finding_id=i["finding_id"], lane=i["lane"], disposition=i["disposition"], ref=i["ref"], reason=i.get("reason") or (i["what"] + " " + i["why"])) for i in items]
dismissed = [dict(finding_id=i["finding_id"], lane=i["lane"], reason=i["reason"]) for i in items if i["disposition"] == "dismissed"]
ffer = [dict(finding_id=i["finding_id"], lane=i["lane"], what=i["what"], why=i["why"]) for i in items if i["disposition"] == "for_fable_end_review"]
TIER_IDS = ["L2-W10-003", "L2-W10-008", "L2-W10-009", "L2-W10-010", "L2-W10-012", "L2-W10-013", "L2-W10-015", "L2-W10-016", "L2O-W10-009", "L2O-W10-010", "L2O-W10-011", "L2O-W10-012", "L2O-W10-013"]
DEIXL = "Re-measured in the extract (work/s5.py): lemma row G1166 book_occurrences rp count 8 (Rev.1.1, 4.1, 17.1, 21.9, 21.10, 22.1, 22.6, 22.8), tier MEASURED; word rows rp:Rev.22.1:1 and rp:Rev.21.10:11 both V-AAI-3S with key G1166, REPORTED; rp:Rev.21.9:24 V-FAI-1S, rp:Rev.22.6:21 V-AAN, rp:Rev.22.8:20 V-PAP-GSM carry the same key. The count 2 is true of the form only."
layer_rulings = [
 dict(lane="L2", row_id="W10-003", claim="boundary_rationale: 'which stands in 2 RP verses, 21:10 and 22:1'", what="CONFLICTS", ruling="upheld", finding_ids=["L2-W10-004"], reason=DEIXL + " Correction 4."),
 dict(lane="L2", row_id="W10-003", claim="boundary_evidence_refs entry 4: 'in 2 RP verses by w10_measure.py (MEASURED)'", what="CONFLICTS", ruling="upheld", finding_ids=["L2-W10-004"], reason=DEIXL + " Correction 5."),
 dict(lane="both", row_id="W10-004", claim="boundary_rationale: 'a verb that RP prints only at 21:10 and 22:1'", what="CONFLICTS", ruling="upheld", finding_ids=["L2-W10-006", "L2O-W10-002"], reason=DEIXL + " Both lenses read the same layer rows the same way. Correction 6."),
 dict(lane="both", row_id="W10-003", claim="boundary_rationale: 'which stands in 2 RP verses, 21:10 and 22:1'", what="DISAGREEMENT", ruling="upheld", finding_ids=["L2-W10-004"], reason="L2 gives CONFLICTS and a finding; L2O records no finding on this row for the same claim it faults in W10-004. The layer rows are the same for both rows (G1166 rp count 8; work/s5.py), so L2's finding is upheld for W10-003 as well."),
 dict(lane="both", row_id="W10-002, W10-004, W10-005, W10-006, W10-007, W10-008, W10-009, W10-010", claim="grammatical labels (person, mood, participle, purpose clause) in sentences whose tier word is EXTRACTED or MEASURED", what="DISAGREEMENT", ruling="for_fable_end_review", finding_ids=TIER_IDS,
      reason="L2 gives eight findings with no correction and leaves the form to the BOSS; L2O gives five with exact corrections that put three tier words in one parenthesis; L2 covers W10-002, W10-004 and W10-005 where L2O has none. Re-measured rows agree with the labels at REPORTED: rp:Rev.22.8:0 P-1NS-K, rp:Rev.22.8:20 V-PAP-GSM, rp:Rev.22.16:0 P-1NS, rp:Rev.22.18:0 V-PAI-1S (work/s5.py). Neither remedy is exact under convention C9 (one tier word per sentence), so the class goes to the end review for one ruling and one sweep."),
 dict(lane="both", row_id="W10-007", claim="device_notes: 'a third-person beatitude'", what="DISAGREEMENT", ruling="for_fable_end_review", finding_ids=["L2-W10-012", "L2O-W10-010"],
      reason="L2 marks the label HOLDS on the finite verbs rp:Rev.22.14:7 (V-FDI-3S) and rp:Rev.22.14:19 (V-2AAS-3P); L2O marks it UNAVAILABLE on the participle rp:Rev.22.14:2 (V-PAP-NPM), which carries no person. All three codes re-measured as stated, REPORTED (work/s5.py): each lens reads its own token rightly, and the label is the reader's, INFERRED. The twin sbl:Rev.22.14:2 has another lemma (key G4150 against G4160), the variant the row discloses; that is a difference of wording between the witnesses, not a parse disagreement."),
 dict(lane="L2O", row_id="W10-005", claim="device_notes: 'the same formula at 22:9'", what="DISAGREEMENT", ruling="upheld", finding_ids=["L2O-W10-004"],
      reason="L2O gives the finding and L2 none on this field. Re-measured: rp:Rev.22.6:1 V-PAI-3S and rp:Rev.22.9:1 V-PAI-3S against sbl:Rev.22.6:1 V- 3AAI-S-- and sbl:Rev.22.9:1 V- 3PAI-S--, lemma key G3004 on all four (REPORTED on the RP side; the SBLGNT Strong's link INFERRED) (work/s5.py). The identity holds in RP only. Correction 11."),
 dict(lane="L2O", row_id="W10-006", claim="boundary_rationale: 'opened by the speech formula of 22:6'", what="DISAGREEMENT", ruling="upheld", finding_ids=["L2O-W10-005"],
      reason="L2O gives the finding and L2 none. Same layer rows as for W10-005: SBLGNT's second word at 22:6 has another tense code than at 22:9 and than RP's (work/s5.py). Correction 12."),
 dict(lane="L2O", row_id="W10-005", claim="strongest_rejected_alternative: the rival reported from strategy §5", what="DISAGREEMENT", ruling="upheld", finding_ids=["L2O-W10-006"],
      reason="L2O gives the finding and L2 none. No layer row is involved: the test is book_strategy_Rev.md line 193, which does not hold the reported words (work/s4.py). Correction 10."),
 dict(lane="both", row_id="W10-008", claim="boundary_rationale: 'lists no family at 22:16'", what="DISAGREEMENT", ruling="upheld", finding_ids=["L2O-W10-007"],
      reason="L2O gives the finding and L2 none. No layer row is involved: rev_device_inventory.json lists the control key rom_ego_eimi (family rom_control) at 22:16 and no family pair (work/s4.py). Correction 14."),
 dict(lane="both", row_id="W10-010", claim="device_notes: 'Speaker: John (INFERRED)'", what="DISAGREEMENT", ruling="for_fable_end_review", finding_ids=["L2O-W10-008"],
      reason="L2O gives the finding and answers the first target 'false' on it; L2 accepts the speaker as a closed-list name with a quoted signal. Re-measured: %d rp:Rev.22.21 word rows in the extract, %d with a verb parse (work/g2.py), so the layer gives no person and no speech form. Whether the frame's sender at 1:4 is a rule 7 signal is not a layer question; it goes to the end review." % (n2221, verbs)),
 dict(lane="both", row_id="W10-002, W10-004, W10-007, W10-009", claim="L2-only findings on fields where L2O has none: 'device family' (W10-002 rationale), 'no device or mark' (W10-004), the absent pilcrow at 22:12 (W10-007), the pilcrow at 22:20 (W10-009)", what="DISAGREEMENT", ruling="upheld", finding_ids=["L2-W10-002", "L2-W10-007", "L2-W10-011", "L2-W10-014"],
      reason="None rests on a layer row; each was re-measured against rev_device_inventory.json and pmarks_Rev.json (work/s4.py). L2-W10-002 and L2-W10-007 are upheld as corrections 2 and 7; L2-W10-011 is dismissed (rule 9 bars the conclusion only at a chapter's first verse, and 22:12 is not one); L2-W10-014 goes to the end review with the class of silent mark disclosures. L2O's silence on them is not a contrary reading."),
]
end_review = [
 dict(rule="parse_disagreement", row_id="W10-002", tokens=["rp:Rev.21.15:8", "sbl:Rev.21.15:8"], **{"from": ["L2", "L2O"]}, what="Twin tokens: RP parse A-ASM against SBLGNT parse A- ----ASN-, both REPORTED (re-measured, work/s5.py); the editions disagree in gender. Both are cited and neither is chosen; no claim of row W10-002 rests on the token's gender."),
 dict(rule="parse_disagreement", row_id="W10-009", tokens=["rp:Rev.22.19:29", "sbl:Rev.22.19:29"], **{"from": ["L2", "L2O"]}, what="Twin tokens: RP parse T-GPN against SBLGNT parse RA ----GPM-, both REPORTED (re-measured, work/s5.py); the editions disagree in gender. Neither is chosen; no claim of row W10-009 rests on it."),
 dict(rule="parse_disagreement", row_id="W10-009", tokens=["rp:Rev.22.19:30", "sbl:Rev.22.19:30"], **{"from": ["L2", "L2O"]}, what="Twin tokens: RP parse V-RPP-GPN against SBLGNT parse V- -XPPGPM-, both REPORTED (re-measured, work/s5.py); the editions disagree in gender. Neither is chosen; no claim of row W10-009 rests on it."),
]
target_answers = [
 dict(target="21:1-22:5 new creation and city; 22:6-21 epilogue speaker frames", rows=sorted(rows), follows_disposition=True, evidence=[
  "Parents: W10-001 to W10-004 lie in P36 (21:9-22:5), W10-005 and W10-006 in P37 (22:6-22:9), W10-007 to W10-010 in P38 (22:10-22:21); no row straddles 22:5/22:6 or 22:9/22:10 (check_tiling.py and the part validator on the corrected copy; see tool_runs).",
  "Speakers: every row of 22:6-22:21 names its speakers from the closed list of §8 rule 7 with a quoted RP signal (rows read whole; signals %(legei_rp)s at 22:6, %(kago)s at 22:8, %(egoiesous)s at 22:16, %(pneuma17)s at 22:17, %(martyro)s at 22:18, %(legeiho)s at 22:20, each an exact RP slice)." % G,
  "Confidence is low at W10-005 (22:6-22:7) and W10-009 (22:18-22:20, holding 22:18-22:19), as the disposition expects.",
  "Open, sent to the end review and not ruled here: the refrain is contested at 22:7 and Jesus at 22:12 on one signal (L1-W10-011, L1F-W10-005); 22:13 has no speaker of its own (L1-W10-012); John at 22:21 rests on 1:4 and no in-verse signal (L1F-W10-010, L2O-W10-008). L2O answers this target 'false' on the last point; this lane answers 'true' because the row does name a closed-list speaker with a quoted signal, and whether that signal suffices is a reading of rule 7, not a breach measured in the bytes.",
  "Corrections 11 and 12 add that the formula identity of 22:6 and 22:9 is RP's alone; correction 13 gives the third speaker of W10-007 its extent, 22:14-22:15."]),
 dict(target="hymns as unit closers at every candidate seam; the four 'in the Spirit' markers", rows=["W10-001", "W10-004"], follows_disposition=True, evidence=[
  "Marker: EN_PNEUMATI_PAIRS holds [21, 10] and no other verse of the part (work/s4.py); 21:10 is the second verse of P36, and cal_no_onset verses_web holds 21:9 (%s) and not 21:10 (%s) (work/g2.py). W10-001 carries the marker one verse inside the row as corroboration of the onset and opens nothing with it." % (M["cno_219"], not M["cno_2110"]),
  "Hymns: no row of the part is typed hymn. Strategy §7 line 255 gives the verse after each of the ten listed hymns: 4:9, 5:1, 5:11, 5:14, 7:13, 11:19, 12:13, 15:5, 16:8, 19:9 (work/s4.py); none lies in 21:9-22:21, so no listed hymn stands in this part.",
  "The one closing-family phrase at a candidate seam is the DOXOLOGY member at 22:5 (DOXOLOGY_PAIRS [22, 5]); W10-004 reads it as a duration phrase that closes nothing alone, as the device matrix does (strategy line 62)."]),
 dict(target="Majority-text vs NA28 readings disclosed at every affected row", rows=sorted(rows), follows_disposition=True, evidence=[
  "Every row's list of SBLGNT sign verses equals pmarks_Rev.json sbl_variant_sites for its span: %s, %d sign verses in all (work/g2.py); W10-006 and W10-008 say their spans hold none." % (M["sign_ok"], M["sign_total"]),
  "22:14: W10-007 prints both wordings with SBLGNT's signs and argues from neither; the WEB follows RP there (Rev_web_clean.txt Rev.22.14 holds 'commandments': %s). Of the five readings §3 measures, only 22:14 lies in this part." % M["web_cmd"],
  "No row names the Nestle-Aland text as a witness (rows read whole). Corrections 11 and 12 add one more disclosure of SBLGNT's wording, at 22:6."]),
]
seams = {
 "seam_decision_21:21_21:22": dict(decision="stands, at medium_low on both rows; the unnamed rival goes to the end review (L1F-W10-004)",
   for_seam="21:22 opens %(naon)s: the first first-person verb of seeing since 21:9-21:10, under negation, and the account turns from what the city is made of (21:18-21:21) to what it lacks and who enters (21:22-21:27)." % G,
   against_seam="No onset_candidate or closing_candidate family and no RP pilcrow stands at 21:21 or 21:22; the last two words of that slice point back to the city of the verses before; strategy §6 names the guide's acts at 21:10 and 22:1, not 21:22, as the turns of P36. One row 21:15-21:27 would hold the measuring, the materials and the lacks together.",
   witness_note="The deciding words are printed alike by RP and SBLGNT at 21:22; the seam does not rest on a witness difference.",
   would_settle="A ruling on whether a first-person seeing verb with a turn of subject, without an act of the guide, is enough for a row seam inside P36."),
 "seam_decision_22:7_22:8": dict(decision="stands; the thin rejection sentence goes to the end review (L1-W10-008, L1-W10-009)",
   for_seam="22:8 opens %(kago)s at the head of the verse (KAGO_IOANNES, an onset_candidate family; 22:8 is in cal_no_onset verses_web: %(c)s), RP has a pilcrow at 22:8, and the verse turns from sayings to first-person narration; 22:7 ends on the beatitude %(makarios7)s." % dict(G, c=M["cno_228"]),
   against_seam="22:6-22:9 is one transition parent of four verses, and the beatitude's family role is onset_candidate, not a close; one row for the parent would keep the confirmation, the coming saying and the refusal together.",
   witness_note="RP and SBLGNT differ in 22:8 (the form of the verb of falling), which the row discloses; the seam rests on the first two words, printed by both.",
   would_settle="One sentence in the rejection naming the pilcrow and the narration, or a ruling that a transition parent of four verses is better kept as one row."),
 "seam_decision_22:11_22:12": dict(decision="no seam, as the row has it; the row's two arguments are sent to the end review (L1F-W10-005, L1-W10-011); L2-W10-011 dismissed",
   for_seam="If the speaker changes at 22:12, as the row's own record has it (contested at 22:10-22:11, Jesus at 22:12), then %(idou12)s begins a new voice, and a change of speaker is a ground for a row." % G,
   against_seam="22:12 has no speech formula and no RP pilcrow; the same shape (a formula, then the unintroduced refrain) is one row at 22:6-22:7; strategy §7 line 258 lists 22:10-22:11 as contested and gives no seam at 22:12.",
   witness_note="RP and SBLGNT differ in 22:12 only at the verb near its end (a sign in SBLGNT); the refrain at the head is the same words in both.",
   would_settle="The ruling on who speaks the refrain (see L1-W10-011)."),
 "seam_decision_22:19_22:20": dict(decision="no seam, as the row has it, at low; the under-stated rival goes to the end review (L1F-W10-008, L2-W10-014)",
   for_seam="22:20 opens %(legeiho)s, a speech formula with a named subject after the first-person speech of 22:18-22:19, which is the first end signal of §8 rule 6, and RP has a pilcrow at 22:20." % G,
   against_seam="The formula's participle takes up the verb of 22:18 (%(martyro)s), the amen and response of 22:20 close what precedes, and strategy §6 warns that a turn per RP pilcrow over-splits the epilogue; a split would leave 22:20 a one-verse row." % G,
   witness_note="RP and SBLGNT differ in 22:20 only in the response (SBLGNT lacks RP's second affirmation and prints a sign); the formula at the head is the same in both, so the question does not turn on a witness difference.",
   would_settle="A ruling on whether a rule 6 end signal inside the epilogue makes a row seam or only a turn within a row."),
}
verification = [
 dict(claim="All 31 pinned inputs match their digests", how="work/s1.py, sha256 of each file by exact path", result="confirmed"),
 dict(claim="The showing verb's form stands in 2 RP verses (21:10, 22:1), byte-identical; its stem stands in 8", how="work/s4.py over Rev_rp.txt (404 verses); work/g1.py asserts the byte identity", result="confirmed"),
 dict(claim="Layer key G1166 has rp book_occurrences 8", how="work/s5.py over W10_word_study.v1.jsonl", result="confirmed"),
 dict(claim="Rows' claim that the showing verb (not its form) stands only at 21:10 and 22:1", how="same two scripts", result="refuted"),
 dict(claim="PANTOKRATOR_TITLE at 21:22 (role evidence); no formula key at 21:15 or 22:1; rom_ego_eimi (rom_control) at 22:16; BEATITUDE role onset_candidate at 22:7", how="work/s4.py over rev_device_inventory.json", result="confirmed"),
 dict(claim="RP pilcrows in the part: 21:9, 22:6, 22:8, 22:10, 22:16, 22:17, 22:18, 22:20, 22:21; none at 21:15, 21:22, 22:1, 22:12", how="work/s4.py over pmarks_Rev.json rp_paragraph_starts", result="confirmed"),
 dict(claim="RP opens 22:6, 22:9 and 22:10 with the same three words; SBLGNT's second word at 22:6 differs", how="work/s4.py and the asserts of work/g1.py", result="confirmed"),
 dict(claim="Strategy line 193 holds the two rivals as L2O quotes them and not the words W10-005 reported", how="work/s4.py printing book_strategy_Rev.md line 193", result="confirmed"),
 dict(claim="Strategy line 258: contested verses 22:6, 22:7, 22:10-22:11, 22:14-22:15, 22:18-22:19; low for 22:6-22:7 and 22:18-22:19, medium_low elsewhere in P37 and P38", how="work/s4.py printing line 258", result="confirmed"),
 dict(claim="The stem of testimony stands in the part at 22:16, 22:18, 22:20; the refrain's last two words at 3:11, 22:7, 22:12, 22:20", how="work/s4.py, accent-stripped search of Rev_rp.txt", result="confirmed"),
 dict(claim="No rp:Rev.22.21 token has a verb parse", how="work/g2.py over the extract: %d tokens, %d verb parses" % (n2221, verbs), result="confirmed" if verbs == 0 else "refuted"),
 dict(claim="The three twin pairs of end_review disagree in gender as both lenses report", how="work/s5.py: parse codes of the six word rows", result="confirmed"),
 dict(claim="Each correction's old value matches exactly once (or equals the whole value) and the result is at expected_rows_sha256_after", how="work/g2.py local apply; apply_part_ruling.py --digest-only (see tool_runs)", result="confirmed"),
]
unresolved = [
 dict(what="The writer's w10_measure.py is not pinned to this lane. Its counts of 12, 13, 9 and 3 skeleton words (21:9 with 17:1; 22:9 with 19:10; 22:6 with 1:1; 22:5 with 21:25) were not re-measured here; L2 and L2O each report re-measuring them equal.", why_it_matters="Those figures stay REPORTED to this ruling. No correction or dismissal above relies on them."),
 dict(what="Lens L1F ran without the word-study extract.", why_it_matters="Its silence on a Greek point is 'not checked', not 'no problem'. Every layer point ruled here rests on L2, L2O and this lane's own scripts."),
 dict(what="The validator suite's triage flags were read as counts, not flag by flag.", why_it_matters="A flag is a question, not a verdict; an unread flag could bear on wording the end review owns."),
 dict(what="24 findings go to the end review: the tier-form class (13), silent mark disclosures (2), the speakers of 22:7, 22:12, 22:13 and 22:21 (5), and thin or unnamed rivals (4).", why_it_matters="None changes a span or a byte fact, but until they are ruled the rows carry them; each entry says what would settle it."),
 dict(what="FIXUP was available and not used.", why_it_matters="No seam needs moving and every factual error found has an exact, re-measured correction; the rest is wording, tier form or divided readings, which the brief sends to the end review. If the end review wants the rivals of 21:21/21:22 and 22:19/22:20 argued in the rows, that needs a writer."),
]
d = {"attempt_id": "rev_review_pb_w10_a1", "execution_id": "rev_review_pb_w10_a1#e1", "book": "Rev", "lane": "PB", "part": "W10",
     "rows_file": {"path": "Rev/writer_landed/W10/W10_rows.jsonl", "sha256": sha(base)},
     "lens_inputs": [{"lane": l, "path": "Rev/review/landed/lens_%s_W10.json" % l, "sha256": pins[r"Rev\review\landed\lens_%s_W10.json" % l]} for l in ("L1", "L1F", "L2", "L2O")],
     "verdict": "ACCEPT_WITH_CORRECTIONS", "rulings": rulings, "corrections_in_order": corrs, "expected_rows_sha256_after": exp, "fixup_orders": [],
     "dismissed": dismissed, "for_fable_end_review": ffer, "layer_rulings": layer_rulings, "end_review": end_review, "target_answers": target_answers}
d.update(seams)
d.update({"verification": verification, "unresolved_uncertainty": unresolved})
if mode == "final":
    d["tool_runs"] = json.load(open(os.path.join(W, "tool_runs.json"), encoding="utf-8"))
d["e19_selfreport"] = "I ran no listing and no glob. Every file was opened by its exact path from the brief; the two Grep calls each named one exact file (TOOLKIT.md, apply_part_ruling.py). No transcript, .output file or compaction summary was opened."
d["limit"] = "one BOSS ruling on one part; candidate-only, non-authorizing research"
# greek collation
def load(fn):
    o = {}
    for line in open(os.path.join(R, fn), encoding="utf-8").read().split("\n"):
        if "\t" in line:
            k, t = line.split("\t", 1); o[k] = t
    return o
rp = load("Rev_rp.txt"); sblw = load("Rev_sbl.txt")
allrp = "\n".join(rp.values()); allsbl = "\n".join(sblw.values())
GC = "\u0370-\u03FF\u1F00-\u1FFF"
RUN = re.compile("[" + GC + "\u2E00\u2E02][" + GC + "\u2E00-\u2E05\u2019\u02BC ,\u00B7.;]*[" + GC + "\u2E03]|[" + GC + "]")
def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from strings(x)
    elif isinstance(o, dict):
        for x in o.values(): yield from strings(x)
runs = set()
for s in strings(d):
    runs.update(m.group(0) for m in RUN.finditer(s))
whole = 0; split = 0; miss = []
for r_ in sorted(runs):
    if r_ in allrp or r_ in allsbl: whole += 1; continue
    parts = [p.strip() for p in re.split(r"(?<=[,.;\u00B7]) ", r_) if p.strip()]
    if all((p in allrp or p in allsbl or p.rstrip(",.;\u00B7") in allrp or p.rstrip(",.;\u00B7") in allsbl) for p in parts): split += 1
    else: miss.append(r_)
d["greek_collation"] = {"strings_checked": len(runs), "all_found": not miss, "exact_as_one_run": whole, "found_after_splitting_adjacent_quotations": split, "misses": miss,
    "method": "work/g2.py: every distinct Greek-script run in every string of this deliverable (regex over the Greek and Greek Extended blocks, SBLGNT signs kept) tested as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt. Greek in reasons was sliced by whole words from the witness line by work/g1.py (asserted substrings); Greek in corrections is copied from the rows by script, never typed."}
txt = json.dumps(d, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in txt
ids = [r_["finding_id"] for r_ in rulings]; assert len(ids) == len(set(ids)) == 54
path = os.path.join(W, "ruling_draft.json") if mode == "draft" else os.path.join(OUT, "ruling_PB_W10.json")
open(path, "wb").write(txt.encode("utf-8"))
print(mode, "written", path, "bytes", len(txt.encode("utf-8")), "sha256", sha(txt.encode("utf-8")))
print("expected_after", exp, "corrections", len(corrs), "touched", sorted(touched))
print("M", M)
print("greek", len(runs), "whole", whole, "split", split, "miss", miss)
