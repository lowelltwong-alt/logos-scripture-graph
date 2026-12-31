"""Lane L1 W9 byte and form checks. Reads pinned files by exact path; writes only the summary file named on argv[1]."""
import json, re, sys, importlib.util

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W9\work"
ROWS = W + r"\W9_rows.jsonl"
OUT = sys.argv[1]
lines_out = []


def P(*a):
    lines_out.append(" ".join(str(x) for x in a))


spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rl)


def tsv(p):
    d, order = {}, []
    with open(SP + p, encoding="utf-8", newline="") as f:
        raw = f.read()
    assert "\r" not in raw
    for ln in raw.split("\n"):
        if not ln:
            continue
        k, t = ln.split("\t", 1)
        cv = tuple(int(x) for x in k.split(".")[1:])
        d[cv] = t
        order.append(cv)
    return d, order


RP, ORDER = tsv(r"\Rev\Rev_rp.txt")
SBL, _ = tsv(r"\Rev\Rev_sbl.txt")
LO, HI = ORDER.index((19, 9)), ORDER.index((21, 9))
WIN = ORDER[LO:HI + 1]

# WEB verses from the clean file (own parser, exact bytes)
WEB = {}
with open(SP + r"\Rev\Rev_web_clean.txt", encoding="utf-8", newline="") as f:
    raw = f.read()
assert "\r" not in raw
ch, cur = None, None
for ln in raw.split("\n"):
    m = re.match(r"===== REVELATION (\d+) =====", ln)
    if m:
        ch, cur = int(m.group(1)), None
        continue
    m = re.match(r"\[v\] (\d+) ?(.*)$", ln)
    if m:
        cur = (ch, int(m.group(1)))
        WEB[cur] = m.group(2)
        continue
    if cur and ln.startswith(" |"):
        WEB[cur] += " " + ln[2:].strip()
    elif cur and ln.startswith("¶ "):
        WEB[cur] += " " + ln[2:].strip()


def cvn(s):
    m = re.search(r"(\d+)[.:](\d+)$", str(s))
    return (int(m.group(1)), int(m.group(2))) if m else None


def inwin(cv):
    return cv in WIN


def fmt(cv):
    return "%d:%d" % cv


rows = [json.loads(l) for l in open(ROWS, encoding="utf-8") if l.strip()]

# ---------- A. Greek collation ----------
GR = r"[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05]"
GRUN = re.compile(GR + r"(?:[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05\u0300-\u036F’ʼ,·;.]|\s(?=[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05]))*")
CITE = re.compile(r"\s*”?\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
TOK = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)(?:-Rev\.(\d+)\.(\d+))?")


def strings(o, path=""):
    if isinstance(o, str):
        yield path, o
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from strings(v, "%s[%d]" % (path, i))
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from strings(v, k if not path else path + "." + k)


n_runs, n_ok, fails, all_runs = 0, 0, [], []
for r in rows:
    for path, s in strings(r):
        tokm = TOK.match(s) if path.startswith("boundary_evidence_refs") else None
        for m in GRUN.finditer(s):
            run = m.group(0).rstrip(" ,.;·")
            n_runs += 1
            after = s[m.end():]
            c = CITE.match(after)
            where = None
            if c:
                wit = RP if c.group(1) == "rp" else SBL
                cv = (int(c.group(2)), int(c.group(3)))
                ok = run in wit.get(cv, "")
                where = "%s %s" % (c.group(1), fmt(cv))
            elif tokm:
                wit = RP if tokm.group(1) == "rp" else SBL
                a = (int(tokm.group(2)), int(tokm.group(3)))
                b = (int(tokm.group(4)), int(tokm.group(5))) if tokm.group(4) else a
                vs = ORDER[ORDER.index(a):ORDER.index(b) + 1]
                hits = [v for v in vs if run in wit.get(v, "")]
                ok = bool(hits)
                where = "%s token %s found %s" % (tokm.group(1), fmt(a), [fmt(h) for h in hits])
            else:
                hits = [v for v in WIN if run in RP[v]] + [("sbl",) + v for v in WIN if run in SBL[v]]
                ok = bool(hits)
                where = "uncited; found %s" % hits
            all_runs.append((r["decision_id"], path, run, where, ok))
            if ok:
                n_ok += 1
            else:
                fails.append((r["decision_id"], path, run, where))
P("A. GREEK RUNS:", n_runs, "byte-found in cited witness verse:", n_ok, "failures:", len(fails))
for f_ in fails:
    P("  FAIL", f_)
for x in all_runs:
    if x[3].startswith("uncited") or "token" in x[3]:
        P("  note", x[0], x[1], x[2][:50], x[3])

# ---------- B. WEB quotes ----------
P("B. WEB QUOTES")
for r in rows:
    for path, s in strings(r):
        for m in re.finditer(r"'([^']*[A-Za-z][^']*)'|“([^”]*[A-Za-z][^”]*)”", s):
            q = m.group(1) or m.group(2)
            ex = [fmt(v) for v in WIN if q in WEB.get(v, "")]
            nofn = [fmt(v) for v in WIN if q in WEB.get(v, "").replace("[fn]", "")]
            P("  ", r["decision_id"], path, repr(q), "exact:", ex, "fn-stripped:", nofn)
P("  WEB 20:13 =", WEB.get((20, 13)))
P("  WEB 21:7 =", WEB.get((21, 7)))

# ---------- C. Device inventory hits in window ----------
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
P("C. DEVICE HITS (formulae, RP verses in 19:9-21:9)")
byv = {}
for key, e in inv["formulae"].items():
    for v in e.get("verses_rp", []):
        cv = cvn(v)
        if cv and inwin(cv):
            byv.setdefault(cv, []).append("%s/%s" % (e.get("family"), key))
    rp_set = {cvn(v) for v in e.get("verses_rp", [])}
    for v in e.get("verses_sbl", []):
        cv = cvn(v)
        if cv and inwin(cv) and cv not in rp_set:
            byv.setdefault(cv, []).append("SBL-ONLY %s/%s" % (e.get("family"), key))
for cv in WIN:
    if cv in byv:
        P("  ", fmt(cv), sorted(byv[cv]))
csc = inv["citation_sweep_constants"]
P("C2. *_PAIRS in window")
for k, v in csc.items():
    if k.endswith("_PAIRS") and isinstance(v, list):
        hit = [x for x in v if cvn(x if not isinstance(x, list) else x[0]) and inwin(cvn(x if not isinstance(x, list) else x[0]))]
        if hit:
            P("  ", k, hit)
fm = csc.get("family_members", {})
for fam in ("TRUE_WORDS", "DOXOLOGY", "BEATITUDE", "VICTOR", "ALPHA_OMEGA", "GRAPSON", "AUDITION", "DEURO_DEIXO"):
    if fam in fm:
        P("  members", fam, json.dumps(fm[fam], ensure_ascii=False)[:200])

# ---------- D. Marks ----------
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
P("D. MARKS in window")
P("  rp_paragraph_starts:", [fmt(cvn(v)) for v in pm["rp_paragraph_starts"] if inwin(cvn(v))])
P("  rp_midverse:", [k for k in pm["rp_paragraph_midverse"] if inwin(cvn(k))])
P("  web_paragraph_starts:", [fmt(cvn(v)) for v in pm["web_paragraph_starts"] if inwin(cvn(v))])
P("  sbl_variant_sites:", [fmt(cvn(k)) for k in pm["sbl_variant_sites"] if inwin(cvn(k))])
P("  rp_sbl_differences:", [fmt(cvn(v)) for v in pm["rp_sbl_differences"] if inwin(cvn(v))])
P("  web_footnote_verses:", [fmt(cvn(k)) for k in pm["web_footnote_verses"] if inwin(cvn(k))])
RPP = {cvn(v) for v in pm["rp_paragraph_starts"]}
SIGN = {cvn(k) for k in pm["sbl_variant_sites"]}
DIFF = {cvn(v) for v in pm["rp_sbl_differences"]}

# ---------- E. Per-row: span, parent, marks disclosure, sign/diff lists ----------
PARENTS = {"P32": ((19, 11), (19, 21)), "P33": ((20, 1), (20, 10)), "P34": ((20, 11), (20, 15)), "P35": ((21, 1), (21, 8))}
UT = {"title", "epistolary_frame", "oracle", "proclamation", "vision_report", "audition", "throne_scene", "septet_member", "hymn", "dirge", "interpretation", "prophetic_act", "sign_narrative", "epilogue_exchange"}
P("E. PER ROW")
prev_end = None
for r in rows:
    m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$", r["span"])
    a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
    ia, ib = ORDER.index(a), ORDER.index(b)
    vs = ORDER[ia:ib + 1]
    pid = r["parent_collection"].split()[0]
    pa, pb = PARENTS[pid]
    inpar = ORDER.index(pa) <= ia and ib <= ORDER.index(pb)
    contig = prev_end is None or ORDER.index(prev_end) + 1 == ia
    prev_end = b
    need = [a] + [v for v in vs[1:]] + [ORDER[ib + 1]]
    exp_marks = {fmt(v): (v in RPP) for v in need}
    text = " ".join(s for _, s in strings(r))
    claimed_yes = set(re.findall(r"(?<!no )RP pilcrow at (\d+:\d+)", text))
    claimed_no = set(re.findall(r"no RP pilcrow at (\d+:\d+)", text))
    sl = re.search(r"SBLGNT sign verses in this span, from pmarks_Rev.json sbl_variant_sites: ([0-9:, ]+)", text)
    dl = re.search(r"RP and SBLGNT wording differs at ([0-9:, and]+?), from", text)
    sign_claim = set(re.findall(r"\d+:\d+", sl.group(1))) if sl else None
    diff_claim = set(re.findall(r"\d+:\d+", dl.group(1))) if dl else None
    P("  ", r["decision_id"], r["span"], len(vs), "v; parent", pid, "inside:", inpar, "contiguous:", contig, "unit_type ok:", r["unit_type"] in UT, "conf:", r["confidence"])
    P("     RP pilcrows expected (first, interior, after):", {k: v for k, v in exp_marks.items() if v}, "| claimed yes:", sorted(claimed_yes), "claimed no:", sorted(claimed_no))
    wrong_yes = [x for x in claimed_yes if cvn(x) not in RPP]
    wrong_no = [x for x in claimed_no if cvn(x) in RPP]
    missing = [k for k, v in exp_marks.items() if v and k not in claimed_yes]
    P("     wrong_yes:", wrong_yes, "wrong_no:", wrong_no, "undisclosed RP starts:", missing)
    P("     signs in span:", sorted(fmt(v) for v in vs if v in SIGN), "claimed:", sorted(sign_claim) if sign_claim is not None else None)
    P("     diffs in span:", sorted(fmt(v) for v in vs if v in DIFF), "claimed:", sorted(diff_claim) if diff_claim is not None else None)
    P("     signs-without-diff in span:", sorted(fmt(v) for v in vs if v in SIGN and v not in DIFF))
    P("     attribution greek:", inv["attribution"]["greek"] in text, "english:", inv["attribution"]["english"] in text)

# ---------- F. Stems (skeleton of RP) ----------
SK = {v: rl.skeleton(RP[v]) for v in WIN}
SKS = {v: rl.skeleton(SBL[v]) for v in WIN}
STEMS = {"seated καθημ": "καθημ", "name ονομ": "ονομ", "call καλουμ|καλειτ": r"καλουμ|καλειτ|κεκλητ", "mouth στοματ": "στοματ",
         "gather συναχθ|συνηγμ|συναγ": r"συναχθ|συνηγμ|συναγ", "flesh σαρκ": r"σαρκ|σαρξ", "bird ορνε": "ορνε",
         "beast θηρι": "θηρι", "false prophet ψευδοπροφητ": "ψευδοπροφητ", "dragon δρακ": "δρακ", "devil διαβολ": "διαβολ",
         "Satan σαταν": "σαταν", "thousand years χιλια ετη": "χιλια ετη", "lake λιμν": "λιμν", "judged εκριθ": "εκριθ",
         "new καιν": "καιν", "passed απηλθ": "απηλθ", "kai eidon": r"\bκαι ειδον\b", "eidon any": r"\bειδον\b"}
P("F. STEMS on RP skeleton, 19:9-21:9")
for name, pat in STEMS.items():
    P("  ", name, "RP:", [fmt(v) for v in WIN if re.search(pat, SK[v])], "SBL:", [fmt(v) for v in WIN if re.search(pat, SKS[v])])

# ---------- G. cal_no_onset, departures ----------
plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
P("G. cal_no_onset rule:", plan["cal_no_onset"]["rule"][:600])
P("   cal_no_onset in window:", [v for v in plan["cal_no_onset"]["verses_web"] if inwin(cvn(v))])
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
for e in dep["departure_list"]:
    s = json.dumps(e, ensure_ascii=False)
    refs = [cvn(x) for x in re.findall(r"\d+[:.]\d+", s)]
    if any(x and inwin(x) for x in refs):
        P("   DEP", s[:1200])

# ---------- H. Lexicons (C7, C11) and tiers ----------
BAN = r"\b(sequel|flashback|recapitulat\w*|parallel account|cycle|restart\w*|before|after|during|again|afterward\w*|later|earlier|subsequent\w*|meanwhile|precede\w*|follows?|then|next|first|millenni\w*|preterist|historicist|futurist|idealist|premillennial|amillennial|postmillennial|Christ|Jesus|Messiah|church|Rome|Roman|Nero|Antichrist|rapture|Armageddon|tribulation|Israel)\b"
BOOKS = r"\b(Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Samuel|Kings|Chronicles|Psalms?|Proverbs|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Zechariah|Malachi|Matthew|Mark|Luke|John|Romans|Corinthians|Hebrews|Enoch)\b"
TIER = re.compile(r"\b(MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\b")
P("H. LEXICON hits (prose fields, Greek stripped)")
PROSE = ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess", "boundary_evidence_refs", "observed_substrate_signals")
for r in rows:
    for path, s in strings(r):
        if not path.split("[")[0] in PROSE:
            continue
        s2 = GRUN.sub("<G>", s)
        for m in re.finditer(BAN, s2, flags=re.I):
            P("  ban?", r["decision_id"], path, m.group(0), "|", s2[max(0, m.start() - 50):m.end() + 40].replace("\n", " "))
        for m in re.finditer(BOOKS, s2):
            P("  book?", r["decision_id"], path, m.group(0), "|", s2[max(0, m.start() - 50):m.end() + 40])
        for m in re.finditer(r"(?<!Rev\.)(?<![\d.])\d+\.\d+", s2):
            P("  dotted?", r["decision_id"], path, m.group(0), "|", s2[max(0, m.start() - 30):m.end() + 10])
P("H2. SENTENCES WITHOUT A TIER WORD")
SPLIT = re.compile(r"(?<=[.)])\s+(?=[A-Z“\u0370-\u03FF\u1F00-\u1FFF0-9])")
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for sent in SPLIT.split(r[f]):
            if not TIER.search(sent) and not sent.startswith(("Greek witnesses:", "World English Bible")):
                P("  ", r["decision_id"], f, "|", GRUN.sub("<G>", sent)[:220])
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(lines_out) + "\n")
print("wrote", OUT, len(lines_out), "lines; greek runs", n_runs, "ok", n_ok, "fail", len(fails))
