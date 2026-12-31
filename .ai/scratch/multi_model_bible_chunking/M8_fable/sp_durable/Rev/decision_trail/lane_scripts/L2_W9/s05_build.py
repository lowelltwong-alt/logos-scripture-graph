# s05_build.py -- lane L2 W9: layer re-check records, findings, corrected private copy, deliverable.
# usage: s05_build.py corr | final      Exact paths only; no listing, no glob, no existence check.
import json, re, sys, hashlib, importlib.util
MODE = sys.argv[1]
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W9"
WORK = OUT + "\\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
skel = getattr(rev_lib, "skeleton", None) or sys.modules["greek_lib"].skeleton
W = rev_lib.load_witnesses(); pm = rev_lib.load_pmarks()
ORDER = sorted(W["rp"].keys()); POS = {cv: i for i, cv in enumerate(ORDER)}
def S(a, b, c, d): return ORDER[POS[(a, b)]:POS[(c, d)] + 1]
PART = S(19, 11, 21, 8)
def col(cv): return "%d:%d" % cv
def refs(cv): return "Rev.%d.%d" % cv
with open(WORK + "\\W9_rows.jsonl", "rb") as f:
    RAW = f.read()
ROWS_SHA = hashlib.sha256(RAW).hexdigest()
rows = [json.loads(l) for l in RAW.decode("utf-8").split("\n") if l.strip()]
ROW = {r["decision_id"]: r for r in rows}
words = {}; byid = {}; lem = {}
with open(SP + r"\Rev\review\extracts\W9_word_study.v1.jsonl", encoding="utf-8") as f:
    for n, line in enumerate(f, 1):
        if n == 1: continue
        o = json.loads(line)
        if "witness" in o:
            words.setdefault((o["witness"], o["ref"]), []).append(o); byid[o["id"]] = o
        else:
            lem[o["key"]] = o
for k in words: words[k].sort(key=lambda o: o["index"])
def R(c, v, i): return "rp:Rev.%d.%d:%d" % (c, v, i)
def code(i): return byid[i]["parse_code"]["value"]
def twin(i): return (byid[i].get("twin") or {}).get("value")
SLICES = []
def G(wit, c, v, i, j):
    t = W[wit][(c, v)].split(" ")
    s = " ".join(t[i:j + 1]).rstrip(",.;\u00B7\u0387")
    assert s and s in W[wit][(c, v)], (wit, c, v, i, j)
    for n in (i, j):
        assert byid["%s:Rev.%d.%d:%d" % (wit, c, v, n)]["token"] == t[n] if (wit, refs((c, v))) in words else True
    SLICES.append("%s %d:%d [%d-%d] %s" % (wit, c, v, i, j, s))
    return s
def P(text):
    """[[word-row id]] -> 'id (parse code)', read from the extract."""
    return re.sub(r"\[\[((?:rp|sbl):Rev\.\d+\.\d+:\d+)\]\]", lambda m: "%s (%s)" % (m.group(1), code(m.group(1))), text)
BR, SRA, DN, RF, LT = "boundary_rationale", "strongest_rejected_alternative", "device_notes", "boundary_evidence_refs", "literature_type_guess"
def seg(rid, field, start, end, idx=None):
    t = ROW[rid][field] if idx is None else ROW[rid][field][idx]
    i = t.find(start)
    if i < 0:
        start = start.replace("'", "\u2019"); end = end.replace("'", "\u2019"); i = t.find(start)
    assert i >= 0, ("anchor start", rid, field, start)
    j = t.find(end, i)
    assert j >= 0, ("anchor end", rid, field, end)
    return t[i:j + len(end)]
def LW(i, field="parse_code"):
    r = byid[i]; return {"row": i, "field": field, "tier": r[field]["tier"], "src": r[field]["src"]}
def LL(key, field):
    L = lem[key]
    if field == "book_occurrences":
        return {"row": key, "field": field, "tier": L[field]["tier"], "src": L[field]["how"]}
    e = L["lexicon"]["tbesg"][0]
    return {"row": key, "field": "lexicon.tbesg.columns.gloss", "tier": e["tier"], "src": e["src"]}
def gloss(key): return lem[key]["lexicon"]["tbesg"][0]["columns"]["gloss"]
def ids_with(key, scope): return [o["id"] for cv in scope for o in words[("rp", refs(cv))] if key in o["lexeme_keys"]]
def dist(key, scope): return [col(cv) for cv in scope if any(key in o["lexeme_keys"] for o in words[("rp", refs(cv))])]
for key in ("G3686", "G4863", "G3041"):   # my distribution equals the lemma row's own book_occurrences inside the part
    own = [r for r in lem[key]["book_occurrences"]["rp"]["refs"] if tuple(int(x) for x in r.split(".")[1:]) in PART]
    assert sorted(set(own)) == sorted(refs(tuple(int(x) for x in c.split(":"))) for c in dist(key, PART)), key

FID = {"verbs": "L2-W9-001", "close4": "L2-W9-002", "change5": "L2-W9-003", "plural5": "L2-W9-004", "dep6": "L2-W9-005",
       "title7": "L2-W9-006", "person8": "L2-W9-007", "dep8": "L2-W9-008"}
C = []
def claim(rid, field, start, end, idx=None, parse=(), dists=(), union=(), glosses=(), twins=(), extra=(), force=None, fid=None):
    text = seg(rid, field, start, end, idx)
    toks = []; lrs = []; ok = True; notes = []
    for i, rx in parse:
        toks.append(i); lrs.append(LW(i))
        if not re.search(rx, code(i)): ok = False; notes.append("parse %s=%s !~ %s" % (i, code(i), rx))
    for key, scope, exp in dists:
        d = dist(key, scope); toks += ids_with(key, scope); lrs.append(LL(key, "book_occurrences")); lrs.append(LL(key, "gloss"))
        if d != exp: ok = False; notes.append("dist %s=%s != %s" % (key, d, exp))
    for keys, scope, exp in union:
        d = [col(cv) for cv in scope if any(set(keys) & set(o["lexeme_keys"]) for o in words[("rp", refs(cv))])]
        for key in keys: toks += ids_with(key, scope); lrs.append(LL(key, "book_occurrences")); lrs.append(LL(key, "gloss"))
        if d != exp: ok = False; notes.append("union %s=%s != %s" % (keys, d, exp))
    for key, rx in glosses:
        lrs.append(LL(key, "gloss"))
        if not re.search(rx, gloss(key)): ok = False; notes.append("gloss %s=%r !~ %s" % (key, gloss(key), rx))
    for i, k, val in twins:
        t = twin(i); toks.append(t); lrs.append(LW(t, "parse_decoded"))
        if str(byid[t]["parse_decoded"]["value"].get(k)).lower() != val: ok = False; notes.append("twin %s %s=%s" % (t, k, byid[t]["parse_decoded"]["value"].get(k)))
    for i in extra:
        toks.append(i); lrs.append(LW(i))
    verdict = force or ("HOLDS" if ok else "CONFLICTS")
    seen = set(); toks = [t for t in toks if not (t in seen or seen.add(t))]
    seen = set(); lrs = [x for x in lrs if not ((x["row"], x["field"]) in seen or seen.add((x["row"], x["field"])))]
    C.append({"rid": rid, "rec": {"claim": {"field": field, "text": text}, "tokens": toks, "layer_rows": lrs, "verdict": verdict, "finding_id": fid}, "auto_ok": ok, "notes": notes})

A1 = ["19:17", "19:19", "20:8"]; TH = ["20:2", "20:3", "20:4", "20:5", "20:6", "20:7"]
# W9-001
claim("W9-001", BR, "for in 19:11 the seer's own verb of seeing", "is a narrative verb that closes it (INFERRED).", parse=[(R(19, 11, 1), r"^V-2AAI-1S$")], glosses=[("G3708", "see")])
claim("W9-001", BR, "measured by measure_w9.py as the name stem in 19:12, 19:13 and 19:16", "the call stem in 19:11 and 19:13 (MEASURED).",
      dists=[("G3686", S(19, 11, 19, 16), ["19:12", "19:13", "19:16"]), ("G2564", S(19, 11, 19, 16), ["19:11", "19:13"])])
assert code(R(19, 15, 12)) == "V-AAS-3S" and code(R(19, 16, 1)) == "V-PAI-3S"
claim("W9-001", BR, "In the unit the verbs whose subject is the rider are present or future in form", "a reading of the bytes (INFERRED).",
      parse=[(R(19, 11, 21), r"^V-PAI-3S$"), (R(19, 11, 23), r"^V-PAI-3S$"), (R(19, 15, 17), r"^V-FAI-3S$"), (R(19, 15, 24), r"^V-PAI-3S$")],
      extra=[R(19, 15, 12), twin(R(19, 15, 12)), R(19, 16, 1)], force="CONFLICTS", fid=FID["verbs"])
claim("W9-001", BR, "Confidence is medium and not high because the seated stem stands in 19:11, 19:18, 19:19 and 19:21", "measured by measure_w9.py (MEASURED).",
      dists=[("G2521", S(19, 11, 19, 21), ["19:11", "19:18", "19:19", "19:21"])])
claim("W9-001", SRA, "measured by measure_w9.py as the mouth stem in 19:15 and 19:21", "(MEASURED).", dists=[("G4750", S(19, 11, 19, 21), ["19:15", "19:21"])])
claim("W9-001", SRA, "and the speech it introduces with", "turns to new addressees, the birds (INFERRED).", parse=[(R(19, 17, 11), r"^V-PAP-NSM$")], glosses=[("G3004", "say")])
claim("W9-001", RF, "the rider recurring at 19:19 and 19:21", "(MEASURED).", idx=6, dists=[("G2521", S(19, 19, 19, 21), ["19:19", "19:21"])])
# W9-002
claim("W9-002", BR, "In the same verse a speech begins with", "(rp:Rev.19.17) (INFERRED).",
      parse=[(R(19, 17, 8), r"^V-AAI-3S$"), (R(19, 17, 11), r"^V-PAP-NSM$"), (R(19, 17, 14), r"^N-DPN$"), (R(19, 17, 20), r"^V-APM-2P$")],
      extra=[R(19, 17, 19), twin(R(19, 17, 19)), twin(R(19, 17, 20))])
claim("W9-002", BR, "It is read as row-internal because the armies it shows", "measured by measure_w9.py (MEASURED).", dists=[("G4863", PART, A1)])
claim("W9-002", BR, "for the flesh stem stands in 19:18 and 19:21 and the bird stem in 19:17 and 19:21", "(MEASURED).",
      dists=[("G4561", PART, ["19:18", "19:21"]), ("G3732", PART, ["19:17", "19:21"])])
claim("W9-002", RF, "the birds filled with flesh", "(MEASURED).", idx=5, dists=[("G4561", PART, ["19:18", "19:21"]), ("G3732", PART, ["19:17", "19:21"])])
# W9-003
claim("W9-003", BR, "The rival rests on stem sweeps of measure_w9.py", "(MEASURED).",
      dists=[("G5578", PART, ["19:20", "20:10"]), ("G2342", PART, ["19:19", "19:20", "20:4", "20:10"])], union=[(["G1404", "G1228", "G4567"], PART, ["20:2", "20:7", "20:10"])])
claim("W9-003", BR, "Close, near side: 20:3 ends on the text's own time words", "sliced from Rev_rp.txt (EXTRACTED).",
      glosses=[("G5507", "thousand"), ("G2094", "year"), ("G5550", "time")], extra=ids_with("G5507", S(20, 3, 20, 3)) + ids_with("G2094", S(20, 3, 20, 3)) + ids_with("G5550", S(20, 3, 20, 3)))
claim("W9-003", SRA, "A second rival joins 20:1-20:3 to 20:4-20:6, since the thousand-years phrase stands in", "(MEASURED).", dists=[("G5507", PART, TH), ("G2094", PART, TH)])
claim("W9-003", DN, "The thousand-years words of 20:2 and 20:3 are the text's own time words", "(INFERRED).",
      glosses=[("G5507", "thousand"), ("G2094", "year")], extra=ids_with("G5507", S(20, 2, 20, 3)) + ids_with("G2094", S(20, 2, 20, 3)))
# W9-004
claim("W9-004", BR, "Close, far side: 20:7 opens with a temporal clause in the text's words", "sliced from Rev_rp.txt (EXTRACTED).",
      parse=[(R(20, 7, 1), r"^CONJ$"), (R(20, 7, 2), r"^V-APS-3S$"), (R(20, 7, 7), r"^T-NSM$"), (R(20, 7, 8), r"^N-NSM$")], glosses=[("G3752", "when")])
claim("W9-004", BR, "The verbs of the far side are future in form", "a reading of the bytes (INFERRED).",
      parse=[(R(20, 7, 6), r"^V-FPI-3S$"), (R(20, 8, 1), r"^V-FDI-3S$"), (R(20, 4, 50), r"^V-AAI-3P$"), (R(20, 4, 52), r"^V-AAI-3P$")], extra=[R(20, 6, 20), R(20, 6, 28)], fid=FID["close4"])
claim("W9-004", RF, "a future verb across the close", "(INFERRED).", idx=5, parse=[(R(20, 8, 1), r"^V-F")])
claim("W9-004", SRA, "One row 20:1-20:6, joining the binding to the thrones because the thousand-years phrase stands in", "(MEASURED).",
      dists=[("G5507", S(20, 1, 20, 6), TH[:5]), ("G2094", S(20, 1, 20, 6), TH[:5])])
# W9-005
assert code(R(20, 6, 20)).startswith("V-F") and code(R(20, 6, 28)).startswith("V-F")
claim("W9-005", BR, "The onset therefore rests on the clause, the new subject and the change to future verbs", "a reading of the bytes (INFERRED).",
      parse=[(R(20, 7, 6), r"^V-F"), (R(20, 8, 1), r"^V-F")], extra=[R(20, 6, 20), twin(R(20, 6, 20)), R(20, 6, 28), twin(R(20, 6, 28))], force="CONFLICTS", fid=FID["change5"])
claim("W9-005", BR, "Inside the row, 20:9 turns to aorist narrative", "a reading of the bytes (INFERRED).", parse=[(R(20, 9, 1), r"^V-2AAI-3P$"), (R(20, 9, 19), r"^V-2AAI-3S$")])
claim("W9-005", BR, "It ends with the duration phrase", "(EXTRACTED).", glosses=[("G0165", "age")], extra=[R(20, 10, 28), R(20, 10, 30)])
V8 = [o["id"] for o in words[("rp", "Rev.20.8")] if code(o["id"]).startswith("V-")]; V9 = [o["id"] for o in words[("rp", "Rev.20.9")] if code(o["id"]).startswith("V-")]
FUT8 = [i for i in V8 if code(i).startswith("V-F")]
assert len(FUT8) == 1
claim("W9-005", RF, "future verbs in 20:8 and aorists in 20:9", "(INFERRED).", idx=2, extra=V8 + V9, force="CONFLICTS", fid=FID["plural5"])
claim("W9-005", SRA, "Rejected because 20:7 brings a new subject", "a reading of the bytes (INFERRED).",
      parse=[(R(20, 7, 6), r"^V-F"), (R(20, 7, 8), r"^N-NSM$"), (R(20, 4, 50), r"^V-AAI"), (R(20, 4, 52), r"^V-AAI")])
claim("W9-005", SRA, "Its wording support is the war gathering of 20:8", "(MEASURED).", dists=[("G4863", PART, A1)])
claim("W9-005", LT, "apocalyptic vision report: the release and the war", "in future and aorist verbs",
      parse=[(R(20, 7, 6), r"^V-F"), (R(20, 8, 1), r"^V-F"), (R(20, 10, 22), r"^V-F"), (R(20, 9, 1), r"^V-2?A"), (R(20, 9, 19), r"^V-2?A"), (R(20, 10, 6), r"^V-A")])
# W9-006
claim("W9-006", BR, "The stems for the beast, the false prophet and the devil stand in 20:10 and do not recur in 20:11-20:15", "(MEASURED).",
      dists=[(k, S(20, 10, 20, 15), ["20:10"]) for k in ("G2342", "G5578", "G1228")])
assert byid[R(20, 12, 25)]["lexeme_keys"] == byid[R(20, 13, 22)]["lexeme_keys"] == ["G2919"]
claim("W9-006", BR, "The judging is told with the same verb in 20:12 and 20:13", "(MEASURED).", parse=[(R(20, 12, 25), r"^V-API-3P$"), (R(20, 13, 22), r"^V-API-3P$")], glosses=[("G2919", "judge")])
claim("W9-006", BR, "The lake stem stands in 19:20, 20:10, 20:14, 20:15 and 21:8", "(MEASURED).", dists=[("G3041", PART, ["19:20", "20:10", "20:14", "20:15", "21:8"])])
N13 = dict(parse=[(R(20, 13, 22), r"^V-API-3P$"), (R(20, 13, 23), r"^A-NSM$"), (R(20, 13, 27), r"^P-GPM$")],
           twins=[(R(20, 13, 22), "number", "plural"), (R(20, 13, 27), "number", "plural")], glosses=[("G1538", "each")])
claim("W9-006", BR, "At the departure verse 20:13 RP prints the distributive subject word with a plural verb and a plural possessive", "a reading of the bytes (INFERRED).", **N13)
claim("W9-006", DN, "RP and SBLGNT have a 3pl possessive after the distributive subject word and a 3pl verb", "the WEB has 'each one according to his works'.", fid=FID["dep6"], **N13)
claim("W9-006", RF, "the judging verb and the lake phrase inside the span", "(MEASURED).", idx=3, dists=[("G2919", S(20, 13, 20, 14), ["20:13"]), ("G3041", S(20, 13, 20, 14), ["20:14"])])
claim("W9-006", RF, "the lake stem in an earlier verse of the part", "(MEASURED).", idx=6, dists=[("G3041", S(19, 20, 19, 20), ["19:20"])])
claim("W9-006", RF, "the lake stem in a later verse of the part", "(MEASURED).", idx=7, dists=[("G3041", S(21, 8, 21, 8), ["21:8"])])
# W9-007
claim("W9-007", BR, "Interior: 21:2 carries its own verb of seeing after its object", "measured by measure_w9.py (MEASURED).",
      parse=[(R(21, 2, 7), r"^V-2AAI-1S$"), (R(21, 2, 2), r"^N-ASF$")], dists=[("G2537", PART, ["21:1", "21:2", "21:5"])], glosses=[("G3708", "see"), ("G2537", "new")])
claim("W9-007", BR, "21:3 opens with the AUDITION formula", "an AUDITION pair in rev_device_inventory.json (EXTRACTED).", parse=[(R(21, 3, 1), r"^V-AAI-1S$"), (R(21, 3, 7), r"^V-PAP-GSF$")], extra=[twin(R(21, 3, 7))])
claim("W9-007", BR, "The voice speaks of God in the third person", "and its words run to 21:4 (INFERRED).", parse=[(R(21, 3, 12), r"^N-GSM$"), (R(21, 3, 17), r"^V-FAI-3S$"), (R(21, 3, 29), r"^V-FDI-3S$")])
claim("W9-007", BR, "Close, near side: 21:4 ends on", "as the passed-away stem in 21:1 and 21:4 (MEASURED).",
      parse=[(R(21, 4, 26), r"^V-2AAI-3P$"), (R(21, 1, 15), r"^V-2AAI-3P$")], dists=[("G0565", PART, ["21:1", "21:4"])], glosses=[("G0565", "go away")])
P5 = [(R(21, 5, 1), r"^V-2AAI-3S$"), (R(21, 5, 2), r"^T-NSM$"), (R(21, 5, 3), r"^V-PNP-NSM$"), (R(21, 5, 10), r"^V-PAI-1S$")]
claim("W9-007", BR, "Close, far side: 21:5 opens with a speech formula whose subject is named", "(rp:Rev.21.5) (INFERRED).", parse=P5)
claim("W9-007", RF, "the words of the voice close on", "(MEASURED).", idx=4, dists=[("G0565", PART, ["21:1", "21:4"])])
claim("W9-007", SRA, "A second rival keeps 21:1-21:8 whole on its parent title", "(INFERRED).", parse=[(R(21, 5, 3), r"NSM$"), (R(21, 5, 10), r"-1S$")])
# W9-008
F2 = [(R(21, 5, 12), r"^V-PAI-3S$"), (R(21, 5, 13), r"^P-1DS$"), (R(21, 6, 1), r"^V-2AAI-3S$"), (R(21, 6, 2), r"^P-1DS$")]
claim("W9-008", BR, "Onset, near side: 21:5 opens with a speech formula whose subject is named", "sliced from Rev_rp.txt (EXTRACTED).", parse=P5, fid=FID["person8"])
claim("W9-008", BR, "Interior: two more speech formulae follow", "so their speaker is read from the context (INFERRED).", parse=F2)
claim("W9-008", BR, "In 21:6 the speaker names himself", "sliced from Rev_rp.txt (EXTRACTED).", parse=[(R(21, 6, 3), r"^V-2RAI-1S$")], extra=["sbl:Rev.21.6:3"], fid=FID["person8"])
claim("W9-008", BR, "He goes on in his own person", "sliced from Rev_rp.txt (EXTRACTED).", parse=[(R(21, 6, 14), r"^P-1NS$"), (R(21, 6, 17), r"^V-FAI-1S$")], fid=FID["person8"])
claim("W9-008", BR, "At the departure verse RP has", "a reading of the bytes (INFERRED).", parse=[(R(21, 7, 1), r"^V-PAP-NSM$"), (R(21, 7, 2), r"^V-FAI-3S$")], twins=[(R(21, 7, 2), "number", "singular")])
claim("W9-008", BR, "The speaker's own person returns in the same verse", "(INFERRED).", parse=[(R(21, 7, 5), r"^V-FDI-1S$")])
claim("W9-008", BR, "Close, far side: 21:9 opens with a narrative verb and a new subject", "(EXTRACTED).", force="UNAVAILABLE")
claim("W9-008", DN, "Speaker: contested (the one seated on the throne or the angel) (INFERRED).", "a speech formula without a subject word, sliced from Rev_rp.txt (EXTRACTED).",
      parse=[(R(21, 5, 12), r"^V-PAI-3S$"), (R(21, 5, 13), r"^P-1DS$"), (R(21, 5, 14), r"^V-AAM-2S$")])
claim("W9-008", DN, "The angel is a candidate because the same formula with a command to write stands at 19:9", "(INFERRED).", force="UNAVAILABLE")
claim("W9-008", DN, "a self-naming in the speaker's own person after the formula", "sliced from Rev_rp.txt (EXTRACTED).", parse=[(R(21, 6, 3), r"-1S$"), (R(21, 6, 1), r"^V-2AAI-3S$")], fid=FID["person8"])
claim("W9-008", DN, "RP and SBLGNT have a 3sg future verb of inheriting whose subject is the victor", "(a 1sg subject and a 3sg object).",
      parse=[(R(21, 7, 2), r"^V-FAI-3S$"), (R(21, 7, 1), r"^V-PAP-NSM$")], twins=[(R(21, 7, 2), "number", "singular")], glosses=[("G2816", "inherit")], fid=FID["dep8"])
claim("W9-008", SRA, "Rejected because the speaker's own person runs on in 21:7", "(INFERRED).", parse=[(R(21, 7, 5), r"-1S$")])
claim("W9-008", LT, "divine oracle in the speaker's own person", "with a command to write", parse=[(R(21, 5, 10), r"-1S$"), (R(21, 6, 17), r"-1S$"), (R(21, 7, 5), r"-1S$"), (R(21, 5, 14), r"^V-AAM-2S$")])
claim("W9-008", RF, "ALPHA_OMEGA self-naming in the speaker's own person", "(EXTRACTED).", idx=2, parse=[(R(21, 6, 3), r"-1S$")], fid=FID["person8"])
claim("W9-008", DN, "The speaker of 21:6-21:8 is read as the one seated on the throne because the subject named in 21:5 is not replaced by another named subject before 21:9", "(INFERRED).", parse=F2)

print("claims %d; auto failures: %s" % (len(C), [(c["rid"], c["rec"]["claim"]["text"][:40], c["notes"]) for c in C if not c["auto_ok"]]))
print("verdicts:", {v: sum(1 for c in C if c["rec"]["verdict"] == v) for v in ("HOLDS", "CONFLICTS", "UNAVAILABLE")})
print("sbl 21:7 twin decode:", byid[twin(R(21, 7, 2))]["parse_decoded"]["value"], "| sbl 19:17:20 decode:", byid["sbl:Rev.19.17:20"]["parse_decoded"]["value"], "| sbl 21:6:3:", byid["sbl:Rev.21.6:3"]["parse_decoded"]["value"])

# ---------------- findings
g_esontai = G("rp", 20, 6, 20, 20); g_basil = G("rp", 20, 6, 27, 28); g_206 = G("rp", 20, 6, 19, 32); g_1915 = G("rp", 19, 15, 9, 14)
g_213rp = G("rp", 21, 3, 2, 6); g_213sbl = G("sbl", 21, 3, 2, 6); g_216sbl = G("sbl", 21, 6, 3, 3); g_216rp = G("rp", 21, 6, 3, 3)
g_2013 = G("rp", 20, 13, 21, 27); g_217 = G("rp", 21, 7, 0, 3); g_1910 = G("rp", 19, 10, 34, 37)
add = " (rp:Rev.20.6) and "
tail = g_esontai + add + g_basil + " (rp:Rev.20.6), so the tense does not change at the "
old2 = seg("W9-004", BR, "beside the aorists of the onset", "a reading of the bytes (INFERRED).")
new2 = old2 + " Future verbs already stand in the row's last verse, " + tail + "close itself, a reading of the bytes (INFERRED)."
old3 = seg("W9-005", BR, "The onset therefore rests on the clause, the new subject and the change to future verbs", "a reading of the bytes (INFERRED).")
new3 = old3.replace("and the change to future verbs,", "and the future verbs of the narration,") + " Future verbs already stand in the beatitude of 20:6, " + tail + "seam itself, a reading of the bytes (INFERRED)."
old4 = ROW["W9-005"][RF]; new4 = list(old4); new4[2] = new4[2].replace("future verbs in 20:8 and aorists in 20:9", "a future verb in 20:8 and aorists in 20:9")
old5 = "A [fn] marker stands in the WEB verse; its text is not staged."
new5 = old5 + " These four sentences are the disclosure line of rev_web_departures.v1.json for 20:13, copied whole (EXTRACTED)."
old7 = seg("W9-008", BR, "He goes on in his own person", "sliced from Rev_rp.txt (EXTRACTED).")
new7 = old7 + " The first person of the verbs in 21:5 and 21:6 is a reading of the bytes (INFERRED)."
old8 = "Quote RP and argue from the third person."
new8 = old8 + " These two sentences are the disclosure line of rev_web_departures.v1.json for 21:7, copied whole (EXTRACTED)."
REPL = "(tier REPORTED, src A:REV.csv for the code and C:TEGMC for its decode)"
findings = [
 {"id": FID["verbs"], "row_id": "W9-001", "field": BR, "kind": "DEFECT", "tier": "row",
  "evidence": [
   "Rev_rp.txt Rev.19.15 holds the clause " + g_1915 + " (sliced by s05_build.py). Its verb is word row " + P("[[rp:Rev.19.15:12]]") + ", aorist active subjunctive, third singular " + REPL + "; its SBLGNT twin " + P("[[%s]]" % twin(R(19, 15, 12))) + " is aorist active subjunctive too (tier REPORTED, src B:87-Re-morphgnt.txt).",
   "The subject of that verb is the rider (INFERRED, my reading of the bytes: third singular beside the pronoun for the sword; Rev_web_clean.txt Rev.19.15 has 'that with it he should strike the nations'). The row's sentence says the verbs whose subject is the rider are present or future in form, and lists " + P("[[rp:Rev.19.11:21]], [[rp:Rev.19.11:23]], [[rp:Rev.19.15:17]] and [[rp:Rev.19.15:24]]") + "; those four labels hold, the general statement does not.",
   "s03_analyze.py J1 over the extract: finite forms of 19:11-19:16 with the rider as subject are " + P("[[rp:Rev.19.11:21]], [[rp:Rev.19.11:23]], [[rp:Rev.19.15:12]], [[rp:Rev.19.15:17]], [[rp:Rev.19.15:24]] and [[rp:Rev.19.16:1]]") + ": all indicatives are present or future, the one subjunctive is aorist. The correction limits the sentence to the indicatives and adds no Greek."],
  "exact_correction": {"field": BR, "old": "the verbs whose subject is the rider are present or future in form", "new": "the indicative verbs whose subject is the rider are present or future in form"}},
 {"id": FID["close4"], "row_id": "W9-004", "field": BR, "kind": "CONCERN", "tier": "row",
  "evidence": [
   "Rev_rp.txt Rev.20.6, the row's own last verse, ends " + g_206 + " (sliced by s05_build.py): " + P("[[rp:Rev.20.6:20]] and [[rp:Rev.20.6:28]]") + " are future forms " + REPL + "; their SBLGNT twins " + P("[[%s]] and [[%s]]" % (twin(R(20, 6, 20)), twin(R(20, 6, 28)))) + " are future too.",
   "The row sets the future forms of the far side, " + P("[[rp:Rev.20.7:6]] and [[rp:Rev.20.8:1]]") + ", beside the aorists of its onset verse 20:4 (" + P("[[rp:Rev.20.4:50]], [[rp:Rev.20.4:52]]") + "). That sentence is true as written, but as evidence for the close at 20:6/20:7 it leaves out that future forms stand on both sides of that seam: the last aorist narrative verb before it is " + P("[[rp:Rev.20.5:6]]") + ". The Greek tense is neutral at the close; the temporal clause and the new subject of 20:7 still bear it."],
  "exact_correction": {"field": BR, "old": old2, "new": new2}},
 {"id": FID["change5"], "row_id": "W9-005", "field": BR, "kind": "CONCERN", "tier": "row",
  "evidence": [
   "The row rests its onset at 20:7 on three grounds, the third being 'the change to future verbs'. Rev_rp.txt Rev.20.6, the verse before the onset, ends " + g_206 + ": " + P("[[rp:Rev.20.6:20]] and [[rp:Rev.20.6:28]]") + " are already future " + REPL + ", and the row itself quotes the second of them as the far-side close. No tense changes at 20:6/20:7: " + P("[[rp:Rev.20.7:6]]") + " carries the future on.",
   "The same ground is used in strongest_rejected_alternative to reject the rival row 20:4-20:10 ('a change from the aorists of 20:4 to future verbs'): the change falls inside that rival's first half, between " + P("[[rp:Rev.20.5:6]] and [[rp:Rev.20.6:20]]") + ", so it is no reason to cut at 20:6/20:7. A reader may hold that 20:6 is a beatitude and that narration turns future only at 20:7; the correction keeps that reading open and states the bytes. The clause at " + P("[[rp:Rev.20.7:1]]") + " and the new subject " + P("[[rp:Rev.20.7:8]]") + " remain as grounds."],
  "exact_correction": {"field": BR, "old": old3, "new": new3}},
 {"id": FID["plural5"], "row_id": "W9-005", "field": RF, "kind": "CONCERN", "tier": "wording",
  "evidence": [
   "boundary_evidence_refs[2] (rp:Rev.20.8-Rev.20.9) says 'future verbs in 20:8'. s05_build.py over the extract: the verb rows of Rev.20.8 are " + P(", ".join("[[%s]]" % i for i in V8)) + "; one is future, the other two are aorist infinitives " + REPL + ". The plural overstates what 20:8 holds; the aorists of 20:9 (" + P(", ".join("[[%s]]" % i for i in V9 if "-3" in code(i))) + ") stand as the entry says."],
  "exact_correction": {"field": RF, "old": old4, "new": new4}},
 {"id": FID["dep6"], "row_id": "W9-006", "field": DN, "kind": "CONCERN", "tier": "tier",
  "evidence": [
   "device_notes carries, byte for byte, the disclosure_line of rev_web_departures.v1.json for Rev.20.13 (s03_analyze.py G: verbatim True): four sentences that state a witness reading (a third-plural possessive and verb in RP and SBLGNT), a WEB wording and a mark claim (a [fn] marker in the WEB verse) with no tier word. Rule 3 of section 8 asks a tier word on every witness reading and mark claim; the same reading carries INFERRED in the row's boundary_rationale.",
   "The layer supports the labels: " + P("[[rp:Rev.20.13:22]] and [[rp:Rev.20.13:27]]") + " with twins " + P("[[%s]] and [[%s]]" % (twin(R(20, 13, 22)), twin(R(20, 13, 27)))) + " (tier REPORTED on both sides); Rev_rp.txt Rev.20.13 reads " + g_2013 + ". The copied line is the pinned file's own text, so the row may stand; the correction adds one sentence that names the source and its tier and leaves the copied line untouched."],
  "exact_correction": {"field": DN, "old": old5, "new": new5}},
 {"id": FID["title7"], "row_id": "W9-007", "field": "parent_collection", "kind": "CONCERN", "tier": "wording",
  "evidence": [
   "parent_collection is 'P35 (The new heaven and new earth; the voice from the throne)'. In Rev_rp.txt Rev.21.3 the voice is " + g_213rp + "; in Rev_sbl.txt Rev.21.3 it is " + g_213sbl + " (both sliced by s05_build.py, SBLGNT's sign kept). Rev_web_clean.txt Rev.21.3 has 'out of heaven' and no 'throne' (s04_supp.py section 8: True, False). The title's phrase follows SBLGNT's wording at a sign, not the primary witness and not the WEB face.",
   "The voice word (lemma row G5456, TBESG gloss '" + gloss("G5456") + "', tier REPORTED) stands in P35 only at 21:3 (word rows of the part: 19:17 and 21:3 in both witnesses), so the title's voice is the voice of 21:3; the throne of P35 stands at 21:5 (" + P("[[rp:Rev.21.5:6]]") + "), where no voice word stands. book_strategy_Rev.md line 125 itself records the difference at 21:3; rule 4 of section 8 says a title names what the text names.",
   "The value equals the plan's title for P35 (strategy_plan_Rev.json parents; s03_analyze.py D: title_matches_plan True) and the same value stands in W9-008. The row's own prose is clean: it quotes RP and discloses SBLGNT's wording at 21:3."],
  "exact_correction": None,
  "no_correction_reason": "The title is copied from strategy_plan_Rev.json (parents, P35) and the row field must equal it; a new title belongs to the strategy's next version and to the BOSS, and would change W9-008's field as well. Whether the phrase was meant for 21:3 or for the seated one of 21:5 is the strategy author's to say."},
 {"id": FID["person8"], "row_id": "W9-008", "field": BR, "kind": "CONCERN", "tier": "tier",
  "evidence": [
   "Three sentences of boundary_rationale state a grammatical person under the tier word EXTRACTED alone: the onset sentence ('the speech turns to the speaker's own person', on " + P("[[rp:Rev.21.5:10]]") + "), 'In 21:6 the speaker names himself' (on " + P("[[rp:Rev.21.6:3]]") + ") and 'He goes on in his own person' (on " + P("[[rp:Rev.21.6:17]]") + "). The same holds for the 21:6 signal sentence of device_notes and for boundary_evidence_refs[2]. Rule 3 of section 8 makes a person label a reading of the bytes, INFERRED; W9-007 states the same turn at 21:5 with INFERRED, and this row does so at 21:7.",
   "The layer supports the labels at tier REPORTED (src A:REV.csv, C:TEGMC), which is below EXTRACTED. At 21:6 the person is the very point where the witnesses part: Rev_rp.txt has " + g_216rp + " (first singular), Rev_sbl.txt has " + g_216sbl + ", word row " + P("[[sbl:Rev.21.6:3]]") + ", third plural (tier REPORTED, src B:87-Re-morphgnt.txt); the row discloses that wording. The row may stand; the correction adds one sentence that gives the person labels their own tier."],
  "exact_correction": {"field": BR, "old": old7, "new": new7}},
 {"id": FID["dep8"], "row_id": "W9-008", "field": DN, "kind": "CONCERN", "tier": "tier",
  "evidence": [
   "device_notes carries, byte for byte, the disclosure_line of rev_web_departures.v1.json for Rev.21.7 (s03_analyze.py G: verbatim True): a witness reading (a third-singular future verb in RP and SBLGNT) and a WEB wording with no tier word, followed by the file's instruction sentence 'Quote RP and argue from the third person.', which reads in the row as an order to its writer. Rule 3 of section 8 asks a tier word on every witness reading.",
   "The layer supports the reading: " + P("[[rp:Rev.21.7:2]]") + " and its twin " + P("[[%s]]" % twin(R(21, 7, 2))) + " (tier REPORTED on both sides), lemma row G2816, TBESG gloss '" + gloss("G2816") + "' (REPORTED); Rev_rp.txt Rev.21.7 opens " + g_217 + ". The correction adds one sentence naming the source and its tier and leaves the copied line untouched."],
  "exact_correction": {"field": DN, "old": old8, "new": new8}},
]
# validate and apply corrections to a private corrected copy
fixed = json.loads(json.dumps(rows))
FX = {r["decision_id"]: r for r in fixed}
for f in findings:
    ec = f["exact_correction"]
    if ec is None: continue
    cur = FX[f["row_id"]][ec["field"]]
    if isinstance(cur, str):
        assert ROW[f["row_id"]][ec["field"]].count(ec["old"]) == 1, ("old not unique", f["id"])
        assert cur.count(ec["old"]) == 1
        FX[f["row_id"]][ec["field"]] = cur.replace(ec["old"], ec["new"])
    else:
        assert cur == ec["old"] and ROW[f["row_id"]][ec["field"]] == ec["old"], ("old != whole value", f["id"])
        FX[f["row_id"]][ec["field"]] = ec["new"]
with open(WORK + "\\W9_rows_corrected.jsonl", "wb") as fh:
    fh.write(("\n".join(json.dumps(r, ensure_ascii=False) for r in fixed) + "\n").encode("utf-8"))
print("corrections applied to the private copy:", sum(1 for f in findings if f["exact_correction"]))
for s in SLICES: print("  slice", s)
with open(WORK + "\\W9_rows.jsonl.validator_report.json", encoding="utf-8") as fh:
    rep = json.load(fh)
for m in ("web_quotes", "universals", "register"):
    v = rep[m]
    print("  suite member %s: %s" % (m, {k: (len(x) if isinstance(x, (list, dict)) else x) for k, x in v.items()} if isinstance(v, dict) else str(v)[:300]))
    if isinstance(v, dict):
        for k, x in v.items():
            if isinstance(x, list) and x:
                print("     sample %s: %s" % (k, json.dumps(x[:2], ensure_ascii=False)[:420]))
if MODE == "corr":
    sys.exit(0)
exec(open(WORK + "\\s06_final.py", encoding="utf-8").read())
