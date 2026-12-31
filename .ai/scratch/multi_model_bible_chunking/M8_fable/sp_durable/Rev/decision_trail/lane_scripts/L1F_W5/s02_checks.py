# s02_checks.py -- lane L1F / part W5: byte, device, mark, convention and lexicon checks.
# Reads pinned inputs by exact path; writes only OUT\work\s02_report.txt.
import importlib.util, json, re, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W5\work"

spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec)
sys.modules["rev_lib"] = rev_lib
spec.loader.exec_module(rev_lib)
greek_lib = sys.modules.get("greek_lib")

rep = []


def out(s=""):
    rep.append(str(s))


W = rev_lib.load_witnesses()
RP, SBL = W["rp"], W["sbl"]
WEB = rev_lib.load_web_clean()
PM = rev_lib.load_pmarks()
INV = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
PLAN = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
DEP = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
rows = [json.loads(x) for x in open(WORK + r"\W5_rows.jsonl", encoding="utf-8").read().split("\n") if x.strip()]
out("witness keys %s | rp verses %d sbl %d web %d" % (sorted(W.keys()), len(RP), len(SBL), len(WEB)))

LV = rev_lib.LAST_VERSE


def nxt(k):
    c, v = k
    return (c, v + 1) if v < LV[c] else (c + 1, 1)


def prv(k):
    c, v = k
    return (c, v - 1) if v > 1 else (c - 1, LV[c - 1])


def span_of(r):
    m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$", r["span"])
    a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
    vs, k = [], a
    while True:
        vs.append(k)
        if k == b:
            break
        k = nxt(k)
    return a, b, vs


def cv(k):
    return "%d:%d" % k


def key(ref):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", ref)
    return (int(m.group(1)), int(m.group(2)))


CSC = INV["citation_sweep_constants"]
FAM = {}
for k_, v_ in CSC.items():
    if k_.endswith("_PAIRS") and not k_.endswith("_SBL_ONLY_PAIRS") and isinstance(v_, list):
        for p in v_:
            FAM.setdefault((p[0], p[1]), []).append(k_[:-6])
ROLE = CSC["family_role"]
RPSTART = set(key(x) for x in PM["rp_paragraph_starts"])
RPMID = set(key(x) for x in PM["rp_paragraph_midverse"])
SIGN = set(key(x) for x in PM["sbl_variant_sites"])
DIFF = set(key(x) for x in PM["rp_sbl_differences"])
FOOT = set(key(x) for x in PM["web_footnote_verses"])
DEPS = {key(d["ref"]): d for d in DEP["departure_list"]}
out("chapter-first verses carrying an RP verse-start pilcrow: %s (of %d starts)" % ([cv(k) for k in sorted(RPSTART) if k[1] == 1], len(RPSTART)))
cno = PLAN["cal_no_onset"]
CNO = set()
for x in cno["verses_web"]:
    m = re.match(r"(?:Rev\.)?(\d+)[:.](\d+)$", str(x))
    CNO.add((int(m.group(1)), int(m.group(2))))
out("cal_no_onset verses %d ; rule[:400]=%s" % (len(CNO), str(cno["rule"])[:400]))
out("plan parents P16-P19: %s" % [(p["id"], p["start"], p["end"], p["title"]) for p in PLAN["parents"] if p["id"] in ("P16", "P17", "P18", "P19", "P20")])
out("plan part W5: %s" % [p for p in PLAN["parts"] if p["id"] == "W5"])
out("plan targets naming W5: %s" % [t for t in PLAN["scrutiny_targets"] if "W5" in t["disposition"]])
out("departures in 8:6-11:14: %s" % [(cv(k), d.get("class"), d.get("subclass"), d.get("disclosure_line")) for k, d in sorted(DEPS.items()) if (8, 6) <= k <= (11, 14)])

GL = "\u0370-\u03ff\u1f00-\u1fff"
GW = GL + "\u0300-\u036f\u02bc\u2019"
SG = "\u2e00-\u2e05"
GREEK = re.compile("[%s]*[%s][%s]*(?:[ ,.\u00b7;%s]+[%s][%s]*)*" % (SG, GL, GW, SG, GL, GW))
TOK = re.compile(r"(rp|sbl|web):Rev\.(\d+)\.(\d+)")
TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
PROSE = ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess")
ATTR = (INV["attribution"]["greek"], INV["attribution"]["english"])
UNIT = {"title", "epistolary_frame", "oracle", "proclamation", "vision_report", "audition", "throne_scene", "septet_member",
        "hymn", "dirge", "interpretation", "prophetic_act", "sign_narrative", "epilogue_exchange"}
GRADE = {(8, 6): "C", (8, 13): "C", (9, 13): "A", (10, 1): "B", (11, 15): "A"}  # parent opening verse -> grade (strategy sec. 5)

greek_total = greek_ok = 0
greek_fail = []
web_total = web_ok = 0
web_fail = []


def texts(r):
    for f in PROSE:
        yield f, r.get(f, "")
    for i, e in enumerate(r["boundary_evidence_refs"]):
        yield "boundary_evidence_refs[%d]" % i, e
    for i, e in enumerate(r["observed_substrate_signals"]):
        yield "observed_substrate_signals[%d]" % i, e


def check_greek(rid, f, t):
    global greek_total, greek_ok
    head = TOK.match(t) if f.startswith("boundary_evidence_refs") else None
    for m in GREEK.finditer(t):
        run = m.group(0)
        greek_total += 1
        after = TOK.search(t, m.end(), min(len(t), m.end() + 45))
        cands = []
        if after and t[m.end():after.start()].strip() in ("(", ""):
            cands.append(after)
        if head:
            cands.append(head)
        hit = None
        for c in cands:
            src = {"rp": RP, "sbl": SBL}.get(c.group(1))
            if src is None:
                continue
            if run in src.get((int(c.group(2)), int(c.group(3))), ""):
                hit = c.group(0)
                break
        if hit:
            greek_ok += 1
        else:
            where = [("rp:" + cv(k)) for k, x in RP.items() if run in x][:3] + [("sbl:" + cv(k)) for k, x in SBL.items() if run in x][:3]
            greek_fail.append((rid, f, run, [c.group(0) for c in cands], where))


def check_web(rid, f, t):
    global web_total, web_ok
    for m in re.finditer("\u201c([^\u201d]+)\u201d|(?<![A-Za-z])'([^']+)'(?![A-Za-z])", t):
        q = m.group(1) or m.group(2)
        web_total += 1
        near = TOK.search(t, m.end(), min(len(t), m.end() + 45))
        vs = [(int(near.group(2)), int(near.group(3)))] if near and near.group(1) == "web" else None
        found = [cv(k) for k, x in WEB.items() if rev_lib.web_quote_found(q, [x])]
        ok = bool(found) and (vs is None or cv(vs[0]) in found)
        if ok:
            web_ok += 1
        else:
            web_fail.append((rid, f, q, near.group(0) if near else None, found[:4]))
        out("  WEBQ %s %s q=%r token=%s found_in=%s" % (rid, f, q, near.group(0) if near else None, found[:4]))


LEX7 = re.compile(r"sequel|flashback|recapitulat|parallel account|cycle restart|interlude|interrupt|preterist|historicist|futurist|idealist|millenni|"
                  r"\b(?:Rome|Roman|Nero|papa\w*|Antichrist|Elijah|Moses|Enoch|Zerubbabel|Joshua|Israel|Jerusalem|church|Christ|Jesus|Satan|Apollyon|Abaddon)\b|"
                  r"\b(?:before|after|during|meanwhile|earlier|later|simultaneous\w*|chronolog\w*|fulfil\w*|histor\w*|future|again)\b", re.I)
LEX11 = re.compile(r"\b(?:Daniel|Ezekiel|Isaiah|Zechariah|Exodus|Kings|Joel|Jeremiah|Psalms?|Genesis|Amos|Old Testament|OT|allu\w+|echo\w*|Torah|prophets)\b")
ONLY = re.compile(r"\bonly\b|\balone\b|\bevery\b|\ball\b|\bnever\b|\bnowhere\b", re.I)
DEC = re.compile(r"(?<!Rev\.)(?<![\d.])\d+\.\d")

prev_last = None
for r in rows:
    rid = r["decision_id"]
    a, b, vs = span_of(r)
    p, n = prv(a), nxt(b)
    out("")
    out("##### %s %s type=%s conf=%s parent=%s idx=%s" % (rid, r["span"], r["unit_type"], r["confidence"], r["parent_collection"][:3], r["chunk_index_in_book"]))
    if prev_last is not None and nxt(prev_last) != a:
        out("  !! TILING gap/overlap after %s" % cv(prev_last))
    prev_last = b
    par = [q for q in PLAN["parents"] if q["id"] == r["parent_collection"][:3]][0]
    ps, pe = tuple(int(x) for x in par["start"].split(":")), tuple(int(x) for x in par["end"].split(":"))
    out("  parent %s %s-%s inside=%s title_match=%s unit_ok=%s" % (par["id"], par["start"], par["end"], ps <= a and b <= pe,
                                                              r["parent_collection"] == "%s (%s)" % (par["id"], par["title"]), r["unit_type"] in UNIT))
    out("  families: prev %s=%s | span %s | next %s=%s" % (cv(p), FAM.get(p, []), {cv(k): FAM[k] for k in vs if k in FAM}, cv(n), FAM.get(n, [])))
    out("  first verse %s in cal_no_onset=%s onset-role fams at first=%s ; closing fams at first=%s" % (
        cv(a), a in CNO, [f for f in FAM.get(a, []) if ROLE.get(f) == "onset_candidate"], [f for f in FAM.get(a, []) if ROLE.get(f) == "closing_candidate"]))
    trump = [cv(k) for k in vs if "TRUMPET" in FAM.get(k, [])]
    alltxt = " ".join(t for _, t in texts(r))
    out("  TRUMPET verses in span=%s ; septet_member=%s ; first-is-TRUMPET=%s ; 'series register' cited=%s" % (
        trump, r["unit_type"] == "septet_member", "TRUMPET" in FAM.get(a, []), bool(re.search("series register", alltxt, re.I))))
    g_on, g_cl = GRADE.get(a), GRADE.get(n)
    out("  parent-seam grades: onset %s close %s ; rival-named words=%s" % (g_on, g_cl, len(re.findall(r"rival", alltxt, re.I))))
    # signals
    bad, sig_seen = [], set()
    for s in r["observed_substrate_signals"]:
        m = re.match(r"(.+?) (\d+):(\d+)$", s)
        if not m:
            bad.append("UNPARSED " + s)
            continue
        name, k = m.group(1), (int(m.group(2)), int(m.group(3)))
        sig_seen.add((name, k))
        if name == "RP pilcrow":
            ok = k in RPSTART
        elif name == "SBLGNT sign":
            ok = k in SIGN
        elif name == "WEB departure":
            ok = k in DEPS
        else:
            ok = name in FAM.get(k, [])
        if not ok:
            bad.append("FALSE " + s)
    miss = ["%s %s" % (f, cv(k)) for k in vs for f in FAM.get(k, []) if (f, k) not in sig_seen]
    out("  signals false/unparsed=%s ; inventory hits in span not in signals=%s" % (bad, miss))
    # marks
    dn = r["device_notes"]
    sents = re.split(r"(?<=\))\.? (?=[A-Z])|(?<=\.) (?=[A-Z])", dn)
    facts = {cv(k): (k in RPSTART) for k in vs + [n]}
    said = {}
    for field in ("device_notes", "boundary_rationale", "strongest_rejected_alternative"):
        for s in re.split(r"(?<=\)) (?=[A-Z])|(?<=\.) (?=[A-Z])", r[field]):
            if re.search("pilcrow", s, re.I):
                neg = bool(re.search(r"\bno (?:RP )?pilcrow", s))
                for m in re.finditer(r"(?<![\d.:])(\d{1,2}):(\d{1,3})(?![\d:])", s):
                    said.setdefault(m.group(0), set()).add("no" if neg else "yes")
    mm = []
    for k_, has in facts.items():
        sd = said.get(k_, set())
        if has and "yes" not in sd:
            mm.append("pilcrow at %s not affirmed (said=%s)" % (k_, sorted(sd)))
        if (not has) and "yes" in sd and "no" not in sd:
            mm.append("pilcrow affirmed at %s but none in pmarks" % k_)
    edge_undisclosed = [k_ for k_ in (cv(a), cv(n)) if k_ not in said]
    out("  RP pilcrows span+next: %s ; mismatches=%s ; first/next not mentioned with a pilcrow word=%s ; mid-verse in span=%s" % (
        [k_ for k_, h in facts.items() if h], mm, edge_undisclosed, [cv(k) for k in vs if k in RPMID]))
    out("  chapter-first among {first,next}: %s ; disclaimer 'heads chapter' present=%s ; 'paragraph' sentences=%s" % (
        [cv(k) for k in (a, n) if k[1] == 1], bool(re.search(r"heads chapter", alltxt)),
        [s[:230] for f in PROSE for s in re.split(r"(?<=\)) (?=[A-Z])|(?<=\.) (?=[A-Z])", r.get(f, "")) if re.search(r"paragraph", s)]))
    signs = [cv(k) for k in vs if k in SIGN]
    sl = set()
    for s in re.split(r"(?<=\)) (?=[A-Z])|(?<=\.) (?=[A-Z])", dn):
        if re.search(r"sign", s) and re.search(r"sbl_variant_sites|SBLGNT sign verses|SBLGNT prints a sign|SBLGNT sign at", s):
            sl |= set(m.group(0) for m in re.finditer(r"(?<![\d.:])\d{1,2}:\d{1,3}(?![\d:])", s))
    out("  SBL sign verses in span=%s ; listed in device_notes=%s ; equal=%s ; rp/sbl difference verses in span=%s" % (
        signs, sorted(sl, key=lambda x: tuple(int(y) for y in x.split(":"))), set(signs) == sl, [cv(k) for k in vs if k in DIFF]))
    out("  departures in span=%s ; footnote verses in span=%s ; WEB attribution line present=%s ; Greek attribution present=%s" % (
        [cv(k) for k in vs if k in DEPS], [cv(k) for k in vs if k in FOOT], ATTR[1] in dn, ATTR[0] in dn))
    # quotes
    for f, t in texts(r):
        check_greek(rid, f, t)
        check_web(rid, f, t)
    # tiers / lexicon
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        t = r[f]
        for a_ in ATTR:
            t = t.replace(a_ + ".", "").replace(a_, "")
        for s in re.split(r"(?<=\)) (?=[A-Z])|(?<=[a-z\)'\u201d]\.) (?=[A-Z])", t):
            s = s.strip()
            if s and not TIER.search(s):
                out("  UNTIERED %s: %s" % (f, s[:260]))
            if len(TIER.findall(s)) > 1:
                out("  MULTI-TIER %s: %s" % (f, s[:200]))
    for f, t in texts(r):
        for rx, nm in ((LEX7, "C7"), (LEX11, "C11"), (DEC, "DEC")):
            for m in rx.finditer(t):
                out("  LEX %s %s [%s]: ...%s..." % (nm, f, m.group(0), t[max(0, m.start() - 70):m.end() + 60].replace("\n", " ")))
    out("  ONLY-words: %s" % [(f, m.group(0), t[max(0, m.start() - 50):m.end() + 40]) for f, t in texts(r) for m in ONLY.finditer(t)][:8])

out("")
out("GREEK runs checked %d ok %d fail %d" % (greek_total, greek_ok, len(greek_fail)))
for x in greek_fail:
    out("  GREEK FAIL %s" % (x,))
out("WEB quotes checked %d ok %d fail %s" % (web_total, web_ok, web_fail))

# specific measurements
out("")
out("=== measurements ===")
sk = greek_lib.skeleton
for nm, src in (("rp", RP), ("sbl", SBL)):
    res = []
    for k in [(8, 7), (8, 8), (8, 10), (8, 12), (9, 1), (9, 13), (11, 15)]:
        toks = sk(src[k]).split()
        res.append("%s:%s" % (cv(k), " ".join(toks[:5])))
    out("TRUMPET heads (%s skeleton, first 5 words): %s" % (nm, " | ".join(res)))
angel = RP[(8, 8)].split()[3]
out("slice rp 8:8 word4=%s ; in rp 8:7=%s ; in sbl 8:7=%s" % (angel, angel in RP[(8, 7)], angel in SBL[(8, 7)]))
mp = None
m_ = re.search(GREEK, [e for e in rows[5]["boundary_evidence_refs"] if e.startswith("rp:Rev.9.10")][0])
mp = m_.group(0)
out("phrase %s : rp verses=%s ; sbl verses=%s" % (mp, [cv(k) for k, x in sorted(RP.items()) if mp in x], [cv(k) for k, x in sorted(SBL.items()) if mp in x]))
last = RP[(8, 7)].rstrip(" .").split()[-1].strip(".,;\u00b7")
out("rp 8:7 last word %s count in verse=%d ; sbl 8:7 count=%d" % (last, RP[(8, 7)].count(last), SBL[(8, 7)].count(last)))
for r in rows:
    a, b, vs = span_of(r)
    fp = [cv(k) for k in vs if re.search(r"\b(?:ειδον|ηκουσα|ιδον)\b", sk(RP[k]))]
    out("%s type=%s : rp verses with eidon/ekousa (1sg/3pl form) in span=%s" % (r["decision_id"], r["unit_type"], fp))
for k in [(11, 3), (11, 4), (11, 5), (11, 6), (11, 7), (11, 8), (11, 9), (11, 10)]:
    toks = sk(RP[k]).split()
    out("first-person tokens rp %s: %s" % (cv(k), [t for t in toks if t in ("μου", "εγω", "μοι", "με", "εμου", "εμοι", "ημων", "ημιν")]))
out("")
out("=== verse texts ===")
for k in [(8, 6), (8, 7), (8, 13), (9, 1), (9, 12), (10, 7), (10, 9), (11, 1), (11, 3), (11, 4), (11, 6), (11, 7), (11, 11), (11, 12), (11, 13), (11, 14)]:
    out("rp %s\t%s" % (cv(k), RP[k]))
for k in [(8, 7), (11, 12), (11, 14)]:
    out("sbl %s\t%s" % (cv(k), SBL[k]))
for k in [(8, 6), (8, 7), (8, 13), (11, 12), (11, 14)]:
    out("web %s\t%s" % (cv(k), WEB[k]))

# word-study extract: sample word row and the 11:12 verb rows
out("")
out("=== word-study extract (fields only) ===")
ws = SP + r"\Rev\review\extracts\W5_word_study.v1.jsonl"
want = [RP[(11, 12)].split()[1], SBL[(11, 12)].split()[1].lstrip("\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05")]
shown = 0
with open(ws, encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 0:
            h = json.loads(line)
            out("header how=%s" % str(h.get("how"))[:500])
            out("header counts=%s verse_range=%s" % (str(h.get("counts"))[:300], h.get("verse_range")))
            continue
        if i == 1:
            out("sample word row: %s" % line[:900])
        if '"edition_word"' in line and ("11.12" in line[:200] or "11:12" in line[:200]) and any(w in line for w in want) and shown < 3:
            out("11:12 row: %s" % line[:1100])
            shown += 1

# tool outputs
out("")
out("=== tool outputs ===")
for nm in ("suite.out.txt", "tiling.out.txt", "check_marks.out.txt", "wpv.out.txt", "sweep.out.txt", "citation_sweep.err.txt"):
    try:
        t = open(WORK + "\\" + nm, encoding="utf-8", errors="replace").read()
        out("--- %s (%d chars) ---" % (nm, len(t)))
        out(t[-2600:] if nm != "wpv.out.txt" else t[-4500:])
    except Exception as e:
        out("--- %s unreadable: %r" % (nm, e))
try:
    cs = json.load(open(WORK + r"\citation_sweep.out.json", encoding="utf-8"))
    out("--- citation_sweep.out.json keys ---")
    for k_, v_ in cs.items():
        if isinstance(v_, (list, dict)):
            out("  %s: %s len=%d %s" % (k_, type(v_).__name__, len(v_), (json.dumps(v_, ensure_ascii=False)[:500] if len(v_) and k_ not in ("rows",) else "")))
        else:
            out("  %s: %r" % (k_, v_))
except Exception as e:
    out("citation_sweep.out.json unreadable: %r" % (e,))
try:
    vr = json.load(open(WORK + r"\W5_rows.jsonl.validator_report.json", encoding="utf-8"))
    out("--- validator_report keys %s ---" % list(vr.keys()))
    out("summary: %s" % json.dumps(vr.get("summary"), ensure_ascii=False)[:1500])
    mem = vr.get("members") or vr.get("results") or {}
    if isinstance(mem, dict):
        for k_, v_ in mem.items():
            out("  member %s: %s" % (k_, json.dumps(v_, ensure_ascii=False)[:420]))
    else:
        for v_ in mem:
            out("  member: %s" % json.dumps(v_, ensure_ascii=False)[:420])
except Exception as e:
    out("validator report unreadable: %r" % (e,))

with open(WORK + r"\s02_report.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(rep) + "\n")
print("s02 done: report lines", len(rep), "| greek", greek_total, greek_ok, len(greek_fail), "| web", web_total, web_ok, len(web_fail))
