import json, os, re, sys, hashlib, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W6"
W = os.path.join(OUT, "work")
def P(rel): return os.path.join(SP, rel)
mode = sys.argv[1]
spec = importlib.util.spec_from_file_location("rev_lib", P(r"Rev\tools\rev_lib.py"))
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
def load(name):
    d = {}
    for l in open(P("Rev\\" + name), encoding="utf-8"):
        ref, _, t = l.rstrip("\n").partition("\t")
        if ref.startswith("Rev."): d[ref] = t
    return d
WIT = {"rp": load("Rev_rp.txt"), "sbl": load("Rev_sbl.txt")}
rows = {}
for l in open(os.path.join(W, "W6_rows.jsonl"), encoding="utf-8"):
    if l.strip():
        r = json.loads(l); rows[r["decision_id"]] = r
words = {}; lem = {}
with open(P(r"Rev\review\extracts\W6_word_study.v1.jsonl"), encoding="utf-8") as f:
    for i, l in enumerate(f):
        if i == 0: continue
        o = json.loads(l)
        if "id" in o: words[o["id"]] = o
        else: lem[o["key"]] = o
def WS(face, ref, i, j):
    v = WIT[face][ref]; s = " ".join(v.split()[i:j + 1]).rstrip(",.·;")
    assert s and s in v, (face, ref, i, j)
    return s
def cut(rid, field, pre, post, idx=None):
    s = rows[rid][field] if idx is None else rows[rid][field][idx]
    i = s.index(pre); j = s.index(post, i + len(pre)) + len(post)
    return s[i:j]
def lr(row, field):
    if row in words:
        o = words[row][field]
        return {"row": row, "field": field, "tier": o.get("tier"), "src": o.get("src", o.get("rule", o.get("why")))}
    e = lem[row]["lexicon"][field][0]
    return {"row": row, "field": "lexicon." + field + "[0] (key " + e["key"] + ")", "tier": e["tier"], "src": e["src"]}
def gloss(key):
    return lem[key]["lexicon"]["tbesg"][0]["text"].split("\t")[6]
def rec(rid, field, text, tokens, lrs, verdict, fid=None):
    src = rows[rid][field]
    if isinstance(src, list): assert text in src, (rid, field, text[:40])
    else: assert text in src, (rid, field, text[:40])
    return {"claim": {"field": field, "text": text}, "tokens": tokens, "layer_rows": [lr(a, b) for a, b in lrs], "verdict": verdict, "finding_id": fid}
PD = "parse_decoded"; LM = "lemma"
# ---------------- findings
TAIL = " as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)."
n14 = WS("rp", "Rev.11.14", 0, 4); t14 = WS("rp", "Rev.11.14", 10, 11)
F = []
F.append({"id": "L2-W6-001", "row_id": "W6-001", "field": "boundary_rationale", "kind": "DEFECT", "tier": "byte",
 "evidence": ["Rev_rp.txt Rev.11.14: the quoted notice '%s' stands at character offset 0 of the verse (61 characters long); the verse ends on '%s' (s3_check.py greek: '11.14 offset of notice 0 len 61'). The row says the verse 'ends on the notice'." % (n14, t14),
   "The same position claim stands in boundary_evidence_refs[1] ('closes the verse before'); book_strategy_Rev.md section 5 row P20 says 'near: WOE_DEPARTED at 11:14' without a position."],
 "exact_correction": {"field": "boundary_rationale", "old": "The verse before it ends on the notice", "new": "The verse before it opens with the notice"}})
F.append({"id": "L2-W6-002", "row_id": "W6-003", "field": "device_notes", "kind": "CONCERN", "tier": "wording",
 "evidence": ["book_strategy_Rev.md section 5 series register (copied in the brief): 'Woes: announced at 8:13; notices of passing (WOE_DEPARTED) at 9:12 and 11:14.' The row reports the register as listing 'woe notices at 8:13, 9:12 and 11:14' under EXTRACTED; rev_device_inventory.json WOE_DEPARTED_PAIRS is [[9,12],[11,14]] (s3_check.py greek)."],
 "exact_correction": {"field": "device_notes", "old": "lists woe notices at 8:13, 9:12 and 11:14", "new": "lists the woes as announced at 8:13, with notices of passing at 9:12 and 11:14"}})
F.append({"id": "L2-W6-003", "row_id": "W6-003", "field": "boundary_rationale", "kind": "CONCERN", "tier": "tier",
 "evidence": ["Section 8 rule 3: a grammatical label (mood, tense, person, case) is the writer's reading of the bytes and is INFERRED. The sentence on Rev.12.8 states 'with one subject' and ends 'as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)'; boundary_evidence_refs[7] says \"RP's singular verb and pronoun\" under EXTRACTED from Rev_rp.txt. The witness files carry bytes, not labels.",
   "The labels themselves hold: layer rows rp:Rev.12.8:2 parse V-AAI-3S and rp:Rev.12.8:6 parse P-DSM, sbl:Rev.12.8:6 parse RP ----GPM- (each REPORTED, never higher); the departure line in device_notes carries the number labels as EXTRACTED from rev_web_departures.v1.json, which is sound."],
 "exact_correction": {"field": "boundary_rationale", "old": "(sbl:Rev.12.8)," + TAIL, "new": "(sbl:Rev.12.8)," + TAIL + " The number of the verb and pronoun and the subject are a reading of those bytes (INFERRED)."}})
F.append({"id": "L2-W6-004", "row_id": "W6-004", "field": "boundary_rationale", "kind": "CONCERN", "tier": "tier",
 "evidence": ["Section 8 rule 3: a person label is INFERRED. The row writes 'in the third person' for the verb of sbl:Rev.12.18 inside a sentence closed 'as Rev_sbl.txt shows (EXTRACTED)'. Rev_sbl.txt Rev.12.18 carries the bytes '%s' and no label." % WS("sbl", "Rev.12.18", 0, 1),
   "The label holds at the layer's tier: sbl:Rev.12.18:1 parse_code V- 3API-S-- and its decode (person 3rd, number singular) are REPORTED (B:87-Re-morphgnt.txt, F:morphgnt_sblgnt_README), below EXTRACTED."],
 "exact_correction": {"field": "boundary_rationale", "old": "(sbl:Rev.12.18), as Rev_sbl.txt shows (EXTRACTED).", "new": "(sbl:Rev.12.18), as Rev_sbl.txt shows (EXTRACTED). The person label is a reading of those bytes (INFERRED)."}})
F.append({"id": "L2-W6-005", "row_id": "W6-005", "field": "boundary_rationale", "kind": "CONCERN", "tier": "tier",
 "evidence": ["Section 8 rule 3: a person label is INFERRED. The row writes 'in the first person' (RP 13:1) and 'in the third person' (sbl:Rev.12.18) inside one sentence closed 'as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)'; boundary_evidence_refs[2] and [3] repeat both labels under EXTRACTED.",
   "The labels hold at the layer's tier: rp:Rev.13.1:1 parse V-API-1S (REPORTED, A:REV.csv; decode C:TEGMC) and sbl:Rev.12.18:1 parse V- 3API-S-- (REPORTED, B:87-Re-morphgnt.txt); the two tokens have no W1 twin."],
 "exact_correction": {"field": "boundary_rationale", "old": "(sbl:Rev.12.18)," + TAIL, "new": "(sbl:Rev.12.18)," + TAIL + " The person labels are a reading of those bytes (INFERRED)."}})
F.append({"id": "L2-W6-006", "row_id": "W6-005", "field": "boundary_rationale", "kind": "CONCERN", "tier": "row",
 "evidence": ["book_strategy_Rev.md section 3, line 113: 'The row holding 13:1 quotes RP for the clause, discloses SBLGNT's wording, person and number (sbl:Rev.12.18), and states that under SBLGNT's reading the subject of the verb is the dragon of 12:17, so that the clause would close the preceding narrative.'",
   "W6-005 (the row holding 13:1) gives the wording and the person; no field of the row names the number of either verb form, and none states the subject under SBLGNT's reading (it says only that whether the clause closes the dragon narrative or opens the vision is left to Fable). Section 8 rule 11, the rule copied to the writers, asks for the third-person verb only and is met; the fuller sentence of section 3 is not.",
   "Layer rows for the number: rp:Rev.13.1:1 decode number Singular and sbl:Rev.12.18:1 decode number singular (each REPORTED)."],
 "exact_correction": {"field": "boundary_rationale", "old": "It never rests on the clause (INFERRED).", "new": "It never rests on the clause (INFERRED). Both verb forms are singular (INFERRED). book_strategy_Rev.md records in §3 that under SBLGNT's reading the subject of the verb is the dragon of 12:17, so that the clause would close the preceding narrative (EXTRACTED)."}})
F.append({"id": "L2-W6-007", "row_id": "W6-005", "field": "boundary_evidence_refs", "kind": "CONCERN", "tier": "row",
 "evidence": ["fx_ruling_fxb.json writer_brief_bindings, F03/F05: 'the rival pairs 12.17/12.18 and 12.18/13.1 are tokened only in an sbl:Rev.12.18 entry (near side of 12.17/12.18 on the row opening 13:1; far side of 12.18/13.1 on the row ending 12:17).'",
   "W6-005 opens 13:1 and its entry [4] reads 'sbl:Rev.12.18 [WARRANT-rival:far] 12.18/13.1 ...', the shape the binding gives to the row ending 12:17 (W6-004 entry [4] carries that same shape, as the binding asks). The shape the binding names for the row opening 13:1, the near side of 12.17/12.18, stands nowhere in W6-005.",
   "run_validator_suite.py on the private copy: role_tokens GREEN, so the tool accepts the entry as written; the mismatch is with the wording of the binding only."],
 "exact_correction": None,
 "no_correction_reason": "Re-tokening the entry to [WARRANT-rival:near] 12.17/12.18 also needs its prose rewritten (the entry and the rival sentence describe a row that opens after the clause), and this lane read only the writer_brief_bindings key of the FXB ruling, so whether the binding fixes one shape per row or lists the permitted shapes is the BOSS's reading to make."})
F.append({"id": "L2-W6-008", "row_id": "W6-006", "field": "boundary_rationale", "kind": "CONCERN", "tier": "tier",
 "evidence": ["Section 8 rule 3: a grammatical label is INFERRED. The row writes 'with a plural relative after the dwellers' inside a sentence closed 'as Rev_rp.txt and Rev_sbl.txt show (EXTRACTED)', 'a passive' in the onset sentence closed (EXTRACTED), and \"RP's plural relative\" in boundary_evidence_refs[8] under EXTRACTED from Rev_rp.txt.",
   "The labels hold at the layer's tier: rp:Rev.13.8:9 parse R-GPM, sbl:Rev.13.8:9 parse RR ----GSM-, rp:Rev.13.5:1 parse V-API-3S (each REPORTED); the departure line in device_notes carries the number label as EXTRACTED from rev_web_departures.v1.json, which is sound."],
 "exact_correction": {"field": "boundary_rationale", "old": "(sbl:Rev.13.8)," + TAIL, "new": "(sbl:Rev.13.8)," + TAIL + " The number labels are a reading of those bytes (INFERRED)."}})
for f in F:
    ec = f["exact_correction"]
    if ec:
        v = rows[f["row_id"]][ec["field"]]
        assert isinstance(v, str) and v.count(ec["old"]) == 1, (f["id"], v.count(ec["old"]) if isinstance(v, str) else "nonstr")
if mode == "patch":
    out = []
    for rid, r in rows.items():
        r2 = dict(r)
        for f in F:
            ec = f["exact_correction"]
            if ec and f["row_id"] == rid: r2[ec["field"]] = r2[ec["field"]].replace(ec["old"], ec["new"])
        out.append(json.dumps(r2, ensure_ascii=False))
    with open(os.path.join(W, "W6_rows_patched.jsonl"), "w", encoding="utf-8", newline="\n") as fh: fh.write("\n".join(out) + "\n")
    print("patched written; corrections applied", sum(1 for f in F if f["exact_correction"]))
    print("slices:", n14, "|", t14, "|", WS("sbl", "Rev.12.18", 0, 1), "|", WS("rp", "Rev.12.12", 9, 14), "|", WS("sbl", "Rev.12.12", 10, 15), "|", WS("rp", "Rev.13.5", 0, 2), "|", WS("rp", "Rev.11.15", 0, 4), "|", WS("rp", "Rev.12.1", 0, 3), "|", WS("rp", "Rev.13.1", 7, 8), "|", WS("rp", "Rev.13.1", 0, 1), "|", WS("rp", "Rev.11.15", 12, 12), "|", WS("sbl", "Rev.11.15", 12, 12))
    for wid in ("rp:Rev.12.1:2", "rp:Rev.12.3:2", "rp:Rev.11.15:12", "sbl:Rev.11.15:12", "rp:Rev.12.12:10", "sbl:Rev.12.12:11", "sbl:Rev.12.12:25", "sbl:Rev.13.2:13", "rp:Rev.13.14:3"):
        o = words[wid]; print(wid, o["token"], o["strongs"].get("value"), o["parse_code"].get("value"), o["lemma"].get("value"), "twin", (o.get("twin") or {}).get("value"), o.get("contested_keys"))
    for key in ("G3173", "G0243", "G1442", "G5088", "G0726", "G5343", "G1377", "G3789", "G2476", "G5602", "G1325", "G4160", "G3708"):
        print(key, lem[key]["headwords"]["value"] if key in lem else "NO ROW", "|", gloss(key) if key in lem else "")
    rep = json.load(open(os.path.join(W, "W6_rows.jsonl.validator_report.json"), encoding="utf-8"))
    print("report keys", list(rep.keys()))
    def walk(o, path, depth=0):
        if isinstance(o, dict):
            for a, b in o.items():
                if isinstance(b, list): print("  ", path + "/" + a, "list", len(b), json.dumps(b[:1], ensure_ascii=False)[:260])
                elif isinstance(b, dict) and depth < 3: walk(b, path + "/" + a, depth + 1)
    walk(rep, "")
    sys.exit(0)
# ---------------- final
def run_json(name):
    t = open(os.path.join(W, name), encoding="utf-8").read()
    return json.loads(t[t.index("{"):])
ps = run_json("run_p_suite.txt"); pv = run_json("run_p_validate.txt"); pc = run_json("run_p_citation.txt"); pk = run_json("run_p_marks.txt")
rc = json.load(open(os.path.join(W, "p_rc.json"), encoding="utf-8"))
RC = {}
RC["W6-001"] = dict(checks=[
 ("1 Splices", "23 Greek runs in the row's fields, each an exact substring of the verse it cites (Rev_rp.txt for rp:, Rev_sbl.txt for sbl:, 11:14 to 12:1); s3_check.py greek reports 0 problems of 143 runs over the part."),
 ("2 Witness differences", "Sign verses in 11:15-11:19 per pmarks_Rev.json are 11:15, 11:16, 11:18, 11:19 and the row lists exactly those. RP quotations at the difference verses 11:14, 11:15, 11:16, 11:18, 11:19 were tested on the rev_lib/greek_lib skeleton: two are not contiguous in SBLGNT (the storm catalogue of 11:19 and the third-woe words of 11:14) and both carry the SBLGNT wording with its signs; no other quotation falls on or across a sign. At 11:15 the speech-introducing participle differs at an SBLGNT sign (rp:Rev.11.15:12 '%s', sbl:Rev.11.15:12 '%s'); the row's quotation of 11:15 stops one word before it and rests nothing on it." % (WS("rp", "Rev.11.15", 12, 12), WS("sbl", "Rev.11.15", 12, 12))),
 ("3 Numbering and the standing clause", "Span Rev.11.15-Rev.11.19 on the WEB face at offset zero; no token at 12:18 on any face; the row touches neither 12:17 nor 13:1. citation_sweep.py GREEN, no problem and no zone warning for this row."),
 ("4 The seam in Greek, from both sides", "Onset 11:15: '%s', connective and articular ordinal subject with an aorist (rp:Rev.11.15:4 V-AAI-3S, REPORTED). The verse before, 11:14, opens without a connective on the woe notice '%s' and ends '%s'; the row misplaces the notice at the verse's end (finding L2-W6-001). The Greek bears the onset. Close 11:19/12:1: both verses open with the same connective, so the connective is neutral; 12:1 '%s' brings the formula and a new nominative participant, and the verb form shared by 11:19, 12:1 and 12:3 (re-measured: those 3 verses in 11:15-13:18) tells toward the rival 11:18/11:19, which the row states from both sides." % (WS("rp", "Rev.11.15", 0, 4), n14, t14, WS("rp", "Rev.12.1", 0, 3))),
 ("5 Marks in both directions", "RP pilcrows claimed at 11:15 (onset) and 11:19 (interior): both stand in pmarks rp_paragraph_starts. No RP pilcrow at 12:1, the verse after the last, and the row claims none. No mid-verse pilcrow in the span. An RP pilcrow also stands at 11:14, outside the row's disclosure set. SBLGNT signs are listed as their own type. check_marks.py GREEN, 0 flags."),
 ("6 The versional face", "rev_web_departures.v1.json has no entry in 11:15-11:19 (its entries in this part are Rev.12.8 and Rev.13.8). The row discloses that the WEB's 'an earthquake' at 11:19 agrees with SBLGNT's sign-enclosed words against RP; the WEB words were found in Rev_web_clean.txt 11:19 by script and the noun is absent from RP 11:19 on the skeleton. No WEB-only feature is offered as Greek evidence."),
 ("7 Tiers on Greek claims", "The two MEASURED claims (the verb form at 3 verses, 11:19, 12:1 and 12:3; the noun absent from RP 11:19) were re-measured by s3_check.py and hold. The position claim about the notice in 11:14 is contradicted by the bytes (L2-W6-001)."),
 ("8 Layer re-check", "5 claims re-checked against the word-study extract; all HOLDS at the layer's REPORTED tier (ordinal at rp:Rev.11.15:2, verb and nominative at 11:19, the shared lemma of 11:19, 12:1 and 12:3, the SBLGNT-only noun at sbl:Rev.11.19:29).")],
 layer=[
 rec("W6-001", "boundary_rationale", cut("W6-001", "boundary_rationale", "the trumpet formula with the text's own ordinal", "(rp:Rev.11.15)"), ["rp:Rev.11.15:2"], [("rp:Rev.11.15:2", PD), ("rp:Rev.11.15:2", LM), ("sbl:Rev.11.15:2", PD), ("G1442", "tbesg")], "HOLDS"),
 rec("W6-001", "boundary_rationale", cut("W6-001", "boundary_rationale", "11:19 then turns to a narrative verb with a new subject", "(rp:Rev.11.19)"), ["rp:Rev.11.19:1", "rp:Rev.11.19:3"], [("rp:Rev.11.19:1", PD), ("sbl:Rev.11.19:1", PD), ("rp:Rev.11.19:3", PD), ("sbl:Rev.11.19:3", PD)], "HOLDS"),
 rec("W6-001", "boundary_rationale", cut("W6-001", "boundary_rationale", "Seen from 12:1, 11:19 shares its verb", "(INFERRED)"), ["rp:Rev.11.19:10", "rp:Rev.12.1:3", "rp:Rev.12.3:1"], [("rp:Rev.11.19:10", LM), ("rp:Rev.12.1:3", LM), ("rp:Rev.12.3:1", LM), ("rp:Rev.11.19:10", PD), ("rp:Rev.12.1:3", PD), ("rp:Rev.12.3:1", PD)], "HOLDS"),
 rec("W6-001", "device_notes", cut("W6-001", "device_notes", "the text gives the ordinal as", "(rp:Rev.11.15)"), ["rp:Rev.11.15:2"], [("rp:Rev.11.15:2", LM), ("G1442", "tbesg")], "HOLDS"),
 rec("W6-001", "device_notes", cut("W6-001", "device_notes", "build_w6.py finds that noun absent", "(MEASURED)"), ["sbl:Rev.11.19:29"], [("sbl:Rev.11.19:29", PD), ("sbl:Rev.11.19:29", LM)], "HOLDS")])
RC["W6-002"] = dict(checks=[
 ("1 Splices", "26 Greek runs, each an exact substring of the verse it cites in Rev_rp.txt (11:19 to 12:7); s3_check.py greek, 0 problems."),
 ("2 Witness differences", "Sign verses in 12:1-12:6 per pmarks are 12:2, 12:3, 12:5, 12:6 and the row lists exactly those. All 20 RP quotations at difference verses (11:19, 12:2, 12:3, 12:5, 12:6, 12:7) are contiguous in SBLGNT on the skeleton and none takes in a signed word, so no SBLGNT wording was owed; the row's MEASURED claim that its quotations are clear of the signs holds. At 12:3 the row's two-word quotation of the KAI_IDOU words is identical on the skeleton in SBLGNT."),
 ("3 Numbering and the standing clause", "Span Rev.12.1-Rev.12.6 on the WEB face; no token at 12:18; the row touches neither 12:17 nor 13:1. citation_sweep.py GREEN."),
 ("4 The seam in Greek, from both sides", "Onset 12:1: '%s', the sign formula with a new feminine nominative participant; the unit before ends on the storm catalogue of 11:19. Both verses open with the same connective, which is neutral; the formula and the participant bear the seam, and the verb form shared with 11:19 is named as the parent rival 11:18/11:19. Close 12:6/12:7: 12:6 ends on the day count and 12:7 opens '%s' with a new nominative (rp:Rev.12.7:2 N-NSM, REPORTED) and new named participants; the Greek bears the close." % (WS("rp", "Rev.12.1", 0, 3), WS("rp", "Rev.12.7", 0, 2))),
 ("5 Marks in both directions", "The row says no RP pilcrow at 12:1 and concludes nothing from it, as section 8 rule 9 asks: pmarks has none at 12:1. No RP pilcrow at 12:2 to 12:6. RP pilcrow at 12:7, the verse after the last, claimed and present. No mid-verse pilcrow. check_marks.py GREEN."),
 ("6 The versional face", "No departure-list entry in 12:1-12:6; the row offers no WEB wording as evidence."),
 ("7 Tiers on Greek claims", "The MEASURED claim that the three words of the flight's destination at 12:6 stand again at 12:14 was re-measured (the string stands in RP 12:6 and 12:14 only, within 11:15-13:18). The inventory and register claims match rev_device_inventory.json (SIGN_OPHTHE_PAIRS 12:1, 12:3; KAI_IDOU_PAIRS includes 12:3) and the series register."),
 ("8 Layer re-check", "6 claims re-checked; all HOLDS at REPORTED (the labor and birth verbs share lemma key G5088; the removal verb G0726; the flight verb G5343; the verb shared by 11:19 and 12:1 G3708; the two sign adjectives at rp:Rev.12.1:2 and rp:Rev.12.3:2 are not the ordinal lemma).")],
 layer=[
 rec("W6-002", "boundary_rationale", cut("W6-002", "boundary_rationale", "The row then follows the labor", "(rp:Rev.12.2)"), ["rp:Rev.12.2:8"], [("rp:Rev.12.2:8", LM), ("rp:Rev.12.2:8", PD), ("G5088", "tbesg")], "HOLDS"),
 rec("W6-002", "boundary_rationale", cut("W6-002", "boundary_rationale", "the birth, ", "(rp:Rev.12.5)"), ["rp:Rev.12.5:1"], [("rp:Rev.12.5:1", LM), ("rp:Rev.12.5:1", PD), ("G5088", "tbesg")], "HOLDS"),
 rec("W6-002", "boundary_rationale", cut("W6-002", "boundary_rationale", "the child's removal", "(rp:Rev.12.5)"), ["rp:Rev.12.5:14"], [("rp:Rev.12.5:14", LM), ("rp:Rev.12.5:14", PD), ("G0726", "tbesg")], "HOLDS"),
 rec("W6-002", "boundary_rationale", cut("W6-002", "boundary_rationale", "and the flight, ", "(rp:Rev.12.6)"), ["rp:Rev.12.6:3"], [("rp:Rev.12.6:3", LM), ("G5343", "tbesg")], "HOLDS"),
 rec("W6-002", "strongest_rejected_alternative", cut("W6-002", "strongest_rejected_alternative", "since 11:19 carries the verb of 12:1", "(rp:Rev.11.19)"), ["rp:Rev.11.19:10", "rp:Rev.12.1:3"], [("rp:Rev.11.19:10", LM), ("rp:Rev.12.1:3", LM)], "HOLDS"),
 rec("W6-002", "device_notes", cut("W6-002", "device_notes", "Neither carries an ordinal", "(EXTRACTED)"), ["rp:Rev.12.1:2", "rp:Rev.12.3:2"], [("rp:Rev.12.1:2", LM), ("rp:Rev.12.3:2", LM), ("G3173", "tbesg"), ("G0243", "tbesg")], "HOLDS")])
RC["W6-003"] = dict(checks=[
 ("1 Splices", "23 Greek runs, each an exact substring of the verse it cites (Rev_rp.txt 12:6 to 12:13; Rev_sbl.txt 12:8, signs kept); s3_check.py greek, 0 problems."),
 ("2 Witness differences", "Sign verses in 12:7-12:12 per pmarks are 12:7, 12:8, 12:9, 12:10, 12:12 and the row lists exactly those. The one RP quotation not contiguous in SBLGNT, the 12:8 clause, carries the SBLGNT wording with both signs. The other RP quotations at difference verses are contiguous in SBLGNT and take in no signed word. At 12:12 the row names the second addressees in English and quotes only the interjection; the words after it differ at an SBLGNT sign span (RP '%s', SBLGNT '%s'), which the row does not quote and on which it rests nothing, since the second-person pronoun rp:Rev.12.12:20 stands in both witnesses." % (WS("rp", "Rev.12.12", 9, 14), WS("sbl", "Rev.12.12", 10, 15))),
 ("3 Numbering and the standing clause", "Span Rev.12.7-Rev.12.12 on the WEB face; no token at 12:18; the row touches neither 12:17 nor 13:1. citation_sweep.py GREEN."),
 ("4 The seam in Greek, from both sides", "Onset 12:7: '%s', a new event noun in the nominative with new named participants, after 12:6 ends on the day count; the Greek bears the onset. Close 12:12/12:13: the speech of 12:10-12:12 ends on a participial clause in 12:12 and 12:13 opens '%s', a temporal clause with a third-person verb (rp:Rev.12.13:2 V-2AAI-3S) and the dragon in the nominative (rp:Rev.12.13:4 N-NSM), both REPORTED and agreed by the SBLGNT twins; a narrative verb with a new subject is one of rule 6's end signals, and the Greek bears the close. The change of addressee inside 12:12 (second-person plural imperative rp:Rev.12.12:2, then the second-person pronoun rp:Rev.12.12:20) ends nothing, as rule 6 says of 12:12." % (WS("rp", "Rev.12.7", 0, 2), WS("rp", "Rev.12.13", 0, 4))),
 ("5 Marks in both directions", "RP pilcrows claimed at 12:7 (onset) and 12:13 (verse after the last): both in pmarks rp_paragraph_starts. No RP pilcrow at 12:8 to 12:12, and none claimed. No mid-verse pilcrow. check_marks.py GREEN."),
 ("6 The versional face", "Departure-list entry Rev.12.8 (class follows_other_greek): the row quotes RP 12:8, discloses SBLGNT's wording with its signs, carries the departure line with the WEB's 'They' and 'them' verbatim, and argues from the Greek that either number keeps the verse in the battle scene. WEB 12:8 read by script: 'They didn't prevail. No place was found for them any more in heaven.' in the file's typography. Rule 10 is met."),
 ("7 Tiers on Greek claims", "The MEASURED claim (the passive form at 12:9, 12:10 and 12:13) re-measured: RP 12:9 three times, 12:10 once, 12:13 once, no other verse of the part. Number and subject labels at 12:8 stand under EXTRACTED from the witness files (L2-W6-003). The register is reported loosely (L2-W6-002)."),
 ("8 Layer re-check", "5 claims re-checked; all HOLDS at REPORTED: rp:Rev.12.8:2 third singular and rp:Rev.12.8:6 dative singular against sbl:Rev.12.8:6 genitive plural; the verb of 12:9 and of the ground clause of 12:10 share lemma key G0906; the imperative of 12:12 is second plural in both twins. The tier of the 12:8 labels is finding L2-W6-003.")],
 layer=[
 rec("W6-003", "boundary_rationale", cut("W6-003", "boundary_rationale", "At 12:8 RP prints", "(rp:Rev.12.7)"), ["rp:Rev.12.8:2", "rp:Rev.12.8:6", "rp:Rev.12.7:18", "rp:Rev.12.7:19", "sbl:Rev.12.8:2", "sbl:Rev.12.8:6"], [("rp:Rev.12.8:2", PD), ("rp:Rev.12.8:6", PD), ("sbl:Rev.12.8:2", PD), ("sbl:Rev.12.8:6", PD), ("rp:Rev.12.7:18", PD), ("rp:Rev.12.7:19", PD)], "HOLDS", "L2-W6-003"),
 rec("W6-003", "boundary_rationale", cut("W6-003", "boundary_rationale", "answers that outcome in its own ground clause", "(rp:Rev.12.10)"), ["rp:Rev.12.10:28", "rp:Rev.12.9:1"], [("rp:Rev.12.10:28", LM), ("rp:Rev.12.9:1", LM), ("sbl:Rev.12.10:28", LM)], "HOLDS"),
 rec("W6-003", "boundary_rationale", cut("W6-003", "boundary_rationale", "where its addressees change from heaven", "(rp:Rev.12.12), in Rev_rp.txt (EXTRACTED)"), ["rp:Rev.12.12:2", "rp:Rev.12.12:9", "rp:Rev.12.12:20"], [("rp:Rev.12.12:2", PD), ("sbl:Rev.12.12:2", PD), ("rp:Rev.12.12:20", PD), ("sbl:Rev.12.12:21", PD), ("rp:Rev.12.12:9", PD)], "HOLDS"),
 rec("W6-003", "boundary_rationale", cut("W6-003", "boundary_rationale", "12:13 returns to narration with a narrative verb and the dragon as subject", "(rp:Rev.12.13)"), ["rp:Rev.12.13:2", "rp:Rev.12.13:4"], [("rp:Rev.12.13:2", PD), ("sbl:Rev.12.13:2", PD), ("rp:Rev.12.13:4", PD), ("sbl:Rev.12.13:4", PD)], "HOLDS"),
 rec("W6-003", "boundary_evidence_refs", rows["W6-003"]["boundary_evidence_refs"][7], ["rp:Rev.12.8:2", "rp:Rev.12.8:6"], [("rp:Rev.12.8:2", PD), ("rp:Rev.12.8:6", PD)], "HOLDS", "L2-W6-003")])
RC["W6-004"] = dict(checks=[
 ("1 Splices", "17 Greek runs, each an exact substring of the verse it cites (Rev_rp.txt 12:9, 12:12 to 12:17, 13:1; Rev_sbl.txt 12:18 with its sign); s3_check.py greek, 0 problems."),
 ("2 Witness differences", "The one sign verse in 12:13-12:17 per pmarks is 12:14 and the row lists it; 12:13 is a difference verse without a sign, which the row discloses, and none of its three quotations of 12:13 takes in the differing word. The two quotations of 12:14 are contiguous in SBLGNT and stop short of its sign span. The RP standing clause quoted from 13:1 is not contiguous in SBLGNT's 13:1, and the row discloses the SBLGNT wording at sbl:Rev.12.18 with its sign."),
 ("3 Numbering and the standing clause", "Span Rev.12.13-Rev.12.17 on the WEB face; no web: or rp: token at 12:18; the one 12:18 token is sbl:Rev.12.18. Rule 11 for the row ending at 12:17: the row states that SBLGNT prints one more verse before 13:1. FXB F03/F05: entry [4] is 'sbl:Rev.12.18 [WARRANT-rival:far] 12.18/13.1', the shape the binding names for the row ending 12:17. citation_sweep.py GREEN with 2 zone warnings on this row's 13:1 and 12:18 entries (warnings, not problems); role_tokens GREEN."),
 ("4 The seam in Greek, from both sides", "Onset 12:13: '%s', a temporal clause with the dragon in the nominative after the speech ends in 12:12; the Greek bears the onset. Close 12:17/13:1 on the RP face: 12:17 ends on a genitive participial phrase, and RP 13:1 opens '%s' in the first person (rp:Rev.13.1:1 V-API-1S, REPORTED) before '%s'; in SBLGNT the clause is sbl:Rev.12.18 with a third-person verb (sbl:Rev.12.18:1, REPORTED). On RP's bytes the first-person verb goes with the seer's verb that follows; on SBLGNT's the third-person verb continues 12:17. The row rests the close on the vision formula and the new participant and leaves the clause to Fable, as rule 11 and the C grade require." % (WS("rp", "Rev.12.13", 0, 4), WS("rp", "Rev.13.1", 0, 1), WS("rp", "Rev.13.1", 7, 8))),
 ("5 Marks in both directions", "RP pilcrow claimed at 12:13 (onset): present in pmarks. No RP pilcrow at 12:14 to 12:17. The row says no RP pilcrow at 13:1, the verse after the last: pmarks has none, and the row draws nothing from it. No mid-verse pilcrow. SBLGNT's sign on the verb of 12:18 is kept apart from the pilcrow claims. check_marks.py GREEN."),
 ("6 The versional face", "No departure-list entry in 12:13-12:17. WEB 13:1 opens 'Then I stood[fn] on the sand of the sea.', first person with RP, so no departure in person stands at the clause; the row argues from the Greek of both witnesses."),
 ("7 Tiers on Greek claims", "The MEASURED claim (the destination words of 12:14 stand already at 12:6) re-measured and holds. The person label on sbl:Rev.12.18 stands under EXTRACTED from Rev_sbl.txt (L2-W6-004)."),
 ("8 Layer re-check", "6 claims re-checked; all HOLDS at REPORTED: the verb and nominative of 12:13; the pursuit verb (G1377); the serpent noun of 12:14, 12:15 and 12:9 under one lemma key (G3789); the third-person verb of sbl:Rev.12.18:1; the passive of 12:13 and 12:9 under G0906; the clause verb under G2476. The tier of the person label is finding L2-W6-004.")],
 layer=[
 rec("W6-004", "boundary_rationale", cut("W6-004", "boundary_rationale", "the narration resumes with a narrative verb and the dragon as subject", "(rp:Rev.12.13)"), ["rp:Rev.12.13:2", "rp:Rev.12.13:4"], [("rp:Rev.12.13:2", PD), ("sbl:Rev.12.13:2", PD), ("rp:Rev.12.13:4", PD), ("sbl:Rev.12.13:4", PD)], "HOLDS"),
 rec("W6-004", "boundary_rationale", cut("W6-004", "boundary_rationale", "and the pursuit, ", "(rp:Rev.12.13)"), ["rp:Rev.12.13:10"], [("rp:Rev.12.13:10", LM), ("G1377", "tbesg")], "HOLDS"),
 rec("W6-004", "boundary_rationale", cut("W6-004", "boundary_rationale", "The serpent of 12:14-12:15 is the participant named with the dragon at 12:9", "(rp:Rev.12.9)"), ["rp:Rev.12.14:31", "rp:Rev.12.15:3", "rp:Rev.12.9:7"], [("rp:Rev.12.14:31", LM), ("rp:Rev.12.15:3", LM), ("rp:Rev.12.9:7", LM), ("G3789", "tbesg")], "HOLDS"),
 rec("W6-004", "boundary_rationale", cut("W6-004", "boundary_rationale", "SBLGNT prints one more verse before 13:1, sbl:Rev.12.18, in the third person", "(sbl:Rev.12.18)"), ["sbl:Rev.12.18:1"], [("sbl:Rev.12.18:1", PD), ("sbl:Rev.12.18:1", "parse_code")], "HOLDS", "L2-W6-004"),
 rec("W6-004", "boundary_rationale", cut("W6-004", "boundary_rationale", "the next verse opens with the standing clause", "(rp:Rev.13.1)"), ["rp:Rev.13.1:1"], [("rp:Rev.13.1:1", LM), ("rp:Rev.13.1:1", PD), ("G2476", "tbesg")], "HOLDS"),
 rec("W6-004", "strongest_rejected_alternative", cut("W6-004", "strongest_rejected_alternative", "because 12:13 takes up the verb of 12:9", "(rp:Rev.12.13)"), ["rp:Rev.12.13:6", "rp:Rev.12.9:1"], [("rp:Rev.12.13:6", LM), ("rp:Rev.12.9:1", LM)], "HOLDS")])
RC["W6-005"] = dict(checks=[
 ("1 Splices", "16 Greek runs, each an exact substring of the verse it cites (Rev_rp.txt 12:17, 13:1, 13:2, 13:4, 13:5, 13:7; Rev_sbl.txt 12:18, 13:1, 13:4, signs kept); s3_check.py greek, 0 problems."),
 ("2 Witness differences", "Sign verses in 13:1-13:4 per pmarks are 13:1, 13:3, 13:4 and the row lists those and adds the sign on the verb of sbl:Rev.12.18. Two RP quotations are not contiguous in SBLGNT, the standing clause of 13:1 and the question of 13:4, and each carries the SBLGNT wording with its sign (sbl:Rev.12.18, sbl:Rev.13.4). The vision-formula words of 13:1 are contiguous in SBLGNT's 13:1 and clear of its one sign."),
 ("3 Numbering and the standing clause", "Span Rev.13.1-Rev.13.4 on the WEB face. C5: the row holds an RP slice of the clause, the token sbl:Rev.12.18, and no web: or rp: token at 12:18; the onset warrant quotes the vision formula and not the clause. The row cites sbl:Rev.13.1 once, in the rival, for the vision formula and not for the clause. Two gaps against binding text: the strategy's section 3 asks the row holding 13:1 for the number and for the subject under SBLGNT's reading, and the row gives neither (L2-W6-006); FXB F03/F05 names the near side of 12.17/12.18 for the row opening 13:1 and the row's entry [4] is the far side of 12.18/13.1 (L2-W6-007). citation_sweep.py GREEN with 4 zone warnings on this row (warnings, not problems); role_tokens GREEN."),
 ("4 The seam in Greek, from both sides", "Onset 13:1 on the RP face: '%s' (first person, rp:Rev.13.1:1) then '%s' (first person, rp:Rev.13.1:8) with a new neuter participant; 12:17 ends on a genitive participial phrase. Both witnesses print the vision formula and the participant, and the row rests the onset there. Close 13:4/13:5: 13:4 ends in the worshippers' question, and 13:5 opens '%s', whose dative pronoun (rp:Rev.13.5:2 P-DSN, REPORTED) has its antecedent across the seam in 13:4 and names no new participant; the Greek is neutral to slightly against this seam, which the row itself calls weak and grades low." % (WS("rp", "Rev.13.1", 0, 1), WS("rp", "Rev.13.1", 7, 8), WS("rp", "Rev.13.5", 0, 2))),
 ("5 Marks in both directions", "The row says no RP pilcrow at 13:1 and gives the absence no weight, as rule 9 asks; pmarks has none at 13:1, none at 13:2 to 13:4, and none at 13:5, the verse after the last, which the row also says. No mid-verse pilcrow. The WEB footnote at 13:1 is named as a footnote site and excluded as evidence. check_marks.py GREEN."),
 ("6 The versional face", "No departure-list entry in 13:1-13:4. WEB 13:1 opens 'Then I stood[fn] on the sand of the sea.', first person with RP; the row quotes RP, discloses SBLGNT, and argues from the Greek."),
 ("7 Tiers on Greek claims", "The row makes no count claim. The two person labels stand under EXTRACTED from the witness files (L2-W6-005)."),
 ("8 Layer re-check", "5 claims re-checked; all HOLDS at REPORTED: rp:Rev.13.1:1 first singular and sbl:Rev.12.18:1 third singular (no W1 twin for either); the vision verb first singular in both twins; the passive and dative of 13:5; the verb and nominative of the dragon's gift at 13:2. In that quotation the last pronoun, rp:Rev.13.2:28, is parsed masculine in the Byzantine set and neuter in MorphGNT: both cited, neither chosen, listed in end_review; the claim does not rest on its gender. The tier of the person labels is finding L2-W6-005.")],
 layer=[
 rec("W6-005", "boundary_rationale", cut("W6-005", "boundary_rationale", "Before it RP prints the standing clause in the first person", "(sbl:Rev.12.18)"), ["rp:Rev.13.1:1", "sbl:Rev.12.18:1"], [("rp:Rev.13.1:1", PD), ("rp:Rev.13.1:1", "parse_code"), ("sbl:Rev.12.18:1", PD), ("sbl:Rev.12.18:1", "parse_code")], "HOLDS", "L2-W6-005"),
 rec("W6-005", "boundary_rationale", cut("W6-005", "boundary_rationale", "the vision formula with a new participant", "(rp:Rev.13.1)"), ["rp:Rev.13.1:8"], [("rp:Rev.13.1:8", PD), ("sbl:Rev.13.1:1", PD), ("rp:Rev.13.1:8", LM)], "HOLDS"),
 rec("W6-005", "boundary_rationale", cut("W6-005", "boundary_rationale", "13:5 turns to what is given to the beast", "(rp:Rev.13.5)"), ["rp:Rev.13.5:1", "rp:Rev.13.5:2"], [("rp:Rev.13.5:1", PD), ("rp:Rev.13.5:1", LM), ("rp:Rev.13.5:2", PD), ("G1325", "tbesg")], "HOLDS"),
 rec("W6-005", "strongest_rejected_alternative", cut("W6-005", "strongest_rejected_alternative", "since the dragon's gift in", "(rp:Rev.13.2)"), ["rp:Rev.13.2:22", "rp:Rev.13.2:25", "rp:Rev.13.2:28"], [("rp:Rev.13.2:22", PD), ("rp:Rev.13.2:22", LM), ("rp:Rev.13.2:25", PD), ("rp:Rev.13.2:28", PD), ("sbl:Rev.13.2:28", PD)], "HOLDS"),
 rec("W6-005", "boundary_evidence_refs", rows["W6-005"]["boundary_evidence_refs"][3], ["sbl:Rev.12.18:1"], [("sbl:Rev.12.18:1", PD)], "HOLDS", "L2-W6-005")])
RC["W6-006"] = dict(checks=[
 ("1 Splices", "20 Greek runs, each an exact substring of the verse it cites (Rev_rp.txt 13:4, 13:5, 13:7 to 13:11; Rev_sbl.txt 13:4, 13:5, 13:8, signs kept); s3_check.py greek, 0 problems."),
 ("2 Witness differences", "Sign verses in 13:5-13:10 per pmarks are 13:5, 13:6, 13:8, 13:10 and the row lists exactly those. Three RP quotations are not contiguous in SBLGNT, the relative clause of 13:8, the month count of 13:5 and the question of 13:4, and each carries the SBLGNT wording with its signs. The onset words of 13:5 and the closing saying of 13:10 are contiguous in SBLGNT and take in no signed word. The row quotes nothing from the first half of 13:10, where the witnesses differ at a sign span."),
 ("3 Numbering and the standing clause", "Span Rev.13.5-Rev.13.10 on the WEB face; no token at 12:18. Its merge-rival entry names the range rp:Rev.13.1-Rev.13.4, which draws one citation_sweep zone warning (a warning, not a problem); the row rests nothing on the clause. citation_sweep.py GREEN."),
 ("4 The seam in Greek, from both sides", "Onset 13:5: '%s', a third-singular passive (rp:Rev.13.5:1 V-API-3S) with a dative pronoun (rp:Rev.13.5:2 P-DSN) whose antecedent stands in 13:4, across the seam; no new participant and no formula of onset. The Greek is neutral to slightly against the onset; the row rests it on the end of the direct speech in 13:4 and calls the grant formula texture. Close 13:10/13:11: 13:10 ends on the saying that opens with the adverb rp:Rev.13.10:15, and 13:11 opens '%s' with the first-person vision verb and a new participant; the Greek bears the close." % (WS("rp", "Rev.13.5", 0, 2), WS("rp", "Rev.13.11", 0, 3))),
 ("5 Marks in both directions", "RP pilcrow claimed at 13:11, the verse after the last: present in pmarks. pmarks has no RP pilcrow at 13:5, the row's first verse, nor at 13:6 to 13:10; this row claims none there and does not state the absence at 13:5 (the row before states it). No mid-verse pilcrow. check_marks.py GREEN."),
 ("6 The versional face", "Departure-list entry Rev.13.8 (class follows_other_greek, SBLGNT agrees with the WEB): the row quotes RP's relative clause, discloses SBLGNT's wording with both signs, carries the departure line with the WEB's 'everyone whose name' verbatim, and argues from the Greek that either number keeps 13:8 inside the worship. WEB 13:8 read by script and it carries those words. Rule 10 is met."),
 ("7 Tiers on Greek claims", "The MEASURED claim (the passive form 4 times in 13:5-13:7) re-measured: RP 13:5 twice and 13:7 twice, none in 13:6. The number and voice labels stand under EXTRACTED from the witness files (L2-W6-008)."),
 ("8 Layer re-check", "5 claims re-checked; all HOLDS at REPORTED: the passive and dative of 13:5; rp:Rev.13.8:9 genitive plural against sbl:Rev.13.8:9 genitive singular and sbl:Rev.13.8:14 genitive singular (no W1 twins); the adverb of 13:10 under G5602; the second grant of 13:7 under G1325. The tier of the labels is finding L2-W6-008.")],
 layer=[
 rec("W6-006", "boundary_rationale", cut("W6-006", "boundary_rationale", "the narration resumes with a passive and the beast as recipient", "(rp:Rev.13.5)"), ["rp:Rev.13.5:1", "rp:Rev.13.5:2"], [("rp:Rev.13.5:1", PD), ("sbl:Rev.13.5:1", PD), ("rp:Rev.13.5:2", PD)], "HOLDS", "L2-W6-008"),
 rec("W6-006", "boundary_rationale", cut("W6-006", "boundary_rationale", "At 13:8 RP prints", "(sbl:Rev.13.8)"), ["rp:Rev.13.8:9", "sbl:Rev.13.8:9", "sbl:Rev.13.8:14", "rp:Rev.13.8:5"], [("rp:Rev.13.8:9", PD), ("sbl:Rev.13.8:9", PD), ("sbl:Rev.13.8:14", PD), ("rp:Rev.13.8:5", PD)], "HOLDS", "L2-W6-008"),
 rec("W6-006", "boundary_rationale", cut("W6-006", "boundary_rationale", "the verse ends with the hode saying", "(rp:Rev.13.10)"), ["rp:Rev.13.10:15"], [("rp:Rev.13.10:15", LM), ("rp:Rev.13.10:15", PD), ("G5602", "tbesg")], "HOLDS"),
 rec("W6-006", "strongest_rejected_alternative", cut("W6-006", "strongest_rejected_alternative", "since 13:7 opens a second grant", "(rp:Rev.13.7)"), ["rp:Rev.13.7:1"], [("rp:Rev.13.7:1", LM), ("rp:Rev.13.7:1", PD), ("G1325", "tbesg")], "HOLDS"),
 rec("W6-006", "boundary_evidence_refs", rows["W6-006"]["boundary_evidence_refs"][8], ["rp:Rev.13.8:9"], [("rp:Rev.13.8:9", PD)], "HOLDS", "L2-W6-008")])
RC["W6-007"] = dict(checks=[
 ("1 Splices", "18 Greek runs, each an exact substring of the verse it cites (Rev_rp.txt 13:10 to 13:18, 14:1; Rev_sbl.txt 13:14, 13:18, signs kept); s3_check.py greek, 0 problems."),
 ("2 Witness differences", "Sign verses in 13:11-13:18 per pmarks are 13:12 to 13:18, seven verses, and the row lists exactly those. Two RP quotations are not contiguous in SBLGNT, the possessive phrase of 13:14 and the number of 13:18, and each carries the SBLGNT wording with its signs. The other quotations at difference verses (13:10, 13:12, 13:16, 13:18, 14:1) are contiguous in SBLGNT and take in no signed word; the 14:1 formula stops one word before SBLGNT's first sign there."),
 ("3 Numbering and the standing clause", "Span Rev.13.11-Rev.13.18 on the WEB face; no token at 12:18; the row touches neither 12:17 nor 13:1. citation_sweep.py GREEN, no zone warning for this row."),
 ("4 The seam in Greek, from both sides", "Onset 13:11: '%s', the first-person vision verb (rp:Rev.13.11:1 V-2AAI-1S) with a new participant marked by the adjective for another, after 13:10 ends on the saying on endurance; the Greek bears the onset. Close 13:18/14:1: 13:18 opens with the adverb rp:Rev.13.18:0 and ends on the number; 14:1 opens '%s' with the vision verb, the attention particle and a new participant; the Greek bears the close." % (WS("rp", "Rev.13.11", 0, 3), WS("rp", "Rev.14.1", 0, 3))),
 ("5 Marks in both directions", "RP pilcrow claimed at 13:11 (onset): present in pmarks. No RP pilcrow at 13:12 to 13:18. The row says no RP pilcrow at 14:1, the verse after the last, and gives the absence no weight, as rule 9 asks; pmarks has none. No mid-verse pilcrow. check_marks.py GREEN."),
 ("6 The versional face", "No departure-list entry in 13:11-13:18. The row discloses that the WEB follows RP's possessive at 13:14 and prints a footnote there: WEB 13:14 read by script, 'my own[fn] people'. At 13:18 the WEB's 'six hundred sixty-six' is the number both staged witnesses print in different forms. No WEB-only feature is offered as Greek evidence."),
 ("7 Tiers on Greek claims", "Both MEASURED claims re-measured: the present form stands in RP at 13:12, 13:13 and 13:16 and nowhere else in the part (the imperfect at rp:Rev.13.12:11 is a different form of the same lemma and the claim does not count it); the possessive of 13:14 is absent from SBLGNT 13:14 on the skeleton."),
 ("8 Layer re-check", "5 claims re-checked: 4 HOLDS at REPORTED (the vision verb of 13:11; the present form at three verses under G4160; the adverb of 13:18 under G5602; the possessive at rp:Rev.13.14:3, with no W1 twin) and 1 UNAVAILABLE (that the subject of 13:16 is the subject of 13:12-13:15: the layer gives third singular for each verb and has no referent data). In the span, rp:Rev.13.11:12 is parsed accusative in the Byzantine set and nominative in MorphGNT; the row makes no claim on it; listed in end_review.")],
 layer=[
 rec("W6-007", "boundary_rationale", cut("W6-007", "boundary_rationale", "the vision formula with a new participant", "(rp:Rev.13.11)"), ["rp:Rev.13.11:1"], [("rp:Rev.13.11:1", PD), ("sbl:Rev.13.11:1", PD), ("rp:Rev.13.11:1", LM)], "HOLDS"),
 rec("W6-007", "boundary_rationale", cut("W6-007", "boundary_rationale", "build_w6.py finds", "(MEASURED)"), ["rp:Rev.13.12:7", "rp:Rev.13.13:1", "rp:Rev.13.16:1"], [("rp:Rev.13.12:7", LM), ("rp:Rev.13.13:1", LM), ("rp:Rev.13.16:1", LM), ("rp:Rev.13.16:1", PD), ("rp:Rev.13.12:11", PD)], "HOLDS"),
 rec("W6-007", "boundary_rationale", cut("W6-007", "boundary_rationale", "Close at 13:18: the hode saying", "(rp:Rev.13.18)"), ["rp:Rev.13.18:0"], [("rp:Rev.13.18:0", LM), ("G5602", "tbesg")], "HOLDS"),
 rec("W6-007", "strongest_rejected_alternative", cut("W6-007", "strongest_rejected_alternative", "Declined because the subject of 13:16 is the subject of 13:12-13:15", "(INFERRED)"), ["rp:Rev.13.16:1", "rp:Rev.13.12:7", "rp:Rev.13.13:1"], [("rp:Rev.13.16:1", PD), ("rp:Rev.13.12:7", PD), ("rp:Rev.13.13:1", PD)], "UNAVAILABLE"),
 rec("W6-007", "boundary_evidence_refs", rows["W6-007"]["boundary_evidence_refs"][6], ["rp:Rev.13.14:3"], [("rp:Rev.13.14:3", PD), ("rp:Rev.13.14:3", LM)], "HOLDS")])
STEPS = ["1 Splices", "2 Witness differences", "3 Numbering and the standing clause", "4 The seam in Greek, from both sides", "5 Marks in both directions", "6 The versional face", "7 Tiers on Greek claims", "8 Layer re-check"]
ORDER = ["W6-001", "W6-002", "W6-003", "W6-004", "W6-005", "W6-006", "W6-007"]
rows_checked = []
ROWS_SHA = hashlib.sha256(open(P(r"Rev\writer_landed\W6\W6_rows.jsonl"), "rb").read()).hexdigest()
pins = json.load(open(os.path.join(W, "pins.json"), encoding="utf-8"))
items_path = os.path.join(W, "items.jsonl"); cur_path = os.path.join(W, "cursor.json")
open(items_path, "w", encoding="utf-8", newline="\n").close()
for n, rid in enumerate(ORDER):
    c = RC[rid]; assert [s for s, _ in c["checks"]] == STEPS, rid
    item = {"row_id": rid, "checks": [{"step": s, "result": t} for s, t in c["checks"]], "layer_recheck": c["layer"]}
    rows_checked.append(item)
    with open(items_path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps({"reviewer_id": "rev_review_l2_w6_a1", "execution_id": "rev_review_l2_w6_a1#e1", "rows_sha256": ROWS_SHA, "item": item, "findings": [f for f in F if f["row_id"] == rid], "accepted": False}, ensure_ascii=False) + "\n")
    with open(cur_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps({"next": ORDER[n + 1] if n + 1 < len(ORDER) else "DONE", "saved": n + 1}))
def pdis(a, b, rid, note):
    A = words[a]; B = words[b]
    return {"rule": "parse_disagreement", "row_id": rid, "tokens": [a, b], "layer_rows": [a, b],
            "what": "identical form on the skeleton; %s parse_code %s (%s, %s; decode %s, %s) against %s parse_code %s (%s, %s; decode %s, %s); the two parsings disagree and neither is chosen. %s" % (
                a, A["parse_code"]["value"], A["parse_code"]["tier"], A["parse_code"]["src"], json.dumps(A[PD]["value"], ensure_ascii=False), A[PD]["tier"],
                b, B["parse_code"]["value"], B["parse_code"]["tier"], B["parse_code"]["src"], json.dumps(B[PD]["value"], ensure_ascii=False), B[PD]["tier"], note)}
end_review = [
 pdis("rp:Rev.13.2:28", "sbl:Rev.13.2:28", "W6-005", "The token is the last word of the row's RP quotation of 13:2 in strongest_rejected_alternative; the row makes no claim on its gender."),
 pdis("rp:Rev.13.2:32", "sbl:Rev.13.2:32", "W6-005", "In the row's span; not quoted by the row."),
 pdis("rp:Rev.13.11:12", "sbl:Rev.13.11:12", "W6-007", "In the row's span; not quoted by the row.")]
targets = [
 {"target": "8:2-11:19 trumpets with the 10:1-11:14 interlude and 11:15-19 seventh trumpet", "rows": ["W6-001"], "follows_disposition": True,
  "evidence": ["W6-001 spans Rev.11.15-Rev.11.19, the whole of the transition parent P20, typed septet_member, opening at the TRUMPET verse 11:15 (TRUMPET_PAIRS holds [11,15]) with the text's ordinal (rp:Rev.11.15:2, lemma key G1442, REPORTED) and citing the series register.",
   "11:19 is argued from both sides inside the row: 'Seen from 11:18' (the storm catalogue closes) and 'Seen from 12:1' (the verb form shared by 11:19, 12:1 and 12:3, re-measured), the rival 11:18/11:19 is kept live and the frontier flag is set.",
   "The woe notice of 11:14 is named as the far side of the onset; the row places the notice at the end of 11:14 where the bytes have it at the head (finding L2-W6-001), which does not change the disposition."]},
 {"target": "12:1-14:20 the great signs cycle; the 12:18/13:1 variant and versification seam", "rows": ["W6-002", "W6-003", "W6-004", "W6-005", "W6-006", "W6-007"], "follows_disposition": True,
  "evidence": ["No row straddles 11:19/12:1, 12:17/13:1 or 13:10/13:11 (check_tiling.py GREEN, 40 of 40 verses; _validate_writer_part_rev.py GREEN). Both sides of 12:17/13:1 are in W6: W6-004 ends at 12:17 and discloses SBLGNT's extra verse sbl:Rev.12.18; W6-005 opens at 13:1.",
   "The standing clause is a disclosure object: W6-005 quotes RP's clause, discloses sbl:Rev.12.18 with its sign, and rests its onset on the vision formula and the new participant ('It never rests on the clause'); its confidence is low, as the disposition expects; W6-004 is medium_low with the rival named.",
   "Two concerns on W6-005 do not reverse the answer: the strategy's section 3 also asks for the number and the subject under SBLGNT's reading (L2-W6-006), and the FXB binding names another token shape for the row opening 13:1 (L2-W6-007).",
   "W6-006 and W6-007 (P22's second row and P23) rest nothing on the clause."]},
 {"target": "Majority-text vs NA28 readings disclosed at every affected row", "rows": ORDER, "follows_disposition": True,
  "evidence": ["Every row lists the SBLGNT sign verses of its span and each list equals pmarks_Rev.json sbl_variant_sites for the span (s3_check.py greek).",
   "Of the RP quotations at difference verses, tested on the rev_lib/greek_lib skeleton, every one that is not contiguous in SBLGNT carries the SBLGNT wording with its signs in the same row (11:14 and 11:19 in W6-001; 12:8 in W6-003; 13:1 through sbl:Rev.12.18 in W6-004 and W6-005; 13:4 in W6-005 and W6-006; 13:5 and 13:8 in W6-006; 13:14 and 13:18 in W6-007); none that is contiguous takes in a signed word.",
   "The 13:18 reading is disclosed in W6-007 with SBLGNT's sign-enclosed wording, and WEB 13:18 reads 'six hundred sixty-six'. No row names or rests on a Nestle-Aland reading, and no rival is rejected on a word SBLGNT lacks."]}]
by = {"byte": 0, "row": 0, "tier": 0, "wording": 0}
for f in F: by[f["tier"]] += 1
tool_runs = [
 {"tool": "sha256sum", "args": "BRIEF_L2_W6.md REVIEWER_CONTINUATION_CONTRACT.v1.md", "rc": 0, "result": "both digests equal the launch message's"},
 {"tool": "work/s1_explore.py", "args": "(none)", "rc": 0, "result": "26 of 26 pinned inputs matched; rows copied to work/W6_rows.jsonl (sha256 equal to the pin); 7 rows; extract header: 2072 word rows, 261 lemma rows"},
 {"tool": "work/s2_dump.py", "args": "wit | rows W6-001..W6-007", "rc": 0, "result": "witness lines 11:14 to 14:1, marks, departures and device entries printed; the 7 rows' prose fields written to work/rows_dump.txt"},
 {"tool": "Rev/tools/run_validator_suite.py", "args": "work/W6_rows.jsonl", "rc": 0, "result": "hard_status GREEN; triage_flags 305; dead_members none; universals FLAGS, register FLAGS, the other 9 members GREEN; greek_normalize_dryrun ok=159 fixed=0 defects=0"},
 {"tool": "Rev/tools/check_tiling.py", "args": "work/W6_rows.jsonl --range Rev.11.15-Rev.13.18", "rc": 0, "result": "GREEN; 40 of 40 verses; 7 decisions; no problem"},
 {"tool": "Rev/tools/citation_sweep.py", "args": "work/W6_rows.jsonl", "rc": 0, "result": "GREEN; 0 problems; nfd_degraded 0; sbl_sigla_stripped 0; 7 zone_ref_warns (W6-004 two, W6-005 four, W6-006 one)"},
 {"tool": "Rev/tools/check_marks.py", "args": "work/W6_rows.jsonl", "rc": 0, "result": "GREEN; 7 rows checked; 0 flags; 0 warns"},
 {"tool": "Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work/W6_rows.jsonl --part W6", "rc": 0, "result": "GREEN; tiling EXACT; 0 problems; 12 warnings, each a seam pair in a refs entry read as a decimal (T3B-2, hand-inspect); hand-inspected: all 12 are seam pairs of the form C.V/C.V"},
 {"tool": "work/s3_check.py", "args": "greek", "rc": 0, "result": "143 Greek runs in the 7 rows, 143 exact substrings of the cited verse, 0 problems; C6 table over RP quotations at difference verses: 0 undisclosed; sign-verse lists equal pmarks for all 7 rows; measured claims re-measured"},
 {"tool": "work/s3_check.py", "args": "layer", "rc": 0, "result": "word rows printed for the tokens under claim; 3 twin pairs in the part with identical form and differing case or gender (13:2 twice, 13:11 once)"},
 {"tool": "work/s4_probe.py", "args": "(none)", "rc": 0, "result": "further word rows and the TBESG entries of 12 lemma keys printed; no K_AS_LEMMA_UNNUMBERED key among the Abbott-Smith entries read"},
 {"tool": "work/s5_build.py", "args": "patch", "rc": 0, "result": "each exact_correction's old text occurs exactly once in its field; 7 corrections applied to work/W6_rows_patched.jsonl"},
 {"tool": "Rev/tools/run_validator_suite.py", "args": "work/W6_rows_patched.jsonl", "rc": rc["suite"], "result": "on the corrected private copy: hard_status %s; triage_flags %s; per_check %s" % (ps["hard_status"], ps["triage_flags"], json.dumps(ps["per_check"]))},
 {"tool": "Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work/W6_rows_patched.jsonl --part W6", "rc": rc["validate"], "result": "on the corrected private copy: verdict %s; problems %d; warnings %d" % (pv["verdict"], len(pv["problems"]), len(pv["warnings"]))},
 {"tool": "Rev/tools/citation_sweep.py", "args": "work/W6_rows_patched.jsonl", "rc": rc["citation"], "result": "on the corrected private copy: %s; problems %d; zone_ref_warns %d" % (pc["status"], len(pc["problems"]), pc["zone_ref_warn_count"])},
 {"tool": "Rev/tools/check_marks.py", "args": "work/W6_rows_patched.jsonl", "rc": rc["marks"], "result": "on the corrected private copy: %s; flags %d" % (pk["status"], pk["flag_count"])},
 {"tool": "work/s5_build.py", "args": "final", "rc": 0, "result": "deliverable written with LF endings; every Greek run of the deliverable collated back to Rev_rp.txt or Rev_sbl.txt"}]
D = {"attempt_id": "rev_review_l2_w6_a1", "execution_id": "rev_review_l2_w6_a1#e1", "book": "Rev", "lane": "L2", "part": "W6",
 "model_ordered": "Fable (blind CHECKER under OW-42, as the launch message orders; the lane ran as claude-fable-5-2)",
 "rows_file": {"path": "Rev/writer_landed/W6/W6_rows.jsonl", "sha256": ROWS_SHA},
 "rows_reviewed": ORDER, "findings": F, "rows_checked": rows_checked, "target_answers": targets, "tool_runs": tool_runs,
 "greek_collation": None, "end_review": end_review,
 "summary": {"defects": sum(1 for f in F if f["kind"] == "DEFECT"), "concerns": sum(1 for f in F if f["kind"] == "CONCERN"), "by_tier": by},
 "unresolved_uncertainty": [
  {"what": "Whether FXB F03/F05 fixes one token shape per row or lists the permitted shapes. This lane read only the writer_brief_bindings key, as the brief orders.", "why_it_matters": "It decides whether L2-W6-007 is a defect of W6-005's entry [4] or no finding at all; the tool (role_tokens) accepts the entry."},
  {"what": "Whether the fuller sentence of the strategy's section 3 (number, and the subject under SBLGNT's reading) binds the row beyond section 8 rule 11, which alone was copied to the writers.", "why_it_matters": "It decides the weight of L2-W6-006."},
  {"what": "Whether the three twin pairs in end_review are among the 18 pairs of unit_02_parse_disagreements.json: that file is not pinned to this lane and was not read.", "why_it_matters": "The end review may already hold them."},
  {"what": "At 12:3 the attention word after the connective is tagged as a verb form under one Strong's number in the Byzantine set (rp:Rev.12.3:8) and as a particle in MorphGNT, whose Strong's number is UNRESOLVED with two contested keys (sbl:Rev.12.3:8). This is a difference of part of speech between two tagging schemes, not of case, gender or number, so it is not listed in end_review; two more SBLGNT tokens of the part carry an UNRESOLVED or ASSUMED field (sbl:Rev.12.12:25, sbl:Rev.13.2:13) and no row claim rests on them.", "why_it_matters": "W6-002 names the KAI_IDOU device at 12:3 but makes no parse or meaning claim on the word; the BOSS may still want the token in the end review."},
  {"what": "The suite's 305 triage flags (universals and register members) were not triaged one by one by this lane; the first of each kind was read for shape only.", "why_it_matters": "A triage flag is a question; this lens answered the Greek, witness, numbering, mark and versional questions from the bytes and did not clear the register flags."},
  {"what": "build_w6.py, the writer's script named beside the rows' MEASURED claims, is not pinned to this lane; each such claim was re-measured by work/s3_check.py instead.", "why_it_matters": "The counts hold on re-measurement; the writer's own method is unverified."},
  {"what": "The seven row records were judged from one analysis pass and written to work/items.jsonl and work/cursor.json by the final build, one line per row, rather than one at a time as each was judged.", "why_it_matters": "An interruption before the final build would have left no saved unit; none occurred."}],
 "e19_selfreport": "I ran no listing and no glob, and no existence check or recursive search: every Read, Grep and script call named one exact file path given in the brief or inside my own OUT, and no tool call named a directory. Two shell output files the harness itself persisted from my own commands were read by the exact path the harness returned.",
 "limit": "one lens; candidate-only, non-authorizing research review"}
GR = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF⸀-⸅](?:[\u0370-\u03FF\u1F00-\u1FFF⸀-⸅ ,·;.’ʼ\u0300-\u036F]*[\u0370-\u03FF\u1F00-\u1FFF⸀-⸅\u0300-\u036F])?")
runs = []
def walk(o):
    if isinstance(o, str): runs.extend(m.group(0) for m in GR.finditer(o))
    elif isinstance(o, list):
        for x in o: walk(x)
    elif isinstance(o, dict):
        for x in o.values(): walk(x)
walk(D)
allv = list(WIT["rp"].values()) + list(WIT["sbl"].values())
missing = [q for q in runs if not any(q in v for v in allv)]
D["greek_collation"] = {"strings_checked": len(runs), "all_found": not missing, "method": "work/s5_build.py final: every Greek-script run in every string of this deliverable, at any depth, tested as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt (signs kept); the Greek was sliced from those files or copied from the rows by script, never typed"}
assert not missing, missing
txt = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in txt
dp = os.path.join(OUT, "lens_L2_W6.json")
with open(dp, "wb") as fh: fh.write(txt.encode("utf-8"))
b = open(dp, "rb").read()
print("deliverable", dp, "bytes", len(b), "CR", b.count(b"\r"), "sha256", hashlib.sha256(b).hexdigest())
print("findings", len(F), D["summary"], "greek", D["greek_collation"]["strings_checked"], "layer records", sum(len(x["layer_recheck"]) for x in rows_checked), "pins", len(pins))
