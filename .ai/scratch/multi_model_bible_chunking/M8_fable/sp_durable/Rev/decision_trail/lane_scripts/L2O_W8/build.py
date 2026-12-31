"""Build lens_L2O_W8.json. All Greek in the output is sliced from the rows (already collated) or from the witness files."""
import importlib.util, json, re, hashlib, unicodedata
S = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W8"
W = OUT + r"\work"
spec = importlib.util.spec_from_file_location("rev_lib", S + r"\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); spec.loader.exec_module(rl)
wit = rl.load_witnesses(); RP, SBL = wit["rp"], wit["sbl"]
A = json.load(open(W + r"\analyze_out.json", encoding="utf-8"))
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in open(W + r"\W8_rows.jsonl", encoding="utf-8") if l.strip()}
RIDS = sorted(rows)
words, lemmas = {}, {}
f = open(S + r"\review\extracts\W8_word_study.v1.jsonl", encoding="utf-8"); f.readline()
for line in f:
    o = json.loads(line)
    (words.__setitem__(o["id"], o) if "id" in o else lemmas.__setitem__(o["key"], o))
def cv(ref): c, v = ref.split(".")[1:3]; return (int(c), int(v))
def by_parse(w, ref, pat):
    return sorted([i for i, o in words.items() if o["witness"] == w and o["ref"] == ref and re.search(pat, str((o.get("parse_code") or {}).get("value", "")))], key=lambda x: int(x.rsplit(":", 1)[1]))
def by_key(w, ref, key):
    return sorted([i for i, o in words.items() if o["witness"] == w and o["ref"] == ref and key in (o.get("lexeme_keys") or [])], key=lambda x: int(x.rsplit(":", 1)[1]))
def lr(i, fld="parse_code"):
    if i in words:
        x = words[i][fld]; return {"row": i, "field": fld, "tier": x["tier"], "src": x["src"]}
    x = lemmas[i]["headwords"]; return {"row": i, "field": "headwords", "tier": x["tier"], "src": x["src"]}
def pc(i): return words[i]["parse_code"]["value"]
def claim(rid, field, anchor):
    v = rows[rid][field]
    if isinstance(v, list):
        hit = [e for e in v if anchor in e]; assert len(hit) == 1, (rid, field, anchor); return hit[0]
    pieces = [p.strip() for p in re.split(r"(?<=\.)\s+|\n", v)]
    hit = [p for p in pieces if anchor in p]; assert len(hit) == 1, (rid, field, anchor, hit); assert hit[0] in v
    return hit[0]
REC = {r: [] for r in RIDS}
def rec(rid, field, anchor, toks, fld, verdict, fid=None, extra=()):
    for t in toks: assert t in words or t in lemmas, t
    REC[rid].append({"claim": {"field": field, "text": claim(rid, field, anchor)}, "tokens": [t for t in toks if t in words],
                     "layer_rows": [lr(t, fld if t in words else None) for t in toks] + [lr(e, f2) for e, f2 in extra],
                     "verdict": verdict, "finding_id": fid})
# ---- assertions on the layer facts the findings rest on
assert pc("rp:Rev.18.8:5") == "V-FAI-3P" and pc("rp:Rev.18.8:17") == "V-FPI-3S" and pc("rp:Rev.18.9:1") == "V-FAI-3P" and pc("rp:Rev.18.9:3") == "V-FDI-3P"
v187_2p = by_parse("rp", "Rev.18.7", r"-2P$"); assert v187_2p, "18:7 second person plural imperative expected"
assert not by_parse("rp", "Rev.18.8", r"-2[SP]$"), "18:8 carries no second-person verb"
for i in ("rp:Rev.18.21:25", "rp:Rev.18.22:11", "rp:Rev.18.22:22", "rp:Rev.18.22:31", "rp:Rev.18.23:16"): assert pc(i) == "V-APS-3S"
assert pc("rp:Rev.19.3:1") == "ADV" and pc("sbl:Rev.19.3:1").startswith("A-") and "ASN" in pc("sbl:Rev.19.3:1")
assert words["rp:Rev.19.3:1"]["token"].strip(",") == words["sbl:Rev.19.3:1"]["token"].strip(",")
assert "λεγ" in rl.skeleton(RP[(19, 1)]) and "λεγ" in rl.skeleton(RP[(19, 5)])
D = words["rp:Rev.19.3:1"]["token"].strip(" ,"); assert D in RP[(19, 3)]
p173 = by_parse("rp", "Rev.17.3", r"-1S$"); p176 = by_parse("rp", "Rev.17.6", r"-1S$"); assert p173 and p176
fall_rp = by_key("rp", "Rev.17.10", "G4098"); fall_sbl = by_key("sbl", "Rev.17.10", "G4098")
tel_rp = by_key("rp", "Rev.17.17", "G5055"); tel_sbl = by_key("sbl", "Rev.17.17", "G5055")
p1823 = by_parse("rp", "Rev.18.23", r"^P-2"); p1824 = by_parse("rp", "Rev.18.24", r"^P-(D|G)SF"); assert p1823 and p1824
# ---- layer records (step 8)
porn = ["rp:Rev.17.1:23", "rp:Rev.17.2:2", "rp:Rev.17.2:17", "rp:Rev.17.4:28", "rp:Rev.17.5:14"]
rec("W8-001", "strongest_rejected_alternative", "finds the stem of the harlot word", porn, "lemma", "HOLDS", extra=[("G4204", None), ("G4203", None), ("G4202", None)])
rec("W8-001", "device_notes", "narrates 17:3-17:6 in the first person", p173 + p176, "parse_code", "HOLDS")
rec("W8-002", "boundary_rationale", "the verb of its relative clause", ["rp:Rev.17.8:2", "rp:Rev.17.8:3", "rp:Rev.17.12:5", "rp:Rev.17.15:6", "rp:Rev.17.16:5", "rp:Rev.17.18:4"], "parse_code", "HOLDS")
rec("W8-002", "device_notes", "a verb form RP's 17:10 does not print", fall_rp + fall_sbl, "parse_code", "HOLDS")
rec("W8-003", "boundary_rationale", "a narrative verb in the first person after the second-person speech", ["rp:Rev.18.1:2", "rp:Rev.17.18:4"], "parse_code", "HOLDS")
rec("W8-003", "device_notes", "differ in one verb form", tel_rp + tel_sbl, "parse_code", "HOLDS")
rec("W8-004", "boundary_rationale", "brings a narrative verb in the first person", ["rp:Rev.18.4:1"], "parse_code", "HOLDS")
rec("W8-005", "device_notes", "plural imperative", ["sbl:Rev.18.4:8", "rp:Rev.18.4:8"], "parse_code", "HOLDS")
rec("W8-005", "boundary_rationale", "a change of addressee inside the row", ["rp:Rev.18.4:8", "rp:Rev.18.6:0"], "parse_code", "HOLDS")
rec("W8-005", "observed_substrate_signals", "third-person turn", ["rp:Rev.18.8:5", "rp:Rev.18.8:17", "rp:Rev.18.9:1", "rp:Rev.18.9:3"], "parse_code", "CONFLICTS", "L2O-W8-005")
rec("W8-006", "boundary_rationale", "addressed in the second person", v187_2p + ["rp:Rev.18.8:5", "rp:Rev.18.8:17"], "parse_code", "CONFLICTS", "L2O-W8-006")
rec("W8-006", "boundary_rationale", "a change of person (INFERRED)", ["rp:Rev.18.8:5", "rp:Rev.18.8:17", "rp:Rev.18.9:1", "rp:Rev.18.9:3"], "parse_code", "CONFLICTS", "L2O-W8-006")
rec("W8-006", "observed_substrate_signals", "change of person at 18:9", ["rp:Rev.18.8:5", "rp:Rev.18.8:17", "rp:Rev.18.9:1", "rp:Rev.18.9:3"], "parse_code", "CONFLICTS", "L2O-W8-007")
rec("W8-007", "boundary_rationale", "three second-person singular pronouns", ["rp:Rev.18.14:7", "rp:Rev.18.14:10", "rp:Rev.18.14:20"], "parse_code", "HOLDS")
rec("W8-007", "device_notes", "differs in tense", ["rp:Rev.18.11:5", "rp:Rev.18.11:7", "sbl:Rev.18.11:5", "sbl:Rev.18.11:7"], "parse_code", "HOLDS")
rec("W8-008", "boundary_rationale", "with a change of addressee", ["rp:Rev.18.20:0", "rp:Rev.18.20:3"], "parse_code", "HOLDS")
rec("W8-009", "boundary_rationale", "negated futures", ["rp:Rev.18.21:25", "rp:Rev.18.22:11", "rp:Rev.18.22:22", "rp:Rev.18.22:31", "rp:Rev.18.23:16"], "parse_code", "CONFLICTS", "L2O-W8-008")
rec("W8-009", "device_notes", "singular noun against a plural", ["rp:Rev.18.24:3", "sbl:Rev.18.24:3"], "parse_code", "HOLDS")
rec("W8-009", "boundary_rationale", "from second to third person", p1823 + p1824, "parse_code", "HOLDS")
rec("W8-010", "device_notes", "whether a second voice", ["rp:Rev.19.3:1", "sbl:Rev.19.3:1", "rp:Rev.19.3:2", "sbl:Rev.19.3:2"], "parse_code", "CONFLICTS", "L2O-W8-009")
rec("W8-011", "boundary_rationale", "first-person plural possessive", ["rp:Rev.19.1:23", "rp:Rev.19.5:10", "rp:Rev.19.6:23", "sbl:Rev.19.1:23", "sbl:Rev.19.5:10"], "parse_code", "HOLDS")
rec("W8-011", "boundary_rationale", "change of addressee, speech now directed", ["rp:Rev.19.9:1", "rp:Rev.19.9:3"], "parse_code", "HOLDS")
rec("W8-012", "observed_substrate_signals", "first-person self-naming 19:10", ["rp:Rev.19.10:14", "rp:Rev.19.10:15"], "parse_code", "HOLDS")
rec("W8-012", "device_notes", "counts the command to write", ["rp:Rev.19.9:3"], "parse_code", "HOLDS")
# ---- findings
F = []
def once(s, old): assert s.count(old) == 1, (old[:60], s.count(old)); return old
def fnd(rid, field, kind, tier, ev, old=None, new=None, reason=None):
    v = rows[rid][field]
    if old is None: corr = None
    elif isinstance(v, str): corr = {"field": field, "old": once(v, old), "new": new}
    else: corr = {"field": field, "old": v, "new": new}
    d = {"id": f"L2O-W8-{len(F) + 1:03d}", "row_id": rid, "field": field, "kind": kind, "tier": tier, "evidence": ev, "exact_correction": corr}
    if corr is None: d["no_correction_reason"] = reason
    F.append(d)
r1 = rows["W8-001"]["boundary_evidence_refs"]; e = r1[6]; assert e.count("(MEASURED)") == 1
fnd("W8-001", "boundary_evidence_refs", "CONCERN", "tier",
    ["analyze.py on Rev_rp.txt: the pi-omicron-rho-nu stem stands in 17:1, 17:2, 17:4 and 17:5 within 17:1-17:6 (MEASURED); that is a count, while the clause that the stem binds the showing is a reading of it",
     "book_strategy_Rev.md §8 rule 3: every claim carries its own tier word; an inference stated under MEASURED is stronger than its evidence"],
    old=r1, new=r1[:6] + [e.replace("(MEASURED)", "(the stem's verses MEASURED; that it binds the showing INFERRED)")] + r1[7:])
s2 = rows["W8-002"]["strongest_rejected_alternative"]; o2 = claim("W8-002", "strongest_rejected_alternative", "twelve verses") + " "
fnd("W8-002", "strongest_rejected_alternative", "CONCERN", "row",
    ["book_strategy_Rev.md §8 rule 14 (copied in the brief): 'Length and balance are never reasons.'",
     "W8-002 strongest_rejected_alternative rejects the 17:7-17:18 rival partly because the span 'would run to twelve verses'"],
    old=o2, new="")
fnd("W8-004", "strongest_rejected_alternative", "CONCERN", "wording",
    ["pmarks_Rev.json rp_paragraph_starts holds Rev.18.4 and web_paragraph_starts also holds Rev.18.4 (EXTRACTED by analyze.py)",
     "book_strategy_Rev.md §8 rule 9: never conflate an RP pilcrow, a WEB paragraph start and an SBLGNT sign; the rival sentence says only 'a paragraph mark'"],
    old="records a paragraph mark at that verse", new="records an RP pilcrow at that verse")
fnd("W8-005", "strongest_rejected_alternative", "CONCERN", "row",
    ["book_strategy_Rev.md §8 rule 14: 'Length and balance are never reasons.'",
     "W8-005 strongest_rejected_alternative rejects the 18:4-18:20 rival partly because 'such a row would run to seventeen verses'"],
    old="such a row would run to seventeen verses and because ", new="")
sg5 = rows["W8-005"]["observed_substrate_signals"]
fnd("W8-005", "observed_substrate_signals", "CONCERN", "wording",
    [f"Rev_rp.txt Rev.18.8: {RP[(18, 8)]}", "word study extract rp:Rev.18.8:5 parse_code V-FAI-3P and rp:Rev.18.8:17 V-FPI-3S; rp:Rev.18.9:1 V-FAI-3P and rp:Rev.18.9:3 V-FDI-3P (REPORTED, A:REV.csv)",
     "18:8 is already third person, so the signal 'third-person turn at 18:9' names a change of person the Greek does not make at 18:8/18:9; the signal there is a new subject (INFERRED)"],
    old=sg5, new=[x if x != "third-person turn at 18:9 (verse after)" else "new subject at 18:9 (verse after)" for x in sg5])
b6 = rows["W8-006"]["boundary_rationale"]
i0 = b6.index(", addressed in the second person"); tail = "a change of person (INFERRED)."; i1 = b6.index(tail) + len(tail)
o6 = b6[i0:i1]
G9 = "Καὶ κλαύσουσιν καὶ κόψονται ἐπ’ αὐτὴν οἱ βασιλεῖς τῆς γῆς"
assert G9 in o6 and G9 in RP[(18, 9)]
n6 = ("; the summons addresses its hearers in the second person through 18:7, but the finite verbs of 18:8 are third person, as the word study extract parses them "
      "(future indicative, third person plural and singular; REPORTED, A:REV.csv) (INFERRED). Across the edge, 18:9 brings a new subject, " + G9 +
      " (rp:Rev.18.9), whose future verbs are third person as well (REPORTED, A:REV.csv), so the seam carries a new subject and no change of person (INFERRED).")
fnd("W8-006", "boundary_rationale", "DEFECT", "row",
    [f"Rev_rp.txt Rev.18.8: {RP[(18, 8)]}", f"Rev_rp.txt Rev.18.9: {RP[(18, 9)]}",
     "word study extract: rp:Rev.18.8:5 V-FAI-3P, rp:Rev.18.8:17 V-FPI-3S, rp:Rev.18.9:1 V-FAI-3P, rp:Rev.18.9:3 V-FDI-3P (REPORTED, A:REV.csv); no second-person verb in RP 18:8 (build.py assertion); second-person plural verbs in RP 18:7: " + ", ".join(v187_2p),
     "the row offers 'a change of person' at 18:8/18:9 as the seam signal (§8 rule 6); both verses carry third-person finite verbs, so that signal is absent and only the new subject remains"],
    old=o6, new=n6)
sg6 = rows["W8-006"]["observed_substrate_signals"]
fnd("W8-006", "observed_substrate_signals", "DEFECT", "row",
    ["word study extract rp:Rev.18.8:5 V-FAI-3P, rp:Rev.18.8:17 V-FPI-3S, rp:Rev.18.9:1 V-FAI-3P (REPORTED, A:REV.csv)", "the signal 'change of person at 18:9' names a change the Greek does not make"],
    old=sg6, new=[x if x != "change of person at 18:9" else "new subject at 18:9" for x in sg6])
fnd("W8-009", "boundary_rationale", "CONCERN", "wording",
    ["word study extract rp:Rev.18.21:25, rp:Rev.18.22:11, rp:Rev.18.22:22, rp:Rev.18.22:31, rp:Rev.18.23:16 parse_code V-APS-3S, decoded Aorist Passive Subjunctive (REPORTED, A:REV.csv / C:TEGMC); the SBLGNT twins decode aorist passive subjunctive (REPORTED, B:87-Re-morphgnt.txt)",
     "the row labels these verbs 'negated futures'; the layer gives no future form among them; the signal 'negated-future series 18:21-18:23' carries the same label"],
    old="heaps up negated futures with the phrase", new="heaps up negations whose verbs the word study extract parses as aorist passive subjunctives (REPORTED, A:REV.csv), with the phrase")
n9 = ("while the word study extract parses " + D + " as an adverb on the RP side (REPORTED, A:REV.csv) and as an accusative neuter singular adjective on the SBLGNT side "
      "(REPORTED, B:87-Re-morphgnt.txt); the two parsings disagree and neither is chosen here, but neither makes the word a nominative subject, so a second speaker rests on the WEB "
      "rendering and not on the Greek, and the RP verb is third person singular where the SBLGNT verb is third person plural (REPORTED, same sources) (INFERRED)")
fnd("W8-010", "device_notes", "CONCERN", "row",
    ["word study extract rp:Rev.19.3:1 parse_code ADV (REPORTED, A:REV.csv); sbl:Rev.19.3:1 parse_code 'A- ----ASN-' (REPORTED, B:87-Re-morphgnt.txt): identical form, two parsings (end_review)",
     "rp:Rev.19.3:2 V-RAI-3S-ATT (REPORTED, A:REV.csv); sbl:Rev.19.3:2 'V- 3XAI-P--' (REPORTED, B:87-Re-morphgnt.txt)",
     "Rev_web_clean.txt Rev.19.3 holds 'A second said' (analyze.py); §8 rule 10 asks the row to argue from the Greek where the WEB departs in speaker; the row leaves a second-voice reading open on the WEB wording alone"],
    old="and whether a second voice or a second saying is meant stays open (INFERRED)", new=n9)
sg11 = rows["W8-011"]["observed_substrate_signals"]; t19 = RP[(19, 6)]; tl = t19[t19.index("κύριος"):]
fnd("W8-011", "observed_substrate_signals", "CONCERN", "wording",
    [f"Rev_rp.txt Rev.19.6 ends: {tl}", "rev_device_inventory.json kyrios_ho_theos_ho_pantokrator: verses_rp Rev.4.8, Rev.21.22; verses_sbl adds Rev.19.6 (EXTRACTED); pantokrator_any lists Rev.19.6 in both witnesses (EXTRACTED)",
     "'(SBLGNT, not RP)' is true of the family's word sequence only; RP prints the title at 19:6 with a possessive between its words, so the bare signal can read as RP lacking the title"],
    old=sg11, new=[x if x != "PANTOKRATOR_TITLE 19:6 (SBLGNT, not RP)" else "PANTOKRATOR_TITLE 19:6 (SBLGNT word sequence; RP prints the title with a possessive between its words)" for x in sg11])
FID = {d["row_id"] + "|" + d["field"]: d["id"] for d in F}
# fix finding ids in records by recomputing from F order
idmap = {"L2O-W8-005": FID["W8-005|observed_substrate_signals"], "L2O-W8-006": FID["W8-006|boundary_rationale"], "L2O-W8-007": FID["W8-006|observed_substrate_signals"],
         "L2O-W8-008": FID["W8-009|boundary_rationale"], "L2O-W8-009": FID["W8-010|device_notes"]}
for rid in RIDS:
    for r in REC[rid]:
        if r["finding_id"]: r["finding_id"] = idmap[r["finding_id"]]
# ---- C7 lexicon scan and sign-touch check
banned = ["recapitulat", "flashback", "sequel", "parallel account", "cycle restart", "preterist", "historicist", "futurist", "idealist", "millennial", "Rome", "Roman", "Nero", "papa", "Papa"]
c7 = {rid: [b for b in banned if b in json.dumps(rows[rid], ensure_ascii=False)] for rid in RIDS}
signs = json.load(open(S + r"\pmarks_Rev.json", encoding="utf-8"))["sbl_variant_sites"]
SIG = re.compile(r"[\u2E00-\u2E0F]")
touch = []
GRK = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2019 ,·.;]*[\u0370-\u03FF\u1F00-\u1FFF]")
TOK = re.compile(r"\(rp:Rev\.(\d+)\.(\d+)\)")
for rid in RIDS:
    blob = json.dumps(rows[rid], ensure_ascii=False)
    for fld in ("boundary_rationale", "device_notes", "strongest_rejected_alternative"):
        s = rows[rid][fld]
        for m in GRK.finditer(s):
            t = TOK.match(s, m.end() + 1) or TOK.match(s, m.end())
            if not t: continue
            c, v = int(t.group(1)), int(t.group(2)); ref = f"Rev.{c}.{v}"
            if ref not in signs: continue
            qs = rl.skeleton(m.group(0)).split(); toks = SBL[(c, v)].split()
            sk = [rl.skeleton(x).split() for x in toks]
            flat = [(i, w) for i, ws in enumerate(sk) for w in ws]
            for j in range(len(flat) - len(qs) + 1):
                if [w for _, w in flat[j:j + len(qs)]] == qs:
                    span = toks[flat[j][0]:flat[j + len(qs) - 1][0] + 1]
                    if any(SIG.search(x) for x in span):
                        touch.append({"row": rid, "verse": ref, "sbl_disclosed": f"sbl:{ref}" in blob})
                    break
# ---- rows_checked
step4 = {
 "W8-001": "Onset 17:1: the verse opens with the conjunction and a third-person aorist of coming with a new subject (one of the seven angels) and the DEURO_DEIXO invitation, after 16:21 closes on a causal clause about the plague: the Greek bears the seam. Close 17:6/17:7: 17:6 ends on the seer's first-person aorist of wondering; 17:7 opens with a third-person aorist of speaking and a named subject (rp:Rev.17.7:1 V-2AAI-3S, REPORTED, A:REV.csv): the Greek bears the seam (INFERRED).",
 "W8-002": "Onset 17:7 bears the seam (see W8-001). Close 17:14/17:15: 17:14 ends on a future of conquering (rp:Rev.17.14:8 V-FAI-3S); 17:15 opens with the conjunction and a present of speaking with no named subject (rp:Rev.17.15:1 V-PAI-3S) and a second-person relative clause: no new speaker in the Greek, only a renewed speech formula and a new topic, so the Greek is weak here, as the row itself says (INFERRED).",
 "W8-003": "Onset 17:14/17:15 is weak in the Greek (see W8-002). Close 17:18/18:1 (parent seam): 17:18 closes on the second-person relative clause (rp:Rev.17.18:4 V-2AAI-2S); 18:1 opens with the time phrase of meta_tauta_eidon and a first-person aorist of seeing (rp:Rev.18.1:2 V-2AAI-1S) with a new participant: the Greek bears the seam (INFERRED).",
 "W8-004": "Onset 18:1 bears the seam (see W8-003). Close 18:3/18:4: 18:3 ends on a causal clause; 18:4 opens with the conjunction and a first-person aorist of hearing (rp:Rev.18.4:1 V-AAI-1S) and another voice, a narrative verb in the first person (§8 rule 6): the Greek bears the seam (INFERRED).",
 "W8-005": "Onset 18:4 bears the seam (see W8-004). Close 18:8/18:9: 18:8 opens with an inferential phrase and its finite verbs are third-person futures (rp:Rev.18.8:5 V-FAI-3P, rp:Rev.18.8:17 V-FPI-3S); 18:9 opens with the conjunction and third-person futures with a new subject, the kings (rp:Rev.18.9:1 V-FAI-3P, rp:Rev.18.9:3 V-FDI-3P). No speech formula and no change of person: the one Greek signal is the new subject, so the Greek is weak at this seam (INFERRED; layer rows REPORTED, A:REV.csv).",
 "W8-006": "Onset 18:8/18:9: a new subject only, no change of person (finding on boundary_rationale). Close 18:10/18:11: 18:10 ends on the woe refrain and a causal clause with the one-hour phrase; 18:11 opens with the conjunction and a new subject, the merchants, with RP futures (rp:Rev.18.11:5 V-FAI-3P) where SBLGNT prints presents behind a sign (sbl:Rev.18.11:5 'V- 3PAI-P--'): the Greek bears the seam by refrain close and new subject (INFERRED).",
 "W8-007": "Onset 18:10/18:11 bears the seam (see W8-006). Close 18:16/18:17: RP 18:17 opens with a causal conjunction and the one-hour phrase that continue the traders' cry (analyze.py: one-hour phrase at 18:10, 18:17, 18:19, MEASURED), and the new subject (every steersman) enters mid-verse; at the verse boundary the Greek tells against a seam, and the row discloses this straddle (INFERRED).",
 "W8-008": "Onset 18:16/18:17: the Greek tells against a seam at the verse boundary (the causal clause continues the cry) and the new subject stands mid-verse; disclosed by the row. Close 18:20/18:21: 18:20 is a second-person singular imperative with a vocative (rp:Rev.18.20:0 V-PPM-2S, rp:Rev.18.20:3 N-VSM); 18:21 opens with the conjunction and a third-person aorist of lifting with a new subject, a strong angel (rp:Rev.18.21:1 V-AAI-3S): the Greek bears this seam. The imperative and vocative of 18:20 also give a change of addressee at 18:19/18:20, the row's named main rival (INFERRED).",
 "W8-009": "Onset 18:21 bears the seam (see W8-008). Close 18:24/19:1 (parent seam): 18:24 continues with the conjunction and a third-person aorist passive (rp:Rev.18.24:7 V-API-3S) after the second-person pronouns of 18:22-18:23; 19:1 opens with meta_tauta_ekousa, a first-person aorist of hearing: the Greek bears 18:24/19:1, and the change of person at 18:23/18:24 is the second possible ending the row names, as §8 rule 6 requires (INFERRED).",
 "W8-010": "Onset 19:1 bears the seam (parent seam; see W8-009). Close 19:4/19:5: 19:4 ends on the elders' amen and alleluia, a response by another group; 19:5 opens with the conjunction, a new subject (a voice from the throne) and a third-person aorist of going out (rp:Rev.19.5:5 V-2AAI-3S) with a speech participle: the Greek bears the seam (INFERRED).",
 "W8-011": "Onset 19:5 bears the seam (see W8-010). Close 19:8/19:9: 19:8 ends on an explanatory clause with the particle of explanation; 19:9 opens with the conjunction, a third-person present of speaking to the seer (rp:Rev.19.9:1 V-PAI-3S) and a second-person singular imperative to write (rp:Rev.19.9:3 V-AAM-2S): a change of addressee, so the Greek bears the seam. The WEB closing quotation mark at 19:7 is no evidence (§8 rule 9), and the row does not use it as such (INFERRED).",
 "W8-012": "Onset 19:9 bears the seam (see W8-011). Close 19:10/19:11: 19:10 ends on the redirecting imperative; 19:11 opens with the conjunction and a first-person aorist of seeing (kai_eidon in rev_device_inventory.json, EXTRACTED; the §5 kai eidon run) with an RP pilcrow at 19:11: the Greek bears the seam (INFERRED).",
}
step7 = {
 "W8-001": "Greek readings are tiered INFERRED, device listings EXTRACTED; the harlot-stem count is MEASURED and re-measured equal by analyze.py, but refs[6] puts the inference that the stem binds the showing under MEASURED (finding).",
 "W8-006": "The one-hour count is MEASURED and re-measured equal (18:10, 18:17, 18:19); the person labels are INFERRED, and the layer contradicts the 'second person' and 'change of person' labels at 18:8/18:9 (findings).",
 "W8-009": "The phrase count (three in 18:22, two in 18:23) re-measured equal by analyze.py; the label 'negated futures' is INFERRED in its sentence, and the layer parses the verbs as aorist passive subjunctives (finding, wording).",
 "W8-010": "The verb-form count (18:20, 19:2) re-measured equal; device listings EXTRACTED and confirmed in rev_device_inventory.json (VISION_META_TAUTA includes meta_tauta_ekousa at 19:1; DOXOLOGY includes eis_tous_aionas_ton_aionon at 19:3).",
 "W8-011": "The possessive count (19:1, 19:5, 19:6) re-measured equal on RP; SBLGNT has no such possessive at 19:6 (its verse differs there), which the count does not say; tier words otherwise match their evidence.",
 "W8-012": "Counts re-measured equal by analyze.py: command to write in 12 verses (1:11 1:19 2:1 2:8 2:12 2:18 3:1 3:7 3:14 14:13 19:9 21:5), refusal formula in 19:10 and 22:9, no angel stem in 19:1-19:10, angel stem at 17:1 17:7 18:1 18:21; the speaker is written contested with the signal quoted (§8 rule 7).",
}
std7 = "Greek readings in this row are tiered INFERRED, device and mark listings EXTRACTED, and each MEASURED count it cites was re-measured equal by analyze.py; no tier word stronger than its evidence was found."
counts = {"W8-002": "relative-clause verb at 17:8 17:12 17:15 17:16 17:18 re-measured equal", "W8-003": "renewed speech formula in 8 verses (10:9 17:15 19:9 19:10 21:5 22:6 22:9 22:10) re-measured equal",
          "W8-004": "the verb of falling once in RP 18:2 and twice in SBLGNT 18:2, re-measured equal", "W8-005": "the WEB quotation opened at 18:4 has no closing mark before 18:20 (analyze.py counts), re-measured equal",
          "W8-007": "three second-person singular pronouns in RP 18:14, re-measured equal and parsed P-2GS by the layer", "W8-008": "one-hour phrase and verb of judging counts re-measured equal"}
for k2, v2 in counts.items(): step7.setdefault(k2, std7 + " " + v2 + ".")
rows_checked = []
items_path = W + r"\items.jsonl"; open(items_path, "w", encoding="utf-8", newline="\n").close()
for n, rid in enumerate(RIDS, 1):
    r = rows[rid]; mk = A["marks"][rid]; c6 = [x for x in A["c6_noncontiguous"] if x["row"] == rid]
    tch = [x for x in touch if x["row"] == rid]
    a, b = r["span"].split("-")
    s2 = (f"Sign verses in span (pmarks_Rev.json, EXTRACTED): {', '.join(mk['sign_verses']) or 'none'}; each is named in the row: {mk['sign_verses'] == mk['sign_verses_listed_in_row']}. "
          f"RP/SBLGNT difference verses in span: {', '.join(mk['diff_verses']) or 'none'}. RP quotations at a difference verse that are not contiguous in SBLGNT (analyze.py skeleton test): {len(c6)}, "
          f"each with an sbl: token and SBLGNT wording at that verse: {all(x['row_has_sbl_token_at_verse'] for x in c6)}. RP quotations whose words fall on a signed SBLGNT word (build.py): {len(tch)}, "
          f"disclosed: {all(x['sbl_disclosed'] for x in tch) if tch else 'n/a'}. No rival is rejected on a word SBLGNT lacks.")
    s3 = f"Span {r['span']} is on the WEB face at offset zero; tokens name no 12:18 and no web:/rp: token falls there; the row neither holds 13:1 nor ends at 12:17, so §8 rule 11 is not engaged; citation_sweep.py GREEN and check_tiling.py GREEN on the copy."
    ms = [f"first verse {a}: RP verse-start pilcrow {mk['first_rp_start']}", f"interior RP starts: {mk['interior_rp_starts'] or 'none'}", f"verse after {mk['after']}: RP pilcrow {mk['after_rp_start']}",
          f"RP mid-verse pilcrows in span or after: {mk['rp_mid_in_span_or_after'] or 'none'}"]
    s5 = "pmarks_Rev.json (EXTRACTED, analyze.py): " + "; ".join(ms) + ". Every RP pilcrow of this disclosure set that exists is stated in the row and no mark the row claims is absent from the file; check_marks.py GREEN (0 flags)."
    if rid in ("W8-004", "W8-010"): s5 += f" {a} is a chapter's first verse; the row draws nothing from the absence of a pilcrow there."
    if rid == "W8-004": s5 += " The rival sentence says 'a paragraph mark' at 18:4 without naming its type (finding)."
    s6 = "rev_web_departures.v1.json lists no departure in 17:1-19:11 (EXTRACTED, analyze.py: 0 entries)."
    s6 += {"W8-004": " The WEB doubling at 18:2 is disclosed with RP and SBLGNT counts; it is not offered as Greek evidence.",
           "W8-005": " WEB quotation marks are disclosed as an editor's reading, not a witness (§8 rule 9).",
           "W8-007": " The WEB present at 18:11 is disclosed against RP's futures; it is not offered as Greek evidence.",
           "W8-010": " At 19:3 the WEB 'A second said' gives a speaker the Greek parsings do not support, and the row leaves that reading open on the WEB alone (finding).",
           "W8-011": " The WEB closing quotation at 19:7 is reported as a rival's ground, not as Greek evidence."}.get(rid, " No WEB-only feature is offered as Greek evidence in this row.")
    recs = REC[rid]
    s8 = (f"{len(recs)} grammar, lemma or meaning claims re-checked against the word study extract: " + ", ".join(f"{x['verdict']}" for x in recs) + ".") if recs else "The row makes no grammar, lemma or meaning claim; layer_recheck is empty."
    checks = [{"step": "1 splices", "result": f"{A['collation']['per_row'][rid]} Greek strings in this row byte-collate in the verse each cites (analyze.py against Rev_rp.txt and Rev_sbl.txt); 0 missing."},
              {"step": "2 witness differences", "result": s2}, {"step": "3 numbering and the standing clause", "result": s3},
              {"step": "4 the seam in Greek, from both sides", "result": step4[rid]}, {"step": "5 marks in both directions", "result": s5},
              {"step": "6 the versional face", "result": s6}, {"step": "7 tiers on Greek claims", "result": step7.get(rid, std7)}, {"step": "8 layer re-check", "result": s8}]
    ent = {"row_id": rid, "checks": checks, "layer_recheck": recs}
    rows_checked.append(ent)
    with open(items_path, "a", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(ent, ensure_ascii=False) + "\n")
    json.dump({"next": RIDS[n] if n < len(RIDS) else "DONE", "saved": n}, open(W + r"\cursor.json", "w", encoding="utf-8", newline="\n"))
targets = [
 {"target": "17:1-19:10 Babylon and the 18:9-19 dirge; 19:11-20:15 the seven 'and I saw' visions and the recapitulation question", "rows": RIDS, "follows_disposition": True,
  "evidence": ["P29 = W8-001..W8-003, P30 = W8-004..W8-009, P31 = W8-010..W8-012; no row straddles 17:18/18:1 or 18:24/19:1 (check_tiling.py and _validate_writer_part_rev.py GREEN on the copy)",
               "the laments are rows inside P30 that end on or after their woe refrain verses: W8-006 ends 18:10, W8-007 ends 18:16, W8-008 ends 18:20 after the refrain of 18:19 (woe_ouai at 18:10 18:16 18:19, rev_device_inventory.json, EXTRACTED); the RP cry of 18:16 runs into 18:17 by a causal clause, a straddle W8-007 and W8-008 disclose",
               "kai_eidon in W8 stands at 17:3 and 17:6 (EXTRACTED), both inside W8-001; the 19:11 run lies in W9 and is named only as W8-012's verse after",
               "C7 lexicon scan (build.py) over all 12 rows: no banned event-order or school or referent word: " + json.dumps({k3: v3 for k3, v3 in c7.items() if v3}) ]},
 {"target": "hymns as unit closers at every candidate seam; the four 'in the Spirit' markers", "rows": ["W8-001", "W8-010", "W8-011", "W8-012"], "follows_disposition": True,
  "evidence": ["W8-011 is typed hymn and opens at 19:5, whose RP verse carries a speech participle (build.py assertion on Rev_rp.txt); its end sentence names a change of addressee at 19:9 (C2)",
               "P31 opens at 19:1 with W8-010, typed throne_scene, whose onset rests on meta_tauta_ekousa (in VISION_META_TAUTA, EXTRACTED), not on the hymn; RP 19:1 carries a speech-introducing form (build.py assertion), so the hymn of 19:1-19:4 has its form in its first verse",
               "the 17:3 marker (en_pneumati, EXTRACTED) stands inside W8-001 and opens no row; the row treats it as corroborating the one showing, not as a layer"]}]
tool_runs = [
 {"tool": "sha256sum (Git Bash)", "args": "26 pinned inputs + the row copy", "rc": 0, "result": "26 of 26 pins match the brief; copy 451afa33...2481"},
 {"tool": "SP/Rev/tools/run_validator_suite.py", "args": "work/W8_rows.jsonl", "rc": 0, "result": "hard_status GREEN; 175 triage flags (universals FLAGS, register FLAGS); others GREEN; report written beside the copy"},
 {"tool": "SP/Rev/tools/check_tiling.py", "args": "work/W8_rows.jsonl --range Rev.17.1-Rev.19.10", "rc": 0, "result": "GREEN; 52 of 52 verses, 12 decisions, 0 problems"},
 {"tool": "SP/Rev/tools/citation_sweep.py", "args": "work/W8_rows.jsonl", "rc": 0, "result": "GREEN; 0 problems"},
 {"tool": "SP/Rev/tools/check_marks.py", "args": "work/W8_rows.jsonl", "rc": 0, "result": "GREEN; 12 rows citing marks, 0 flags, 0 warns"},
 {"tool": "SP/Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work/W8_rows.jsonl --part W8", "rc": 0, "result": "GREEN; tiling EXACT, 0 problems, 0 warnings"},
 {"tool": "work/analyze.py (imports rev_lib)", "args": "none", "rc": 0, "result": f"collation {A['collation']['checked']} strings, {A['collation']['byte_ok']} byte-found, 0 missing; 19 RP quotations at difference verses not contiguous in SBLGNT, all with SBLGNT disclosed; 0 departures in 17-19; part-wide twin case/gender/number disagreements on identical forms: {len(A['parse_disagreements_part'])}"},
 {"tool": "work/lookup2.py", "args": "none", "rc": 0, "result": "23 word-row lookups in the W8 extract (punctuation-stripped match)"},
 {"tool": "work/build.py (imports rev_lib)", "args": "none", "rc": 0, "result": f"{len(F)} findings with corrections whose old text occurs once; {sum(len(v) for v in REC.values())} layer records; sign-touch check {len(touch)} hits, all disclosed: {all(x['sbl_disclosed'] for x in touch)}"}]
end_review = [{"rule": "parse_disagreement", "row_id": "W8-010", "tokens": ["rp:Rev.19.3:1", "sbl:Rev.19.3:1"], "layer_rows": ["rp:Rev.19.3:1", "sbl:Rev.19.3:1"],
               "what": f"identical form {D}: RP parse_code ADV (REPORTED, A:REV.csv, decoded Adverb by C:TEGMC); SBLGNT parse_code 'A- ----ASN-' (REPORTED, B:87-Re-morphgnt.txt, decoded adjective accusative singular neuter). The parsings disagree; neither is chosen."}]
by = {"byte": 0, "row": 0, "tier": 0, "wording": 0}
for d in F: by[d["tier"]] += 1
deliv = {"attempt_id": "rev_review_l2o_w8_a1", "execution_id": "rev_review_l2o_w8_a1#e1", "book": "Rev", "lane": "L2O", "part": "W8", "model_ordered": "claude-opus-5-5",
         "rows_file": {"path": "sp_durable/Rev/writer_landed/W8/W8_rows.jsonl", "sha256": hashlib.sha256(open(W + r"\W8_rows.jsonl", "rb").read()).hexdigest()},
         "rows_reviewed": RIDS, "findings": F, "rows_checked": rows_checked, "target_answers": targets, "tool_runs": tool_runs,
         "greek_collation": None, "end_review": end_review,
         "summary": {"defects": sum(d["kind"] == "DEFECT" for d in F), "concerns": sum(d["kind"] == "CONCERN" for d in F), "by_tier": by},
         "unresolved_uncertainty": [
            {"what": "m_w8.py, the writer's script behind the rows' MEASURED counts, is not pinned to this lane", "why_it_matters": "every such count was re-measured by analyze.py on Rev_rp.txt and matched; the script itself was not read"},
            {"what": "the 175 triage flags of the validator suite (universals, register) were not adjudicated one by one", "why_it_matters": "they are questions for the form and register lenses; none is a HARD failure"},
            {"what": "the content of each SBLGNT sign is UNAVAILABLE (no apparatus staged)", "why_it_matters": "sign verses are listed as bare locations; a sign without a byte difference is a variant site of unknown content"},
            {"what": "the 18:16/18:17 and 18:19/18:20 edges: the Greek tells against a seam at 18:16/18:17 and offers a change of addressee at 18:19/18:20", "why_it_matters": "both edges are disclosed and graded medium_low or low; the choice between them is the BOSS's, not this lens's"}],
         "e19_selfreport": "This lane ran no listing and no glob: no ls, find, Glob or directory-path Grep/Read; every file was opened by the exact path the brief names, and outputs were written only under the OUT directory.",
         "limit": "one lens; candidate-only, non-authorizing research review"}
# ---- collate every Greek run in the deliverable
GR = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2019\u2E00-\u2E0F]*(?:[ ,·;.\u2E00-\u2E0F]+[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E0F][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2019\u2E00-\u2E0F]*)*")
alltxt = "\n".join(list(RP.values()) + list(SBL.values()))
n = 0; bad = []
def walk(o):
    global n
    if isinstance(o, str):
        for m in GR.finditer(o):
            q = m.group(0).strip(" ,.;·")
            if not q: continue
            n += 1
            if q not in alltxt: bad.append(q[:80])
    elif isinstance(o, list):
        for x in o: walk(x)
    elif isinstance(o, dict):
        for x in o.values(): walk(x)
walk(deliv)
deliv["greek_collation"] = {"strings_checked": n, "all_found": not bad, "method": "build.py: every Greek-script run in the finished deliverable tested as an exact substring of Rev_rp.txt or Rev_sbl.txt (signs kept); the rows' own runs were first tested against their cited verse by analyze.py (171 of 171 byte-found)"}
assert not bad, bad
txt = json.dumps(deliv, ensure_ascii=False, indent=1)
assert "\r" not in txt
open(OUT + r"\lens_L2O_W8.json", "w", encoding="utf-8", newline="\n").write(txt + "\n")
print("findings", len(F), deliv["summary"], "records", sum(len(v) for v in REC.values()), "touch", len(touch), "greek", n, "c7", {k3: v3 for k3, v3 in c7.items() if v3})
print("sha256", hashlib.sha256((txt + "\n").encode("utf-8")).hexdigest())
