import json, sys, re, hashlib, collections, copy
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
LANE = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W8"
OUT = LANE + r"\work"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib
W = rev_lib.load_witnesses(); RP, SBL, WEB = W["rp"], W["sbl"], W["web"]; WIT = {"rp": RP, "sbl": SBL}
sk = rev_lib.skeleton
raw = open(OUT + r"\W8_rows.jsonl", "rb").read()
ROWS_SHA = hashlib.sha256(raw).hexdigest()
rows = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l.strip()]
R = {r["decision_id"]: r for r in rows}
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
words = {}; byref = collections.defaultdict(list); lem = {}
with open(SP + r"\Rev\review\extracts\W8_word_study.v1.jsonl", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 0: continue
        x = json.loads(line)
        if "id" in x: words[x["id"]] = x; byref[(x["witness"], x["ref"])].append(x)
        else: lem[x["key"]] = x
def cv(ref): a, b = ref.split("."); return (int(a), int(b))
COLL = []
def gs(w, ref, phrase):
    text = WIT[w][cv(ref)]; toks = text.split(" "); q = sk(phrase).split()
    skt = ["".join(sk(t).split()) for t in toks]
    idx = [i for i, s in enumerate(skt) if s]
    seq = [skt[i] for i in idx]
    for a in range(len(seq) - len(q) + 1):
        if seq[a:a + len(q)] == q:
            s = " ".join(toks[idx[a]:idx[a + len(q) - 1] + 1]).rstrip(",.;\u00b7\u0387:")
            assert s in text, (w, ref, phrase)
            COLL.append((w, ref, s)); return s
    raise SystemExit("gs fail %s %s %s" % (w, ref, phrase))
def tx(s):
    return re.sub(r"\{(rp|sbl)\|([\d.]+)\|([^}]+)\}", lambda m: gs(m.group(1), m.group(2), m.group(3)), s)
def T(w, ref, form, nth=0):
    q = "".join(sk(form).split())
    hits = [x for x in byref[(w, "Rev." + ref)] if "".join(sk(x["token"]).split()) == q]
    if len(hits) <= nth: raise SystemExit("T fail %s %s %s" % (w, ref, form))
    return hits[nth]["id"]
def PC(i): return words[i]["parse_code"]["value"]
def lrow(i, field="parse_code"):
    x = words[i][field]; return {"row": i, "field": field, "tier": x["tier"], "src": x["src"]}
def lemrow(key, field):
    r = lem[key]
    if field == "book_occurrences":
        return {"row": key, "field": field, "tier": r[field]["tier"], "src": r[field]["how"]}
    e = r["lexicon"][field][0]
    return {"row": key, "field": "lexicon." + field, "tier": e["tier"], "src": e["src"]}
def cl(rid, field, start, end=None, idx=None):
    s = R[rid][field] if idx is None else R[rid][field][idx]
    if s.count(start) != 1: raise SystemExit("cl start %s %s %r count %d" % (rid, field, start, s.count(start)))
    i = s.index(start)
    if end is None: return s[i:i + len(start)]
    j = s.find(end, i)
    if j < 0: raise SystemExit("cl end %s %s %r" % (rid, field, end))
    return s[i:j + len(end)]
def entry_idx(rid, field, frag):
    h = [i for i, e in enumerate(R[rid][field]) if frag in e]
    if len(h) != 1: raise SystemExit("entry %s %s %r %d" % (rid, field, frag, len(h)))
    return h[0]
def LR(rid, field, text, toks, lemrows, verdict, fid=None, tokfield="parse_code"):
    lr = [lrow(t, tokfield) for t in toks] + lemrows
    return {"claim": {"field": field, "text": text}, "tokens": toks, "layer_rows": lr, "verdict": verdict, "finding_id": fid}

# ---------- collation of the rows (step 1), per row
GW = r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05\u2019\u02bc\u1fbd]"
RUN = re.compile(GW + r"+(?:[ ,.;\u00b7\u0387:]+" + GW + r"+)*")
TOK = re.compile(r"\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)"); HEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
def strings(r):
    for f, v in r.items():
        if isinstance(v, str): yield f, v
        elif isinstance(v, list):
            for x in v:
                if isinstance(x, str): yield f, x
ROWCOLL = {}; QUOTES = collections.defaultdict(list)
for r in rows:
    n = ok = 0
    for f, s in strings(r):
        for m in RUN.finditer(s):
            run = m.group(0)
            if not re.search(r"[\u0370-\u03ff\u1f00-\u1fff]", run): continue
            n += 1
            t = TOK.match(s, m.end() + 1) if s[m.end():m.end() + 1] == " " else None
            h = t or HEAD.match(s)
            if h and h.group(1) in WIT and run in WIT[h.group(1)].get((int(h.group(2)), int(h.group(3))), ""):
                ok += 1; QUOTES[r["decision_id"]].append((h.group(1), (int(h.group(2)), int(h.group(3))), run))
    ROWCOLL[r["decision_id"]] = (n, ok)
ORD = [(c, v) for c in range(1, 23) for v in range(1, rev_lib.LAST_VERSE[c] + 1)]; IDX = {x: i for i, x in enumerate(ORD)}
def kk(s): m = re.search(r"(\d+)\.(\d+)$", s); return (int(m.group(1)), int(m.group(2)))
def span(r): a, b = r["span"].split("-"); return ORD[IDX[kk(a)]:IDX[kk(b)] + 1]
RPS = set(kk(x) for x in pm["rp_paragraph_starts"]); SITES = set(kk(x) for x in pm["sbl_variant_sites"]); DIFF = set(kk(x) for x in pm["rp_sbl_differences"])
def f2(x): return "%d:%d" % x
def sbl_contig(run, c):
    q = sk(run).split(); st = ["".join(sk(t).split()) for t in SBL[c].split(" ")]; st = [s for s in st if s]
    return any(st[i:i + len(q)] == q for i in range(len(st) - len(q) + 1))
def step2(r):
    rid = r["decision_id"]; sp = span(r); sites = [x for x in sp if x in SITES]
    dn = " ".join(s for s in r["device_notes"].split("\n") if "sign" in s.lower()) + " " + " ".join(e for e in r["boundary_evidence_refs"] if e.startswith("sbl:"))
    listed = all((f2(x) in dn) or ("Rev.%d.%d" % x in dn) for x in sites)
    q = [(w, c, run) for (w, c, run) in QUOTES[rid] if w == "rp" and c in DIFF]
    nc = sorted(set(c for (w, c, run) in q if not sbl_contig(run, c)))
    disc = all(any(w2 == "sbl" and (c2 == c or (c == (17, 10) and c2 == (17, 9))) for (w2, c2, run2) in QUOTES[rid]) for c in nc)
    return "pmarks_Rev.json sbl_variant_sites inside %s: %s; every one is named as a sign verse in the row's device_notes or sbl: entries: %s. RP quotations in the row at RP/SBLGNT difference verses: %d; their words are not contiguous in SBLGNT's skeleton at %s; the row carries an SBLGNT slice (signs kept, collated to Rev_sbl.txt) for each of those verses: %s. No RP quotation that is contiguous in SBLGNT falls on or across a sign (s4_measure.py, section C6)." % (
        r["span"], ", ".join(f2(x) for x in sites) or "none", listed, len(q), ", ".join(f2(x) for x in nc) or "no verse", disc if nc else "not needed")
def step3(r):
    refs = [m.group(0) for f, s in strings(r) for m in rev_lib.REF.finditer(s)]
    bad = [x for x in refs if re.search(r"Rev\.12\.18|Rev\.13\.1\b", x)]
    faces = collections.Counter((x.split(":")[0] if ":" in x else "bare") for x in refs)
    return "span %s is on the WEB face at offset zero inside parent %s; %d Rev refs in the row (%s); refs at 12:18 or 13:1: %d, so rule 11 does not reach this row; citation_sweep.py GREEN with zone_ref_warn_count 0 and check_tiling.py GREEN (52 of 52 verses, 17:1-19:10)." % (
        r["span"], r["parent_collection"].split(" ")[0], len(refs), ", ".join("%s %d" % kv for kv in sorted(faces.items())), len(bad))
def step5(r, said):
    sp = span(r); after = ORD[IDX[sp[-1]] + 1]
    return "pmarks_Rev.json rp_paragraph_starts: first verse %s %s; interior %s; verse after (%s) %s; rp_paragraph_midverse in the span: none. %s check_marks.py GREEN, 0 flags." % (
        f2(sp[0]), "carries one" if sp[0] in RPS else "carries none", ", ".join(f2(x) for x in sp[1:] if x in RPS) or "none", f2(after), "carries one" if after in RPS else "carries none", said)

S1 = lambda rid: "%d Greek runs in the row's string fields, each bound to the rp: or sbl: ref written beside it (or heading its refs entry); %d of %d are exact substrings of that verse line in Rev_rp.txt or Rev_sbl.txt (s4_measure.py; the suite's greek_normalize_dryrun reports ok=183 fixed=0 defects=0 over the part)." % (ROWCOLL[rid][0], ROWCOLL[rid][1], ROWCOLL[rid][0])
DEP = "rev_web_departures.v1.json lists 9 verses and none lies in 17:1-19:10 (its note names 17:6 and 17:9 as false positives). "

# ---------- findings
F = []
def add(rid, field, kind, tier, evidence, corr=None, why=None):
    fid = "L2-W8-%03d" % (len(F) + 1)
    d = {"id": fid, "row_id": rid, "field": field, "kind": kind, "tier": tier, "evidence": [tx(e) for e in evidence], "exact_correction": corr}
    if corr is None: d["no_correction_reason"] = why
    else:
        cur = R[rid][field]
        if isinstance(cur, str): assert cur.count(corr["old"]) == 1, (fid, "old count", cur.count(corr["old"]))
        else: assert cur == corr["old"], fid
    F.append(d); return fid
def strcorr(rid, field, old, new): return {"field": field, "old": old, "new": new}
def listcorr(rid, field, frag, a, b):
    old = R[rid][field]; i = entry_idx(rid, field, frag); new = list(old); assert a in new[i]; new[i] = new[i].replace(a, b)
    return {"field": field, "old": old, "new": new}

f_len2 = add("W8-002", "strongest_rejected_alternative", "CONCERN", "wording",
    ["Rule 14 of section 8 (pinned book_strategy_Rev.md): 'Length and balance are never reasons'; the same file's granularity paragraph says 'length and balance license nothing' and gives three to nine verses 'As guidance only'. The row rejects the rival 17:7-17:18 with the sentence 'That span would run to twelve verses, past the three to nine that book_strategy_Rev.md gives as guidance (REPORTED).'",
     "Rev_rp.txt Rev.17.15: the only Greek signal at 17:14/17:15 is the renewed formula {rp|17.15|και λεγει μοι} with no named subject (s4_measure.py TEXT section); the strategy's unit_type table names 17:7-17:18 as its interpretation example, so the length sentence carries weight the Greek does not."],
    strcorr("W8-002", "strongest_rejected_alternative", " That span would run to twelve verses, past the three to nine that book_strategy_Rev.md gives as guidance (REPORTED).", ""))
f_form = add("W8-003", "boundary_rationale", "CONCERN", "byte",
    ["s4_measure.py, skeleton sweep of the whole book for the three-word formula {rp|17.15|και λεγει μοι}: Rev_rp.txt has it at 10:9, 17:15, 19:9 (twice), 19:10, 21:5, 22:6, 22:9, 22:10; Rev_sbl.txt has it at 10:9, 17:15, 19:9 (twice), 19:10, 22:9, 22:10 and not at 21:5 or 22:6.",
     "The row states the eight-verse list as found 'in the book' and names no witness; the list is RP's, and SBLGNT differs at two of the eight verses (section 8 rule 10; TOOLKIT.md: where the witnesses disagree on a hit, quote RP and disclose SBLGNT)."],
    strcorr("W8-003", "boundary_rationale", "at 10:9, 17:15, 19:9, 19:10, 21:5, 22:6, 22:9 and 22:10 in the book (MEASURED)", "at 10:9, 17:15, 19:9, 19:10, 21:5, 22:6, 22:9 and 22:10 in RP, and in SBLGNT at the same verses except 21:5 and 22:6 (MEASURED)"))
f_pm4 = add("W8-004", "strongest_rejected_alternative", "CONCERN", "wording",
    ["pmarks_Rev.json: Rev.18.4 stands in rp_paragraph_starts and also in web_paragraph_starts (s3_explore.py). The row's rival sentence says 'pmarks_Rev.json records a paragraph mark at that verse' without the mark's type; section 8 rule 9: 'Never conflate an RP pilcrow, a WEB paragraph start and an SBLGNT sign', and a WEB paragraph is never evidence.",
     "The same sentence puts one tier word, EXTRACTED, over three reasons, two of which (the speaker changes; a fresh hearing) are readings of {rp|18.4|και ηκουσα αλλην φωνην} and are INFERRED elsewhere in the row."],
    strcorr("W8-004", "strongest_rejected_alternative", "records a paragraph mark at that verse", "records an RP pilcrow at that verse"))
f_len5 = add("W8-005", "strongest_rejected_alternative", "CONCERN", "wording",
    ["Rule 14 of section 8: 'Length and balance are never reasons'. The row rejects the rival 18:4-18:20 'because such a row would run to seventeen verses and because book_strategy_Rev.md divides the laments into rows by their woe refrains'; the first reason is a length.",
     "Rev_rp.txt Rev.18.9: no speech formula stands at 18:9 ({rp|18.9|και κλαυσουσιν και κοψονται}), which the row itself says, so the Greek does not end the voice of 18:4 at 18:8/18:9 and the length reason is doing work."],
    strcorr("W8-005", "strongest_rejected_alternative", "because such a row would run to seventeen verses and because book_strategy_Rev.md divides", "because book_strategy_Rev.md divides"))
i8 = [T("rp", "18.8", "ηξουσιν"), T("rp", "18.8", "κατακαυθησεται"), T("rp", "18.8", "κρινας")]
i9 = [T("rp", "18.9", "κλαυσουσιν"), T("rp", "18.9", "κοψονται")]
sec8 = [x["id"] for x in byref[("rp", "Rev.18.8")] if re.search(r"-2[SP]|^P-2", PC(x["id"]))]
assert sec8 == [], sec8
last2 = T("rp", "18.7", "δοτε")
ev_person = ["Rev_rp.txt Rev.18.8: the verse's finite verbs are {rp|18.8|ηξουσιν} and {rp|18.8|κατακαυθησεται}; word-study extract rows %s (%s) and %s (%s), tier REPORTED, src A:REV.csv: third-person futures. No rp word row of Rev.18.8 carries a second-person parse code (s7_build.py scan of all %d rows of the verse)." % (i8[0], PC(i8[0]), i8[1], PC(i8[1]), len(byref[("rp", "Rev.18.8")])),
     "Rev_rp.txt Rev.18.9: {rp|18.9|και κλαυσουσιν και κοψονται επ αυτην οι βασιλεις της γης}; extract rows %s (%s) and %s (%s): third-person futures again. Person and tense run on across 18:8/18:9; what is new at 18:9 is the subject." % (i9[0], PC(i9[0]), i9[1], PC(i9[1])),
     "The last second-person form before the seam is {rp|18.7|δοτε} at 18:7 (extract row %s, %s)." % (last2, PC(last2))]
f_sig5 = add("W8-005", "observed_substrate_signals", "CONCERN", "wording", ev_person[:2] + ["The row's signal 'third-person turn at 18:9 (verse after)' names a turn of person that the bytes do not show at 18:8/18:9."],
    listcorr("W8-005", "observed_substrate_signals", "third-person turn at 18:9", "third-person turn at 18:9 (verse after)", "new subject with third-person futures at 18:9 (verse after)"))
PILWHY = "Rule 9 asks for the writer's own conclusion from the mark; a reviewer cannot ground that sentence in the bytes."
def pil(rid, verse, sent):
    return add(rid, "boundary_rationale", "CONCERN", "wording",
        ["pmarks_Rev.json rp_paragraph_starts holds Rev.%s (s4_measure.py MARKS section), and the row discloses it: '%s'. Section 8 rule 9: 'say what you conclude from each separately'; the row states the mark and draws no conclusion from it in any field." % (verse, sent)], None, PILWHY)
f_p5 = pil("W8-005", "18.4", cl("W8-005", "boundary_rationale", "RP pilcrow at 18:4 (verse-start) in pmarks_Rev.json (EXTRACTED)."))
old6 = cl("W8-006", "boundary_rationale", ", addressed in the second person (INFERRED).", ", a change of person (INFERRED)")
new6 = old6.replace(", addressed in the second person (INFERRED).", ", in a verse whose verbs are third-person futures (INFERRED).").replace("18:9 turns to a group in the third person,", "18:9 names a new subject with third-person future verbs,").replace(", a change of person (INFERRED)", ", a new subject with no change of person (INFERRED)")
assert new6 != old6 and new6.count("INFERRED") == 2
f_per6 = add("W8-006", "boundary_rationale", "DEFECT", "row", ev_person + ["The row's onset warrant says the clause of 18:8 is 'addressed in the second person' and that 18:9 brings 'a change of person'. Neither is in the Greek at this seam, so the one grammatical signal the row offers for its onset is not there; the seam rests on the new subject alone (no speech formula at 18:9, as the row says)."],
    strcorr("W8-006", "boundary_rationale", old6, new6))
f_sig6 = add("W8-006", "observed_substrate_signals", "DEFECT", "row", ev_person[:2] + ["The signal 'change of person at 18:9' repeats the claim of finding %s." % f_per6],
    listcorr("W8-006", "observed_substrate_signals", "change of person at 18:9", "change of person at 18:9", "new subject at 18:9"))
f_den6 = add("W8-006", "device_notes", "CONCERN", "wording",
    ["t3_ruling_t3b.json writer_brief_bindings: 'write a denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent''. The row writes 'pmarks_Rev.json records no SBLGNT sign anywhere in this row'. The fact is right (no sbl_variant_sites key in 18:9-18:10, s4_measure.py) and check_marks.py is GREEN; only the form differs."],
    strcorr("W8-006", "device_notes", "records no SBLGNT sign anywhere in this row", "records no SBL sign anywhere in this row"))
st15, st17 = T("rp", "18.15", "στησονται"), T("rp", "18.17", "εστησαν")
f_seam7 = add("W8-007", "strongest_rejected_alternative", "CONCERN", "row",
    ["Rev_rp.txt Rev.18.16 ends {rp|18.16|και λιθω τιμιω και μαργαριταις} and Rev.18.17 opens with a subordinate clause, {rp|18.17|οτι μια ωρα ηρημωθη ο τοσουτος πλουτος}, which completes the cry of 18:16; the next sentence starts inside the verse at {rp|18.17|και πας κυβερνητης}. The seam 18:16/18:17 therefore cuts a dependent clause from its cry: the Greek tells against the seam at the verse line. The row discloses the straddle.",
     "The other two laments keep the one-hour clause in the refrain verse: {rp|18.10|οτι μια ωρα ηλθεν η κρισις σου} at 18:10 and {rp|18.19|οτι μια ωρα ηρημωθη} at 18:19 (s4_measure.py: the phrase stands at 18:10, 18:17, 18:19).",
     "The row rejects the rival 18:11-18:17 because the verse's 'larger part' belongs to the third group; that is a reason of length (rule 14). A Greek signal for the new start inside 18:17 that the row does not cite: the group verb is future at 18:15, {rp|18.15|στησονται} (extract row %s, %s), and aorist at 18:17, {rp|18.17|εστησαν} (extract row %s, %s), tier REPORTED." % (st15, PC(st15), st17, PC(st17))],
    None, "The remedy would move a span end from 18:16 to 18:17 (and W8-008's start to 18:18) or keep the disclosed straddle; either way a sentence is cut, and that choice is the BOSS's.")
kr = lem["G2919"]["book_occurrences"]["rp"]
assert kr["count"] == 9 and "Rev.18.8" in kr["refs"]
ik = [T("rp", "18.20", "εκρινεν"), T("rp", "19.2", "εκρινεν"), T("rp", "18.8", "κρινας")]
f_krin = add("W8-008", "strongest_rejected_alternative", "DEFECT", "byte",
    ["s4_measure.py, skeleton sweep of Rev_rp.txt: the form {rp|18.20|εκρινεν} stands in two verses, 18:20 and 19:2; the verb's stem stands as a whole word in six verses, 6:10, 16:5, 18:8, 18:20, 19:2, 19:11.",
     "Word-study extract lemma row G2919, book_occurrences (tier MEASURED): rp count %d, refs %s. The verb of judging of 18:20 therefore stands in nine verses, not two; at 18:8 it is {rp|18.8|ο κρινας αυτην} (extract row %s, %s), inside the voice of 18:4-18:8." % (kr["count"], ", ".join(x.replace("Rev.", "").replace(".", ":") for x in kr["refs"]), ik[2], PC(ik[2])),
     "The row says m_w8.py 'counts the verb of judging of 18:20 in two verses, 18:20 and 19:2, which ties 18:20 forward'. Only the one form has that count (W8-010 says 'that verb form' of the same sweep). As written the count hides the same verb at 18:8, which ties 18:20 back to the voice of 18:4, the rival the sentence is weighing."],
    strcorr("W8-008", "strongest_rejected_alternative", "counts the verb of judging of 18:20 in two verses, 18:20 and 19:2, which ties 18:20 forward to the acclamation (MEASURED)",
            "counts the form of the verb of judging printed at 18:20 in two verses, 18:20 and 19:2, which ties 18:20 forward to the acclamation, while other forms of that verb stand in seven more verses of the book, 18:8 among them (MEASURED)"))
f_p8 = pil("W8-008", "18.21", cl("W8-008", "boundary_rationale", "RP pilcrow at 18:21, the verse after this row, per pmarks_Rev.json (EXTRACTED)."))
neg = [T("rp", "18.22", "ακουσθη", 0), T("rp", "18.22", "ευρεθη"), T("rp", "18.22", "ακουσθη", 1), T("rp", "18.23", "φανη"), T("rp", "18.23", "ακουσθη"), T("rp", "18.21", "ευρεθη")]
negs = [T("sbl", "18.22", "ακουσθη", 0), T("sbl", "18.22", "ευρεθη"), T("sbl", "18.22", "ακουσθη", 1), T("sbl", "18.23", "ακουσθη"), T("sbl", "18.21", "ευρεθη")]
assert all(re.fullmatch(r"V-2?A[AP]S-3S", PC(x)) for x in neg), [PC(x) for x in neg]
ev_neg = ["Rev_rp.txt Rev.18.22: {rp|18.22|ου μη ακουσθη εν σοι ετι}; the verbs after the double negative in 18:21-18:23 are, in the word-study extract (tier REPORTED, src A:REV.csv): " + "; ".join("%s %s" % (x, PC(x)) for x in neg) + ". Every one is an aorist subjunctive; none is a future.",
          "The SBLGNT twins carry the same mood and tense in MorphGNT's code (tier REPORTED, src B:87-Re-morphgnt.txt): " + "; ".join("%s %s" % (x, PC(x)) for x in negs) + ".",
          "The row calls them 'negated futures' (boundary_rationale), 'the repeated negated future' (refs entry at rp:Rev.18.22) and a 'negated-future series' (observed_substrate_signals). As a tense label that conflicts with the layer; rule 13 quotes RP's grammar as printed."]
f_n1 = add("W8-009", "boundary_rationale", "DEFECT", "wording", ev_neg, strcorr("W8-009", "boundary_rationale", "heaps up negated futures with the phrase", "heaps up negated subjunctives with the phrase"))
f_n2 = add("W8-009", "boundary_evidence_refs", "DEFECT", "wording", ev_neg[:2] + ["Same label as finding %s, in the refs entry at rp:Rev.18.22." % f_n1], listcorr("W8-009", "boundary_evidence_refs", "the repeated negated future", "the repeated negated future (INFERRED)", "the repeated negated subjunctive (INFERRED)"))
f_n3 = add("W8-009", "observed_substrate_signals", "DEFECT", "wording", ev_neg[:2] + ["Same label as finding %s, in the signal list." % f_n1], listcorr("W8-009", "observed_substrate_signals", "negated-future series", "negated-future series 18:21-18:23", "negated-subjunctive series 18:21-18:23"))
f_p9 = pil("W8-009", "18.21", cl("W8-009", "boundary_rationale", "RP pilcrow at 18:21 in pmarks_Rev.json (EXTRACTED)."))
d_rp, d_sbl, e_rp, e_sbl = T("rp", "19.3", "δευτερον"), T("sbl", "19.3", "δευτερον"), T("rp", "19.3", "ειρηκεν"), T("sbl", "19.3", "ειρηκαν")
f_deu = add("W8-010", "device_notes", "CONCERN", "row",
    ["Word-study extract: %s parse_code %s (tier REPORTED, src A:REV.csv) and its twin %s parse_code %s (tier REPORTED, src B:87-Re-morphgnt.txt). The two editions parse the identical form {rp|19.3|δευτερον} differently, an adverb against an accusative neuter singular adjective; I cite both, they disagree, and I choose neither (LAYER RULES; listed in end_review)." % (d_rp, PC(d_rp), d_sbl, PC(d_sbl)),
     "Neither parsing is a nominative, and the verb is singular in RP, {rp|19.3|ειρηκεν} (%s, %s), and plural in SBLGNT, {sbl|19.3|ειρηκαν} (%s, %s). The WEB's 'A second said' (web:Rev.19.3, found by rev_lib.web_quote_found) makes the word a subject. The row quotes the WEB and says 'whether a second voice or a second saying is meant stays open (INFERRED)' without giving the number of either verb or the form of the word; the layer now reports both, and neither parsing supports a new speaker as subject. rev_web_departures.v1.json does not list 19:3." % (e_rp, PC(e_rp), e_sbl, PC(e_sbl))],
    None, "The fix is new prose that reports the two parsings and the two verb numbers and may route 19:3 to the departures list; which wording stands, and whether the parse disagreement goes to end review first, is the BOSS's ruling.")
h6 = T("rp", "19.6", "ημων")
f_hm = add("W8-011", "boundary_rationale", "CONCERN", "byte",
    ["s4_measure.py, word sweep of 19:1-19:8 for the pronoun {rp|19.6|ημων}: Rev_rp.txt 19:1, 19:5, 19:6; Rev_sbl.txt 19:1, 19:5 only. SBLGNT's 19:6 reads {sbl|19.6|κυριος ο θεος ο παντοκρατωρ} with a sign on the word where RP has the pronoun ({rp|19.6|κυριος ο θεος ημων ο παντοκρατωρ}); extract row %s has no twin (twin: %s)." % (h6, json.dumps(words[h6].get("twin"), ensure_ascii=False)[:60]),
     "The row gives the three-verse count as MEASURED 'within 19:1-19:8' and names no witness. 19:6 is a sign verse and a difference verse (pmarks_Rev.json), and the count rests on the very word at the sign; section 8 rule 10 asks for SBLGNT's wording there."],
    strcorr("W8-011", "boundary_rationale", "at 19:1, 19:5 and 19:6 within 19:1-19:8 (MEASURED)", "at 19:1, 19:5 and 19:6 within 19:1-19:8 in RP, and at 19:1 and 19:5 alone in SBLGNT, which prints a sign at that place in 19:6 (MEASURED)"))
f_p12 = pil("W8-012", "19.11", cl("W8-012", "boundary_rationale", "RP pilcrow at 19:11 per pmarks_Rev.json, the verse after this row (EXTRACTED)."))

# ---------- C7 / C11 lexicon scan (my own)
BAN = ["sequel", "flashback", "recapitulat", "parallel account", "cycle restart", "preterist", "historicist", "futurist", "idealist", "millennial", "Rome", "papacy", "Daniel", "Ezekiel", "Isaiah", "Jeremiah", "Septuagint"]
banhits = [(r["decision_id"], b) for r in rows for f, s in strings(r) for b in BAN if b.lower() in s.lower()]

# ---------- per-row checks
def checks(rid, s4, s5said, s6, s7, s8):
    r = R[rid]
    return [{"step": "1 Splices", "result": S1(rid)}, {"step": "2 Witness differences", "result": step2(r)},
            {"step": "3 Numbering and the standing clause", "result": step3(r)}, {"step": "4 The seam in Greek, from both sides", "result": tx(s4)},
            {"step": "5 Marks in both directions", "result": step5(r, s5said)}, {"step": "6 The versional face", "result": tx(s6)},
            {"step": "7 Tiers on Greek claims", "result": tx(s7)}, {"step": "8 Layer re-check", "result": tx(s8)}]
ITEMS = []
def item(rid, ch, lr): ITEMS.append({"row_id": rid, "checks": ch, "layer_recheck": lr})
P_ = lambda i: "%s %s" % (i, PC(i))

a = [T("rp", "17.6", "ειδον"), T("sbl", "17.6", "ειδον"), T("rp", "17.3", "ειδον"), T("rp", "17.6", "εθαυμασα")]
st = [T("rp", "17.1", "πορνης"), T("rp", "17.2", "επορνευσαν"), T("rp", "17.2", "πορνειας"), T("rp", "17.4", "πορνειας"), T("rp", "17.5", "πορνων")]
item("W8-001", checks("W8-001",
    "Onset: 16:21 closes on a causal clause, {rp|16.21|οτι μεγαλη εστιν η πληγη αυτης σφοδρα}; 17:1 opens with the connective and an aorist with a new subject, {rp|17.1|και ηλθεν εις εκ των επτα αγγελων}, a speech formula, {rp|17.1|και ελαλησεν μετ εμου λεγων}, and the invitation {rp|17.1|δευρο δειξω σοι}: the Greek bears the onset. Close: 17:6 ends {rp|17.6|και εθαυμασα ιδων αυτην θαυμα μεγα}; 17:7 opens {rp|17.7|και ειπεν μοι ο αγγελος} with a named subject, and its question repeats the verb of 17:6 in the second person, {rp|17.7|δια τι εθαυμασας}. The formula bears the turn; the repeated verb ties the two sides, which the row says. Verdict: bears at both edges.",
    "The row says 'No RP pilcrow at 17:7' (true) and is silent on 17:1, a chapter's first verse, from which rule 9 draws nothing. SBLGNT sign verses 17:1, 17:3, 17:4, 17:6 equal the row's list.",
    DEP + "The row quotes no WEB words and argues from RP at 17:1-17:7.",
    "The person label at 17:3-17:6 carries INFERRED; the device hits carry EXTRACTED and equal citation_sweep_constants (DEURO_DEIXO 17:1, EN_PNEUMATI 17:3, VISION 17:3 and 17:6); the stem count carries MEASURED and s4_measure.py finds the stem in RP at 17:1, 17:2 (twice), 17:4, 17:5 inside the span (also 17:15, 17:16 outside it; the row claims no 'only'). No tier word is stronger than its evidence.",
    "3 claims re-checked, all HOLDS: the seeing verb of 17:6 is %s (twin %s); the first-person narration of 17:3-17:6 rests on %s, %s, %s; the harlot stem covers three lexeme keys of the layer (G4204 at 17:1 and 17:5, G4203 at 17:2, G4202 at 17:2 and 17:4), which the row calls a stem and not one lemma." % (P_(a[0]), P_(a[1]), P_(a[2]), P_(a[0]), P_(a[3]))),
    [LR("W8-001", "boundary_rationale", cl("W8-001", "boundary_rationale", "The seeing verb returns at 17:6 with", "(rp:Rev.17.6)"), a[:2], [], "HOLDS"),
     LR("W8-001", "device_notes", cl("W8-001", "device_notes", "the seer narrates 17:3-17:6 in the first person (INFERRED)"), [a[2], a[0], a[3]], [], "HOLDS"),
     LR("W8-001", "strongest_rejected_alternative", cl("W8-001", "strongest_rejected_alternative", "m_w8.py finds the stem of the harlot word at 17:1, 17:2, 17:4 and 17:5"), st, [lemrow("G4204", "book_occurrences"), lemrow("G4203", "book_occurrences"), lemrow("G4202", "book_occurrences")], "HOLDS", None, "strongs")])

b = [T("rp", "17.8", "ειδες"), T("sbl", "17.8", "ειδες"), T("sbl", "17.10", "επεσαν"), T("rp", "17.10", "επεσον")]
item("W8-002", checks("W8-002",
    "Onset: {rp|17.7|και ειπεν μοι ο αγγελος}, an aorist with a named subject after the first-person {rp|17.6|και εθαυμασα}: bears. Close: 17:14 ends {rp|17.14|κλητοι και εκλεκτοι και πιστοι}; 17:15 opens {rp|17.15|και λεγει μοι}, a present-tense formula with no named subject, then {rp|17.15|τα υδατα α ειδες}, the same second-person relative clause as at 17:8 and 17:12. The Greek gives a renewed formula and no change of speaker, person or scene. Verdict: neutral; the row says the close is weak and is medium_low (finding %s on the length sentence)." % f_len2,
    "The row says 'no RP pilcrow at 17:7, 17:9 or 17:15' (true; 17:9 is a WEB paragraph start only and the row does not call it an RP mark). Sign verses 17:8, 17:9, 17:10, 17:11, 17:13 equal the row's list; 17:12 differs from SBLGNT without a sign and the row quotes nothing there.",
    DEP + "The row quotes no WEB words. At the 17:9/17:10 verse line it quotes RP {rp|17.10|και βασιλεις εισιν επτα} and discloses SBLGNT's {sbl|17.9|και βασιλεις επτα εισιν} at the end of sbl 17:9, both collated.",
    "The verse-line claim carries MEASURED and is true of the bytes (the three words stand in RP 17:10 and, in another order and inside a signed span, at the end of SBLGNT 17:9); the two guidance sentences carry REPORTED; grammar readings carry INFERRED. The denial 'no further seeing in that stretch' carries INFERRED and is true (citation_sweep_constants VISION_PAIRS has no verse in 17:7-17:14).",
    "2 claims re-checked, both HOLDS: the relative clause's verb is %s (twin %s); SBLGNT's verb at 17:10 is %s and RP's is %s, two spellings with the same person and number in both parsings, so the row's 'a verb form RP's 17:10 does not print' is a claim about bytes and stands." % (P_(b[0]), P_(b[1]), P_(b[2]), P_(b[3]))),
    [LR("W8-002", "boundary_rationale", cl("W8-002", "boundary_rationale", "the verb of its relative clause,", "(rp:Rev.17.8)"), b[:2], [], "HOLDS"),
     LR("W8-002", "device_notes", cl("W8-002", "device_notes", "a verb form RP's 17:10 does not print"), b[2:], [], "HOLDS")])

c = [T("rp", "17.17", "τελεσθωσιν"), T("sbl", "17.17", "τελεσθησονται"), T("rp", "18.1", "ειδον"), T("rp", "17.18", "ειδες")]
ful = any("fulfil" in e.get("text", "").lower() for name in ("tbesg", "abbott_smith") for e in lem["G5055"]["lexicon"].get(name, []))
item("W8-003", checks("W8-003",
    "Onset 17:14/17:15: {rp|17.15|και λεγει μοι}, a renewed present-tense formula, same speaker: neutral (as W8-002's close). Close: 17:18 ends {rp|17.18|επι των βασιλεων της γης}; 18:1 opens with no connective, {rp|18.1|μετα ταυτα ειδον αλλον αγγελον}, a first-person aorist after the second-person {rp|17.18|ην ειδες}: bears.",
    "The row says no RP pilcrow at 17:15 (true); 18:1 is a chapter's first verse. Sign verses 17:16, 17:17 equal the row's list.",
    DEP + "The row quotes no WEB words; at 17:17 it sets RP {rp|17.17|αχρι τελεσθωσιν οι λογοι του θεου} beside SBLGNT {sbl|17.17|αχρι τελεσθησονται οι λογοι του θεου} with the sign kept.",
    "The formula count carries MEASURED and is RP's alone (finding %s); the 17:17 readings carry EXTRACTED and collate; 'one verb form' carries INFERRED." % f_form,
    "2 claims re-checked, both HOLDS: at 17:17 RP has %s and SBLGNT %s, one lexeme (G5055) in two forms; the lexicon text of G5055 (tier REPORTED) %s the sense 'fulfil' for the row's 'verb of fulfilment'. The first-person verb of 18:1 is %s after the second-person %s." % (P_(c[0]), P_(c[1]), "carries" if ful else "glosses the verb 'to finish' and my scan did not find", P_(c[2]), P_(c[3]))),
    [LR("W8-003", "device_notes", cl("W8-003", "device_notes", "The two differ in one verb form, the verb of fulfilment (INFERRED)"), c[:2], [lemrow("G5055", "tbesg")], "HOLDS"),
     LR("W8-003", "boundary_rationale", cl("W8-003", "boundary_rationale", "a narrative verb in the first person after the second-person speech (INFERRED)"), c[2:], [], "HOLDS")])

d = [T("rp", "18.4", "ηκουσα"), T("rp", "18.3", "οτι"), T("rp", "18.2", "επεσεν"), T("sbl", "18.2", "επεσεν", 0), T("sbl", "18.2", "επεσεν", 1)]
item("W8-004", checks("W8-004",
    "Onset: {rp|18.1|μετα ταυτα ειδον αλλον αγγελον καταβαινοντα εκ του ουρανου}: bears (as W8-003's close; a parent seam). Close: 18:3 ends {rp|18.3|εκ της δυναμεως του στρηνους αυτης επλουτησαν}; 18:4 opens {rp|18.4|και ηκουσα αλλην φωνην εκ του ουρανου λεγουσαν}, a first-person aorist of hearing with {rp|18.4|αλλην} marking a different voice: bears.",
    "The row discloses the RP pilcrow at 18:4, the verse after it, and says it stands 'beside that turn'; its rival sentence calls the same mark 'a paragraph mark' without a type (finding %s). Sign verses 18:2, 18:3 equal the row's list." % f_pm4,
    DEP + "The row's WEB slice 'Fallen, fallen is Babylon the great' is found at web:Rev.18.2; RP prints the verb once ({rp|18.2|επεσεν βαβυλων η μεγαλη}) and SBLGNT twice, the second at a sign ({sbl|18.2|επεσεν επεσεν βαβυλων η μεγαλη}); the row discloses all three and argues nothing from the doubling.",
    "The verb count carries MEASURED and s4_measure.py agrees (RP once, SBLGNT twice at 18:2); device hits carry EXTRACTED and equal citation_sweep_constants (VISION_META_TAUTA 18:1, VISION 18:1, AUDITION 18:4).",
    "3 claims re-checked, all HOLDS: the first-person verb at 18:4 is %s; the conjunction at the head of 18:3 is %s, whose TBESG entries give both 'that' and 'since', so the causal reading is the row's (INFERRED) and the layer does not choose; the fall verb is %s in RP and %s, %s in SBLGNT." % (P_(d[0]), P_(d[1]), P_(d[2]), P_(d[3]), P_(d[4]))),
    [LR("W8-004", "boundary_rationale", cl("W8-004", "boundary_rationale", "18:4 brings a narrative verb in the first person"), [d[0]], [], "HOLDS"),
     LR("W8-004", "boundary_rationale", cl("W8-004", "boundary_rationale", "18:3 gives the cause with"), [d[1]], [lemrow("G3754", "tbesg")], "HOLDS"),
     LR("W8-004", "device_notes", cl("W8-004", "device_notes", "m_w8.py counts the verb once in RP and twice in SBLGNT (MEASURED)"), d[2:], [], "HOLDS")])

e = [T("sbl", "18.4", "εξελθατε"), T("rp", "18.4", "εξελθε"), T("rp", "18.4", "ηκουσα"), T("rp", "18.6", "αποδοτε")]
item("W8-005", checks("W8-005",
    "Onset: {rp|18.4|και ηκουσα αλλην φωνην εκ του ουρανου λεγουσαν}: bears. Close: 18:8 ends {rp|18.8|οτι ισχυρος κυριος ο θεος ο κρινας αυτην}; 18:9 opens {rp|18.9|και κλαυσουσιν και κοψονται επ αυτην οι βασιλεις της γης}: the connective, future verbs, a new subject and no speech formula. 18:8's own verbs are third-person futures ({rp|18.8|ηξουσιν} and {rp|18.8|κατακαυθησεται}), so tense and person run on and only the subject is new. Verdict: neutral; the row is medium_low and says no formula stands at 18:9. Inside the row, the change of addressee it reads at 18:6 has no signal of number: 18:4 already has second-person plurals after RP's singular imperative, and 18:6 is %s." % P_(e[3]),
    "The row discloses the RP pilcrow on its first verse, 18:4, and draws no conclusion from it (finding %s); it says 'no RP pilcrow at 18:9' (true). Sign verses 18:4, 18:6 equal the row's list." % f_p5,
    DEP + "At 18:4 RP's imperative is singular and SBLGNT's plural; the WEB's 'Come out of her, my people' shows no number. The row quotes RP {rp|18.4|εξελθε εξ αυτης ο λαος μου}, discloses SBLGNT {sbl|18.4|εξελθατε ο λαος μου εξ αυτης} and argues from the Greek. Its WEB quotation-mark count is right (s4_measure.py: an opening mark at 18:4, no closing mark in 18:4-18:19, 18:20 reopens and closes) and the row calls that punctuation an editor's reading.",
    "The quotation-mark claim carries MEASURED and holds; the mood and number label for SBLGNT's form carries INFERRED, below the layer's REPORTED; 'third-person turn at 18:9' in the signal list overstates the bytes (finding %s)." % f_sig5,
    "3 claims re-checked: SBLGNT's form is %s (MorphGNT writes the imperative D), RP's is %s, two forms, so no parse disagreement of one form: HOLDS. The first-person hearing is %s: HOLDS. '18:9 turns to a group in the third person' HOLDS as to the person of %s, but 18:8 is third person already (findings %s, %s)." % (P_(e[0]), P_(e[1]), P_(e[2]), P_(i9[0]), f_sig5, f_per6)),
    [LR("W8-005", "device_notes", cl("W8-005", "device_notes", "The SBLGNT form is a plural imperative with the words in another order (INFERRED)"), e[:2], [], "HOLDS"),
     LR("W8-005", "boundary_rationale", cl("W8-005", "boundary_rationale", "18:4 opens with a first-person hearing"), [e[2]], [], "HOLDS"),
     LR("W8-005", "boundary_rationale", cl("W8-005", "boundary_rationale", "18:9 turns to a group in the third person"), i9 + i8[:2], [], "HOLDS", f_sig5)])

g = [T("rp", "18.11", "κλαυσουσιν"), T("rp", "18.11", "πενθησουσιν"), T("sbl", "18.11", "κλαιουσιν"), T("sbl", "18.11", "πενθουσιν")]
item("W8-006", checks("W8-006",
    "Onset: 18:8 ends {rp|18.8|οτι ισχυρος κυριος ο θεος ο κρινας αυτην}, in a verse of third-person futures; 18:9 opens {rp|18.9|και κλαυσουσιν και κοψονται επ αυτην οι βασιλεις της γης} with third-person futures and a new subject. There is no change of person at this seam and no second-person form in 18:8; the row claims both (findings %s, %s). The Greek offers a new subject only: neutral. Close: 18:10 ends {rp|18.10|οτι μια ωρα ηλθεν η κρισις σου}; 18:11 opens {rp|18.11|και οι εμποροι της γης κλαυσουσιν και πενθησουσιν}, a new subject, future in RP and present in SBLGNT ({sbl|18.11|κλαιουσιν και πενθουσιν}, disclosed): bears a seam between groups in both witnesses." % (f_per6, f_sig6),
    "The row says 'no RP pilcrow at 18:9 or 18:11' (true) and that no SBLGNT sign stands in the row (true: no sbl_variant_sites key at 18:9 or 18:10; the denial's form is finding %s)." % f_den6,
    DEP + "The row quotes no WEB words; at 18:11, the verse after it, it sets RP beside SBLGNT's signed span.",
    "The one-hour count carries MEASURED and holds (s4_measure.py: 18:10, 18:17, 18:19 in the chapter and in the book); WOE at 18:10 carries EXTRACTED and equals WOE_PAIRS; the two person claims carry INFERRED and are contradicted by the layer's REPORTED parses.",
    "3 claims re-checked, all CONFLICTS (findings %s, %s): the layer gives 18:8's finite verbs as %s and %s and no second-person token in the verse, and 18:9's as %s and %s." % (f_per6, f_sig6, P_(i8[0]), P_(i8[1]), P_(i9[0]), P_(i9[1]))),
    [LR("W8-006", "boundary_rationale", cl("W8-006", "boundary_rationale", "addressed in the second person (INFERRED)"), i8, [], "CONFLICTS", f_per6),
     LR("W8-006", "boundary_rationale", cl("W8-006", "boundary_rationale", "a change of person (INFERRED)"), i8[:2] + i9, [], "CONFLICTS", f_per6),
     LR("W8-006", "observed_substrate_signals", R["W8-006"]["observed_substrate_signals"][entry_idx("W8-006", "observed_substrate_signals", "change of person at 18:9")], i8[:2] + i9, [], "CONFLICTS", f_sig6)])

p14 = [T("rp", "18.14", "σου", 0), T("rp", "18.14", "σου", 1), T("rp", "18.14", "σου", 2)]
item("W8-007", checks("W8-007",
    "Onset: {rp|18.11|και οι εμποροι της γης κλαυσουσιν και πενθησουσιν}, a new subject after the kings' cry: bears (both witnesses). Close: 18:16 ends {rp|18.16|και λιθω τιμιω και μαργαριταις} and 18:17 opens with a subordinate clause, {rp|18.17|οτι μια ωρα ηρημωθη ο τοσουτος πλουτος}, that completes the cry; the next sentence starts inside 18:17 at {rp|18.17|και πας κυβερνητης}. The Greek tells against a seam at the verse line 18:16/18:17; the row discloses the straddle (finding %s)." % f_seam7,
    "The row says no RP pilcrow at 18:11 or 18:17 (true). Sign verses 18:11, 18:12, 18:13, 18:14, 18:16 equal the row's list.",
    DEP + "At 18:11 the WEB reads 'weep and mourn', a present, with SBLGNT's {sbl|18.11|κλαιουσιν και πενθουσιν} and against RP's futures; the row says so, quotes RP and argues from the Greek. The departure is one of tense, outside the list's three classes.",
    "The pronoun count carries MEASURED and holds (s4_measure.py: three in RP 18:14); the tense label carries INFERRED, below the layer's REPORTED; WOE at 18:16 carries EXTRACTED and equals WOE_PAIRS.",
    "2 claims re-checked, both HOLDS: RP %s, %s against SBLGNT %s, %s (different forms, future against present); the three pronouns are %s, %s, %s." % (P_(g[0]), P_(g[1]), P_(g[2]), P_(g[3]), P_(p14[0]), P_(p14[1]), P_(p14[2]))),
    [LR("W8-007", "device_notes", cl("W8-007", "device_notes", "The pair differs in tense, present against future"), g, [], "HOLDS"),
     LR("W8-007", "boundary_rationale", cl("W8-007", "boundary_rationale", "m_w8.py counts three second-person singular pronouns in that verse (MEASURED)"), p14, [], "HOLDS")])

h = [T("rp", "18.20", "ευφραινου"), T("rp", "18.20", "ουρανε"), T("sbl", "18.20", "ευφραινου"), T("sbl", "18.20", "ουρανε")]
item("W8-008", checks("W8-008",
    "Onset: 18:17 opens mid-sentence with {rp|18.17|οτι μια ωρα ηρημωθη ο τοσουτος πλουτος}, the end of the cry of 18:16: the Greek tells against the verse-line seam, and the row says so. Inside the verse the new group starts at {rp|18.17|και πας κυβερνητης}, and the group verb turns from the future of 18:15 (%s) to an aorist (%s), a signal the row does not cite. Close: 18:20 ends {rp|18.20|οτι εκρινεν ο θεος το κριμα υμων εξ αυτης}; 18:21 opens {rp|18.21|και ηρεν εις αγγελος ισχυρος λιθον}, an aorist with a new subject: bears. Inside, 18:19/18:20 has an imperative and a vocative, {rp|18.20|ευφραινου επ αυτη ουρανε}, and no speech formula, as the row says." % (P_(st15), P_(st17)),
    "The row says no RP pilcrow at 18:17 (true) and discloses the RP pilcrow at 18:21, the verse after it, without a conclusion (finding %s). Sign verses 18:18, 18:19 equal the row's list." % f_p8,
    DEP + "The row quotes no WEB words and leaves the speaker of 18:20 unnamed.",
    "The one-hour count carries MEASURED and holds; the count of 'the verb of judging' carries MEASURED and is true only of one form (finding %s); WOE at 18:19 carries EXTRACTED and equals WOE_PAIRS." % f_krin,
    "2 claims re-checked: the count of the verb of judging CONFLICTS with lemma row G2919 (9 verses in RP, finding %s); the change of addressee at 18:20 HOLDS, on %s and %s, with the twins %s and %s giving the same vocative singular masculine." % (f_krin, P_(h[0]), P_(h[1]), P_(h[2]), P_(h[3]))),
    [LR("W8-008", "strongest_rejected_alternative", cl("W8-008", "strongest_rejected_alternative", "counts the verb of judging of 18:20 in two verses, 18:20 and 19:2"), ik, [lemrow("G2919", "book_occurrences")], "CONFLICTS", f_krin),
     LR("W8-008", "boundary_rationale", cl("W8-008", "boundary_rationale", "with a change of addressee"), h, [], "HOLDS")])

j = [T("rp", "18.22", "σοι", 0), T("rp", "18.24", "αυτη"), T("rp", "18.24", "αιματα"), T("sbl", "18.24", "αιμα")]
item("W8-009", checks("W8-009",
    "Onset: 18:20 ends {rp|18.20|οτι εκρινεν ο θεος το κριμα υμων εξ αυτης}; 18:21 opens {rp|18.21|και ηρεν εις αγγελος ισχυρος λιθον}, an aorist with a new subject, then {rp|18.21|και εβαλεν εις την θαλασσαν λεγων}: bears. Close: 18:24 opens {rp|18.24|και εν αυτη} with a third-person pronoun after the second-person pronouns of 18:22-18:23 ({rp|18.23|οι εμποροι σου}), and 19:1 opens with no connective, {rp|19.1|μετα ταυτα ηκουσα}: bears at 18:24/19:1. The row names both possible endings of the saying (18:23/18:24, 18:24/19:1) with the signal for each, as rule 6 requires of this place.",
    "The row discloses the RP pilcrow on its first verse, 18:21, without a conclusion (finding %s); 19:1 is a chapter's first verse. Sign verses 18:21, 18:24 equal the row's list." % f_p9,
    DEP + "The row quotes no WEB words; at 18:24 it sets RP {rp|18.24|και εν αυτη αιματα προφητων και αγιων ευρεθη} beside SBLGNT {sbl|18.24|και εν αυτη αιμα προφητων και αγιων ευρεθη} with the sign kept.",
    "The phrase count carries MEASURED and holds (s4_measure.py: three in 18:22, two in 18:23); the number label at 18:24 carries INFERRED, below the layer's REPORTED; the tense label 'negated futures' carries INFERRED and conflicts with the layer (findings %s, %s, %s)." % (f_n1, f_n2, f_n3),
    "5 claims re-checked: the three 'negated future' labels CONFLICT (aorist subjunctives in both parsings; findings %s, %s, %s); the move from second to third person HOLDS (%s against %s); the singular against plural noun HOLDS (%s against %s; both parsings read, case and gender agree, number follows the two forms)." % (f_n1, f_n2, f_n3, P_(j[0]), P_(j[1]), P_(j[3]), P_(j[2]))),
    [LR("W8-009", "boundary_rationale", cl("W8-009", "boundary_rationale", "The saying heaps up negated futures"), neg + negs, [], "CONFLICTS", f_n1),
     LR("W8-009", "boundary_evidence_refs", cl("W8-009", "boundary_evidence_refs", "the repeated negated future (INFERRED)", None, entry_idx("W8-009", "boundary_evidence_refs", "the repeated negated future")), neg[:3] + negs[:3], [], "CONFLICTS", f_n2),
     LR("W8-009", "observed_substrate_signals", R["W8-009"]["observed_substrate_signals"][entry_idx("W8-009", "observed_substrate_signals", "negated-future series")], neg + negs, [], "CONFLICTS", f_n3),
     LR("W8-009", "boundary_rationale", cl("W8-009", "boundary_rationale", "At 18:24 the speech moves from second to third person"), j[:2], [], "HOLDS"),
     LR("W8-009", "device_notes", cl("W8-009", "device_notes", "The difference is a singular noun against a plural one (INFERRED)"), j[2:], [], "HOLDS")])

item("W8-010", checks("W8-010",
    "Onset: 18:24 ends {rp|18.24|και παντων των εσφαγμενων επι της γης}; 19:1 opens with no connective, {rp|19.1|μετα ταυτα ηκουσα ως φωνην μεγαλην οχλου πολλου}, a first-person aorist of hearing: bears (a parent seam). Close: 19:4 ends {rp|19.4|λεγοντες αμην αλληλουια}, a response by another group; 19:5 opens {rp|19.5|και φωνη απο του θρονου εξηλθεν λεγουσα}, a new subject with an aorist: bears, and the row names the amen as its closing signal.",
    "19:1 is a chapter's first verse; the row says no RP pilcrow at 19:5 (true). Sign verses 19:1, 19:2, 19:3, 19:4 equal the row's list.",
    DEP + "The row's WEB slice 'A second said' is found at web:Rev.19.3. RP reads {rp|19.3|και δευτερον ειρηκεν} with a singular verb, SBLGNT {sbl|19.3|και δευτερον ειρηκαν} with a plural at a sign; the row quotes all three and leaves the sense open, but gives neither verb's number (finding %s). The WEB makes the word a subject where neither parsing of it is a nominative: a candidate for the departures list, which does not carry 19:3." % f_deu,
    "The verb-form count carries MEASURED and holds (s4_measure.py: 18:20 and 19:2 in both witnesses); device hits carry EXTRACTED and equal citation_sweep_constants (VISION_META_TAUTA 19:1, ALLELUIA 19:1, 19:3, 19:4, AMEN 19:4, DOXOLOGY 19:3).",
    "2 claims re-checked: 'that verb form' HOLDS (%s and %s, one form; the lexeme stands in 9 verses and the row says form); the open sense at 19:3 is not contradicted, but the two editions parse the identical word differently (%s against %s), which I cite without choosing and list in end_review (finding %s)." % (P_(ik[0]), P_(ik[1]), P_(d_rp), P_(d_sbl), f_deu)),
    [LR("W8-010", "boundary_rationale", cl("W8-010", "boundary_rationale", "counts that verb form in two verses, 18:20 and 19:2 (MEASURED)"), ik[:2], [lemrow("G2919", "book_occurrences")], "HOLDS"),
     LR("W8-010", "device_notes", cl("W8-010", "device_notes", "whether a second voice or a second saying is meant stays open (INFERRED)"), [d_rp, d_sbl, e_rp, e_sbl], [lemrow("G1208", "tbesg")], "HOLDS", f_deu)])

m = [T("rp", "19.5", "εξηλθεν"), T("rp", "19.5", "φωνη"), T("rp", "19.1", "ημων"), T("rp", "19.5", "ημων"), h6, T("rp", "19.9", "λεγει", 0)]
item("W8-011", checks("W8-011",
    "Onset: 19:4 ends {rp|19.4|λεγοντες αμην αλληλουια}; 19:5 opens {rp|19.5|και φωνη απο του θρονου εξηλθεν λεγουσα}, a new subject with an aorist and a speech-introducing participle in the row's first verse: bears. Close: 19:8 ends {rp|19.8|το γαρ βυσσινον τα δικαιωματα των αγιων εστιν}; 19:9 opens {rp|19.9|και λεγει μοι γραψον}, a present-tense formula with no named subject and a new addressee: bears moderately. Inside, at 19:7/19:8, {rp|19.8|και εδοθη αυτη} carries on the third-person aorists of 19:7 and no Greek signal ends the speech there; the WEB's closing mark at the end of 19:7 is the only marker, and the row treats it as no evidence and names both endings.",
    "The row says no RP pilcrow at 19:5 or 19:9 (true). Sign verses 19:5, 19:6, 19:7, 19:8 equal the row's list.",
    DEP + "The row quotes no WEB words; its claim that the WEB closes its quotation at the end of 19:7 holds (s4_measure.py). At 19:5 it sets RP {rp|19.5|αινειτε τον θεον ημων} beside SBLGNT {sbl|19.5|αινειτε τω θεω ημων} with the signs kept and corrects nothing.",
    "The possessive count carries MEASURED and is RP's alone; SBLGNT has no such word at 19:6, a sign site (finding %s). Device hits carry EXTRACTED and equal citation_sweep_constants (AUDITION 19:6, ALLELUIA 19:6, KAI_EDOTHE 19:8, PANTOKRATOR_TITLE in the SBLGNT-only set at 19:6)." % f_hm,
    "3 claims re-checked, all HOLDS on RP: the new subject and verb at 19:5 are %s and %s; the possessives are %s, %s, %s (the last has no SBLGNT twin; finding %s); the verb of speaking at 19:9 is %s." % (P_(m[1]), P_(m[0]), P_(m[2]), P_(m[3]), P_(m[4]), f_hm, P_(m[5]))),
    [LR("W8-011", "boundary_rationale", cl("W8-011", "boundary_rationale", "19:5 opens with a narrative verb and a new subject"), m[:2], [], "HOLDS"),
     LR("W8-011", "boundary_rationale", cl("W8-011", "boundary_rationale", "m_w8.py finds the first-person plural possessive at 19:1, 19:5 and 19:6"), m[2:5], [], "HOLDS", f_hm),
     LR("W8-011", "boundary_rationale", cl("W8-011", "boundary_rationale", "a narrative verb of speaking (INFERRED)"), [m[5]], [], "HOLDS")])

n = [T("rp", "19.10", "ειμι"), T("rp", "19.10", "συνδουλος"), T("rp", "19.10", "επεσα"), T("rp", "19.9", "γραψον"), T("sbl", "19.10", "ειμι")]
item("W8-012", checks("W8-012",
    "Onset: 19:8 ends {rp|19.8|το γαρ βυσσινον τα δικαιωματα των αγιων εστιν}; 19:9 opens {rp|19.9|και λεγει μοι γραψον}, a formula with no named subject and the seer as addressee: bears moderately. Close: 19:10 ends {rp|19.10|το πνευμα της προφητειας}; 19:11 opens {rp|19.11|και ειδον τον ουρανον}, a first-person aorist of seeing, with an RP pilcrow: bears. Rule 7: the row names its speaker 'contested (the angel or Jesus)', from the closed list, and quotes its two signals, {rp|19.9|και λεγει μοι γραψον} and {rp|19.10|συνδουλος σου ειμι}, both collated to RP.",
    "The row discloses the RP pilcrow at 19:11, the verse after it, without a conclusion (finding %s). Sign verse 19:10 equals the row's list." % f_p12,
    DEP + "The row quotes no WEB words. The WEB's 'He said to me' at 19:9 supplies a pronoun for RP's subjectless {rp|19.9|και λεγει μοι}; the row argues from RP and leaves the speaker contested.",
    "The four counts carry MEASURED and hold (s4_measure.py: no angel stem in 19:1-19:10 in either witness; the stem at 17:1, 17:7, 18:1, 18:21 in chapters 17 and 18; the command to write in the twelve verses listed, in both witnesses; the refusal with the fellow-servant clause at 19:10 and 22:9, an angel named at 22:8). Device hits carry EXTRACTED and equal citation_sweep_constants (BEATITUDE 19:9, GRAPSON 19:9, VISION 19:11).",
    "3 claims re-checked, all HOLDS: the self-naming is %s with %s (twin %s); the narrated response is %s; the command to write is %s, an imperative in both parsings." % (P_(n[1]), P_(n[0]), P_(n[4]), P_(n[2]), P_(n[3]))),
    [LR("W8-012", "device_notes", cl("W8-012", "device_notes", "the self-naming"), [n[1], n[0], n[4]], [], "HOLDS"),
     LR("W8-012", "boundary_rationale", cl("W8-012", "boundary_rationale", "The seer's response is narrated"), [n[2]], [], "HOLDS"),
     LR("W8-012", "device_notes", cl("W8-012", "device_notes", "counts the command to write in twelve verses"), [n[3]], [], "HOLDS")])

assert [x["row_id"] for x in ITEMS] == [r["decision_id"] for r in rows]
with open(OUT + r"\items.jsonl", "w", encoding="utf-8", newline="\n") as f: pass
for i, it in enumerate(ITEMS):
    rec = {"schema": "m8_review_delta.v1", "reviewer_id": "rev_review_l2_w8_a1", "execution_id": "rev_review_l2_w8_a1#e1", "input_identities": {"W8_rows.jsonl": ROWS_SHA},
           "unit": it, "findings": [x for x in F if x["row_id"] == it["row_id"]], "accepted": False}
    with open(OUT + r"\items.jsonl", "a", encoding="utf-8", newline="\n") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    nxt = ITEMS[i + 1]["row_id"] if i + 1 < len(ITEMS) else "DONE"
    with open(OUT + r"\cursor.json", "w", encoding="utf-8", newline="\n") as f: f.write(json.dumps({"next": nxt, "saved": i + 1}) + "\n")

TARGETS = [
 {"target": "17:1-19:10 Babylon and the 18:9-19 dirge; 19:11-20:15 the seven 'and I saw' visions and the recapitulation question",
  "rows": [r["decision_id"] for r in rows], "follows_disposition": True,
  "evidence": [tx(x) for x in [
    "Parents: W8-001 to W8-003 lie in P29 (17:1-17:18), W8-004 to W8-009 in P30 (18:1-18:24), W8-010 to W8-012 in P31 (19:1-19:10); no row straddles 17:18/18:1 or 18:24/19:1 (check_tiling.py GREEN, _validate_writer_part_rev.py tiling EXACT).",
    "The laments are three dirge rows inside P30, each holding one WOE verse of rev_device_inventory.json WOE_PAIRS: W8-006 18:9-18:10 ({rp|18.10|ουαι ουαι η πολις η μεγαλη}), W8-007 18:11-18:16 ({rp|18.16|ουαι ουαι η πολις η μεγαλη}), W8-008 18:17-18:20 ({rp|18.19|ουαι ουαι η πολις η μεγαλη}). Two qualifications from the Greek: the second cry's closing clause stands in 18:17, past the row's end (finding " + f_seam7 + "), and W8-006's onset warrant claims a change of person the bytes do not show (findings " + f_per6 + ", " + f_sig6 + ").",
    "The kai eidon run from 19:11 belongs to part W9; in W8 it appears only as the verse after W8-012, {rp|19.11|και ειδον τον ουρανον}, which the row cites as VISION. Rule 4 and C7: my scan of every string of the 12 rows for the banned order words and the school and referent names of rules 4 and 5 (list in s7_build.py) found %d hits." % len(banhits)]]},
 {"target": "hymns as unit closers at every candidate seam; the four 'in the Spirit' markers",
  "rows": ["W8-001", "W8-010", "W8-011"], "follows_disposition": True,
  "evidence": [tx(x) for x in [
    "W8-011, the part's one row typed hymn, begins at 19:5, whose own verse holds the speech-introducing form {rp|19.5|εξηλθεν λεγουσα}; it opens no parent (P31 opens at 19:1 with W8-010, typed throne_scene); its end is argued from a signal of rule 6, the change of addressee at {rp|19.9|και λεγει μοι γραψον}, and the row names the second possible ending at 19:7/19:8 (C2 met).",
    "W8-010 holds the acclamations of 19:1-19:4 with their introduction, {rp|19.1|λεγοντων αλληλουια}, and closes on the elders' {rp|19.4|αμην αλληλουια}, a response by another group: the hymn closes the unit and opens none.",
    "The marker of 17:3, {rp|17.3|εν πνευματι} (EN_PNEUMATI_PAIRS 17:3), stands inside W8-001, two verses after the first verse of P29, as an interior warrant; the row rests its onset on 17:1 and makes the marker no layer."]]}]

TOOLS = [
 {"tool": "s1_setup.py (mine)", "args": "none", "rc": 0, "result": "26 of 26 pinned digests matched; rows copied to work\\W8_rows.jsonl; 12 rows, 23 fields, 0 CR bytes"},
 {"tool": "s3_explore.py (mine)", "args": "none", "rc": 0, "result": "mark, device, departure and extract structures read; extract 2925 lines: 1 header, 2609 word rows, 315 lemma rows"},
 {"tool": "s4_measure.py (mine)", "args": "none", "rc": 0, "result": "171 Greek runs in the rows, 171 bound and found, 0 fails; 19 RP quotations not contiguous in SBLGNT, each with an SBLGNT slice in the row; marks, WEB quotes and 14 counts re-measured"},
 {"tool": "run_validator_suite.py", "args": "work\\W8_rows.jsonl", "rc": 0, "result": "hard_status GREEN; dead_members none; triage_flags 175 (universals 5, register 170: governance_tooling 114, staged_file_stem 56); citation_sweep GREEN; greek_normalize_dryrun ok=183 fixed=0 defects=0; web_quotes, refs_mirror, mark_symmetry, ngram7, cap_sweep, role_tokens, placeholders GREEN"},
 {"tool": "check_tiling.py", "args": "work\\W8_rows.jsonl --range Rev.17.1-Rev.19.10", "rc": 0, "result": "GREEN; 52 of 52 verses; 12 decisions; 0 problems"},
 {"tool": "citation_sweep.py", "args": "work\\W8_rows.jsonl", "rc": 0, "result": "GREEN; problems 0; nfd_degraded 0; sbl_sigla_stripped 0; zone_ref_warn 0"},
 {"tool": "check_marks.py", "args": "work\\W8_rows.jsonl", "rc": 0, "result": "GREEN; rows_citing_marks 12; flags 0; warns 0"},
 {"tool": "_validate_writer_part_rev.py", "args": "work\\W8_rows.jsonl --part W8", "rc": 0, "result": "verdict GREEN; tiling EXACT; 12 rows; 52 verses; problems 0; warnings 0"},
 {"tool": "s5_layer.py (mine)", "args": "none", "rc": 0, "result": "token parses read from the extract for the claims re-checked; 1239 twin pairs, 0 with identical form and differing case, gender, number, person or mood; Abbott-Smith keys in the extract: K_AS_STRONG 314, K_AS_LEMMA_UNNUMBERED 2"},
 {"tool": "s6_flags.py (mine)", "args": "none", "rc": 0, "result": "suite flags summarised: 5 universals flags (denials, read one by one), 170 register flags (file and script names the rows must carry under rule 3)"},
 {"tool": "sweep.py", "args": "not run", "rc": None, "result": "not run; every sweep was done by s4_measure.py over rev_lib.load_witnesses()"}]

D = {"attempt_id": "rev_review_l2_w8_a1", "execution_id": "rev_review_l2_w8_a1#e1", "book": "Rev", "lane": "L2", "part": "W8",
     "model_ordered": "Fable (the launch message orders this lane on Fable as a blind CHECKER under OW-42)",
     "rows_file": {"path": "Rev/writer_landed/W8/W8_rows.jsonl", "sha256": ROWS_SHA},
     "rows_reviewed": [r["decision_id"] for r in rows], "findings": F, "rows_checked": ITEMS, "target_answers": TARGETS, "tool_runs": TOOLS,
     "greek_collation": None,
     "end_review": [{"rule": "parse_disagreement", "row_id": "W8-010", "tokens": [d_rp, d_sbl], "layer_rows": [d_rp, d_sbl],
                     "what": "identical form at Rev.19.3 word 1: Byzantine side parse_code %s (REPORTED, A:REV.csv, decoded by C:TEGMC as %s); SBLGNT side parse_code %s (REPORTED, B:87-Re-morphgnt.txt). They disagree in part of speech; neither is chosen." % (PC(d_rp), json.dumps(words[d_rp]["parse_decoded"].get("summary", words[d_rp]["parse_decoded"]["value"]), ensure_ascii=False), PC(d_sbl))}],
     "summary": None,
     "unresolved_uncertainty": [
        {"what": "The writer's script m_w8.py is not pinned to this lane. I re-measured each of its counts with s4_measure.py and could not read how it counted.", "why_it_matters": "Where my count and the row's agree the claim stands on my script, not on the writer's; the two findings on counts (" + f_form + ", " + f_hm + ") may be a script that read RP alone by design."},
        {"what": "Whether the future verbs of 18:9, 18:11 (RP) and 18:15 are narration or the voice of 18:4 going on. No speech formula stands between 18:4 and 18:21; SBLGNT has presents at 18:11.", "why_it_matters": "The rows call these 'narrative verbs' and treat them as rule 6 signals; if the voice continues, the three dirge rows are speech inside W8-005's audition and the seam at 18:8/18:9 has no Greek signal but a new subject."},
        {"what": "The seam at 18:16/18:17 cuts the cry's closing clause from its refrain; the rival 18:17/18:18 cuts the third group's subject from its second verb.", "why_it_matters": "Neither verse line is a sentence end; which cut is the lesser is a judgment the Greek does not settle (finding " + f_seam7 + ")."},
        {"what": "The word at Rev.19.3 word 1 is parsed as an adverb on the Byzantine side and as an accusative neuter adjective on the SBLGNT side; no harmonisation is staged.", "why_it_matters": "It bears on whether the WEB's 'A second said' departs from the Greek in speaker (finding " + f_deu + "); it goes to end review."},
        {"what": "Two lemma rows of the extract carry an Abbott-Smith entry under K_AS_LEMMA_UNNUMBERED. No row of W8 cites a lexicon entry and my re-check consulted none of them, so end_review lists no such attachment.", "why_it_matters": "The attachment tier of those two entries is INFERRED; a later lane that cites them must say so."},
        {"what": "A sign without a printed difference is a variant site whose content is UNAVAILABLE; no apparatus is staged.", "why_it_matters": "My witness checks compare the two printed texts only."}],
     "e19_selfreport": "I ran no listing and no glob. Every file was opened by its exact path as written in the brief or in my own work directory; no Grep, Glob or Read call named a directory.",
     "limit": "one lens; candidate-only, non-authorizing research review"}
D["summary"] = {"defects": sum(1 for x in F if x["kind"] == "DEFECT"), "concerns": sum(1 for x in F if x["kind"] == "CONCERN"),
                "by_tier": {t: sum(1 for x in F if x["tier"] == t) for t in ("byte", "row", "tier", "wording")}}
# ---------- final Greek collation of the deliverable
allv = {("rp", k): v for k, v in RP.items()}; allv.update({("sbl", k): v for k, v in SBL.items()})
def walk(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)
nrun = 0; miss = []
for s in walk(D):
    for mm in RUN.finditer(s):
        run = mm.group(0)
        if not re.search(r"[\u0370-\u03ff\u1f00-\u1fff]", run): continue
        nrun += 1
        if not any(run in v for v in allv.values()): miss.append(run)
for (w, ref, s) in COLL: assert s in WIT[w][cv(ref)]
D["greek_collation"] = {"strings_checked": nrun, "all_found": not miss,
    "method": "s7_build.py: every Greek string of mine is sliced by script from Rev_rp.txt or Rev_sbl.txt through rev_lib.load_witnesses() (%d slices, each asserted an exact substring of the verse it names); strings copied from the rows were collated to their cited verses by s4_measure.py (171 of 171); then every Greek-script run in this finished deliverable (%d) was searched as an exact substring in the verse lines of the two witness files; not found: %d" % (len(COLL), nrun, len(miss))}
if miss: print("MISS", miss[:10])
out = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in out
with open(LANE + r"\lens_L2_W8.json", "wb") as f: f.write(out.encode("utf-8"))
print("written", len(out.encode("utf-8")), "sha256", hashlib.sha256(out.encode("utf-8")).hexdigest())
print("summary", D["summary"], "findings", len(F), "items", len(ITEMS), "lr", sum(len(x["layer_recheck"]) for x in ITEMS), "greek", nrun, "miss", len(miss), "banhits", banhits, "fulfil", ful)
for x in F: print(x["id"], x["row_id"], x["field"], x["kind"], x["tier"], "corr" if x["exact_correction"] else "null")
