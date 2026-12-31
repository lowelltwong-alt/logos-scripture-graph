# L2 W10 lane: byte collation, C6 witness test, sign/diff lists, device pairs, measured-claim re-measure,
# tier-sentence scan, and layer (word-study extract) lookups. Read-only on SP; prints a bounded report.
import importlib.util, json, re, sys, collections

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W10\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
W = rev_lib.load_witnesses(); RP, SBL = W["rp"], W["sbl"]
PM = rev_lib.load_pmarks(); skel = rev_lib.skeleton
rows = [json.loads(l) for l in open(WORK + r"\W10_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
P = print

GKC = "\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F"
SIG = "\u2E00-\u2E05"
WORD = "[%s]?(?=[\u2019\u02BC]?[\u0370-\u03FF\u1F00-\u1FFF])[%s\u2019\u02BC]+[%s]?" % (SIG, GKC, SIG)
RUN = re.compile("%s(?:[,\u00B7\u0387;]?\\s+%s)*" % (WORD, WORD))
CITE = re.compile(r"\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
HEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")

def strings(v, path):
    if isinstance(v, str):
        yield path, v
    elif isinstance(v, list):
        for i, e in enumerate(v):
            yield from strings(e, "%s[%d]" % (path, i))

def span_verses(span):
    return rev_lib.expand_ref_token(span)

def sbl_tokens(text):
    out, inspan = [], False
    for raw in text.split():
        signed = inspan or any(ch in raw for ch in "\u2E00\u2E01\u2E02\u2E03")
        if "\u2E02" in raw: inspan = True
        if inspan: signed = True
        if "\u2E03" in raw: inspan = False
        for w in skel(raw).split():
            out.append((w, signed))
    return out

def c6(quote, c, v):
    qs = skel(quote).split()
    toks = sbl_tokens(SBL[(c, v)])
    words = [t[0] for t in toks]
    for i in range(len(words) - len(qs) + 1):
        if words[i:i + len(qs)] == qs:
            return True, any(t[1] for t in toks[i:i + len(qs)])
    return False, None

P("=== A. collation with cited-ref binding, and C6")
diffset = set(PM["rp_sbl_differences"]); signset = set(PM["sbl_variant_sites"])
tot = bad = 0; c6n = 0
allq = []
for r in rows:
    rid = r["decision_id"]; rj = json.dumps(r, ensure_ascii=False)
    sv = span_verses(r["span"])
    for k in r:
        for path, s in strings(r[k], k):
            head = HEAD.match(s) if path.startswith("boundary_evidence_refs") else None
            for m in RUN.finditer(s):
                q = m.group(0); tot += 1
                cm = CITE.match(s, m.end())
                if cm:
                    wit, c, v = cm.group(1), int(cm.group(2)), int(cm.group(3)); how = "cite"
                elif head:
                    wit, c, v = head.group(1), int(head.group(2)), int(head.group(3)); how = "head"
                else:
                    wit, c, v, how = None, None, None, "uncited"
                if wit:
                    src = RP if wit == "rp" else SBL
                    ok = q in src.get((c, v), "")
                    alt = ""
                    if not ok:
                        # a second quote in one sentence may be bound to a later cite; look for any verse of that witness near the span
                        near = [(cc, vv) for (cc, vv), t in src.items() if q in t]
                        alt = " found_at=%s" % ["%d:%d" % x for x in near[:5]]
                else:
                    near = [("rp", x) for x, t in RP.items() if q in t] or [("sbl", x) for x, t in SBL.items() if q in t]
                    ok = bool(near); alt = " found_at=%s" % ["%s %d:%d" % (a, b[0], b[1]) for a, b in near[:5]]
                allq.append((rid, path, q, wit, c, v, ok))
                if not ok or how == "uncited":
                    bad += (0 if ok else 1)
                    P("  %s %s %s [%s %s] ok=%s%s :: %s" % (rid, path, how, wit, "%s:%s" % (c, v), ok, alt, q))
                if wit == "rp" and ok and ("Rev.%d.%d" % (c, v) in diffset or "Rev.%d.%d" % (c, v) in signset):
                    c6n += 1
                    contig, onsign = c6(q, c, v)
                    if (not contig) or onsign:
                        disclosed = ("sbl:Rev.%d.%d" % (c, v)) in rj
                        P("  C6 %s %s rp %d:%d contiguous_in_sbl=%s on_sign=%s sbl_disclosed_in_row=%s :: %s" % (rid, path, c, v, contig, onsign, disclosed, q))
P("  quotes=%d not_exact_substring=%d rp_quotes_at_diff_or_sign_verses_tested=%d" % (tot, bad, c6n))

P("=== B. sign / difference / pilcrow sets per row (pmarks) vs numbers the row writes")
rps = set(PM["rp_paragraph_starts"]); mid = PM["rp_paragraph_midverse"]
def nxt(c, v):
    return (c, v + 1) if v < rev_lib.LAST_VERSE[c] else ((c + 1, 1) if c + 1 in rev_lib.LAST_VERSE else None)
for r in rows:
    sv = span_verses(r["span"]); refs = ["Rev.%d.%d" % x for x in sv]
    after = nxt(*sv[-1])
    signs = [x[4:].replace(".", ":") for x in refs if x in signset]
    diffs = [x[4:].replace(".", ":") for x in refs if x in diffset]
    pil = [x[4:].replace(".", ":") for x in refs if x in rps]
    pil_after = ("Rev.%d.%d" % after in rps) if after else None
    midv = [x for x in refs if x in mid]
    dn = r["device_notes"]
    st_sign = re.findall(r"[^.]*?(?:sign verses|SBL sign)[^.]*?\(EXTRACTED\)", dn)
    st_diff = re.findall(r"[^.]*?(?:wording differs|difference verses)[^.]*?\(EXTRACTED\)", dn)
    P("  %s signs=%s diffs=%s rp_pilcrow_in_span=%s rp_pilcrow_after=%s midverse=%s" % (r["decision_id"], signs, diffs, pil, pil_after, midv))
    P("     stated_sign: %s" % [re.findall(r"\d+:\d+", x) for x in st_sign])
    P("     stated_diff: %s" % [re.findall(r"\d+:\d+", x) for x in st_diff])
    P("     pilcrow sentences: %s" % [(("NO " if re.search(r"no RP pilcrow", x) else "YES ") + ",".join(re.findall(r"\d+:\d+", x))) for x in re.findall(r"[^.]*pilcrow[^.]*\.", r["boundary_rationale"] + " " + r["strongest_rejected_alternative"] + " " + dn)])

P("=== C. device inventory: families per verse 21:8-22:21")
dv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
csc = dv["citation_sweep_constants"]
fam = collections.defaultdict(list)
def norm_pair(x):
    if isinstance(x, str):
        m = re.match(r"(?:Rev\.)?(\d+)[.:](\d+)$", x); return (int(m.group(1)), int(m.group(2))) if m else None
    if isinstance(x, (list, tuple)) and len(x) == 2: return (int(x[0]), int(x[1]))
    return None
for k, v in csc.items():
    if k.endswith("_PAIRS") and isinstance(v, list):
        for x in v:
            p = norm_pair(x)
            if p and ((p[0] == 21 and p[1] >= 8) or p[0] == 22):
                fam[p].append(k[:-6])
P("  shape of one PAIRS value:", json.dumps(next(v for k, v in csc.items() if k.endswith("_PAIRS") and v)[:2]))
for p in sorted(fam):
    P("  %d:%d %s" % (p[0], p[1], fam[p]))
fk = collections.defaultdict(list)
for k, v in dv["formulae"].items():
    for x in v.get("verses_rp", []):
        p = norm_pair(x)
        if p and ((p[0] == 21 and p[1] >= 9) or p[0] == 22):
            fk[p].append(k)
for p in [(21, 15), (21, 18), (21, 22), (22, 1), (22, 10), (22, 12), (22, 16), (22, 17), (22, 20)]:
    P("  formula keys rp %d:%d: %s" % (p[0], p[1], fk.get(p)))
P("  family_role keys present:", [k for k in csc if "role" in k.lower()][:6])
for k in csc:
    if "role" in k.lower() and isinstance(csc[k], dict):
        P("   roles(sample):", json.dumps({a: b for a, b in csc[k].items() if a in ("TRUE_WORDS", "DOXOLOGY", "BEATITUDE", "KAGO_IOANNES", "PANTOKRATOR_TITLE", "SEAL_ERCHOU", "COMING_SOON", "AMEN", "GRACE_BENEDICTION", "DEURO_DEIXO", "EN_PNEUMATI", "ALPHA_OMEGA", "KAI_IDOU", "VISION")})[:700])

P("=== D. re-measure of the rows' measured claims")
def lcr(a, b):
    A, B = skel(a).split(), skel(b).split(); best = (0, 0)
    for i in range(len(A)):
        for j in range(len(B)):
            n = 0
            while i + n < len(A) and j + n < len(B) and A[i + n] == B[j + n]: n += 1
            if n > best[0]: best = (n, i)
    return best
for (x, y) in (((21, 9), (17, 1)), ((22, 9), (19, 10)), ((22, 6), (1, 1)), ((22, 5), (21, 25))):
    n, i = lcr(RP[x], RP[y]); n2, i2 = lcr(SBL[x], SBL[y])
    P("  longest common skeleton-word run %d:%d ~ %d:%d  RP=%d (starts at word %d of the first)  SBL=%d" % (x[0], x[1], y[0], y[1], n, i, n2))
def verses_with(wit, words):
    ws = words.split(); out = []
    for k, t in wit.items():
        T = skel(t).split()
        if any(T[i:i + len(ws)] == ws for i in range(len(T))): out.append("%d:%d" % k)
    return out
edeixen = skel(RP[(22, 1)]).split()[1]; kem = " ".join(skel(RP[(22, 1)]).split()[0:3])
P("  RP verses with skeleton word #1 of 22:1 (the verb form):", verses_with(RP, edeixen), "| SBL:", verses_with(SBL, edeixen))
P("  RP verses with skeleton words 0-2 of 22:1:", verses_with(RP, kem), "| byte-exact words 0-2:", ["%d:%d" % k for k, t in RP.items() if " ".join(RP[(22, 1)].split()[0:3]) in t])
et = " ".join(skel(RP[(22, 7)]).split()[2:4])
P("  RP verses with skeleton words 2-3 of 22:7 (coming saying, last two words of the formula):", verses_with(RP, et), "| SBL:", verses_with(SBL, et))
klm = " ".join(RP[(22, 6)].split()[0:3])
P("  RP verses byte-holding words 0-2 of 22:6:", ["%d:%d" % k for k, t in RP.items() if klm.rstrip(",") in t])
stem = skel(RP[(22, 18)]).split()[0][:7]
P("  stem (first 7 skeleton letters of 22:18 word 0) inside 21:9-22:21: RP", sorted({"%d:%d" % k for k, t in RP.items() if (k >= (21, 9)) and any(w.startswith(stem) for w in skel(t).split())}), "SBL", sorted({"%d:%d" % k for k, t in SBL.items() if (k >= (21, 9)) and any(w.startswith(stem) for w in skel(t).split())}))
eti = skel(RP[(22, 11)]).split()
P("  22:11 RP skeleton words:", len(eti), "count of the word that ends the verse:", eti.count(eti[-1]))
amen = skel(RP[(22, 21)]).split()[-1]
P("  amen word in RP 22:20:", amen in skel(RP[(22, 20)]).split(), "RP 22:21:", amen in skel(RP[(22, 21)]).split(), "SBL 22:20:", amen in skel(SBL[(22, 20)]).split(), "SBL 22:21:", amen in skel(SBL[(22, 21)]).split())
P("  LAST_VERSE ch22 web/rp/sbl:", rev_lib.LAST_VERSE[22], rev_lib.GREEK_LAST_VERSE[22], rev_lib.SBL_LAST_VERSE[22])
P("  RP 22:12 and 22:14 and 22:7 hold a say-word (skeleton starts with the stem of 22:6 word 1 or 22:17's 3pl):", [(k, [w for w in skel(RP[k]).split() if w.startswith(skel(RP[(22, 6)]).split()[1][:3]) or w.startswith("ειπ")]) for k in ((22, 7), (22, 12), (22, 14), (22, 18))])
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
P("  WEB departures inside 21:9-22:21:", [e["ref"] for e in dep["departure_list"] if tuple(int(x) for x in e["ref"].split(".")[1:]) >= (21, 9)])

P("=== E. sentences tagged EXTRACTED or MEASURED that carry a grammatical label")
GL = re.compile(r"first[- ]person|third[- ]person|second[- ]person|imperative|participle|plural|singular|vocative|subjunctive|purpose clause|conditional|negat|future|aorist|nominative|accusative|genitive|dative|in the (?:first|third) person", re.I)
TS = re.compile(r"(.*?\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)\.?)", re.S)
for r in rows:
    for k in r:
        for path, s in strings(r[k], k):
            for m in TS.finditer(s):
                sent, tier = m.group(1).strip(), m.group(2)
                if tier in ("EXTRACTED", "MEASURED") and GL.search(sent):
                    P("  %s %s [%s] %s" % (r["decision_id"], path, tier, sent))

P("=== F. layer lookups (W10 word-study extract)")
words, lem = {}, {}
with open(SP + r"\Rev\review\extracts\W10_word_study.v1.jsonl", encoding="utf-8") as f:
    first = True
    for line in f:
        if not line.strip(): continue
        o = json.loads(line)
        if first: first = False; continue
        if "id" in o: words[o["id"]] = o
        else: lem[o["key"]] = o
cen = collections.Counter()
for o in words.values():
    for fld in ("strongs", "parse_code", "parse_decoded", "lemma"):
        d = o.get(fld) or {}
        cen[(o["witness"], fld, d.get("tier"), d.get("src"), d.get("key"))] += 1
    extra = set(o) - {"id", "ref", "witness", "index", "token", "aligned", "edition_word", "strongs", "parse_code", "parse_decoded", "lemma", "lexeme_keys", "twin"}
    if extra: cen[(o["witness"], "EXTRA_KEYS", tuple(sorted(extra)))] += 1
for k, n in sorted(cen.items(), key=lambda x: str(x)): P("  census", k, n)
sb = next(o for o in words.values() if o["witness"] == "sbl" and o["ref"] == "Rev.22.20" and o["index"] == 7)
P("  one SBL row raw:", json.dumps(sb, ensure_ascii=False)[:1500])

def cgn(o):
    code = (o.get("parse_code") or {}).get("value") or ""
    if o["witness"] == "rp":
        for seg in code.split("-")[1:]:
            m = re.match(r"^([NGDAV])([SP])([MFN])$", seg)
            if m: return m.group(1), m.group(2), m.group(3), None
            m = re.match(r"^([123])([NGDAV])([SP])$", seg)
            if m: return m.group(2), m.group(3), None, m.group(1)
            m = re.match(r"^([123])([SP])$", seg)
            if m: return None, m.group(2), None, m.group(1)
        return None, None, None, None
    c = code.replace(" ", "")
    c = c[-8:] if len(c) >= 8 else c
    if len(c) == 8:
        f = lambda ch: None if ch == "-" else ch
        return f(c[4]), f(c[5]), f(c[6]), f(c[0])
    return None, None, None, None
def line(o):
    tw = (o.get("twin") or {}).get("value")
    t = words.get(tw) if tw else None
    return "%s %s code=%s dec=%s lem=%s str=%s keys=%s%s | twin=%s%s" % (
        o["id"], o["token"], (o.get("parse_code") or {}).get("value"), (o.get("parse_decoded") or {}).get("summary") or json.dumps((o.get("parse_decoded") or {}).get("value"), ensure_ascii=False),
        (o.get("lemma") or {}).get("value"), (o.get("strongs") or {}).get("value"), o.get("lexeme_keys"),
        (" contested=%s" % o["contested_keys"]) if o.get("contested_keys") else "", tw,
        (" code=%s dec=%s lem=%s" % ((t.get("parse_code") or {}).get("value"), (t.get("parse_decoded") or {}).get("summary") or json.dumps((t.get("parse_decoded") or {}).get("value"), ensure_ascii=False), (t.get("lemma") or {}).get("value"))) if t else "")
WANT = {"Rev.21.9": [10, 11, 12, 22, 23, 24, 25], "Rev.21.10": [0, 1, 9, 10, 12, 13], "Rev.21.11": [0], "Rev.21.15": [0, 1, 2, 5, 9, 10], "Rev.21.16": [11, 12], "Rev.21.17": [0, 1],
        "Rev.21.20": [4, 5], "Rev.21.21": [14, 15], "Rev.21.22": [0, 1, 2, 3], "Rev.22.1": [0, 1, 2], "Rev.22.5": [18, 19, 20, 21, 22], "Rev.22.6": [0, 1, 2, 16, 17, 18, 19],
        "Rev.22.7": [0, 1, 2, 3, 4, 5, 6], "Rev.22.9": [0, 1, 2, 3, 4, 21, 22, 23], "Rev.22.10": [0, 1, 2, 3, 4], "Rev.22.14": [0, 1, 2, 3, 4, 5, 9, 18],
        "Rev.22.19": [0, 1, 2, 3], "Rev.22.12": [0, 1, 2]}
ALLV = ["Rev.22.8", "Rev.22.11", "Rev.22.16", "Rev.22.17", "Rev.22.18", "Rev.22.20", "Rev.22.21"]
byref = collections.defaultdict(list)
for o in words.values(): byref[(o["witness"], o["ref"])].append(o)
for k in byref: byref[k].sort(key=lambda o: o["index"])
for ref in sorted(set(WANT) | set(ALLV), key=lambda r: tuple(int(x) for x in r.split(".")[1:])):
    for o in byref[("rp", ref)]:
        if ref in ALLV or o["index"] in WANT[ref]: P("  " + line(o))
    for o in byref[("sbl", ref)]:
        tw = (o.get("twin") or {}).get("value")
        if (not tw) and (ref in ALLV or ref in ("Rev.22.6", "Rev.22.14", "Rev.21.9")): P("  [sbl no twin] " + line(o))
P("  first-person tokens in rp 21:18:", [o["id"] for o in byref[("rp", "Rev.21.18")] if cgn(o)[3] == "1"], "tokens:", len(byref[("rp", "Rev.21.18")]))
P("  --- twin pairs whose case/number/gender/person differ by parse code (part W10)")
nd = 0
for o in words.values():
    if o["witness"] != "rp": continue
    tw = (o.get("twin") or {}).get("value"); t = words.get(tw) if tw else None
    if not t: continue
    a, b = cgn(o), cgn(t)
    d = [n for n, x, y in zip(("case", "number", "gender", "person"), a, b) if x and y and x != y]
    if d:
        nd += 1; P("   DIS %s %s | %s" % (d, line(o), ""))
P("   pairs differing:", nd, "| rp rows with twin:", sum(1 for o in words.values() if o["witness"] == "rp" and (o.get("twin") or {}).get("value")), "| rp rows:", sum(1 for o in words.values() if o["witness"] == "rp"))
def T(s, n=130):
    s = s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "..."
P("  --- lemma rows")
shown = False
for key in ("G1166", "G3140", "G4098", "G4352", "G3354", "G4113", "G1442", "G0165", "G0667", "G2064", "G3004", "G2400"):
    L = lem.get(key)
    if not L: P("  lemma row", key, "ABSENT from the extract"); continue
    bo = L["book_occurrences"]
    P("  %s headwords=%s[%s %s] sbl_lemmas=%s rp_count=%s rp_refs=%s sbl_count=%s" % (key, L["headwords"]["value"], L["headwords"].get("tier"), L["headwords"].get("src"), L["sbl_lemmas"]["value"], bo["rp"]["count"], bo["rp"]["refs"] if bo["rp"]["count"] <= 14 else [x for x in bo["rp"]["refs"] if x.startswith(("Rev.21.", "Rev.22."))], bo["sbl"]["count"]))
    for lx in ("tbesg", "abbott_smith", "lsj"):
        for e in L["lexicon"].get(lx, []):
            if not shown:
                P("    entry keys:", list(e.keys())); shown = True
            P("    %s src=%s tier=%s key=%s :: %s" % (lx, e.get("src"), e.get("tier"), e.get("key"), T({k2: T(v2, 90) for k2, v2 in e.items() if k2 not in ("src", "tier", "key", "byte_offset", "matched")}, 330 if lx == "tbesg" else 150)))
P("  abbott_smith entries under K_AS_LEMMA_UNNUMBERED in the whole extract:", sum(1 for L in lem.values() for e in L["lexicon"].get("abbott_smith", []) if e.get("key") == "K_AS_LEMMA_UNNUMBERED"))
