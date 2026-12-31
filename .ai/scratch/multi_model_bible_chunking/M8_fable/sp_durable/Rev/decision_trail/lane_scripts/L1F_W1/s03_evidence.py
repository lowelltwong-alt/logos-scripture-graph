# Lane L1F W1: evidence report for chapter 1 (witnesses, marks, devices, plan, rulings, quotation checks).
import json, re, unicodedata

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W1\work"
SIGNS = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
out = []


def P(*a):
    out.append(" ".join(str(x) for x in a))


def clip(s, n=300):
    s = s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...<" + str(len(s)) + ">"


def load_greek(name):
    d = {}
    for line in open(SP + "\\Rev\\" + name, encoding="utf-8").read().split("\n"):
        if line.strip():
            ref, text = line.split("\t", 1)
            d[ref] = text
    return d


RP = load_greek("Rev_rp.txt")
SBL = load_greek("Rev_sbl.txt")

# WEB parse
WEB = {}
WEBPARA_MID = []
ch = 0
cur = None
for line in open(SP + r"\Rev\Rev_web_clean.txt", encoding="utf-8").read().split("\n"):
    m = re.match(r"=+ REVELATION (\d+) =+", line)
    if m:
        ch = int(m.group(1))
        cur = None
        continue
    m = re.match(r"\[v\] (\d+)\s?(.*)", line)
    if m:
        cur = "Rev.%d.%s" % (ch, m.group(1))
        WEB[cur] = m.group(2)
        continue
    if line.startswith("\u00b6"):
        rest = line[1:].strip()
        if rest and cur:
            WEB[cur] += " " + rest
            WEBPARA_MID.append(cur)
        continue
    if line.startswith(" |") and cur:
        WEB[cur] += " " + line[2:].strip()
        continue
    if line.strip() and cur:
        WEB[cur] += " " + line.strip()

pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
VERSES = ["Rev.1.%d" % i for i in range(1, 21)] + ["Rev.2.1"]
VS = set(VERSES)


def asref(x):
    if isinstance(x, str):
        m = re.match(r"(?:Rev\.)?(\d+)[.:](\d+)$", x)
        return "Rev.%s.%s" % (m.group(1), m.group(2)) if m else x
    if isinstance(x, (list, tuple)) and len(x) == 2:
        return "Rev.%s.%s" % (x[0], x[1])
    return str(x)


def aslist(x):
    if isinstance(x, dict):
        return [asref(k) for k in x.keys()]
    return [asref(k) for k in x]


# 1 WITNESS
P("#### 1 WITNESS (flags: RP pilcrow start / WEB para start / SBL sign count / in rp_sbl_differences / WEB footnote verse)")
rps = set(aslist(pm["rp_paragraph_starts"]))
wps = set(aslist(pm["web_paragraph_starts"]))
svs = set(aslist(pm["sbl_variant_sites"]))
dif = set(aslist(pm["rp_sbl_differences"]))
fnv = set(aslist(pm["web_footnote_verses"]))
P("types: sbl_variant_sites", type(pm["sbl_variant_sites"]).__name__, "rp_sbl_differences", type(pm["rp_sbl_differences"]).__name__,
  "web_footnote_verses", type(pm["web_footnote_verses"]).__name__, "web_paragraph_midverse", clip(pm["web_paragraph_midverse"], 200))
P("rp_paragraph_midverse Rev.2.1 =", pm["rp_paragraph_midverse"].get("Rev.2.1"), "offsets", pm["rp_paragraph_midverse_offsets"].get("Rev.2.1"),
  "without_start", pm["rp_paragraph_midverse_without_start"])
P("rp_paragraph_midverse_note:", clip(pm["rp_paragraph_midverse_note"], 500))
for v in VERSES:
    nsig = sum(SBL[v].count(c) for c in SIGNS)
    P("==", v, "| RPpil=%s WEBpara=%s SBLsigns=%d(listed=%s) DIFF=%s FN=%s WEBmid=%s" % (
        v in rps, v in wps, nsig, v in svs, v in dif, v in fnv, v in WEBPARA_MID))
    P("  RP :", RP[v])
    P("  SBL:", SBL[v])
    P("  WEB:", WEB[v])

# 2 DEVICES
P("#### 2 DEVICE formulae with a hit in 1:1-1:20 or 2:1 (key | family | rp verses | sbl verses)")
for k, f in inv["formulae"].items():
    vr = [v for v in aslist(f.get("verses_rp", [])) if v in VS]
    vs_ = [v for v in aslist(f.get("verses_sbl", [])) if v in VS]
    if not vr and not vs_:
        continue
    P("-", k, "| fam=" + str(f.get("family")), "| rp", [v[4:] for v in vr], "sbl", [v[4:] for v in vs_], "| total rp/sbl", f.get("count_rp"), f.get("count_sbl"), "|", clip(f.get("gloss", ""), 90))
    pr = f.get("positions_rp", {})
    for v in vr:
        if v in pr:
            P("    pos_rp", v[4:], clip(pr[v], 170))
    wd = [w for w in f.get("witness_disagreements", []) if any(v in json.dumps(w, ensure_ascii=False) for v in VS)]
    if wd:
        P("    witness_disagreements:", clip(wd, 400))

# 3 PAIRS
P("#### 3 citation_sweep_constants pairs in 1:1-1:20 / 2:1")
csc = inv["citation_sweep_constants"]
for k, val in csc.items():
    if k.endswith("_PAIRS") and isinstance(val, list):
        hit = [asref(p) for p in val if asref(p) in VS]
        if hit:
            P("-", k, [h[4:] for h in hit], "| all:", " ".join(asref(p)[4:] for p in val) if len(val) <= 14 else str(len(val)) + " pairs")
P("family_role:", "; ".join(k + "=" + v for k, v in csc["family_role"].items()))
P("family_role_statement:", clip(csc["family_role_statement"], 600))
P("DEVICE_NO_ONSET:", clip(csc.get("DEVICE_NO_ONSET"), 200))
for fam in ("EPISTOLARY_FRAME", "DOXOLOGY", "AMEN", "BEATITUDE", "EN_PNEUMATI", "AUDITION", "VISION", "GRAPSON", "KAGO_IOANNES", "ALPHA_OMEGA", "DIVINE_TITLE_HO_ON", "PANTOKRATOR_TITLE", "LETTER_OPENING", "COMING_SOON", "VISION_META_TAUTA", "KAI_IDOU"):
    P("  members", fam, csc["family_members"].get(fam))
P("attribution:", json.dumps(inv.get("attribution"), ensure_ascii=False))

# 4 PLAN
P("#### 4 PLAN")
P("cal_no_onset.rule:", plan["cal_no_onset"]["rule"])
P("cal_no_onset.verses_web:", " ".join(plan["cal_no_onset"]["verses_web"]))
for p in plan["parents"][:4]:
    P("parent", json.dumps(p, ensure_ascii=False))
P("part0", json.dumps(plan["parts"][0], ensure_ascii=False))
pat1 = re.compile(r"(?<![\d:.])1:(\d{1,2})(?!\d)|Rev\.1\.\d|(?<![\d:.])2:1(?!\d)")
for key in ("for_fable_end_review", "device_review_items", "scrutiny_targets"):
    for i, e in enumerate(plan[key]):
        s = json.dumps(e, ensure_ascii=False)
        if pat1.search(s):
            P("plan." + key + "[" + str(i) + "]", clip(s, 900))
for key in ("for_fable_end_review", "gaps", "reading_candidates"):
    val = inv.get(key)
    items = val if isinstance(val, list) else (list(val.items()) if isinstance(val, dict) else [])
    for i, e in enumerate(items):
        s = json.dumps(e, ensure_ascii=False)
        if pat1.search(s):
            P("inv." + key + "[" + str(i) + "]", clip(s, 500))

# 6 RULINGS
P("#### 6 RULINGS")
for rel, key in ((r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    P(rel.rsplit("\\", 1)[1], key, json.dumps(json.load(open(SP + rel, encoding="utf-8"))[key], ensure_ascii=False))

# 7 DEPARTURES
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
P("#### 7 DEPARTURES refs:", [d["ref"] for d in dep["departure_list"]])

# 9 QUOTES
rows = [json.loads(l) for l in open(WORK + r"\W1_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
GW = "[" + SIGNS + "]?[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019\u1fbd\u02bc']+[" + SIGNS + "]?"
RUN = re.compile(GW + "(?:[,.;\u00b7\u0387]?\\s+" + GW + ")*")
REFTOK = re.compile(r"\s*\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
HEAD = re.compile(r"(rp|sbl|web):Rev\.(\d+)\.(\d+)")


def fold(s):
    toks = []
    for raw in s.split():
        cur_ = ""
        for c in raw:
            if c in SIGNS:
                if cur_:
                    toks.append(cur_)
                    cur_ = ""
                toks.append("\u00a7")
            else:
                cur_ += c
        if cur_:
            toks.append(cur_)
    res = []
    for t in toks:
        if t == "\u00a7":
            res.append(t)
            continue
        d = unicodedata.normalize("NFD", t)
        d = "".join(c for c in d if not unicodedata.combining(c)).casefold()
        d = "".join(c for c in d if c.isalpha())
        if d:
            res.append(d)
    return res


def in_sbl(run, ref):
    """BYTE, or fold match with count of signs on/inside, or NONE."""
    sv = SBL.get(ref)
    if sv is None:
        return "NOVERSE"
    if run in sv:
        return "BYTE"
    q = [t for t in fold(run) if t != "\u00a7"]
    st = fold(sv)
    for i in range(len(st)):
        if st[i] == "\u00a7":
            continue
        j = i
        k = 0
        signs = 0
        while j < len(st) and k < len(q):
            if st[j] == "\u00a7":
                signs += 1
                j += 1
                continue
            if st[j] != q[k]:
                break
            j += 1
            k += 1
        if k == len(q):
            before = i > 0 and st[i - 1] == "\u00a7"
            after = j < len(st) and st[j] == "\u00a7"
            return "FOLD(signs_inside=%d,before=%s,after=%s)" % (signs, before, after)
    return "NONE"


uniq = {}
order = []
FIELDS = {"boundary_rationale": "BR", "strongest_rejected_alternative": "SRA", "device_notes": "DN", "literature_type_guess": "LT"}
nruns = 0
for r in rows:
    rid = r["decision_id"][-1]
    items = [(FIELDS[k], r[k], None) for k in FIELDS]
    for i, e in enumerate(r["boundary_evidence_refs"]):
        m = HEAD.match(e)
        items.append(("REF%d" % i, e, m.groups() if m else None))
    for i, e in enumerate(r["observed_substrate_signals"]):
        items.append(("OSS%d" % i, e, None))
    for code, text, head in items:
        for m in RUN.finditer(text):
            run = m.group(0)
            nruns += 1
            t = REFTOK.match(text, m.end())
            bound = t.groups() if t else head
            key = (run, bound)
            if key not in uniq:
                uniq[key] = []
                order.append(key)
            uniq[key].append(rid + ":" + code + ("" if t else "(head)" if head else "(UNBOUND)"))
P("#### 9 GREEK RUNS: total", nruns, "unique (run, ref)", len(order))
bad = 0
for run, bound in order:
    where = ",".join(uniq[(run, bound)])
    if bound is None:
        P("UNBOUND", repr(run), where)
        bad += 1
        continue
    sp, c, v = bound
    ref = "Rev.%s.%s" % (c, v)
    src = RP if sp == "rp" else SBL if sp == "sbl" else None
    vt = src.get(ref) if src else None
    if vt is None:
        P("NOVERSE", sp, ref, run, where)
        bad += 1
        continue
    pos = vt.find(run)
    if pos < 0:
        P("NOTFOUND", sp + ":" + ref[4:], run, where)
        bad += 1
        continue
    tail = vt[pos + len(run):].strip(" ,.;\u00b7\u0387")
    posd = "head" if pos == 0 else ("end" if not tail else "mid@%d/%d" % (pos, len(vt)))
    extra = ""
    if sp == "rp":
        extra = " sbl=" + in_sbl(run, ref) + (" DIFFV" if ref in dif else "") + (" SIGNV" if ref in svs else "")
    P("ok", sp + ":" + ref[4:], posd, "\u00ab" + run + "\u00bb", "x%d" % vt.count(run) if vt.count(run) > 1 else "", extra, "|", where)
P("not ok:", bad)

# 10 WEB QUOTES
P("#### 10 WEB curly quotes")
for r in rows:
    for k, val in r.items():
        texts = [val] if isinstance(val, str) else [x for x in val if isinstance(x, str)] if isinstance(val, list) else []
        for text in texts:
            for m in re.finditer("\u201c([^\u201d]*)\u201d", text):
                t = REFTOK.match(text, m.end())
                q = m.group(1)
                if t:
                    ref = "Rev.%s.%s" % (t.group(2), t.group(3))
                    P(r["decision_id"], k, repr(q), t.group(1) + ":" + ref[4:], "VERBATIM" if q in WEB.get(ref, "") else "NOT VERBATIM")
                else:
                    P(r["decision_id"], k, repr(q), "NO REF TOKEN; found in WEB ch1 verses:", [v[4:] for v in VERSES if q in WEB[v]])

# 11 tierless sentences and lexicon
P("#### 11 sentences without a tier word (prose fields)")
ATTR = ("Greek witnesses:", "World English Bible")
for r in rows:
    for k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        sents = re.split(r"(?<=[.)])\s+(?=[A-Z\u0391-\u03a9\u201c])", r[k])
        for s in sents:
            if not TIER.search(s) and not s.startswith(ATTR):
                P(r["decision_id"], FIELDS[k], "::", clip(s, 260))
    for i, e in enumerate(r["boundary_evidence_refs"]):
        if not TIER.search(e):
            P(r["decision_id"], "REF%d" % i, "no tier ::", clip(e, 200))
P("tier counts per row:")
for r in rows:
    s = json.dumps(r, ensure_ascii=False)
    P(" ", r["decision_id"], {t: len(re.findall(r"\(" + t + r"\)", s)) for t in ("MEASURED", "EXTRACTED", "TRANSCRIBED", "REPORTED", "INFERRED", "ASSUMED", "UNAVAILABLE")})
LEX = ["sequel", "flashback", "recapitulat", "parallel account", "cycle", "restart", "preterist", "historicist", "futurist", "idealist", "millenn", "Christ", "Jesus", "Messiah", "church", "Rome", "Roman", "Domitian", "Nero",
       "pope", "papa", "rapture", "tribulation", "antichrist", "Daniel", "Zechariah", "Ezekiel", "Isaiah", "Exodus", "Psalm", "Genesis", "Matthew", "John's Gospel", "Septuagint", "LXX", "NA28", "Nestle", "Textus", "before the", "earlier", "later", "again",
       " only ", "Only ", "majuscule", "minuscule", "large", "small"]
for r in rows:
    s = json.dumps({k: v for k, v in r.items() if k not in ("book", "model_id")}, ensure_ascii=False)
    for w in LEX:
        for m in re.finditer(re.escape(w), s):
            P("LEX", r["decision_id"], repr(w), "...", s[max(0, m.start() - 70):m.end() + 70].replace("\n", " "))

# 12 rev_lib and tool usage lines
P("#### 12 rev_lib / tool usage")
for line in open(SP + r"\Rev\tools\rev_lib.py", encoding="utf-8").read().split("\n"):
    if "WJ_SPACE_VERSES" in line:
        P("rev_lib:", clip(line.strip(), 200))
for rel in (r"\Rev\writer_lanes\_validate_writer_part_rev.py", r"\Rev\tools\check_tiling.py", r"\Rev\tools\sweep.py"):
    for i, line in enumerate(open(SP + rel, encoding="utf-8").read().split("\n"), 1):
        if re.search(r"add_argument|[Uu]sage|sys\.argv", line):
            P(rel.rsplit("\\", 1)[1], i, clip(line.strip(), 230))

# 14 extract header
P("#### 14 word-study extract")
kinds = {}
first = {}
with open(SP + r"\Rev\review\extracts\W1_word_study.v1.jsonl", encoding="utf-8") as f:
    for n, line in enumerate(f):
        o = json.loads(line)
        if n == 0:
            P("header keys:", list(o.keys()))
            P("header:", clip({k: v for k, v in o.items() if not isinstance(v, (list, dict))}, 700))
            continue
        kk = tuple(sorted(o.keys()))[:40]
        kinds[kk] = kinds.get(kk, 0) + 1
        if kk not in first:
            first[kk] = line
for kk, c in sorted(kinds.items(), key=lambda x: -x[1])[:6]:
    P("kind count", c, "keys", list(kk))
    P("   sample:", clip(first[kk].strip(), 900))

with open(WORK + r"\evidence.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("evidence.txt", sum(len(x.encode("utf-8")) + 1 for x in out), "bytes", len(out), "lines")
idx = [(i + 1, x[:60]) for i, x in enumerate(out) if x.startswith("####")]
print(idx)

# 8 STRATEGY hits (separate file)
md = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
sh = []
for i, line in enumerate(md, 1):
    if line.startswith("#"):
        sh.append("H %d %s" % (i, line[:100]))
pat2 = re.compile(r"(?<![\d:.])1:(\d{1,2})(?!\d)|one-verse|One-verse|legein|(?<![\d:.])2:1(?!\d)")
for i, line in enumerate(md, 1):
    ms = list(pat2.finditer(line))
    if not ms:
        continue
    if len(line) <= 520:
        sh.append("L %d %s" % (i, line))
    else:
        last = -1000
        for m in ms:
            if m.start() - last < 200:
                continue
            last = m.start()
            sh.append("L %d @%d ...%s..." % (i, m.start(), line[max(0, m.start() - 200):m.end() + 240]))
with open(WORK + r"\strategy_hits.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(sh) + "\n")
print("strategy_hits.txt", sum(len(x.encode("utf-8")) + 1 for x in sh), "bytes", len(sh), "lines; md lines", len(md))
