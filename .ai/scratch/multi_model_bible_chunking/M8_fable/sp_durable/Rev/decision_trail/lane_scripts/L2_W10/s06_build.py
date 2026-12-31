# -*- coding: utf-8 -*-
# L2 W10 lane build. Computes the eight lens steps over the private copy of the rows, assembles the deliverable,
# saves one record per row as it goes, then collates every Greek run of the deliverable back against the witnesses.
# Read-only on SP; writes only under OUT. Every Greek string is a slice of a witness line or a copied row sentence.
import json, re, sys, hashlib, importlib.util, unicodedata, collections

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W10"
WORK = OUT + "\\work"
DIAG = []
def diag(*a): DIAG.append(" ".join(str(x) for x in a))

spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
WIT = rev_lib.load_witnesses(); rp, sbl, web = WIT["rp"], WIT["sbl"], WIT["web"]
if not isinstance(rp[(21, 9)], str): diag("WITNESS VALUE TYPE", type(rp[(21, 9)]).__name__)

raw_rows = open(WORK + r"\W10_rows.jsonl", "rb").read()
rows_sha = hashlib.sha256(raw_rows).hexdigest()
ROWS_PIN = "a0fb94f416379eb48cf863f73552ec54e6cb1d94fa4bd65ab0bedef72f95e573"
if rows_sha != ROWS_PIN: diag("ROWS SHA MISMATCH", rows_sha)
rows = [json.loads(l) for l in raw_rows.decode("utf-8").split("\n") if l.strip()]
R = {r["decision_id"]: r for r in rows}; IDS = [r["decision_id"] for r in rows]
FIELDS23 = list(rows[0].keys())
BR = open(SP + r"\Rev\review\BRIEF_L2_W10.md", encoding="utf-8").read()
SL = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
if "PANTOKRATOR_TITLE" not in SL[63] or "21:22" not in SL[63]: diag("STRAT L64 unexpected", SL[63][:80])
mw = re.search(r"Who speaks[^.]*\.", SL[257]); WHO = mw.group(0) if mw else ""
if not WHO: diag("WHO sentence not found")
SG = []
for i_, l_ in enumerate(SL, 1):
    for part_ in re.split(r"(?<=[.;]) ", l_):
        if "guide" in part_ and re.search(r"\bturns?\b", part_): SG.append((i_, part_.strip()))

words = {}; lemmas = {}
with open(SP + r"\Rev\review\extracts\W10_word_study.v1.jsonl", encoding="utf-8") as f:
    first = True
    for line in f:
        if not line.strip(): continue
        o = json.loads(line)
        if first: first = False; continue
        if "id" in o: words[o["id"]] = o
        elif "key" in o: lemmas[o["key"]] = o

# ---------- Greek helpers
GL = "\u0370-\u037D\u037F-\u0386\u0388-\u03FF\u1F00-\u1FFF"
SIG = "\u2E00-\u2E05"
WORDRE = re.compile("[%s\u0300-\u036F\u2019\u02BC\u1FBD]+" % GL)
GWC = "[%s\u0300-\u036F\u2019\u02BC\u1FBD%s]" % (GL, SIG)
RUN = re.compile("[%s%s]%s*(?:[ ,;\u00B7]+[%s%s]%s*)*" % (GL, SIG, GWC, GL, SIG, GWC))
REFP = re.compile(r"\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
BARE = re.compile(r"(rp|sbl):Rev\.(\d+)\.(\d+)")
def wspans(t): return [(m.start(), m.end()) for m in WORDRE.finditer(t)]
def nrm(w):
    d = unicodedata.normalize("NFD", w); d = "".join(ch for ch in d if not unicodedata.combining(ch))
    return re.sub("[\u2019\u02BC\u1FBD']", "", d.lower().replace("\u03C2", "\u03C3"))
def nwords(t): return [nrm(t[a:b]) for a, b in wspans(t)]
def W(wit, c, v, i, j=None):
    t = wit[(c, v)]; sp = wspans(t); j = i if j is None else j; s = t[sp[i][0]:sp[j][1]]
    assert s in t; return s
def Wend(wit, c, v, n):
    t = wit[(c, v)]; sp = wspans(t); return t[sp[-n][0]:sp[-1][1]]
def bind(s):
    out = []
    for m in RUN.finditer(s):
        nxt = REFP.search(s, m.end()); cite = None; how = "none"
        if nxt and nxt.start() - m.end() <= 2:
            cite = (nxt.group(1), int(nxt.group(2)), int(nxt.group(3))); how = "next"
        else:
            prev = None
            for b in BARE.finditer(s, 0, m.start()): prev = b
            if prev: cite = (prev.group(1), int(prev.group(2)), int(prev.group(3))); how = "prev"
        out.append((m.group(0), cite, how))
    return out
def found(run, cite):
    if cite:
        t = (rp if cite[0] == "rp" else sbl).get((cite[1], cite[2])); return t is not None and run in t
    return any(run in t for t in rp.values()) or any(run in t for t in sbl.values())
def marked_words(st):
    sp = wspans(st); marked = set(); depth = 0; pend = False; k = 0; i = 0
    while i < len(st):
        ch = st[i]
        if ch in "\u2E02\u2E04": depth += 1
        elif ch in "\u2E03\u2E05": depth = max(0, depth - 1)
        elif ch in "\u2E00\u2E01": pend = True
        if k < len(sp) and i == sp[k][0]:
            if depth > 0 or pend: marked.add(k)
            pend = False; i = sp[k][1]; k += 1; continue
        i += 1
    return marked
def contig(run, c, v):
    q = nwords(run); st = sbl[(c, v)]; sw = nwords(st); mk = marked_words(st); hits = []
    for i in range(len(sw) - len(q) + 1):
        if sw[i:i + len(q)] == q: hits.append(any(k in mk for k in range(i, i + len(q))))
    if not hits: return (False, None)
    return (True, all(hits))

# ---------- layer helpers
def T(s):
    w, cv, i = s.split(":"); return "%s:Rev.%s:%s" % (w, cv, i)
def pc(o): return (o.get("parse_code") or {}).get("value")
def parse(o):
    code = pc(o) or ""; d = dict(person=None, tense=None, voice=None, mood=None, case=None, number=None, gender=None)
    if o["witness"] == "rp":
        seg = code.split("-"); rest = seg[1:]
        if seg[0] == "V" and rest:
            tvm = rest[0].lstrip("2"); rest = rest[1:]
            if len(tvm) >= 3: d.update(tense=tvm[0], voice=tvm[1], mood=tvm[2])
        for s in rest:
            m = re.match(r"^([123])([SP])$", s)
            if m: d.update(person=m.group(1), number=m.group(2)); break
            m = re.match(r"^([NGDAV])([SP])([MFN])$", s)
            if m: d.update(case=m.group(1), number=m.group(2), gender=m.group(3)); break
            m = re.match(r"^([123])([NGDAV])([SP])$", s)
            if m: d.update(person=m.group(1), case=m.group(2), number=m.group(3)); break
    else:
        c = code[-8:] if len(code) >= 8 else ""
        if len(c) == 8:
            fx = lambda ch: None if ch == "-" else ch
            d.update(person=fx(c[0]), tense=fx(c[1]), voice=fx(c[2]), mood=fx(c[3]), case=fx(c[4]), number=fx(c[5]), gender=fx(c[6]))
    return d
def g(s, k): return parse(words[T(s)])[k]
def cd(s):
    o = words.get(T(s))
    if not o: diag("MISSING TOKEN", s); return "?"
    return pc(o)
def twin(s): return (words[T(s)].get("twin") or {}).get("value")
def gt(s, k):
    t = twin(s); return parse(words[t])[k] if t and t in words else None
def cdt(s):
    t = twin(s); return pc(words[t]) if t and t in words else None
def lexkeys(o):
    lk = o.get("lexeme_keys")
    if isinstance(lk, dict): lk = lk.get("value")
    if isinstance(lk, str): lk = [lk]
    return list(lk or [])
def lex(s): return lexkeys(words[T(s)])
def lemrow(s):
    for k in lex(s):
        if k in lemmas: return k
    return None
def tbesg_has(s, word):
    k = lemrow(s)
    if not k: return False
    ent = (lemmas[k].get("lexicon") or {}).get("tbesg") or []
    return word in json.dumps(ent, ensure_ascii=False).lower()
def cng(s): return (g(s, "case"), g(s, "number"), g(s, "gender"))
def cngt(s): return (gt(s, "case"), gt(s, "number"), gt(s, "gender"))
def VT(w, c, v):
    pre = "%s:Rev.%d.%d:" % (w, c, v)
    return sorted([k for k in words if k.startswith(pre)], key=lambda k: int(k.rsplit(":", 1)[1]))
def short(full): return full.replace("Rev.", "")
def fld(o, path):
    cur = o
    for p in path.split("."):
        if isinstance(cur, list): cur = cur[0] if cur else None
        if not isinstance(cur, dict): return None
        cur = cur.get(p)
    if isinstance(cur, list): cur = cur[0] if cur else None
    return cur
def layer_row(rowid, field):
    o = words.get(rowid) or lemmas.get(rowid); v = fld(o, field) if o else None
    tier = v.get("tier") if isinstance(v, dict) else None
    src = (v.get("src") or v.get("key")) if isinstance(v, dict) else None
    if tier is None: diag("NO TIER", rowid, field, (list(v.keys())[:8] if isinstance(v, dict) else repr(v)[:60]))
    return {"row": rowid, "field": field, "tier": tier, "src": src if src else "none given by the row for this field"}

# ---------- sentences
TIERS = "MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE"
SENT = re.compile(r".*?\((?:%s)\)\.(?= |$)" % TIERS, re.S)
def sentences(s):
    out = []; pos = 0
    for m in SENT.finditer(s):
        out.append(m.group(0).strip()); pos = m.end()
    rest = s[pos:].strip()
    if rest: out.append(rest)
    return out
def sent(rid, field, anchor):
    c = [x for x in sentences(R[rid][field]) if anchor in x]
    if len(c) != 1: diag("ANCHOR", rid, field, repr(anchor), "matches", len(c)); return c[0] if c else ""
    assert c[0] in R[rid][field]; return c[0]
def reftext(rid, i):
    e = R[rid]["boundary_evidence_refs"][i]
    if not isinstance(e, str): diag("REF NOT STR", rid, i); e = json.dumps(e, ensure_ascii=False)
    return e
def tierword(text):
    m = re.findall(r"\((%s)\)" % TIERS, text); return m[-1] if m else None
def alltext(r):
    parts = [r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"], r["literature_type_guess"]]
    for k in ("boundary_evidence_refs", "observed_substrate_signals"):
        parts += [e if isinstance(e, str) else json.dumps(e, ensure_ascii=False) for e in r[k]]
    return parts

# ---------- part facts (pmarks lists as read by s02_struct.py through rev_lib.load_pmarks)
def V(s): c, v = s.split(":"); return (int(c), int(v))
PILC = [V(x) for x in "21:9 22:6 22:8 22:10 22:16 22:17 22:18 22:20 22:21".split()]
PM_SIGNS = [V(x) for x in "21:9 21:10 21:12 21:13 21:14 21:16 21:18 21:19 21:24 21:27 22:1 22:2 22:5 22:6 22:11 22:12 22:13 22:14 22:18 22:19 22:20 22:21".split()]
PM_DIFFS = [V(x) for x in "21:9 21:10 21:12 21:13 21:14 21:16 21:17 21:18 21:19 21:20 21:21 21:24 21:27 22:1 22:2 22:5 22:6 22:8 22:12 22:14 22:18 22:19 22:20 22:21".split()]
PART = [(21, v) for v in range(9, 28)] + [(22, v) for v in range(1, 22)]
def fmt(vs): return ", ".join("%d:%d" % x for x in sorted(vs)) if vs else "none"
my_signs = [x for x in PART if re.search("[%s]" % SIG, sbl[x])]
my_diffs = [x for x in PART if nwords(rp[x]) != nwords(sbl[x])]
if my_signs != PM_SIGNS: diag("SIGN RECOUNT differs from pmarks list:", fmt(set(my_signs) ^ set(PM_SIGNS)))
if my_diffs != PM_DIFFS: diag("DIFF RECOUNT differs from pmarks list:", fmt(set(my_diffs) ^ set(PM_DIFFS)))
def span(r):
    m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$", r["span"]); a = (int(m.group(1)), int(m.group(2))); b = (int(m.group(3)), int(m.group(4)))
    return [x for x in PART if a <= x <= b]

dv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
csc = dv.get("citation_sweep_constants") or {}
def fam_at(c, v):
    out = []
    for k, vv in csc.items():
        if k.endswith("_PAIRS") and isinstance(vv, list):
            if any((isinstance(x, (list, tuple)) and list(x) == [c, v]) or x == "%d:%d" % (c, v) for x in vv): out.append(k[:-6])
    return sorted(out)
ROLES = {}
def walk_roles(o, pk=None):
    if isinstance(o, dict):
        fr = o.get("family_role")
        if isinstance(fr, dict): ROLES.update({k: v for k, v in fr.items() if isinstance(v, str)})
        elif isinstance(fr, str): ROLES[o.get("family") or o.get("name") or o.get("id") or pk] = fr
        for k, v in o.items(): walk_roles(v, k)
    elif isinstance(o, list):
        for e in o: walk_roles(e, pk)
walk_roles(dv)
F2122, F2115, F221, F2110 = fam_at(21, 22), fam_at(21, 15), fam_at(22, 1), fam_at(21, 10)
diag("INFO families 21:22", F2122, [ROLES.get(x) for x in F2122], "| 21:15", F2115, "| 22:1", F221, "| 21:10", F2110, "| roles known", len(ROLES))

def bq(needle):
    if needle not in BR: diag("BRIEF QUOTE NOT FOUND", needle[:50])
    return needle
RULE3 = bq("A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED: no morphology layer is staged.")
RULE9 = bq("say what you conclude from each separately, and conclude nothing from the absence of a pilcrow at a chapter's first verse")
STEP5 = bq("the absence of a mark is never counter-evidence")
STEP7 = bq("a label of your own is INFERRED")
STEP8 = bq("a claim stated at a higher tier than the layer's rows support is a `tier` finding (OW-18)")
mt = re.search(r"<!-- VERBATIM BEGIN TARGETS.*?-->\n(.*?)<!-- VERBATIM END TARGETS -->", BR, re.S)
TARGETS = [re.match(r"\*\*(.+?)\*\*", p).group(1) for p in mt.group(1).split("\n") if p.startswith("**")]

# ---------- layer re-check specs
def all1(ids, k, val): return all(g(i, k) == val for i in ids)
V2118 = [short(x) for x in VT("rp", 21, 18)]
FIN2214 = [short(x) for x in VT("rp", 22, 14) if (pc(words[x]) or "").startswith("V-") and parse(words[x])["person"]]
T2221 = [short(x) for x in VT("rp", 22, 21) + VT("sbl", 22, 21)]
SHOWKEY = lemrow("rp:22.1:1"); SHOWBO = (lemmas.get(SHOWKEY) or {}).get("book_occurrences") or {}
SHOW_RP = SHOWBO.get("rp") or {}
TESTKEY = lemrow("rp:22.18:0"); TEST_RP = ((lemmas.get(TESTKEY) or {}).get("book_occurrences") or {}).get("rp") or {}
def nfc_lemma(s): return unicodedata.normalize("NFC", (words[T(s)].get("lemma") or {}).get("value") or "")
SEE = ("rp:21.22:2", "rp:21.22:3")
def see_pred(): return cd("rp:21.22:2") == "PRT-N" and g("rp:21.22:3", "person") == "1" and gt("rp:21.22:3", "person") == "1" and tbesg_has("rp:21.22:3", "see")
def imp_pred(): return g("rp:22.9:24", "mood") == "M" and gt("rp:22.9:24", "mood") == "D"
def selfname(a, b): return g(a, "person") == "1" and g(a, "case") == "N" and (cd(b) or "").startswith("N-N")
def nosubj(ids): return all(g(i, "case") != "N" for i in ids) and g(ids[1], "person") == "3"
def showconf(): return (SHOW_RP.get("count") or 0) > 2
LB = lambda s, f: ("L", s, f)
WB = lambda s, f: ("W", s, f)
SPECS = [
 ("W10-001", "strongest_rejected_alternative", "a participle I read as agreeing", ["rp:21.11:0", "rp:21.10:14"], lambda: g("rp:21.11:0", "mood") == "P" and cng("rp:21.11:0") == cng("rp:21.10:14") == ("A", "S", "F") and cngt("rp:21.11:0") == cngt("rp:21.10:14") == ("A", "S", "F"), "HOLDS", False, None, []),
 ("W10-001", "boundary_rationale", "the seer is carried", ["rp:21.10:1"], lambda: g("rp:21.10:1", "person") == "3" and tbesg_has("rp:21.10:1", "carry"), "HOLDS", False, None, [LB("rp:21.10:1", "lexicon.tbesg")]),
 ("W10-002", "boundary_rationale", "with a purpose clause", ["rp:21.15:9", "rp:21.15:10"], lambda: cd("rp:21.15:9") == "CONJ" and g("rp:21.15:10", "mood") == "S" and gt("rp:21.15:10", "mood") == "S", "HOLDS", True, None, []),
 ("W10-002", "boundary_rationale", "opens with a first-person verb of seeing that I read as negated", list(SEE), see_pred, "HOLDS", False, None, [LB("rp:21.22:3", "lexicon.tbesg")]),
 ("W10-002", "boundary_evidence_refs", 3, list(SEE), see_pred, "HOLDS", False, None, []),
 ("W10-002", "strongest_rejected_alternative", "no first-person verb", V2118, lambda: len(V2118) > 0 and not any(g(i, "person") == "1" for i in V2118), "HOLDS", False, None, []),
 ("W10-002", "device_notes", "The stem of seventh", ["rp:21.20:7"], lambda: tbesg_has("rp:21.20:7", "seventh"), "HOLDS", False, None, [LB("rp:21.20:7", "lexicon.tbesg")]),
 ("W10-002", "boundary_rationale", "the measuring is narrated", ["rp:21.16:13", "rp:21.17:1"], lambda: lex("rp:21.16:13") == lex("rp:21.17:1") and tbesg_has("rp:21.16:13", "measure"), "HOLDS", False, None, [LB("rp:21.16:13", "lexicon.tbesg")]),
 ("W10-002", "boundary_rationale", "ends with the street", ["rp:21.21:17"], lambda: tbesg_has("rp:21.21:17", "street"), "HOLDS", False, None, [LB("rp:21.21:17", "lexicon.tbesg")]),
 ("W10-003", "boundary_rationale", "a first-person verb of seeing that I read as negated", list(SEE), see_pred, "HOLDS", False, None, [LB("rp:21.22:3", "lexicon.tbesg")]),
 ("W10-003", "boundary_rationale", "which stands in 2 RP verses", ["rp:22.1:1", "rp:21.10:11"], showconf, "CONFLICTS", False, "F_003_only", [LB("rp:22.1:1", "book_occurrences"), LB("rp:22.1:1", "lexicon.tbesg")]),
 ("W10-003", "boundary_evidence_refs", 4, ["rp:22.1:1", "rp:21.10:11"], showconf, "CONFLICTS", False, "F_003_only", [LB("rp:22.1:1", "book_occurrences")]),
 ("W10-003", "strongest_rejected_alternative", "with the verb that 21:10 also narrates", ["rp:22.1:1", "rp:21.10:11"], lambda: lex("rp:22.1:1") == lex("rp:21.10:11") and cd("rp:22.1:1") == cd("rp:21.10:11"), "HOLDS", False, None, []),
 ("W10-004", "boundary_rationale", "a verb that RP prints only at", ["rp:22.1:1", "rp:21.10:11"], showconf, "CONFLICTS", False, "F_004_only", [LB("rp:22.1:1", "book_occurrences")]),
 ("W10-004", "boundary_evidence_refs", 1, ["rp:22.1:1", "rp:21.10:11"], lambda: lex("rp:22.1:1") == lex("rp:21.10:11") and cd("rp:22.1:1") == cd("rp:21.10:11"), "HOLDS", False, None, []),
 ("W10-004", "boundary_rationale", "a duration phrase in a prediction", ["rp:22.5:20", "rp:22.5:23"], lambda: g("rp:22.5:20", "tense") == "F" and gt("rp:22.5:20", "tense") == "F" and tbesg_has("rp:22.5:23", "age"), "HOLDS", False, None, [LB("rp:22.5:23", "lexicon.tbesg")]),
 ("W10-004", "boundary_evidence_refs", 2, ["rp:22.5:23"], lambda: tbesg_has("rp:22.5:23", "age"), "HOLDS", False, None, [LB("rp:22.5:23", "lexicon.tbesg")]),
 ("W10-004", "strongest_rejected_alternative", "with the showing participle", ["rp:22.8:20"], lambda: g("rp:22.8:20", "mood") == "P" and lex("rp:22.8:20") == lex("rp:22.1:1"), "HOLDS", True, None, [LB("rp:22.8:20", "lexicon.tbesg")]),
 ("W10-005", "boundary_rationale", "a change of person inside a speech", ["rp:22.6:17", "rp:22.7:2"], lambda: g("rp:22.6:17", "person") == "3" and g("rp:22.7:2", "person") == "1" and gt("rp:22.7:2", "person") == "1", "HOLDS", False, None, []),
 ("W10-005", "device_notes", "names no subject", ["rp:22.6:0", "rp:22.6:1", "rp:22.6:2", "rp:22.6:17"], lambda: nosubj(["rp:22.6:0", "rp:22.6:1", "rp:22.6:2"]) and g("rp:22.6:17", "person") == "3", "HOLDS", False, None, []),
 ("W10-005", "strongest_rejected_alternative", "carries a first-person self-naming", ["rp:22.8:0", "rp:22.8:1"], lambda: selfname("rp:22.8:0", "rp:22.8:1"), "HOLDS", True, None, []),
 ("W10-005", "boundary_rationale", "a duration phrase rather than a doxology", ["rp:22.5:23"], lambda: tbesg_has("rp:22.5:23", "age"), "HOLDS", False, None, [LB("rp:22.5:23", "lexicon.tbesg")]),
 ("W10-006", "boundary_rationale", "the seer narrates in the first person", ["rp:22.8:9", "rp:22.8:11", "rp:22.8:12", "sbl:22.8:12"], lambda: all1(["rp:22.8:9", "rp:22.8:11", "rp:22.8:12", "sbl:22.8:12"], "person", "1"), "HOLDS", True, None, []),
 ("W10-006", "boundary_evidence_refs", 2, ["rp:22.8:12", "sbl:22.8:12"], lambda: bool(set(lex("rp:22.8:12")) & set(lex("sbl:22.8:12"))) and nfc_lemma("rp:22.8:12") == nfc_lemma("sbl:22.8:12"), "HOLDS", True, None, [WB("rp:22.8:12", "lemma"), WB("sbl:22.8:12", "lemma"), WB("sbl:22.8:12", "strongs")]),
 ("W10-006", "boundary_rationale", "ended by the imperative", ["rp:22.9:24", "rp:22.8:13"], lambda: imp_pred() and lex("rp:22.9:24") == lex("rp:22.8:13") and tbesg_has("rp:22.8:13", "worship"), "HOLDS", False, None, [LB("rp:22.8:13", "lexicon.tbesg")]),
 ("W10-006", "boundary_evidence_refs", 3, ["rp:22.9:24"], imp_pred, "HOLDS", False, None, []),
 ("W10-006", "strongest_rejected_alternative", "the refusal ends in an imperative", ["rp:22.9:24", "rp:22.8:13"], imp_pred, "HOLDS", True, None, []),
 ("W10-006", "device_notes", "a first-person self-naming", ["rp:22.8:0", "rp:22.8:1"], lambda: selfname("rp:22.8:0", "rp:22.8:1"), "HOLDS", True, None, []),
 ("W10-006", "boundary_rationale", "naming no subject", ["rp:22.10:0", "rp:22.10:1", "rp:22.10:2"], lambda: nosubj(["rp:22.10:0", "rp:22.10:1", "rp:22.10:2"]), "HOLDS", False, None, []),
 ("W10-007", "boundary_rationale", "ends the refusal with the imperative", ["rp:22.9:24"], imp_pred, "HOLDS", False, None, []),
 ("W10-007", "boundary_rationale", "and a new command", ["rp:22.10:3", "rp:22.10:4"], lambda: cd("rp:22.10:3") == "PRT-N" and g("rp:22.10:4", "mood") == "S" and g("rp:22.10:4", "person") == "2" and gt("rp:22.10:4", "mood") == "S", "HOLDS", False, None, []),
 ("W10-007", "boundary_rationale", "four third-person imperatives", ["rp:22.11:2", "rp:22.11:7", "rp:22.11:13", "rp:22.11:18", "rp:22.12:1"], lambda: all(g(i, "mood") == "M" and g(i, "person") == "3" and gt(i, "mood") == "D" and gt(i, "person") == "3" for i in ["rp:22.11:2", "rp:22.11:7", "rp:22.11:13", "rp:22.11:18"]), "HOLDS", False, None, []),
 ("W10-007", "boundary_rationale", "a change of person inside a speech that goes on", ["rp:22.11:18", "rp:22.12:1"], lambda: g("rp:22.11:18", "person") == "3" and g("rp:22.12:1", "person") == "1", "HOLDS", False, None, []),
 ("W10-007", "boundary_rationale", "turns to a plural addressee", ["rp:22.16:0", "rp:22.16:1", "rp:22.16:7"], lambda: selfname("rp:22.16:0", "rp:22.16:1") and g("rp:22.16:7", "person") == "2" and g("rp:22.16:7", "number") == "P", "HOLDS", False, None, []),
 ("W10-007", "boundary_evidence_refs", 7, ["rp:22.16:0", "rp:22.16:1"], lambda: selfname("rp:22.16:0", "rp:22.16:1"), "HOLDS", True, None, []),
 ("W10-007", "device_notes", "a third-person beatitude", FIN2214, lambda: len(FIN2214) > 0 and all1(FIN2214, "person", "3"), "HOLDS", True, None, []),
 ("W10-007", "device_notes", "a speech formula with no named subject", ["rp:22.10:0", "rp:22.10:1", "rp:22.10:2"], lambda: nosubj(["rp:22.10:0", "rp:22.10:1", "rp:22.10:2"]), "HOLDS", False, None, []),
 ("W10-008", "boundary_rationale", "opens with the first-person self-naming", ["rp:22.16:0", "rp:22.16:1", "rp:22.16:2", "rp:22.16:7"], lambda: selfname("rp:22.16:0", "rp:22.16:1") and g("rp:22.16:2", "person") == "1" and g("rp:22.16:7", "number") == "P", "HOLDS", False, None, []),
 ("W10-008", "boundary_rationale", "A pronoun with a name", ["rp:22.16:0", "rp:22.16:1", "rp:22.8:0", "rp:22.8:1"], lambda: selfname("rp:22.16:0", "rp:22.16:1") and selfname("rp:22.8:0", "rp:22.8:1"), "HOLDS", False, None, []),
 ("W10-008", "boundary_rationale", "brings new speakers with a speech verb", ["rp:22.17:2", "rp:22.17:5", "rp:22.17:6"], lambda: g("rp:22.17:2", "case") == "N" and g("rp:22.17:5", "case") == "N" and g("rp:22.17:6", "person") == "3" and g("rp:22.17:6", "number") == "P" and tbesg_has("rp:22.17:6", "say"), "HOLDS", False, None, [LB("rp:22.17:6", "lexicon.tbesg")]),
 ("W10-008", "boundary_rationale", "a first-person verb of testimony with its pronoun", ["rp:22.18:0", "rp:22.18:1"], lambda: g("rp:22.18:0", "person") == "1" and g("rp:22.18:1", "person") == "1" and tbesg_has("rp:22.18:0", "testify"), "HOLDS", False, None, [LB("rp:22.18:0", "lexicon.tbesg")]),
 ("W10-008", "boundary_evidence_refs", 1, ["rp:22.16:0", "rp:22.16:1", "rp:22.16:2"], lambda: selfname("rp:22.16:0", "rp:22.16:1") and g("rp:22.16:2", "person") == "1", "HOLDS", True, None, []),
 ("W10-008", "boundary_evidence_refs", 3, ["rp:22.18:0", "rp:22.18:1"], lambda: g("rp:22.18:0", "person") == "1", "HOLDS", True, None, []),
 ("W10-008", "device_notes", "a first-person self-naming", ["rp:22.16:0", "rp:22.16:1"], lambda: selfname("rp:22.16:0", "rp:22.16:1"), "HOLDS", True, None, []),
 ("W10-008", "device_notes", "a speech verb with a named subject", ["rp:22.17:2", "rp:22.17:5", "rp:22.17:6"], lambda: g("rp:22.17:2", "case") == "N" and g("rp:22.17:5", "case") == "N" and g("rp:22.17:6", "number") == "P", "HOLDS", False, None, []),
 ("W10-008", "device_notes", "third-person imperatives with no named speaker", ["rp:22.17:11", "rp:22.17:16", "rp:22.17:19", "rp:22.17:12"], lambda: all(g(i, "mood") == "M" and g(i, "person") == "3" for i in ["rp:22.17:11", "rp:22.17:16", "rp:22.17:19"]) and g("rp:22.17:12", "person") == "2", "HOLDS", True, None, []),
 ("W10-009", "boundary_rationale", "a first-person verb of testimony addressed to the hearers", ["rp:22.18:0", "rp:22.18:4"], lambda: g("rp:22.18:0", "person") == "1" and g("rp:22.18:4", "mood") == "P" and tbesg_has("rp:22.18:0", "testify"), "HOLDS", True, None, [LB("rp:22.18:0", "lexicon.tbesg")]),
 ("W10-009", "boundary_rationale", "continues the conditional", ["rp:22.18:12", "rp:22.18:14", "rp:22.19:1", "rp:22.19:3"], lambda: cd("rp:22.18:12") == "COND" and cd("rp:22.19:1") == "COND" and g("rp:22.18:14", "mood") == "S" and g("rp:22.19:3", "mood") == "S", "HOLDS", False, None, []),
 ("W10-009", "boundary_rationale", "a speech formula in the third person", ["rp:22.20:0", "rp:22.20:2", "rp:22.18:0"], lambda: g("rp:22.20:0", "person") == "3" and g("rp:22.20:2", "mood") == "P" and lex("rp:22.20:2") == lex("rp:22.18:0") and sorted(x for x in (TEST_RP.get("refs") or []) if x.startswith("Rev.21.") or x.startswith("Rev.22.")) == ["Rev.22.16", "Rev.22.18", "Rev.22.20"], "HOLDS", True, None, [LB("rp:22.18:0", "book_occurrences")]),
 ("W10-009", "strongest_rejected_alternative", "the person changes from the first-person testimony", ["rp:22.18:0", "rp:22.20:0"], lambda: g("rp:22.18:0", "person") == "1" and g("rp:22.20:0", "person") == "3", "HOLDS", False, None, []),
 ("W10-009", "strongest_rejected_alternative", "the participle of 22:20 names the one who testifies", ["rp:22.20:2", "rp:22.18:0"], lambda: g("rp:22.20:2", "mood") == "P" and lex("rp:22.20:2") == lex("rp:22.18:0"), "HOLDS", False, None, []),
 ("W10-009", "boundary_evidence_refs", 1, ["rp:22.18:0"], lambda: g("rp:22.18:0", "person") == "1", "HOLDS", True, None, []),
 ("W10-009", "device_notes", "a first-person verb with no name", ["rp:22.18:0", "rp:22.18:1"], lambda: g("rp:22.18:0", "person") == "1", "HOLDS", True, None, []),
 ("W10-009", "device_notes", "answered by a vocative that names Jesus", ["rp:22.20:10", "rp:22.20:11", "sbl:22.20:9", "sbl:22.20:10"], lambda: all1(["rp:22.20:10", "rp:22.20:11", "sbl:22.20:9", "sbl:22.20:10"], "case", "V"), "HOLDS", True, None, [WB("sbl:22.20:9", "parse_decoded.assumed_elements.case"), WB("sbl:22.20:10", "parse_decoded.assumed_elements.case")]),
 ("W10-010", "boundary_rationale", "a benediction in the third person", T2221, lambda: len(T2221) > 0 and all(g(i, "person") is None for i in T2221), "UNAVAILABLE", True, None, []),
 ("W10-010", "boundary_evidence_refs", 4, ["rp:22.21:5", "rp:22.21:10"], lambda: twin("rp:22.21:5") is None and twin("rp:22.21:10") is None, "HOLDS", False, None, [WB("rp:22.21:5", "twin"), WB("rp:22.21:10", "twin")]),
]
TIERKIND = {"W10-002": "CONCERN"}
LR = collections.defaultdict(list); TIERINST = collections.defaultdict(list)
for (rid, field, loc, toks, pred, verdict, tflag, fk, extra) in SPECS:
    text = reftext(rid, loc) if isinstance(loc, int) else sent(rid, field, loc)
    try: ok = bool(pred())
    except Exception as e: ok = False; diag("PRED EXC", rid, field, loc, repr(e)[:120])
    if not ok: diag("PRED FAIL", rid, field, loc)
    lrows = []
    for s in toks:
        full = T(s)
        if full not in words: diag("MISSING TOKEN", s); continue
        lrows.append(layer_row(full, "parse_code"))
        tw = twin(s)
        if tw and tw in words and short(tw) not in toks: lrows.append(layer_row(tw, "parse_code"))
    for (kind, s, f) in extra:
        if kind == "L":
            k = lemrow(s)
            if not k: diag("NO LEMMA ROW", s); continue
            lrows.append(layer_row(k, f))
        else: lrows.append(layer_row(T(s), f))
    tw_ = tierword(text)
    if tflag and tw_ not in ("EXTRACTED", "MEASURED"): diag("TIERFLAG but tier is", tw_, rid, loc)
    rec = {"claim": {"field": field, "text": text}, "tokens": [T(s) for s in toks if T(s) in words], "layer_rows": lrows, "verdict": verdict, "finding_id": fk if fk else ("F_%s_tier" % rid[-3:] if tflag else None)}
    LR[rid].append(rec)
    if tflag: TIERINST[rid].append(rec)

# ---------- end_review: twins that parse an identical form differently in case, gender or number
END = []
for x in PART:
    for wid in VT("rp", x[0], x[1]):
        o = words[wid]; tw = (o.get("twin") or {}).get("value")
        if not tw or tw not in words: continue
        a, b = parse(o), parse(words[tw])
        dif = [k for k in ("case", "number", "gender") if a[k] and b[k] and a[k] != b[k]]
        if dif:
            rid = [r["decision_id"] for r in rows if x in span(r)][0]
            same = nrm(o.get("token") or "") == nrm(words[tw].get("token") or "")
            dsum = fld(o, "parse_decoded.value.summary") or fld(o, "parse_decoded.summary") or ""
            END.append({"rule": "parse_disagreement", "row_id": rid, "tokens": [wid, tw], "layer_rows": [wid, tw],
                        "what": "RP parse_code %s (tier %s, %s%s) against SBLGNT parse_code %s (tier %s, %s): %s differs; the two tokens are twins under rule W1 (tier %s) and their forms are equal after accent-stripping: %s. Both parsings are cited and neither is chosen; no claim of row %s rests on this token's %s." % (
                            pc(o), o["parse_code"].get("tier"), o["parse_code"].get("src"), ("; decode: " + dsum) if isinstance(dsum, str) and dsum else "", pc(words[tw]), words[tw]["parse_code"].get("tier"), words[tw]["parse_code"].get("src"), " and ".join(dif), (o.get("twin") or {}).get("tier"), same, rid, " or ".join(dif))})
if len(END) != 3: diag("END_REVIEW count", len(END), [e["tokens"] for e in END])
AS_UNNUM = sum(1 for k, l in lemmas.items() for e in ((l.get("lexicon") or {}).get("abbott_smith") or []) if isinstance(e, dict) and e.get("key") == "K_AS_LEMMA_UNNUMBERED")
diag("INFO abbott-smith K_AS_LEMMA_UNNUMBERED entries in extract:", AS_UNNUM, "| words", len(words), "lemmas", len(lemmas))

# ---------- findings
form221 = nrm(W(rp, 22, 1, 1)); FORMV = sorted(k for k, t in rp.items() if form221 in nwords(t))
SHOWTOK = ["%s (%s)" % (k, pc(o)) for k, o in sorted(words.items()) if o["witness"] == "rp" and SHOWKEY in lexkeys(o)]
title_run = [m.group(0) for m in RUN.finditer(reftext("W10-003", 2))]
title_ok = bool(title_run) and title_run[0] in rp[(21, 22)]
sig002 = R["W10-002"]["observed_substrate_signals"]; new_sig002 = list(sig002)
new_sig002[1] = "no device family at 21:15; PANTOKRATOR_TITLE at 21:22 (verse after the row)"
INV = "rev_device_inventory.json, citation_sweep_constants (read by work/s06_build.py): the *_PAIRS lists that hold 21:22 are %s (family_role %s); the lists that hold 21:15: %s; the lists that hold 22:1: %s." % (F2122, [ROLES.get(x) for x in F2122], F2115 or "none", F221 or "none")
LEMEV = "Layer (W10_word_study.v1.jsonl): lemma row %s, book_occurrences tier %s, RP count %s, RP refs %s." % (SHOWKEY, SHOWBO.get("tier"), SHOW_RP.get("count"), ", ".join(SHOW_RP.get("refs") or []))
SWEEP = "Own sweep of Rev_rp.txt (work/s06_build.py, accent-stripped word equality over all %d RP verses): the form of rp:Rev.22.1 word 1, %s (rp:Rev.22.1), stands in %s only; the same lexeme key %s stands on these RP word rows of this part: %s." % (len(rp), W(rp, 22, 1, 1), fmt(FORMV), SHOWKEY, "; ".join(SHOWTOK))
STRATEV = "book_strategy_Rev.md line %d (§6) names the phrase at the two verses, not the verb: '%s'" % (SG[0][0], SG[0][1])
# rule-9 conclusion scan
NOCONC = []; CONC = []
for rid in IDS:
    ss = sentences(R[rid]["boundary_rationale"])
    for i, s in enumerate(ss):
        for vv in re.findall(r"records an RP pilcrow at (\d+:\d+)", s):
            has = ("mark that" in s) or (i + 1 < len(ss) and ss[i + 1].startswith("That mark"))
            (CONC if has else NOCONC).append("%s %s" % (rid, vv))
diag("INFO rule-9 marks with conclusion", CONC, "| without", len(NOCONC), NOCONC)
def S(rid, field, anchor): return "%s %s: '%s'" % (rid, field, sent(rid, field, anchor))
FD = collections.OrderedDict()
FD["F_002_sig"] = dict(row_id="W10-002", field="observed_substrate_signals", kind="DEFECT", tier="byte", evidence=[
    "W10-002 observed_substrate_signals entry 1 reads '%s'." % sig002[1], INV,
    "Rev_rp.txt Rev.21.22 holds the title words that row W10-003 quotes for PANTOKRATOR_TITLE: W10-003 boundary_evidence_refs entry 2 is '%s'; exact-substring test of its Greek run against rp:Rev.21.22 by work/s06_build.py: %s." % (reftext("W10-003", 2), title_ok),
    "book_strategy_Rev.md line 64, the device matrix row of this family: '%s'" % SL[63].strip(),
    "The denial holds for 21:15 and fails for 21:22, the verse after the row."],
    corr=("observed_substrate_signals", sig002, new_sig002))
FD["F_002_rat"] = dict(row_id="W10-002", field="boundary_rationale", kind="DEFECT", tier="row", evidence=[
    S("W10-002", "boundary_rationale", "Neither edge of this row"), INV,
    "The far edge of the row's close is 21:22. Row W10-003 says of that verse: '%s'" % sent("W10-003", "boundary_rationale", "The same verse carries the PANTOKRATOR_TITLE"),
    "Same fact as {F_002_sig}, standing in a second field as the stated basis of the lowered confidence; the family is an evidence family, so the confidence itself may stand."],
    corr=("boundary_rationale", "Neither edge of this row carries a device family or an RP pilcrow", "Neither edge of this row carries an onset_candidate or closing_candidate family or an RP pilcrow"))
FD["F_003_only"] = dict(row_id="W10-003", field="boundary_rationale", kind="DEFECT", tier="byte", evidence=[
    S("W10-003", "boundary_rationale", "which stands in 2 RP verses"), LEMEV, SWEEP, STRATEV,
    "The count of 2 is true of the verb form and false of the verb: the guide's own word at 21:9 and the participle of 22:8, which row W10-004 cites, are the same lexeme. W10-003 boundary_evidence_refs entry 4 repeats the count and needs the same change: '%s'" % reftext("W10-003", 4)],
    corr=("boundary_rationale", "which stands in 2 RP verses, 21:10 and 22:1", "whose form stands in 2 RP verses, 21:10 and 22:1"))
FD["F_003_conf"] = dict(row_id="W10-003", field="boundary_rationale", kind="DEFECT", tier="row", evidence=[
    S("W10-003", "boundary_rationale", "Its confidence is lowered"),
    "The row's own rationale says of its onset edge 21:22: '%s' %s" % (sent("W10-003", "boundary_rationale", "The same verse carries the PANTOKRATOR_TITLE"), INV),
    "The row's far edge is 22:1, the first verse of chapter 22. §8 rule 9, as copied in the brief: '%s'. The sentence draws a lowered confidence from the absent mark at 22:1." % RULE9,
    "pmarks_Rev.json (read by work/s02_struct.py through rev_lib.load_pmarks): RP pilcrows in chapters 21-22 stand at %s; none at 21:22 or 22:1." % fmt(PILC)],
    corr=("boundary_rationale", "Its confidence is lowered because neither edge carries a device family or a mark (INFERRED).", "Its confidence is lowered because neither edge carries an onset_candidate or closing_candidate family (INFERRED)."))
FD["F_004_only"] = dict(row_id="W10-004", field="boundary_rationale", kind="DEFECT", tier="byte", evidence=[
    S("W10-004", "boundary_rationale", "a verb that RP prints only at"), LEMEV, SWEEP, STRATEV,
    "The 'only' is true of the verb form and false of the verb. The row's own strongest_rejected_alternative cites the same verb at 22:8: '%s'" % sent("W10-004", "strongest_rejected_alternative", "with the showing participle")],
    corr=("boundary_rationale", "a verb that RP prints only at 21:10 and 22:1", "a verb form that RP prints only at 21:10 and 22:1"))
FD["F_004_mark"] = dict(row_id="W10-004", field="boundary_rationale", kind="DEFECT", tier="row", evidence=[
    S("W10-004", "boundary_rationale", "with no device or mark"),
    "The onset is 22:1, the first verse of chapter 22. §8 rule 9, as copied in the brief: '%s'. The row discloses the absent pilcrow in its own sentence and then draws a lowered confidence from it." % RULE9,
    "pmarks_Rev.json (read by work/s02_struct.py): RP pilcrows in chapters 21-22 stand at %s; none at 22:1. %s" % (fmt(PILC), INV)],
    corr=("boundary_rationale", "with no device or mark", "with no device"))
FD["F_007_mark"] = dict(row_id="W10-007", field="strongest_rejected_alternative", kind="CONCERN", tier="row", evidence=[
    S("W10-007", "strongest_rejected_alternative", "That split is rejected"),
    "Lens step 5 of the brief: '%s'. The rival seam 22:11/22:12 is rejected partly on the absent RP pilcrow at 22:12 (pmarks_Rev.json: RP pilcrows at %s)." % (STEP5, fmt(PILC)),
    "The other ground stands without it: Rev_rp.txt Rev.22.12 opens %s (rp:Rev.22.12) and holds no word of saying (work/s04_analysis.py section D: none in RP 22:7, 22:12, 22:14, 22:18). The rationale already discloses the absent mark in its own sentence: '%s'" % (W(rp, 22, 12, 0, 2), sent("W10-007", "boundary_rationale", "shows no RP pilcrow at 22:12")),
    "§8 rule 9 forbids a conclusion from an absent pilcrow only at a chapter's first verse, so the row may stand; the correction removes the mark from the grounds of rejection and keeps the wording row W10-005 uses for the same ground."],
    corr=("strongest_rejected_alternative", "That split is rejected because 22:12 carries no speech formula and pmarks_Rev.json shows no RP pilcrow there (EXTRACTED).", "That split is rejected because 22:12 carries no speech formula, read in Rev_rp.txt (EXTRACTED)."))
FD["F_009_mark"] = dict(row_id="W10-009", field="boundary_rationale", kind="CONCERN", tier="wording", evidence=[
    S("W10-009", "boundary_rationale", "inside the row"),
    "§8 rule 9, as copied in the brief: '%s'. No conclusion is stated for the interior mark at 22:20." % RULE9,
    "A mark at verse N divides N-1 from N, so this mark lies on the seam 22:19/22:20 that the row's strongest_rejected_alternative weighs and rejects without naming the mark: '%s'" % sent("W10-009", "strongest_rejected_alternative", "A seam at 22:19/22:20 was weighed"),
    "Row W10-008 states a conclusion for its interior mark: '%s'" % sent("W10-008", "boundary_rationale", "records an RP pilcrow at 22:17"),
    "Class note (work/s06_build.py, sentences 'records an RP pilcrow at C:V' with no conclusion in or after them): %d such disclosures in the part, %s; a conclusion is stated only at %s. They are reported here once and listed in unresolved_uncertainty." % (len(NOCONC), "; ".join(NOCONC), "; ".join(CONC))],
    corr=("boundary_rationale", "pmarks_Rev.json records an RP pilcrow at 22:20, inside the row (EXTRACTED).", "pmarks_Rev.json records an RP pilcrow at 22:20, inside the row, an interior mark that informs and does not decide (EXTRACTED)."))
TIERNOTE = {
 "W10-002": "The label is a syntactic function ('purpose clause'), not one of the four kinds §8 rule 3 names, so this is a CONCERN: the layer supports the construction (a conjunction and a subjunctive) at REPORTED, and 'purpose' is a reading of it.",
 "W10-010": "22:21 has no verb in either edition and no token of the verse carries grammatical person in the layer, so 'in the third person' is a reading of the clause; the layer verdict is UNAVAILABLE, which is never evidence against the claim."}
for rid in IDS:
    inst = TIERINST.get(rid)
    if not inst: continue
    ev = []
    for rec in inst:
        lr = "; ".join("%s %s=%s tier %s (%s)" % (x["row"], x["field"], (pc(words[x["row"]]) if x["row"] in words and x["field"] == "parse_code" else "see row"), x["tier"], x["src"]) for x in rec["layer_rows"][:8])
        ev.append("%s %s, tier word %s on a sentence that carries a grammatical label or a lemma identification: '%s' Layer rows: %s%s." % (rid, rec["claim"]["field"], tierword(rec["claim"]["text"]), rec["claim"]["text"], lr, " (and %d more)" % (len(rec["layer_rows"]) - 8) if len(rec["layer_rows"]) > 8 else ""))
    ev.append("§8 rule 3, as copied in the brief: '%s' Lens step 7: '%s'. Lens step 8: '%s'. The layer now staged gives these labels at REPORTED at most (the case element of the SBLGNT case-V tokens at ASSUMED), below the EXTRACTED or MEASURED the sentence carries. The quotations in these sentences are exact (step 1); only the tier word standing over the label is at issue." % (RULE3, STEP7, STEP8))
    if rid in TIERNOTE: ev.append(TIERNOTE[rid])
    nf = len(set(r_["claim"]["field"] for r_ in inst))
    FD["F_%s_tier" % rid[-3:]] = dict(row_id=rid, field=inst[0]["claim"]["field"], kind=TIERKIND.get(rid, "DEFECT"), tier="tier", evidence=ev, corr=None,
        reason="The class stands in %d sentence(s) of this row across %d field(s); each needs its tier word changed or the sentence split, and whether a label becomes INFERRED (§8 rule 3) or REPORTED with the layer row named (lens step 7, OW-18) is the BOSS's ruling, so no single old/new pair installs the fact." % (len(inst), nf))
ORDER = sorted(FD.keys(), key=lambda k: (IDS.index(FD[k]["row_id"]), list(FD.keys()).index(k)))
FID = {k: "L2-W10-%03d" % (i + 1) for i, k in enumerate(ORDER)}
def subst(s):
    for k, v in FID.items(): s = s.replace("{" + k + "}", v)
    return s
findings = []
for k in ORDER:
    d = FD[k]; r = R[d["row_id"]]
    f = collections.OrderedDict(id=FID[k], row_id=d["row_id"], field=d["field"], kind=d["kind"], tier=d["tier"], evidence=[subst(e) for e in d["evidence"]])
    if d["corr"]:
        fl, old, new = d["corr"]; cur = r[fl]
        if isinstance(cur, str):
            if cur.count(old) != 1: diag("CORRECTION old count", k, cur.count(old))
        elif cur != old: diag("CORRECTION old != whole value", k)
        f["exact_correction"] = {"field": fl, "old": old, "new": new}
    else:
        f["exact_correction"] = None; f["no_correction_reason"] = d["reason"]
    if d["field"] not in FIELDS23: diag("FIELD not in 23", k, d["field"])
    findings.append(f)
for rid in IDS:
    for rec in LR[rid]:
        if rec["finding_id"]:
            if rec["finding_id"] not in FID: diag("UNKNOWN finding key", rec["finding_id"])
            rec["finding_id"] = FID.get(rec["finding_id"])

# ---------- per-row checks
def cv(x): return "%d:%d" % x
def seam(rid):
    if rid == "W10-001":
        return "Close of the unit before (21:8): the speech introduced at 21:5 runs to the end of the verse, %s (rp:Rev.21.8). Onset (21:9): %s (rp:Rev.21.9): the connective, then rp:Rev.21.9:1 (%s, layer REPORTED) with a new subject phrase; SBLGNT opens the verse with the same three words (accent-stripped comparison: %s). The Greek bears the seam: a narrative verb with a new subject after a speech, a signal of §8 rule 6." % (Wend(rp, 21, 8, 3), W(rp, 21, 9, 0, 2), cd("rp:21.9:1"), nwords(sbl[(21, 9)])[:3] == nwords(rp[(21, 9)])[:3])
    if rid == "W10-002":
        return "Close of the unit before (21:14): a descriptive clause ending %s (rp:Rev.21.14), with no act of the guide. Onset (21:15): %s (rp:Rev.21.15): the connective, then the articular participle rp:Rev.21.15:2 (%s) as subject and the finite verb rp:Rev.21.15:5 (%s); the grammatical subject changes to the one speaking with the seer. No particle, vocative or formula stands here; the Greek bears the seam only by the change of subject and act, which is what the row claims." % (Wend(rp, 21, 14, 3), W(rp, 21, 15, 0, 5), cd("rp:21.15:2"), cd("rp:21.15:5"))
    if rid == "W10-003":
        fp = [k for x in PART if (21, 15) <= x <= (21, 21) for k in VT("rp", x[0], x[1]) if (pc(words[k]) or "").startswith("V-") and parse(words[k])["person"] == "1"]
        return "Close of the unit before (21:21): a description ending %s (rp:Rev.21.21). Onset (21:22): %s (rp:Rev.21.22): the connective, a fronted object, the particle rp:Rev.21.22:2 (%s) and rp:Rev.21.22:3 (%s; twin %s, %s), first person singular in both editions' parsing. First-person verbs in RP 21:15-21:21 by the layer: %s. The Greek bears the seam moderately, by the return of the narrator's own verb and the change of topic, with no formula." % (Wend(rp, 21, 21, 3), W(rp, 21, 22, 0, 3), cd("rp:21.22:2"), cd("rp:21.22:3"), twin("rp:21.22:3"), cdt("rp:21.22:3"), fp or "none")
    if rid == "W10-004":
        return "Close of the unit before (21:27): an exception clause ending %s (rp:Rev.21.27). Onset (22:1): %s (rp:Rev.22.1): the connective, rp:Rev.22.1:1 (%s) and the pronoun rp:Rev.22.1:2 (%s); the subject is unexpressed and I read it as the guide of 21:9-21:10 and 21:15 (INFERRED). rp:Rev.22.1:1 has the lexeme key of rp:Rev.21.10:11 (%s) and the same parse code. The Greek bears the seam: a new narrated act of the guide after the description; nothing in the Greek tells against it." % (Wend(rp, 21, 27, 3), W(rp, 22, 1, 0, 2), cd("rp:22.1:1"), cd("rp:22.1:2"), SHOWKEY)
    if rid == "W10-005":
        return "Close of the unit before (22:5): the future rp:Rev.22.5:20 (%s) with the phrase %s (rp:Rev.22.5); no amen and no response follows. Onset (22:6): %s (rp:Rev.22.6): the connective and rp:Rev.22.6:1 (%s) with no expressed subject; SBLGNT prints another form at word 1 (sbl:Rev.22.6:1, %s, a sign site; lexeme keys %s and %s). As a row seam the Greek bears it: a speech formula after description. As a parent seam it is neutral: the unexpressed subject carries on from the guide and no new participant is named, which fits the C grade the strategy gives 22:5/22:6 and the rival the row keeps open." % (cd("rp:22.5:20"), Wend(rp, 22, 5, 5), W(rp, 22, 6, 0, 2), cd("rp:22.6:1"), cd("sbl:22.6:1"), lex("rp:22.6:1"), lex("sbl:22.6:1"))
    if rid == "W10-006":
        return "Close of the unit before (22:7): the beatitude clause ending %s (rp:Rev.22.7). Onset (22:8): %s (rp:Rev.22.8): the pronoun rp:Rev.22.8:0 (%s) and the name rp:Rev.22.8:1 (%s), then first-person verbs (rp:Rev.22.8:9 %s, rp:Rev.22.8:11 %s). The Greek bears the seam: the seer names himself and narrates in the first person after a saying, a signal of §8 rule 6." % (Wend(rp, 22, 7, 3), W(rp, 22, 8, 0, 1), cd("rp:22.8:0"), cd("rp:22.8:1"), cd("rp:22.8:9"), cd("rp:22.8:11"))
    if rid == "W10-007":
        return "Close of the unit before (22:9): the angel's speech ends on rp:Rev.22.9:24 (%s; twin %s). Onset (22:10): %s (rp:Rev.22.10), the three words that also open 22:9 (byte-equal to the first three words of rp:Rev.22.9: %s) and 22:6, again with no expressed subject, then rp:Rev.22.10:3 (%s) with rp:Rev.22.10:4 (%s). The Greek is neutral to against a seam here: a second speech formula with the same unexpressed subject reads most simply as the speaker of 22:9 going on. That matches the C grade and the rival the strategy records at 22:9/22:10; the row cannot move a parent seam and says so." % (cd("rp:22.9:24"), cdt("rp:22.9:24"), W(rp, 22, 10, 0, 2), W(rp, 22, 9, 0, 2) == W(rp, 22, 10, 0, 2), cd("rp:22.10:3"), cd("rp:22.10:4"))
    if rid == "W10-008":
        return "Close of the unit before (22:15): a list ending %s (rp:Rev.22.15). Onset (22:16): %s (rp:Rev.22.16): no connective at the head of the verse (word 0 is the pronoun rp:Rev.22.16:0, %s), the name rp:Rev.22.16:1 (%s), the verb rp:Rev.22.16:2 (%s) and a second-person plural addressee rp:Rev.22.16:7 (%s). The Greek bears the seam: self-naming, first person and a new addressee." % (Wend(rp, 22, 15, 3), W(rp, 22, 16, 0, 2), cd("rp:22.16:0"), cd("rp:22.16:1"), cd("rp:22.16:2"), cd("rp:22.16:7"))
    if rid == "W10-009":
        return "Close of the unit before (22:17): third-person imperatives close the response (rp:Rev.22.17:19, %s), ending %s (rp:Rev.22.17). Onset (22:18): %s (rp:Rev.22.18): no connective, the verb rp:Rev.22.18:0 (%s) with its pronoun rp:Rev.22.18:1 (%s). The Greek bears the seam by the change of person and the lack of a connective; it names no speaker." % (cd("rp:22.17:19"), Wend(rp, 22, 17, 3), W(rp, 22, 18, 0, 1), cd("rp:22.18:0"), cd("rp:22.18:1"))
    return "Close of the unit before (22:20): the token rp:Rev.22.20:7 (code %s, not decoded from the layer) and the response whose last two words are parsed vocative (rp:Rev.22.20:10 %s, rp:Rev.22.20:11 %s; the case element of the SBLGNT twins is ASSUMED in the layer). Onset (22:21): %s (rp:Rev.22.21): no connective, article and noun in the nominative (rp:Rev.22.21:0 %s, rp:Rev.22.21:1 %s) and no verb in either edition (%d RP tokens, %d SBLGNT tokens in the layer). The Greek bears the seam: a verbless benediction after a vocative response." % (cd("rp:22.20:7"), cd("rp:22.20:10"), cd("rp:22.20:11"), W(rp, 22, 21, 0, 1), cd("rp:22.21:0"), cd("rp:22.21:1"), len(VT("rp", 22, 21)), len(VT("sbl", 22, 21)))
ER = {e["row_id"]: [] for e in END}
for e in END: ER[e["row_id"]].append(e["tokens"])
NOTE8 = {
 "W10-006": "rp:Rev.22.8:12 and sbl:Rev.22.8:12 are different printed forms with no twin link; their lemma fields agree after NFC and they share a lexeme key, and the SBLGNT side's Strong's number is INFERRED in the layer.",
 "W10-007": "rp:Rev.22.11:7 and its twin carry lemma fields that differ after NFC (script test: %s) under the same lexeme key (%s and %s): two editions' lemma conventions, not a textual difference. rp:Rev.22.14:2 has no twin; SBLGNT prints another word there (sbl:Rev.22.14:2, a sign site) and the row argues from neither." % (nfc_lemma("rp:22.11:7") != unicodedata.normalize("NFC", (words[twin("rp:22.11:7")].get("lemma") or {}).get("value") or ""), lex("rp:22.11:7"), lexkeys(words[twin("rp:22.11:7")])),
 "W10-009": "rp:Rev.22.20:7 carries code %s, which the layer does not decode. The vocative case of sbl:Rev.22.20:9 and sbl:Rev.22.20:10 is ASSUMED in the layer (%s)." % (cd("rp:22.20:7"), fld(words[T("sbl:22.20:9")], "parse_decoded.assumed_elements.case.key")),
 "W10-010": "No token of 22:21 carries grammatical person in either edition; rp:Rev.22.21:10 carries code %s, which the layer does not decode." % cd("rp:22.21:10")}
CLOSED = {"the angel", "Jesus", "God", "John", "the Spirit and the bride", "the hearers' response", "the one seated on the throne"}
SPK = {}
STATS = collections.OrderedDict(); rows_checked = []
open(WORK + r"\items.jsonl", "w", encoding="utf-8", newline="\n").close()
saved = 0; G_RUNS = 0; G_MISS = 0
for rid in IDS:
    r = R[rid]; sp_ = span(r); texts = alltext(r); joined = "\n".join(texts)
    # 1 splices
    n = 0; miss = []; rpq = []; hows = collections.Counter()
    for s in texts:
        for run, cite, how in bind(s):
            n += 1; hows[how] += 1
            if not found(run, cite): miss.append((run, cite))
            if cite and cite[0] == "rp": rpq.append((run, (cite[1], cite[2])))
    G_RUNS += n; G_MISS += len(miss)
    if miss: diag("SPLICE MISS", rid, [(m_[1]) for m_ in miss][:5])
    if hows["none"]: diag("UNBOUND RUNS", rid, hows["none"])
    cited = sorted(set(x[1] for x in rpq))
    c1 = "%d Greek runs (SBLGNT signs kept inside a run) in the row's text fields and refs, each bound to the rp: or sbl: verse it cites: %d exact substrings of that verse line in Rev_rp.txt or Rev_sbl.txt, %d misses (work/s06_build.py). RP verses quoted: %s." % (n, n - len(miss), len(miss), fmt(cited))
    # 2 witness differences
    dn = r["device_notes"]; exp_s = [x for x in sp_ if x in PM_SIGNS]; exp_d = [x for x in sp_ if x in PM_DIFFS]
    m = re.search(r"SBLGNT sign verses in this span \(pmarks_Rev\.json\): ([0-9:, ]+?) \(EXTRACTED\)", dn)
    cl_s = sorted(V(x) for x in re.findall(r"\d+:\d+", m.group(1))) if m else ([] if re.search(r"records no SBL sign at", dn) else None)
    m = re.search(r"RP and SBLGNT wording differs at ([0-9:, and]+?) in this span", dn)
    cl_d = sorted(V(x) for x in re.findall(r"\d+:\d+", m.group(1))) if m else ([] if "lists neither verse among the RP and SBLGNT difference verses" in dn else None)
    if cl_s != exp_s: diag("SIGN LIST", rid, cl_s, exp_s)
    if cl_d is not None and cl_d != exp_d: diag("DIFF LIST", rid, cl_d, exp_d)
    need = []; und = []; tested = 0
    for run, x in rpq:
        if x in PM_DIFFS or x in PM_SIGNS:
            tested += 1; ok, on = contig(run, x[0], x[1])
            if (not ok) or on:
                need.append(x)
                if ("sbl:Rev.%d.%d" % x) not in joined: und.append((x, ok, on))
    if und: diag("UNDISCLOSED", rid, und)
    c2 = "Span %s: SBLGNT sign verses by pmarks_Rev.json: %s; the row lists %s. RP/SBLGNT difference verses by pmarks: %s; the row lists %s. %d RP quotations stand at sign or difference verses; %d of them fall on a sign or are not contiguous in SBLGNT (at %s), and for each the row prints SBLGNT's wording under an sbl: token of that verse (undisclosed: %d). No rival is rejected on a word SBLGNT lacks." % (
        r["span"], fmt(exp_s), "the same verses" if cl_s == exp_s else fmt(cl_s or []), fmt(exp_d), ("the same verses" if cl_d == exp_d else ("none as a bare list: the difference at %s is shown by quoting both wordings" % fmt(exp_d)) if cl_d is None else fmt(cl_d)), tested, len(need), fmt(set(need)), len(und))
    # 3 numbering
    toks = re.findall(r"\b(rp|sbl|web):Rev\.(\d+)\.(\d+)", joined); cnt = collections.Counter(t[0] for t in toks)
    bad = [t for t in toks if (int(t[1]), int(t[2])) not in WIT[t[0]]]; z = [t for t in toks if (t[1], t[2]) == ("12", "18")]
    if bad or z: diag("TOKEN PROBLEM", rid, bad, z)
    c3 = "Span %s is written on the WEB face at offset zero; its first and last verses exist on all three faces (%s). %d rp: tokens, %d sbl: tokens and %d web: tokens, each naming a verse its witness prints; none names 12:18. The two offset zones (12:18, 13:1) and the standing clause lie outside chapters 21-22, where web, RP and SBLGNT number alike (chapter 22 has 21 verses on each face)." % (r["span"], all(x in web and x in rp and x in sbl for x in (sp_[0], sp_[-1])), cnt["rp"], cnt["sbl"], cnt["web"])
    # 5 marks
    after = PART[PART.index(sp_[-1]) + 1] if sp_[-1] != PART[-1] else None
    dset = sp_ + ([after] if after else []); exp_p = [x for x in dset if x in PILC]
    rec_p = sorted(set(V(x) for x in re.findall(r"records an RP pilcrow at (\d+:\d+)", joined)))
    den_p = sorted(set(V(x) for x in re.findall(r"shows no RP pilcrow at (\d+:\d+)", joined)))
    if rec_p != exp_p: diag("PILCROW SET", rid, rec_p, exp_p)
    if [x for x in den_p if x in PILC]: diag("PILCROW DENIAL WRONG", rid, den_p)
    c5 = "Disclosure set %s%s: RP pilcrows by pmarks_Rev.json at %s; the row records pilcrows at %s and denies one at %s; every claim matches, and no mid-verse pilcrow stands in the part. A mark at verse N divides N-1 from N. SBLGNT signs are listed apart from pilcrows (step 2)." % (r["span"], (" plus the verse after, %s" % cv(after)) if after else " (the book's last verse; none after)", fmt(exp_p), fmt(rec_p), fmt(den_p))
    if rid in ("W10-003", "W10-004"): c5 += " The row draws a lowered confidence from the absent pilcrow at 22:1, a chapter's first verse: %s." % FID["F_003_conf" if rid == "W10-003" else "F_004_mark"]
    if rid == "W10-007": c5 += " The strongest_rejected_alternative uses the absent pilcrow at 22:12 as a ground against the rival seam: %s." % FID["F_007_mark"]
    if rid == "W10-009": c5 += " The interior pilcrow at 22:20 is disclosed with no stated conclusion: %s." % FID["F_009_mark"]
    # 6 versional face
    c6 = "No verse of %s is on the WEB departure list (rev_web_departures.v1.json: 9 entries, none inside 21:9-22:21, the nearest at 21:7; work/s04_analysis.py). The row holds %d web: tokens and offers no WEB wording as Greek evidence; RP is quoted as printed." % (r["span"], cnt["web"])
    if rid == "W10-007": c6 += " At 22:14 the WEB follows RP: Rev_web_clean.txt Rev.22.14 holds the word 'commandments': %s." % ("commandments" in web[(22, 14)])
    # 7 tiers, 8 layer
    inst = TIERINST.get(rid, []); recs = LR[rid]; vc = collections.Counter(x["verdict"] for x in recs)
    if inst:
        c7 = "%d sentence(s) carry a grammatical label or a lemma identification under the tier word EXTRACTED or MEASURED (fields: %s), where §8 rule 3 makes such a label INFERRED and the layer gives it at REPORTED at most: %s. Counts in the row name their script and readings name their file." % (len(inst), ", ".join(sorted(set(x["claim"]["field"] for x in inst))), FID["F_%s_tier" % rid[-3:]])
    else:
        c7 = "No person, mood or case label stands under EXTRACTED or MEASURED in this row: its grammatical labels carry INFERRED (%d labelled sentences re-checked in step 8). Counts name w10_measure.py and readings name their file." % len(recs)
    if rid in ("W10-003", "W10-004"): c7 += " The 2-verse count for the showing verb is MEASURED on the verb form, not on the verb: %s." % FID["F_003_only" if rid == "W10-003" else "F_004_only"] + " The row's citation of §6 for the guide's acts is confirmed: book_strategy_Rev.md line %d names the phrase at 21:10 and 22:1." % SG[0][0]
    c8 = "%d grammar, lemma or meaning claims re-checked against the word-study extract: %d HOLDS, %d CONFLICTS, %d UNAVAILABLE. Tokens read: %s." % (len(recs), vc["HOLDS"], vc["CONFLICTS"], vc["UNAVAILABLE"], ", ".join(sorted(set(t for x in recs for t in x["tokens"]), key=lambda k: (k.split(":")[0], [int(p) for p in re.findall(r"\d+", k)]))[:14]) + (" and more" if len(set(t for x in recs for t in x["tokens"])) > 14 else ""))
    cf = [x for x in recs if x["verdict"] == "CONFLICTS"]
    if cf: c8 += " CONFLICTS: lemma row %s gives the lexeme %s RP occurrences in the book (tier %s), against the row's count of 2: %s." % (SHOWKEY, SHOW_RP.get("count"), SHOWBO.get("tier"), cf[0]["finding_id"])
    if rid in ER: c8 += " Twin parse disagreement in this span at %s (case, gender or number): both parsings cited, neither chosen, listed in end_review; no claim of the row rests on it." % "; ".join(" / ".join(t) for t in ER[rid])
    if rid in NOTE8: c8 += " " + NOTE8[rid]
    c8 += " Bound: an English content word beside a quotation is re-checked only where one quoted word is glossed; signals entries restate rationale claims and are covered by those records."
    checks = [{"step": "1 Splices", "result": c1}, {"step": "2 Witness differences (§8 rule 10; C6)", "result": c2}, {"step": "3 Numbering and the standing clause", "result": c3},
              {"step": "4 The seam in Greek, from both sides", "result": seam(rid)}, {"step": "5 Marks in both directions (§8 rule 9; C8)", "result": c5}, {"step": "6 The versional face", "result": c6},
              {"step": "7 Tiers on Greek claims (§8 rule 3; C9)", "result": c7}, {"step": "8 Layer re-check (F-03)", "result": c8}]
    rc_ = {"row_id": rid, "checks": checks, "layer_recheck": recs}
    rows_checked.append(rc_)
    sp_list = re.findall(r"Speaker: (.+?) \(INFERRED\)", dn); okl = []
    for s in sp_list:
        if s.startswith("contested (") and s.endswith(")"): okl.append(all(p in CLOSED for p in s[len("contested ("):-1].split(" or ")))
        else: okl.append(s in CLOSED)
    SPK[rid] = (sp_list, all(okl))
    STATS[rid] = dict(runs=n, miss=len(miss), tested=tested, need=len(need), und=len(und), recs=len(recs), v=dict(vc), f=[f_["id"] for f_ in findings if f_["row_id"] == rid])
    with open(WORK + r"\items.jsonl", "a", encoding="utf-8", newline="\n") as fo:
        fo.write(json.dumps({"row_id": rid, "findings": [f_ for f_ in findings if f_["row_id"] == rid], "rows_checked": rc_}, ensure_ascii=False) + "\n")
    saved += 1
    nxt_ = IDS[saved] if saved < len(IDS) else "DONE"
    with open(WORK + r"\cursor.json", "w", encoding="utf-8", newline="\n") as fo:
        fo.write(json.dumps({"next": nxt_, "saved": saved}) + "\n")

# ---------- targets
parents = [(rid, R[rid]["parent_collection"] if isinstance(R[rid]["parent_collection"], str) else json.dumps(R[rid]["parent_collection"], ensure_ascii=False)) for rid in IDS]
naming = re.findall(r"NA28|Nestle|Textus|Majority|\bNU\b|\bTR\b", "\n".join("\n".join(alltext(r)) for r in rows))
tneed = sum(s["need"] for s in STATS.values()); tund = sum(s["und"] for s in STATS.values())
DOX = [(i_, l_.strip()) for i_, l_ in enumerate(SL, 1) if l_.startswith("| DOXOLOGY")]
DOXN, DOXL = DOX[0] if DOX else (0, "")
if not DOX: diag("DOXOLOGY matrix row not found")
target_answers = [
 {"target": TARGETS[0], "rows": IDS, "follows_disposition": True, "evidence": [
    "Parents: %s. check_tiling.py on the private copy: GREEN, 40 of 40 verses, 10 rows; no row straddles 22:5/22:6 or 22:9/22:10 (spans: %s)." % ("; ".join("%s %s" % (a, b[:3]) for a, b in parents), ", ".join(R[x]["span"].replace("Rev.", "").replace(".", ":") for x in IDS)),
    "Speakers in 22:6-22:21, each from the closed list of §8 rule 7 (checked by work/s06_build.py): %s. Each is followed by a Signal sentence that quotes RP, and every quoted run collates to the verse it cites (step 1)." % "; ".join("%s: %s%s" % (x, " | ".join(SPK[x][0]), "" if SPK[x][1] else " [NOT IN LIST]") for x in IDS[4:]),
    "Confidence is low at W10-005 (22:6-22:7: %s) and W10-009 (22:18-22:20, holding 22:18-22:19: %s), as the disposition expects." % (R["W10-005"]["confidence"], R["W10-009"]["confidence"]),
    "Greek note for the BOSS, no finding: the coming saying is written contested at 22:7 (W10-005) and Jesus at 22:12 (W10-007). In RP the saying at 22:7 follows a connective, %s (rp:Rev.22.7), and at 22:12 it opens the verse with none, %s (rp:Rev.22.12); both stand with no speech formula of their own after a formula whose subject is unexpressed. The Greek contradicts neither naming." % (W(rp, 22, 7, 0, 1), W(rp, 22, 12, 0, 1)),
    "The strategy's own list of contested verses has 22:7 and not 22:12 (book_strategy_Rev.md line 258): '%s'" % WHO]},
 {"target": TARGETS[1], "rows": ["W10-001", "W10-004"], "follows_disposition": True, "evidence": [
    "Marker: rev_device_inventory.json lists %s at 21:10 (work/s06_build.py); 21:10 is the second verse of P36, not its first (21:9). W10-001 says: '%s'" % (F2110, sent("W10-001", "boundary_rationale", "the EN_PNEUMATI formula")),
    "The row's quotation of the marker is an exact substring of rp:Rev.21.10, and the marker opens no row and no parent: it is carried as corroboration of the onset at 21:9.",
    "Hymns: no row of W10 is typed as a hymn (unit_type values: %s) and no row argues a hymn close. The strategy's list of ten hymns was not located by this lane's script search, so this half of the answer rests on the unit types and on the one closing-family phrase in the part." % ", ".join("%s %d" % kv for kv in sorted(collections.Counter(r["unit_type"] for r in rows).items())),
    "That phrase stands at 22:5, a candidate seam (rev_device_inventory.json lists %s at 22:5). W10-004 does not let it close a unit by itself: '%s'" % (fam_at(22, 5), sent("W10-004", "boundary_rationale", "a member phrase of the DOXOLOGY family")),
    "The strategy's device matrix row for that family (book_strategy_Rev.md line %d): '%s'" % (DOXN, DOXL)]},
 {"target": TARGETS[2], "rows": [rid for rid in IDS if any(x in PM_SIGNS or x in PM_DIFFS for x in span(R[rid]))], "follows_disposition": True, "evidence": [
    "Every row lists its SBLGNT sign verses as bare locations and they equal pmarks_Rev.json (22 sign verses in 21:9-22:21; own recount from Rev_sbl.txt bytes: %d); rows W10-006 and W10-008 state that their spans hold none." % len(my_signs),
    "%d RP quotations across the part fall on a sign or are not contiguous in SBLGNT; each is disclosed with SBLGNT's wording under an sbl: token, signs kept (undisclosed: %d; work/s06_build.py, accent-stripped word comparison of Rev_rp.txt and Rev_sbl.txt)." % (tneed, tund),
    "22:14: W10-007 prints both wordings and argues from neither: '%s'" % sent("W10-007", "device_notes", "the row argues nothing from either wording"),
    "The WEB follows RP at 22:14: Rev_web_clean.txt Rev.22.14 holds 'commandments': %s. No row names the Nestle-Aland text or another unstaged edition as a witness (tokens NA28, Nestle, Textus, Majority, NU, TR found in the rows: %d)." % ("commandments" in web[(22, 14)], len(naming))]}]

# ---------- tool runs, uncertainty, deliverable
COPY = "<OUT>/work/W10_rows.jsonl"
tool_runs = [
 {"tool": "work/s01_pins.py", "args": "none (hashes the 26 pinned inputs of the brief; copies the rows to work/W10_rows.jsonl)", "rc": 0, "result": "26 of 26 digests matched; private copy sha256 %s, 10 rows, 0 CR bytes" % ROWS_PIN},
 {"tool": "run_validator_suite.py (pinned path)", "args": COPY, "rc": 0, "result": "hard_status GREEN; nfd_hard_e01 false; triage_flags 385; dead_members none; citation_sweep GREEN, greek_normalize_dryrun ok=175 fixed=0 defects=0, web_quotes GREEN, refs_mirror FLAGS (worklist 15, reconciled true), mark_symmetry GREEN, universals FLAGS, register FLAGS, ngram7 GREEN, cap_sweep GREEN, role_tokens GREEN, placeholders GREEN; wrote W10_rows.jsonl.validator_report.json beside the copy"},
 {"tool": "check_tiling.py (pinned path)", "args": COPY + " --range Rev.21.9-Rev.22.21", "rc": 0, "result": "GREEN; 40 of 40 verses; 10 decisions; no problems"},
 {"tool": "citation_sweep.py (pinned path)", "args": COPY, "rc": 0, "result": "GREEN; 0 problems; 0 nfd_degraded; 0 sbl_sigla_stripped; 0 zone_ref_warns"},
 {"tool": "check_marks.py (pinned path)", "args": COPY, "rc": 0, "result": "GREEN; 10 rows citing marks; 0 flags; 0 warns"},
 {"tool": "_validate_writer_part_rev.py (pinned path)", "args": COPY + " --part W10", "rc": 0, "result": "GREEN; tiling EXACT; confidence spread low 2, medium 2, medium_low 6, high 0"},
 {"tool": "work/s02_struct.py", "args": "none", "rc": 0, "result": "read pmarks, departures, device inventory, strategy plan, offset map, the three rulings and the extract header for chapters 21-22; RP pilcrows at 21:9, 22:6, 22:8, 22:10, 22:16, 22:17, 22:18, 22:20, 22:21; 0 mid-verse; 0 WEB departures and 0 offset zones in the part"},
 {"tool": "work/s03_dump.py", "args": "none", "rc": 0, "result": "wrote a readable dump of the 10 rows and the RP, SBLGNT and WEB lines of 21:8-22:21 to work/"},
 {"tool": "work/s04_analysis.py", "args": "none", "rc": 0, "result": "163 sign-aware Greek quotations bound to their cited verse, 0 not exact; 90 RP quotations at sign or difference verses tested, all non-contiguous ones disclosed; re-measures of the rows' counts equal (21:9 with 17:1: 12; 22:9 with 19:10: 13; 22:6 with 1:1: 9; 22:5 with 21:25: 3). Two reader faults of this script were corrected in s05: its parse reader misread two RP imperative codes at 22:11 as number disagreements, and its token index list was partly wrong"},
 {"tool": "work/s05_probe.py", "args": "none", "rc": 0, "result": "corrected parse table for the tokens the rows' grammar claims rest on; 3 twin pairs disagree in gender (21:15 word 8; 22:19 words 29 and 30); 2 SBLGNT case-V tokens at 22:20 with the case element ASSUMED"},
 {"tool": "work/s06_patch.py, work/s06_patch2.py, work/s06_patch3.py", "args": "none", "rc": 0, "result": "exact text replacements, each with its expected count, in this lane's own work/s06_build.py between its runs (7 sites and a spot-check block; 14 sites and a second spot-check block; 9 wording sites and a third spot-check block)"},
 {"tool": "work/s06_build.py", "args": "none", "rc": 0, "result": "PLACEHOLDER"}]
STRATNOTE = ("A script search of the strategy for a sentence holding both 'guide' and 'turn' finds line %d: '%s'" % (SG[0][0], SG[0][1][:600])) if SG else "A script search of the strategy for a sentence holding both 'guide' and 'turn' found none, so this lens does not confirm the citation."
REP = json.load(open(WORK + r"\W10_rows.jsonl.validator_report.json", encoding="utf-8"))
def findk0(o, name, d=0):
    if isinstance(o, dict):
        if name in o: return o[name]
        if d < 3:
            for v in o.values():
                x = findk0(v, name, d + 1)
                if x is not None: return x
    return None
REG = findk0(REP, "register") or {}; UNI = findk0(REP, "universals") or {}; RM = findk0(REP, "refs_mirror") or {}
UNIW = collections.Counter(str(x.get("claim")) for x in (UNI.get("flags") or []) if isinstance(x, dict))
TRIAGENOTE = "register %s flags (%s); universals %s flags (%d on a denial with 'no', the others on the words %s); refs_mirror worklist %d citations, all in-span." % (REG.get("flag_count"), ", ".join("%s %d" % kv for kv in sorted((REG.get("by_class") or {}).items())), UNI.get("flag_count"), sum(n_ for c_, n_ in UNIW.items() if " no " in " " + c_ + " "), ", ".join(sorted(c_ for c_ in UNIW if " no " not in " " + c_ + " ")), len(RM.get("worklist_citations") or []))
unresolved = [
 {"what": "The strategy's list of ten hymns (second scrutiny target) was not located by this lane's script search of book_strategy_Rev.md; the hymn half of that answer rests on the part's unit types and on the one closing-family phrase at 22:5.", "why_it_matters": "If one of the ten listed hymns lay inside 21:9-22:21, that row's close would need re-reading against §8 rule 6; no row of the part is typed or argued as a hymn."},
 {"what": "§8 rule 9 says to state what is concluded from each disclosed mark. %d boundary or interior pilcrow disclosures in rows W10-004 to W10-010 state no conclusion (%s); only one is raised as a finding (%s), where the mark lies on a rejected rival seam." % (len(NOCONC), "; ".join(NOCONC), FID["F_009_mark"]), "why_it_matters": "If the BOSS reads the clause as binding on every disclosed mark, each of these sentences needs a short conclusion; if silent disclosure of a mark that agrees with the seam is enough, only the one finding stands."},
 {"what": "The validator suite's 385 triage flags (refs_mirror worklist 15, universals, register) were read only as class counts, not flag by flag: %s" % TRIAGENOTE, "why_it_matters": "A suite flag is a question, never a verdict; a register or universals flag this lens did not open could bear on wording that another lens owns."},
 {"what": "Several rejection sentences carry the tier word of the fact they cite (for example 'weighed and rejected because ... (EXTRACTED)') although the rejection is the writer's judgement. This lens raised tier findings only where a grammatical label stands under EXTRACTED or MEASURED.", "why_it_matters": "If the BOSS holds that a judgement sentence must carry INFERRED whatever fact it cites, more sentences in rows W10-004 to W10-010 are affected than the tier findings list."},
 {"what": "w10_measure.py, the writer's measuring script, is not among this lane's pinned inputs; its counts were re-measured with this lane's own scripts over Rev_rp.txt and Rev_sbl.txt and came out equal, but the script itself was not read.", "why_it_matters": "The MEASURED tier of those counts rests on a script this lens could not inspect; only the numbers are confirmed."}]
summary = {"defects": sum(1 for f in findings if f["kind"] == "DEFECT"), "concerns": sum(1 for f in findings if f["kind"] == "CONCERN"),
           "by_tier": {t: sum(1 for f in findings if f["tier"] == t) for t in ("byte", "row", "tier", "wording")}}
deliv = collections.OrderedDict([
 ("attempt_id", "rev_review_l2_w10_a1"), ("execution_id", "rev_review_l2_w10_a1#e1"), ("book", "Rev"), ("lane", "L2"), ("part", "W10"), ("model_ordered", "Fable"),
 ("rows_file", {"path": "Rev/writer_landed/W10/W10_rows.jsonl", "sha256": rows_sha}), ("rows_reviewed", IDS), ("findings", findings), ("rows_checked", rows_checked),
 ("target_answers", target_answers), ("tool_runs", tool_runs), ("greek_collation", {"strings_checked": 0, "all_found": False, "method": ""}), ("end_review", END),
 ("summary", summary), ("unresolved_uncertainty", unresolved),
 ("e19_selfreport", "No listing, no glob, no existence check and no recursive search was run. Every Read, Grep, Bash and script call named exact file paths written in the brief or files this lane created in its own OUT directory. Nothing was written outside OUT by this lane's tools or scripts; the harness itself saved three oversized command outputs in its own tool-results folder, which this lane did not open. No git, no receipt and no registry was touched."),
 ("limit", "one lens; candidate-only, non-authorizing research review")])
def collate(obj):
    n = 0; miss = []; hows = collections.Counter()
    def walk(o):
        nonlocal n
        if isinstance(o, str):
            for run, cite, how in bind(o):
                n += 1; hows[how] += 1
                if not found(run, cite): miss.append((cite, how, o[:60]))
        elif isinstance(o, dict):
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(obj); return n, miss, hows
n1, miss1, hows1 = collate(deliv)
deliv["greek_collation"] = {"strings_checked": n1, "all_found": not miss1,
    "method": "work/s06_build.py: every Greek-script run in every string of this deliverable (regex over the Greek and Greek Extended blocks, SBLGNT signs kept inside a run) is tested as an exact substring of the verse line it cites, in Rev_rp.txt for an rp: token and Rev_sbl.txt for an sbl: token, both loaded through rev_lib.load_witnesses; %d runs bound to the token that follows them, %d to the token that precedes them in the same string, %d with no token tested against every verse of both files; %d misses. The run is repeated on the bytes of the written file." % (hows1["next"], hows1["prev"], hows1["none"], len(miss1))}
tool_runs[-1]["result"] = "run 4 times (first run: 118 runs in the deliverable, 1 miss, a slice in this lane's own prose written without its token in parentheses and so bound to the wrong verse, corrected; second run: 119 runs, 0 misses; third run: 121 runs, 0 misses; the runs differ only by the patches named above); the final run built this deliverable; %d Greek runs in the 10 rows bound to their cited verse, %d misses; %d layer_recheck records; %d findings; end_review %d tokens; deliverable collation %d runs, %d misses" % (G_RUNS, G_MISS, sum(len(v) for v in LR.values()), len(findings), len(END), n1, len(miss1))
DP = OUT + r"\lens_L2_W10.json"
with open(DP, "w", encoding="utf-8", newline="\n") as fo:
    fo.write(json.dumps(deliv, ensure_ascii=False, indent=1) + "\n")
b = open(DP, "rb").read(); back = json.loads(b.decode("utf-8")); n2, miss2, hows2 = collate(back)
# ---------- self-validation
for f in back["findings"]:
    if (f["exact_correction"] is None) != ("no_correction_reason" in f): diag("REASON RULE", f["id"])
    if not f["evidence"]: diag("NO EVIDENCE", f["id"])
for rc_ in back["rows_checked"]:
    if len(rc_["checks"]) != 8: diag("CHECKS != 8", rc_["row_id"])
    for x in rc_["layer_recheck"]:
        if x["verdict"] not in ("HOLDS", "CONFLICTS", "UNAVAILABLE"): diag("VERDICT", rc_["row_id"])
        if x["verdict"] == "CONFLICTS" and not x["finding_id"]: diag("CONFLICT without finding", rc_["row_id"])
        if not x["claim"]["text"]: diag("EMPTY CLAIM", rc_["row_id"])
        if any(l["tier"] is None for l in x["layer_rows"]): diag("NULL TIER in layer_rows", rc_["row_id"], x["claim"]["text"][:40])
if (n2, len(miss2)) != (n1, len(miss1)): diag("COLLATION differs on file", n2, len(miss2))
if len(TARGETS) != 3: diag("TARGETS", len(TARGETS))
# ---------- side probes for my reading
P = print
try:
    sl = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
    k = 0
    for i, l in enumerate(sl, 1):
        if re.search(r"\bturns?\b", l) and re.search(r"guide|21:10|22:1\b|show", l) and k < 6: P("STRAT L%d: %s" % (i, l[:420])); k += 1
    k = 0
    for i, l in enumerate(sl, 1):
        if re.search(r"hymn", l, re.I) and re.search(r"\bten\b|19:1|15:3", l) and k < 3: P("HYMN L%d: %s" % (i, l[:520])); k += 1
    P("STRAT L258:", sl[257][:330])
except Exception as e: P("STRAT PROBE EXC", repr(e)[:200])
try:
    rep = json.load(open(WORK + r"\W10_rows.jsonl.validator_report.json", encoding="utf-8"))
    def findk(o, name, d=0):
        if isinstance(o, dict):
            if name in o: return o[name]
            if d < 3:
                for v in o.values():
                    x = findk(v, name, d + 1)
                    if x is not None: return x
        return None
    for name in ("register", "universals", "refs_mirror"):
        v = findk(rep, name)
        if isinstance(v, dict):
            P("TRIAGE %s keys=%s by_class=%s" % (name, list(v.keys())[:10], json.dumps(v.get("by_class") or v.get("counts") or {}, ensure_ascii=False)[:420]))
            fl = v.get("flags") or v.get("worklist_citations") or []
            if isinstance(fl, list) and fl:
                cc = collections.Counter(str((x.get("class") or x.get("kind") or x.get("rule") or x.get("check") or x.get("word")) if isinstance(x, dict) else "str") for x in fl)
                P("   n=%d classes=%s first=%s" % (len(fl), dict(cc.most_common(8)), json.dumps(fl[0], ensure_ascii=True)[:300]))
except Exception as e: P("TRIAGE PROBE EXC", repr(e)[:200])
for i_, p_ in SG[:3]: P("SG L%d: %s" % (i_, p_[:520]))
P("WHO:", WHO[:300], "| greek in WHO:", bool(RUN.search(WHO)))
k = 0
for i, l in enumerate(SL, 1):
    if re.search(r"hymn", l, re.I) and len(re.findall(r"\d+:\d+", l)) >= 8 and k < 1: P("HL L%d: %s" % (i, l[:420])); k += 1
P("UNIV:", dict(UNIW))
P("=== DIAG (%d)" % len(DIAG))
for d_ in DIAG[:70]: P("  " + d_[:340])
P("=== ROWS")
for rid, s in STATS.items(): P("  %s runs=%d miss=%d tested=%d need=%d und=%d recs=%d %s findings=%s" % (rid, s["runs"], s["miss"], s["tested"], s["need"], s["und"], s["recs"], s["v"], s["f"]))
P("=== FINDINGS")
for f in findings: P("  %s %s %s %s %s corr=%s" % (f["id"], f["row_id"], f["field"], f["kind"], f["tier"], "yes" if f["exact_correction"] else "null"))
P("summary", json.dumps(summary), "| end_review", [e["tokens"] for e in END])
P("targets", [t[:40] for t in TARGETS])
P("collation runs=%d miss=%d hows=%s | file runs=%d miss=%d" % (n1, len(miss1), dict(hows1), n2, len(miss2)))
for m_ in miss1[:8]: P("  MISS", m_)
P("deliverable bytes=%d CR=%d sha256=%s" % (len(b), b.count(b"\r"), hashlib.sha256(b).hexdigest()))
P("cursor", open(WORK + r"\cursor.json", encoding="utf-8").read().strip(), "| items lines", sum(1 for _ in open(WORK + r"\items.jsonl", encoding="utf-8")))

def cut(s, n=420): return s if len(s) <= n else s[:n] + "..."
F = back["findings"]; SPOT = []
SPOT.append("F1.new[1]: " + back["findings"][0]["exact_correction"]["new"][1])
SPOT.append("F4.ev2: " + cut(F[3]["evidence"][2], 470))
SPOT.append("F10.ev0: " + cut(F[9]["evidence"][0], 430))
SPOT.append("END0: " + cut(back["end_review"][0]["what"], 380))
SPOT.append("W10-005 c4: " + cut(back["rows_checked"][4]["checks"][3]["result"], 430))
SPOT.append("LR: " + cut(json.dumps(back["rows_checked"][8]["layer_recheck"][7], ensure_ascii=False), 520))
SPOT.append("UNRES0: " + cut(back["unresolved_uncertainty"][0]["what"], 520))
SPOT.append("UNRES2: " + cut(back["unresolved_uncertainty"][2]["what"], 330))
SPOT.append("T1.ev3: " + cut(back["target_answers"][0]["evidence"][3], 430))
open(WORK + r"\s06_spot.txt", "w", encoding="utf-8", newline="\n").write("\n".join(SPOT) + "\n")

SP2 = []
for e_ in back["target_answers"][1]["evidence"]: SP2.append("T2: " + cut(e_, 400))
SP2.append("F4.ev3: " + cut(F[3]["evidence"][3], 300))
SP2.append("TIERLAST: " + cut(F[9]["evidence"][-1], 900)[-330:])
for u_ in back["unresolved_uncertainty"]: SP2.append("UNRES: " + cut(u_["what"], 330))
SP2.append("W10-010 c2: " + cut(back["rows_checked"][9]["checks"][1]["result"], 520))
SP2.append("W10-004 c5: " + cut(back["rows_checked"][3]["checks"][4]["result"], 520))
SP2.append("W10-003 c7: " + cut(back["rows_checked"][2]["checks"][6]["result"], 520))
SP2.append("W10-007 c8: " + cut(back["rows_checked"][6]["checks"][7]["result"], 700))
SP2.append("TOOL last: " + cut(back["tool_runs"][-1]["result"], 500))
open(WORK + r"\s06_spot2.txt", "w", encoding="utf-8", newline="\n").write("\n".join(SP2) + "\n")

SP3 = []
SP3.append("W10-007 c8 tail: " + back["rows_checked"][6]["checks"][7]["result"][-560:])
SP3.append("W10-010 c2 mid: " + back["rows_checked"][9]["checks"][1]["result"][150:330])
SP3.append("E19: " + back["e19_selfreport"])
SP3.append("TOOL -2: " + back["tool_runs"][-2]["result"])
SP3.append("TOOL -1: " + cut(back["tool_runs"][-1]["result"], 640))
SP3.append("T1.ev1: " + cut(back["target_answers"][0]["evidence"][1], 620))
SP3.append("NOT IN LIST present: %s | summary %s | findings %d | rows_checked %d | layer records %d" % ("NOT IN LIST" in b.decode("utf-8"), json.dumps(back["summary"]), len(back["findings"]), len(back["rows_checked"]), sum(len(x["layer_recheck"]) for x in back["rows_checked"])))
open(WORK + r"\s06_spot3.txt", "w", encoding="utf-8", newline="\n").write("\n".join(SP3) + "\n")
