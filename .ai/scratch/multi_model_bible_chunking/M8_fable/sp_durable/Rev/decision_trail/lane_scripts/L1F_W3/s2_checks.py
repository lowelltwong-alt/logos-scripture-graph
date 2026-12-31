# L1F W3 lane script 2: byte checks of the four rows + structure exploration of the pinned JSON inputs.
# Reads pinned files by exact path; writes only work\s2_report.txt.
import importlib.util, json, re, sys, unicodedata, collections

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W3\work"
BK = SP + "\\Rev"

out = []
def P(*a):
    out.append(" ".join(str(x) for x in a))

spec = importlib.util.spec_from_file_location("rev_lib", BK + r"\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec)
sys.modules["rev_lib"] = rev_lib
spec.loader.exec_module(rev_lib)
skel = getattr(rev_lib, "skeleton", None) or sys.modules["greek_lib"].skeleton

def read_tsv(p):
    d = {}
    for line in open(p, encoding="utf-8", newline="").read().split("\n"):
        if not line:
            continue
        ref, text = line.split("\t", 1)
        m = re.match(r"Rev\.(\d+)\.(\d+)$", ref)
        d[(int(m[1]), int(m[2]))] = text
    return d

W = {"rp": read_tsv(BK + r"\Rev_rp.txt"), "sbl": read_tsv(BK + r"\Rev_sbl.txt")}
WEB = rev_lib.load_web_clean()
P("witness verses: rp", len(W["rp"]), "sbl", len(W["sbl"]), "web", len(WEB), "web key sample", list(WEB.items())[0][0])

rows = [json.loads(l) for l in open(WORK + r"\W3_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]

def is_gl(ch):
    o = ord(ch)
    return (0x370 <= o <= 0x3FF or 0x1F00 <= o <= 0x1FFF) and unicodedata.category(ch)[0] == "L"
def is_sig(ch):
    return 0x2E00 <= ord(ch) <= 0x2E05
INNER = set(" ,.;\u00b7\u0387\u037e\u2019\u02bc\u1fbd\u1fbf'")
def is_comb(ch):
    return unicodedata.category(ch)[0] == "M"

def greek_runs(s):
    runs = []
    i, n = 0, len(s)
    while i < n:
        if is_gl(s[i]) or is_sig(s[i]):
            j = i
            last = i
            while j < n and (is_gl(s[j]) or is_sig(s[j]) or is_comb(s[j]) or s[j] in INNER):
                if is_gl(s[j]) or is_comb(s[j]) or s[j] in "\u1fbd\u1fbf":
                    last = j
                j += 1
            runs.append((i, last + 1, s[i:last + 1]))
            i = last + 1
        else:
            i += 1
    return runs

REFTOK = re.compile(r"\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
ENTRY = re.compile(r"^(web|rp|sbl):Rev\.(\d+)\.(\d+)(?:-Rev\.(\d+)\.(\d+))?")
TRAIL = " .,;\u00b7\u0387\u037e"
PROSE = ["boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"]

def bounded(q, text):
    k = text.find(q)
    if k < 0:
        return None
    b = k == 0 or not (is_gl(text[k - 1]) or is_comb(text[k - 1]))
    e = k + len(q) == len(text) or not (is_gl(text[k + len(q)]) or is_comb(text[k + len(q)]))
    return b and e

distinct = collections.OrderedDict()
P("\n==== QUOTATION CHECK ====")
for r in rows:
    rid = r["decision_id"]
    tot = bad = unb = 0
    webq = 0
    for f in PROSE + ["boundary_evidence_refs", "observed_substrate_signals"]:
        vals = r[f] if isinstance(r[f], list) else [r[f]]
        for s in vals:
            ent = ENTRY.match(s) if f == "boundary_evidence_refs" else None
            for (a, b, q) in greek_runs(s):
                tot += 1
                m = REFTOK.match(s, b)
                if m:
                    face, c, v = m[1], int(m[2]), int(m[3])
                elif ent and ent[1] in ("rp", "sbl"):
                    face, c, v = ent[1], int(ent[2]), int(ent[3])
                else:
                    face = None
                if face is None:
                    unb += 1
                    where = [(fc, cv) for fc in ("rp", "sbl") for cv, t in W[fc].items() if (3, 22) <= cv <= (6, 1) and q in t]
                    P("UNBOUND", rid, f, repr(q), "found:", where[:4], "ctx:", s[max(0, a - 40):a])
                    continue
                t = W[face].get((c, v))
                if t is None or q not in t:
                    bad += 1
                    P("NOT-FOUND", rid, f, face, c, v, repr(q))
                    continue
                bd = bounded(q, t)
                head = t.startswith(q)
                end = t.rstrip(TRAIL).endswith(q)
                key = (face, c, v, q)
                if key not in distinct:
                    distinct[key] = [head, end, bd, set()]
                distinct[key][3].add(rid[-1])
            for m in re.finditer(r"\u201c([^\u201d]+)\u201d(\s*\(web:Rev\.(\d+)\.(\d+)\))?", s):
                webq += 1
                if not m[2]:
                    P("WEBQUOTE-NO-REF", rid, f, repr(m[1]))
                    continue
                t = WEB.get((int(m[3]), int(m[4])), "")
                raw = m[1] in t
                nofn = m[1] in t.replace("[fn]", "")
                lib = rev_lib.web_quote_found(m[1], [t])
                P("WEBQUOTE", rid, f, "%s:%s" % (m[3], m[4]), "raw", raw, "nofn", nofn, "lib", lib, repr(m[1]), "| starts verse:", t.replace("[fn]", "").lstrip().startswith(m[1]))
    claim = re.search(r"(\d+) Greek and (\d+) WEB quotations", r["device_notes"])
    P("ROW", rid, "greek runs total", tot, "not found", bad, "unbound", unb, "web quotes", webq, "| row claims", claim.groups() if claim else None)
P("\n-- distinct bound quotes: face c:v H(head) E(end) B(word-bounded) rows | text")
for (face, c, v, q), (h, e, bd, rs) in distinct.items():
    P("%s %d:%d %s%s%s %s | %s" % (face, c, v, "H" if h else "-", "E" if e else "-", "B" if bd else "!", "".join(sorted(rs)), q))

P("\n==== VERSE TEXT (RP then SBL) for the seam verses ====")
for cv in [(3, 22), (4, 1), (4, 2), (4, 8), (4, 9), (4, 10), (4, 11), (5, 1), (5, 5), (5, 7), (5, 8), (5, 9), (5, 10), (5, 11), (5, 12), (5, 13), (5, 14), (6, 1)]:
    P("rp  %d:%d %s" % (cv[0], cv[1], W["rp"][cv]))
    if cv in [(4, 9), (4, 11), (5, 9), (5, 10), (5, 13), (5, 14), (6, 1), (4, 2), (4, 1)]:
        P("sbl %d:%d %s" % (cv[0], cv[1], W["sbl"][cv]))
P("\n==== WEB text 4:1 4:9 5:9 5:10 5:11 ====")
for cv in [(4, 1), (4, 9), (5, 9), (5, 10), (5, 11)]:
    P("web %d:%d %s" % (cv[0], cv[1], WEB[cv]))

P("\n==== LEGEIN PATTERN (skeleton tokens legont- legous- legon) and other speech verbs, RP 3:22..6:1 ====")
LEG = ("\u03bb\u03b5\u03b3\u03bf\u03bd\u03c4", "\u03bb\u03b5\u03b3\u03bf\u03c5\u03c3")
LEGON = "\u03bb\u03b5\u03b3\u03c9\u03bd"
for cv in sorted(W["rp"]):
    if not ((3, 22) <= cv <= (6, 1)):
        continue
    toks = skel(W["rp"][cv]).split()
    pat = [(i, t) for i, t in enumerate(toks) if t.startswith(LEG) or t == LEGON]
    oth = [(i, t) for i, t in enumerate(toks) if (t.startswith("\u03bb\u03b5\u03b3") or t.startswith("\u03b5\u03b9\u03c0") or t.startswith("\u03ba\u03b7\u03c1\u03c5\u03c3\u03c3") or t.startswith("\u03b1\u03b4\u03bf\u03c5\u03c3")) and (i, t) not in pat]
    if pat or oth:
        P("%d:%d ntok=%d pattern=%s other=%s" % (cv[0], cv[1], len(toks), pat, oth))

def inrange(c, v):
    return (3, 22) <= (c, v) <= (6, 1)
RX = re.compile(r"Rev\.(\d+)\.(\d+)\b|\"(\d+):(\d+)\"|\[(\d+), (\d+)\]")
def hits_range(node):
    d = json.dumps(node, ensure_ascii=False)
    for m in RX.finditer(d):
        g = [x for x in m.groups() if x is not None]
        if inrange(int(g[0]), int(g[1])):
            return True
    return False
def sketch(name, obj):
    P("\n==== STRUCTURE %s ====" % name)
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, dict):
                P("  %s: dict(%d) keys=%s" % (k, len(v), list(v)[:14]))
            elif isinstance(v, list):
                P("  %s: list(%d) first=%s" % (k, len(v), json.dumps(v[0], ensure_ascii=False)[:160] if v else None))
            else:
                P("  %s: %s" % (k, json.dumps(v, ensure_ascii=False)[:200]))

inv = json.load(open(BK + r"\rev_device_inventory.json", encoding="utf-8"))
sketch("rev_device_inventory.json", inv)
csc = inv.get("citation_sweep_constants", {})
P("-- families with pairs in 3:22..6:1 (RP pairs; SBL-only pairs)")
roles = csc.get("family_role", {})
for k, v in csc.items():
    if k.endswith("_PAIRS") and isinstance(v, list):
        hit = [tuple(x) for x in v if isinstance(x, list) and len(x) == 2 and inrange(x[0], x[1])]
        if hit:
            fam = k.replace("_SBL_ONLY_PAIRS", "").replace("_PAIRS", "")
            P("  %s role=%s: %s" % (k, roles.get(fam), hit))
P("-- family_members (families of interest)")
fm = csc.get("family_members", {})
for fam in ("DOXOLOGY", "AMEN", "SEAL", "VISION", "AUDITION", "HYMN_AXIOS", "TRISAGION", "VISION_META_TAUTA", "KAI_IDOU", "EN_PNEUMATI"):
    P("  %s: %s" % (fam, json.dumps(fm.get(fam), ensure_ascii=False)[:300]))
P("-- attribution:", json.dumps(inv.get("attribution"), ensure_ascii=False)[:500])
# formula-level entries that hit selected verses
SEL = {(3, 22), (4, 1), (4, 2), (4, 5), (4, 8), (4, 9), (4, 10), (4, 11), (5, 1), (5, 2), (5, 6), (5, 9), (5, 11), (5, 12), (5, 13), (5, 14), (6, 1)}
def walk(node, path):
    if isinstance(node, dict):
        for k, v in node.items():
            yield from walk(v, path + [str(k)])
        yield path, node
    elif isinstance(node, list):
        for i, v in enumerate(node):
            if isinstance(v, (dict, list)):
                yield from walk(v, path + [str(i)])
cnt = 0
P("-- formula-level nodes (dicts with a 'pattern'-like key): key name, family, rp verses in range, quotes in range")
for path, node in walk(inv, []):
    if isinstance(node, dict) and any(k in node for k in ("pattern", "regex", "formula")) and path and path[0] != "citation_sweep_constants":
        if not hits_range(node):
            continue
        cnt += 1
        if cnt > 60:
            break
        small = {}
        for k, v in node.items():
            dv = json.dumps(v, ensure_ascii=False)
            if isinstance(v, (str, int, float, bool)) or v is None:
                small[k] = v if not isinstance(v, str) else v[:120]
            elif isinstance(v, list):
                keep = [x for x in v if hits_range(x)]
                if keep:
                    small[k] = keep[:8]
            elif isinstance(v, dict):
                keep = {kk: vv for kk, vv in v.items() if hits_range({kk: vv}) or hits_range(kk)}
                if keep:
                    small[k] = keep
        P("  /".join(path), json.dumps(small, ensure_ascii=False)[:900])

pm = json.load(open(BK + r"\pmarks_Rev.json", encoding="utf-8"))
sketch("pmarks_Rev.json", pm)
P("-- pmarks entries in 3:22..6:1 per key")
for k, v in pm.items():
    if isinstance(v, list):
        keep = [x for x in v if hits_range(x)]
        P("  %s: %s" % (k, json.dumps(keep, ensure_ascii=False)[:1200]))
    elif isinstance(v, dict):
        keep = {kk: vv for kk, vv in v.items() if hits_range(kk) or hits_range({kk: 0})}
        if keep:
            P("  %s (dict keys in range): %s" % (k, json.dumps(keep, ensure_ascii=False)[:1200]))

plan = json.load(open(BK + r"\strategy_plan_Rev.json", encoding="utf-8"))
sketch("strategy_plan_Rev.json", plan)
cal = plan.get("cal_no_onset", {})
P("-- cal_no_onset keys:", list(cal))
for k, v in cal.items():
    if k != "verses_web":
        P("  cal.%s: %s" % (k, json.dumps(v, ensure_ascii=False)[:2600]))
vw = cal.get("verses_web", [])
P("  verses_web count", len(vw), "sample", vw[:3])
vws = json.dumps(vw)
for probe in ("4:1", "4:2", "4:9", "4:10", "5:1", "5:2", "5:6", "5:8", "5:11", "5:14", "6:1"):
    c, v = probe.split(":")
    present = any((x == probe) or (x == "Rev.%s.%s" % (c, v)) or (x == [int(c), int(v)]) for x in vw)
    P("  in verses_web %s: %s" % (probe, present))
for k, v in plan.items():
    if isinstance(v, list):
        for x in v:
            d = json.dumps(x, ensure_ascii=False)
            if re.search(r"\"P1[0123]\"|\"W3\"|4:1-5:14|hymns as unit", d):
                P("  plan.%s item: %s" % (k, d[:1500]))
    elif isinstance(v, dict) and k != "cal_no_onset":
        for kk, x in v.items():
            d = json.dumps(x, ensure_ascii=False)
            if kk in ("P10", "P11", "P12", "P13", "W3") or re.search(r"4:1-5:14|hymns as unit", kk + d[:200]):
                P("  plan.%s.%s: %s" % (k, kk, d[:1500]))

dep = json.load(open(BK + r"\rev_web_departures.v1.json", encoding="utf-8"))
sketch("rev_web_departures.v1.json", dep)
for x in dep.get("departure_list", []):
    if hits_range(x):
        P("  departure:", json.dumps(x, ensure_ascii=False)[:1800])

for name, key in ((r"\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    j = json.load(open(BK + name, encoding="utf-8"))
    P("\n==== RULING %s key %s ====" % (name, key))
    P(json.dumps(j.get(key), ensure_ascii=False, indent=0)[:7000])

P("\n==== TIER-WORD SENTENCE CHECK ====")
TIER = re.compile(r"MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE")
for r in rows:
    for f in PROSE[:3]:
        sents = re.split(r"(?<=[.])\s+(?=[A-Z0-9\u00a7\u201c])", r[f])
        lack = [s for s in sents if not TIER.search(s)]
        P(r["decision_id"], f, "sentences", len(sents), "without tier word", len(lack))
        for s in lack:
            P("   NO-TIER:", s[:230])
    for s in r["boundary_evidence_refs"]:
        if not TIER.search(s):
            P("   REF-NO-TIER:", r["decision_id"], s[:160])

P("\n==== LEXICON (C7 narrated order / reception; C11 book names) ====")
LEX = r"sequel|flashback|recapitulat|parallel account|cycle|restart|preterist|historicist|futurist|idealist|millenni|Rome|Roman|Nero|Domitian|church|Christ|Jesus|Messiah|Trinity|Holy Spirit|Israel|Ezekiel|Daniel|Isaiah|Zechariah|Psalm|Exodus|Genesis|Jeremiah|allusion|allude|echo|earlier|later|previous|meanwhile|during|again|then |before|afterwards|first time|returns"
for r in rows:
    for f in PROSE + ["boundary_evidence_refs", "observed_substrate_signals"]:
        vals = r[f] if isinstance(r[f], list) else [r[f]]
        for s in vals:
            for m in re.finditer(LEX, s):
                P(r["decision_id"], f, "[%s]" % m[0], "...%s..." % s[max(0, m.start() - 70):m.end() + 60].replace("\n", " "))

P("\n==== ROW FACTS ====")
for r in rows:
    P(r["decision_id"], r["span"], r["parent_collection"], r["unit_type"], r["confidence"], "idx", r["chunk_index_in_book"], "keys", len(r))

P("\n==== EXTRACT SCHEMA (W3_word_study.v1.jsonl) ====")
pat = collections.Counter()
first = {}
n = 0
with open(BK + r"\review\extracts\W3_word_study.v1.jsonl", encoding="utf-8") as f:
    for line in f:
        if not line.strip():
            continue
        n += 1
        o = json.loads(line)
        if n == 1:
            P("header keys:", list(o)[:40])
            P("header (cut):", json.dumps(o, ensure_ascii=False)[:900])
            continue
        kk = tuple(list(o)[:12])
        pat[kk] += 1
        if kk not in first:
            first[kk] = json.dumps(o, ensure_ascii=False)[:700]
P("lines:", n)
for kk, c in pat.most_common(6):
    P("  n=%d keys=%s" % (c, kk))
    P("     first:", first[kk])

open(WORK + r"\s2_report.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("report lines:", len(out), "chars:", sum(len(x) for x in out))
for l in out:
    if l.startswith(("ROW ", "NOT-FOUND", "UNBOUND", "WEBQUOTE-NO-REF")):
        print(l[:300])
