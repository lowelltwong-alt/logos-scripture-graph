"""L1 W8 measurement script: collation of every quoted run, marks/signs disclosure, device hits, lexical recounts.
Reads pinned files read-only by exact path; prints a summary only."""
import json, re, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W8\work"

def load_txt(name):
    d, order = {}, []
    for line in open(SP + "\\" + name, encoding="utf-8"):
        line = line.rstrip("\n")
        if "\t" not in line:
            continue
        k, v = line.split("\t", 1)
        m = re.match(r"Rev\.(\d+)\.(\d+)$", k.strip())
        if not m:
            continue
        key = (int(m.group(1)), int(m.group(2)))
        d[key] = v
        order.append(key)
    return d, order

RP, ORDER = load_txt("Rev_rp.txt")
SBL, _ = load_txt("Rev_sbl.txt")
WEB, _ = load_txt("Rev_web_clean.txt")
print("verses rp/sbl/web:", len(RP), len(SBL), len(WEB))
rows = [json.loads(l) for l in open(W + "\\W8_rows.jsonl", encoding="utf-8") if l.strip()]

def strip_acc(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()

G = "\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F"
SIG = "\u2E00-\u2E0F"
RUN = re.compile("[" + G + SIG + "](?:[" + G + SIG + "\u2019]|[ ,\u00B7\u0387;.](?=[ ,\u00B7\u0387;.]*[" + G + SIG + "]))*")
CITE = re.compile(r"\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
LEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
WIT = {"rp": RP, "sbl": SBL, "web": WEB}

def strings(v, path):
    if isinstance(v, str):
        yield path, v
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from strings(x, path + "[%d]" % i)
    elif isinstance(v, dict):
        for k, x in v.items():
            yield from strings(x, path + "." + k)

# 1. Greek collation
n_checked, fails = 0, []
for r in rows:
    for path, s in strings(r, r["decision_id"]):
        lead = LEAD.match(s) if "boundary_evidence_refs" in path else None
        for m in RUN.finditer(s):
            run = m.group(0)
            if len(strip_acc(run).strip()) < 2:
                continue
            tail = s[m.end():m.end() + 40]
            c = CITE.search(tail)
            if c and tail.index("(") < 4:
                wit, key = c.group(1), (int(c.group(2)), int(c.group(3)))
            elif lead:
                wit, key = lead.group(1), (int(lead.group(2)), int(lead.group(3)))
            else:
                wit, key = None, None
            n_checked += 1
            if wit and wit != "web" and run in WIT[wit].get(key, ""):
                continue
            where = [("rp", k) for k, v in RP.items() if run in v] + [("sbl", k) for k, v in SBL.items() if run in v]
            fails.append((path, run, wit, key, where[:4]))
print("GREEK runs checked:", n_checked, "not found at cited verse:", len(fails))
for f in fails:
    print("  FAIL", f)

# 2. WEB curly quotes with web cite
QW = re.compile("\u201c([^\u201d]+)\u201d\\s*\\(web:Rev\\.(\\d+)\\.(\\d+)\\)")
nweb = 0
for r in rows:
    for path, s in strings(r, r["decision_id"]):
        for m in QW.finditer(s):
            nweb += 1
            key = (int(m.group(2)), int(m.group(3)))
            print("WEBQ", path, repr(m.group(1)), key, "FOUND" if m.group(1) in WEB.get(key, "") else "NOT-FOUND:" + WEB.get(key, "")[:160])
print("WEB quotes checked:", nweb)

# 3. pmarks: per key, verses in 16:21-19:11
PM = json.load(open(SP + "\\pmarks_Rev.json", encoding="utf-8"))
REFPAT = re.compile(r"(?:Rev\.)?(\d{1,2})[.:](\d{1,2})")
lo, hi = (16, 21), (19, 11)
def refs_in(v):
    out = set()
    for _, s in strings(v, ""):
        for m in REFPAT.finditer(s):
            k = (int(m.group(1)), int(m.group(2)))
            if lo <= k <= hi:
                out.add(k)
    if isinstance(v, dict):
        for k in v.keys():
            for m in REFPAT.finditer(k):
                kk = (int(m.group(1)), int(m.group(2)))
                if lo <= kk <= hi:
                    out.add(kk)
    return out
def fmt(ks):
    return " ".join("%d:%d" % k for k in sorted(ks))
print("PMARKS top keys:", list(PM.keys()) if isinstance(PM, dict) else type(PM))
PMK = {}
for k, v in (PM.items() if isinstance(PM, dict) else []):
    ks = refs_in(v)
    PMK[k] = ks
    print("  PM", k, type(v).__name__, "in-range:", fmt(ks))

# 4. device inventory: formulas with hits in range
DI = json.load(open(SP + "\\rev_device_inventory.json", encoding="utf-8"))
print("DI top keys:", list(DI.keys()))
best = None
for k, v in DI.items():
    if isinstance(v, dict) and (best is None or len(v) > len(DI[best])):
        best = k
print("DI formula table key:", best, len(DI[best]))
first = next(iter(DI[best].values()))
print("DI entry keys:", list(first.keys()) if isinstance(first, dict) else type(first))
for fk, fv in DI[best].items():
    if not isinstance(fv, dict):
        continue
    hits = {}
    for sub, sv in fv.items():
        if any(t in sub.lower() for t in ("verse", "rp", "sbl")) and not any(t in sub.lower() for t in ("quote", "position", "overlay")):
            ks = refs_in(sv)
            if ks:
                hits[sub] = fmt(ks)
    if hits:
        fam = fv.get("family") or fv.get("role") or ""
        print("  DEV", fk, fam, fv.get("role", ""), hits)

# 5. lexical recounts
def verses_with(text, wit=RP, fold=False, rng=None):
    out = []
    for k in ORDER:
        if rng and not (rng[0] <= k <= rng[1]):
            continue
        v = wit.get(k, "")
        if (strip_acc(text) in strip_acc(v)) if fold else (text in v):
            out.append(k)
    return fmt(out)
print("porn- 17:1-19:10:", verses_with("πορν", fold=True, rng=((17, 1), (19, 10))))
print("εἶδες book:", verses_with("εἶδες"))
print("Καὶ λέγει μοι book (fold):", verses_with("και λεγει μοι", fold=True))
print("μιᾷ ὥρᾳ book:", verses_with("μιᾷ ὥρᾳ"))
print("18:14 σου/σοῦ tokens:", len(re.findall(r"(?<![\w])σο[υῦ](?![\w])", RP[(18, 14)])))
print("ἔκρινεν book:", verses_with("ἔκρινεν"))
print("ἐν σοὶ ἔτι 18:22/18:23:", RP[(18, 22)].count("ἐν σοὶ ἔτι"), RP[(18, 23)].count("ἐν σοὶ ἔτι"))
print("ἡμῶν 19:1-19:8:", verses_with("ἡμῶν", rng=((19, 1), (19, 8))))
print("ἔπεσεν 18:2 rp/sbl:", strip_acc(RP[(18, 2)]).count("επεσεν"), strip_acc(SBL[(18, 2)]).count("επεσεν"))
print("ἄγγελ- 17:1-19:10:", verses_with("αγγελ", fold=True, rng=((17, 1), (19, 10))), "| 22:8:", "αγγελ" in strip_acc(RP[(22, 8)]))
print("γράψον book (fold):", verses_with("γραψον", fold=True))
print("ὅρα μή book (fold):", verses_with("ορα μη", fold=True), "| σύνδουλ:", verses_with("συνδουλ", fold=True))
print("εἶδον 18:4-18:24:", verses_with("ειδον", fold=True, rng=((18, 4), (18, 24))), "| ἤκουσα ch18:", verses_with("ηκουσα", fold=True, rng=((18, 1), (18, 24))))
print("παντοκράτωρ 19:6 rp/sbl:", "παντοκρατωρ" in strip_acc(RP[(19, 6)]), "παντοκρατωρ" in strip_acc(SBL[(19, 6)]))
print("λόγοι ἀληθινοὶ book (fold):", verses_with("λογοι αληθινοι", fold=True), "| αἰῶνας τῶν αἰώνων 19:", verses_with("αιωνας των αιωνων", fold=True, rng=((19, 1), (19, 10))))
print("legein forms 17:1-19:10:", verses_with("λεγοντ", fold=True, rng=((17, 1), (19, 10))), "|", verses_with("λεγουσ", fold=True, rng=((17, 1), (19, 10))), "|", verses_with("λεγων", fold=True, rng=((17, 1), (19, 10))))
for k in [(17, 15), (18, 17), (18, 20), (19, 5), (19, 6), (19, 8), (19, 9)]:
    print("RP %d:%d" % k, RP[k])
# WEB quotation marks 18:4-18:24 and 19:5-19:9
for rng in (((18, 4), (18, 24)), ((19, 5), (19, 9))):
    seq = []
    for k in ORDER:
        if rng[0] <= k <= rng[1]:
            v = WEB.get(k, "")
            seq.append("%d:%d[%s]" % (k[0], k[1], "".join(c for c in v if c in "\u201c\u201d\u2018\u2019\"")))
    print("WEB quote marks", " ".join(seq))

# 6. per-row disclosure: SBLGNT signs in span; RP marks at first/interior/after
def idx(k):
    return ORDER.index(k)
def span_keys(span):
    m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$", span)
    a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
    return ORDER[idx(a):idx(b) + 1]
json.dump({"pm_in_range": {k: fmt(v) for k, v in PMK.items()}}, open(W + "\\pm_in_range.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False)
for r in rows:
    ks = span_keys(r["span"])
    after = ORDER[idx(ks[-1]) + 1]
    blob = " ".join(s for _, s in strings({k: v for k, v in r.items() if k not in ("span",)}, ""))
    sents = re.split(r"(?<=[.)])\s+", blob)
    signsents = [s for s in sents if "sign" in s.lower()]
    named = set()
    for s in signsents:
        for m in re.finditer(r"(?<![\d.])(\d{1,2}):(\d{1,2})(?![\d])", s):
            named.add((int(m.group(1)), int(m.group(2))))
        for m in re.finditer(r"sbl:Rev\.(\d+)\.(\d+)", s):
            named.add((int(m.group(1)), int(m.group(2))))
    out = {}
    for pk, pv in PMK.items():
        inspan = set(ks) & pv
        if "sbl" in pk.lower() and "sign" in pk.lower() or pk == "sbl_variant_sites":
            out[pk] = "span:" + fmt(inspan) + " | row-named-in-sign-sentences:" + fmt(named & set(ks)) + " | missing:" + fmt(inspan - named)
        elif "rp" in pk.lower() and "sbl" not in pk.lower():
            rel = (set(ks) | {after}) & pv
            if rel:
                out[pk] = "first/interior/after hits:" + fmt(rel)
    print("ROW", r["decision_id"], r["span"], "after", "%d:%d" % after, out)
