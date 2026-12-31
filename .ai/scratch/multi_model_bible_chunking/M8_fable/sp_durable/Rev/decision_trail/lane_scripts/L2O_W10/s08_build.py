import json, re, sys, hashlib, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W10"
WK = OUT + "\\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rl; spec.loader.exec_module(rl)
WIT = rl.load_witnesses(); RP, SBL = WIT["rp"], WIT["sbl"]
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in open(WK + r"\W10_rows.jsonl", encoding="utf-8") if l.strip()}
words = {}
with open(SP + r"\Rev\review\extracts\W10_word_study.v1.jsonl", encoding="utf-8") as f:
    f.readline()
    for line in f:
        if line.startswith('{"id"'):
            r = json.loads(line); words[r["id"]] = r

def Q(wit, c, v, i, j=None):
    """slice whole words out of the witness verse; returned string is asserted to be a substring"""
    t = (SBL if wit == "sbl" else RP)[(c, v)]
    s = " ".join(t.split(" ")[i:j]).rstrip(",.·;")
    assert s and s in t, (wit, c, v, i, j)
    return s

def cut(rid, field, text):
    val = rows[rid][field]
    s = val if isinstance(val, str) else json.dumps(val, ensure_ascii=False)
    assert s.count(text) >= 1, (rid, field, text)
    return text

def LR(tid, fld="parse_code"):
    r = words[tid]; x = r[fld]
    return {"row": tid, "field": fld, "tier": x["tier"], "src": x["src"]}

def P(tid): return words[tid]["parse_code"]["value"]

def rec(rid, field, text, toks, layer, verdict, fid=None):
    return {"claim": {"field": field, "text": cut(rid, field, text)}, "tokens": toks, "layer_rows": layer, "verdict": verdict, "finding_id": fid}

def lemrow(key, rp_count):
    return {"row": key, "field": "book_occurrences.rp", "tier": "MEASURED", "src": "W10_word_study.v1.jsonl lemma row (make_part_extract.py copy of rev_lemmas.v1.jsonl); rp count %d" % rp_count}

# no finite verb at 22:21 (for W10-010 layer record)
v2221 = [k for k in words if k.startswith("rp:Rev.22.21:")]
assert v2221 and not any(P(k).startswith("V-") for k in v2221)

# ---------- findings ----------
F = []
def finding(rid, field, kind, tier, evidence, old=None, new=None, reason=None):
    fid = "L2O-W10-%03d" % (len(F) + 1)
    val = rows[rid][field]
    if old is not None:
        if isinstance(val, str):
            assert val.count(old) == 1, (fid, "old not unique", val.count(old))
        else:
            assert old == val, (fid, "old != whole value")
        ec = {"field": field, "old": old, "new": new}
        F.append({"id": fid, "row_id": rid, "field": field, "kind": kind, "tier": tier, "evidence": evidence, "exact_correction": ec})
    else:
        F.append({"id": fid, "row_id": rid, "field": field, "kind": kind, "tier": tier, "evidence": evidence, "exact_correction": None, "no_correction_reason": reason})
    return fid

oss = rows["W10-002"]["observed_substrate_signals"]
new_oss = [("no device family at 21:15; PANTOKRATOR_TITLE, an evidence family, at 21:22" if x == "no device family at 21:15 or 21:22" else x) for x in oss]
assert new_oss != oss
f1 = finding("W10-002", "observed_substrate_signals", "DEFECT", "byte",
    ["rev_device_inventory.json citation_sweep_constants: PANTOKRATOR_TITLE_PAIRS = [[21, 22]]; the family role map gives PANTOKRATOR_TITLE the role evidence (MEASURED, s05_layer.py over the pinned file)",
     "rev_device_inventory.json formulae: kyrios_ho_theos_ho_pantokrator (family hymn), pantokrator_any (hymn_control) and eidon_any (vision_control) each list Rev.21.22 (MEASURED, s04_check.py)",
     "row W10-003 itself discloses the same hit: rp:Rev.21.22 [DISCLOSURE-device] PANTOKRATOR_TITLE " + Q("rp", 21, 22, 11, 13)],
    old=oss, new=new_oss)

f2 = finding("W10-004", "boundary_rationale", "DEFECT", "byte",
    ["s04_check.py over Rev_rp.txt (404 verses): the skeleton form of " + Q("rp", 22, 1, 1, 2) + " stands in 2 verses (Rev.21.10, Rev.22.1), but words of the same verb stem stand in 8 RP verses: Rev.1.1 Rev.4.1 Rev.17.1 Rev.21.9 Rev.21.10 Rev.22.1 Rev.22.6 Rev.22.8 (MEASURED)",
     "W10_word_study.v1.jsonl lemma row G1166: book_occurrences rp count 8, refs Rev.1.1 Rev.4.1 Rev.17.1 Rev.21.9 Rev.21.10 Rev.22.1 Rev.22.6 Rev.22.8 (MEASURED in the layer); word row rp:Rev.22.8:20 " + Q("rp", 22, 8, 20, 21) + " has lexeme key G1166 and parse V-PAP-GSM (A:REV.csv, REPORTED), the participle the same row calls the showing participle",
     "the measured fact (the form occurs in 2 verses) stands; the sentence says it of the verb"],
    old="a verb that RP prints only at 21:10 and 22:1", new="a verb form that RP prints only at 21:10 and 22:1")

f3 = finding("W10-003", "boundary_rationale", "CONCERN", "wording",
    ["the same field discloses PANTOKRATOR_TITLE " + Q("rp", 21, 22, 11, 13) + " at 21:22, the row's first verse, as an evidence family in rev_device_inventory.json (PANTOKRATOR_TITLE_PAIRS [[21, 22]], MEASURED by s05_layer.py); so an edge does carry a family, of the evidence role, and the sentence reads as a denial the row itself contradicts"],
    old="neither edge carries a device family or a mark", new="neither edge carries an onset or closing device family or a mark")

f4 = finding("W10-005", "device_notes", "CONCERN", "wording",
    ["Rev_rp.txt Rev.22.6 opens " + Q("rp", 22, 6, 0, 3) + " and Rev.22.9 opens " + Q("rp", 22, 9, 0, 3) + ": the same formula in RP",
     "Rev_sbl.txt Rev.22.6 opens " + Q("sbl", 22, 6, 0, 3) + " (a sign and another verb form; lexeme G3004 in the layer, sbl:Rev.22.6:1 parse V- 3AAI-S--, B:87-Re-morphgnt.txt, REPORTED) while Rev.22.9 opens " + Q("sbl", 22, 9, 0, 3) + ": the identity the speaker signal leans on holds in RP only (s04_check.py C6 test: NOT_CONTIGUOUS_IN_SBL at 22:6)",
     "§8 rule 10 and TOOLKIT.md: where RP and SBLGNT differ, disclose both and argue from neither alone; the row discloses the SBLGNT verb elsewhere but this speaker sentence does not say its identity is RP's"],
    old="and the same formula at 22:9 is spoken by the angel that 22:8 names",
    new="and the same formula at 22:9, identical only in RP since SBLGNT prints another verb at 22:6 (Rev_sbl.txt), is spoken by the angel that 22:8 names")

f5 = finding("W10-006", "boundary_rationale", "CONCERN", "wording",
    ["Rev_rp.txt Rev.22.6 opens " + Q("rp", 22, 6, 0, 3) + "; Rev_sbl.txt Rev.22.6 opens " + Q("sbl", 22, 6, 0, 3) + "; Rev.22.9 opens " + Q("rp", 22, 9, 0, 3) + " (RP) and " + Q("sbl", 22, 9, 0, 3) + " (SBLGNT). The formula of 22:9 is the formula of 22:6 in RP only (s04_check.py)",
     "book_strategy_Rev.md §7 line 258 names the same three-word formula at 22:9 and 22:10, not at 22:6 (EXTRACTED)"],
    old="opened by the speech formula of 22:6",
    new="opened by the speech formula that RP prints at 22:6 (SBLGNT prints another verb there, Rev_sbl.txt)")

f6 = finding("W10-005", "strongest_rejected_alternative", "CONCERN", "wording",
    ["book_strategy_Rev.md §5 line 193, the P37 row, against column: rivals: the epilogue opens at 22:6 and runs on; or the city vision runs to 22:9, as 17:1-19:10 runs to its refusal (EXTRACTED). It does not say that 22:6 closes the city account or that the true-words formula answers the showing; the row tags that content REPORTED from §5"],
    old="makes 22:6 the close of the city account, the true-words formula answering the showing (REPORTED)",
    new="keeps the city vision open to 22:9, as 17:1-19:10 runs to its refusal, so that 22:6 would face the city account (REPORTED)")

f7 = finding("W10-008", "boundary_rationale", "CONCERN", "wording",
    ["rev_device_inventory.json formulae: rom_ego_eimi (family rom_control, gloss 'John ego eimi (a Romans john_control)') lists Rev.22.16 among its RP verses (MEASURED, s05_layer.py); no citation_sweep_constants family pair names 22:16 (MEASURED, s05_layer.py). The control formula is a family member of the inventory, so 'no family' is true only of the onset, closing and evidence families"],
    old="rev_device_inventory.json lists no family at 22:16 (EXTRACTED)",
    new="rev_device_inventory.json lists no onset, closing or evidence family at 22:16, only the control formula rom_ego_eimi (EXTRACTED)")

f8 = finding("W10-010", "device_notes", "CONCERN", "row",
    ["Rev_rp.txt Rev.22.21: " + Q("rp", 22, 21, 0, None) + " carries no first-person form, no speech formula and no self-naming; the layer gives no token of rp:Rev.22.21 a verb parse (MEASURED, s08_build.py over W10_word_study.v1.jsonl)",
     "§8 rule 7: a speaker inferred from content alone is INFERRED and is written contested unless a signal of the Greek supports it; the row's signal is the grace formula, which names no speaker, and its sender reading rests on 1:4, outside the verse"],
    reason="rule 7 would write the speaker contested with two named candidates; the second candidate is a reading the Greek of 22:21 does not supply, so the replacement prose cannot be grounded in the bytes by this lens and is left to the literary-form lens and the BOSS")

f9 = finding("W10-006", "boundary_rationale", "CONCERN", "tier",
    ["§8 rule 3: a grammatical label (person) is INFERRED; the sentence that labels the narration first person is tagged EXTRACTED",
     "layer: rp:Rev.22.8:9 %s, rp:Rev.22.8:11 %s, rp:Rev.22.8:12 %s (A:REV.csv, REPORTED) agree with the label" % (P("rp:Rev.22.8:9"), P("rp:Rev.22.8:11"), P("rp:Rev.22.8:12")),
     "the same pattern stands in device_notes: 'a first-person self-naming sliced from Rev_rp.txt (EXTRACTED)' (rp:Rev.22.8:0 %s, A:REV.csv, REPORTED)" % P("rp:Rev.22.8:0")],
    old="sliced from Rev_rp.txt and Rev_sbl.txt (EXTRACTED). pmarks_Rev.json records an RP pilcrow at 22:8",
    new="sliced from Rev_rp.txt and Rev_sbl.txt (EXTRACTED as to the bytes; the person label INFERRED, and the layer's parses of rp:Rev.22.8:9, :11 and :12, A:REV.csv, are REPORTED as first person singular). pmarks_Rev.json records an RP pilcrow at 22:8")

f10 = finding("W10-007", "device_notes", "CONCERN", "tier",
    ["§8 rule 3: the label third-person is INFERRED; the sentence is tagged EXTRACTED",
     "layer: rp:Rev.22.14:2 %s (A:REV.csv, REPORTED), a participle, which carries no person; the label is the reader's (UNAVAILABLE from the layer)" % P("rp:Rev.22.14:2")],
    old="a third-person beatitude with no speech formula before it, sliced from Rev_rp.txt (EXTRACTED)",
    new="a third-person beatitude with no speech formula before it, sliced from Rev_rp.txt (EXTRACTED as to the bytes; the person label INFERRED, the layer parsing rp:Rev.22.14:2 as a participle with no person, A:REV.csv, REPORTED)")

f11 = finding("W10-008", "device_notes", "CONCERN", "tier",
    ["§8 rule 3: the label first-person is INFERRED; the sentence is tagged EXTRACTED",
     "layer: rp:Rev.22.16:0 %s and rp:Rev.22.16:2 %s (A:REV.csv, REPORTED) agree with the label" % (P("rp:Rev.22.16:0"), P("rp:Rev.22.16:2")),
     "the same pattern stands in this row's boundary_evidence_refs entries for rp:Rev.22.16 and rp:Rev.22.18 (first-person ... (EXTRACTED)) and in device_notes 'third-person imperatives with no named speaker, sliced from Rev_rp.txt (EXTRACTED)'"],
    old="a first-person self-naming sliced from Rev_rp.txt (EXTRACTED)",
    new="a first-person self-naming sliced from Rev_rp.txt (EXTRACTED as to the bytes; the person label INFERRED, and the layer's parse of rp:Rev.22.16:0, A:REV.csv, is REPORTED as first person nominative singular)")

f12 = finding("W10-009", "device_notes", "CONCERN", "tier",
    ["§8 rule 3: the label first-person is INFERRED; the sentence is tagged EXTRACTED",
     "layer: rp:Rev.22.18:0 %s and rp:Rev.22.18:1 %s (A:REV.csv, REPORTED) agree with the label" % (P("rp:Rev.22.18:0"), P("rp:Rev.22.18:1")),
     "the same pattern stands in boundary_rationale ('a first-person verb of testimony addressed to the hearers, sliced from Rev_rp.txt (EXTRACTED)') and in the boundary_evidence_refs entry for rp:Rev.22.18"],
    old="a first-person verb with no name, sliced from Rev_rp.txt (EXTRACTED)",
    new="a first-person verb with no name, sliced from Rev_rp.txt (EXTRACTED as to the bytes; the person label INFERRED, and the layer's parse of rp:Rev.22.18:0, A:REV.csv, is REPORTED as first person singular)")

old13 = "where SBLGNT prints μετὰ ⸀πάντων (sbl:Rev.22.21), sliced from Rev_rp.txt and Rev_sbl.txt (EXTRACTED)"
assert Q("sbl", 22, 21, 5, 7) in old13
f13 = finding("W10-010", "boundary_rationale", "CONCERN", "tier",
    ["§8 rule 3: the label third person is INFERRED; the sentence is tagged EXTRACTED",
     "Rev_rp.txt Rev.22.21 prints no finite verb, and no token of rp:Rev.22.21 has a verb parse in the layer (MEASURED, s08_build.py), so the layer has nothing on person here (UNAVAILABLE)"],
    old=old13,
    new=old13.replace("(EXTRACTED)", "(EXTRACTED as to the bytes; the person label INFERRED: the verse prints no finite verb)"))

# ---------- end review ----------
def dec(t):
    v = (words[t].get("parse_decoded") or {}).get("value") or {}
    return "/".join(str(v.get(k)) for k in ("case", "gender", "number"))
ER = []
for rid, toks in (("W10-002", ["rp:Rev.21.15:8"]), ("W10-009", ["rp:Rev.22.19:29", "rp:Rev.22.19:30"])):
    for t in toks:
        tw = words[t]["twin"]["value"]
        ER.append({"rule": "parse_disagreement", "row_id": rid, "tokens": [t, tw], "layer_rows": [t, tw],
                   "what": "identical form; RP parse %s decoded %s (A:REV.csv / C:TEGMC, REPORTED) against SBLGNT parse %s decoded %s (B:87-Re-morphgnt.txt / F:morphgnt_sblgnt_README, REPORTED): the two editions disagree in gender; neither is chosen, and the row rests no claim on the token" % (P(t), dec(t), P(tw), dec(tw))})

# ---------- rows_checked ----------
S = {}
def steps(rid, s1, s2, s3, s4, s5, s6, s7, s8):
    S[rid] = [{"step": "1 splices", "result": s1}, {"step": "2 witness differences (§8 rule 10; C6)", "result": s2},
              {"step": "3 numbering and the standing clause (§8 rules 1, 11; C5, C10)", "result": s3},
              {"step": "4 the seam in Greek, from both sides", "result": s4}, {"step": "5 marks in both directions (§8 rule 9; C8)", "result": s5},
              {"step": "6 the versional face (§8 rules 10, 13)", "result": s6}, {"step": "7 tiers on Greek claims (§8 rule 3; C9)", "result": s7},
              {"step": "8 layer re-check (F-03)", "result": s8}]
col = json.load(open(WK + r"\collation.json", encoding="utf-8"))
ncol = {}
for x in col: ncol[x[0]] = ncol.get(x[0], 0) + 1
NUM = "span on the WEB face at offset zero; every token rp: or sbl: inside 21:8-22:21; no web: or rp: token at 12:18; the part touches neither 12:17 nor 13:1, so rule 11 does not apply (s04_check.py; citation_sweep.py GREEN, zone_ref_warns 0)"
VERS = "rev_web_departures.v1.json lists no departure in 21:9-22:21 (its only chapter 21-22 ref is Rev.21.7, outside the part; s03_probe.py); the row quotes no WEB words and offers no WEB feature as Greek evidence"
steps("W10-001", "%d Greek runs, each an exact substring of its cited verse (s04_check.py)" % ncol["W10-001"],
 "signs 21:9 21:10 21:12 21:13 21:14 and differences 21:9 21:10 21:12 21:13 21:14 listed as in pmarks_Rev.json; the one RP quotation not contiguous in SBLGNT, at 21:9 (the nouns' order), is disclosed with SBLGNT's signed wording; the onset words collate in both witnesses (s04_check.py C6)",
 NUM,
 "onset: 21:8 ends " + Q("rp", 21, 8, -6) + " (a speech's last clause) and 21:9 opens " + Q("rp", 21, 9, 0, 7) + ", a new subject with the invitation formula: the Greek bears the seam. close: 21:14 ends a genitive chain; 21:15 opens " + Q("rp", 21, 15, 0, 3) + ", the same participant under a new verb: the Greek is weak to neutral, as the row says",
 "RP start at 21:9 (first verse) claimed and recorded; no RP start at 21:10-21:14 and none at 21:15, both as the row says; no mid-verse pilcrow in span (pmarks_Rev.json; check_marks.py GREEN)",
 VERS,
 "the agreement claim of strongest_rejected_alternative is INFERRED; the 12-word run is MEASURED and my s04_check.py measures 12 on RP for 21:9/17:1",
 "1 claim re-checked; it holds")
steps("W10-002", "%d Greek runs, all exact (s04_check.py)" % ncol["W10-002"],
 "signs 21:16 21:18 21:19 and differences 21:16-21:21 listed; RP quotations at 21:16, 21:17 and 21:21 are contiguous in SBLGNT and meet no sign (s04_check.py C6), so no SBLGNT wording is owed",
 NUM,
 "onset as W10-001's close. close: 21:21 ends a verbless clause on the street; 21:22 opens " + Q("rp", 21, 22, 0, 4) + ", a first-person verb (layer V-2AAI-1S) under negation: the Greek bears a weak seam",
 "no RP start at 21:15, 21:16-21:21 or 21:22, as the row says; no mid-verse pilcrow (pmarks_Rev.json)",
 VERS,
 "the purpose-clause and person labels are tagged INFERRED; the observed_substrate_signals denial of a family at 21:22 is contradicted by the inventory (finding %s)" % f1,
 "4 claims re-checked; all hold; one parse disagreement in the part's verse 21:15 goes to end_review")
steps("W10-003", "%d Greek runs, all exact" % ncol["W10-003"],
 "signs 21:24 21:27 and differences 21:24 21:27 listed; the RP quotation at 21:27 is contiguous in SBLGNT with no sign; the 22:5 quotation of strongest_rejected_alternative is not contiguous in SBLGNT and the SBLGNT wording is disclosed (s04_check.py C6)",
 NUM,
 "onset as W10-002's close. close: 21:27 ends an exceptive clause; 22:1 opens " + Q("rp", 22, 1, 0, 3) + ", the guide's verb repeated from 21:10: the Greek bears the seam",
 "no RP start at 21:22-21:27 or at 22:1, as the row says (pmarks_Rev.json)",
 VERS,
 "the 2-verse count of the showing verb's form and the 3-word run 22:5/21:25 are MEASURED and my script measures the same; the edge denial wording is finding %s" % f3,
 "2 claims re-checked; both hold")
steps("W10-004", "%d Greek runs, all exact" % ncol["W10-004"],
 "signs 22:1 22:2 22:5 and differences 22:1 22:2 22:5 listed; the RP quotation " + Q("rp", 22, 6, 0, 3) + " at 22:6 is not contiguous in SBLGNT and SBLGNT's signed wording is disclosed; quotations at 22:1, 22:3 and 22:5 meet no sign",
 NUM,
 "onset as W10-003's close. close: 22:5 ends a future clause with " + Q("rp", 22, 5, -5) + "; 22:6 opens a speech formula, " + Q("rp", 22, 6, 0, 3) + " (SBLGNT " + Q("sbl", 22, 6, 0, 3) + "): the Greek bears a seam whose verb differs between the witnesses",
 "no RP start at 22:1-22:5; RP start at 22:6, the verse after, disclosed (pmarks_Rev.json)",
 VERS,
 "the 13-word run 22:9/19:10 and the 9-word run 22:6/1:1 are MEASURED and my script measures 13 and 9; the 'only' sentence on the verb is finding %s" % f2,
 "3 claims re-checked; one conflicts (finding %s)" % f2)
steps("W10-005", "%d Greek runs, all exact" % ncol["W10-005"],
 "sign 22:6 and difference 22:6 listed; the RP quotation at 22:6 is disclosed with SBLGNT's wording; the speaker sentence leaning on the 22:6/22:9 identity does not say it is RP's (finding %s)" % f4,
 NUM,
 "onset as W10-004's close. close: 22:7 ends the beatitude " + Q("rp", 22, 7, 4, 7) + "; 22:8 opens " + Q("rp", 22, 8, 0, 2) + ", a crasis self-naming at the verse head: the Greek bears the seam",
 "RP start at 22:6 (first verse) and at 22:8 (verse after) disclosed; no start at 22:7 (pmarks_Rev.json)",
 VERS,
 "speakers written contested with INFERRED; the 4-verse count of the coming saying is MEASURED and my script measures 3:11 22:7 22:12 22:20; the §5 rival is mis-reported (finding %s)" % f6,
 "3 claims re-checked; all hold")
steps("W10-006", "%d Greek runs, all exact" % ncol["W10-006"],
 "no sign verse in span, as the row says; difference 22:8 listed; the RP quotation at 22:8 is disclosed with SBLGNT's wording (s04_check.py C6)",
 NUM,
 "onset as W10-005's close. close: 22:9 ends " + Q("rp", 22, 9, -3) + ", an imperative (layer V-AAM-2S); 22:10 opens " + Q("rp", 22, 10, 0, 3) + ", the 22:9 formula again in both witnesses with no named subject: the Greek is neutral at this seam, which the row grades C",
 "RP start at 22:8 and at 22:10 (verse after) disclosed; none at 22:9 (pmarks_Rev.json)",
 VERS,
 "person labels carried under EXTRACTED (finding %s); the 'formula of 22:6' identity is RP-only (finding %s)" % (f9, f5),
 "4 claims re-checked; all hold")
steps("W10-007", "%d Greek runs, all exact" % ncol["W10-007"],
 "signs 22:11-22:14 and differences 22:12 22:14 listed; the RP quotations at 22:14 are disclosed with SBLGNT's signed wording; 22:12's quotation meets no sign",
 NUM,
 "onset as W10-006's close. close: 22:15 ends a list; 22:16 opens " + Q("rp", 22, 16, 0, 2) + " with no connective, a first-person self-naming (layer P-1NS, N-NSM): the Greek bears the seam",
 "RP start at 22:10 and at 22:16 (verse after) disclosed; none at 22:11-22:15, as the row says of 22:12 (pmarks_Rev.json)",
 VERS,
 "the third-person beatitude label carried under EXTRACTED (finding %s)" % f10,
 "4 claims re-checked; three hold, one is UNAVAILABLE from the layer")
steps("W10-008", "%d Greek runs, all exact" % ncol["W10-008"],
 "no sign and no difference verse in span, as the row says (pmarks_Rev.json)",
 NUM,
 "onset as W10-007's close. close: 22:17 ends " + Q("rp", 22, 17, -6) + "; 22:18 opens " + Q("rp", 22, 18, 0, 2) + " with no connective, a first-person verb (layer V-PAI-1S): the Greek bears the seam",
 "RP start at 22:16, interior RP start at 22:17 and RP start at 22:18 (verse after) all disclosed (pmarks_Rev.json)",
 VERS,
 "person labels carried under EXTRACTED (finding %s); the 'no family at 22:16' wording (finding %s)" % (f11, f7),
 "5 claims re-checked; all hold")
steps("W10-009", "%d Greek runs, all exact" % ncol["W10-009"],
 "signs and differences 22:18 22:19 22:20 listed; the RP quotation at 22:20 is not contiguous in SBLGNT and SBLGNT's signed wording is disclosed; quotations at 22:18 and 22:19 meet no sign",
 NUM,
 "onset as W10-008's close. close: 22:20 ends the vocative " + Q("rp", 22, 20, -2) + " (SBLGNT " + Q("sbl", 22, 20, -3) + "); 22:21 opens " + Q("rp", 22, 21, 0, 2) + " with no connective, a nominal benediction: the Greek bears the seam",
 "RP start at 22:18, interior RP start at 22:20 and RP start at 22:21 (verse after) disclosed (pmarks_Rev.json); the WEB mid-verse paragraph at 22:20 is not claimed, and nothing conflates the types",
 VERS,
 "the stem count in 22:16 22:18 22:20 is MEASURED and my script measures the same; person labels under EXTRACTED (finding %s)" % f12,
 "4 claims re-checked; all hold; parse disagreements at 22:19 go to end_review")
steps("W10-010", "%d Greek runs, all exact" % ncol["W10-010"],
 "sign 22:21 and difference 22:21 listed; RP quotations at 22:20 and 22:21 are disclosed with SBLGNT's signed wording",
 NUM + "; chapter 22 has 21 verses in LAST_VERSE, GREEK_LAST_VERSE and SBL_LAST_VERSE (s04_check.py), as the row says",
 "onset as W10-009's close; close: the end of the book in all three witnesses",
 "RP start at 22:21 disclosed; no verse follows (pmarks_Rev.json)",
 VERS,
 "the third-person label carried under EXTRACTED (finding %s); speaker John rests on no Greek signal of 22:21 (finding %s)" % (f13, f8),
 "1 claim re-checked; UNAVAILABLE from the layer")

# ---------- layer records ----------
L = {}
L["W10-001"] = [rec("W10-001", "strongest_rejected_alternative", "a participle I read as agreeing with the city of 21:10",
    ["rp:Rev.21.11:0", "sbl:Rev.21.11:0", "rp:Rev.21.10:14", "sbl:Rev.21.10:14"],
    [LR("rp:Rev.21.11:0"), LR("sbl:Rev.21.11:0"), LR("rp:Rev.21.10:14"), LR("sbl:Rev.21.10:14")], "HOLDS")]
L["W10-002"] = [
 rec("W10-002", "boundary_rationale", "gives him a new object with a purpose clause", ["rp:Rev.21.15:10", "sbl:Rev.21.15:10"], [LR("rp:Rev.21.15:10"), LR("sbl:Rev.21.15:10")], "HOLDS"),
 rec("W10-002", "boundary_rationale", "taking up ἐλάλησεν μετ’ ἐμοῦ", ["rp:Rev.21.15:2", "rp:Rev.21.9:19"], [LR("rp:Rev.21.15:2", "lemma"), LR("rp:Rev.21.9:19", "lemma"), lemrow("G2980", 12)], "HOLDS"),
 rec("W10-002", "boundary_rationale", "a first-person verb of seeing that I read as negated", ["rp:Rev.21.22:3", "sbl:Rev.21.22:3"], [LR("rp:Rev.21.22:3"), LR("sbl:Rev.21.22:3")], "HOLDS"),
 rec("W10-002", "device_notes", "The stem of seventh in 21:20 counts a foundation stone", ["rp:Rev.21.20:7"], [LR("rp:Rev.21.20:7", "lemma"), lemrow("G1442", 5)], "HOLDS")]
L["W10-003"] = [
 rec("W10-003", "boundary_rationale", "a first-person verb of seeing that I read as negated", ["rp:Rev.21.22:3", "sbl:Rev.21.22:3"], [LR("rp:Rev.21.22:3"), LR("sbl:Rev.21.22:3")], "HOLDS"),
 rec("W10-003", "boundary_rationale", "the showing verb of the guide", ["rp:Rev.22.1:1", "rp:Rev.21.10:11"], [LR("rp:Rev.22.1:1", "lemma"), LR("rp:Rev.21.10:11", "lemma"), lemrow("G1166", 8)], "HOLDS")]
L["W10-004"] = [
 rec("W10-004", "boundary_rationale", "a verb that RP prints only at 21:10 and 22:1", ["rp:Rev.22.1:1", "rp:Rev.21.10:11", "rp:Rev.22.8:20"], [LR("rp:Rev.22.8:20", "lemma"), lemrow("G1166", 8)], "CONFLICTS", f2),
 rec("W10-004", "strongest_rejected_alternative", "with the showing participle", ["rp:Rev.22.8:20", "sbl:Rev.22.8:20"], [LR("rp:Rev.22.8:20"), LR("sbl:Rev.22.8:20"), LR("rp:Rev.22.8:20", "lemma")], "HOLDS"),
 rec("W10-004", "boundary_rationale", "a duration phrase in a prediction", ["rp:Rev.22.5:20", "sbl:Rev.22.5:22"], [LR("rp:Rev.22.5:20"), LR("sbl:Rev.22.5:22")], "HOLDS")]
L["W10-005"] = [
 rec("W10-005", "device_notes", "names no subject", ["rp:Rev.22.6:1", "sbl:Rev.22.6:1"], [LR("rp:Rev.22.6:1"), LR("sbl:Rev.22.6:1"), LR("sbl:Rev.22.6:1", "lemma")], "HOLDS"),
 rec("W10-005", "device_notes", "in the third person", ["rp:Rev.22.6:17", "sbl:Rev.22.6:18"], [LR("rp:Rev.22.6:17"), LR("sbl:Rev.22.6:18")], "HOLDS"),
 rec("W10-005", "boundary_rationale", "a change of person inside a speech that goes on ends nothing by itself", ["rp:Rev.22.7:2", "sbl:Rev.22.7:2"], [LR("rp:Rev.22.7:2"), LR("sbl:Rev.22.7:2")], "HOLDS")]
L["W10-006"] = [
 rec("W10-006", "boundary_rationale", "the seer narrates in the first person", ["rp:Rev.22.8:9", "rp:Rev.22.8:11", "rp:Rev.22.8:12"], [LR("rp:Rev.22.8:9"), LR("rp:Rev.22.8:11"), LR("rp:Rev.22.8:12")], "HOLDS", f9),
 rec("W10-006", "boundary_evidence_refs", "the other form of the verb of falling", ["rp:Rev.22.8:12", "sbl:Rev.22.8:12"], [LR("rp:Rev.22.8:12", "lemma"), LR("sbl:Rev.22.8:12", "lemma"), LR("sbl:Rev.22.8:12")], "HOLDS"),
 rec("W10-006", "boundary_rationale", "ended by the imperative", ["rp:Rev.22.9:24", "sbl:Rev.22.9:24"], [LR("rp:Rev.22.9:24"), LR("sbl:Rev.22.9:24")], "HOLDS"),
 rec("W10-006", "device_notes", "a first-person self-naming", ["rp:Rev.22.8:0", "sbl:Rev.22.8:0"], [LR("rp:Rev.22.8:0"), LR("sbl:Rev.22.8:0")], "HOLDS", f9)]
L["W10-007"] = [
 rec("W10-007", "boundary_rationale", "22:11 carries four third-person imperatives", ["rp:Rev.22.11:2", "rp:Rev.22.11:7", "rp:Rev.22.11:13", "rp:Rev.22.11:18"], [LR("rp:Rev.22.11:2"), LR("rp:Rev.22.11:7"), LR("rp:Rev.22.11:13"), LR("rp:Rev.22.11:18"), LR("sbl:Rev.22.11:2"), LR("sbl:Rev.22.11:7"), LR("sbl:Rev.22.11:13"), LR("sbl:Rev.22.11:18")], "HOLDS"),
 rec("W10-007", "boundary_rationale", "a new command", ["rp:Rev.22.10:4", "sbl:Rev.22.10:4"], [LR("rp:Rev.22.10:4"), LR("sbl:Rev.22.10:4")], "HOLDS"),
 rec("W10-007", "boundary_rationale", "turns to a plural addressee", ["rp:Rev.22.16:7", "sbl:Rev.22.16:7"], [LR("rp:Rev.22.16:7"), LR("sbl:Rev.22.16:7")], "HOLDS"),
 rec("W10-007", "device_notes", "a third-person beatitude", ["rp:Rev.22.14:2"], [LR("rp:Rev.22.14:2")], "UNAVAILABLE", f10)]
L["W10-008"] = [
 rec("W10-008", "boundary_rationale", "the first-person self-naming", ["rp:Rev.22.16:0", "rp:Rev.22.16:1", "rp:Rev.22.16:2"], [LR("rp:Rev.22.16:0"), LR("rp:Rev.22.16:1"), LR("rp:Rev.22.16:2"), LR("sbl:Rev.22.16:2")], "HOLDS", f11),
 rec("W10-008", "boundary_rationale", "addresses a plural", ["rp:Rev.22.16:7", "sbl:Rev.22.16:7"], [LR("rp:Rev.22.16:7"), LR("sbl:Rev.22.16:7")], "HOLDS"),
 rec("W10-008", "boundary_rationale", "brings new speakers with a speech verb", ["rp:Rev.22.17:6", "sbl:Rev.22.17:6"], [LR("rp:Rev.22.17:6"), LR("sbl:Rev.22.17:6")], "HOLDS"),
 rec("W10-008", "device_notes", "third-person imperatives with no named speaker", ["rp:Rev.22.17:11", "rp:Rev.22.17:16", "rp:Rev.22.17:19"], [LR("rp:Rev.22.17:11"), LR("rp:Rev.22.17:16"), LR("rp:Rev.22.17:19"), LR("sbl:Rev.22.17:11"), LR("sbl:Rev.22.17:16"), LR("sbl:Rev.22.17:19")], "HOLDS", f11),
 rec("W10-008", "boundary_rationale", "a first-person verb of testimony with its pronoun", ["rp:Rev.22.18:0", "rp:Rev.22.18:1"], [LR("rp:Rev.22.18:0"), LR("rp:Rev.22.18:1"), LR("sbl:Rev.22.18:0")], "HOLDS")]
L["W10-009"] = [
 rec("W10-009", "boundary_rationale", "a first-person verb of testimony addressed to the hearers", ["rp:Rev.22.18:0", "sbl:Rev.22.18:0"], [LR("rp:Rev.22.18:0"), LR("sbl:Rev.22.18:0")], "HOLDS", f12),
 rec("W10-009", "boundary_rationale", "22:19 continues the conditional of 22:18", ["rp:Rev.22.18:14", "rp:Rev.22.19:3"], [LR("rp:Rev.22.18:14"), LR("rp:Rev.22.19:3"), LR("sbl:Rev.22.18:14"), LR("sbl:Rev.22.19:3")], "HOLDS"),
 rec("W10-009", "boundary_rationale", "whose participle takes up the verb of 22:18", ["rp:Rev.22.20:0", "rp:Rev.22.20:2", "rp:Rev.22.18:0"], [LR("rp:Rev.22.20:0"), LR("rp:Rev.22.20:2"), LR("rp:Rev.22.20:2", "lemma"), LR("rp:Rev.22.18:0", "lemma"), lemrow("G3140", 4)], "HOLDS"),
 rec("W10-009", "device_notes", "answered by a vocative that names Jesus", ["rp:Rev.22.20:10", "rp:Rev.22.20:11", "sbl:Rev.22.20:9", "sbl:Rev.22.20:10"], [LR("rp:Rev.22.20:10"), LR("rp:Rev.22.20:11"), LR("sbl:Rev.22.20:9"), LR("sbl:Rev.22.20:10")], "HOLDS")]
L["W10-010"] = [rec("W10-010", "boundary_rationale", "a benediction in the third person", sorted(v2221, key=lambda k: int(k.rsplit(":", 1)[1])), [LR(sorted(v2221)[0])], "UNAVAILABLE", f13)]
# sanity: every token exists
for rid, recs in L.items():
    for r in recs:
        for t in r["tokens"]: assert t in words, t

# ---------- save as you go ----------
open(WK + r"\items.jsonl", "w", encoding="utf-8", newline="\n").close()
order = ["W10-%03d" % i for i in range(1, 11)]
for n, rid in enumerate(order, 1):
    item = {"reviewer_id": "L2O", "execution_id": "rev_review_l2o_w10_a1#e1", "row_id": rid, "checks": S[rid], "layer_recheck": L[rid],
            "findings": [f for f in F if f["row_id"] == rid], "rows_sha256": "a0fb94f416379eb48cf863f73552ec54e6cb1d94fa4bd65ab0bedef72f95e573", "accepted": False}
    with open(WK + r"\items.jsonl", "a", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(item, ensure_ascii=False) + "\n")
    nxt = order[n] if n < len(order) else "DONE"
    open(WK + r"\cursor.json", "w", encoding="utf-8", newline="\n").write(json.dumps({"next": nxt, "saved": n}))

# ---------- deliverable ----------
by = {"byte": 0, "row": 0, "tier": 0, "wording": 0}
for f in F: by[f["tier"]] += 1
D = {"attempt_id": "rev_review_l2o_w10_a1", "execution_id": "rev_review_l2o_w10_a1#e1", "book": "Rev", "lane": "L2O", "part": "W10",
 "model_ordered": "claude-opus-5-5",
 "rows_file": {"path": "Rev/writer_landed/W10/W10_rows.jsonl", "sha256": "a0fb94f416379eb48cf863f73552ec54e6cb1d94fa4bd65ab0bedef72f95e573"},
 "rows_reviewed": order, "findings": F,
 "rows_checked": [{"row_id": rid, "checks": S[rid], "layer_recheck": L[rid]} for rid in order],
 "target_answers": [
  {"target": "21:1-22:5 new creation and city; 22:6-21 epilogue speaker frames", "rows": order, "follows_disposition": False,
   "evidence": ["P36 21:9-22:5 holds W10-001..W10-004, P37 22:6-22:9 holds W10-005..W10-006, P38 22:10-22:21 holds W10-007..W10-010; no row straddles 22:5/22:6 or 22:9/22:10 (check_tiling.py GREEN; _validate_writer_part_rev.py GREEN)",
    "every row in 22:6-22:21 names its speakers from the closed list with a quoted RP signal that collates byte-exact (s04_check.py: 163 runs, 0 misses)",
    "the exception: W10-010 names John at 22:21 on a grace formula that carries no Greek speaker signal (finding %s); and the 22:6/22:9 formula identity used by W10-005 and W10-006 holds in RP only (findings %s, %s)" % (f8, f4, f5),
    "low is held at 22:6-22:7 (W10-005 low) and 22:18-22:19 (W10-009 low), as the disposition expects"]},
  {"target": "hymns as unit closers at every candidate seam; the four 'in the Spirit' markers", "rows": ["W10-001"], "follows_disposition": True,
   "evidence": ["EN_PNEUMATI at 21:10 only in this part (rev_device_inventory.json en_pneumati, MEASURED by s04_check.py); 21:10 is not P36's first verse (21:9 is); W10-001 holds it one verse inside and says it corroborates and opens nothing",
    "no row of W10 is typed hymn, and no hymn of the strategy's list opens a row here"]},
  {"target": "Majority-text vs NA28 readings disclosed at every affected row", "rows": ["W10-007"], "follows_disposition": True,
   "evidence": ["22:14: W10-007 quotes RP " + Q("rp", 22, 14, 0, 6) + " and discloses SBLGNT " + Q("sbl", 22, 14, 0, 6) + " with its signs, and argues nothing from either (s04_check.py C6: NOT_CONTIGUOUS_IN_SBL, disclosed)",
    "no other of the five §3 verses (1:5, 13:18, 15:3, 21:3) lies in W10; no Nestle-Aland reading is cited as staged"]}],
 "tool_runs": [
  {"tool": "s01_pins.py (own)", "args": "hash 26 pins; copy rows to work", "rc": 0, "result": "26 of 26 matched; copy sha256 a0fb94f4...e573"},
  {"tool": "s04_check.py (own; imports rev_lib)", "args": "collation, marks, C6, measurements, devices", "rc": 0, "result": "163 Greek runs, 0 not exact in cited verse; marks and sign/difference sets per row computed; 11 non-contiguous RP quotes all disclosed; runs 12/13/9/3; form in 2 verses, stem in 8"},
  {"tool": "s05_layer.py, s06_compact.py, s07_report.py (own)", "args": "word-study extract by script; strategy and inventory lookups", "rc": 0, "result": "45 RP word rows and twins read; 3 parse disagreements in the part; 0 K_AS_LEMMA_UNNUMBERED lemma rows"},
  {"tool": "run_validator_suite.py", "args": "work/W10_rows.jsonl", "rc": 0, "result": "hard_status GREEN; dead_members []; triage_flags 385 (refs_mirror FLAGS 15, universals FLAGS 19, register FLAGS 366); citation_sweep GREEN; normalize ok=175 fixed=0 defects=0"},
  {"tool": "check_tiling.py", "args": "work/W10_rows.jsonl --range Rev.21.9-Rev.22.21", "rc": 0, "result": "GREEN; 40 of 40 verses; 10 rows"},
  {"tool": "citation_sweep.py", "args": "work/W10_rows.jsonl", "rc": 0, "result": "GREEN; problems 0; sbl_sigla_stripped 0; zone_ref_warns 0"},
  {"tool": "check_marks.py", "args": "work/W10_rows.jsonl", "rc": 0, "result": "GREEN; flags 0; warns 0"},
  {"tool": "_validate_writer_part_rev.py", "args": "work/W10_rows.jsonl --part W10", "rc": 0, "result": "GREEN; tiling EXACT; problems 0"},
  {"tool": "s08_build.py (own)", "args": "build items, cursor and deliverable; final collation", "rc": 0, "result": "see greek_collation"}],
 "greek_collation": None,
 "end_review": ER,
 "summary": {"defects": sum(1 for f in F if f["kind"] == "DEFECT"), "concerns": sum(1 for f in F if f["kind"] == "CONCERN"), "by_tier": by},
 "unresolved_uncertainty": [
  {"what": "the writer's w10_measure.py is not pinned to this lane", "why_it_matters": "its MEASURED figures were re-measured here by s04_check.py and agree (12, 13, 9, 3, 2, 4 and the 22:16/22:18/22:20 stem); the script itself is unseen"},
  {"what": "385 triage flags of the suite (register 366, universals 19, refs_mirror 15) were not adjudicated one by one", "why_it_matters": "they are flags, not HARD; a sample shows governance file names and quantifier words, but an unread flag is not a clean row"},
  {"what": "the person-label tier pattern (labels under EXTRACTED) stands in more sentences than the five findings correct", "why_it_matters": "each finding names its siblings; one sweep would settle the pattern across the part"}],
 "e19_selfreport": "I ran no listing and no glob: every Read, Grep and script opened one exact file path named in the brief or written by me in OUT\\work; no call named a directory as its path.",
 "limit": "one lens; candidate-only, non-authorizing research review"}

GREEKRUN = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF⸀⸁⸂⸃⸄⸅][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F⸀⸁⸂⸃⸄⸅’ʼ,.·;]*(?:[ ][\u0370-\u03FF\u1F00-\u1FFF⸀⸁⸂⸃⸄⸅][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F⸀⸁⸂⸃⸄⸅’ʼ,.·;]*)*")
def allstr(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for v in x.values(): yield from allstr(v)
    elif isinstance(x, list):
        for v in x: yield from allstr(v)
runs = set()
for s in allstr(D):
    for m in GREEKRUN.finditer(s):
        r = m.group(0).rstrip(",.·;")
        if any(0x370 <= ord(c) <= 0x3FF or 0x1F00 <= ord(c) <= 0x1FFF for c in r): runs.add(r)
miss = [r for r in runs if not any(r in t for t in RP.values()) and not any(r in t for t in SBL.values())]
D["greek_collation"] = {"strings_checked": len(runs), "all_found": not miss,
    "method": "s08_build.py: every distinct Greek-script run in the finished deliverable tested as an exact byte substring of a verse of Rev_rp.txt or Rev_sbl.txt (signs kept); new Greek was sliced by whole words from the cited verse; the row quotations were collated against their cited verses by s04_check.py (163 runs, 0 misses)"}
print("greek runs", len(runs), "missing", miss)
assert not miss
txt = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in txt
open(OUT + r"\lens_L2O_W10.json", "w", encoding="utf-8", newline="\n").write(txt)
print("findings", len(F), D["summary"])
print("sha256", hashlib.sha256(txt.encode("utf-8")).hexdigest())
