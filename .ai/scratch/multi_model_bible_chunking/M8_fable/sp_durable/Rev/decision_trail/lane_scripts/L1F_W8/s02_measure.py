# L1F W8 measurement: tools on the private copy, quotation binding, devices, marks, re-measured counts.
import io
import json
import re
import subprocess
import sys
import unicodedata

SP = "C:\\wt\\logos-t423-m8-fable\\.ai\\scratch\\multi_model_bible_chunking\\M8_fable\\sp_durable"
OUT = "C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\436798171448\\scratchpad\\rev_r\\lane_L1F_W8"
WORK = OUT + "\\work"
TOOLS = SP + "\\Rev\\tools"
ROWS = WORK + "\\W8_rows.jsonl"

rep = io.StringIO()


def P(*a):
    rep.write(" ".join(str(x) for x in a) + "\n")


def trunc(s, n):
    s = s.rstrip("\n")
    return s if len(s) <= n else s[:n] + " ...[+%d]" % (len(s) - n)


def read_tsv(p):
    d = {}
    with open(p, "r", encoding="utf-8", newline="") as f:
        for line in f.read().split("\n"):
            if not line.strip():
                continue
            ref, _, text = line.partition("\t")
            m = re.match(r"Rev\.(\d+)\.(\d+)$", ref)
            d[(int(m.group(1)), int(m.group(2)))] = text
    return d


RP = read_tsv(SP + "\\Rev\\Rev_rp.txt")
SBL = read_tsv(SP + "\\Rev\\Rev_sbl.txt")
WIT = {"rp": RP, "sbl": SBL}
sys.path.insert(0, TOOLS)
import rev_lib  # noqa: E402

WEB = rev_lib.load_web_clean()
P("witness verses rp %d sbl %d web %d" % (len(RP), len(SBL), len(WEB)))

with open(ROWS, "r", encoding="utf-8", newline="") as f:
    rows = [json.loads(x) for x in f.read().split("\n") if x.strip()]


def js(p):
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f)


PM = js(SP + "\\Rev\\pmarks_Rev.json")
INV = js(SP + "\\Rev\\rev_device_inventory.json")
PLAN = js(SP + "\\Rev\\strategy_plan_Rev.json")
DEP = js(SP + "\\Rev\\rev_web_departures.v1.json")
ORDER = sorted(RP.keys())
IDX = {k: i for i, k in enumerate(ORDER)}


def strip(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return s.casefold().replace("ς", "σ")


def vs(k):
    return "%d:%d" % k


def span_of(r):
    m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$", r["span"])
    a = (int(m.group(1)), int(m.group(2)))
    b = (int(m.group(3)), int(m.group(4)))
    return ORDER[IDX[a]:IDX[b] + 1]


# ---------- 1. tools ----------
P("## TOOLS")
PY = sys.executable


def run(name, args, outname, timeout=900):
    cmd = [PY, "-B"] + args
    try:
        cp = subprocess.run(cmd, cwd=WORK, capture_output=True, timeout=timeout)
        out = cp.stdout.decode("utf-8", "replace")
        err = cp.stderr.decode("utf-8", "replace")
        rc = cp.returncode
    except Exception as e:  # noqa: BLE001
        out, err, rc = "", "EXC %r" % (e,), -99
    with open(WORK + "\\" + outname, "wb") as f:
        f.write((out + "\n--STDERR--\n" + err).replace("\r\n", "\n").encode("utf-8"))
    P("# %s rc=%s stdout_chars=%d stderr_chars=%d" % (name, rc, len(out), len(err)))
    return rc, out.replace("\r\n", "\n"), err.replace("\r\n", "\n")


rc, out, err = run("check_tiling", [TOOLS + "\\check_tiling.py", ROWS, "--range", "Rev.17.1-Rev.19.10"], "t_tiling.txt")
P(trunc(out.strip(), 900))
P("stderr:", trunc(err.strip(), 300))

rc, out, err = run("citation_sweep", [TOOLS + "\\citation_sweep.py", ROWS], "t_citation.txt")
try:
    cj = json.loads(out)
    for k, v in cj.items():
        if isinstance(v, (list, dict)):
            P("  %s: %s(%d) %s" % (k, type(v).__name__, len(v), trunc(json.dumps(v, ensure_ascii=False), 400) if 0 < len(v) <= 12 else ""))
        else:
            P("  %s: %s" % (k, trunc(str(v), 300)))
except Exception as e:  # noqa: BLE001
    P("  not JSON:", repr(e), trunc(out, 1200))
P("stderr:", trunc(err.strip(), 300))

rc, out, err = run("check_marks", [TOOLS + "\\check_marks.py", ROWS], "t_marks.txt")
P(trunc("\n".join(out.strip().split("\n")[-25:]), 2500))
P("stderr:", trunc(err.strip(), 300))

with open(SP + "\\Rev\\writer_lanes\\_validate_writer_part_rev.py", "r", encoding="utf-8", newline="") as f:
    vl = f.read().split("\n")
P("# part validator head:")
for ln in vl[:22]:
    P("   | " + trunc(ln, 200))
rc, out, err = run("validate_writer_part", [SP + "\\Rev\\writer_lanes\\_validate_writer_part_rev.py", ROWS, "--part", "W8"], "t_partval.txt")
P(trunc("\n".join(out.strip().split("\n")[-30:]), 3000))
P("stderr:", trunc(err.strip(), 600))

rc, out, err = run("run_validator_suite", [TOOLS + "\\run_validator_suite.py", ROWS], "t_suite.txt", timeout=1500)
P(trunc("\n".join(out.strip().split("\n")[-20:]), 2000))
P("stderr:", trunc(err.strip(), 400))
try:
    sj = js(ROWS + ".validator_report.json")
    P("  suite keys:", list(sj.keys()))
    P("  summary:", trunc(json.dumps(sj.get("summary"), ensure_ascii=False), 1500))
    mem = sj.get("members") or sj.get("results") or {}
    if isinstance(mem, dict):
        for k, v in mem.items():
            if isinstance(v, dict):
                P("  member %s: status=%s %s" % (k, v.get("status"), trunc(json.dumps({a: b for a, b in v.items() if a not in ("status", "stdout", "stderr", "output")}, ensure_ascii=False), 500)))
    elif isinstance(mem, list):
        for v in mem:
            P("  member:", trunc(json.dumps(v, ensure_ascii=False), 500))
    if "triage_flags" in sj:
        P("  triage_flags:", trunc(json.dumps(sj["triage_flags"], ensure_ascii=False), 2500))
except Exception as e:  # noqa: BLE001
    P("  suite report unreadable:", repr(e))

rc, out, err = run("sweep_greek_ekrinen", [TOOLS + "\\sweep.py", "--greek", RP[(18, 20)][RP[(18, 20)].index("ἔκρινεν"):RP[(18, 20)].index("ἔκρινεν") + len("ἔκρινεν")]], "t_sweep1.txt")
P(trunc(out.strip(), 900))
P("stderr:", trunc(err.strip(), 300))

# ---------- 2. Greek quotation binding ----------
P("## GREEK QUOTATION BINDING (every Greek run in every string field against its cited verse)")
GKC = "\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E05"
RUN = re.compile("[" + GKC + "](?:[" + GKC + "\u2019,\u00B7\u0387;. ]*[" + GKC + "])?")
CITE = re.compile(r"\s*\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
LEAD = re.compile(r"^(web|rp|sbl):Rev\.(\d+)\.(\d+)")
tot = ok = 0
fails = []
uncited = []
for r in rows:
    rid = r["decision_id"]
    fields = []
    for k, v in r.items():
        if isinstance(v, str):
            fields.append((k, v, None))
        elif isinstance(v, list):
            for i, it in enumerate(v):
                if isinstance(it, str):
                    fields.append(("%s[%d]" % (k, i), it, LEAD.match(it)))
    for k, v, lead in fields:
        for m in RUN.finditer(v):
            g = m.group(0)
            tot += 1
            c = CITE.match(v, m.end())
            if c:
                face, key = c.group(1), (int(c.group(2)), int(c.group(3)))
            elif lead:
                face, key = lead.group(1), (int(lead.group(2)), int(lead.group(3)))
            else:
                uncited.append((rid, k, g))
                continue
            if face == "web":
                fails.append((rid, k, g, "greek beside a web: cite"))
                continue
            if g in WIT[face].get(key, ""):
                ok += 1
            else:
                where = [f + ":" + vs(kk) for f in ("rp", "sbl") for kk in ORDER if g in WIT[f].get(kk, "")][:4]
                fails.append((rid, k, g, "NOT in %s:%s; found in %s" % (face, vs(key), where)))
P("greek runs %d, bound exactly to cited verse %d, failures %d, uncited %d" % (tot, ok, len(fails), len(uncited)))
for x in fails:
    P("  FAIL", x)
for x in uncited:
    P("  UNCITED", x)

# ---------- 3. WEB quotations ----------
P("## WEB QUOTATIONS (curly double quotes with a web: cite)")
WQ = re.compile("\u201c([^\u201d]*)\u201d\\s*\\(web:Rev\\.(\\d+)\\.(\\d+)\\)")
for r in rows:
    for k, v in r.items():
        if isinstance(v, str):
            for m in WQ.finditer(v):
                key = (int(m.group(2)), int(m.group(3)))
                q = m.group(1)
                P("  %s %s %r web:%s exact=%s norm_found=%s" % (r["decision_id"], k, q, vs(key), q in WEB.get(key, ""), rev_lib.web_quote_found(q, [WEB.get(key, "")])))
allq = sum(len(re.findall("\u201c", v)) for r in rows for v in r.values() if isinstance(v, str))
P("  curly-open marks in all string fields:", allq)

# ---------- 4. devices ----------
P("## DEVICES")
CSC = INV["citation_sweep_constants"]
FAM = {}
for k, v in CSC.items():
    if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS"):
        FAM[k[:-6]] = set((a, b) for a, b in v)
SBLONLY = {k[:-15]: set((a, b) for a, b in v) for k, v in CSC.items() if k.endswith("_SBL_ONLY_PAIRS") and v}
P("families", len(FAM), "roles:", trunc(json.dumps(CSC.get("family_role"), ensure_ascii=False), 1400))
P("sbl-only:", {k: sorted(v) for k, v in SBLONLY.items()})
lo, hi = IDX[(16, 21)], IDX[(19, 11)]
byverse = {}
for fam, prs in FAM.items():
    for pr in prs:
        if pr in IDX and lo <= IDX[pr] <= hi:
            byverse.setdefault(pr, []).append(fam)
P("family hits 16:21..19:11:", "; ".join("%s=%s" % (vs(k), ",".join(sorted(byverse[k]))) for k in sorted(byverse)))
NAME = re.compile(r"\b[A-Z][A-Z_]{2,}\b")
for r in rows:
    sp = span_of(r)
    ext = [ORDER[IDX[sp[0]] - 1]] + sp + [ORDER[IDX[sp[-1]] + 1]]
    named = set()
    bad = []
    for s in r["observed_substrate_signals"]:
        fams = [x for x in NAME.findall(s) if x in FAM]
        vv = [(int(a), int(b)) for a, b in re.findall(r"(\d+):(\d+)", s)]
        for fm in fams:
            for v_ in vv:
                named.add((fm, v_))
                if v_ not in FAM[fm] and v_ not in SBLONLY.get(fm, set()):
                    bad.append(("signal", fm, vs(v_)))
    for e in r["boundary_evidence_refs"]:
        lead = LEAD.match(e)
        fams = [x for x in NAME.findall(e) if x in FAM]
        if lead and fams:
            v_ = (int(lead.group(2)), int(lead.group(3)))
            for fm in fams:
                named.add((fm, v_))
                if v_ not in FAM[fm] and v_ not in SBLONLY.get(fm, set()):
                    bad.append(("ref", fm, vs(v_)))
    prose_f = sorted(set(x for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes") for x in NAME.findall(r[fld]) if x in FAM))
    inrow = sorted((vs(k), fm) for k in ext for fm in byverse.get(k, []))
    unn = [(v_, fm) for v_, fm in inrow if (fm, tuple(int(z) for z in v_.split(":"))) not in named and fm not in prose_f]
    P("  %s span %s..%s bad=%s prose_families=%s" % (r["decision_id"], vs(sp[0]), vs(sp[-1]), bad, prose_f))
    P("      hits(before..after)=%s" % inrow)
    P("      not named anywhere in row=%s" % unn)
P("cal_no_onset.rule:", PLAN["cal_no_onset"]["rule"])
con = set(PLAN["cal_no_onset"]["verses_web"])
P("row first verses in cal_no_onset:", [(r["decision_id"], vs(span_of(r)[0]), vs(span_of(r)[0]) in con) for r in rows])
closing = [f for f, role in CSC.get("family_role", {}).items() if "clos" in str(role)]
P("closing families:", closing, "first-verse closing hits:", [(r["decision_id"], f) for r in rows for f in closing if span_of(r)[0] in FAM.get(f, set())])
for p in PLAN["parents"]:
    if json.dumps(p).find("P29") >= 0 or json.dumps(p).find("P30") >= 0 or json.dumps(p).find("P31") >= 0:
        P("parent:", trunc(json.dumps(p, ensure_ascii=False), 400))
P("row parent_collection:", sorted(set(r["parent_collection"] for r in rows)))
for it in PLAN["for_fable_end_review"]:
    s = json.dumps(it, ensure_ascii=False)
    if re.search(r"\b1[789]:\d", s):
        P("fable_end_review:", trunc(s, 500))
for it in DEP["departure_list"]:
    P("web departure:", trunc(json.dumps(it, ensure_ascii=False), 330))

# ---------- 5. marks ----------
P("## MARKS")
rps = set(PM["rp_paragraph_starts"])
webs = set(PM["web_paragraph_starts"])
sig = set(PM["sbl_variant_sites"].keys())
dif = set(PM["rp_sbl_differences"])
mid = PM["rp_paragraph_midverse_offsets"]


def R(k):
    return "Rev.%d.%d" % k


rng = ORDER[lo:hi + 1]
P("RP starts 16:21..19:11:", [vs(k) for k in rng if R(k) in rps])
P("WEB starts 16:21..19:11:", [vs(k) for k in rng if R(k) in webs], "web midverse:", [x for x in PM["web_paragraph_midverse"] if re.match(r"Rev\.1[789]\.", x)])
P("RP midverse in range:", [vs(k) for k in rng if R(k) in mid])
P("SBL sign verses in range:", [vs(k) for k in rng if R(k) in sig])
P("verses in range with NO sign:", [vs(k) for k in rng if R(k) not in sig])
P("sign without difference:", [vs(k) for k in rng if R(k) in sig and R(k) not in dif], "difference without sign:", [vs(k) for k in rng if R(k) in dif and R(k) not in sig])
for r in rows:
    sp = span_of(r)
    after = ORDER[IDX[sp[-1]] + 1]
    text = " ".join([r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"]])
    sents = re.split(r"(?<=[.)])\s+|\n", text)
    claim_yes, claim_no, claim_sign = set(), set(), set()
    for s in sents:
        vv = set((int(a), int(b)) for a, b in re.findall(r"\b(\d+):(\d+)\b", s))
        if "pilcrow" in s:
            if re.search(r"\b[Nn]o (RP )?pilcrow", s):
                claim_no |= vv
            else:
                claim_yes |= vv
        if re.search(r"\bsigns?\b|[Ss]ign verses", s) and "SBLGNT" in s:
            claim_sign |= vv
    for e in r["boundary_evidence_refs"]:
        lead = LEAD.match(e)
        if lead and lead.group(1) == "sbl" and "sign" in e:
            claim_sign.add((int(lead.group(2)), int(lead.group(3))))
    true_sign = set(k for k in sp if R(k) in sig)
    owed = [vs(k) for k in [sp[0]] + sp[1:] + [after] if R(k) in rps]
    P("  %s RP starts first/interior/after=%s claimed_yes=%s claimed_no=%s wrong_yes=%s wrong_no=%s undisclosed=%s" % (
        r["decision_id"], owed, sorted(vs(k) for k in claim_yes), sorted(vs(k) for k in claim_no),
        sorted(vs(k) for k in claim_yes if R(k) not in rps), sorted(vs(k) for k in claim_no if R(k) in rps),
        [x for x in owed if tuple(int(z) for z in x.split(":")) not in claim_yes]))
    P("      signs true=%s claimed=%s missing=%s extra=%s" % (sorted(vs(k) for k in true_sign), sorted(vs(k) for k in claim_sign), sorted(vs(k) for k in true_sign - claim_sign), sorted(vs(k) for k in (claim_sign - true_sign) if k in sp)))

# ---------- 6. re-measured counts ----------
P("## RE-MEASURED (the rows' m_w8.py claims, on Rev_rp.txt unless said)")


def verses_with(sub, face=RP, fold=False, keys=None):
    out_ = []
    for k in (keys or ORDER):
        t = face.get(k, "")
        n = (strip(t).count(strip(sub)) if fold else t.count(sub))
        if n:
            out_.append("%s x%d" % (vs(k), n) if n > 1 else vs(k))
    return out_


def sl(k, sub, face=RP):
    t = face[k]
    i = t.index(sub)
    return t[i:i + len(sub)]


ch17 = [k for k in ORDER if k[0] == 17]
ch18 = [k for k in ORDER if k[0] == 18]
w8 = ORDER[IDX[(17, 1)]:IDX[(19, 10)] + 1]
P("a. stripped stem porn- in ch17:", verses_with("πορν", fold=True, keys=ch17), "| in W8:", verses_with("πορν", fold=True, keys=w8))
P("b. exact eides token in book:", verses_with("εἶδες"), "| stripped:", verses_with("ειδεσ", fold=True))
P("c. stripped 'kai legei moi' in book:", verses_with("και λεγει μοι", fold=True), "| 'legei moi':", verses_with("λεγει μοι", fold=True), "| eipen moi:", verses_with("ειπεν μοι", fold=True))
P("d. 18:2 stripped epesen rp x%d sbl x%d" % (strip(RP[(18, 2)]).count("επεσεν"), strip(SBL[(18, 2)]).count("επεσεν")))
P("e. stripped 'mia hora' in ch18:", verses_with("μια ωρα", fold=True, keys=ch18), "| book:", verses_with("μια ωρα", fold=True))
toks14 = re.findall(r"[\u0370-\u03FF\u1F00-\u1FFF]+", RP[(18, 14)])
P("f. 18:14 second-person singular pronoun tokens:", [t for t in toks14 if strip(t) in ("σου", "σοι", "σε", "συ")])
P("g. stripped ekrinen in book:", verses_with("εκρινεν", fold=True), "| stem krin-/krit- in 18:1-19:10:", verses_with("κριν", fold=True, keys=w8), verses_with("κρισ", fold=True, keys=w8), verses_with("κριμα", fold=True, keys=w8))
P("h. 'en soi eti' stripped:", verses_with("εν σοι ετι", fold=True, keys=ch18), "| 'ou me' in 18:21-23:", verses_with("ου μη", fold=True, keys=[(18, 21), (18, 22), (18, 23)]))
P("i. hemon in 19:1-19:8:", verses_with("ημων", fold=True, keys=[(19, n) for n in range(1, 9)]))
P("j. stem aggel- in W8:", verses_with("αγγελ", fold=True, keys=w8))
P("k. grapson in book:", verses_with("γραψον", fold=True), "| hora me:", verses_with("ορα μη", fold=True), "| syndoulos:", verses_with("συνδουλοσ", fold=True))
P("l. WEB curly marks per verse 18:4..18:21 (open/close):", [(vs(k), WEB[k].count("\u201c"), WEB[k].count("\u201d")) for k in ORDER[IDX[(18, 4)]:IDX[(18, 21)] + 1] if WEB[k].count("\u201c") or WEB[k].count("\u201d")])
P("   WEB curly marks per verse 19:1..19:10:", [(vs(k), WEB[k].count("\u201c"), WEB[k].count("\u201d")) for k in ORDER[IDX[(19, 1)]:IDX[(19, 10)] + 1] if WEB[k].count("\u201c") or WEB[k].count("\u201d")])
LEG = ("λεγων", "λεγουσα", "λεγοντ", "λεγουσιν", "ειρηκ", "ειπεν", "λεγει", "εκραξ", "εκραζ", "κραζοντ")
P("m. speech forms by verse (stripped stems):", "; ".join("%s=%s" % (vs(k), ",".join(x for x in LEG if x in strip(RP[k]))) for k in w8 if any(x in strip(RP[k]) for x in LEG)))
P("n. woe 'ouai' verses in W8:", verses_with("ουαι", fold=True, keys=w8), "| makrothen:", verses_with("μακροθεν", fold=True, keys=w8), "| allelouia:", verses_with("αλληλουια", fold=True, keys=w8), "| amen:", verses_with("αμην", fold=True, keys=w8))
P("o. en pneumati in book:", verses_with("εν πνευματι", fold=True), "| deuro:", verses_with("δευρο", fold=True), "| meta tauta in W8:", verses_with("μετα ταυτα", fold=True, keys=w8), "| kai eidon in W8:", verses_with("και ειδον", fold=True, keys=w8), "| ekousa in W8:", verses_with("ηκουσα", fold=True, keys=w8))
P("p. hode in W8:", verses_with("ωδε", fold=True, keys=w8), "| keras/kerata in ch17:", verses_with("κερα", fold=True, keys=ch17), "| hydata:", verses_with("υδατ", fold=True, keys=ch17), "| therion ch17:", verses_with("θηρι", fold=True, keys=ch17))
for k in [(17, 14), (17, 15), (17, 16), (18, 7), (18, 8), (18, 9), (18, 17), (18, 20), (18, 23), (18, 24), (19, 5), (19, 6), (19, 7), (19, 8), (19, 9), (19, 10)]:
    P("RP %s | %s" % (vs(k), RP[k]))
for k in [(18, 4), (18, 20), (19, 3), (19, 7), (19, 8), (19, 9), (19, 10)]:
    P("WEB %s | %s" % (vs(k), WEB[k]))
P("SBL 19:6 |", SBL[(19, 6)])

# ---------- 7. register scans ----------
P("## REGISTER SCANS")
BAN = ["sequel", "flashback", "recapitulat", "parallel account", "cycle", "restart", "preterist", "historicist", "futurist", "idealist", "millennial", "rome", "roman", "papa", "catholic", "jerusalem", "nero", "empire", "church", "antichrist", "majuscule", "minuscule", "isaiah", "jeremiah", "ezekiel", "daniel", "psalm", "genesis", "exodus", "zechariah", "old testament", "allusion", "echo", "tyre", "before", "after ", "earlier", "later", "then ", "again", "verses", "long", "short", "balance"]
TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
for r in rows:
    text = "\n".join([r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"], r["literature_type_guess"]] + r["boundary_evidence_refs"] + r["observed_substrate_signals"])
    low = RUN.sub(" ", text).lower()
    hits = {}
    for b in BAN:
        for m in re.finditer(re.escape(b), low):
            hits.setdefault(b, []).append(low[max(0, m.start() - 35):m.end() + 35].replace("\n", " "))
    dec = re.findall(r"(?<!Rev\.)(?<!\d)\b\d+\.\d+\b", RUN.sub(" ", text))
    untier = []
    for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for s in re.split(r"(?<=\)\.)\s+|\n", r[fld]):
            s = s.strip()
            if s and not TIER.search(s) and not s.startswith("Greek witnesses:") and not s.startswith("World English Bible"):
                untier.append(fld + ": " + trunc(s, 160))
    P("  %s decimals=%s untiered=%s" % (r["decision_id"], dec, untier))
    for b, hh in hits.items():
        P("      [%s] x%d: %s" % (b, len(hh), " || ".join(trunc(h, 90) for h in hh[:3])))

# ---------- 8. word-study extract samples ----------
P("## WORD STUDY SAMPLE")
seen = {}
with open(SP + "\\Rev\\review\\extracts\\W8_word_study.v1.jsonl", "r", encoding="utf-8") as f:
    first = True
    for line in f:
        if first:
            first = False
            h = json.loads(line)
            P("header verse_range:", h.get("verse_range"), "counts:", h.get("counts"), "how:", trunc(str(h.get("how")), 300))
            continue
        o = json.loads(line)
        kind = "rp" if "rp" in str(o.get("witness", "")) else ("sbl" if "sbl" in str(o.get("witness", "")) else "lemma")
        if kind not in seen:
            seen[kind] = 1
            P(kind, "keys:", list(o.keys()))
            P("   sample:", trunc(json.dumps(o, ensure_ascii=False), 900))
        if len(seen) == 3:
            break

with open(WORK + "\\s02_report.txt", "wb") as f:
    f.write(rep.getvalue().encode("utf-8"))
print("s02 report chars", len(rep.getvalue()), "lines", rep.getvalue().count("\n"))
