import json, re, sys, hashlib, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W7"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
skel = sys.modules["greek_lib"].skeleton
W = rev_lib.load_witnesses(); RP, SBL = W["rp"], W["sbl"]; WEB = rev_lib.load_web_clean(); pm = rev_lib.load_pmarks()
def k(r):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", r); return (int(m.group(1)), int(m.group(2)))
DIFF = {k(r) for r in pm["rp_sbl_differences"]}; SIGNV = {k(r) for r in pm["sbl_variant_sites"]}; STARTS = {k(r) for r in pm["rp_paragraph_starts"]}
MID = {k(r) for r in pm["rp_paragraph_midverse"]}
rows_bytes = open(OUT + r"\work\W7_rows.jsonl", "rb").read()
rows_sha = hashlib.sha256(rows_bytes).hexdigest()
rows = [json.loads(l) for l in rows_bytes.decode("utf-8").split("\n") if l.strip()]
R = {r["decision_id"]: r for r in rows}
L = json.load(open(OUT + r"\work\layer.json", encoding="utf-8"))
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
DEP = {k(d["ref"]) for d in dep["departure_list"]}
rpraw = open(SP + r"\Rev\Rev_rp.txt", encoding="utf-8").read(); sblraw = open(SP + r"\Rev\Rev_sbl.txt", encoding="utf-8").read()
PIL = rpraw.count("\u00b6")
GK = "[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u02bc\u2019\u2e00-\u2e05]"
RUN = re.compile("(?:%s)+(?:[ ,.;\u00b7\u0387]+(?:%s)+)*" % (GK, GK))
TOK = re.compile(r"\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
HEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)(?:-Rev\.(\d+)\.(\d+))? ")
SIG = set("\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05")
TIERW = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
PROSE = ("boundary_rationale", "strongest_rejected_alternative", "device_notes")
def span(r):
    m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$", r["span"]); return (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
ORDER = sorted(RP)
def verses(a, b): return [v for v in ORDER if a <= v <= b]
def prev(v): return ORDER[ORDER.index(v) - 1]
def nxt(v): return ORDER[ORDER.index(v) + 1]
def cv(v): return "%d:%d" % v
def head(d, v, n): return " ".join(d[v].split()[:n])
def tail(d, v, n): return " ".join(d[v].split()[-n:])
def quotes_of(r):
    q = []
    def scan(f, s, hr=None):
        for m in RUN.finditer(s):
            t = m.group(0)
            if hr: q.append((f, hr[0], hr[1], t)); continue
            m2 = TOK.match(s, m.end() + 1)
            q.append((f, m2.group(1), (int(m2.group(2)), int(m2.group(3))), t) if m2 else (f, None, None, t))
    for f in PROSE + ("literature_type_guess", "parent_collection"): scan(f, r[f])
    for e in r["boundary_evidence_refs"]:
        m = HEAD.match(e); scan("boundary_evidence_refs", e, (m.group(1), (int(m.group(2)), int(m.group(3)))))
    for e in r["observed_substrate_signals"]: scan("observed_substrate_signals", e)
    return q
def flat(verse):
    out = []; depth = 0
    for i, tok in enumerate(verse.split()):
        has = any(c in SIG for c in tok); inspan = depth > 0
        depth += tok.count("\u2e02") + tok.count("\u2e04") - tok.count("\u2e03") - tok.count("\u2e05")
        for w in skel(tok).split(): out.append((w, i, has or inspan or depth > 0))
    return out
def c6(t, v):
    q = skel(t).split(); fl = flat(SBL[v]); ws = [x[0] for x in fl]
    hits = [i for i in range(len(ws) - len(q) + 1) if ws[i:i + len(q)] == q]
    if not hits: return "NOT_CONTIG"
    return "ON_SIGN" if all(any(x[2] for x in fl[i:i + len(q)]) for i in hits) else "CLEAR"
def one(pat, s):
    ms = list(re.finditer(pat, s)); assert len(ms) == 1, (pat, len(ms)); return ms[0]
findings = []
def add(row, field, kind, tier, evidence, corr=None, reason=None):
    if corr:
        val = R[row][field]; assert isinstance(val, str) and val.count(corr["old"]) == 1, (row, field, corr["old"][:40], val.count(corr["old"]) if isinstance(val, str) else None)
        assert corr["old"] != corr["new"]
    f = {"id": None, "row_id": row, "field": field, "kind": kind, "tier": tier, "evidence": evidence, "exact_correction": ({"field": field, "old": corr["old"], "new": corr["new"]} if corr else None)}
    if not corr: f["no_correction_reason"] = reason
    findings.append(f); return f
S3 = "work/s03_bytes.py and work/s05_build.py (rev_lib.load_witnesses, greek_lib.skeleton; SBLGNT tokens split on whitespace, a sign or an open sign pair on a covered token counts as ON_SIGN)"
# ---- C6 findings
# W7-001 numeral spelling
r = R["W7-001"]
run = one(r"The company counted at 14:1 as (" + "[^()]+" + r") \(rp:Rev\.14\.1\)", r["boundary_rationale"]).group(1)
def sbl_after(v, w0, n=1):
    t = SBL[v].split(); i = [j for j, x in enumerate(t) if skel(x) == skel(w0)][0]; return t[i + 1]
w = run.split()
s141 = sbl_after((14, 1), w[0]); s143 = sbl_after((14, 3), w[0])
assert s141 in SBL[(14, 1)] and s143 in SBL[(14, 3)] and skel(s141) != skel(w[1])
old = one(r"Rev_sbl\.txt gives \S+ \(sbl:Rev\.14\.3\) at 14:3, where RP differs \(EXTRACTED\)\.", r["device_notes"]).group(0)
FA = add("W7-001", "device_notes", "DEFECT", "row",
 ["%s: the RP quotation %s (rp:Rev.14.1 and rp:Rev.14.3, boundary_rationale) is NOT_CONTIG in Rev_sbl.txt at both verses: SBLGNT prints %s at Rev.14.1 and %s at Rev.14.3 where Rev_rp.txt prints %s (no sign stands on the word)." % (S3, run, s141, s143, w[1]),
  "The row's only SBLGNT disclosures at these verses are the sign words at other positions (device_notes, sbl:Rev.14.1 and sbl:Rev.14.3); §8 rule 10 and C6 ask for SBLGNT's wording where an RP quotation is not contiguous in SBLGNT. The difference is one of spelling in the numeral.",
  "A mirrored sbl: entry in boundary_evidence_refs may also be needed; refs_mirror was not re-run on a corrected row."],
 {"old": old, "new": old + " At 14:1 SBLGNT reads %s (sbl:Rev.14.1) and at 14:3 %s (sbl:Rev.14.3) for the RP numeral quoted here, per Rev_sbl.txt (EXTRACTED)." % (s141, s143)})
# W7-001 gar
gar = one(r"the causal clause (\S+ \S+ \S+) \(rp:Rev\.14\.5\)", r["boundary_rationale"]).group(1)
FB = add("W7-001", "boundary_rationale", "CONCERN", "wording",
 ["Layer extract: word row rp:Rev.14.5:9 (the middle word of %s, parse_code CONJ, REPORTED, A:REV.csv / C:TEGMC) has twin null (rule W1, MEASURED): SBLGNT prints no such word; Rev_sbl.txt Rev.14.5 ends %s." % (gar, tail(SBL, (14, 5), 2)),
  "The close warrant calls the clause causal on a word only RP prints. The row discloses SBLGNT's wording (device_notes, sbl:Rev.14.5) but does not say that the causal particle is absent there; the close still stands on the verse end in both witnesses."],
 None, "The remedy is a clause of new prose saying the particle is RP's alone; its wording is the writer's.")
# W7-002 14:8 sign pair
r = R["W7-002"]
run8 = one(r"since (" + "[^()]+" + r") \(rp:Rev\.14\.8\)", r["boundary_rationale"]).group(1)
assert c6(run8, (14, 8)) == "ON_SIGN"
t8 = SBL[(14, 8)].split(); pair8 = " ".join(t8[2:4]); assert pair8 in SBL[(14, 8)] and "\u2e02" in pair8 and "\u2e03" in pair8
old = one(r"For 14:8 the SBLGNT wording is [^()]+ \(sbl:Rev\.14\.8\), in the file Rev_sbl\.txt \(EXTRACTED\)\.", r["device_notes"]).group(0)
FC = add("W7-002", "device_notes", "DEFECT", "row",
 ["%s: the RP quotation %s (rp:Rev.14.8, boundary_rationale and boundary_evidence_refs) is ON_SIGN in Rev_sbl.txt Rev.14.8: SBLGNT prints %s inside a pair of signs; the wording inside the pair equals RP's after the skeleton." % (S3, run8, pair8),
  "The row's SBLGNT disclosure at 14:8 (device_notes, sbl:Rev.14.8) is a different site, later in the verse, which no RP quotation of the row touches. §8 rule 10 asks for SBLGNT's wording where the quoted words fall on or across a sign.",
  "A mirrored sbl: entry in boundary_evidence_refs may also be needed; refs_mirror was not re-run on a corrected row."],
 {"old": old, "new": old + " At 14:8 SBLGNT also prints %s (sbl:Rev.14.8) inside a pair of signs, per Rev_sbl.txt (EXTRACTED)." % pair8})
# W7-002 14:13 nai legei
run13 = one(r"on the Spirit's reply (" + "[^()]+" + r") \(rp:Rev\.14\.13\)", r["boundary_rationale"]).group(1)
assert c6(run13, (14, 13)) == "NOT_CONTIG"
t13 = SBL[(14, 13)].split(); i0 = [j for j, x in enumerate(t13) if "\u2e02" in x][0]; i1 = [j for j, x in enumerate(t13) if "\u2e03" in x][0]
pair13 = " ".join(t13[i0:i1 + 1]); assert pair13 in SBL[(14, 13)]
old = one(r"Rev_sbl\.txt reads \S+ \(sbl:Rev\.14\.13\) at 14:13 for the RP verb of repose \(EXTRACTED\)\.", r["device_notes"]).group(0)
FD = add("W7-002", "device_notes", "DEFECT", "row",
 ["%s: the RP quotation %s (rp:Rev.14.13; the row's close in boundary_rationale and its WARRANT-close:near entry) is NOT_CONTIG in Rev_sbl.txt Rev.14.13, where SBLGNT prints %s inside a pair of signs (other order, other punctuation)." % (S3, run13, pair13),
  "The row's only SBLGNT disclosure at 14:13 is the verb of repose (device_notes, sbl:Rev.14.13). §8 rule 10 and C6 require SBLGNT's wording for a warrant quotation that is not contiguous in SBLGNT.",
  "A mirrored sbl: entry in boundary_evidence_refs may also be needed; refs_mirror was not re-run on a corrected row."],
 {"old": old, "new": old + " At 14:13 SBLGNT reads %s (sbl:Rev.14.13) per Rev_sbl.txt, against the RP order of the reply quoted here (EXTRACTED)." % pair13})
# W7-004 onset string recurs
r = R["W7-004"]
on4 = one(r"opens at 14:17 with (\S+ \S+ \S+ \S+) ", r["boundary_rationale"]).group(1)
rec = [cv(v) for v in verses((14, 14), (14, 20)) if RP[v].startswith(on4)]
FE = add("W7-004", "boundary_rationale", "CONCERN", "row",
 ["work/s05_build.py over Rev_rp.txt: the four words %s that head Rev.14.17 also head these verses of Rev.14.14-Rev.14.20: %s (str.startswith on the verse line, MEASURED)." % (on4, ", ".join(rec)),
  "So the Greek onset signal the row rests on (a further angel with the same verb of going out) is not distinctive of 14:17: it also heads a verse inside W7-003 and a verse inside this row. The Greek is neutral at 14:16/14:17; the seam rests on the row's command-and-execution argument, and the row does not disclose the recurrence."],
 None, "The remedy is a disclosure sentence and a possible confidence re-weighing; both are the writer's and the BOSS's.")
# W7-005 rival mark direction
FF = add("W7-005", "strongest_rejected_alternative", "DEFECT", "row",
 ["pmarks_Rev.json rp_paragraph_starts holds Rev.15.2 and not Rev.15.1 (work/s05_build.py, MEASURED). A mark at verse N divides N-1 from N (§8 rule 9): the seam the rival removes, 15:1/15:2, carries an RP pilcrow at 15:2, which tells against the rival; the missing pilcrow at 15:1 concerns 14:20/15:1 and no chapter's first verse carries one in this staging.",
  "The sentence offers the absence at 15:1 as support for joining 15:1 to 15:2-15:4 and sources it to Rev_rp.txt, which holds %d pilcrow characters (U+00B6 count over the whole file, MEASURED)." % PIL],
 {"old": " and there is no RP pilcrow at 15:1, per Rev_rp.txt (EXTRACTED)", "new": ", as Rev_rp.txt reads (EXTRACTED)"})
# W7-008 ekcheete
r = R["W7-008"]
run161 = one(r"charges them (" + "[^()]+" + r") \(rp:Rev\.16\.1\)", r["boundary_rationale"]).group(1)
assert c6(run161, (16, 1)) == "NOT_CONTIG"
t161 = SBL[(16, 1)].split(); sg = [x for x in t161 if "\u2e00" in x]; assert len(sg) == 1; sg = sg[0]
old = one(r"Rev_sbl\.txt gives \S+ \S+ \(sbl:Rev\.16\.1\) at 16:1, where RP differs \(EXTRACTED\)\.", r["device_notes"]).group(0)
FG = add("W7-008", "device_notes", "DEFECT", "row",
 ["%s: the RP quotation %s (rp:Rev.16.1; boundary_rationale and the WARRANT-close:near entry) is NOT_CONTIG in Rev_sbl.txt Rev.16.1: SBLGNT prints %s at a sign where RP prints %s." % (S3, run161, sg, run161.split()[2]),
  "Layer extract: rp:Rev.16.1:13 parse_code V-AAM-2P (REPORTED, A:REV.csv) has twin null; sbl:Rev.16.1:13 parse_code V- 2PAD-P-- (REPORTED, B:87-Re-morphgnt.txt): two forms of the verb, both decoded imperative.",
  "The row lists the sign verse 16:1 and discloses only the other difference of the verse (device_notes, sbl:Rev.16.1, the word order of the voice phrase). The charge is the row's close warrant; §8 rule 10 and C6 require SBLGNT's wording there.",
  "A mirrored sbl: entry in boundary_evidence_refs may also be needed; refs_mirror was not re-run on a corrected row."],
 {"old": old, "new": old + " Rev_sbl.txt also reads %s (sbl:Rev.16.1) at 16:1 for the RP verb of the charge (EXTRACTED)." % sg})
# W7-010 WEB departure
r = R["W7-010"]
d164 = [d for d in dep["departure_list"] if d["ref"] == "Rev.16.4"][0]
run164 = one(r"and (\S+ \S+ \S+) \(rp:Rev\.16\.4\)", r["strongest_rejected_alternative"]).group(1)
assert "they became" in WEB[(16, 4)]
FH = add("W7-010", "strongest_rejected_alternative", "CONCERN", "row",
 ["rev_web_departures.v1.json departure_list holds Rev.16.4 (class %s, subclass %s): the WEB departs from RP in number at the verb of becoming; Rev_web_clean.txt Rev.16.4 reads 'they became'." % (d164["class"], d164["subclass"]),
  "The rival's argument touches that point: it quotes %s (rp:Rev.16.4) as the link between 16:3 and 16:4. The row quotes RP and argues from the Greek, but nowhere discloses the WEB wording (§8 rule 10, last sentence); W7-011 carries the disclosure, this row does not." % run164],
 None, "The remedy is a new disclosure sentence (and possibly a web: refs entry); its wording is the writer's.")
# W7-011 missing tier word
FI = add("W7-011", "device_notes", "DEFECT", "tier",
 ["The device_notes sentence on the 3sg verb of becoming and the WEB's 'they became' carries no tier word (§8 rule 3: every witness reading carries its tier word). The sentence equals the disclosure_line of Rev.16.4 in rev_web_departures.v1.json byte for byte (work/s05_build.py: %s), so its tier is EXTRACTED from that file." % (d164["disclosure_line"] in R["W7-011"]["device_notes"]),
  "Layer: rp:Rev.16.4:17 V-2ADI-3S and its twin sbl:Rev.16.4:16 V- 3AMI-S-- are both decoded 3rd person singular (REPORTED; C:TEGMC and F:morphgnt_sblgnt_README), which supports the grammatical label."],
 {"old": "the WEB has 'they became'.", "new": "the WEB has 'they became', per rev_web_departures.v1.json (EXTRACTED)."})
# ---- pilcrow source + weakly
WK_OLD = "That gap coincides with a chapter opening and informs the seam weakly (INFERRED)."
WK_NEW = "That gap coincides with a chapter opening, and nothing is concluded from it (INFERRED)."
SRC = {}; WKF = {}
for r in rows:
    rid = r["decision_id"]; br = r["boundary_rationale"]
    sents = re.split(r"(?<=\)\.) ", br)
    idx = [i for i, s in enumerate(sents) if "pilcrow" in s and "Rev_rp.txt" in s]
    if idx:
        seg = sents[idx[0]:idx[-1] + 1]; assert all("pilcrow" in s for s in seg)
        old = " ".join(seg)
        new = " ".join(s.replace(" in Rev_rp.txt", ", per pmarks_Rev.json").replace("as Rev_rp.txt shows", "as pmarks_Rev.json records").replace("Rev_rp.txt has an RP pilcrow", "pmarks_Rev.json records an RP pilcrow").replace("Rev_rp.txt shows no RP pilcrow", "pmarks_Rev.json records no RP pilcrow") for s in seg)
        assert "Rev_rp.txt" not in new
        SRC[rid] = add(rid, "boundary_rationale", "DEFECT", "tier",
         ["Rev_rp.txt (sha256 fd995472...) holds %d pilcrow characters (U+00B6 count over the whole file, work/s05_build.py, MEASURED); TOOLKIT.md, Witnesses: RP's paragraph marks were removed into pmarks_Rev.json (EXTRACTED)." % PIL,
          "%d mark sentence(s) of boundary_rationale name Rev_rp.txt as the file an RP pilcrow fact is EXTRACTED from. The mark facts themselves agree with pmarks_Rev.json rp_paragraph_starts (step 5 of this row); the named source is wrong (§8 rule 3: EXTRACTED names the file)." % len(seg)],
         {"old": old, "new": new})
    if WK_OLD in br:
        a, b = span(r); cf = a if a[1] == 1 and a not in STARTS and "no RP pilcrow at %s" % cv(a) in br else nxt(b)
        WKF[rid] = add(rid, "boundary_rationale", "DEFECT", "row",
         ["§8 rule 9: conclude nothing from the absence of a pilcrow at a chapter's first verse (no chapter's first verse carries one in this staging; the cause is UNAVAILABLE). pmarks_Rev.json rp_paragraph_starts has no chapter-first verse in Rev.14-Rev.17 (work/s05_build.py, MEASURED: %s)." % (not any(v[1] == 1 for v in STARTS)),
          "The row says the gap at %s 'informs the seam weakly': a conclusion drawn from that absence. Rows W7-001 and W7-015 word the same fact as deciding nothing." % cv(cf)],
         {"old": WK_OLD, "new": WK_NEW})
# ---- layer tier concerns
TIERGROUP = {"W7-002": [3, 6], "W7-003": [7], "W7-004": [9, 10], "W7-005": [11, 12], "W7-006": [14], "W7-007": [17, 18], "W7-009": [21], "W7-010": [22], "W7-011": [32], "W7-012": [26], "W7-013": [27], "W7-014": [28]}
CL = {c["no"]: c for c in L["claims"] if isinstance(c["no"], int)}
TF = {}
for rid, nos in TIERGROUP.items():
    for n in nos:
        c = CL[n]; ft = R[rid][c["field"]]; ft = ft if isinstance(ft, str) else "\n".join(ft)
        m = TIERW.search(ft, ft.index(c["text"]) + len(c["text"])); assert m and m.group(1) == "EXTRACTED", (n, m and m.group(1))
    c0 = CL[nos[0]]
    ev = ["Layer re-check record(s) %s of this row: the grammatical or lexical label stands in a sentence or refs entry whose one tier word is EXTRACTED and whose named file is Rev_rp.txt, Rev_sbl.txt, book_strategy_Rev.md or rev_device_inventory.json. None of those files holds a parse, a word class or a lexicon sense (TOOLKIT.md, Encoding notes: no morphology layer is staged; DEVICE SPINE: numerals are not counted, a member's ordinal is read in the text)." % ", ".join("#%d (%s)" % (n, CL[n]["field"]) for n in nos),
          "The installed layer supports each label at tier REPORTED only (parse_decoded: C:TEGMC for RP, F:morphgnt_sblgnt_README for SBLGNT; lexicon gloss: C:TBESG); §8 rule 3 sets a writer's own label at INFERRED. The label is not contradicted (verdict HOLDS); only its tier word is stronger than its evidence (OW-18).",
          "First claim text, copied: " + c0["text"]]
    TF[rid] = add(rid, c0["field"], "CONCERN", "tier", ev, None, "The sentence carries one tier word for both the quoted reading (EXTRACTED, correct) and the label (REPORTED in the layer, INFERRED under §8 rule 3); separating them needs the sentence split, which is new prose.")
# order and ids
findings.sort(key=lambda f: f["row_id"])
for i, f in enumerate(findings): f["id"] = "L2-W7-%03d" % (i + 1)
def fid(x): return x["id"] if x else None
def fids(rid): return [f["id"] for f in findings if f["row_id"] == rid]
# ---- layer_recheck records
claim_find = {1: FB, 24: FI}
for rid, nos in TIERGROUP.items():
    for n in nos: claim_find[n] = TF[rid]
def lr(c):
    toks = []; lrows = []
    for t in c["tokens"]:
        for side in ("rp", "sbl"):
            d = t[side]
            if d:
                toks.append(d["id"]); lrows.append({"row": d["id"], "field": "parse_decoded", "tier": d["tier"], "src": d["src"]})
        for key, gl in t["gloss"].items():
            if gl: lrows.append({"row": key, "field": "lexicon.tbesg.columns.gloss", "tier": gl[0][1], "src": gl[0][2]})
    return {"claim": {"field": c["field"], "text": c["text"]}, "tokens": toks, "layer_rows": lrows, "verdict": "HOLDS", "finding_id": fid(claim_find.get(c["no"]))}
LR = {}
for n, c in sorted(CL.items()):
    rec = lr(c)
    if n == 16:
        vb = [x for x in L["claims"] if x["no"] == 16.5][0]["v152_verbs"]
        rec["tokens"] = [i for i, kk in vb]
        rec["layer_rows"] = [{"row": i, "field": "strongs", "tier": ("REPORTED" if i.startswith("rp:") else "INFERRED"), "src": ("A:REV.csv" if i.startswith("rp:") else "C:TBESG")} for i, kk in vb] + [{"row": "G3004", "field": "lexicon.tbesg.columns.gloss", "tier": "REPORTED", "src": "C:TBESG"}]
    LR.setdefault(c["row_id"], []).append(rec)
LNOTE = {
 "W7-001": "2 records. The conjunction of the close clause is decoded Conjunction with TBESG gloss 'for' (REPORTED) and exists in RP only (twin null); the demonstrative is decoded Demonstrative pronoun in both twins (REPORTED).",
 "W7-002": "4 records. Rev.14.8 word 2 and Rev.14.9 word 3 are decoded Adjective, TBESG glosses 'secondly' and 'third'; the two verbs of following are Verb in both twins; the write command is Imperative in both twins; the verb of repose (RP only, twin null: SBLGNT prints another form) has TBESG gloss 'to give rest' and the noun at Rev.14.11 'rest'. All REPORTED.",
 "W7-003": "2 records. Both words of the command at Rev.14.15 are decoded Imperative 2nd singular in both twins; the verb at Rev.14.16 word 1 is Indicative 3rd singular in both twins. REPORTED.",
 "W7-004": "2 records. The verb at Rev.14.17 word 3 is Indicative 3rd singular in both twins; both words of the command at Rev.14.18 are Imperative in both twins. REPORTED.",
 "W7-005": "3 records. Rev.15.1 word 20 and Rev.15.8 word 23 share the Strong's key G5055 (TBESG gloss 'to finish'); Rev.15.1 word 2 is an Adjective with gloss 'another' (no numeral); Rev.15.1 word 17 is a Conjunction with glosses 'that/since'. REPORTED.",
 "W7-006": "3 records. Rev.15.3 word 14 is a participle of G3004 (gloss 'to say'); Rev.15.5 word 3 is 1st singular in both twins; no token of Rev.15.2 carries G3004 in either witness (5 verb tokens each: G3708, G3396, G3528, G2476, G2192; RP numbers REPORTED, SBLGNT numbers INFERRED). End-review item: the article before the last noun of Rev.15.3 is parsed neuter by RP's edition and masculine by SBLGNT's (the noun differs at the sign); the row makes no gender claim.",
 "W7-007": "2 records. Same lexeme G5055 at Rev.15.8 and Rev.15.1; the four words before the doxology formula in Rev.15.7 (words 16-19) are decoded Genitive singular masculine in both twins, the last a participle of G2198 (gloss 'to live'). REPORTED.",
 "W7-008": "2 records. Rev.16.1 word 11 is Imperative 2nd plural in both twins; word 13 is Imperative 2nd plural in RP (twin null: SBLGNT prints another form, decoded present imperative, see the finding on this row); words 8 and 10 are Dative plural in both twins. REPORTED.",
 "W7-009": "1 record. Rev.16.2 word 3 is an Adjective (RP code A-NSM-S; SBLGNT A- ----NSM-), TBESG gloss 'first'. REPORTED.",
 "W7-010": "1 record. Rev.16.3 word 2 is an Adjective with TBESG gloss 'secondly' in both twins. REPORTED.",
 "W7-011": "4 records. Rev.16.5 word 6 is a participle of G3004; the verb of Rev.16.4 (rp word 17, sbl word 16) is 3rd singular in both twins, lexeme G1096 with TBESG gloss column 'to be' (the fuller entry was not read; the sense 'becoming' is not contradicted); Rev.16.8 word 2 has gloss 'fourth' and Rev.16.4 word 2 gloss 'third'. REPORTED.",
 "W7-012": "1 record. Rev.16.10 word 2 is an Adjective with TBESG gloss 'fifth'. REPORTED.",
 "W7-013": "1 record. Rev.16.10 word 2 is an Adjective with TBESG gloss 'fifth'. REPORTED.",
 "W7-014": "3 records. Rev.16.14 word 14 and Rev.16.16 word 1 share G4863 (gloss 'to assemble'); Rev.16.15 word 1 is 1st singular in both twins (G2064, 'to come/go'), word 2 has gloss 'as/when' (RP Adverb, SBLGNT conjunction: a word-class label difference, not case, gender or number), word 3 'thief'; Rev.16.16 word 9 is an Indeclinable Proper Noun in RP's edition (gloss 'Armageddon') and a noun, accusative singular neuter, in SBLGNT's: only one edition gives a case. REPORTED.",
 "W7-015": "1 record. Rev.16.17 rp word 22 (sbl word 20) is a participle of G3004 (gloss 'to say'), nominative singular feminine in both twins. REPORTED.",
}
SEAM = {
 "W7-001": "bears the seam: a vision formula with a new nominative subject after a verse that ends on a number",
 "W7-002": "bears the seam: a vision formula with a new object (SBLGNT adds a word at a sign, disclosed); the unit before closes on a short clause whose conjunction RP alone prints",
 "W7-003": "bears the seam: the vision formula with its second member returns after the end of a speech",
 "W7-004": "neutral: no formula; the same four opening words also head verses inside this row and inside W7-003 (see the finding), so the Greek does not single out 14:17",
 "W7-005": "bears the seam: a vision formula with a new object noun after a measure phrase",
 "W7-006": "neutral to weakly bearing: the bare vision formula again, one verse after the same formula at 15:1; the formula alone is frequent and weak (TOOLKIT.md, DEVICE SPINE)",
 "W7-007": "bears the seam: the rarer formula with the time phrase after the last clause of the ode",
 "W7-008": "neutral: a hearing formula opens the verse, but its source phrase repeats the sanctuary noun of 15:8 (lexeme G3485 in rp word rows of both Rev.15.8 and Rev.16.1, REPORTED: %s), so the Greek ties the verses as much as it parts them (the seam is graded C)",
 "W7-009": "bears the seam: a narrative verb with the first ordinal and the bowl formula after the end of the charge",
 "W7-010": "bears the seam: connective, article, ordinal and the bowl formula",
 "W7-011": "bears the seam: connective, article, ordinal and the bowl formula",
 "W7-012": "bears the seam: connective, article, ordinal and the bowl formula after the end of the altar's speech",
 "W7-013": "bears the seam: connective, article, ordinal and the bowl formula after the refusal clause",
 "W7-014": "bears the seam: connective, article, ordinal and the bowl formula after the refusal clause",
 "W7-015": "bears the seam at its onset (connective, article, ordinal, bowl formula) and at its close (17:1 opens with a new narrative verb and a new speaker)",
}
rows_checked = []
G3485 = {}
for _l in open(SP + r"\Rev\review\extracts\W7_word_study.v1.jsonl", encoding="utf-8"):
    if 'G3485' in _l:
        _o = json.loads(_l)
        if _o.get("witness") == "rp" and _o.get("ref") in ("Rev.15.8", "Rev.16.1") and "G3485" in (_o.get("lexeme_keys") or []): G3485.setdefault(_o["ref"], []).append(_o["id"])
assert set(G3485) == {"Rev.15.8", "Rev.16.1"}, G3485
G3485 = ", ".join(i for v in sorted(G3485) for i in G3485[v])
items = open(OUT + r"\work\items.jsonl", "w", encoding="utf-8", newline="\n")
tot_runs = 0
for n, r in enumerate(rows):
    rid = r["decision_id"]; a, b = span(r); vs = verses(a, b); q = quotes_of(r)
    bad = [x for x in q if x[1] is None or x[3] not in {"rp": RP, "sbl": SBL, "web": WEB}[x[1]].get(x[2], "")]
    assert not bad, bad
    tot_runs += len(q)
    nrp = sum(1 for x in q if x[1] == "rp"); nsb = sum(1 for x in q if x[1] == "sbl")
    c1 = "%d Greek runs in the row (%d bound to rp, %d to sbl); each is an exact substring of the verse line it cites in Rev_rp.txt or Rev_sbl.txt (signs kept); 0 failures, 0 unbound; verses cited run from Rev.%d.%d to Rev.%d.%d." % ((len(q), nrp, nsb) + min(x[2] for x in q) + max(x[2] for x in q))
    exp_s = [v for v in vs if v in SIGNV]
    sent = [s for s in re.split(r"(?<=\)\.) ", r["boundary_rationale"]) if re.search(r"\bsigns?\b", s) and "pilcrow" not in s]
    listed = sorted({(int(x), int(y)) for s in sent for x, y in re.findall(r"\b(\d+):(\d+)\b", s)})
    neg = any(re.search(r"\bno\b|lacks", s) for s in sent)
    ok_s = (listed == exp_s and not neg) if exp_s else (neg and set(listed) <= set(vs))
    assert ok_s, (rid, listed, exp_s)
    st = {}
    for x in q:
        if x[1] == "rp" and x[2] in DIFF: st.setdefault(c6(x[3], x[2]), set()).add(cv(x[2]))
    dv = [cv(v) for v in vs if v in DIFF]
    c6f = [f["id"] for f in findings if f["row_id"] == rid and f in (FA, FC, FD, FG)]
    c2 = "SBLGNT sign verses in span per pmarks_Rev.json: %s; the row lists exactly these as bare locations in boundary_rationale%s. Difference verses in span: %s. RP quotations at difference verses, by skeleton test against Rev_sbl.txt: %s. %s" % (
        ", ".join(cv(v) for v in exp_s) or "none", "" if exp_s else " (it states that there is none)", ", ".join(dv) or "none",
        "; ".join("%s at %s" % (kk, ", ".join(sorted(vv))) for kk, vv in sorted(st.items())) or "none quoted",
        ("Every ON_SIGN or NOT_CONTIG quotation has SBLGNT's wording at that point disclosed, except those in " + ", ".join(c6f) + ".") if c6f else "Every ON_SIGN or NOT_CONTIG quotation has SBLGNT's wording at that point disclosed in device_notes and boundary_evidence_refs; no rival is rejected on a word SBLGNT lacks.")
    alltxt = json.dumps(r, ensure_ascii=False)
    toks = re.findall(r"(?:web|rp|sbl):Rev\.\d+\.\d+", alltxt)
    assert "12.18" not in alltxt and "12:18" not in alltxt and "Rev.13.1" not in alltxt.replace("Rev.13.18", "")
    c3 = "span %s is on the WEB face at offset zero and lies inside %s; %d face-prefixed ref tokens, none at 12:18 and none at 13:1; the row neither holds 13:1 nor ends at 12:17, so §8 rule 11 does not reach it; citation_sweep.py REFS arms GREEN on the private copy." % (r["span"], r["parent_collection"].split(" ")[0], len(toks))
    p = prev(a)
    c4 = "Onset Rev.%d.%d, RP head: %s | SBLGNT head: %s | close of the unit before, Rev.%d.%d, RP tail: %s | row close Rev.%d.%d, RP tail: %s | next verse Rev.%d.%d, RP head: %s | Judgment, the Greek %s." % (
        a + (head(RP, a, 5), head(SBL, a, 5)) + p + (tail(RP, p, 4),) + b + (tail(RP, b, 4),) + nxt(b) + (head(RP, nxt(b), 4), (SEAM[rid] % G3485) if "%s" in SEAM[rid] else SEAM[rid]))
    exp_p = [v for v in [a] + vs[1:] + [nxt(b)] if v in STARTS]
    ps = [s for s in re.split(r"(?<=\)\.) ", r["boundary_rationale"]) if "pilcrow" in s]
    pos = sorted({(int(x), int(y)) for s in ps if not re.search(r"\bno RP pilcrow\b", s) for x, y in re.findall(r"\b(\d+):(\d+)\b", s)})
    negv = sorted({(int(x), int(y)) for s in ps for x, y in re.findall(r"no RP pilcrow at (\d+):(\d+)", s)})
    assert pos == exp_p, (rid, pos, exp_p); assert all(v not in STARTS for v in negv)
    mf = [f["id"] for f in findings if f["row_id"] == rid and (f is SRC.get(rid) or f is WKF.get(rid) or f is FF)]
    c5 = "pmarks_Rev.json: RP verse-start pilcrows on the disclosure set (first verse %s, interior verses, verse after the last %s): %s; none mid-verse in span (%s). The row's positive pilcrow claims are exactly these; its denials (%s) are true of the file. No WEB paragraph start or SBLGNT sign is offered as an RP mark. %s" % (
        cv(a), cv(nxt(b)), ", ".join(cv(v) for v in exp_p) or "none", not any(v in MID for v in vs), ", ".join(cv(v) for v in negv) or "none made",
        ("Findings: " + ", ".join(mf) + ".") if mf else "Sources named are pmarks_Rev.json throughout; the chapter-first absence, where stated, is said to decide nothing.")
    dq = sorted({cv(x[2]) for x in q if x[2] in DEP})
    if rid == "W7-010": c6s = "rev_web_departures.v1.json has one entry in this part, Rev.16.4 (number of the verb of becoming). The rival argument of this row quotes RP at that point and argues from the Greek, without the WEB wording: %s." % FH["id"]
    elif rid == "W7-011": c6s = "Rev.16.4 is in span and in rev_web_departures.v1.json. device_notes carries the file's disclosure line with the WEB wording 'they became' (found in Rev_web_clean.txt Rev.16.4); the row's own argument rests on RP quotations of 16:5-16:7 and not on the number of that verb. The sentence lacks a tier word: %s." % FI["id"]
    elif rid == "W7-006": c6s = "No entry of rev_web_departures.v1.json lies in %s. At Rev.15.3 the row quotes RP, discloses SBLGNT at the sign and quotes the WEB phrase 'King of the nations', which is an exact substring of Rev_web_clean.txt Rev.15.3; no WEB-only feature is offered as Greek evidence." % r["span"]
    else: c6s = "No entry of rev_web_departures.v1.json lies in %s or at a verse the row quotes (%s); WEB footnote markers, where the row mentions them, are said not to bear on the seam; no WEB-only feature is offered as Greek evidence and RP's grammar is corrected nowhere." % (r["span"], ", ".join(dq) or "none")
    tw = sum(len(TIERW.findall(r[f])) for f in PROSE) + sum(len(TIERW.findall(e)) for e in r["boundary_evidence_refs"])
    tfs = [f["id"] for f in findings if f["row_id"] == rid and f["tier"] == "tier"]
    c7 = "%d tier words in the three prose fields and the refs entries of span %s; counts and offsets claimed as MEASURED: none; readings are EXTRACTED with a file named. %s" % (tw, r["span"], ("Tier findings: " + ", ".join(tfs) + ".") if tfs else "Grammatical labels in this row stand in INFERRED sentences, as §8 rule 3 sets; no tier finding.")
    recs = LR.get(rid, [])
    c8 = "Layer re-check against W7_word_study.v1.jsonl (work/s04_layer.py), span %s: %s Verdicts: %d HOLDS, 0 CONFLICTS, 0 UNAVAILABLE." % (r["span"], LNOTE[rid], len(recs))
    assert LNOTE[rid].startswith("%d record" % len(recs)), (rid, len(recs))
    entry = {"row_id": rid, "checks": [{"step": "1 splices", "result": c1}, {"step": "2 witness differences", "result": c2}, {"step": "3 numbering and the standing clause", "result": c3},
        {"step": "4 the seam in Greek, from both sides", "result": c4}, {"step": "5 marks in both directions", "result": c5}, {"step": "6 the versional face", "result": c6s},
        {"step": "7 tiers on Greek claims", "result": c7}, {"step": "8 layer re-check", "result": c8}], "layer_recheck": recs}
    rows_checked.append(entry)
    items.write(json.dumps({"reviewer": "L2", "execution_id": "rev_review_l2_w7_a1#e1", "rows_sha256": rows_sha, "unit": entry, "findings": [f for f in findings if f["row_id"] == rid]}, ensure_ascii=False) + "\n")
    open(OUT + r"\work\cursor.json", "w", encoding="utf-8", newline="\n").write(json.dumps({"next": rows[n + 1]["decision_id"] if n + 1 < len(rows) else "DONE", "saved": n + 1}))
items.close()
# ---- end_review
er = []
for d in L["disagreements"]:
    if d["diff"]:
        ref = k(d["rp"].split(":")[1]); rid = [r["decision_id"] for r in rows if span(r)[0] <= ref <= span(r)[1]][0]
        er.append({"rule": "parse_disagreement", "row_id": rid, "tokens": [d["rp"], d["sbl"]], "layer_rows": [d["rp"], d["sbl"]],
                   "what": "identical form (the article before the last noun of Rev.%d.%d); RP edition parse_code %s (tier %s), SBLGNT edition parse_code %s (tier %s); the decodes differ in %s: %s. The noun that follows differs between the witnesses at the sign. Both parsings are cited, they disagree, and neither is chosen." % (ref + (d["rp_code"], d["tiers"][0], d["sbl_code"], d["tiers"][1], ", ".join(d["diff"]), json.dumps(d["diff"])))})
onesided = [d for d in L["disagreements"] if not d["diff"]]
# ---- targets
nu = [r["decision_id"] for r in rows if re.search(r"NA28|Nestle|\bNU\b|Textus", json.dumps(r, ensure_ascii=False))]
T = [
 {"target": "12:1-14:20 the great signs cycle; the 12:18/13:1 variant and versification seam", "rows": ["W7-001", "W7-002", "W7-003", "W7-004"], "follows_disposition": True,
  "evidence": ["The disposition places the seam 12:17/13:1 and the row holding 13:1 in part W6. Of P21 to P26 this part holds P24 to P26 (rows W7-001 to W7-004, Rev.14.1-Rev.14.20, check_tiling.py GREEN, 49 of 49 verses).",
               "work/s05_build.py: no string field of any of the 15 rows holds a 12:18 or 13:1 token on any face; no span starts or ends at 12:18; citation_sweep.py zone_ref_warn_count 0.",
               "W7-001 opens at Rev.14.1 on the vision formula with its second member and a new subject (RP head: %s); it cites Rev.13.18 without quoting it. Whether the row's own words keep to §8 rule 4 on narrated order is the literary-form lens's to say." % head(RP, (14, 1), 4)]},
 {"target": "15:1-16:21 bowls with the 15:2-4 hymn", "rows": [r["decision_id"] for r in rows[4:]], "follows_disposition": True,
  "evidence": ["P27 is rows W7-005 (15:1), W7-006 (15:2-15:4) and W7-007 (15:5-15:8); P28 is rows W7-008 to W7-015 (16:1-16:21); no row straddles 15:8/16:1 (_validate_writer_part_rev.py --part W7: tiling EXACT, verdict GREEN).",
               "The hymn of 15:3-15:4 stays with 15:2 in W7-006; the speech-introducing forms stand in Rev.15.3 (rp word 14, a participle of G3004, REPORTED in the layer), so the song's introduction and the song are in one row. Whether 15:2-15:4 faces back is argued as the row's rival and left open at medium_low.",
               "15:8/16:1, graded C: W7-007 and W7-008 both carry medium_low and name the rival; in Greek the seam is neutral (hearing formula at Rev.16.1 against the repeated sanctuary noun; RP head of 16.1: %s)." % head(RP, (16, 1), 7),
               "16:15 is not split out: it lies inside W7-014 (16:12-16:16), with its speaker written contested (Jesus or God) and the signal quoted from RP (§8 rule 7).",
               "Open against rows of this target: %s." % ", ".join(f["id"] for f in findings if f["row_id"] >= "W7-005" and f["kind"] == "DEFECT")]},
 {"target": "Majority-text vs NA28 readings disclosed at every affected row", "rows": [r["decision_id"] for r in rows], "follows_disposition": False,
  "evidence": ["Rev.15.3, the one reading of the disposition's list that lies in this part: W7-006 quotes RP (%s), discloses SBLGNT (%s) and the WEB phrase 'King of the nations', all exact substrings of the three files (work/s05_build.py, MEASURED); the WEB follows RP there." % (tail(RP, (15, 3), 4), tail(SBL, (15, 3), 4)),
               "No row names a Nestle-Aland or other unstaged edition's reading (regex over all fields: %d rows hit)." % len(nu),
               "Sign verses are listed as bare locations in all 15 rows and agree with pmarks_Rev.json (step 2 of each row).",
               "The disposition is not met at every affected row: under §8 rule 10 and C6 the SBLGNT wording is missing at four quotation sites: %s (W7-001 at 14:1 and 14:3, W7-002 at 14:8 and at 14:13, W7-008 at 16:1). All other ON_SIGN or NOT_CONTIG quotations (work/s03_bytes.py: 99 RP quotations at difference verses, 67 CLEAR, 4 ON_SIGN, 28 NOT_CONTIG, counted per field occurrence) carry SBLGNT's wording." % ", ".join(x["id"] for x in (FA, FC, FD, FG))]},
]
summ = {"defects": sum(1 for f in findings if f["kind"] == "DEFECT"), "concerns": sum(1 for f in findings if f["kind"] == "CONCERN"),
        "by_tier": {t: sum(1 for f in findings if f["tier"] == t) for t in ("byte", "row", "tier", "wording")}}
rep = json.load(open(OUT + r"\work\W7_rows.jsonl.validator_report.json", encoding="utf-8"))
print("report keys", list(rep.keys())[:20])
for kk, vv in rep.items():
    if isinstance(vv, dict):
        for k2, v2 in vv.items():
            if k2 in ("universals", "register"): print(kk, k2, json.dumps(v2, ensure_ascii=False)[:700])
WP = OUT + "\\work\\"
tool_runs = [
 {"tool": "work/s01_pins.py", "args": "(none)", "rc": 0, "result": "26 of 26 pinned inputs matched their sha256; rows copied to work/W7_rows.jsonl (15 rows); ledger lines 3412-3434 read (OW-36)"},
 {"tool": "work/s02_look.py", "args": "(none)", "rc": 0, "result": "rows dumped to work/rows_pretty.txt; pmarks, departures and extract shape printed (extract: 2481 word rows, 290 lemma rows)"},
 {"tool": "work/s03_bytes.py", "args": "(none)", "rc": 0, "result": "238 Greek runs in the rows, 0 not exact substrings, 0 unbound; U+00B6 in Rev_rp.txt: %d; C6: 99 RP quotations at difference verses (67 CLEAR, 4 ON_SIGN, 28 NOT_CONTIG)" % PIL},
 {"tool": "work/s04_layer.py", "args": "(none; run twice, the second time with claim 32 added)", "rc": 0, "result": "32 claims located in the extract; 1194 twin pairs in the part, 21 identical-form pairs flagged (1 with a decoded difference, in gender; 20 where one edition gives no case, gender, number or mood)"},
 {"tool": "SP/Rev/tools/run_validator_suite.py", "args": "work/W7_rows.jsonl", "rc": 0, "result": "hard_status GREEN; triage_flags 457 (universals FLAGS, register FLAGS; flags only); citation_sweep GREEN; greek_normalize_dryrun ok=246 fixed=0 defects=0; web_quotes, refs_mirror, mark_symmetry, ngram7, cap_sweep, role_tokens, placeholders GREEN; report written beside the copy in work/"},
 {"tool": "SP/Rev/tools/check_tiling.py", "args": "work/W7_rows.jsonl --range Rev.14.1-Rev.16.21", "rc": 0, "result": "GREEN; 49 of 49 verses covered, 15 decisions, 0 problems"},
 {"tool": "SP/Rev/tools/citation_sweep.py", "args": "work/W7_rows.jsonl", "rc": 0, "result": "GREEN; 0 problems, nfd_degraded 0, sbl_sigla_stripped 0, zone_ref_warns 0"},
 {"tool": "SP/Rev/tools/check_marks.py", "args": "work/W7_rows.jsonl", "rc": 0, "result": "GREEN; 15 rows checked, 15 citing marks, 0 flags, 0 warns (it does not test the file a mark claim names)"},
 {"tool": "SP/Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work/W7_rows.jsonl --part W7", "rc": 0, "result": "verdict GREEN; tiling EXACT; 1 warning (W7-008: one-verse row at 16:1 outside the strategy's candidates)"},
 {"tool": "work/s06_patch.py", "args": "(none)", "rc": 0, "result": "DEVIATION, disclosed: this small ASCII-only script, which rewrote five strings of work/s05_build.py, was written with a shell heredoc, against the brief's rule that scripts are written with the file-writing tool. It holds no Greek and no escapes, wrote only inside OUT/work, and its effect is the present text of work/s05_build.py"},
 {"tool": "work/s05_build.py", "args": "(none; five runs: two stopped on assertions of its own before writing the deliverable (a sentence filter, then a line filter), three completed; the last is the one recorded)", "rc": 0, "result": "deliverable, work/items.jsonl (15 lines) and work/cursor.json written; every exact_correction old string asserted to occur exactly once in its field; Greek collation of the deliverable below"},
]
D = {"attempt_id": "rev_review_l2_w7_a1", "execution_id": "rev_review_l2_w7_a1#e1", "book": "Rev", "lane": "L2", "part": "W7",
     "model_ordered": "Fable (the launch message orders a Fable blind CHECKER lane under OW-42 and names no model id; the running model reports itself as claude-fable-5-2)",
     "rows_file": {"path": "Rev/writer_landed/W7/W7_rows.jsonl", "sha256": rows_sha},
     "rows_reviewed": [r["decision_id"] for r in rows], "findings": findings, "rows_checked": rows_checked, "target_answers": T, "tool_runs": tool_runs,
     "greek_collation": None, "end_review": er, "summary": summ,
     "unresolved_uncertainty": [
      {"what": "%d further identical-form twin pairs in the part where only one edition's decode carries case, gender, number or mood (RP's indeclinable codes N-PRI and A-NUI against a declined SBLGNT parse; RP's verb code against SBLGNT's particle code for the second word of the vision formula). They are not listed in end_review, which holds the one pair whose decoded values differ; their ids are in work/layer.json." % len(onesided), "why_it_matters": "If the owner's parse-disagreement rule is meant to include one-sided parses, the end-review list for this part is %d tokens longer." % len(onesided)},
      {"what": "Step 8 covers the 32 phrases I read as grammar, lemma or meaning claims; the selection is my reading of the rows and is not provably exhaustive. Lexicon senses were checked on the TBESG gloss column only; full Abbott-Smith, TBESG and LSJ entries were not read (the gloss column gives 'to be' for the verb of Rev.16.4 and 'secondly' for the ordinal of Rev.14.8 and Rev.16.3).", "why_it_matters": "A sense claim that only a full entry could contradict would not have been caught; no Abbott-Smith entry was cited, so no K_AS_LEMMA_UNNUMBERED attachment arises."},
      {"what": "Whether C6's 'not contiguous in SBLGNT' is meant to reach a spelling-only difference with no sign (the numeral at Rev.14.1 and Rev.14.3) and a sign pair whose inner wording equals RP's (Rev.14.8).", "why_it_matters": "Two of the four disclosure DEFECTs rest on the literal reading of §8 rule 10; the other two (Rev.14.13, Rev.16.1) concern wording that differs at a sign in a close warrant."},
      {"what": "The exact corrections for the four disclosure findings change device_notes only; refs_mirror and the suite were not re-run on corrected rows.", "why_it_matters": "A mirrored sbl: entry in boundary_evidence_refs may be needed for the suite to stay GREEN."},
      {"what": "The suite's 457 triage flags (universals, register) were not examined one by one; they belong to form and register, outside this lens. The content of the SBLGNT sign at Rev.16.5, a sign verse without a skeleton difference, is UNAVAILABLE (no apparatus is staged).", "why_it_matters": "A flag is a question, not a verdict; the literary-form lens or the BOSS may need to open them."}],
     "e19_selfreport": "I ran no listing and no glob. Every file was opened by its exact path as the brief gives it; no existence check, directory listing, wildcard or recursive search was run on SP, on OUT or anywhere else; no transcript, output file or compaction summary was opened. Nothing was written outside the OUT directory.",
     "limit": "one lens; candidate-only, non-authorizing research review"}
def runs_in(o, acc):
    if isinstance(o, str): acc.extend(m.group(0) for m in RUN.finditer(o))
    elif isinstance(o, list): [runs_in(x, acc) for x in o]
    elif isinstance(o, dict): [runs_in(x, acc) for x in o.values()]
acc = []; runs_in(D, acc)
miss = [t for t in acc if t not in rpraw and t not in sblraw]
print("deliverable greek runs", len(acc), "missing", len(miss)); [print("  MISS", repr(t)) for t in miss[:10]]
assert not miss
D["greek_collation"] = {"strings_checked": len(acc), "all_found": True, "method": "work/s05_build.py: every Greek-script run (Greek letters, combining marks, critical signs, joined by spaces and Greek punctuation) in every string of this deliverable is tested as an exact substring of Rev_rp.txt or Rev_sbl.txt (signs kept); every Greek string was sliced by script from the rows copy or the witness files and none was typed. The 238 runs of the rows themselves were each tested against the verse line they cite (work/s03_bytes.py)."}
out = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in out
open(OUT + r"\lens_L2_W7.json", "w", encoding="utf-8", newline="\n").write(out)
b = open(OUT + r"\lens_L2_W7.json", "rb").read()
print("deliverable sha256", hashlib.sha256(b).hexdigest(), "bytes", len(b), "CR", b.count(b"\r"))
print("findings", len(findings), summ, "end_review", len(er), "one-sided", len(onesided), "rows_checked", len(rows_checked), "layer records", sum(len(x["layer_recheck"]) for x in rows_checked))
for f in findings: print(" ", f["id"], f["row_id"], f["kind"], f["tier"], f["field"][:12], "corr" if f["exact_correction"] else "null")
print(rows_checked[7]["checks"][3]["result"]); print(FE["evidence"][0]); print(FI["evidence"][0][-120:]); print(WKF["W7-005"]["evidence"][1]); print(WKF["W7-004"]["evidence"][1]); print(SRC["W7-004"]["exact_correction"]["new"]); print(FA["exact_correction"]["new"][-200:]); print(T[2]["evidence"][0])
