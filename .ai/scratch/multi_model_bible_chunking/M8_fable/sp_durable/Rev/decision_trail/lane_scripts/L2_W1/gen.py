import json, re, sys, hashlib, importlib.util, copy
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUTD = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W1"
OUT = OUTD + r"\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
W = rev_lib.load_witnesses(); rp = W["rp"]; sbl = W["sbl"]
VS = [(1, i) for i in range(1, 21)] + [(2, 1)]
rows_bytes = open(OUT + r"\W1_rows.jsonl", "rb").read()
rows_sha = hashlib.sha256(rows_bytes).hexdigest()
assert rows_sha == "5ca16193a90a074873b56a58138c2aa6fc0f05de8740024ac8716e9fc8bd54d0"
rows = [json.loads(l) for l in rows_bytes.decode("utf-8").split("\n") if l.strip()]
R = {r["decision_id"]: r for r in rows}
words = {}; lemmas = {}
with open(SP + r"\Rev\review\extracts\W1_word_study.v1.jsonl", encoding="utf-8") as f:
    for n, line in enumerate(f):
        ob = json.loads(line)
        if n == 0: continue
        if "token" in ob: words[ob["id"]] = ob
        else: lemmas[ob["key"]] = ob

def G(wit, c, v, i, n=1, strip=True):
    line = (rp if wit == "rp" else sbl)[(c, v)]
    s = " ".join(line.split()[i:i + n])
    if strip: s = s.rstrip(",.;\u00b7\u0387")
    assert s and s in line, (wit, c, v, i, n)
    return s
def sl(rid, field, start, end=None):
    s = R[rid][field]; assert isinstance(s, str)
    i = s.index(start)
    j = i + len(start) if end is None else s.index(end, i) + len(end)
    t = s[i:j]; assert s.count(t) >= 1
    return t
def wr(wid, field):
    w = words[wid]; f = w[field]
    return {"row": wid, "field": field + "=" + (f.get("summary") or (json.dumps(f["value"], ensure_ascii=False) if not isinstance(f["value"], str) else f["value"]) if f.get("value") is not None else "null"), "tier": f["tier"], "src": f.get("src", f.get("why", ""))}
def wp(wid):  # parse_code
    w = words[wid]; f = w["parse_code"]
    return {"row": wid, "field": "parse_code=" + f["value"], "tier": f["tier"], "src": f["src"]}
def wl(wid):
    w = words[wid]; f = w["lemma"]
    return {"row": wid, "field": "lemma", "tier": f["tier"], "src": f["src"]}
def lr(key):
    e = lemmas[key]["lexicon"]["tbesg"][0]
    return {"row": key, "field": "lexicon.tbesg[0].columns.gloss=" + e["columns"]["gloss"] + " (" + e["key"] + ")", "tier": e["tier"], "src": e["src"]}
def tw(wid):
    t = words[wid]["twin"]["value"]; return t
def both(wid):
    out = [wp(wid)]
    t = tw(wid)
    if t: out.append(wp(t))
    return out

# ---------- collation over the rows
GR2 = re.compile(r"[\u2e00-\u2e05]?[\u0370-\u03ff\u1f00-\u1fff](?:[\u0370-\u03ff\u1f00-\u1fff\u2019\u02bc ,\u00b7;\u2e00-\u2e05\u2014]*[\u0370-\u03ff\u1f00-\u1fff\u2019\u02bc\u2e00-\u2e05])?")
CIT = re.compile(r"^\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
HEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
def strings(x, path=""):
    if isinstance(x, str): yield path, x
    elif isinstance(x, list):
        for i, y in enumerate(x): yield from strings(y, path + "[%d]" % i)
    elif isinstance(x, dict):
        for k, y in x.items(): yield from strings(y, path + "/" + k)
def collate_row(r):
    n = 0; bad = []; uncited = 0
    for k, v in r.items():
        for p, s in strings(v, k):
            head = HEAD.match(s) if k == "boundary_evidence_refs" else None
            for m in GR2.finditer(s):
                q = m.group(0); n += 1
                c = CIT.match(s[m.end():])
                if c: wit, cv = c.group(1), (int(c.group(2)), int(c.group(3)))
                elif head and head.group(1) in ("rp", "sbl"): wit, cv = head.group(1), (int(head.group(2)), int(head.group(3)))
                else: wit, cv = None, None; uncited += 1
                if wit: ok = q in (rp if wit == "rp" else sbl).get(cv, "")
                else: ok = any(q in rp[v2] or q in sbl[v2] for v2 in VS)
                if not ok: bad.append((p, q))
    return n, bad, uncited
COL = {rid: collate_row(r) for rid, r in R.items()}
assert all(not c[1] for c in COL.values()), COL

# ---------- findings
findings = []
def F(row, field, kind, tier, evidence, corr=None, reason=None):
    fid = "L2-W1-%03d" % (len(findings) + 1)
    d = {"id": fid, "row_id": row, "field": field, "kind": kind, "tier": tier, "evidence": evidence, "exact_correction": None}
    if corr is not None:
        old, new = corr
        cur = R[row][field]
        if isinstance(cur, str): assert cur.count(old) == 1, (fid, cur.count(old))
        else: assert cur == old, fid
        d["exact_correction"] = {"field": field, "old": old, "new": new}
    else:
        d["no_correction_reason"] = reason
    findings.append(d); return fid

f1 = F("W1-002", "strongest_rejected_alternative", "CONCERN", "wording",
  ["Rev_rp.txt Rev.1.8: the speech formula is " + G("rp", 1, 8, 7, 4) + "; extract row rp:Rev.1.8:7 parse_code V-PAI-3S (REPORTED, A:REV.csv) and its twin sbl:Rev.1.8:7 V- 3PAI-S-- (REPORTED, B:87-Re-morphgnt.txt): the formula's verb is third person singular in both parsings (work/s4.py output).",
   "The first person of 1:8 belongs to the saying (rp:Rev.1.8:1, V-PAI-1S), not to the formula; the phrase 'the first-person speech formula of 1:8' joins the two labels."],
  ("the first-person speech formula of 1:8", "the first-person saying of 1:8 with its speech formula"))
assert R["W1-002"]["device_notes"].count("rp:Rev.1.5") == 1
f2 = F("W1-002", "device_notes", "CONCERN", "wording",
  ["work/s3.py (R10 arm) and work/s5.py on work/W1_rows.jsonl: the row carries exactly one rp:Rev.1.5 quotation, in device_notes, and it is the disclosed reading " + G("rp", 1, 5, 22, 6) + ", whose skeleton is NOT contiguous in Rev_sbl.txt Rev.1.5 (SBLGNT prints " + G("sbl", 1, 5, 22, 6, strip=False) + ").",
   "No RP word of 1:5 is quoted as seam evidence anywhere in the row, so the sentence 'The RP words quoted at 1:4 and 1:5 as seam evidence stand contiguously and without a sign' has no object at 1:5, and read of the only RP words quoted there it is contradicted by the bytes. At 1:4 the seam-evidence quotations (words 0-3 and 8-11 of Rev_rp.txt Rev.1.4) are contiguous and unsigned in SBLGNT (s3.py)."],
  ("quoted at 1:4 and 1:5 as seam evidence", "quoted at 1:4 as seam evidence"))
old_list = R["W1-003"]["boundary_evidence_refs"]
ent = old_list[3]
mid = " in the first person with the speech formula "; suf = " in rev_device_inventory.json (EXTRACTED)"
assert ent.count(mid) == 1 and ent.endswith(suf) and ent.startswith("rp:Rev.1.8 [WARRANT-close:far] ALPHA_OMEGA ")
head_, tail_ = ent.split(mid)
new_ent = head_ + " in rev_device_inventory.json (EXTRACTED)," + mid + tail_[:-len(suf)] + " (INFERRED)"
new_list = list(old_list); new_list[3] = new_ent
f3 = F("W1-003", "boundary_evidence_refs", "CONCERN", "tier",
  ["Entry [3] of boundary_evidence_refs puts 'in the first person with the speech formula' under the one tier word EXTRACTED with rev_device_inventory.json as its file. work/s3.py (KEYHIT arm) over rev_device_inventory.json: the formula keys whose verses_rp hold Rev.1.8 are ho_on_kai_ho_en_kai_ho_erchomenos, ho_on_kai_ho_en_short, pantokrator_any, alpha_omega, ego_eimi_to_alpha and rom_ego_eimi; no key records the speech formula " + G("rp", 1, 8, 7, 4) + " there.",
   "The row's own boundary_rationale gives the same label the tier INFERRED ('names its speaker with the formula ... (INFERRED)'), and book_strategy_Rev.md §8 rule 3 makes a grammatical label INFERRED; only ALPHA_OMEGA at 1:8 is EXTRACTED from the inventory (ALPHA_OMEGA_PAIRS = 1:8, 21:6, 22:13, work/s4.py)."],
  (old_list, new_list))
f4 = F("W1-005", "boundary_rationale", "CONCERN", "row",
  ["boundary_rationale: 'Against the close: the voice of 1:10 stays the object of the verb at 1:12, and there is no RP pilcrow at 1:12 according to pmarks_Rev.json (EXTRACTED).' The denial is true on the bytes (pmarks_Rev.json rp_paragraph_starts holds Rev.1.4, Rev.1.8, Rev.1.9 and no other verse of chapter 1; work/s2.py json_dump), but the row offers the absence of a mark as evidence against its own seam.",
   "This lens's step 5 says the absence of a mark is never counter-evidence; book_strategy_Rev.md §8 rule 9 bars a conclusion from absence only at a chapter's first verse, so the strategy does not settle it. The same weight is given to absence in two confidence sentences: W1-002 'Confidence is medium because the close has no RP mark' and W1-006 'Confidence is medium because neither edge carries an RP mark'."],
  None, "Whether the absence of an RP pilcrow may be weighed against a seam or lower a confidence is not settled by the binding strategy (rule 9 speaks only of a chapter's first verse); the BOSS must rule before any wording can be fixed, and the same ruling would govern the confidence sentences of W1-002 and W1-006.")
f5 = F("W1-006", "boundary_rationale", "CONCERN", "wording",
  ["Rev_rp.txt Rev.1.16 holds the finite verb " + G("rp", 1, 16, 25) + " inside the description: extract row rp:Rev.1.16:25 parse_code V-PAI-3S (REPORTED, A:REV.csv), twin sbl:Rev.1.16:25 V- 3PAI-S-- (REPORTED, B:87-Re-morphgnt.txt). work/s5.py lists every verb-coded RP token of 1:13-1:16: five participles (rp:Rev.1.13:9, rp:Rev.1.13:12, rp:Rev.1.15:9, rp:Rev.1.16:1, rp:Rev.1.16:17) and this one finite verb.",
   "So 'in participles and verbless clauses' is not exact for 1:16; the second half of the sentence holds: no first-person verb stands in 1:13-1:16 and the next is rp:Rev.1.17:2 (V-2AAI-1S)."],
  ("in participles and verbless clauses, and the next", "in participles and verbless clauses, with one third-person finite verb in the comparison that ends 1:16, and the next"))
f6 = F("W1-007", "strongest_rejected_alternative", "CONCERN", "row",
  ["The rival seam 1:19/1:20 is turned down partly because the opening words of 1:20 'continue the command of 1:19 as its object (INFERRED)'. The layer labels the noun of " + G("rp", 1, 20, 0, 2) + " nominative in both editions: rp:Rev.1.20:1 parse_code N-NSN (REPORTED, A:REV.csv; decode 'Noun Nominative Singular Neuter', C:TEGMC) and sbl:Rev.1.20:1 N- ----NSN- (REPORTED, B:87-Re-morphgnt.txt). The two parsings agree with each other and contradict 'object' (work/s5.py).",
   "The form is one that serves both cases, and the coordinated phrase " + G("rp", 1, 20, 12, 3) + " in the same verse is accusative in both parsings (rp:Rev.1.20:14 N-APF; sbl:Rev.1.20:14 N- ----APF-), which is the evidence for the row's reading; the row cites neither fact. Punctuation differs too: Rev_rp.txt Rev.1.19 ends " + G("rp", 1, 19, 11, 1, strip=False) + " and Rev_sbl.txt Rev.1.19 ends " + G("sbl", 1, 19, 11, 1, strip=False) + ", so SBLGNT closes the sentence before 1:20 and RP does not. The row may stand, but its ground is a contested case reading, not a plain one."],
  ("continue the command of 1:19 as its object (INFERRED)", "may continue the command of 1:19 as its object, though both staged parsings label the noun nominative (REPORTED), so its case is a reading (INFERRED)"))
oldm = "RP pilcrow mid-verse at 2:1, recorded at offset 41 before TADE_LEGEI, following pmarks_Rev.json (EXTRACTED)."
f7 = F("W1-007", "device_notes", "CONCERN", "row",
  ["pmarks_Rev.json rp_paragraph_midverse Rev.2.1 = 41 and rp_paragraph_midverse_without_start holds Rev.2.1; work/s3.py: the first 41 characters of Rev_rp.txt Rev.2.1 are the commission words " + G("rp", 2, 1, 0, 7) + " with their comma and space, and character 41 opens " + G("rp", 2, 1, 7, 2) + ". The one RP mark of the verse therefore stands AFTER the formula on which the row rests its close ('rests on the commission formula on its far side').",
   "book_strategy_Rev.md §8 rule 9 asks a row to say what it concludes from each disclosed mark. The row discloses the mark and its offset but concludes nothing from it, and its 'Against the close' sentence does not name that RP's division falls inside 2:1, past the commission words. A mark at an offset inside verse N does not divide N-1 from N."],
  (oldm, oldm + " That mark stands inside 2:1, after the commission words, so the division RP marks falls after the formula this close rests on (INFERRED)."))

# ---------- layer recheck
def LC(rid, field, start, end, tokens, lrows, verdict, fid=None):
    return {"claim": {"field": field, "text": sl(rid, field, start, end)}, "tokens": tokens, "layer_rows": lrows, "verdict": verdict, "finding_id": fid}
LRC = {
"W1-001": [
 LC("W1-001", "boundary_rationale", "1:1-1:2 speak of the seer in the third person", "(rp:Rev.1.4) (INFERRED)", ["rp:Rev.1.1:27", "rp:Rev.1.4:0", "rp:Rev.1.4:9"], both("rp:Rev.1.1:27") + both("rp:Rev.1.4:0") + both("rp:Rev.1.4:9") + [wr("rp:Rev.1.4:9", "parse_decoded")], "HOLDS"),
 LC("W1-001", "boundary_rationale", "it ends on the reason clause", "(rp:Rev.1.3) (INFERRED)", ["rp:Rev.1.3:17"], both("rp:Rev.1.3:17") + [lr("G1063")], "HOLDS"),
 LC("W1-001", "boundary_rationale", "That clause answers the time words of the title verse", "(rp:Rev.1.1)", ["rp:Rev.1.1:16", "rp:Rev.1.3:18"], both("rp:Rev.1.1:16") + both("rp:Rev.1.3:18") + [lr("G5034"), lr("G2540")], "HOLDS"),
],
"W1-002": [
 LC("W1-002", "boundary_rationale", "1:7 opens with", "no speech-introducing form (INFERRED)", ["rp:Rev.1.7:1"], both("rp:Rev.1.7:1"), "HOLDS"),
 LC("W1-002", "strongest_rejected_alternative", "the first-person speech formula of 1:8", None, ["rp:Rev.1.8:7", "rp:Rev.1.8:1"], both("rp:Rev.1.8:7") + both("rp:Rev.1.8:1"), "CONFLICTS", f1),
 LC("W1-002", "device_notes", "where SBLGNT prints", "without the noun", ["rp:Rev.1.4:13"], [wp("rp:Rev.1.4:13"), {"row": "rp:Rev.1.4:13", "field": "twin=null (rule W1)", "tier": words["rp:Rev.1.4:13"]["twin"]["tier"], "src": "rule W1"}], "HOLDS"),
 LC("W1-002", "device_notes", "follows RP", "verb here", ["rp:Rev.1.5:23", "sbl:Rev.1.5:23"], [wp("rp:Rev.1.5:23"), wl("rp:Rev.1.5:23"), lr("G3068"), wp("sbl:Rev.1.5:23"), wl("sbl:Rev.1.5:23")], "HOLDS"),
],
"W1-003": [
 LC("W1-003", "boundary_rationale", "1:8 turns to the first person", "(rp:Rev.1.8)", ["rp:Rev.1.8:0", "rp:Rev.1.8:1"], both("rp:Rev.1.8:0") + both("rp:Rev.1.8:1"), "HOLDS"),
 LC("W1-003", "boundary_rationale", "though the verse speaks of a third person", None, ["rp:Rev.1.7:1", "rp:Rev.1.7:6", "rp:Rev.1.7:7"], both("rp:Rev.1.7:1") + both("rp:Rev.1.7:6") + both("rp:Rev.1.7:7"), "HOLDS"),
 LC("W1-003", "strongest_rejected_alternative", "their shared verb of coming would favour", "(rp:Rev.1.8) (INFERRED)", ["rp:Rev.1.7:1", "rp:Rev.1.8:18"], [wl("rp:Rev.1.7:1"), wl("rp:Rev.1.8:18"), wr("rp:Rev.1.7:1", "strongs"), wr("rp:Rev.1.8:18", "strongs"), lr("G2064")], "HOLDS"),
 LC("W1-003", "device_notes", "the doxology, which speaks in the first person plural", "(rp:Rev.1.6) (INFERRED)", ["rp:Rev.1.6:2"], both("rp:Rev.1.6:2") + [wr("rp:Rev.1.6:2", "parse_decoded")], "HOLDS"),
 LC("W1-003", "device_notes", "heads the verse with no speech formula and no first-person self-naming", None, ["rp:Rev.1.7:0", "rp:Rev.1.7:1", "rp:Rev.1.7:6", "rp:Rev.1.7:13", "rp:Rev.1.7:15"], [wp(x) for x in ("rp:Rev.1.7:0", "rp:Rev.1.7:1", "rp:Rev.1.7:6", "rp:Rev.1.7:13", "rp:Rev.1.7:15")] + [wp("sbl:Rev.1.7:0")], "HOLDS"),
],
"W1-004": [
 LC("W1-004", "boundary_rationale", "1:8 opens in the first person", "(rp:Rev.1.8)", ["rp:Rev.1.8:0", "rp:Rev.1.8:1"], both("rp:Rev.1.8:0") + both("rp:Rev.1.8:1"), "HOLDS"),
 LC("W1-004", "boundary_rationale", "It names its speaker inside the verse with", "a speech formula (INFERRED)", ["rp:Rev.1.8:7", "rp:Rev.1.8:8", "rp:Rev.1.8:10"], both("rp:Rev.1.8:7") + both("rp:Rev.1.8:8") + both("rp:Rev.1.8:10") + [lr("G3004")], "HOLDS"),
 LC("W1-004", "boundary_rationale", "speaks of its subject in the third person (INFERRED)", None, ["rp:Rev.1.7:1", "rp:Rev.1.7:6"], both("rp:Rev.1.7:1") + both("rp:Rev.1.7:6"), "HOLDS"),
 LC("W1-004", "boundary_rationale", "That is a new first-person self-naming that begins narrative", None, ["rp:Rev.1.9:0", "rp:Rev.1.9:17"], both("rp:Rev.1.9:0") + both("rp:Rev.1.9:17") + [wr("rp:Rev.1.9:0", "parse_decoded")], "HOLDS"),
 LC("W1-004", "strongest_rejected_alternative", "1:8 changes the grammatical person", None, ["rp:Rev.1.7:1", "rp:Rev.1.8:1"], both("rp:Rev.1.7:1") + both("rp:Rev.1.8:1"), "HOLDS"),
 LC("W1-004", "strongest_rejected_alternative", "joined by the verb of coming", "(rp:Rev.1.8) (INFERRED)", ["rp:Rev.1.7:1", "rp:Rev.1.8:18"], [wl("rp:Rev.1.7:1"), wl("rp:Rev.1.8:18"), lr("G2064")], "HOLDS"),
],
"W1-005": [
 LC("W1-005", "boundary_rationale", "A first-person narrative verb follows in the same verse", "(rp:Rev.1.9) (INFERRED)", ["rp:Rev.1.9:17"], both("rp:Rev.1.9:17"), "HOLDS"),
 LC("W1-005", "boundary_rationale", "speech opens at 1:11 with the legein form", "(rp:Rev.1.11) (INFERRED)", ["rp:Rev.1.11:0"], both("rp:Rev.1.11:0") + [wl("rp:Rev.1.11:0"), wl(tw("rp:Rev.1.11:0")), lr("G3004")], "HOLDS"),
 LC("W1-005", "boundary_rationale", "1:12 returns to first-person narrative", "(rp:Rev.1.12)", ["rp:Rev.1.12:2"], both("rp:Rev.1.12:2"), "HOLDS"),
 LC("W1-005", "boundary_rationale", "the voice of 1:10 stays the object of the verb at 1:12", None, ["rp:Rev.1.10:9", "rp:Rev.1.12:5"], [wp("rp:Rev.1.10:9")] + both("rp:Rev.1.12:5") + [wl("rp:Rev.1.12:5"), lr("G5456")], "HOLDS"),
 LC("W1-005", "strongest_rejected_alternative", "the report turns there to sight", "(rp:Rev.1.12) (INFERRED)", ["rp:Rev.1.12:11", "rp:Rev.1.12:12"], both("rp:Rev.1.12:11") + both("rp:Rev.1.12:12") + [wl("rp:Rev.1.12:12"), lr("G3708")], "HOLDS"),
],
"W1-006": [
 LC("W1-006", "boundary_rationale", "1:12 opens with first-person narrative verbs", "the report turns from hearing to seeing (INFERRED)", ["rp:Rev.1.12:2", "rp:Rev.1.12:11", "rp:Rev.1.12:12"], both("rp:Rev.1.12:2") + both("rp:Rev.1.12:11") + both("rp:Rev.1.12:12"), "HOLDS"),
 LC("W1-006", "boundary_rationale", "in participles and verbless clauses, and the next first-person finite verb stands at 1:17 (INFERRED)", None, ["rp:Rev.1.13:9", "rp:Rev.1.13:12", "rp:Rev.1.15:9", "rp:Rev.1.16:1", "rp:Rev.1.16:17", "rp:Rev.1.16:25", "rp:Rev.1.17:2"], [wp(x) for x in ("rp:Rev.1.13:9", "rp:Rev.1.13:12", "rp:Rev.1.15:9", "rp:Rev.1.16:1", "rp:Rev.1.16:17")] + both("rp:Rev.1.16:25") + both("rp:Rev.1.17:2"), "CONFLICTS", f5),
 LC("W1-006", "boundary_rationale", "1:17 opens", "a first-person narrative verb of a new action (INFERRED)", ["rp:Rev.1.17:1", "rp:Rev.1.17:2", "rp:Rev.1.17:4"], both("rp:Rev.1.17:1") + both("rp:Rev.1.17:2") + both("rp:Rev.1.17:4") + [lr("G3753")], "HOLDS"),
 LC("W1-006", "boundary_rationale", "speech then begins in that verse with", "(rp:Rev.1.17) (INFERRED)", ["rp:Rev.1.17:18"], both("rp:Rev.1.17:18") + [wl("rp:Rev.1.17:18"), lr("G3004")], "HOLDS"),
 LC("W1-006", "device_notes", "and SBLGNT prints", "without the adverb", ["rp:Rev.1.12:1"], [wp("rp:Rev.1.12:1"), wr("rp:Rev.1.12:1", "parse_decoded"), lr("G1563")], "HOLDS"),
 LC("W1-006", "device_notes", "a difference of case in the noun (INFERRED)", None, ["rp:Rev.1.13:7", "sbl:Rev.1.13:6"], [wp("rp:Rev.1.13:7"), wr("rp:Rev.1.13:7", "parse_decoded"), wp("sbl:Rev.1.13:6"), wr("sbl:Rev.1.13:6", "parse_decoded"), wl("rp:Rev.1.13:7"), wl("sbl:Rev.1.13:6")], "HOLDS"),
],
"W1-007": [
 LC("W1-007", "boundary_rationale", "1:17 opens", "a first-person narrative verb of a new action (INFERRED)", ["rp:Rev.1.17:1", "rp:Rev.1.17:2", "rp:Rev.1.17:4"], both("rp:Rev.1.17:1") + both("rp:Rev.1.17:2") + both("rp:Rev.1.17:4") + [lr("G3753")], "HOLDS"),
 LC("W1-007", "boundary_rationale", "speech begins in the same verse with the legein form", "(rp:Rev.1.17) (INFERRED)", ["rp:Rev.1.17:18", "rp:Rev.1.17:20"], both("rp:Rev.1.17:18") + both("rp:Rev.1.17:20") + [wl("rp:Rev.1.17:18"), lr("G3004")], "HOLDS"),
 LC("W1-007", "boundary_rationale", "Inside the row the speaker names himself in the first person", "(rp:Rev.1.17) (INFERRED)", ["rp:Rev.1.17:21", "rp:Rev.1.17:22"], both("rp:Rev.1.17:21") + both("rp:Rev.1.17:22") + [wr("rp:Rev.1.17:21", "parse_decoded")], "HOLDS"),
 LC("W1-007", "boundary_rationale", "He renews the command to write", "(rp:Rev.1.19)", ["rp:Rev.1.19:0", "rp:Rev.1.11:3"], both("rp:Rev.1.19:0") + both("rp:Rev.1.11:3") + [wl("rp:Rev.1.19:0"), lr("G1125")], "HOLDS"),
 LC("W1-007", "boundary_rationale", "it stands inside a speech that goes on", "(rp:Rev.1.18)", ["rp:Rev.1.18:17"], both("rp:Rev.1.18:17"), "HOLDS"),
 LC("W1-007", "boundary_rationale", "the speech begun at 1:17 runs on into 2:1 with no narrative verb between", None, ["rp:Rev.1.18:4", "rp:Rev.1.18:9", "rp:Rev.1.18:17", "rp:Rev.1.19:0", "rp:Rev.1.20:6"], [wp(x) for x in ("rp:Rev.1.18:4", "rp:Rev.1.18:9", "rp:Rev.1.18:17", "rp:Rev.1.19:0", "rp:Rev.1.20:6", "rp:Rev.1.20:24", "rp:Rev.1.20:32")], "UNAVAILABLE"),
 LC("W1-007", "strongest_rejected_alternative", "1:20 opens with no new speaker and no narrative verb", None, ["rp:Rev.1.20:6", "rp:Rev.1.20:24", "rp:Rev.1.20:32"], both("rp:Rev.1.20:6") + both("rp:Rev.1.20:24") + both("rp:Rev.1.20:32"), "HOLDS"),
 LC("W1-007", "strongest_rejected_alternative", "its opening words", "as its object (INFERRED)", ["rp:Rev.1.20:1", "sbl:Rev.1.20:1", "rp:Rev.1.20:14"], both("rp:Rev.1.20:1") + [wr("rp:Rev.1.20:1", "parse_decoded"), wr("sbl:Rev.1.20:1", "parse_decoded")] + both("rp:Rev.1.20:14"), "CONFLICTS", f6),
],
}
S = ["1 Splices", "2 Witness differences (rule 10; C6)", "3 Numbering and the standing clause (rules 1 and 11; C5, C10)", "4 The seam in Greek, from both sides", "5 Marks in both directions (rule 9; C8)", "6 The versional face (rules 10 and 13)", "7 Tiers on Greek claims (rule 3; C9)", "8 Layer re-check (F-03)"]
def spl(rid):
    n, bad, unc = COL[rid]
    return "%d Greek runs in the row's string fields, each an exact substring of the verse line it cites (inline rp:/sbl: token or the refs entry's own token) in Rev_rp.txt or Rev_sbl.txt; 0 failures, %d uncited runs (work/gen.py collate_row)." % (n, unc)
NUM = "Span and every rp:/sbl:/web: token name verses of 1:1-2:1 on the WEB face at offset zero; no token at 12:18 and the row touches neither 12:17 nor 13:1, so rule 11 does not apply (citation_sweep.py GREEN, 0 zone_ref_warns)."
VER = "rev_web_departures.v1.json lists 9 departure verses and none lies in 1:1-2:1 (work/s2.py: 0 hits), so no WEB person, number or speaker departure touches this row; "
C = {
"W1-001": [spl("W1-001"),
 "1:1, 1:2 and 1:3 are neither SBLGNT sign verses nor difference verses (pmarks_Rev.json; skeletons equal, s3.py); the row lists '0 of 3'. Its far-side quotations at 1:4 (words 0-3 and 8-11) are contiguous and unsigned in SBLGNT 1:4. No disclosure is owed.",
 NUM,
 "Onset 1:1: the book's first words, a verbless nominative heading; nothing stands before it. Close 1:3/1:4: 1:3 ends on a clause with the conjunction rp:Rev.1.3:17 and a full stop in both witnesses; 1:4 opens asyndetically with a nominative personal name (rp:Rev.1.4:0, N-NSM) and a dative of address, then a second-person pronoun (rp:Rev.1.4:9). The Greek bears the seam from both sides.",
 "Claims tested: RP pilcrow at 1:4 TRUE (rp_paragraph_starts[0]); no RP pilcrow at 1:1, 1:2, 1:3 TRUE; no SBLGNT sign in 1:1-1:3 TRUE. Disclosure set (first verse 1:1, interior none, verse after 1:4) complete; the 1:4 mark is read in the right direction (it divides 1:3 from 1:4) and the row concludes nothing from 1:1's lack of one.",
 VER + "the row quotes no WEB words.",
 "Grammar labels (third person, second person, reason clause) carry INFERRED; inventory and mark facts carry EXTRACTED with the file named. No tier is above its evidence. The row cites book_strategy_Rev.md §4 for concluding nothing from a missing pilcrow at a chapter's opening verse; the binding rule stands in §8 rule 9, and §4 (line 145) carries the measured fact; tagged REPORTED, not a finding.",
 "3 claims re-checked, all HOLDS: the dative of the seer's name at 1:1 and the nominative at 1:4 agree in both parsings; the 1:4 pronoun is second person plural in the RP decode (the SBLGNT decode carries no person element for pronouns); TBESG glosses the 1:3 conjunction 'for' and the nouns of 1:1 and 1:3 'speed' and 'time/right time' (REPORTED). The SBLGNT twin of rp:Rev.1.1:13 has a contested Strong's number (G1163/G1210); no claim of the row rests on that word."],
"W1-002": [spl("W1-002"),
 "Sign verses 1:4, 1:5, 1:6 listed TRUE; difference verses 1:4 and 1:5 TRUE (1:6 skeletons equal). The two RP quotations that are not contiguous in SBLGNT (1:4 words 12-15 with the noun SBLGNT lacks; 1:5 words 22-27) are both disclosed with SBLGNT's signed wording. The doxology quotation at 1:6 crosses SBLGNT's sign pair at a verse without a difference, and the row names that sign site and its content as UNAVAILABLE. One sentence about 1:5 is inexact: finding " + f2 + ".",
 NUM,
 "Onset 1:3/1:4 as for W1-001: asyndeton, sender in the nominative, salutation; the Greek bears it. Close 1:6/1:7: 1:6 ends on the doxology and the amen (rp:Rev.1.6:21) with a full stop in both witnesses; 1:7 opens asyndetically with the attention word rp:Rev.1.7:0 and a third-person verb (rp:Rev.1.7:1, V-PNI-3S) after the first-person-plural pronouns of 1:5-1:6. The Greek bears the seam; no connective joins the two verses.",
 "Claims tested: RP pilcrow at 1:4 and at 1:8 TRUE; no RP pilcrow at 1:5, 1:6, 1:7 TRUE; SBLGNT signs at 1:4 (1), 1:5 (2), 1:6 (an open and close pair) TRUE. Disclosure set (1:4; interior none; verse after 1:7) complete and read first-verse. The confidence sentence leans on the lack of an RP mark at 1:7 (see finding " + f4 + " on W1-005, where the same weight is explicit).",
 VER + "the WEB words quoted for 1:5 are found in Rev_web_clean.txt 1:5 (rev_lib.web_quote_found True) and render RP's verb (rp:Rev.1.5:23, lemma glossed 'to wash'), not SBLGNT's (sbl:Rev.1.5:23, lemma glossed 'to loose'). The row argues no seam from the WEB.",
 "Witness readings carry EXTRACTED with Rev_rp.txt and Rev_sbl.txt named; the 1:6 variant content UNAVAILABLE; grammar readings INFERRED. No tier above its evidence.",
 "4 claims re-checked: 3 HOLDS (third-person verb at 1:7; the word SBLGNT lacks at 1:4 is a noun, N-GSM; RP's participle at 1:5 is of the verb glossed 'to wash'), 1 CONFLICTS: 'the first-person speech formula of 1:8', where the formula's verb is third person in both parsings (finding " + f1 + "). The 1:7 attention word is parsed differently by the two editions (end_review)."],
"W1-003": [spl("W1-003"),
 "1:7 is neither a sign verse nor a difference verse TRUE ('0 of 1'; skeletons equal though the punctuation and one accent differ). Far-side quotations at 1:6 (the amen) and 1:8 are contiguous and unsigned in SBLGNT; SBLGNT 1:8 sets a comma inside the speech formula, which changes no word. No disclosure is owed.",
 NUM,
 "Onset 1:6/1:7: an amen and full stop before; asyndeton and a third-person verb after. Close 1:7/1:8: 1:7 ends on the double affirmation (rp:Rev.1.7:23-24) and a full stop; 1:8 opens asyndetically with the first-person pronoun and verb (rp:Rev.1.8:0, rp:Rev.1.8:1) and carries a speech formula with a nominative subject. The Greek bears both seams; nothing in the Greek of 1:7 names its speaker, as the row says.",
 "Claims tested: no RP pilcrow at 1:7 TRUE; RP pilcrow at 1:8 TRUE; no SBLGNT sign at 1:7 TRUE; WEB footnote count at 1:7 is 1 TRUE. Disclosure set (1:7; verse after 1:8) complete, direction first-verse.",
 VER + "the row quotes no WEB words; the speaker is written 'contested (John or God)' with a quoted RP signal, as rule 7 requires.",
 "Entry [3] of boundary_evidence_refs gives a grammatical label and the speech formula the tier EXTRACTED from the device inventory, which records neither: finding " + f3 + ". Elsewhere the same label is INFERRED. The allusion sentence is REPORTED with 'extent not measured', as rule 8 requires.",
 "5 claims re-checked, all HOLDS: first-person pronoun and verb at 1:8; third-person verbs at 1:7 (rp:Rev.1.7:1, :6, :13, :15) and no first-person token in the verse; the verb of 1:7 and the participle of 1:8 share lemma and Strong's number (G2064, glossed 'to come/go'); the pronoun of 1:6 is first person plural in the RP decode. The attention word rp:Rev.1.7:0 is a verb form in RP's parsing and a particle in SBLGNT's (end_review); no claim rests on it."],
"W1-004": [spl("W1-004"),
 "1:8 is neither a sign verse nor a difference verse TRUE. Far-side quotations at 1:7 and 1:9 (words 0-1 of 1:9, a difference verse) are contiguous and unsigned in SBLGNT; the four signed sites of SBLGNT 1:9 lie later in the verse. No disclosure is owed.",
 NUM,
 "Onset 1:7/1:8 as for W1-003. Close 1:8/1:9: 1:8 ends on a nominative title and a full stop; 1:9 opens asyndetically with the first-person pronoun and the seer's name (rp:Rev.1.9:0-1) and a first-person aorist (rp:Rev.1.9:17). Both verses begin with the same pronoun, so the change of speaker rests on the name and on the speech formula inside 1:8, which is what the row cites. The Greek bears the seam.",
 "Claims tested: RP pilcrow at 1:8 and at 1:9 TRUE; no SBLGNT sign at 1:8 TRUE; WEB footnote count at 1:8 is 2 TRUE. The row reads the 1:8 mark as dividing 1:7 from 1:8 and not as evidence on 1:8/1:9: the right direction. The strategy's §5 'against' cell for P03 does name the 1:8 pilcrow (line 159).",
 VER + "the row quotes no WEB words. Speaker 'God' rests on the quoted RP speech formula, whose subject nouns are nominative in both parsings.",
 "Device and mark facts EXTRACTED with files named; speaker and grammar INFERRED; ALPHA_OMEGA at 21:6 and 22:13 TRUE (ALPHA_OMEGA_PAIRS). No tier above its evidence.",
 "6 claims re-checked, all HOLDS: first person at 1:8; the formula's verb third person singular of the lemma glossed 'to say' with two nominative nouns (both twins read; they agree); third-person verbs at 1:7; first-person pronoun and first-person aorist at 1:9; shared lemma of the two coming-words."],
"W1-005": [spl("W1-005"),
 "Sign verses 1:9, 1:10 TRUE (1:11 has none); difference verses 1:9, 1:10 TRUE. The one RP quotation not contiguous in SBLGNT (1:10 words 9-11, a word-order difference inside SBLGNT's sign pair) is disclosed with SBLGNT's signed wording. Seam-evidence quotations at 1:9 (words 0-1, 17-20), 1:10 (0-2, 7-8), 1:11 and 1:12 (words 2-5, after the adverb SBLGNT lacks) are contiguous and unsigned in SBLGNT. Duty met.",
 NUM,
 "Onset 1:8/1:9 as for W1-004; the Greek bears it. Close 1:11/1:12: 1:11 ends the quoted command on the seventh city name and a full stop in both witnesses; 1:12 opens with the connective rp:Rev.1.12:0, RP's adverb rp:Rev.1.12:1 (no twin; SBLGNT lacks it) and a first-person aorist whose object is the voice of 1:10 (rp:Rev.1.12:5, accusative in both parsings). The Greek is neutral to weakly bearing: speech ends and narrative resumes, but the connective and the repeated noun tie 1:12 back, as the row says.",
 "Claims tested: RP pilcrow at 1:9 TRUE; no RP pilcrow at 1:10, 1:11, 1:12 TRUE; SBLGNT signs at 1:9 (4) and 1:10 (pair) TRUE. Disclosure set complete, direction first-verse. The row uses the lack of a pilcrow at 1:12 as evidence against its own close: finding " + f4 + ".",
 VER + "the row quotes no WEB words.",
 "Inventory facts EXTRACTED (en_pneumati's family is 'vision' TRUE; EN_PNEUMATI and AUDITION pairs at 1:10 TRUE; GRAPSON at 1:11 TRUE; 1:10 is not in cal_no_onset verses_web TRUE); grammar INFERRED. No tier above its evidence.",
 "5 claims re-checked, all HOLDS: first-person aorists at 1:9 and 1:12; the participle heading 1:11 is of the lemma glossed 'to say' in both editions; the noun of 1:12 is accusative in both parsings (that it is the verb's object is the row's reading); the verb of seeing at 1:12 is first person, lemma glossed 'to see'."],
"W1-006": [spl("W1-006"),
 "Sign verses 1:12, 1:13, 1:15, 1:16 TRUE (1:14 has none); difference verses the same four TRUE. The two RP quotations not contiguous in SBLGNT (1:12 words 0-2 with RP's adverb; 1:13 words 6-8 with the dative noun) are disclosed with SBLGNT's signed wording. Seam-evidence quotations at 1:12 (2-5, 11-15), 1:16 (22-29) and 1:17 are contiguous and unsigned in SBLGNT. The differences at 1:15 and 1:16 are listed as locations and no RP word is quoted at them. Duty met.",
 NUM,
 "Onset 1:11/1:12 as for W1-005: neutral to weakly bearing. Close 1:16/1:17: 1:16 ends a comparison clause on a full stop in both witnesses; 1:17 opens with the connective, a temporal word (rp:Rev.1.17:1) and two first-person aorists (rp:Rev.1.17:2, :4), the first taking a pronoun that refers back to the figure. The Greek is neutral to weakly bearing: a new narrative step, joined by the connective and the anaphoric pronoun.",
 "Claims tested: no RP pilcrow at 1:12 through 1:17 TRUE; SBLGNT signs at 1:12 (1), 1:13 (2), 1:15 (1), 1:16 (pair) TRUE; no VISION pair at 1:12 TRUE (1:12 is only in eidon_any, family vision_control). Disclosure set complete. The confidence sentence leans on the lack of RP marks (see finding " + f4 + ").",
 VER + "the WEB words quoted for 1:13 are found in Rev_web_clean.txt 1:13 and are used to name the figure, not as Greek evidence; RP's wording there is quoted and SBLGNT's disclosed. (Measured, outside any claim of the row: the WEB of 1:13 has no numeral with the lamp stands, where RP words 3-5 have one and SBLGNT, at a sign, has none.)",
 "Grammar labels INFERRED, with the row's own note that no morphology layer was staged when it was written; witness readings EXTRACTED. The 'difference of case' is INFERRED in the row and REPORTED in the layer: lower, never higher.",
 "6 claims re-checked: 5 HOLDS (two first-person aorists and a participle at 1:12; the temporal word and first-person aorists at 1:17; the speech participle at 1:17; the word SBLGNT lacks at 1:12 is an adverb glossed 'there'; dative in RP against accusative in SBLGNT at 1:13, same lemma), 1 CONFLICTS in part: 'in participles and verbless clauses' passes over the finite verb rp:Rev.1.16:25 (finding " + f5 + "). RP and SBLGNT label the voice of two perfect participles at 1:13 differently (passive, middle); no harmonisation is staged, so that is not counted."],
"W1-007": [spl("W1-007"),
 "Sign verses 1:18, 1:19, 1:20 TRUE (1:17 has none); difference verses 1:18 and 1:20 TRUE. The two RP quotations not contiguous in SBLGNT (1:18 words 13-15 with the amen SBLGNT lacks; 1:20 words 5-6 with the relative pronoun in another case) are disclosed with SBLGNT's signed wording. The commission words quoted at 2:1 cross one SBLGNT sign at a verse without a difference, and the row says so and marks the content UNAVAILABLE. Seam-evidence quotations at 1:17, 1:18 (16-19), 1:19 and 1:20 are contiguous and unsigned. Duty met.",
 NUM,
 "Onset 1:16/1:17 as for W1-006. Close 1:20/2:1: 1:20 ends on a full stop in both witnesses; 2:1 opens asyndetically with a dative of the addressee and the same imperative as 1:19 (the 2:1 tokens lie outside this part's extract, so their parse is not cited). The formula bears the seam; the unbroken second-person address and the repeated imperative tell against it, which the row states. Inside the row, 1:19/1:20 is where RP prints a raised stop and SBLGNT a full stop.",
 "Claims tested: no RP pilcrow at 1:17 through 1:20 TRUE; mid-verse RP pilcrow at 2:1 at offset 41 TRUE, and character 41 opens the two words of TADE_LEGEI (s3.py); SBLGNT signs at 1:18, 1:19, 1:20 and 2:1 (1 each) TRUE; the AMEN witness disagreement at 1:18 TRUE; DOXOLOGY pair at 1:18 TRUE. The row draws no conclusion from the 2:1 mark, which stands after the formula its close rests on: finding " + f7 + ".",
 VER + "the row quotes no WEB words; WEB footnote counts at 1:18 (1) and 1:20 (1) TRUE.",
 "Inventory and mark facts EXTRACTED; the 4:1 echo REPORTED from the strategy (line 21 carries it); grammar INFERRED. The case reading of the first noun of 1:20 is tagged INFERRED, which is the right tier for it, but the layer's REPORTED parse says otherwise (finding " + f6 + ").",
 "8 claims re-checked: 6 HOLDS (temporal word and first-person aorists at 1:17; speech participle and imperative at 1:17; first-person pronoun and verb at 1:17; the imperatives of 1:19 and 1:11 are one lemma, glossed 'to write'; first-person verb at 1:18; the verbs of 1:20 are second and third person), 1 UNAVAILABLE (that no narrative verb stands between 1:17 and 2:1: the layer does not mark speech against narrative, and 2:1 lies outside this part's extract), 1 CONFLICTS: the first noun of 1:20 is nominative in both parsings against 'as its object' (finding " + f6 + "). The attention word rp:Rev.1.18:7 is parsed differently by the two editions (end_review)."],
}
rows_checked = []
open(OUT + r"\items.jsonl", "w", encoding="utf-8", newline="\n").close()
ids = [r["decision_id"] for r in rows]
for n, rid in enumerate(ids):
    assert len(C[rid]) == 8
    rec = {"row_id": rid, "checks": [{"step": S[i], "result": C[rid][i]} for i in range(8)], "layer_recheck": LRC[rid]}
    rows_checked.append(rec)
    item = {"reviewer": "rev_review_l2_w1_a1", "execution_id": "rev_review_l2_w1_a1#e1", "rows_sha256": rows_sha, "record": rec, "findings": [f for f in findings if f["row_id"] == rid], "accepted": False}
    with open(OUT + r"\items.jsonl", "a", encoding="utf-8", newline="\n") as f: f.write(json.dumps(item, ensure_ascii=False) + "\n")
    with open(OUT + r"\cursor.json", "w", encoding="utf-8", newline="\n") as f: f.write(json.dumps({"next": ids[n + 1] if n + 1 < len(ids) else "DONE", "saved": n + 1}))

def idou(wid):
    a = words[wid]; b = words[tw(wid)]
    return "RP %s parse_code %s (REPORTED, %s), Strong's %s (REPORTED), lemma as its row gives it; SBLGNT %s parse_code %s (REPORTED, %s), a different lemma in its row (REPORTED), Strong's UNRESOLVED with contested keys %s. The two editions parse the one form differently (a verb form against a particle); both are cited and neither is chosen. The lemma words are not printed here because they are dictionary forms, not witness bytes." % (wid, a["parse_code"]["value"], a["parse_code"]["src"], "/".join(a["strongs"]["value"]), b["id"], b["parse_code"]["value"], b["parse_code"]["src"], "/".join(b.get("contested_keys", [])))
end_review = [
 {"rule": "parse_disagreement", "row_id": "W1-003", "tokens": ["rp:Rev.1.7:0", "sbl:Rev.1.7:0"], "layer_rows": ["rp:Rev.1.7:0", "sbl:Rev.1.7:0", "G3708"], "what": idou("rp:Rev.1.7:0") + " The word is also quoted by W1-002 as its far-side signal."},
 {"rule": "parse_disagreement", "row_id": "W1-007", "tokens": ["rp:Rev.1.18:7", "sbl:Rev.1.18:7"], "layer_rows": ["rp:Rev.1.18:7", "sbl:Rev.1.18:7", "G3708"], "what": idou("rp:Rev.1.18:7")},
]
nui = sorted([w["id"] for w in words.values() if w["witness"] == "rp" and w["parse_code"]["value"] in ("A-NUI", "N-LI") and w["twin"]["value"]], key=lambda x: (int(x.split(".")[2].split(":")[0]), int(x.split(":")[2])))
targets = [
 {"target": "1:1-8 title, beatitude and epistolary opening; 1:9-20 inaugural vision", "rows": ids, "follows_disposition": True,
  "evidence": ["check_tiling.py --range Rev.1.1-Rev.1.20 GREEN (20 of 20 verses, 7 rows) and _validate_writer_part_rev.py --part W1 GREEN: row ends fall at 1:3, 1:6, 1:7, 1:8, 1:11, 1:16, 1:20, so both parent seams 1:3/1:4 and 1:8/1:9 are row seams and no row straddles one.",
   "W1-001, W1-002, W1-004 and W1-005 each cite grade B for the parent seam they touch (strategy lines 159-160 read). W1-003 (1:7) and W1-004 (1:8) carry medium_low and name the speaker question; the beatitude of 1:3 is the close of W1-001 and no row of its own.",
   "In the Greek both parent seams are asyndetic with a change of person or of named speaker (rows_checked step 4)."]},
 {"target": "hymns as unit closers at every candidate seam; the four 'in the Spirit' markers", "rows": ["W1-002", "W1-005", "W1-007"], "follows_disposition": True,
  "evidence": ["No row of W1 is typed hymn. W1-002 ends on the doxology and amen of 1:6 (DOXOLOGY_PAIRS and AMEN_PAIRS hold 1:6) and treats them as a close, never an onset; W1-007 holds the amen and duration phrase of 1:18 as interior to a speech that goes on (rule 6), and discloses that SBLGNT has no amen there.",
   "EN_PNEUMATI_PAIRS holds 1:10 (work/s3.py); W1-005 opens at 1:9, the parent's first verse, places the marker inside the row at 1:10 and calls it corroboration that opens nothing, citing cal_no_onset (whose verses_web hold 1:4 and 1:9 but not 1:10)."]},
 {"target": "Majority-text vs NA28 readings disclosed at every affected row", "rows": ["W1-002", "W1-005", "W1-006", "W1-007"], "follows_disposition": True,
  "evidence": ["1:5 (W1-002): RP words 22-27 are quoted and SBLGNT's signed wording disclosed in device_notes and in an sbl:Rev.1.5 refs entry; the WEB words quoted are found in Rev_web_clean.txt 1:5 and follow RP's verb (rp:Rev.1.5:23 lemma glossed 'to wash'; sbl:Rev.1.5:23 lemma glossed 'to loose').",
   "Every other RP quotation that is not contiguous in SBLGNT is disclosed with SBLGNT's bytes: 1:4 (W1-002), 1:10 (W1-005), 1:12 and 1:13 (W1-006), 1:18 and 1:20 (W1-007); work/s3.py R10 arm, 78 distinct RP quotations tested, 7 not contiguous, all 7 on rows carrying the matching sbl: token. No row names the Nestle-Aland text or any unstaged witness (the rows were read whole).",
   "Limit: the difference verses 1:9 (in part), 1:15 and 1:16 are disclosed as locations only; rule 10 asks for wording only where RP is quoted, and no RP word is quoted at those sites."]},
]
tool_runs = [
 {"tool": "work/s1.py (mine)", "args": "none", "rc": 0, "result": "26 of 26 pinned inputs matched their sha256; rows copied to work/W1_rows.jsonl (39487 bytes, 0 CR, 7 rows); extract 1116 lines"},
 {"tool": "work/s2.py (mine)", "args": "none", "rc": 0, "result": "dumped rows, the RP and SBLGNT lines of 1:1-2:1, mark, departure, inventory and plan facts for chapter 1, the three rulings' writer keys and the extract's shape into work files"},
 {"tool": "work/s3.py (mine)", "args": "none", "rc": 0, "result": "122 Greek runs in the rows, 0 not found at the cited verse; 10 skeleton-difference verses in 1:1-2:1, equal to pmarks rp_sbl_differences; rule-10 arm: 78 distinct RP quotations, 7 not contiguous in SBLGNT (all disclosed), 2 contiguous but crossing a sign at verses without a difference (1:6, 2:1; both sign sites named in the rows); RP 2:1 offset 41 opens TADE_LEGEI; both WEB quotations found"},
 {"tool": "work/s4.py and work/s5.py (mine)", "args": "none", "rc": 0, "result": "extract: 945 word rows, 170 lemma rows; 460 twin pairs; 0 pairs whose decoded case, gender, number, person or mood VALUES differ; 52 pairs where one scheme lacks an element the other gives; 3 contested and 5 UNRESOLVED SBLGNT Strong's tokens; parse and gloss rows for the claims printed"},
 {"tool": "run_validator_suite.py", "args": "work/W1_rows.jsonl", "rc": 0, "result": "hard_status GREEN; citation_sweep GREEN; greek_normalize_dryrun ok=129 fixed=0 defects=0; web_quotes GREEN; refs_mirror GREEN; mark_symmetry GREEN; universals FLAGS; ngram7 GREEN; cap_sweep GREEN; register FLAGS; role_tokens GREEN; placeholders GREEN; triage_flags 316; dead_members none"},
 {"tool": "check_tiling.py", "args": "work/W1_rows.jsonl --range Rev.1.1-Rev.1.20", "rc": 0, "result": "GREEN; 20 of 20 verses covered, 7 decisions, 0 problems"},
 {"tool": "check_marks.py", "args": "work/W1_rows.jsonl", "rc": 0, "result": "GREEN; 7 rows checked, 7 citing marks, 0 flags, 0 warns"},
 {"tool": "_validate_writer_part_rev.py", "args": "work/W1_rows.jsonl --part W1", "rc": 0, "result": "GREEN; tiling EXACT; 0 problems; 2 warnings (one-verse rows at 1:7 and 1:8 need a warrant on both faces)"},
 {"tool": "citation_sweep.py", "args": "work/W1_rows.jsonl", "rc": 0, "result": "GREEN; 0 problems, 0 nfd_degraded, 0 sbl_sigla_stripped, 0 zone_ref_warns"},
]
unres = [
 {"what": "The 316 triage flags of the suite (universals FLAGS, register FLAGS) were not opened one by one.", "why_it_matters": "They are triage members, not HARD ones, and concern register more than the Greek; a flag is a question and this lane did not answer those questions."},
 {"what": "Scheme-level label differences between the two parsings were not listed in end_review: %d numeral and letter-name tokens that RP codes as indeclinable (A-NUI, N-LI) and SBLGNT codes with a case (%s); the temporal word rp:Rev.1.17:1, an adverb in RP and a conjunction in SBLGNT; pronouns, whose person the SBLGNT decode does not carry; and tense or voice labels (for example the two perfect participles of 1:13)." % (len(nui), ", ".join(nui)), "why_it_matters": "No decoded case, gender, number, person or mood VALUE differs in any of the 460 twin pairs of this part, and no claim of any row rests on these tokens; but if the BOSS reads the parse-disagreement rule as covering a code that gives no case against one that does, these tokens belong in fable_end_review too."},
 {"what": "The SBLGNT twin of rp:Rev.1.1:13 has an UNRESOLVED Strong's number with contested keys G1163 and G1210 (its MorphGNT lemma differs from RP's lemma for the same form and parse).", "why_it_matters": "W1-001 quotes the word inside its 'time words' phrase; the claim rests on the two words after it, not on this one, so no verdict depends on it, but a later meaning claim on this word must not pick a candidate silently."},
 {"what": "The tokens of 2:1 lie outside this part's extract (its verse range ends at Rev.1.20).", "why_it_matters": "The far side of the parent seam 1:20/2:1 was tested on the bytes and the device inventory only; the parse of the 2:1 imperative and dative was not re-checked against the layer and was not filled from memory."},
 {"what": "W1-006 states that no morphology layer is staged; that was true when the row was written and is no longer true.", "why_it_matters": "It is not counted as a finding (the brief says the rows predate the layer), but the sentence will be stale in a closed row unless the fix-up round rewords it."},
 {"what": "The WEB of 1:13 has no numeral with the lamp stands, where RP has one and SBLGNT, at a sign, has none (Rev_web_clean.txt, Rev_rp.txt, Rev_sbl.txt read by work/s3.py and work/s2.py).", "why_it_matters": "No row argues from it and rev_web_departures.v1.json covers only person, number and speaker; but the third target's disposition lists where 'the WEB follows RP', and here the WEB's wording stands with SBLGNT's shorter text. It is offered to the BOSS as a measured fact for disclosure at W1-006, not as a defect of the row."},
 {"what": "Each exact_correction was applied to a private copy and the suite re-run; the result is in tool_runs. The corrections' wording is this lane's proposal and was not seen by any other lane.", "why_it_matters": "A correction that keeps the tools GREEN is still only a candidate; the BOSS rules."},
]
D = {"attempt_id": "rev_review_l2_w1_a1", "execution_id": "rev_review_l2_w1_a1#e1", "book": "Rev", "lane": "L2", "part": "W1",
 "model_ordered": "Fable (blind CHECKER under OW-42, as the launch message orders)",
 "rows_file": {"path": "Rev/writer_landed/W1/W1_rows.jsonl", "sha256": rows_sha},
 "rows_reviewed": ids, "findings": findings, "rows_checked": rows_checked, "target_answers": targets, "tool_runs": tool_runs,
 "greek_collation": {"strings_checked": 0, "all_found": False, "method": ""},
 "end_review": end_review,
 "summary": {"defects": sum(f["kind"] == "DEFECT" for f in findings), "concerns": sum(f["kind"] == "CONCERN" for f in findings), "by_tier": {t: sum(f["tier"] == t for f in findings) for t in ("byte", "row", "tier", "wording")}},
 "unresolved_uncertainty": unres,
 "e19_selfreport": "I ran no listing and no glob. Every file was opened by the exact path the brief names; the one Grep calls I made each named a single pinned file (rev_lib.py, TOOLKIT.md). I opened no transcript, no .output file and no other lane's work, ran no git, wrote no receipt and wrote only under my OUT directory.",
 "limit": "one lens; candidate-only, non-authorizing research review"}
# corrected copy for the post-check
cr = copy.deepcopy(rows)
for f in findings:
    ec = f["exact_correction"]
    if not ec: continue
    r = [x for x in cr if x["decision_id"] == f["row_id"]][0]
    if isinstance(r[ec["field"]], str): r[ec["field"]] = r[ec["field"]].replace(ec["old"], ec["new"])
    else: r[ec["field"]] = ec["new"]
with open(OUT + r"\W1_rows_corrected.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for r in cr: f.write(json.dumps(r, ensure_ascii=False) + "\n")
if len(sys.argv) > 1:
    D["tool_runs"].append({"tool": "run_validator_suite.py, check_marks.py, citation_sweep.py, _validate_writer_part_rev.py (post-check of this lane's corrections)", "args": "work/W1_rows_corrected.jsonl", "rc": 0, "result": sys.argv[1]})
D["tool_runs"].append({"tool": "work/gen.py (mine)", "args": "post-check summary string", "rc": 0, "result": "wrote items.jsonl (7 records), cursor.json (DONE) and this deliverable; asserted every layer_recheck claim text is a slice of its row field, every exact_correction old occurs once (or equals the whole list), and every Greek run here is a witness substring"})
# greek collation of the deliverable
n = 0; miss = []
for p, s in strings(D):
    for m in GR2.finditer(s):
        q = m.group(0); n += 1
        if not any(q in rp[v] or q in sbl[v] for v in VS): miss.append((p, q))
assert not miss, miss
D["greek_collation"] = {"strings_checked": n, "all_found": True, "method": "work/gen.py: every Greek-script run in every string of this deliverable, at any depth, tested as an exact substring of a verse line of 1:1-2:1 in Rev_rp.txt or Rev_sbl.txt (loaded through rev_lib.load_witnesses); the Greek here is either sliced from those lines by word index (function G) or copied inside a row's own text, whose 122 runs were each collated against the verse they cite"}
assert D["summary"]["defects"] + D["summary"]["concerns"] == len(findings)
b = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in b
open(OUTD + r"\lens_L2_W1.json", "wb").write(b)
print("deliverable sha256", hashlib.sha256(b).hexdigest(), "bytes", len(b), "findings", len(findings), D["summary"], "greek", n, "layer records", sum(len(v) for v in LRC.values()))
