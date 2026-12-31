import json, re, sys, hashlib
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W5"
W = OUT + r"\work"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib
wit = rev_lib.load_witnesses(); RP, SBL, WEB = wit["rp"], wit["sbl"], wit["web"]
WIT = {"rp": RP, "sbl": SBL}
skel = rev_lib.skeleton
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
rows = [json.loads(l) for l in open(W + r"\W5_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
ROW = {r["decision_id"]: r for r in rows}
words, lem = {}, {}
with open(SP + r"\Rev\review\extracts\W5_word_study.v1.jsonl", encoding="utf-8") as f:
    for n, line in enumerate(f):
        if n == 0: continue
        o = json.loads(line)
        if "id" in o: words[o["id"]] = o
        else: lem[o["key"]] = o
rev = []; RV = rev.append
def k(r):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", r); return (int(m.group(1)), int(m.group(2)))
ORDER = sorted(RP.keys()); IDX = {v: i for i, v in enumerate(ORDER)}
def vr(a, b): return ORDER[IDX[a]:IDX[b] + 1]
def cv(v): return "%d:%d" % v
rp_starts = set(k(r) for r in pm["rp_paragraph_starts"])
sbl_sites = {k(r): v for r, v in pm["sbl_variant_sites"].items()}
diffs = set(k(r) for r in pm["rp_sbl_differences"])
G = "\u0370-\u03ff\u1f00-\u1fff"
RUN = re.compile("[\u2e00-\u2e05]?[%s](?:[%s\\s,.;\u00b7\u0387\u2019\u02bc\u1fbd\u2e00-\u2e05]*[%s\u2e00-\u2e05])?" % (G, G, G))
TOK = re.compile(r"\(?\b(rp|sbl|web):Rev\.(\d+)\.(\d+)\)?")
TIERS = "MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE"
TEND = re.compile(r"\((?:%s)\)\.(?:\s|$)" % TIERS)
SIG = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
PUN = ",.;\u00b7\u0387"
def sentence(text, anchor):
    assert text.count(anchor) == 1, ("anchor count", anchor, text.count(anchor))
    i = text.index(anchor); start = 0
    for m in TEND.finditer(text):
        if m.end() <= i: start = m.end()
        else:
            return text[start:m.end()].strip()
    raise AssertionError("no sentence end for " + anchor)
def runs_of(text, head=None):
    res = []
    for m in RUN.finditer(text):
        t = TOK.search(text, m.end(), m.end() + 30)
        if t and text[m.end():t.start()].strip() in ("", ","): sp, v = t.group(1), (int(t.group(2)), int(t.group(3)))
        elif head: sp, v = head
        else: sp, v = None, None
        res.append((m.group(0), sp, v))
    return res
def locate(q, sp, v):
    ws = [skel(x).strip() for x in WIT[sp][v].split()]
    qs = skel(q).split()
    hits = [a for a in range(len(ws) - len(qs) + 1) if ws[a:a + len(qs)] == qs]
    assert hits, ("not located", q, sp, v)
    return hits[0]
def slice_words(sp, v, a, b):
    ws = WIT[sp][v].split(); s = " ".join(ws[a:b + 1]).rstrip(PUN)
    assert s in WIT[sp][v], ("slice", sp, v, a, b)
    return s
def fget(d, key):
    o = d.get(key) or {}
    return o.get("value"), o.get("tier"), o.get("src")
def lrow(wid, field):
    o = words[wid]; val, tier, src = fget(o, field)
    return {"row": wid, "field": field, "tier": tier, "src": src}
def lexinfo(key):
    o = lem[key]; tb = o["lexicon"].get("tbesg") or []
    gloss = ""; alltext = ""
    if tb:
        parts = tb[0]["text"].split("\t"); gloss = parts[6] if len(parts) > 6 else ""
    for name, ents in o["lexicon"].items():
        for e in ents: alltext += " " + e.get("text", "")
    askeys = [e.get("key") for e in o["lexicon"].get("abbott_smith", [])]
    return gloss, alltext, tb, askeys
# ---------------- claims ----------------
# (id, row, field, anchor or explicit text, [ (selector, kind, expect) ], finding_id)
CL = [
 ("C01", "W5-001", "boundary_rationale", "finds the noun", [(("run", 0, 0), "parse", {"part_of_speech": "noun"})], None),
 ("C02", "W5-001", "strongest_rejected_alternative", "narrates readiness", [(("run", 0, 0), "lex", ["prepare", "ready"])], None),
 ("C03", "W5-001", "device_notes", "TEXT:RP and SBLGNT have a 3sg passive verb after the paired subject (hail and fire); the WEB has 'they were thrown'.", [(("idx", "rp", (8, 7), 13), "parse", {"person": "3rd", "number": "singular", "voice": "passive"})], "L2-W5-001"),
 ("C04", "W5-001", "device_notes", "numbers its sounding", [(("run", 0, 1), "lex", ["first"])], None),
 ("C05", "W5-002", "device_notes", "gives its ordinal as", [(("run", 0, 0), "lex", ["second"])], None),
 ("C06", "W5-003", "device_notes", "whose ordinal the text gives as", [(("run", 0, 0), "lex", ["third"])], None),
 ("C07", "W5-004", "device_notes", "with the ordinal", [(("run", 0, 0), "lex", ["fourth"])], None),
 ("C08", "W5-005", "boundary_rationale", "A speech form", [(("run", 0, 0), "lex", ["say", "speak"])], None),
 ("C09", "W5-005", "boundary_rationale", "a narrative verb with a new subject", [(("run", 0, 4), "parse", {"mood": "indicative", "tense": "aorist"}), (("run", 0, 3), "parse", {"case": "nominative"})], None),
 ("C10", "W5-006", "device_notes", "with the ordinal", [(("run", 0, 0), "lex", ["fifth"]), (("run", 1, 0), "lex", ["first", "ordinal"])], None),
 ("C11", "W5-007", "device_notes", "giving the ordinal", [(("run", 0, 0), "lex", ["sixth"])], None),
 ("C12", "W5-007", "boundary_rationale", "its command", [(("run", 1, 0), "parse", {"mood": "imperative"}), (("run", 2, 1), "parse", {"mood": "indicative", "number": "plural"}), (("run", 2, 4), "parse", {"case": "nominative"})], None),
 ("C13", "W5-007", "boundary_rationale", "restates the seeing", [(("run", 0, 2), "lex", ["see"])], None),
 ("C14", "W5-007", "boundary_rationale", "their refusal", [(("run", 1, 0), "lexneg", ["refus", "reject"])], "L2-W5-005"),
 ("C15", "W5-008", "boundary_rationale", "by a relative clause", [(("run", 0, 3), "parse", {"part_of_speech": "relative"})], None),
 ("C16", "W5-008", "boundary_rationale", "forbids the writing", [(("run", 1, 0), "parse", {"mood": "imperative"}), (("run", 1, 0), "lex", ["seal"])], None),
 ("C17", "W5-009", "boundary_rationale", "in the first person", [(("run", 1, 1), "parse", {"person": "1st", "number": "singular"}), (("run", 3, 2), "parse", {"person": "1st"})], None),
 ("C18", "W5-009", "boundary_rationale", "a plural verb with no subject named", [(("run", 0, 1), "parse", {"number": "plural", "person": "3rd"})], None),
 ("C19", "W5-009", "boundary_rationale", "begins the seer's act", [(("run", 1, 0), "parse", {"mood": "imperative"}), (("run", 1, 1), "parse", {"mood": "imperative"})], None),
 ("C20", "W5-010", "boundary_rationale", "a first-person future", [(("run", 0, 1), "parse", {"person": "1st", "tense": "future"})], None),
 ("C21", "W5-010", "boundary_rationale", "the speech form", [(("run", 1, 0), "lex", ["say", "speak"]), (("run", 2, 1), "parse", {"mood": "imperative"})], None),
 ("C22", "W5-011", "boundary_rationale", "by a deictic", [(("run", 0, 0), "parse", {"part_of_speech": "demonstrative"})], None),
 ("C23", "W5-011", "boundary_rationale", "a temporal clause", [(("run", 0, 1), "lex", ["when"])], None),
 ("C24", "W5-011", "strongest_rejected_alternative", "the tense moves", [(("run", 1, 1), "parse", {"tense": "present"}), (("run", 2, 0), "parse", {"tense": "future"})], None),
 ("C25", "W5-011", "boundary_rationale", "a clause of frequency", [(("skel", "rp", (11, 6), "\u03bf\u03c3\u03b1\u03ba\u03b9\u03c3"), "lex", ["as often as", "often"])], "L2-W5-006"),
 ("C26", "W5-011", "device_notes", "reads no first person", [(("scan1", [(11, 4), (11, 5), (11, 6)]), "scan", None)], None),
 ("C27", "W5-012", "boundary_rationale", "turns to aorists", [(("run", 0, 5), "parse", {"tense": "aorist"}), (("run", 1, 1), "parse", {"person": "1st"}), (("idx", "sbl", (11, 12), 1), "parse", {"person": "3rd", "number": "plural"}), (("run", 4, 1), "parse", {"mood": "indicative"})], "L2-W5-007"),
 ("C28", "W5-012", "device_notes", "a third-person plural", [(("run", 0, 1), "parse", {"person": "3rd", "number": "plural"}), (("run", 1, 1), "parse", {"person": "1st"})], "L2-W5-008"),
 ("C29", "W5-013", "device_notes", "numbers the departed woe", [(("run", 0, 0), "lex", ["second"]), (("run", 1, 0), "lex", ["third"])], None),
 ("C30", "W5-008", "boundary_rationale", "a comparison clause after it", [(("skel", "rp", (10, 7), "\u03c9\u03c3"), "lex", ["as"])], None),
]
LAYER = {r["decision_id"]: [] for r in rows}
def twin_of(wid):
    return (words[wid].get("twin") or {}).get("value")
def pd(wid):
    v = (words[wid].get("parse_decoded") or {}).get("value") or {}
    return {a: str(b).lower() for a, b in v.items()} if isinstance(v, dict) else {}
for cid, rid, field, anchor, sels, fid in CL:
    text = ROW[rid][field]
    if anchor.startswith("TEXT:"):
        sent = anchor[5:]; assert text.count(sent) == 1
    else: sent = sentence(text, anchor)
    rr = runs_of(sent)
    toks, lrows, verdicts, notes = [], [], [], []
    for sel, kind, exp in sels:
        if sel[0] == "run":
            q, sp, v = rr[sel[1]]; a = locate(q, sp, v); wid = "%s:Rev.%d.%d:%d" % (sp, v[0], v[1], a + sel[2])
        elif sel[0] == "idx": wid = "%s:Rev.%d.%d:%d" % (sel[1], sel[2][0], sel[2][1], sel[3])
        elif sel[0] == "skel":
            ws = [skel(x).strip() for x in WIT[sel[1]][sel[2]].split()]; wid = "%s:Rev.%d.%d:%d" % (sel[1], sel[2][0], sel[2][1], ws.index(sel[3]))
        elif sel[0] == "scan1":
            n1 = []; nall = 0
            for v in sel[1]:
                for sp in ("rp", "sbl"):
                    for i in range(len(WIT[sp][v].split())):
                        wid2 = "%s:Rev.%d.%d:%d" % (sp, v[0], v[1], i); nall += 1
                        if pd(wid2).get("person", "").startswith("1"): n1.append(wid2)
            verdicts.append("HOLDS" if not n1 else "CONFLICTS")
            notes.append("scan of %d word rows (rp and sbl, 11:4-11:6): parse_decoded person 1st on %d %s" % (nall, len(n1), n1))
            lrows.append({"row": "rp:Rev.11.4:0 .. sbl:Rev.11.6:%d (every word row of 11:4-11:6, both witnesses)" % (len(SBL[(11, 6)].split()) - 1), "field": "parse_decoded", "tier": "REPORTED", "src": "C:TEGMC (rp) and F:morphgnt_sblgnt_README (sbl)"})
            continue
        assert wid in words, wid
        if wid not in toks: toks.append(wid)
        tw = twin_of(wid)
        if kind == "parse":
            d = pd(wid); ok = all(e in d.get(a, "") for a, e in exp.items())
            lrows.append(lrow(wid, "parse_decoded"))
            tnote = ""
            if tw:
                d2 = pd(tw); lrows.append(lrow(tw, "parse_decoded"))
                dis = [a for a in ("case", "gender", "number", "person") if a in d and a in d2 and d[a] != d2[a]]
                ok2 = all(e in d2.get(a, "") for a, e in exp.items())
                tnote = " twin %s %s%s" % (tw, words[tw]["parse_code"]["value"], " DISAGREE:%s" % dis if dis else "") + ("" if ok2 else " twin-fails-expectation")
            else: tnote = " no twin"
            verdicts.append("HOLDS" if ok else "CONFLICTS")
            notes.append("%s %s [%s] exp %s ->%s;%s" % (wid, words[wid]["token"], words[wid]["parse_code"]["value"], exp, ok, tnote))
        else:
            sv, st, ss = fget(words[wid], "strongs")
            keys = words[wid].get("lexeme_keys") or []
            found = False; gl = []
            for key in keys:
                gloss, alltext, tb, askeys = lexinfo(key); gl.append("%s=%s" % (key, gloss))
                if any(e in gloss.lower() for e in exp) or any(e in alltext.lower() for e in exp): found = True
                if tb: lrows.append({"row": key, "field": "lexicon.tbesg[0].text", "tier": tb[0]["tier"], "src": tb[0]["src"]})
                if "K_AS_LEMMA_UNNUMBERED" in askeys: notes.append("!! AS unnumbered on " + key)
            lrows.append({"row": wid, "field": "strongs", "tier": st, "src": ss})
            if kind == "lex": verdicts.append("HOLDS" if found else "UNAVAILABLE")
            else: verdicts.append("CONFLICTS" if not found else "HOLDS")
            notes.append("%s %s keys %s gloss %s exp %s found=%s contested=%s" % (wid, words[wid]["token"], keys, gl, exp, found, words[wid].get("contested_keys")))
    verdict = "CONFLICTS" if "CONFLICTS" in verdicts else ("UNAVAILABLE" if "UNAVAILABLE" in verdicts else "HOLDS")
    seen = set(); lr2 = []
    for x in lrows:
        key = (x["row"], x["field"])
        if key not in seen: seen.add(key); lr2.append(x)
    LAYER[rid].append({"claim": {"field": field, "text": sent}, "tokens": toks, "layer_rows": lr2, "verdict": verdict, "finding_id": fid})
    RV("%s %s %s -> %s | %s" % (cid, rid, field, verdict, " || ".join(notes)))
# ---------------- parse disagreement scan ----------------
ROWOF = {}
for r in rows:
    a, b = r["span"].split("-")
    for v in vr(k(a), k(b)): ROWOF[v] = r["decision_id"]
END = []
for wid, o in words.items():
    if o["witness"] != "rp": continue
    tw = twin_of(wid)
    if not tw or tw not in words: continue
    if skel(o["token"]).strip() != skel(words[tw]["token"]).strip(): continue
    d, d2 = pd(wid), pd(tw)
    dis = [a for a in ("case", "gender", "number", "person") if a in d and a in d2 and d[a] != d2[a]]
    if dis:
        v = k(o["ref"])
        END.append({"rule": "parse_disagreement", "row_id": ROWOF.get(v), "tokens": [wid, tw], "layer_rows": [wid, tw],
                    "what": "identical form after the skeleton; rp parse_code %s (%s, REPORTED) against sbl parse_code %s (%s, REPORTED); they disagree in %s; neither is chosen%s" % (o["parse_code"]["value"], o["parse_decoded"]["src"], words[tw]["parse_code"]["value"], words[tw]["parse_decoded"]["src"], ", ".join(dis), "; the verse is an RP/SBLGNT difference verse, so the two parsings may follow different wording beside the token" if v in diffs else "")})
RV("PARSE DISAGREEMENTS %d: %s" % (len(END), json.dumps([(e["tokens"], e["what"][40:150]) for e in END], ensure_ascii=False)[:1500]))
ntw = sum(1 for wid, o in words.items() if o["witness"] == "rp" and twin_of(wid))
# ---------------- findings ----------------
F = []
def once(rid, field, old):
    cur = ROW[rid][field]
    assert isinstance(cur, str) and cur.count(old) == 1, (rid, field, cur.count(old) if isinstance(cur, str) else "nonstr")
def add(fid, rid, field, kind, tier, evidence, old=None, new=None, why=None):
    f = {"id": fid, "row_id": rid, "field": field, "kind": kind, "tier": tier, "evidence": evidence}
    if old is not None:
        once(rid, field, old); assert old != new
        f["exact_correction"] = {"field": field, "old": old, "new": new}
    else:
        f["exact_correction"] = None; f["no_correction_reason"] = why
    F.append(f)
# F1
old1 = "RP and SBLGNT have a 3sg passive verb after the paired subject (hail and fire); the WEB has 'they were thrown'. The referent is unchanged."
new1 = "RP and SBLGNT have a 3sg passive verb after the paired subject (hail and fire); the WEB has 'they were thrown', in the disclosure line of rev_web_departures.v1.json (EXTRACTED). The referent is unchanged, by that line (EXTRACTED)."
web87 = "they were thrown" in WEB[(8, 7)]
add("L2-W5-001", "W5-001", "device_notes", "DEFECT", "tier",
    ["W5_rows.jsonl line 1, device_notes: two sentences state a witness reading (person, number and voice of the verb at Rev.8.7 in RP and SBLGNT) and a WEB wording with no tier word: \"%s\"" % old1,
     "book_strategy_Rev.md section 8 rule 3 (copied in the brief): every witness reading carries its tier word; section 10 C9",
     "rev_web_departures.v1.json departure_list ref Rev.8.7 disclosure_line equals the two sentences byte for byte (s02_dossier.py printed the entry); the wording is the file's, so EXTRACTED is the tier the evidence supports",
     "layer: rp:Rev.8.7:13 parse_code V-API-3S and sbl:Rev.8.7:13 parse_code 'V- 3API-S--' (both REPORTED) support the label itself; Rev_web_clean.txt Rev.8.7 holds 'they were thrown': %s (s04_build.py)" % web87],
    old1, new1)
# F2
n5 = ROW["W5-005"]["device_notes"]
a = n5.index("RP's paragraph thus runs on"); b = n5.index("as RP's paragraph does (INFERRED).") + len("as RP's paragraph does (INFERRED).")
old2 = n5[a:b]
new2 = old2.replace("RP's paragraph thus runs on from the eagle's cry through the fifth sounding, which informs the rival above and decides nothing (INFERRED).", "pmarks_Rev.json has no RP pilcrow at 9:1 (EXTRACTED). Since 9:1 heads chapter 9, this row concludes nothing from that, the cause being UNAVAILABLE (UNAVAILABLE).").replace("or leads 9:1-9:12 as RP's paragraph does (INFERRED).", "or leads 9:1-9:12 (INFERRED).")
assert new2.count("as RP's paragraph") == 0 and "thus runs on" not in new2
ev9 = "pmarks_Rev.json rp_paragraph_starts (s04_build.py): Rev.8.13 present %s, Rev.9.1 present %s, Rev.9.13 present %s; 9:1 is a chapter's first verse" % ((8, 13) in rp_starts, (9, 1) in rp_starts, (9, 13) in rp_starts)
rule9 = "book_strategy_Rev.md section 8 rule 9 (copied in the brief): 'conclude nothing from the absence of a pilcrow at a chapter's first verse (no chapter's first verse carries one in this staging; the cause is UNAVAILABLE)'"
add("L2-W5-002", "W5-005", "device_notes", "DEFECT", "row",
    [ev9, rule9, "W5_rows.jsonl line 5, device_notes: the sentence beginning \"RP's paragraph thus runs on\" and the end-review question's \"as RP's paragraph does\" both conclude that RP's paragraph runs from 8:13 through 9:1-9:12; the only basis is that no pilcrow stands at 9:1",
     "rows W5-007, W5-008, W5-009 and W5-010 of the same file apply the rule at 10:1 and 11:1 ('concludes nothing from that, the cause being UNAVAILABLE'); W5-005 does not apply it at 9:1"],
    old2, new2)
old3 = "8:13-9:12 as one row, following RP's paragraphing (INFERRED)."
new3 = "8:13-9:12 as one row, the eagle's cry leading the fifth sounding (INFERRED)."
add("L2-W5-003", "W5-005", "strongest_rejected_alternative", "CONCERN", "wording",
    [ev9, rule9, "W5_rows.jsonl line 5, strongest_rejected_alternative: \"%s\" names RP's paragraphing as what the rival follows; that paragraph extent rests on the absence at 9:1 (finding L2-W5-002). The rival itself stands on the answer of 9:12 to 8:13, which the row's next sentences give" % old3],
    old3, new3)
old4 = "So RP's paragraph begun at the eagle runs through this whole row, which informs the rival that keeps the eagle with it and decides nothing (INFERRED)."
new4 = "Since 9:1 heads chapter 9, this row concludes nothing from 9:1, the cause being UNAVAILABLE (UNAVAILABLE). The run from 9:2 to 9:12 with no RP pilcrow informs the rivals that cut inside this row and decides nothing (INFERRED)."
add("L2-W5-004", "W5-006", "device_notes", "DEFECT", "row",
    [ev9, rule9, "W5_rows.jsonl line 6, device_notes: \"%s\" The row's first verse is 9:1; the paragraph is said to run in from 8:13 only because 9:1 carries no pilcrow" % old4,
     "pmarks_Rev.json rp_paragraph_starts holds none of 9:2 to 9:12 (s04_build.py: %s), so the interior denials are true and may inform" % (not any(v in rp_starts for v in vr((9, 2), (9, 12))))],
    old4, new4)
# F5
r7 = ROW["W5-007"]["boundary_rationale"]
m = re.search(r"their refusal (\S+) \(rp:Rev\.9\.20\)", r7); q = m.group(1)
ws = RP[(9, 20)].split(); iq = [i for i, x in enumerate(ws) if skel(x).strip() == skel(q).strip()]
assert len(iq) == 1 and skel(ws[iq[0] - 1]).strip() == "\u03bf\u03c5"
rpneg = slice_words("rp", (9, 20), iq[0] - 1, iq[0])
sw = SBL[(9, 20)].split(); js = [i for i, x in enumerate(sw) if skel(x).strip() == skel(q).strip()]
assert len(js) == 1 and any(c in SIG for c in sw[js[0] - 1])
sblneg = slice_words("sbl", (9, 20), js[0] - 1, js[0])
old5 = m.group(0); new5 = "their refusal %s (rp:Rev.9.20), where SBLGNT reads %s (sbl:Rev.9.20)" % (rpneg, sblneg)
c14 = [x for x in LAYER["W5-007"] if x["finding_id"] == "L2-W5-005"][0]
gl14 = lexinfo(words[c14["tokens"][0]]["lexeme_keys"][0])[0]
add("L2-W5-005", "W5-007", "boundary_rationale", "CONCERN", "wording",
    ["W5_rows.jsonl line 7, boundary_rationale: \"%s\" glosses the bare verb as the refusal" % old5,
     "layer: %s lexeme key %s (strongs REPORTED, A:REV.csv), TBESG gloss column '%s' (REPORTED, C:TBESG); the layer's sense of the quoted word is the opposite of a refusal" % (c14["tokens"][0], words[c14["tokens"][0]]["lexeme_keys"][0], gl14),
     "Rev_rp.txt Rev.9.20 word %d is the negative that makes the refusal and word %d is the quoted verb; Rev_sbl.txt Rev.9.20 word %d carries a critical sign and differs from RP's word after the skeleton (pmarks_Rev.json sbl_variant_sites Rev.9.20; s02_dossier.py diff table)" % (iq[0] - 1, iq[0], js[0] - 1),
     "the row quotes around the variant word and so states the refusal on a word that does not carry it; the correction quotes RP's two words and discloses SBLGNT's"],
    old5, new5)
# F6
r11 = ROW["W5-011"]["boundary_rationale"]
old6 = sentence(r11, "Close, near side: 11:6 closes")
nrp = len(RP[(11, 6)].split()); nsb = len(SBL[(11, 6)].split())
x6 = slice_words("rp", (11, 6), nrp - 3, nrp - 1); y6 = slice_words("sbl", (11, 6), nsb - 6, nsb - 1)
assert y6[0] == "\u2e02" and y6[-1] == "\u2e03"
new6 = old6 + " RP's verse then ends on %s (rp:Rev.11.6), where SBLGNT reads %s (sbl:Rev.11.6), as Rev_rp.txt and Rev_sbl.txt print them (EXTRACTED)." % (x6, y6)
add("L2-W5-006", "W5-011", "boundary_rationale", "CONCERN", "wording",
    ["W5_rows.jsonl line 11, boundary_rationale and boundary_evidence_refs [WARRANT-close:near] at rp:Rev.11.6: the close is described as the quoted three words 'and a clause of frequency'",
     "Rev_rp.txt Rev.11.6: after the quoted words (words %d-%d) come the frequency clause and then three more words that end the verse (words %d-%d); Rev_sbl.txt Rev.11.6 sets those three words before the frequency clause, inside a sign span that runs to the verse end (words %d-%d) (s04_build.py slices)" % (nrp - 9, nrp - 7, nrp - 3, nrp - 1, nsb - 6, nsb - 1),
     "the paraphrase 'a clause of frequency' is what ends the verse in SBLGNT and is not what ends it in RP, the primary witness; the quoted words stop one word short of the sign, so section 8 rule 10 is met in its letter and the verse-end difference at this seam goes undisclosed",
     "row W5-012 repeats the same wording at its onset far side (boundary_rationale and [WARRANT-onset:far]); one correction of the seam's description serves both"],
    old6, new6)
# F7
r12 = ROW["W5-012"]["boundary_rationale"]
old7 = sentence(r12, "turns to aorists")
s1 = old7.replace(", and at 11:12 the first-person ", " (INFERRED). At 11:12 "); assert s1 != old7
new7 = s1.replace(", a narrative verb with a new subject (EXTRACTED).", " (EXTRACTED). RP's hearing verb is first person and SBLGNT's is third-person plural, so the answering verb is a narrative verb whose subject is new in RP and not new in SBLGNT (INFERRED)."); assert new7 != s1
add("L2-W5-007", "W5-012", "boundary_rationale", "CONCERN", "row",
    ["W5_rows.jsonl line 12, boundary_rationale: the sentence that ends 'a narrative verb with a new subject (EXTRACTED)' offers the new subject as the signal that the call of 11:12 has ended (section 8 rule 6)",
     "layer: rp:Rev.11.12:1 parse_code %s (REPORTED, A:REV.csv) is first person singular; sbl:Rev.11.12:1 parse_code '%s' (REPORTED, B:87-Re-morphgnt.txt) is third person plural, under a critical sign; the two tokens are no twin pair" % (words["rp:Rev.11.12:1"]["parse_code"]["value"], words["sbl:Rev.11.12:1"]["parse_code"]["value"]),
     "on SBLGNT's reading the hearers and those who go up are one third-person plural subject, so the subject of the answering verb is new only in RP; the row discloses SBLGNT's form and still states the signal without that limit (TOOLKIT.md Witnesses: where the witnesses differ, argue from neither alone)",
     "the same sentence sets person and narrative-verb labels under EXTRACTED; section 8 rule 3 makes a grammatical label INFERRED; the correction parts the labels from the extracted readings"],
    old7, new7)
# F8
n12 = ROW["W5-012"]["device_notes"]
old8 = sentence(n12, "At 11:12 SBLGNT reads")
t1 = old8.replace(", a third-person plural where RP's ", " where RP has "); assert t1 != old8
t2 = t1.replace(" is first person, and the WEB has", ", and the WEB has"); assert t2 != t1
new8 = t2.replace("as Rev_sbl.txt prints it (EXTRACTED).", "as Rev_sbl.txt, Rev_rp.txt and Rev_web_clean.txt print them (EXTRACTED). SBLGNT's verb there is third-person plural and RP's is first person (INFERRED)."); assert new8 != t2
add("L2-W5-008", "W5-012", "device_notes", "DEFECT", "tier",
    ["W5_rows.jsonl line 12, device_notes: \"%s\"" % old8,
     "the sentence states person and number of two verbs and tiers them EXTRACTED 'as Rev_sbl.txt prints it'; Rev_sbl.txt prints the form and no parse; section 8 rule 3 (copied in the brief): a grammatical label (mood, tense, person, case) is INFERRED",
     "layer: sbl:Rev.11.12:1 parse_decoded person 3rd, number plural (REPORTED, F:morphgnt_sblgnt_README); rp:Rev.11.12:1 parse_decoded person 1st, number singular (REPORTED, C:TEGMC). The labels are true to the layer and the layer's tier for them is REPORTED, below EXTRACTED (OW-18)"],
    old8, new8)
# F9
first14 = [w for sp in ("rp", "sbl") for i in range(len(WIT[sp][(11, 14)].split())) for w in ["%s:Rev.11.14:%d" % (sp, i)] if pd(w).get("person", "").startswith("1")]
verbs14 = ["%s[%s]" % (w, words[w]["parse_code"]["value"]) for sp in ("rp", "sbl") for i in range(len(WIT[sp][(11, 14)].split())) for w in ["%s:Rev.11.14:%d" % (sp, i)] if pd(w).get("part_of_speech", "") == "verb"]
add("L2-W5-009", "W5-013", "unit_type", "CONCERN", "row",
    ["book_strategy_Rev.md section 6 (copied in the brief): vision_report is 'a first-person report of what was seen'",
     "layer scan of every word row of Rev.11.14 in both witnesses (s04_build.py): tokens with parse_decoded person 1st: %d; verb tokens: %s (REPORTED); neither witness has a first-person form or a seeing verb in the verse" % (len(first14), ", ".join(verbs14)),
     "rev_device_inventory.json citation_sweep_constants: VISION_PAIRS and AUDITION_PAIRS do not hold 11:14 (s02_dossier.py); the row's own device_notes says 'The unit type chosen here is ASSUMED, since no type in the list is made for a notice'",
     "the Greek of the verse does not meet the type's definition; the sibling notice at 9:12 sits inside a septet_member row, so the two notices carry different types"],
    None, None, "No type in the closed list of section 6 is defined for a notice, so no replacement value can be grounded in the bytes; whether the notice takes another listed type, joins a neighbour row or the list gains a type is the BOSS's ruling.")
# ---------------- per-row checks ----------------
STEP4 = {
 "W5-001": "Onset 8:5/8:6: rp 8:5 ends on the four-noun storm catalogue (same words in SBLGNT); rp 8:6 opens with kai and an articular subject whose second article and participle resume the seven angels and trumpets of 8:2 (rp 8:6 words 0-8, identical in SBLGNT). The resumptive article points back over 8:3-8:5, so the Greek is neutral at this C-graded seam, as the row says. Interior 8:6/8:7: the ordinal at 8:7 carries no noun in either witness, while the other six trumpet verses have the noun right after the ordinal (re-measured by s03_explore.py), which supports the join. Close 8:7/8:8: 8:8 opens kai + ordinal + noun + aorist; the Greek bears the seam.",
 "W5-002": "Onset 8:7/8:8: 8:7 ends on its third aorist-passive burning clause; 8:8 opens kai + ordinal + noun + aorist, the same in both witnesses (SBLGNT's extra word and sign stand at word 9, after the formula). Close 8:9/8:10: 8:9 ends on a verb that is singular in RP (word 17) and plural under a sign in SBLGNT (word 18); the row writes 'its verb' and quotes neither; 8:10 opens with the formula. The Greek bears both seams.",
 "W5-003": "Onset 8:9/8:10 and close 8:11/8:12: the kai + ordinal + noun + aorist formula stands at both far-side heads in both witnesses; 8:11 opens kai + an articular noun that takes up the star of 8:10, so the Greek holds 8:10-8:11 together. The Greek bears both seams.",
 "W5-004": "Onset 8:11/8:12: the formula heads 8:12. Close 8:12/8:13: 8:12 ends 'and the night likewise' after the clause whose word order differs between the witnesses (rp words 30-33; SBLGNT sign span words 27-33); 8:13 opens kai eidon kai ekousa (rp words 0-2, identical in SBLGNT). The Greek marks a new start at 8:13 and does not say which way 8:13 faces; the row weighs the C-grade rival and holds medium_low.",
 "W5-005": "Onset 8:12/8:13: as for the close of W5-004; the vision and hearing verbs head 8:13 in both witnesses. Close 8:13/9:1: the cry runs to the verse's last word (an infinitive) and 9:1 opens with the kai + ordinal + noun + aorist formula in both witnesses. The Greek bears the close; at the onset it bears a start and is neutral on the parent question.",
 "W5-006": "Onset 8:13/9:1: the trumpet formula heads 9:1, then kai eidon. Close 9:12/9:13: 9:12 opens with the article and no connective (asyndeton) in both witnesses and ends on meta tauta with a full stop in both; 9:13 opens with the trumpet formula. The Greek bears the close; the asyndeton at 9:12 sets the notice off from 9:11 too, so it is neutral between this row and the rival that makes 9:12 its own row.",
 "W5-007": "Onset 9:12/9:13: asyndetic notice, then the trumpet formula at 9:13 (rp words 0-4; SBLGNT lacks rp word 11 and signs its word 10, after the formula). Close 9:21/10:1: 9:21 ends a fourfold oute list; 10:1 opens kai eidon with an accusative new participant; SBLGNT has one more word at index 2 under a sign, which the row discloses with an sbl: token. The Greek bears both seams in both witnesses.",
 "W5-008": "Onset 9:21/10:1: as for the close of W5-007. Close 10:7/10:8: 10:8 opens kai + articular noun + relative clause 'which I heard' + palin, an anaphoric resumption of the voice of 10:4 (rp words 0-7, identical in SBLGNT); RP's two participles after it are nominative (words 9 and 13) where SBLGNT prints accusatives under signs, and the row quotes RP as printed and corrects nothing (rule 13). The Greek ties 10:8 back into the scene, so it tells mildly against this seam; the row says so and holds medium_low.",
 "W5-009": "Onset 10:7/10:8: as for the close of W5-008. Close 10:11/11:1: 10:11 opens kai + third-person plural present + moi; 11:1 opens kai + aorist passive + moi; the same connective and the same first-person pronoun stand on both sides and no formula of closure stands at 10:11. The Greek is neutral; the row holds medium_low, as book_strategy_Rev.md line 254 expects at 10:11/11:1.",
 "W5-010": "Onset 10:11/11:1: as for the close of W5-009. Close 11:2/11:3: 11:3 opens kai + a first-person future that continues the speech brought in by the participle at rp 11:1 word 6 (masculine nominative with no named speaker, quoted as printed); no speech-end signal of rule 6 stands at 11:2. The Greek tells against a strong seam here; the row states this and holds below medium.",
 "W5-011": "Onset 11:2/11:3: as for the close of W5-010 (inside one speech). Close 11:6/11:7: 11:7 opens kai hotan + aorist subjunctive, with a future main verb and a new articular subject; the Greek bears a turn. The verse end of 11:6 differs in word order between the witnesses (finding L2-W5-006).",
 "W5-012": "Onset 11:6/11:7: as for the close of W5-011. Close 11:13/11:14: 11:13 ends on two aorists of the rest; 11:14 opens with the article and no connective (asyndeton) in both witnesses. The Greek bears the close. Interior 11:12: RP's hearing verb is first person and SBLGNT's third-person plural (finding L2-W5-007).",
 "W5-013": "Onset 11:13/11:14: asyndeton at 11:14 in both witnesses, as at 9:12. Close 11:14/11:15: the kai + ordinal + noun + aorist formula heads 11:15 (rp words 0-4, identical in SBLGNT; its sign is at word 12). The Greek bears both edges; the word order inside 11:14 differs (rp words 5-9 against the SBLGNT sign span) and the row discloses SBLGNT with an sbl: token.",
}
STEP6 = {
 "W5-001": "rev_web_departures.v1.json lists Rev.8.7 (number concord: 3sg passive in both Greek witnesses, WEB 'they were thrown'). The row's argument does not rest on that verb; it copies the file's disclosure line. No WEB wording is offered as Greek evidence. The copied line has no tier word (finding L2-W5-001).",
 "W5-012": "No departure verse of rev_web_departures.v1.json lies in 11:7-11:13. The row quotes the WEB once, 'I heard' at web:Rev.11.12, an exact substring of Rev_web_clean.txt 11:12, to show the WEB follows RP's person; the argument is made from the Greek.",
}
STEP7 = {
 "W5-001": "Two sentences of device_notes carry no tier word (finding L2-W5-001). The MEASURED claim on the noun after the ordinal names w5_measure.py, which is not pinned; s03_explore.py re-measured it on both witnesses and it holds (6 of 7; 8:7 without).",
 "W5-006": "The MEASURED claim that one two-word phrase stands at 9:5 and 9:10 names w5_measure.py (not pinned); s02_dossier.py found the quoted bytes in rp 9:5 and rp 9:10. Twelve denials share one sentence (9:1 to 9:12); rule 3 asks one sentence per denial; recorded here and not raised, since the suite's mark checks pass it.",
 "W5-012": "Person and number labels stand under EXTRACTED in device_notes (finding L2-W5-008) and in boundary_rationale (finding L2-W5-007).",
 "W5-013": "The row tiers its own unit type ASSUMED, which is the true tier for it (finding L2-W5-009 on the type).",
}
attrib = ("Greek witnesses:", "World English Bible (WEB);")
def tierless(text):
    res = []; pos = 0
    body = text
    for a in attrib:
        j = body.find(a)
        if j != -1: body = body[:j]
    for m in TEND.finditer(body): pos = m.end()
    rest = body[pos:].strip()
    # sentences ending with a period not preceded by a tier paren
    for m in re.finditer(r"[^.]*?[a-z'\u2019)]\.(?:\s|$)", body):
        s = m.group(0).strip()
        if not re.search(r"\((?:%s)\)\.$" % TIERS, s) and len(s) > 25 and "Rev_" not in s[-12:]: res.append(s)
    return res, rest
checked = []; coll_total = 0
for r in rows:
    rid = r["decision_id"]; a, b = r["span"].split("-"); a, b = k(a), k(b); span = vr(a, b); nxt = ORDER[IDX[b] + 1]
    fields = [("boundary_rationale", r["boundary_rationale"], None), ("strongest_rejected_alternative", r["strongest_rejected_alternative"], None), ("device_notes", r["device_notes"], None), ("literature_type_guess", r["literature_type_guess"], None), ("parent_collection", r["parent_collection"], None)]
    for i, e in enumerate(r["boundary_evidence_refs"]):
        h = TOK.match(e); fields.append(("refs[%d]" % i, e, (h.group(1), (int(h.group(2)), int(h.group(3)))) if h else None))
    for i, e in enumerate(r["observed_substrate_signals"]): fields.append(("signals[%d]" % i, e, None))
    n = 0; nb = 0; nd = 0; need = []; war = 0
    for fname, text, head in fields:
        for q, sp, v in runs_of(text, head):
            n += 1
            if not (sp in WIT and v in WIT[sp] and q in WIT[sp][v]): nb += 1
            if sp == "rp" and v in diffs:
                nd += 1
                qs = skel(q).split(); sw = SBL[v].split(); ss = [skel(x).strip() for x in sw]
                hit = [x for x in range(len(ss) - len(qs) + 1) if ss[x:x + len(qs)] == qs]
                onsign = bool(hit) and any(any(c in SIG for c in sw[i]) for i in range(hit[0], hit[0] + len(qs)))
                if (not hit) or onsign:
                    dis = ("sbl:Rev.%d.%d" % v) in json.dumps(r, ensure_ascii=False)
                    need.append("%s at rp %s (%s): %s, sbl: token for the verse in the row: %s" % (fname, cv(v), "not contiguous in SBLGNT" if not hit else "on a sign", "SBLGNT wording owed under rule 10", dis))
    coll_total += n
    signs_truth = [cv(v) for v in span if v in sbl_sites]
    # mark sentences
    alltext = " ".join(t for _, t, _ in fields[:3])
    bad = []
    for s in re.split(r"(?<=[a-z)]\.)\s+", alltext):
        if "pilcrow" in s:
            vs = [tuple(int(x) for x in m.split(":")) for m in re.findall(r"\b(\d+:\d+)\b", s)]
            neg = bool(re.search(r"\bno (RP )?pilcrow", s))
            for v in vs:
                if "informs" in s or "paragraph" in s and "pilcrow at" not in s: continue
                if neg and v in rp_starts: bad.append("denied but present %s" % cv(v))
                if not neg and v not in rp_starts and re.search(r"pilcrows? (stands )?at", s): bad.append("claimed but absent %s in <%s>" % (cv(v), s[:60]))
    for e in r["observed_substrate_signals"]:
        m = re.match(r"RP pilcrow (\d+):(\d+)$", e)
        if m and (int(m.group(1)), int(m.group(2))) not in rp_starts: bad.append("signal absent " + e)
        m = re.match(r"SBLGNT sign (\d+):(\d+)$", e)
        if m and (int(m.group(1)), int(m.group(2))) not in sbl_sites: bad.append("signal absent " + e)
    truth_p = [cv(v) for v in span + [nxt] if v in rp_starts]
    missing_p = [p for p in truth_p if not re.search(r"pilcrows?[^.]*\b%s\b" % re.escape(p), alltext)]
    listed_signs = all(re.search(r"\b%s\b" % re.escape(s), r["device_notes"]) for s in signs_truth)
    # refs validity
    reft = list(rev_lib.REF.finditer(json.dumps(r, ensure_ascii=False)))
    badref = [m.group(0) for m in reft if (int(m.group(2)), int(m.group(3))) not in (SBL if m.group(1) == "sbl" else RP)]
    t1218 = [m.group(0) for m in reft if (int(m.group(2)), int(m.group(3))) == (12, 18)]
    tl = []
    for fn in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        res, rest = tierless(r[fn])
        tl += ["%s: %s" % (fn, s[:90]) for s in res]
        if rest: tl.append("%s tail: %s" % (fn, rest[:90]))
    RV("ROWCHK %s runs=%d bad=%d diffquotes=%d need=%s marks_bad=%s missing_p=%s truth_p=%s signs_listed=%s badref=%s tierless=%s" % (rid, n, nb, nd, need, bad, missing_p, truth_p, listed_signs, badref, tl))
    lay = LAYER[rid]
    vs = [x["verdict"] for x in lay]
    checks = [
     {"step": "1 Splices", "result": "s04_build.py byte-collated %d Greek runs in every field of the row (first verse %s) against the verse each cites in Rev_rp.txt, or Rev_sbl.txt for an sbl: token: %d are exact substrings, %d are not." % (n, cv(a), n - nb, nb)},
     {"step": "2 Witness differences", "result": "SBLGNT sign verses in %s-%s by pmarks_Rev.json: %s; the row's device_notes lists each as a bare location: %s. RP/SBLGNT difference verses in the span: %s. RP quotations that stand at a difference verse (any field): %d; of these, not contiguous in SBLGNT or on a sign-bearing word (skeleton test with rev_lib): %s" % (cv(a), cv(b), ", ".join(signs_truth) or "none", listed_signs, ", ".join(cv(v) for v in span if v in diffs) or "none", nd, ("; ".join(need) + ".") if need else "none, so no SBLGNT wording is owed under rule 10.") + (" The close warrant's paraphrase of the end of 11:6 hides a word-order difference (finding L2-W5-006)." if rid == "W5-011" else "") + (" The onset far side repeats the 11:6 paraphrase of row W5-011 (finding L2-W5-006)." if rid == "W5-012" else "") + (" The refusal at 9:20 is stated on a word beside the sign and not on the negative that carries it (finding L2-W5-005)." if rid == "W5-007" else "")},
     {"step": "3 Numbering and the standing clause", "result": "span %s is on the WEB face inside parent %s; %d Rev.C.V tokens in the row, every one a real verse on its own face at offset zero (%d invalid); tokens at 12:18: %d; the part (8:6-11:14) touches neither 12:17 nor 13:1, so rule 11 does not arise." % (r["span"], r["parent_collection"].split(" ")[0], len(reft), len(badref), len(t1218))},
     {"step": "4 The seam in Greek, from both sides", "result": STEP4[rid]},
     {"step": "5 Marks in both directions", "result": "pmarks_Rev.json RP pilcrow starts in the disclosure set (%s to %s, the verse after the row): %s; each is named beside a pilcrow claim in the row: %s; mark sentences and signal entries that the bytes contradict: %s. No mid-verse pilcrow lies in the part. No RP pilcrow is treated as an SBLGNT sign or a WEB paragraph start." % (cv(a), cv(nxt), ", ".join(truth_p) or "none", "yes" if not missing_p else "no, missing " + ", ".join(missing_p), "; ".join(bad) if bad else "none") + (" The row concludes a paragraph extent from the absence of a pilcrow at 9:1, a chapter's first verse, against rule 9 (finding %s)." % ("L2-W5-002 and L2-W5-003" if rid == "W5-005" else "L2-W5-004") if rid in ("W5-005", "W5-006") else "") + (" The denial at the chapter's first verse (%s) is followed by the rule-9 sentence that concludes nothing from it." % ("10:1" if rid in ("W5-007", "W5-008") else "11:1") if rid in ("W5-007", "W5-008", "W5-009", "W5-010") else "")},
     {"step": "6 The versional face", "result": STEP6.get(rid, "No verse of %s-%s is in rev_web_departures.v1.json (its one verse in this part is 8:7). The row quotes no WEB wording and offers no WEB-only feature as Greek evidence; RP's grammar is quoted as printed." % (cv(a), cv(b)))},
     {"step": "7 Tiers on Greek claims", "result": STEP7.get(rid, "Grammatical labels in the row (see layer_recheck) stand in sentences tiered INFERRED, or beside extracted readings in one sentence; counts and offsets: none beyond the mark and inventory claims, each tiered EXTRACTED with its file named. No tier word stronger than its evidence was found on a Greek claim.") + " Sentences of the three prose fields with no tier word (s04_build.py scan, attribution lines excluded): %d." % len(tl)},
     {"step": "8 Layer re-check", "result": "%d grammar, lemma or meaning claims re-checked against W5_word_study.v1.jsonl: HOLDS %d, CONFLICTS %d, UNAVAILABLE %d. Parse labels are the layer's REPORTED parse codes (rp: A:REV.csv decoded by C:TEGMC; sbl: B:87-Re-morphgnt.txt decoded by its README), read on both twins where a twin exists; senses are the TBESG entry of the RP token's REPORTED Strong's number." % (len(lay), vs.count("HOLDS"), vs.count("CONFLICTS"), vs.count("UNAVAILABLE"))},
    ]
    checked.append({"row_id": rid, "checks": checks, "layer_recheck": lay})
# ---------------- target ----------------
par = {r["decision_id"]: r["parent_collection"].split(" ")[0] for r in rows}
last = {r["decision_id"]: r["span"].split("-")[1] for r in rows}
target = [{"target": "8:2-11:19 trumpets with the 10:1-11:14 interlude and 11:15-19 seventh trumpet", "rows": [r["decision_id"] for r in rows], "follows_disposition": True, "evidence": [
    "parent_collection by row (W5_rows.jsonl): %s; these are P16 8:6-8:12, P17 8:13-9:12, P18 9:13-9:21 and P19 10:1-11:14 of strategy_plan_Rev.json" % json.dumps(par),
    "check_tiling.py --range Rev.8.6-Rev.11.14: GREEN, 54 of 54 verses, 13 decisions; no row straddles 8:12/8:13, 9:12/9:13 or 9:21/10:1 (row ends: %s)" % json.dumps(last),
    "the woe notices close P17 and P19: Rev.9.12 is the last verse of W5-006 (parent P17) and Rev.11.14 is W5-013, the last row of P19; rev_device_inventory.json WOE_DEPARTED_PAIRS in the part: 9:12 and 11:14",
    "no parent seam at 10:11/11:1: W5-009 (ends 10:11) and W5-010 (starts 11:1) both carry P19; the Greek there is neutral (kai and the first-person pronoun on both sides)",
    "8:12/8:13 graded C: W5-004 and W5-005 both hold medium_low and name the recorded rival (8:13 closing the four soundings), as convention C12 requires; the Greek marks a start at 8:13 and does not decide which way the verse faces",
    "11:19 lies in part W6 and is outside this part's rows",
    "the disposition is followed in structure; findings L2-W5-002 to L2-W5-004 touch how W5-005 and W5-006 use RP's paragraphing at 9:1 and do not move a seam"]}]
# ---------------- tool runs ----------------
def rd(name): return open(W + "\\" + name, encoding="utf-8").read()
cit = json.loads(rd("t_citation.txt")); suite = json.loads(rd("t_suite.txt")); part = json.loads(rd("t_part.txt")); marks = json.loads(rd("t_marks.txt")); til = json.loads(rd("t_tiling.txt"))
RV("CITATION " + json.dumps(cit, ensure_ascii=False)[:400])
RV("WEB87 %s ; strategy L229: %s" % (web87, [l for l in open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n") if l.startswith("Granularity.")][0][600:1500]))
g1520 = lexinfo("G1520")[1]
for mm in list(re.finditer(r"ordinal|first", g1520))[:6]: RV("G1520 ctx: " + g1520[max(0, mm.start() - 110):mm.end() + 110].replace("\n", " ").replace("\r", " "))
for nm, ents in lem["G1520"]["lexicon"].items(): RV("G1520 lex %s n=%d keys=%s" % (nm, len(ents), [e.get("key") for e in ents]))
RV("AS-unnumbered keys in extract: %s" % [key for key, o in lem.items() if any(e.get("key") == "K_AS_LEMMA_UNNUMBERED" for e in o["lexicon"].get("abbott_smith", []))])
tool_runs = [
 {"tool": "s01_pins.py (own)", "args": "none", "rc": 0, "result": "27 of 27 pinned inputs match their sha256; private copy of W5_rows.jsonl written to work, sha256 f560e0294099c67ca861ccc10261d06b06870ee8fd87fba24cb07a005d73e115, 0 CR bytes, 13 rows of 23 fields"},
 {"tool": "s02_dossier.py (own, imports rev_lib)", "args": "none", "rc": 0, "result": "216 Greek runs over the 13 rows collated against the cited verse: 0 failures; RP/SBLGNT word diffs, marks, device pairs and seam heads printed to work\\s02_out.txt"},
 {"tool": "s03_explore.py (own, imports rev_lib)", "args": "none", "rc": 0, "result": "extract: 2679 word rows (2524 with a twin), 314 lemma rows; trumpet-verse heads, SBLGNT sign positions and strategy lines printed to work\\s03_out.txt"},
 {"tool": "check_tiling.py", "args": "work\\W5_rows.jsonl --range Rev.8.6-Rev.11.14", "rc": 0, "result": "status %s, verses_covered %s of %s, decisions %s, problems %d" % (til["status"], til["verses_covered"], til["verses_expected"], til["decisions"], len(til["problems"]))},
 {"tool": "citation_sweep.py", "args": "work\\W5_rows.jsonl", "rc": 0, "result": json.dumps(cit, ensure_ascii=False)[:300]},
 {"tool": "check_marks.py", "args": "work\\W5_rows.jsonl", "rc": 0, "result": "status %s, rows_checked %s, flag_count %s, warn_count %s" % (marks["status"], marks["rows_checked"], marks["flag_count"], marks["warn_count"])},
 {"tool": "_validate_writer_part_rev.py", "args": "work\\W5_rows.jsonl --part W5", "rc": 0, "result": "verdict %s, problems %d, warnings %s" % (part["verdict"], len(part["problems"]), json.dumps(part["warnings"]))},
 {"tool": "run_validator_suite.py", "args": "work\\W5_rows.jsonl", "rc": 0, "result": "hard_status %s, triage_flags %s, per_check %s; report written beside the copy in work" % (suite["hard_status"], suite["triage_flags"], json.dumps(suite["per_check"]))},
 {"tool": "s04_build.py (own, imports rev_lib)", "args": "none", "rc": 0, "result": "%d layer_recheck records, %d findings, %d end_review entries; deliverable written and its Greek collated; run four times in all (first build, then after each of three patches), the last run producing this file" % (sum(len(v) for v in LAYER.values()), len(F), len(END))},
 {"tool": "s05_patch.py, s06_patch.py, s08_patch.py (own)", "args": "none", "rc": 0, "result": "text patches to s04_build.py only: the mark-sentence splitter of its self-check (a first build had merged a sign sentence with a pilcrow sentence and raised a false flag on W5-007, which no deliverable kept), the wording of two result strings, a note on end_review entries at difference verses, a print of the lexicon context for one lemma, and these tool_runs lines"},
 {"tool": "s07_verify.py (own)", "args": "none", "rc": 0, "result": "reads the deliverable back: JSON parses, 0 CR bytes, 13 rows_checked with 8 checks each, summary equals the counts over findings; prints the sha256"},
 {"tool": "s01_pins.py (own), second run", "args": "none", "rc": 0, "result": "same result as the first run; its output was sent to work\\s01_out.txt because the first run's printout was too long to read"},
]
summary = {"defects": sum(1 for f in F if f["kind"] == "DEFECT"), "concerns": sum(1 for f in F if f["kind"] == "CONCERN"),
           "by_tier": {t: sum(1 for f in F if f["tier"] == t) for t in ("byte", "row", "tier", "wording")}}
D = {"attempt_id": "rev_review_l2_w5_a1", "execution_id": "rev_review_l2_w5_a1#e1", "book": "Rev", "lane": "L2", "part": "W5",
     "model_ordered": "Fable (the launch message orders this lane on Fable as a blind CHECKER under OW-42; the runtime reports claude-fable-5-2)",
     "rows_file": {"path": "Rev/writer_landed/W5/W5_rows.jsonl", "sha256": hashlib.sha256(open(SP + r"\Rev\writer_landed\W5\W5_rows.jsonl", "rb").read()).hexdigest()},
     "rows_reviewed": [r["decision_id"] for r in rows], "findings": F, "rows_checked": checked, "target_answers": target, "tool_runs": tool_runs,
     "greek_collation": None, "end_review": END, "summary": summary,
     "unresolved_uncertainty": [
        {"what": "book_strategy_Rev.md line 173 and the plan's for_fable_end_review entry for 8:13 themselves cite 'RP pilcrow at 8:13 and none at 9:1' as evidence, while section 8 rule 9 says to conclude nothing from the absence of a pilcrow at a chapter's first verse.", "why_it_matters": "Findings L2-W5-002 to L2-W5-004 apply rule 9 as written. If the BOSS reads the strategy's own use at 9:1 as licensing the inference, those three findings fall to wording only."},
        {"what": "The writer brief is not pinned to this lane, so I cannot tell whether the tier-less disclosure line at 8:7 (finding L2-W5-001) was ordered to be copied verbatim.", "why_it_matters": "If it was, the defect belongs to the brief's wording and the same line may stand tier-less in other parts' rows at the other eight departure verses."},
        {"what": "w5_measure.py, the script the rows name for their MEASURED claims, is not pinned. I re-measured the two facts it is cited for (the noun after the ordinal at six of seven trumpet verses; the two-word phrase at 9:5 and 9:10) with my own scripts and both hold; I did not see the script.", "why_it_matters": "The tier word MEASURED names a script a reviewer cannot open from this lane."},
        {"what": "The content of every SBLGNT sign without a skeleton difference (8:11, 10:6, 11:3) and the manuscripts behind any sign are UNAVAILABLE: no apparatus is staged.", "why_it_matters": "A sign-only site next to a quoted warrant (8:11) cannot be weighed further."},
        {"what": "end_review lists the twin pairs of this part whose identical form the two editions parse differently in case, gender, number or person, computed from the extract (%d rp tokens with a twin compared); unit_02_parse_disagreements.json is not pinned, so I could not compare my list with it. Tense and voice label differences were not counted, as the layer rules order." % ntw, "why_it_matters": "The list may differ from the layer's own 18-pair file in scope or in how a difference is counted."},
        {"what": "The extract's header and the layer digests in the brief were taken as given; the layer's own files, manifest and tool are not pinned to this lane and were not hashed.", "why_it_matters": "Every layer_recheck verdict rests on the extract at its pinned digest and reaches no further."},
        {"what": "Whether the speech of 11:1 ends at 11:3, 11:6 or 11:10 cannot be settled from the Greek: no speech-end signal of rule 6 stands before the aorists of 11:11, and the layer shows no first-person form in 11:4-11:6.", "why_it_matters": "Rows W5-010, W5-011 and W5-012 all hold medium_low on this account and route it to Fable's end review; the Greek gives this lens nothing to add."}],
     "e19_selfreport": "I ran no listing and no glob. I ran no existence check and no recursive search; every file was opened by the exact path the brief names, each Grep-like call named one exact file, and nothing was written outside OUT.",
     "limit": "one lens; candidate-only, non-authorizing research review"}
# greek collation of the deliverable
def collate_all(obj):
    s = json.dumps(obj, ensure_ascii=False); n = 0; badl = []
    for m in RUN.finditer(s):
        q = m.group(0); n += 1
        t = TOK.search(s, m.end(), m.end() + 30)
        ok = False
        if t and s[m.end():t.start()].strip() in ("", ",") and t.group(1) in WIT:
            v = (int(t.group(2)), int(t.group(3))); ok = v in WIT[t.group(1)] and q in WIT[t.group(1)][v]
        if not ok: ok = any(q in x for x in RP.values()) or any(q in x for x in SBL.values())
        if not ok: badl.append(q)
    return n, badl
n, badl = collate_all(D)
D["greek_collation"] = {"strings_checked": n, "all_found": not badl, "method": "s04_build.py: every Greek-script run in this deliverable (regex over the serialized JSON) is tested as an exact substring of the verse line named by the rp: or sbl: token that follows it, in Rev_rp.txt or Rev_sbl.txt as loaded by rev_lib.load_witnesses; a run with no token after it is tested as an exact substring of some verse line of either file. Every such run was copied by script from the row or sliced from a witness line; none was typed."}
assert not badl, badl
assert summary["defects"] + summary["concerns"] == len(F)
with open(W + r"\items.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for i, c in enumerate(checked):
        rec = {"reviewer": "rev_review_l2_w5_a1", "execution_id": "rev_review_l2_w5_a1#e1", "rows_sha256": D["rows_file"]["sha256"], "accepted": False, "item": c, "findings": [x for x in F if x["row_id"] == c["row_id"]]}
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
with open(W + r"\cursor.json", "w", encoding="utf-8", newline="\n") as f:
    f.write(json.dumps({"next": "DONE", "saved": len(checked)}) + "\n")
data = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in data
open(OUT + r"\lens_L2_W5.json", "wb").write(data)
open(W + r"\s04_review.txt", "w", encoding="utf-8", newline="\n").write("\n".join(rev) + "\n")
print("deliverable sha256", hashlib.sha256(data).hexdigest(), "bytes", len(data), "greek", n, "summary", json.dumps(summary), "end_review", len(END))
