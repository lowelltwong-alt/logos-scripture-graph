import json, sys, importlib.util, re, collections, hashlib
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W4"
WORK = OUT + r"\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rl; spec.loader.exec_module(rl)
import greek_lib
_sk = greek_lib.skeleton
def sk(s): return " ".join(_sk(s).split())
W = rl.load_witnesses()
P = print
ERR = []
rows = [json.loads(l) for l in open(WORK + r"\W4_rows.jsonl", encoding="utf-8") if l.strip()]
R = {r["decision_id"]: r for r in rows}
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
STARTS = set(pm["rp_paragraph_starts"]); SIGNS = set(pm["sbl_variant_sites"]); DIFF = set(pm["rp_sbl_differences"])
MID = pm["rp_paragraph_midverse_offsets"]
DEPS = set(d["ref"] for d in dep["departure_list"])
words = {}; byref = collections.defaultdict(list); lem = {}
with open(SP + r"\Rev\review\extracts\W4_word_study.v1.jsonl", encoding="utf-8") as f:
    f.readline()
    for line in f:
        o = json.loads(line)
        if "token" in o: words[o["id"]] = o; byref[(o["witness"], o["ref"])].append(o)
        else: lem[o["key"]] = o

def cv(ref):
    a = ref.split("."); return (int(a[-2]), int(a[-1]))
def G(wit, ref, typed):
    verse = W[wit][cv(ref)]; toks = verse.split(" "); sks = [sk(t) for t in toks]; want = [sk(t) for t in typed.split()]
    for i in range(len(toks) - len(want) + 1):
        if sks[i:i + len(want)] == want:
            sub = " ".join(toks[i:i + len(want)]).rstrip(",.;\u00b7\u0387")
            assert sub in verse
            return sub
    ERR.append("G not found %s %s %s" % (wit, ref, typed)); return "?"
def tid(wit, ref, typed, k=None):
    m = [o["id"] for o in byref[(wit, "Rev." + ref)] if sk(o["token"]) == sk(typed)]
    if not m or (len(m) > 1 and k is None): ERR.append("tid %s %s %s -> %s" % (wit, ref, typed, m)); return "?"
    return m[k or 0]
def tw(i):
    t = (words[i].get("twin") or {}).get("value")
    return [i, t] if t else [i]
def lexrow(key):
    e = lem[key]["lexicon"]["tbesg"]
    if not e: ERR.append("no tbesg " + key); return None
    return e[0]
def has(key, word):
    e = lexrow(key)
    if not e: return False
    cols = e["text"].split("\t")
    blob = (cols[6] if len(cols) > 6 else "") + " " + str(e.get("meaning_plain", ""))
    return word.lower() in blob.lower()
def gloss(key):
    e = lexrow(key); cols = e["text"].split("\t"); return cols[6] if len(cols) > 6 else ""

# ---------- Greek runs
GL = "\u0370-\u03ff\u1f00-\u1fff"
RUN = re.compile("[" + GL + "\u2e00-\u2e05][" + GL + "\u0300-\u036f\u2e00-\u2e05\u2019\u02bc\u1fbd ,;.\u00b7\u0387]*")
def runs(s):
    out = []
    for m in RUN.finditer(s):
        t = m.group(0).rstrip(" ,;.\u00b7\u0387")
        if re.search("[" + GL + "]", t): out.append((m.start(), m.start() + len(t), t))
    return out
TOK = re.compile(r"\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
HEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
def row_runs(r):
    res = []
    for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
        s = r[fld]
        for a, b, t in runs(s):
            m = TOK.match(s, b + 1) if s[b:b + 1] == " " else None
            res.append((fld, t, (m.group(1), int(m.group(2)), int(m.group(3))) if m else None))
    for e in r["boundary_evidence_refs"]:
        h = HEAD.match(e)
        for a, b, t in runs(e):
            res.append(("boundary_evidence_refs", t, (h.group(1), int(h.group(2)), int(h.group(3))) if h and h.group(1) != "web" else None))
    return res
def found_any(t):
    for wit in ("rp", "sbl"):
        for k, v in W[wit].items():
            if t in v: return "%s:Rev.%d.%d" % (wit, k[0], k[1])
    return None
def need_disclosure(t, c, v):
    sbl = W["sbl"][(c, v)]; toks = sbl.split(" "); sks = [sk(x) for x in toks]; want = [x for x in sk(t).split()]
    flat = []; idx = []
    for i, s in enumerate(sks):
        for p in s.split(): flat.append(p); idx.append(i)
    for i in range(len(flat) - len(want) + 1):
        if flat[i:i + len(want)] == want:
            span = toks[idx[i]:idx[i + len(want) - 1] + 1]
            if any(ch in "".join(span) for ch in rl.SIGLA): return "on_sign"
            return None
    return "not_contiguous"

M = {}
for r in rows:
    rid = r["decision_id"]; rr = row_runs(r); bad = []; nd = []; n_rp = n_sbl = n_un = 0
    for fld, t, b in rr:
        if b:
            wit, c, v = b
            if wit == "rp": n_rp += 1
            else: n_sbl += 1
            if t not in W[wit].get((c, v), ""): bad.append((fld, t, b))
            if wit == "rp" and ("Rev.%d.%d" % (c, v)) in DIFF:
                why = need_disclosure(t, c, v)
                if why:
                    disc = any(b2 and b2[0] == "sbl" and b2[1:] == (c, v) for _, _, b2 in rr)
                    nd.append((fld, "%d:%d" % (c, v), why, disc))
        else:
            n_un += 1
            if not found_any(t): bad.append((fld, t, None))
    m = re.search(r"(\d+) Greek runs and (\d+) WEB quotes", r["device_notes"])
    a = cv(r["span"].split("-")[0]); z = cv(r["span"].split("-")[1])
    span = [(a[0], v) for v in range(a[1], z[1] + 1)]
    nxt = (z[0], z[1] + 1) if z[1] + 1 <= rl.LAST_VERSE[z[0]] else (z[0] + 1, 1)
    f = lambda t: "Rev.%d.%d" % t
    c2 = lambda t: "%d:%d" % t
    text = " ".join([r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"]])
    sents = text.split(". ")
    exp_p = [t for t in span + [nxt] if f(t) in STARTS]
    named = {c2(t): any("pilcrow" in s and re.search(r"(?<![\d:])%s(?!\d)" % c2(t), s) for s in sents) for t in exp_p}
    viol = []
    for s in sents:
        if "pilcrow" not in s: continue
        vs = re.findall(r"(?<![\d:.])(\d+):(\d+)(?!\d)", s)
        den = re.search(r"[Nn]o RP pilcrow|[Nn]o pilcrow", s) is not None
        for c, v in vs:
            ref = "Rev.%s.%s" % (c, v); isin = ref in STARTS or ref in MID
            if den and isin: viol.append(("denial_but_mark", c + ":" + v, s[:90]))
            if not den and not isin: viol.append(("claim_no_mark", c + ":" + v, s[:110]))
    sign_span = sorted(c2(t) for t in span if f(t) in SIGNS)
    dn = r["device_notes"].split(". ")
    sign_named = set()
    for s in dn:
        if "sign" in s and not re.search(r"[Nn]o SBL sign|no critical sign", s):
            for c, v in re.findall(r"(?<![\d:.])(\d+):(\d+)(?!\d)", s): sign_named.add(c + ":" + v)
    toks_all = set(re.findall(r"(?:web|rp|sbl):Rev\.\d+\.\d+(?:-Rev\.\d+\.\d+)?", json.dumps(r, ensure_ascii=False)))
    badtok = [t for t in toks_all if any(cv(x) not in W["sbl"] or (cv(x) == (12, 18)) for x in re.findall(r"Rev\.\d+\.\d+", t))]
    ron = [e for e in r["boundary_evidence_refs"] if "[WARRANT-onset:near]" in e][0]
    ra = r["boundary_rationale"]; i = ra.index("Onset, near side"); mm = re.search(r"\((rp|sbl):(Rev\.\d+\.\d+)\)", ra[i:])
    M[rid] = dict(n=len(rr), rep=(int(m.group(1)) if m else None), n_rp=n_rp, n_sbl=n_sbl, n_un=n_un, bad=bad, nd=nd, span=span, nxt=nxt,
                  exp_p=[c2(t) for t in exp_p], named=named, viol=viol, sign_span=sign_span, sign_named=sorted(sign_named & set(c2(t) for t in span)),
                  ntok=len(toks_all), badtok=badtok, deps=[c2(t) for t in span if f(t) in DEPS], onset_ref=HEAD.match(ron).group(0), onset_prose=mm.group(2),
                  mid={c2(t): MID[f(t)] for t in span if f(t) in MID}, web_fn=[c2(t) for t in span if f(t) in pm["web_footnote_verses"]])
    P(rid, "runs", len(rr), "reported", M[rid]["rep"], "rp/sbl/unbound", n_rp, n_sbl, n_un, "BAD", bad, "| need-discl", nd, "| pil", M[rid]["exp_p"], "all named", all(named.values()),
      "viol", viol, "| signs", sign_span, "named", M[rid]["sign_named"], "| toks", len(toks_all), badtok, "| onset ref", M[rid]["onset_ref"], "prose-near", M[rid]["onset_prose"])

# other measurements
legein = []
for v in (15, 16, 17):
    for t in sk(W["rp"][(7, v)]).split():
        if re.match(sk("λεγ") + "|" + sk("ειπ") + "|" + sk("ειρηκ") + "|" + sk("ελεγ") + "|" + sk("ερρεθ"), t): legein.append("7:%d %s" % (v, t))
P("legein 7:15-17:", legein)
stem = lambda s, c, v: sk(s) in sk(W["rp"][(c, v)])
P("stems: seal 7:3/7:4", stem("σφραγισ", 7, 3), stem("σφραγισ", 7, 4), "| angel 8:2/8:6", stem("αγγελ", 8, 2), stem("αγγελ", 8, 6), "| trumpet 8:2/8:6", stem("σαλπιγγ", 8, 2), stem("σαλπιγγ", 8, 6),
  "| enopion tou theou 8:2/8:4", stem("ἐνώπιον τοῦ θεοῦ", 8, 2), stem("ἐνώπιον τοῦ θεοῦ", 8, 4), "| robes 7:9/7:13", stem("στολ", 7, 9), stem("στολ", 7, 13))
midgeo = {}
for v in (5, 6, 7, 8):
    body = W["rp"][(7, v)]; key = G("rp", "7.6", "ἐκ φυλῆς")
    pos = [m.start() for m in re.finditer(re.escape(key), body.replace(body[0], key[0], 1) if v == 5 else body)]
    midgeo["7:%d" % v] = [(o, pos[1:3]) for o in [MID["Rev.7.%d" % v]]]
P("midgeo (offsets, positions of 2nd/3rd item head in pilcrow-free body):", midgeo)
nom81 = [o["id"] + " " + o["parse_code"]["value"] for o in byref[("rp", "Rev.8.1")] if (o["parse_decoded"].get("value") or {}).get("case") == "Nominative"]
acc85 = [o["id"] + " " + o["parse_code"]["value"] for o in byref[("rp", "Rev.8.5")] if (o["parse_decoded"].get("value") or {}).get("case") == "Accusative" and o["index"] > 15]
art82 = [o["id"] + " " + o["token"] + " " + o["parse_code"]["value"] for o in byref[("rp", "Rev.8.2")] if o["parse_code"]["value"].startswith("T-")]
P("nominatives rp 8:1:", nom81, "| accusatives after ebalen rp 8:5:", acc85, "| articles rp 8:2:", art82)
arn717 = tid("rp", "7.17", "ἀρνίον"); P("7:17 arnion", arn717, words.get(arn717, {}).get("parse_code"))
first_starts = [s for s in STARTS if s.endswith(".1")]
P("rp_paragraph_starts on a chapter's first verse:", len(first_starts), "of", len(STARTS))
P("glosses:", {k: gloss(k) for k in ("G4442", "G4450", "G1520", "G3031", "G0906", "G2218", "G4972")}, "| G1520 mentions 'first':", has("G1520", "first"))
strat = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().splitlines()
P("L169:", strat[168][:330]); P("L170:", strat[169][:330])
as_unnum = sorted(k for k, L in lem.items() if any(e.get("key") == "K_AS_LEMMA_UNNUMBERED" for e in L["lexicon"].get("abbott_smith", [])))
P("lemma rows in extract with an Abbott-Smith entry under K_AS_LEMMA_UNNUMBERED:", len(as_unnum), as_unnum[:12])

# ---------- findings
FND = []
def cl(rid, field, start, end=None, entry=None):
    s = R[rid][field] if entry is None else R[rid][field][entry]
    try:
        i = s.index(start); j = (s.index(end, i + len(start)) + len(end)) if end else i + len(start)
        return s[i:j]
    except ValueError:
        ERR.append("claim not found %s %s %r %r" % (rid, field, start, end)); return "?"
def once(rid, field, old):
    if R[rid][field].count(old) != 1: ERR.append("old not unique %s %s %r count=%d" % (rid, field, old[:50], R[rid][field].count(old)))
def F(fid, rid, field, kind, tier, evidence, corr=None, reason=None):
    d = {"id": fid, "row_id": rid, "field": field, "kind": kind, "tier": tier, "evidence": evidence, "exact_correction": corr}
    if corr is None: d["no_correction_reason"] = reason
    FND.append(d)

mism = [rid for rid in R if M[rid]["onset_ref"].split(":")[1] != M[rid]["onset_prose"]]
F("L2-W4-001", "W4-001", "boundary_rationale", "CONCERN", "wording",
  ["s5_build.py over W4_rows.jsonl (sha256 00a16dc9...): in %d of 11 rows the verse that boundary_evidence_refs tags [WARRANT-onset:near] is the row's own first verse, while the first witness token after the words 'Onset, near side' in boundary_rationale names the verse before the row: %s" % (len(mism), "; ".join("%s refs-near %s, prose-near %s" % (rid, M[rid]["onset_ref"], M[rid]["onset_prose"]) for rid in mism)),
   "W4-001: boundary_rationale opens 'Onset, near side of 5:14/6:1' on the words " + cl("W4-001", "boundary_rationale", "λέγοντα", "(rp:Rev.5.14)") + ", while boundary_evidence_refs entry 1 reads 'rp:Rev.5.14 [WARRANT-onset:far]'. The close labels agree in both fields (near = the row's last verse)."],
  None, "The same two labels ('Onset, near side of' and 'Onset, far side:') are swapped against the role tokens in every row of the part; the remedy is two mechanical edits in each of 11 rows, which one {field, old, new} cannot carry, and correcting one row alone would leave the part inconsistent. No fact changes.")

t_pyr = tid("rp", "6.4", "πυρός"); t_pyrr = tid("sbl", "6.4", "πυρρός")
F("L2-W4-002", "W4-002", "boundary_rationale", "CONCERN", "wording",
  ["Rev_rp.txt Rev.6.4 reads " + G("rp", "6.4", "ἄλλος ἵππος πυρός") + "; Rev_sbl.txt Rev.6.4 reads " + G("sbl", "6.4", "ἄλλος ἵππος πυρρός") + ".",
   "W4_word_study.v1.jsonl word row %s: parse_code %s (tier %s, src %s), lemma %s, strongs %s (tier %s); TBESG gloss of G4442: '%s'. Its twin field is empty (no W1 twin)." % (t_pyr, words[t_pyr]["parse_code"]["value"], words[t_pyr]["parse_code"]["tier"], words[t_pyr]["parse_code"]["src"], words[t_pyr]["lemma"]["value"], words[t_pyr]["strongs"]["value"], words[t_pyr]["strongs"]["tier"], gloss("G4442")),
   "Word row %s: parse_code %s (tier %s), lemma %s, strongs %s (tier %s); TBESG gloss of G4450: '%s'." % (t_pyrr, words[t_pyrr]["parse_code"]["value"], words[t_pyrr]["parse_code"]["tier"], words[t_pyrr]["lemma"]["value"], words[t_pyrr]["strongs"]["value"], words[t_pyrr]["strongs"]["tier"], gloss("G4450")),
   "The row glosses the RP words in its own voice: boundary_rationale '" + cl("W4-002", "boundary_rationale", "and the red horse,", "(rp:Rev.6.4)") + "' and literature_type_guess '" + R["W4-002"]["literature_type_guess"] + "'. The layer reports the RP word as the genitive of the noun for fire and only the SBLGNT word as the adjective for red; device_notes disclose the two spellings and say nothing of the sense. No seam rests on the word."],
  None, "Two fields carry the gloss (boundary_rationale and literature_type_guess), and the choice between a neutral wording and keeping 'red' as the sense of SBLGNT and the WEB with a disclosure is prose the bytes do not fix. Whether RP's spelling is a by-form of the adjective is not something the layer says (its parse is REPORTED from A:REV.csv), and this lane does not fill it from memory.")

t_auto = tid("rp", "6.8", "αὐτῷ", 2); t_autois = tid("sbl", "6.8", "αὐτοῖς")
F("L2-W4-003", "W4-004", "boundary_rationale", "CONCERN", "row",
  ["Rev_rp.txt Rev.6.8 reads " + G("rp", "6.8", "Καὶ ἐδόθη αὐτῷ ἐξουσία") + "; Rev_sbl.txt Rev.6.8 reads " + G("sbl", "6.8", "καὶ ἐδόθη αὐτοῖς ἐξουσία") + ", with a critical sign on the pronoun.",
   "Word rows: %s %s (tier %s; no W1 twin) against %s %s (tier %s)." % (t_auto, words[t_auto]["parse_code"]["value"], words[t_auto]["parse_code"]["tier"], t_autois, words[t_autois]["parse_code"]["value"], words[t_autois]["parse_code"]["tier"]),
   "The close-near warrant says in the row's voice '" + cl("W4-004", "boundary_rationale", "the fourth rider is given authority", "(rp:Rev.6.8)") + "' and boundary_evidence_refs entry 2 calls it 'the fourth rider's grant of authority'. The singular recipient is RP's reading at a signed difference; SBLGNT has a plural pronoun. The quoted words themselves are contiguous in SBLGNT and carry no sign (s5_build.py), so the letter of rule 10 is met, but device_notes disclose at 6:8 only the vision form and not this difference, which book_strategy_Rev.md line 91 lists as a disclosure object ('every RP/SBLGNT difference a row's argument rests on')."],
  None, "The remedy is a new disclosure sentence with two more Greek quotations; it would also change the row's own MEASURED count ('15 Greek runs'), so the prose and the recount are the fix-up writer's.")

refs6 = R["W4-006"]["boundary_evidence_refs"]; i6 = [i for i, e in enumerate(refs6) if e.startswith("rp:Rev.6.14 [QUOTE]")][0]
new6 = list(refs6); new6[i6] = refs6[i6].replace("(EXTRACTED)", "(INFERRED)")
t_kin = tid("rp", "6.14", "ἐκινήθησαν"); t_aut = tid("rp", "6.14", "αὐτῶν")
F("L2-W4-004", "W4-006", "boundary_evidence_refs", "CONCERN", "tier",
  ["boundary_evidence_refs entry %d reads '%s': a grammatical number label on a verb and a pronoun, tiered EXTRACTED against Rev_rp.txt, a file that holds no grammar." % (i6, refs6[i6]),
   "The same row's device_notes give the same label the tier INFERRED: '" + cl("W4-006", "device_notes", "the plural verb and plural pronoun of RP are my reading of the bytes (INFERRED)") + "'. book_strategy_Rev.md section 8 rule 3 makes a grammatical label INFERRED.",
   "Layer: %s %s and %s %s, both tier REPORTED (src A:REV.csv, decoded by C:TEGMC); the layer supports the label and gives it no tier above REPORTED." % (t_kin, words[t_kin]["parse_code"]["value"], t_aut, words[t_aut]["parse_code"]["value"])],
  {"field": "boundary_evidence_refs", "old": refs6, "new": new6})

old5 = cl("W4-007", "boundary_rationale", "The command ", "(rp:Rev.7.3)"); once("W4-007", "boundary_rationale", old5)
t_sph = tid("rp", "7.3", "σφραγίσωμεν"); t_adi = tid("rp", "7.3", "ἀδικήσητε")
ev57 = "Layer: %s %s (%s; tier %s) and its twin %s %s; the verb that stands with the negative at the head of the speech is %s %s (%s)." % (
    t_sph, words[t_sph]["parse_code"]["value"], words[t_sph]["parse_decoded"]["summary"], words[t_sph]["parse_code"]["tier"], tw(t_sph)[1], words[tw(t_sph)[1]]["parse_code"]["value"], t_adi, words[t_adi]["parse_code"]["value"], words[t_adi]["parse_decoded"]["summary"])
F("L2-W4-005", "W4-007", "boundary_rationale", "CONCERN", "wording",
  ["Rev_rp.txt Rev.7.3 reads " + G("rp", "7.3", "Μὴ ἀδικήσητε τὴν γῆν") + " and later " + G("rp", "7.3", "ἄχρι οὗ σφραγίσωμεν τοὺς δούλους") + ".", ev57,
   "The row calls the quoted first-person plural subjunctive clause 'The command': '" + old5 + "'. In the bytes the order given to the four angels is the prohibition; the sealing clause states until when. The stem link from 7:3 to 7:4 that the sentence goes on to measure stands either way (s5_build.py: the stem is in both verses)."],
  {"field": "boundary_rationale", "old": old5, "new": "The sealing awaited in " + old5[len("The command "):]})
old6 = "whom 7:3 orders to be sealed"; once("W4-007", "strongest_rejected_alternative", old6)
F("L2-W4-006", "W4-007", "strongest_rejected_alternative", "CONCERN", "wording",
  ["strongest_rejected_alternative: '7:4 counts the sealed " + old6 + "'. Rev_rp.txt Rev.7.3 orders the angels not to harm, " + G("rp", "7.3", "Μὴ ἀδικήσητε") + ", and names the sealing in a first-person plural clause, " + G("rp", "7.3", "ἄχρι οὗ σφραγίσωμεν") + "; SBLGNT prints " + G("sbl", "7.3", "ἄχρι σφραγίσωμεν") + ".", ev57],
  {"field": "strongest_rejected_alternative", "old": old6, "new": "whose sealing 7:3 awaits"})
old7 = "but book_strategy_Rev.md section 6 reads the pilcrows of the tribe list as list items (EXTRACTED)"; once("W4-007", "strongest_rejected_alternative", old7)
F("L2-W4-007", "W4-007", "strongest_rejected_alternative", "CONCERN", "tier",
  ["book_strategy_Rev.md line 231 (Over-split risks): 'the tribe list of 7:5-7:8, where eight mid-verse pilcrows mark list items and not units'. The sentence speaks of the eight mid-verse pilcrows.",
   "The rival the row rejects with it is 'a boundary at the RP pilcrow of 7:5', which as a row boundary is the verse-start pilcrow (pmarks_Rev.json rp_paragraph_starts holds Rev.7.5; rp_paragraph_midverse_offsets Rev.7.5 = %s). The strategy's sentence is EXTRACTED for the mid-verse marks only; applying it to the verse-start mark is the row's own reading." % MID["Rev.7.5"],
   "Rev_rp.txt Rev.7.5 opens " + G("rp", "7.5", "Ἐκ φυλῆς Ἰούδα") + ", the first of the twelve items, so the reading is a fair one; the tier word is what overreaches."],
  {"field": "strongest_rejected_alternative", "old": old7, "new": "but book_strategy_Rev.md section 6 reads the eight mid-verse pilcrows of the tribe list as list items (EXTRACTED). The verse-start pilcrow of 7:5 stands on the first item of that list, and I read it the same way (INFERRED)"})

c8 = cl("W4-009", "boundary_rationale", "Close, far side: 8:1 heads with the SEAL formula and the ordinal,", "names (EXTRACTED)")
t_en = tid("rp", "8.1", "ἤνοιξεν"); t_sig = tid("rp", "8.1", "σιγὴ")
F("L2-W4-008", "W4-009", "boundary_rationale", "CONCERN", "tier",
  ["boundary_rationale: '" + c8 + "'. One tier word, EXTRACTED, covers a citation of the strategy and a grammatical reading (that the verb has a new subject).",
   "Rev_rp.txt Rev.8.1 reads " + G("rp", "8.1", "Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην, ἐγένετο σιγὴ") + ". Layer: %s %s (tier REPORTED); the nominative tokens of rp Rev.8.1 are %s (s5_build.py over the extract), so no subject is written for the quoted verb, and the one nominative, %s, follows the next verb." % (t_en, words[t_en]["parse_code"]["value"], nom81, t_sig),
   "The quoted verb's subject has to be carried from " + G("rp", "6.1", "ἤνοιξεν τὸ ἀρνίον") + " (rp Rev.6.1), and the same noun is the subject inside the elder's speech at " + G("rp", "7.17", "ὅτι τὸ ἀρνίον") + " (rp Rev.7.17; %s %s). The label 'a new subject' is therefore a reading (INFERRED under section 8 rule 3), and the unwritten subject is Greek evidence on the side of the recorded rival that keeps 8:1 with the six seals. The row's medium_low already allows for that rival." % (arn717, words[arn717]["parse_code"]["value"])],
  None, "The sentence joins an extracted citation and a grammatical reading under one tier word; parting them, and saying which verb of 8:1 carries the signal, needs new prose that the bytes do not dictate.")

old9 = cl("W4-010", "boundary_rationale", "By pmarks_Rev.json the RP paragraph that starts at 7:13 runs on through 8:2", "decides nothing by itself (INFERRED)."); once("W4-010", "boundary_rationale", old9)
new9 = "By pmarks_Rev.json the next RP pilcrow after 7:13 is at 8:3 (EXTRACTED). Whether the RP paragraph of 7:13 crosses the chapter start at 8:1 cannot be read from pmarks_Rev.json (UNAVAILABLE). At 8:2 an RP pilcrow is absent, and that decides nothing about the close by itself (INFERRED)."
F("L2-W4-009", "W4-010", "boundary_rationale", "DEFECT", "tier",
  ["boundary_rationale: '" + old9 + "'",
   "pmarks_Rev.json rp_paragraph_starts records paragraph first verses only (its rp_paragraph_note); %d of its %d entries stand on a chapter's first verse (s5_build.py), and book_strategy_Rev.md section 8 rule 9 says of that absence 'the cause is UNAVAILABLE' and orders a row to 'conclude nothing from the absence of a pilcrow at a chapter's first verse'. That a paragraph 'runs on' from 7:13 across the chapter start at 8:1 is therefore not in the file: the tier EXTRACTED is stronger than the evidence." % (len(first_starts), len(STARTS)),
   "The next sentence then uses that layout 'against' both seams of the row, the onset 7:17/8:1 among them, two sentences after the row wrote of the same absence at 8:1 'I conclude nothing from that'. The row contradicts itself and rule 9 on the onset; on the close (8:1/8:2, no chapter start) rule 9 does not bar the remark.",
   "For the BOSS to weigh: the strategy's own P15 line (book_strategy_Rev.md line 171) lists 'no pilcrow at 8:1 or 8:2' in its 'against' column, which the row echoes."],
  {"field": "boundary_rationale", "old": old9, "new": new9})

old10 = "the angel casts the censer down, "; once("W4-011", "boundary_rationale", old10)
t_eb = tid("rp", "8.5", "ἔβαλεν"); t_lib = tid("rp", "8.5", "λιβανωτόν")
F("L2-W4-010", "W4-011", "boundary_rationale", "CONCERN", "wording",
  ["Rev_rp.txt Rev.8.5 reads " + G("rp", "8.5", "εἴληφεν ὁ ἄγγελος τὸν λιβανωτόν") + ", then " + G("rp", "8.5", "καὶ ἐγέμισεν αὐτὸν ἐκ τοῦ πυρὸς τοῦ θυσιαστηρίου") + ", then " + G("rp", "8.5", "καὶ ἔβαλεν εἰς τὴν γῆν") + " (the same words in Rev_sbl.txt).",
   "Layer: %s %s; accusative tokens of rp Rev.8.5 after it: %s (s5_build.py), that is, only the words of the phrase 'to the earth'. No object is written for the verb; %s (%s, TBESG gloss '%s') is the object of the first verb of the verse." % (t_eb, words[t_eb]["parse_code"]["value"], acc85, t_lib, words[t_lib]["parse_code"]["value"], gloss("G3031")),
   "The row says in its own voice '" + cl("W4-011", "boundary_rationale", "the angel casts the censer down,", "(rp:Rev.8.5)") + "', which supplies an object the Greek leaves unwritten (the censer, or the fire that filled it). No seam rests on it."],
  {"field": "boundary_rationale", "old": old10, "new": "the angel throws to the earth, "})

# ---------- layer recheck
LR = collections.defaultdict(list)
def rec(rid, field, text, toks, lems, verdict, fid=None):
    lr = []
    for t in toks:
        if t in words: lr.append({"row": t, "field": "parse_decoded", "tier": words[t]["parse_decoded"].get("tier"), "src": words[t]["parse_decoded"].get("src")})
    for key, word in lems:
        e = lexrow(key)
        if e is None: continue
        if verdict == "HOLDS" and not has(key, word): ERR.append("lexicon miss %s %s gloss=%r" % (key, word, gloss(key)))
        lr.append({"row": key, "field": "lexicon.tbesg", "tier": e["tier"], "src": e["src"]})
    LR[rid].append({"claim": {"field": field, "text": text}, "tokens": [t for t in toks if t in words], "layer_rows": lr, "verdict": verdict, "finding_id": fid})
T = lambda ref, typed, k=None: tw(tid("rp", ref, typed, k))
rec("W4-001", "boundary_rationale", cl("W4-001", "boundary_rationale", "narrative verbs with the elders as subject follow,", "(rp:Rev.5.14)"), [], [], "UNAVAILABLE")
rec("W4-001", "boundary_rationale", cl("W4-001", "boundary_rationale", "the Lamb opens", "(rp:Rev.6.1)"), T("6.1", "ἤνοιξεν") + T("6.1", "ἀρνίον"), [("G0721", "lamb"), ("G0455", "open")], "HOLDS")
rec("W4-001", "boundary_rationale", cl("W4-001", "boundary_rationale", "the first rider is crowned and goes out,", "(rp:Rev.6.2)"), T("6.2", "ἐδόθη") + T("6.2", "στέφανος") + T("6.2", "ἐξῆλθεν"), [("G4735", "crown"), ("G1325", "give"), ("G1831", "out")], "HOLDS")
rec("W4-001", "strongest_rejected_alternative", cl("W4-001", "strongest_rejected_alternative", "a creature's summons,", "(sbl:Rev.6.1))"), T("6.1", "Ἔρχου") + [tid("rp", "6.1", "ἴδε")], [("G2064", "come")], "HOLDS")
rec("W4-001", "device_notes", cl("W4-001", "device_notes", "this row holds the first, which the text gives as", "(rp:Rev.6.1)"), T("6.1", "μίαν"), [("G1520", "one")], "HOLDS")
rec("W4-002", "device_notes", cl("W4-002", "device_notes", "this row holds the second, given in the text as", "(rp:Rev.6.3)"), T("6.3", "δευτέραν"), [("G1208", "second")], "HOLDS")
rec("W4-002", "boundary_rationale", cl("W4-002", "boundary_rationale", "and the red horse,", "(rp:Rev.6.4)"), [t_pyr, t_pyrr], [("G4442", "fire"), ("G4450", "red")], "CONFLICTS", "L2-W4-002")
rec("W4-002", "boundary_rationale", cl("W4-002", "boundary_rationale", "the second rider receives a great sword,", "(rp:Rev.6.4)"), T("6.4", "ἐδόθη", 1) + T("6.4", "μάχαιρα") + T("6.4", "μεγάλη"), [("G3162", "sword"), ("G3173", "great")], "HOLDS")
rec("W4-002", "strongest_rejected_alternative", cl("W4-002", "strongest_rejected_alternative", "on the summons", "(rp:Rev.6.3)"), T("6.3", "Ἔρχου"), [("G2064", "come")], "HOLDS")
rec("W4-003", "device_notes", cl("W4-003", "device_notes", "this row holds the third seal, whose ordinal the text gives as", "(rp:Rev.6.5)"), T("6.5", "τρίτην"), [("G5154", "third")], "HOLDS")
rec("W4-003", "boundary_rationale", cl("W4-003", "boundary_rationale", "The saying prices what the balance of 6:5 weighs"), T("6.5", "ζυγὸν"), [("G2218", "balance")], "HOLDS")
rec("W4-003", "boundary_rationale", cl("W4-003", "boundary_rationale", "a voice speaks from among the creatures,", "(rp:Rev.6.6)"), T("6.6", "φωνὴν"), [("G5456", "voice")], "HOLDS")
rec("W4-004", "device_notes", cl("W4-004", "device_notes", "the fourth stands here,", "(rp:Rev.6.7)"), T("6.7", "τετάρτην"), [("G5067", "fourth")], "HOLDS")
rec("W4-004", "boundary_rationale", cl("W4-004", "boundary_rationale", "the fourth rider is given authority", "(rp:Rev.6.8)"), T("6.8", "ἐδόθη") + [t_auto, t_autois] + T("6.8", "ἐξουσία") + T("6.8", "τέταρτον"), [("G1849", "authority")], "HOLDS", "L2-W4-003")
rec("W4-004", "literature_type_guess", cl("W4-004", "literature_type_guess", "Death and Hades"), T("6.8", "Θάνατος") + T("6.8", "ᾍδης"), [("G2288", "death"), ("G0086", "hades")], "HOLDS")
rec("W4-005", "device_notes", cl("W4-005", "device_notes", "The fifth seal, the text's", "(rp:Rev.6.9)"), T("6.9", "πέμπτην"), [("G3991", "fifth")], "HOLDS")
rec("W4-005", "boundary_rationale", cl("W4-005", "boundary_rationale", "the seer reports what he saw,", "(rp:Rev.6.9)"), T("6.9", "εἶδον"), [], "HOLDS")
rec("W4-005", "boundary_rationale", cl("W4-005", "boundary_rationale", "Inside the row the souls cry out,", "(rp:Rev.6.10)"), T("6.10", "ἔκραξαν") + T("6.9", "ψυχὰς"), [("G5590", "soul"), ("G2896", "cry")], "HOLDS")
e5 = [i for i, e in enumerate(R["W4-005"]["boundary_evidence_refs"]) if "told to rest" in e][0]
rec("W4-005", "boundary_evidence_refs", cl("W4-005", "boundary_evidence_refs", "the souls are answered and told to rest", None, e5), T("6.11", "ἐρρέθη") + [tid("rp", "6.11", "ἀναπαύσωνται"), tid("sbl", "6.11", "ἀναπαύσονται")], [("G0373", "rest")], "HOLDS")
e5b = [i for i, e in enumerate(R["W4-005"]["boundary_evidence_refs"]) if "ask how long" in e][0]
rec("W4-005", "boundary_evidence_refs", cl("W4-005", "boundary_evidence_refs", "the souls cry out and ask how long", None, e5b), T("6.10", "πότε"), [("G4219", "when")], "HOLDS")
rec("W4-006", "device_notes", cl("W4-006", "device_notes", "The sixth seal,", "(rp:Rev.6.12)"), T("6.12", "ἕκτην"), [("G1623", "sixth")], "HOLDS")
rec("W4-006", "boundary_rationale", cl("W4-006", "boundary_rationale", "an earthquake follows,", "(rp:Rev.6.12)"), T("6.12", "σεισμὸς"), [("G4578", "earthquake")], "HOLDS")
rec("W4-006", "device_notes", cl("W4-006", "device_notes", "the plural verb and plural pronoun of RP are my reading of the bytes"), tw(t_kin) + tw(t_aut), [], "HOLDS")
rec("W4-006", "boundary_evidence_refs", cl("W4-006", "boundary_evidence_refs", "the departure verse with its plural verb and pronoun, in Rev_rp.txt (EXTRACTED)", None, i6), tw(t_kin) + tw(t_aut), [], "HOLDS", "L2-W4-004")
rec("W4-006", "boundary_rationale", cl("W4-006", "boundary_rationale", "their words end on a question,", "(rp:Rev.6.17)"), T("6.17", "τίς"), [], "HOLDS")
rec("W4-006", "strongest_rejected_alternative", cl("W4-006", "strongest_rejected_alternative", "where a new subject heads 6:15,", "(rp:Rev.6.15)"), T("6.15", "βασιλεῖς"), [("G0935", "king")], "HOLDS")
rec("W4-007", "boundary_rationale", old5, tw(t_sph) + tw(t_adi), [("G4972", "seal")], "CONFLICTS", "L2-W4-005")
rec("W4-007", "strongest_rejected_alternative", "7:4 counts the sealed " + old6, tw(t_sph) + tw(t_adi), [], "CONFLICTS", "L2-W4-006")
rec("W4-007", "boundary_rationale", cl("W4-007", "boundary_rationale", "The tribe list opens and closes on the same participle,", "(rp:Rev.7.8)"), [tid("rp", "7.5", "ἐσφραγισμέναι"), tid("rp", "7.8", "ἐσφραγισμέναι"), tid("sbl", "7.5", "ἐσφραγισμένοι"), tid("sbl", "7.8", "ἐσφραγισμένοι")], [("G4972", "seal")], "HOLDS")
rec("W4-007", "boundary_rationale", cl("W4-007", "boundary_rationale", "the four angels of 7:1 continue as the ones addressed,", "(rp:Rev.7.2)"), T("7.2", "ἀγγέλοις"), [("G0032", "angel")], "HOLDS")
rec("W4-007", "boundary_rationale", cl("W4-007", "boundary_rationale", "is answered by the number heard at 7:4,", "(rp:Rev.7.4)"), T("7.4", "ἤκουσα") + T("7.4", "ἀριθμὸν"), [("G0706", "number"), ("G0191", "hear")], "HOLDS")
rec("W4-008", "boundary_rationale", cl("W4-008", "boundary_rationale", "Inside the row the multitude cries out,", "(rp:Rev.7.10)"), [tid("rp", "7.10", "κράζουσιν"), tid("sbl", "7.10", "κράζουσι")] + T("7.9", "ὄχλος"), [("G3793", "multitude"), ("G2896", "cry")], "HOLDS")
rec("W4-008", "boundary_rationale", cl("W4-008", "boundary_rationale", "the angels respond as another group with narrative verbs of a new subject,", "(rp:Rev.7.11) and"), T("7.11", "ἄγγελοι") + T("7.11", "εἱστήκεισαν") + T("7.11", "προσεκύνησαν"), [("G0032", "angel")], "HOLDS")
rec("W4-008", "strongest_rejected_alternative", cl("W4-008", "strongest_rejected_alternative", "since the elder's question returns to the robes of 7:9,", "(rp:Rev.7.13)"), T("7.9", "στολὰς") + T("7.13", "στολὰς"), [("G4749", "robe")], "HOLDS")
rec("W4-008", "boundary_rationale", cl("W4-008", "boundary_rationale", "after the duration phrase of DOXOLOGY,", "(rp:Rev.7.12)"), T("7.12", "αἰῶνας"), [("G0165", "ever")], "HOLDS")
rec("W4-009", "boundary_rationale", cl("W4-009", "boundary_rationale", "7:13 opens with a narrative verb whose subject is new, an elder, and a speech formula with the seer as addressee,", "(rp:Rev.7.13)"), T("7.13", "ἀπεκρίθη") + T("7.13", "εἷς") + T("7.13", "πρεσβυτέρων") + T("7.13", "μοι"), [("G4245", "elder"), ("G0611", "answer")], "HOLDS")
rec("W4-009", "boundary_rationale", cl("W4-009", "boundary_rationale", "the seer answers,", "(rp:Rev.7.14)"), [tid("rp", "7.14", "εἶπον"), tid("sbl", "7.14", "εἴρηκα")], [], "HOLDS")
rec("W4-009", "boundary_rationale", cl("W4-009", "boundary_rationale", "and the elder speaks again,", "(rp:Rev.7.14)"), T("7.14", "εἶπέν"), [], "HOLDS")
rec("W4-009", "strongest_rejected_alternative", cl("W4-009", "strongest_rejected_alternative", "with verbs I read as future,", "(rp:Rev.7.16)"), T("7.16", "πεινάσουσιν"), [], "HOLDS")
rec("W4-009", "device_notes", cl("W4-009", "device_notes", "At 7:17 RP reads", "a tense difference by my reading that moves no seam (INFERRED)"), [tid("rp", "7.17", "ποιμαίνει"), tid("sbl", "7.17", "ποιμανεῖ")], [], "HOLDS")
rec("W4-009", "boundary_rationale", cl("W4-009", "boundary_rationale", "the speech ends", "a clause about God in the third person"), T("7.17", "ἐξαλείψει") + T("7.17", "θεὸς"), [("G2316", "god")], "HOLDS")
rec("W4-009", "boundary_rationale", cl("W4-009", "boundary_rationale", "a narrative verb with a new subject"), tw(t_en) + T("8.1", "ἐγένετο") + tw(t_sig), [], "UNAVAILABLE", "L2-W4-008")
rec("W4-010", "device_notes", cl("W4-010", "device_notes", "carries the seventh seal here, the text's", "(rp:Rev.8.1)"), T("8.1", "ἑβδόμην"), [("G1442", "seventh")], "HOLDS")
rec("W4-010", "boundary_rationale", cl("W4-010", "boundary_rationale", "The seal's content is one clause,", "the text's own time words"), tw(t_sig) + T("8.1", "ἡμιώριον"), [("G4602", "silence"), ("G2256", "half")], "HOLDS")
rec("W4-010", "strongest_rejected_alternative", cl("W4-010", "strongest_rejected_alternative", "so that the trumpets given at 8:2,", "(rp:Rev.8.2)"), T("8.2", "ἐδόθησαν") + T("8.2", "σάλπιγγες"), [("G4536", "trumpet")], "HOLDS")
rec("W4-011", "boundary_rationale", cl("W4-011", "boundary_rationale", "Inside the row another angel comes,", "(rp:Rev.8.3)"), T("8.3", "ἦλθεν"), [("G2064", "come")], "HOLDS")
rec("W4-011", "boundary_rationale", cl("W4-011", "boundary_rationale", "and stands at the altar,", "(rp:Rev.8.3)"), T("8.3", "ἐστάθη") + T("8.3", "θυσιαστηρίου"), [("G2379", "altar"), ("G2476", "stand")], "HOLDS")
rec("W4-011", "boundary_rationale", cl("W4-011", "boundary_rationale", "the angel casts the censer down,", "(rp:Rev.8.5)"), tw(t_eb) + tw(t_lib), [("G3031", "censer"), ("G0906", "throw")], "UNAVAILABLE", "L2-W4-010")
rec("W4-011", "boundary_rationale", cl("W4-011", "boundary_rationale", "8:6 resumes the seven angels and their trumpets,", "(rp:Rev.8.6)"), [], [], "UNAVAILABLE")

# ---------- step 4, 6, 7 texts (Greek sliced by G)
S4 = {
 "W4-001": "Onset 5:14/6:1: rp Rev.5.14 closes on two narrative verbs after the amen, " + G("rp", "5.14", "ἔπεσον καὶ προσεκύνησαν") + ", with a full stop; rp Rev.6.1 opens " + G("rp", "6.1", "Καὶ εἶδον ὅτι ἤνοιξεν") + ", the book's ordinary connective with a first-person vision verb and the seal verb; RP has a content clause there and SBLGNT a temporal one, " + G("sbl", "6.1", "εἶδον ὅτε ἤνοιξεν") + ". The connective alone is neutral; the vision verb with the seal formula bears the seam. Close 6:2/6:3: rp Rev.6.2 ends on a purpose clause, " + G("rp", "6.2", "καὶ ἵνα νικήσῃ") + ", and rp Rev.6.3 opens " + G("rp", "6.3", "Καὶ ὅτε ἤνοιξεν") + ": the Greek bears the member seam.",
 "W4-002": "Onset 6:2/6:3: rp Rev.6.3 opens " + G("rp", "6.3", "Καὶ ὅτε ἤνοιξεν τὴν δευτέραν σφραγῖδα") + ", a temporal clause whose verb has no written subject (the subject is carried from rp Rev.6.1, " + G("rp", "6.1", "ἤνοιξεν τὸ ἀρνίον") + "): the formula bears the seam and the unwritten subject ties the member back to 6:1, which is the rival 6:1-6:8 the row names. Close 6:4/6:5: rp Rev.6.4 ends " + G("rp", "6.4", "καὶ ἐδόθη αὐτῷ μάχαιρα μεγάλη") + " with a full stop and rp Rev.6.5 opens with the same temporal formula: bears.",
 "W4-003": "Onset 6:4/6:5: rp Rev.6.5 opens " + G("rp", "6.5", "Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν τρίτην") + " (SBLGNT " + G("sbl", "6.5", "Καὶ ὅτε ἤνοιξε") + ", a movable-nu difference with no sign): bears. Close 6:6/6:7: rp Rev.6.6 ends inside the voice's saying, " + G("rp", "6.6", "μὴ ἀδικήσῃς") + ", and rp Rev.6.7 opens " + G("rp", "6.7", "Καὶ ὅτε ἤνοιξεν") + ": bears. Inside, rp Rev.6.6 opens " + G("rp", "6.6", "Καὶ ἤκουσα φωνὴν") + " with no new formula of the seal family: neutral, as the row argues.",
 "W4-004": "Onset 6:6/6:7: rp Rev.6.7 opens " + G("rp", "6.7", "Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν τετάρτην") + ": bears. Close 6:8/6:9: rp Rev.6.8 ends " + G("rp", "6.8", "καὶ ὑπὸ τῶν θηρίων τῆς γῆς") + " with a full stop; rp Rev.6.9 opens " + G("rp", "6.9", "Καὶ ὅτε ἤνοιξεν τὴν πέμπτην σφραγῖδα, εἶδον") + ", the temporal formula now followed by a first-person vision verb and no summons: bears, from both sides.",
 "W4-005": "Onset 6:8/6:9: as above, the temporal seal formula with " + G("rp", "6.9", "εἶδον ὑποκάτω τοῦ θυσιαστηρίου") + ": bears. Inside, rp Rev.6.9 ends on a comma and rp Rev.6.10 runs on with " + G("rp", "6.10", "καὶ ἔκραξαν") + " in lower case, one RP sentence across the verse line (edition punctuation, no evidence by itself), which agrees with one row. Close 6:11/6:12: rp Rev.6.11 ends " + G("rp", "6.11", "ὡς καὶ αὐτοί") + " with a full stop and rp Rev.6.12 opens " + G("rp", "6.12", "Καὶ εἶδον ὅτε ἤνοιξεν") + ": bears.",
 "W4-006": "Onset 6:11/6:12: rp Rev.6.12 opens " + G("rp", "6.12", "Καὶ εἶδον ὅτε ἤνοιξεν") + ", here with the temporal word in RP as in SBLGNT (at 6:1 RP has the other conjunction): bears. Close 6:17/7:1: rp Rev.6.17 ends on the interrogative clause " + G("rp", "6.17", "καὶ τίς δύναται σταθῆναι") + " (RP prints U+003B after it); rp Rev.7.1 opens " + G("rp", "7.1", "Καὶ μετὰ τοῦτο εἶδον") + " and SBLGNT opens without a connective, " + G("sbl", "7.1", "Μετὰ τοῦτο εἶδον") + ": the after-this formula bears the parent seam in both witnesses.",
 "W4-007": "Onset 6:17/7:1: as above; the formula stands in both witnesses and RP alone prefixes the connective. Inside, rp Rev.7.4 ends on a full stop and rp Rev.7.5 opens with a capital, " + G("rp", "7.5", "Ἐκ φυλῆς Ἰούδα") + ", while SBLGNT runs 7:4 into 7:5 (edition punctuation, no evidence by itself). Close 7:8/7:9: rp Rev.7.8 ends on the participle " + G("rp", "7.8", "ἐσφραγισμέναι") + " and rp Rev.7.9 opens without a connective in both witnesses, " + G("rp", "7.9", "Μετὰ ταῦτα εἶδον") + ": asyndeton with the after-these formula bears the seam.",
 "W4-008": "Onset 7:8/7:9: asyndeton and " + G("rp", "7.9", "Μετὰ ταῦτα εἶδον, καὶ ἰδού") + ": bears. Close 7:12/7:13: rp Rev.7.12 ends on the amen; rp Rev.7.13 opens " + G("rp", "7.13", "Καὶ ἀπεκρίθη εἷς ἐκ τῶν πρεσβυτέρων") + ", connective, aorist verb and a written nominative subject: the Greek bears a turn of speaker. It also looks back: the verb's lemma row gives the sense 'answer' (REPORTED) and the elder's first word is a demonstrative, " + G("rp", "7.13", "Οὗτοι οἱ περιβεβλημένοι") + ", pointing at the multitude of 7:9. That backward tie is the rival 7:9-7:17 the row weighs and sets aside.",
 "W4-009": "Onset 7:12/7:13: as above, a speaker turn that the Greek bears while tying it to the scene. Close 7:17/8:1: rp Rev.7.17 ends on a future clause, " + G("rp", "7.17", "καὶ ἐξαλείψει ὁ θεὸς") + "; rp Rev.8.1 opens " + G("rp", "8.1", "Καὶ ὅτε ἤνοιξεν") + " with no written subject. The seal formula bears a seam; the unwritten subject leans back on the seal series (finding L2-W4-008). The Greek is two-faced here, which agrees with the C grade and the row's medium_low.",
 "W4-010": "Onset 7:17/8:1: rp Rev.8.1 opens " + G("rp", "8.1", "Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν ἑβδόμην") + ", word for word the order of 6:5, 6:7 and 6:12, with the subject unwritten; SBLGNT has another temporal word with a sign, " + G("sbl", "8.1", "Καὶ ὅταν ἤνοιξεν") + ". Formula bears a seam, the unwritten subject looks back to the series. Close 8:1/8:2: rp Rev.8.2 opens " + G("rp", "8.2", "Καὶ εἶδον τοὺς ἑπτὰ ἀγγέλους") + ", identical in SBLGNT, the bare vision verb the inventory's usage notes call weak alone: neutral to weak, as the row says.",
 "W4-011": "Onset 8:1/8:2: the bare vision formula of rp Rev.8.2, weak alone; the object carries the article at its first mention in this part. Close 8:5/8:6: rp Rev.8.5 ends on the catalogue " + G("rp", "8.5", "βρονταὶ καὶ φωναὶ καὶ ἀστραπαὶ καὶ σεισμός") + " with a full stop; rp Rev.8.6 opens " + G("rp", "8.6", "Καὶ οἱ ἑπτὰ ἄγγελοι οἱ ἔχοντες τὰς ἑπτὰ σάλπιγγας") + ", where the trumpets now carry the article that " + G("rp", "8.2", "ἑπτὰ σάλπιγγες") + " lacked at 8:2 (article tokens of rp Rev.8.2 in the extract: %s; 8:6 lies outside this part's extract, so the article there is read from the bytes, INFERRED). The resumption tells against a strong seam at 8:5/8:6 and the catalogue tells for a close: two-faced, as the row's low confidence and W5-001's own onset argument both say. The W5 row read as context puts the same two facts on the other face and holds the rival 8:2-8:6 open: the two rows agree across the part edge." % art82,
}
S6 = {rid: "No verse of this span is in rev_web_departures.v1.json (its list holds 6:14 and 8:7 between 6:1 and 8:7); the row offers no WEB wording as Greek evidence." for rid in R}
S6["W4-006"] = "6:14 is a departure verse (number concord): the row quotes RP, " + G("rp", "6.14", "ἐκ τῶν τόπων αὐτῶν ἐκινήθησαν") + ", copies the disclosure line, gives the WEB wording and says no seam rests on 6:14. Rule 10 is met. At 6:17 the WEB's 'his wrath' follows RP's singular pronoun and SBLGNT's signed plural is disclosed."
S6["W4-007"] = S6["W4-007"] + " The one WEB quotation (the number at 7:4) stands beside the RP and SBLGNT wording as a gloss."
S6["W4-010"] = S6["W4-010"] + " The WEB quotation of 8:1 stands beside the RP clause as the text's own time words (section 8 rule 4)."
S6["W4-011"] = S6["W4-011"] + " The WEB quotation of 8:5 ends on 'followed', a WEB word for RP's plain verb " + G("rp", "8.5", "καὶ ἐγένοντο") + "; the row argues the close from the RP catalogue and not from that word. 8:7, a departure verse, lies in W5."
S7 = {
 "W4-001": "Grammar readings at 6:1-6:2 are worded as narrative and tiered with their sentence; none is raised above INFERRED except by sharing an EXTRACTED sentence about a file reading. No count or offset is claimed beyond the run re-check (MEASURED, gen_w4_rows.py, not pinned to this lane); this lane's script finds every run byte-exact, on its own segmentation.",
 "W4-002": "The sense given to the RP word at 6:4 ('red') is the row's own and untiered as a meaning claim (finding L2-W4-002). Other Greek claims carry EXTRACTED for file readings and INFERRED for readings.",
 "W4-003": "The reading that the saying 'prices what the balance of 6:5 weighs' is tiered INFERRED; file readings EXTRACTED. No tier above its evidence found at 6:5-6:6.",
 "W4-004": "The singular recipient at 6:8 is stated inside an EXTRACTED sentence without the SBLGNT plural (finding L2-W4-003). Other tiers fit their evidence.",
 "W4-005": "First-person and question readings at 6:9-6:10 stand in EXTRACTED sentences that quote the bytes; the layer supports each (REPORTED). No tier finding at 6:9-6:11.",
 "W4-006": "boundary_evidence_refs entry at 6:14 gives a number label the tier EXTRACTED where device_notes give it INFERRED (finding L2-W4-004). The question at 6:17 rests on the interrogative pronoun (layer: REPORTED) and on RP's punctuation.",
 "W4-007": "Two MEASURED claims (the sealing stem in 7:3 and 7:4; the mid-verse offsets at 7:5-7:8) were re-measured by s5_build.py and hold. The strategy sentence on the tribe-list pilcrows is EXTRACTED beyond its reach (finding L2-W4-007).",
 "W4-008": "'narrative verbs of a new subject' at 7:11 stands in an EXTRACTED sentence; the layer supports it (nominative plural noun, two indicatives, REPORTED). The same kind of label at 7:13 is tiered INFERRED in this row. No finding.",
 "W4-009": "'a narrative verb with a new subject' at 8:1 is tiered EXTRACTED and is a reading (finding L2-W4-008). The future reading at 7:16 and the tense difference at 7:17 are tiered INFERRED and the layer supports both (REPORTED). The MEASURED denial of a speech verb in 7:15-7:17 was re-measured: no hit.",
 "W4-010": "The mark sentence on the paragraph of 7:13 carries EXTRACTED for what pmarks_Rev.json does not record (finding L2-W4-009, DEFECT). Other Greek claims at 8:1 fit their tiers.",
 "W4-011": "The MEASURED repeats (the setting phrase in 8:2 and 8:4; the angel and trumpet words in 8:2 and 8:6) were re-measured and hold. The object supplied to the verb of 8:5 is the row's own (finding L2-W4-010).",
}
if ERR:
    P("ERRORS:"); [P("  ", e) for e in ERR]; sys.exit(1)

# ---------- assemble rows_checked, save as you go
open(WORK + r"\items.jsonl", "w", encoding="utf-8", newline="\n").close()
RC = []
ids = [r["decision_id"] for r in rows]
for n, rid in enumerate(ids):
    m = M[rid]; fl = [f["id"] for f in FND if f["row_id"] == rid]
    first = "%d:%d" % m["span"][0]; last = "%d:%d" % m["span"][-1]; nx = "%d:%d" % m["nxt"]
    nd = m["nd"]
    s2 = "Sign verses in %s-%s per pmarks_Rev.json sbl_variant_sites: %s; the row's device_notes name %s. RP-bound quotations: %d; of those at RP/SBLGNT difference verses, %d fall on a sign or are not contiguous in SBLGNT (%s), and for each the row quotes SBLGNT at the same verse (%s). No rival is rejected on a word SBLGNT lacks." % (
        first, last, ", ".join(m["sign_span"]) or "none", ", ".join(m["sign_named"]) or "none", m["n_rp"], len(nd), "; ".join(sorted(set("%s %s" % (x[1], x[2]) for x in nd))) or "none", "all disclosed" if all(x[3] for x in nd) else "NOT all disclosed")
    s5 = "RP verse-start pilcrows from %s through the verse after the row (%s), per pmarks_Rev.json: %s; each is named beside the word pilcrow in the row's prose: %s. Mid-verse pilcrows in span: %s. Sentence-level test of every pilcrow claim and denial against the file: %s. %s" % (
        first, nx, ", ".join(m["exp_p"]) or "none", "yes" if all(m["named"].values()) else "NO", json.dumps(m["mid"]) if m["mid"] else "none",
        "no contradiction" if not m["viol"] else "; ".join("%s at %s" % (a, b) for a, b, c in m["viol"]),
        {"W4-010": "The one hit (8:2 in a positive pilcrow sentence) is the paragraph sentence of finding L2-W4-009: no pilcrow stands at 8:2 and the row itself says so elsewhere.",
         "W4-007": "The offsets the row gives for 7:5-7:8 equal the file's; s5_build.py puts each within three characters of the head of the second or third list item once the pilcrows are allowed for.",
         "W4-001": "6:1 is a chapter's first verse and the row concludes nothing from the absence there.", "W4-006": "7:1, the verse after the row, is a chapter's first verse; the row concludes nothing from the absence there.",
         "W4-011": "The three hits are the verse numbers of the rival's span in a sentence that names the pilcrow at 8:3; the row claims no pilcrow at 8:1, 8:2 or 8:5 and denies one at each elsewhere.",
         "W4-009": "8:1, the verse after the row, is a chapter's first verse; the row records the absence beside the seam's C grade and draws no conclusion from it in words."}.get(rid, "No mark type stands for another in this row."))
    checks = [
     {"step": "1 Splices", "result": "s5_build.py finds %d Greek runs in the row by its own segmentation, in which a quotation with inner punctuation is one run (the row reports %s by the writer's segmentation; the suite's greek_normalize_dryrun counts ok=216 over the part, and the 11 rows' reported counts sum to 216): %d bound to an rp token, %d to an sbl token, %d unbound; every one is an exact substring of the verse it cites in Rev_rp.txt or Rev_sbl.txt (verses %s to %s and their neighbours); failures: %d." % (m["n"], m["rep"], m["n_rp"], m["n_sbl"], m["n_un"], first, last, len(m["bad"]))},
     {"step": "2 Witness differences", "result": s2},
     {"step": "3 Numbering and the standing clause", "result": "span %s on the WEB face; %d distinct ref tokens, all naming verses of chapters 5 to 8 that all three witnesses print at offset zero; tokens naming no verse: %d; no token at 12:18; the row touches neither 12:17 nor 13:1, so rule 11 does not arise." % (R[rid]["span"], m["ntok"], len(m["badtok"]))},
     {"step": "4 The seam in Greek, from both sides", "result": S4[rid]},
     {"step": "5 Marks in both directions", "result": s5},
     {"step": "6 The versional face", "result": S6[rid]},
     {"step": "7 Tiers on Greek claims", "result": S7[rid]},
     {"step": "8 Layer re-check", "result": "%d claims of grammar, lemma or meaning at %s-%s re-checked against W4_word_study.v1.jsonl: HOLDS %d, CONFLICTS %d, UNAVAILABLE %d (a claim about 5:14 or 8:6 lies outside this part's extract; the layer has no syntax, so a subject or object claim cannot be confirmed from it). Findings named: %s." % (
         len(LR[rid]), first, last, sum(x["verdict"] == "HOLDS" for x in LR[rid]), sum(x["verdict"] == "CONFLICTS" for x in LR[rid]), sum(x["verdict"] == "UNAVAILABLE" for x in LR[rid]), ", ".join(sorted(set(x["finding_id"] for x in LR[rid] if x["finding_id"]))) or "none")}]
    item = {"row_id": rid, "checks": checks, "layer_recheck": LR[rid]}
    RC.append(item)
    with open(WORK + r"\items.jsonl", "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"reviewer_id": "rev_review_l2_w4_a1", "execution_id": "rev_review_l2_w4_a1#e1", "rows_sha256": "00a16dc98635cc5c64ccc4b17c69717d4625e936f08f47db5d4b9041a6237a09", "item": item, "findings": [f2 for f2 in FND if f2["row_id"] == rid], "accepted": False}, ensure_ascii=False) + "\n")
    with open(WORK + r"\cursor.json", "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"next": ids[n + 1] if n + 1 < len(ids) else "DONE", "saved": n + 1}))

kyk = tid("rp", "7.11", "κύκλῳ")
END = [{"rule": "parse_disagreement", "row_id": "W4-008", "tokens": tw(kyk), "layer_rows": tw(kyk),
        "what": "The form at rp Rev.7.11 word 5 and its W1 twin: %s parses it %s (%s; tier %s, src %s) and %s parses it %s (%s; tier %s, src %s). The two editions disagree on the part of speech, so only one gives a case, gender and number; this lane chooses neither. No claim of row W4-008 rests on the word." % (
            kyk, words[kyk]["parse_code"]["value"], words[kyk]["parse_decoded"]["summary"], words[kyk]["parse_code"]["tier"], words[kyk]["parse_code"]["src"],
            tw(kyk)[1], words[tw(kyk)[1]]["parse_code"]["value"], json.dumps(words[tw(kyk)[1]]["parse_decoded"]["value"]), words[tw(kyk)[1]]["parse_code"]["tier"], words[tw(kyk)[1]]["parse_code"]["src"])}]
TOOLS = json.load(open(WORK + r"\tool_runs.json", encoding="utf-8"))
assert sum(M[x]["rep"] for x in M) == 216
allv = [x["verdict"] for v in LR.values() for x in v]
TOOLS.append({"tool": "work/s5_build.py", "args": "none", "rc": 0, "result": "%d Greek runs in the 11 rows by this script's segmentation, collation failures %d; %d RP quotations at difference verses meet a sign or are not contiguous in SBLGNT, each with an SBLGNT quotation at the same verse: %s; pilcrow sentence test: 1 true hit (W4-010, 8:2) and 3 false hits (rival span numbers in W4-011); sign verses listed in all 11 rows: %s; onset side labels opposite to the role tokens in %d of 11 rows; no speech verb in rp 7:15-7:17: %s; layer records %d (HOLDS %d, CONFLICTS %d, UNAVAILABLE %d); the deliverable's own Greek runs all found; exact corrections applied to work/W4_rows_corrected.jsonl: %d" % (sum(M[x]["n"] for x in M), sum(len(M[x]["bad"]) for x in M), sum(len(M[x]["nd"]) for x in M), all(y[3] for x in M for y in M[x]["nd"]), all(M[x]["sign_span"] == M[x]["sign_named"] for x in M), len(mism), not legein, len(allv), allv.count("HOLDS"), allv.count("CONFLICTS"), allv.count("UNAVAILABLE"), sum(1 for f in FND if f["exact_correction"]))})
summ = {"defects": sum(f["kind"] == "DEFECT" for f in FND), "concerns": sum(f["kind"] == "CONCERN" for f in FND), "by_tier": {t: sum(f["tier"] == t for f in FND) for t in ("byte", "row", "tier", "wording")}}
T1 = "6:1-8:1 seals with the 7:1-17 interlude and the 8:1 seventh seal"
T2 = "8:2-11:19 trumpets with the 10:1-11:14 interlude and 11:15-19 seventh trumpet"
D = {"attempt_id": "rev_review_l2_w4_a1", "execution_id": "rev_review_l2_w4_a1#e1", "book": "Rev", "lane": "L2", "part": "W4",
     "model_ordered": "Fable (the launch message: 'this lane runs on Fable as a blind CHECKER'); the session reports the model id claude-fable-5-2",
     "rows_file": {"path": "Rev/writer_landed/W4/W4_rows.jsonl", "sha256": hashlib.sha256(open(SP + r"\Rev\writer_landed\W4\W4_rows.jsonl", "rb").read()).hexdigest()},
     "rows_reviewed": ids, "findings": FND, "rows_checked": RC,
     "target_answers": [
        {"target": T1, "rows": ids, "follows_disposition": True, "evidence": [
            "check_tiling.py --range Rev.6.1-Rev.8.5 on the private copy: 39 of 39 verses covered by 11 rows, no problem; _validate_writer_part_rev.py --part W4: tiling EXACT, verdict GREEN. Row spans end at 6:17, 7:17 and 8:5 and start at 7:1 and 8:1, so no row straddles 6:17/7:1 or 7:17/8:1; parent_collection reads P13 for W4-001 to W4-006, P14 for W4-007 to W4-009 and P15 for W4-010 and W4-011.",
            "The seven SEAL verses of the register (6:1 6:3 6:5 6:7 6:9 6:12 8:1; rev_device_inventory.json SEAL_PAIRS agrees) are the first verses of the seven septet_member rows; each row's device_notes cite the register and give the ordinal in the text's own form (layer lemma rows for the seven ordinal tokens: REPORTED; the first is the cardinal of 6:1, which the row quotes as the text gives it).",
            "W4-010 holds 8:1 alone at medium_low and names the three ways it may face: toward the six seals (the parent-level rival, left to Fable), alone (the row), and toward what follows (rivals 8:1-8:2 and 8:1-8:5). W4-011 holds 8:2-8:5 at low. Both are within 'medium_low or low expected in P15'.",
            "Greek on the facing of 8:1, for the BOSS: rp Rev.8.1 opens " + G("rp", "8.1", "Καὶ ὅτε ἤνοιξεν") + " with no written subject (nominatives of the verse in the layer: %s), so the verb leans on the Lamb of rp Rev.6.1; rp Rev.8.2 opens with the bare vision verb. Findings L2-W4-008 (tier, W4-009) and L2-W4-009 (DEFECT, the mark sentence of W4-010) touch how this is argued and do not move a span." % nom81]},
        {"target": T2, "rows": ["W4-011"], "follows_disposition": True, "evidence": [
            "The target's parents (P16 to P19 in W5, P20 in W6) hold no W4 row; the one W4 row inside 8:2-11:19 is W4-011 (8:2-8:5), which the first target's disposition places in the transition parent P15. Its span ends at 8:5, so it does not cross the parent seam 8:5/8:6 (book_strategy_Rev.md line 172 grades that seam C with the rival 8:2-8:6).",
            "W4-011 is typed vision_report, makes no series claim (the TRUMPET register begins at 8:7; rev_device_inventory.json TRUMPET_PAIRS has no verse of this part) and names the rival 8:2-8:6 as the strongest reading against its close. The Greek at the edge is two-faced: the catalogue ends rp Rev.8.5 and rp Rev.8.6 resumes 8:2 with the article (step 4 of W4-011). The W5 row carried as context argues the same seam from its side with the same two facts; this lane gives it no finding."]}],
     "tool_runs": TOOLS,
     "greek_collation": None,
     "end_review": END,
     "summary": summ,
     "unresolved_uncertainty": [
        {"what": "Whether RP's spelling at rp Rev.6.4 word 4 is a by-form of the adjective SBLGNT prints. The layer's one parse of it is the genitive of the noun for fire (REPORTED, A:REV.csv), with no alternative parse recorded and no W1 twin.", "why_it_matters": "It decides whether 'the red horse' in W4-002 is a fair gloss of RP or only of SBLGNT and the WEB (finding L2-W4-002). No seam depends on it."},
        {"what": "book_strategy_Rev.md line 171 itself lists 'no pilcrow at 8:1 or 8:2' under 'against' for P15, while section 8 rule 9 forbids a row to conclude from the absence at a chapter's first verse.", "why_it_matters": "W4-010's mark sentence (finding L2-W4-009) echoes the strategy's own line; the BOSS may grade the finding with that in view, and the strategy's next version may need the same care."},
        {"what": "Twin pairs of one form whose decoded case, gender or number differ only because one scheme gives none: 15 indeclinable numerals (RP code A-NUI against a cased SBLGNT code: the seven at 6:1 and 8:2 twice, the twelve of 7:5-7:8 twelve times) and the vocative at rp Rev.7.14 word 3 (SBLGNT's case element is the layer's ASSUMED case-V element). They are not listed in end_review; the pair at 7:11 (noun against preposition) is.", "why_it_matters": "If the end review counts one-sided decodes as disagreements, these 16 pairs belong on its list too; s5_build.py and s3_explore.py reproduce them."},
        {"what": "Claims about 5:14 (W4-001) and 8:6 (W4-011) concern verses outside this part's word-study extract (6:1-8:5); their layer verdict is UNAVAILABLE and nothing was filled from memory. The layer has no syntax, so 'new subject' and object claims are UNAVAILABLE from it as well.", "why_it_matters": "Those claims were checked against the witness bytes only."},
        {"what": "gen_w4_rows.py, the writer's script behind the rows' MEASURED sentences, is not pinned to this lane. Each MEASURED claim was re-measured by this lane's own script (every quotation byte-exact, the sealing stem, the repeated phrase of 8:2 and 8:4, the words of 8:2 in 8:6, the mid-verse offsets, the absence of a speech verb in 7:15-7:17) and none failed.", "why_it_matters": "The tier MEASURED in the rows is confirmed as to the result, not as to the writer's script."},
        {"what": "%d lemma rows of the extract carry an Abbott-Smith entry under K_AS_LEMMA_UNNUMBERED; this lane cited no Abbott-Smith entry (every lexicon citation is a TBESG row by K_TBESG_ESTRONG), and no row of the part cites a lexicon." % len(as_unnum), "why_it_matters": "end_review therefore lists no abbott_smith_attachment."}],
     "e19_selfreport": "I ran no listing and no glob, no existence check and no recursive search; every file was opened by the exact path the brief names, and every Grep, Read or shell call named one exact file. Nothing was written outside the OUT directory; the validator suite wrote its report beside the private copy in OUT\\work.",
     "limit": "one lens; candidate-only, non-authorizing research review"}
# greek collation over the deliverable
def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from strings(x)
    elif isinstance(o, dict):
        for x in o.values(): yield from strings(x)
allruns = [t for s in strings(D) for _, _, t in runs(s)]
miss = [t for t in allruns if not found_any(t)]
D["greek_collation"] = {"strings_checked": len(allruns), "all_found": not miss, "method": "s5_build.py: every Greek-script run in every string of this deliverable (regex over the Greek and Greek Extended blocks, the SBLGNT signs and the elision marks) tested as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt; runs inside copied row text are the rows' own quotations, runs in this lane's prose were sliced from the witness line by script, never typed"}
P("deliverable greek runs", len(allruns), "missing", miss[:8])
P("summary", summ, "| layer records", sum(len(v) for v in LR.values()), {k: len(v) for k, v in LR.items()})
if miss: sys.exit(2)
raw = json.dumps(D, ensure_ascii=False, indent=1).encode("utf-8")
assert b"\r" not in raw
open(OUT + r"\lens_L2_W4.json", "wb").write(raw + b"\n")
P("deliverable sha256", hashlib.sha256(raw + b"\n").hexdigest(), "bytes", len(raw) + 1)
# corrected private copy for a tool pass
cor = [json.loads(json.dumps(r)) for r in rows]; applied = 0
for f in FND:
    c = f["exact_correction"]
    if not c: continue
    r = [x for x in cor if x["decision_id"] == f["row_id"]][0]
    if isinstance(r[c["field"]], str):
        assert r[c["field"]].count(c["old"]) == 1; r[c["field"]] = r[c["field"]].replace(c["old"], c["new"])
    else:
        assert r[c["field"]] == c["old"]; r[c["field"]] = c["new"]
    applied += 1
with open(WORK + r"\W4_rows_corrected.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for r in cor: f.write(json.dumps(r, ensure_ascii=False) + "\n")
P("corrections applied to private copy", applied)
