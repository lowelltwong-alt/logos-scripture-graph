"""K1 (heb_toolkit_review_k1_a1#e1): re-measure TOOLKIT.md's Hebrews facts on the pinned bytes.
Read-only on every pinned file, opened by exact path. Writes only k1_measure.json beside this script.
Greek comparison uses heb_lib.skeleton (E-66); witness bytes are never normalized.
"""
import importlib.util, json, os, re, sys, unicodedata
from collections import Counter

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
H = SP + "\\Heb\\"
HERE = os.path.dirname(os.path.abspath(__file__))
R = {}


def rec(k, v):
    R[k] = v


def jload(n):
    with open(H + n, encoding="utf-8") as f:
        return json.load(f)


def tload(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


# ---------- heb_lib (import in place; never its selftest) ----------
path_before = list(sys.path)
spec = importlib.util.spec_from_file_location("heb_lib", H + r"tools\heb_lib.py")
hl = importlib.util.module_from_spec(spec)
sys.modules["heb_lib"] = hl
spec.loader.exec_module(hl)
sk = hl.skeleton
gl = sys.modules.get("greek_lib")
rec("heblib.sys_path_unchanged", sys.path == path_before)
rec("heblib.greek_lib_registered_path", os.path.normcase(os.path.abspath(getattr(gl, "__file__", "")))
    == os.path.normcase(os.path.abspath(SP + r"\..\greek_substrate\tools\greek_lib.py")))
rec("heblib.SBL_ABSENT_len", len(hl.SBL_ABSENT))
rec("heblib.WEB_EMPTY_len", len(hl.WEB_EMPTY))
rec("heblib.web_to_greek", {k: hl.web_to_greek(*v) for k, v in
                            {"13:25": (13, 25), "13:26": (13, 26), "14:1": (14, 1), "1:0": (1, 0)}.items()})
rec("heblib.greek_to_web_13_26", hl.greek_to_web(13, 26))
rec("heblib.sbl_prints", {k: hl.sbl_prints(*v) for k, v in {"13:25": (13, 25), "13:26": (13, 26), "14:1": (14, 1)}.items()})
rec("heblib.SPACES", list(hl.SPACES))
rec("heblib.REF_present", hasattr(hl, "REF"))

# ---------- witnesses ----------
TXT = {}
W = {}
ORDER = {}
for nm, fn in (("rp", "Heb_rp.txt"), ("sbl", "Heb_sbl.txt")):
    t = tload(H + fn)
    TXT[nm] = t
    lines = t.split("\n")
    assert lines[-1] == ""
    lines = lines[:-1]
    d, order = {}, []
    for l in lines:
        ref, body = l.split("\t", 1)
        _, c, v = ref.split(".")
        d[(int(c), int(v))] = body
        order.append((int(c), int(v)))
    W[nm], ORDER[nm] = d, order
    rec(nm + ".lines", len(lines))
    rec(nm + ".verses_unique", len(d))
    rec(nm + ".chapters", len({c for c, _ in d}))
    rec(nm + ".per_chapter", dict(Counter(str(c) for c, _ in order)))
    rec(nm + ".last_verse", "%d:%d" % order[-1])
    rec(nm + ".verse0_or_ch14", sum(1 for c, v in d if v == 0 or c > 13))
    rec(nm + ".ws_tokens_text", sum(len(b.split()) for b in d.values()))
    rec(nm + ".ws_tokens_fullline", sum(len(l.split()) for l in lines))
    rec(nm + ".nfc", unicodedata.is_normalized("NFC", t))
    for cp in (0x037E, 0x003B, 0x2019, 0x02BC, 0x1FBD, 0x1FBF, 0x0027, 0x00B6, 0x27E6, 0x27E7):
        ch = chr(cp)
        rec("%s.U+%04X" % (nm, cp), [sum(b.count(ch) for b in d.values()), sum(1 for b in d.values() if ch in b)])
    sp = Counter(ch for ch in t if 0x2E00 <= ord(ch) <= 0x2E7F)
    rec(nm + ".suppl_punct_block", {"U+%04X" % ord(k): n for k, n in sorted(sp.items())})
    rec(nm + ".suppl_punct_verses", sum(1 for b in d.values() if any(0x2E00 <= ord(ch) <= 0x2E7F for ch in b)))
    other = Counter(ch for ch in t if ord(ch) > 0x7E and not (0x0370 <= ord(ch) <= 0x03FF or 0x1F00 <= ord(ch) <= 0x1FFF))
    rec(nm + ".non_ascii_non_greek", {"U+%04X" % ord(k): n for k, n in sorted(other.items())})

rp, sbl = W["rp"], W["sbl"]
BOOK = ORDER["rp"]
rec("rp_sbl_same_order", ORDER["rp"] == ORDER["sbl"])
SKR = {k: sk(v) for k, v in rp.items()}
SKS = {k: sk(v) for k, v in sbl.items()}
diff = sorted(k for k in BOOK if SKR[k] != SKS[k])
rec("rp_sbl_skeleton_diff_verses", len(diff))
signs = {chr(c) for c in range(0x2E00, 0x2E04)}
sign_verses = sorted(k for k in BOOK if any(ch in signs for ch in sbl[k]))
rec("sbl_sign_verses_2E00_2E03", len(sign_verses))
rec("sbl_signs_total_2E00_2E03", sum(sum(1 for ch in sbl[k] if ch in signs) for k in BOOK))

# Hebrew block / double brackets / selah over the three extracts
WEBC = tload(H + "Heb_web_clean.txt")
USFM = tload(H + "Heb_web.usfm")


def heb_cp(t):
    return sum(1 for ch in t if 0x0590 <= ord(ch) <= 0x05FF or 0xFB1D <= ord(ch) <= 0xFB4F)


rec("hebrew_cp", {"rp": heb_cp(TXT["rp"]), "sbl": heb_cp(TXT["sbl"]), "web_clean": heb_cp(WEBC)})
rec("double_brackets", {n: [t.count("\u27e6"), t.count("\u27e7")] for n, t in (("rp", TXT["rp"]), ("sbl", TXT["sbl"]), ("web_clean", WEBC))})
rec("selah_web_clean_ci", WEBC.lower().count("selah"))
rec("selah_usfm_ci", USFM.lower().count("selah"))
rec("σελα_skeleton_substring", {"rp": sum(v.count("σελα") for v in SKR.values()), "sbl": sum(v.count("σελα") for v in SKS.values())})
rec("σελα_skeleton_word", {"rp": sum(v.split().count("σελα") for v in SKR.values()), "sbl": sum(v.split().count("σελα") for v in SKS.values())})

# skeleton behaviour (toolkit L240-243)
tests = {}
for c in range(0x2E00, 0x2E04):
    tests["sign U+%04X -> space" % c] = sk("αβ" + chr(c) + "γδ").split() == ["αβ", "γδ"]
tests["U+037E -> space"] = sk("αβ\u037eγδ").split() == ["αβ", "γδ"]
for c in (0x02BC, 0x2019, 0x1FBD, 0x1FBF, 0x0027):
    tests["elision U+%04X -> nothing" % c] = sk("δ" + chr(c) + "α") == "δα"
tests["NFD+drop marks"] = sk("ἔτη") == "ετη"
tests["casefold"] = sk("Ἡ") == "η"
tests["final sigma folded"] = sk("λόγος") == "λογοσ"
tests["other punct -> space"] = sk("α.β,γ·δ;ε—ζ").split() == ["α", "β", "γ", "δ", "ε", "ζ"]
rec("skeleton_tests", tests)

# ---------- WEB clean extract ----------
wl = WEBC.split("\n")
rec("web_clean.trailing_newline", wl[-1] == "")
wl = wl[:-1] if wl[-1] == "" else wl
cls = Counter()
cont = Counter()
other = []
ch = 0
cur = None
web_verses = []
para_start, mid, fn_verses = [], [], Counter()
prev_bare_para = False
empty_verse_lines = 0
for i, l in enumerate(wl):
    m = re.fullmatch(r"===== HEBREWS (\d+) =====", l)
    if m:
        cls["banner"] += 1
        ch = int(m.group(1))
        continue
    m = re.match(r"\[v\] (\d+)(.*)$", l)
    if m:
        cls["verse"] += 1
        cur = (ch, int(m.group(1)))
        web_verses.append(cur)
        if not m.group(2).strip():
            empty_verse_lines += 1
        if prev_bare_para:
            para_start.append(cur)
        prev_bare_para = False
        fn_verses[cur] += l.count("[fn]")
        continue
    if l == "\u00b6":
        cls["para_bare"] += 1
        prev_bare_para = True
        continue
    if l.startswith("\u00b6 "):
        cls["para_text"] += 1
        mid.append(cur)
        fn_verses[cur] += l.count("[fn]")
        continue
    m = re.match(r" \|(\w+)", l)
    if m:
        cls["cont"] += 1
        cont[m.group(1)] += 1
        if m.group(1) == "m" and l[len(m.group(0)):].strip():
            mid.append(cur)
        fn_verses[cur] += l.count("[fn]")
        continue
    if l == "":
        cls["blank"] += 1
        continue
    cls["other"] += 1
    other.append((i + 1, l[:40]))
rec("web_clean.lines", len(wl))
rec("web_clean.classes", dict(cls))
rec("web_clean.cont_markers", dict(cont))
rec("web_clean.classes_sum", sum(cls.values()))
rec("web_clean.other_lines", other[:5])
rec("web_clean.verses", len(web_verses))
rec("web_clean.verse_order_equals_rp", web_verses == BOOK)
rec("web_clean.empty_verse_lines", empty_verse_lines)
rec("web_clean.fn_total", WEBC.count("[fn]"))
rec("web_clean.fn_verses", sorted("%d:%d" % k for k, n in fn_verses.items() if n))
rec("web_clean.U+2019", WEBC.count("\u2019"))
rec("web_clean.U+2019_between_letters", len(re.findall(r"(?<=[A-Za-z])\u2019(?=[A-Za-z])", WEBC)))
rec("web_clean.U+0027", WEBC.count("'"))
rec("web_clean.para_start_verses_from_bare_para", len(para_start))
rec("web_clean.midverse_from_bytes", sorted("%d:%d" % k for k in mid))
rec("usfm.footnote_open_count", USFM.count("\\f "))

# ---------- JSON artifacts ----------
pm = jload("pmarks_Heb.json")
om = jload("web_greek_offset_map.json")
vi = jload("verse_inventory.json")
vc = jload("web_greek_verse_check.json")
sr = jload("heb_stage_report.json")
dev = jload("heb_device_inventory.json")
plan = jload("strategy_plan_Heb.json")


def kref(s):
    _, c, v = s.split(".")
    return (int(c), int(v))


rec("pm.rp_sbl_differences_len", len(pm["rp_sbl_differences"]))
rec("pm.rp_sbl_differences_equals_bytes", sorted(map(kref, pm["rp_sbl_differences"])) == diff)
rec("pm.sbl_variant_sites_len", len(pm["sbl_variant_sites"]))
rec("pm.sbl_variant_sites_equals_bytes", sorted(map(kref, pm["sbl_variant_sites"])) == sign_verses)
rec("pm.sbl_variant_sites_value_sum", sum(sum(v.values()) for v in pm["sbl_variant_sites"].values()))
rec("pm.rp_paragraph_starts_len", len(pm["rp_paragraph_starts"]))
rec("pm.rp_paragraph_midverse_len", len(pm["rp_paragraph_midverse"]))
rec("pm.rp_starts_equal_stage_report", sorted(pm["rp_paragraph_starts"]) == sorted(sr["rp"]["pilcrow_verses"]))
rec("pm.web_paragraph_starts_len", len(pm["web_paragraph_starts"]))
rec("pm.web_starts_equal_clean_bytes", sorted(map(kref, pm["web_paragraph_starts"])) == sorted(para_start))
rec("pm.web_paragraph_midverse", pm["web_paragraph_midverse"])
rec("pm.web_midverse_distinct", len(set(pm["web_paragraph_midverse"])))
rec("pm.rp_web_agree", len(set(pm["rp_paragraph_starts"]) & set(pm["web_paragraph_starts"])))
rec("pm.sbl_absent_len", len(pm["sbl_absent_verses"]))
rec("pm.web_empty_len", len(pm["web_empty_verse_markers"]))
rec("pm.web_footnote_verses_len", len(pm["web_footnote_verses"]))
rec("pm.web_footnote_marks_sum", sum(pm["web_footnote_verses"].values()))
rec("pm.web_footnotes_equal_clean_bytes", sorted(map(kref, pm["web_footnote_verses"])) == sorted(kref("Heb." + x.replace(":", ".")) for x in R["web_clean.fn_verses"]))
rec("pm.tally", pm["tally"])
rec("pm.numbering", pm["numbering"])
allkeys = []


def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items():
            allkeys.append(k)
            walk(v, p + "/" + k)
    elif isinstance(o, list):
        for x in o:
            walk(x, p)


walk(pm)
rec("pm.hebrew_device_keys", sorted({k for k in allkeys if re.search(r"samekh|setum|petuh|ketiv|kethiv|qere|paseq|punct|special|selah|(^|_)pe($|_)", k, re.I)}))
rec("om.flags", [om["identity_throughout"], om["ref_offset_zero_throughout"], len(om["zones"]), "obligation_on_consumers" in om])
rec("vc.lists", [len(vc["divergent_chapters"]), len(vc["verses_not_in_all_three"]), len(vc["crosswalk_flags"])])
rec("vc.per_chapter_all_equal", all(len(set(v.values())) == 1 for v in vc["per_chapter"].values()))
rec("vc.per_chapter_sample", vc["per_chapter"]["1"])
rec("vc.equals_inventory", all(set(vc["per_chapter"][c].values()) == {n} for c, n in vi["chapters"].items()))
rec("vi.total", vi["total_verses"])
rec("vi.sum", sum(vi["chapters"].values()))
rec("vi.numbering_face", vi["numbering_face"])
srt = sorted(vi["chapters"].items(), key=lambda x: -x[1])
rec("vi.longest_two_shortest", [srt[0], srt[1], srt[-1], srt[-2]])
rec("vi.equals_bytes", {nm: R[nm + ".per_chapter"] == {k: v for k, v in vi["chapters"].items()} for nm in ("rp", "sbl")})
rec("vi.web_bytes_equal", dict(Counter(str(c) for c, _ in web_verses)) == vi["chapters"])
rec("sr.web", {k: sr["web"][k] for k in ("chapters", "total_verses", "fn_sites")})
rec("sr.outputs_digests", {k: v["sha256"][:12] for k, v in sr["outputs"].items()})
rec("sr.web_usfm_member_sha", sr["sources"]["web_usfm"]["sha256"][:12])

# device inventory
fam = Counter(v["family"] for v in dev["formulae"].values())
rec("dev.formula_keys", len(dev["formulae"]))
rec("dev.families", len(fam))
rec("dev.family_counts", dict(sorted(fam.items())))
rec("dev.formula_keys_with_underscore", sum(1 for k in dev["formulae"] if "_" in k))
need = {"pattern", "count_rp", "count_sbl", "verses_rp", "verses_sbl", "witness_disagreements", "positions_rp", "positions_sbl", "quotes_rp", "quotes_sbl"}
rec("dev.entries_missing_fields", sum(1 for v in dev["formulae"].values() if not need <= set(v)))
rec("dev.position_census", dev["position_census"])
c = dev["citation_sweep_constants"]
pairs = [k for k in c if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS")]
rec("dev.csc_keys", len(c))
rec("dev.csc_pairs_sets", len(pairs))
rec("dev.csc_pairs_all_have_sbl_only", all(k[:-6] + "_SBL_ONLY_PAIRS" in c for k in pairs))
rec("dev.DEVICE_NO_ONSET", len(c["DEVICE_NO_ONSET"]))
rec("dev.claim_arm_candidates", len(c["claim_arm_candidates_measured_clean"]))
rec("dev.consumer_keys_absent_top", list(c["consumer_keys_absent_in_heb"].keys()))
rc = Counter()
for e in dev["reading_candidates"]:
    vals = [x for x in (e.values() if isinstance(e, dict) else []) if isinstance(x, str) and x in dev["reading_candidate_classes"]]
    rc[vals[0] if vals else "?"] += 1
rec("dev.reading_candidates", [len(dev["reading_candidates"]), dict(rc), dev["reading_candidate_classes"]])
rec("dev.self_assertions", [len(dev["self_assertions"]), sum(1 for a in dev["self_assertions"] if a.get("result") is True)])
rec("dev.produced_by", dev["produced_by"])
rec("dev.rom_key_crosswalk_len", len(dev["rom_key_crosswalk"]))
rec("dev.for_fable_end_review", len(dev["for_fable_end_review"]))
rec("dev.how_used_len", len(dev["how_these_are_used"]))
rec("dev.attribution_keys", list(dev["attribution"].keys()))
rec("dev.totals_sign_hits", dev["totals"]["sbl_hits_with_a_sign_inside_the_span"])
rec("dev.totals_allocation_seams", dev["totals"]["allocation_seams"])
rec("dev.totals_signs", [dev["totals"]["sbl_critical_signs"], dev["totals"]["sbl_sign_site_verses"], dev["totals"]["rp_sbl_differing_verses"]])
g3 = dev["gaps"]["G3"]
rec("dev.G3", [g3["seams_measured"], g3["classes"], sum(g3["classes"].values()), len(g3["per_seam"]), dict(Counter(g3["per_seam"].values()))])
rec("dev.G3_gains", {s["seam"]: s["lcs_gain_from_crossing"] for s in g3["allocation_seams"]})
rec("dev.G3_ties", [t["seam"] for t in g3["alignment_ties_not_counted"]])
rec("dev.G1_keys", list(dev["gaps"]["G1"]["measured"].keys()))


# ---------- seams re-derived by LCS on skeleton words ----------
def lcs(a, b):
    if not a or not b:
        return 0
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0]
        for j, y in enumerate(b):
            cur.append(prev[j] + 1 if x == y else max(prev[j + 1], cur[j]))
        prev = cur
    return prev[-1]


gains, ident, seam_n = {}, [], 0
for a, b in zip(BOOK, BOOK[1:]):
    seam_n += 1
    ra, rb, sa, sb = SKR[a].split(), SKR[b].split(), SKS[a].split(), SKS[b].split()
    g = lcs(ra + rb, sa + sb) - lcs(ra, sa) - lcs(rb, sb)
    name = "%d:%d|%d:%d" % (a + b)
    if g != 0:
        gains[name] = g
    if SKR[a] == SKS[a] and SKR[b] == SKS[b]:
        ident.append(name)
    if name == "7:21|7:22":
        rec("seam.7_21_gain", g)
rec("seam.count", seam_n)
rec("seam.nonzero_gains", gains)
rec("seam.identical_both_sides", len(ident))
rec("seam.identical_equals_inventory", sorted(ident) == sorted(k for k, v in g3["per_seam"].items() if v == "identical"))

# ---------- toolkit text: Greek runs, allocation quotes, strategy vs plan ----------
TK = tload(H + r"tools\TOOLKIT.md").split("\n")
GR = r"[\u0370-\u03FF\u1F00-\u1FFF]"
runs = []
for i, l in enumerate(TK, 1):
    for m in re.finditer(r"%s[\u0370-\u03FF\u1F00-\u1FFF\u2019\u02BC\u2E00-\u2E03 ,.;\u00b7]*" % GR.replace("[", "[\u2E00-\u2E03"), l):
        s = m.group(0).rstrip(" ,")
        if not re.search(GR, s):
            continue
        rv = ["%d:%d" % k for k in BOOK if s in rp[k]]
        sv = ["%d:%d" % k for k in BOOK if s in sbl[k]]
        skv = []
        if not rv and not sv:
            q = sk(s).strip()
            skv = ["%d:%d" % k for k in BOOK if q and (q in SKR[k] or q in SKS[k])]
        runs.append({"line": i, "run": s, "rp": rv[:6], "rp_n": len(rv), "sbl": sv[:6], "sbl_n": len(sv), "skeleton_only": skv[:6]})
rec("tk.greek_runs", runs)


def pos_ok(text, q, where):
    t = text.strip(" ,.;\u00b7")
    t2 = t.lstrip("".join(signs))
    return t.endswith(q) if where == "end" else (t.startswith(q) or t2.startswith(q))


bt = lambda n: re.findall(r"`([^`]+)`", TK[n - 1])
q38, q39, q40 = bt(38), bt(39), bt(40)
rec("seam.quotes", {
    "1:1 rp end": pos_ok(rp[(1, 1)], q38[0], "end"), "1:2 sbl start": pos_ok(sbl[(1, 2)], q38[1], "start"),
    "words": [len(q38[0].split()), len(q38[1].split())],
    "3:9 rp end": pos_ok(rp[(3, 9)], q39[0], "end"), "3:10 sbl start": pos_ok(sbl[(3, 10)], q39[1], "start"),
    "rp τεσσαρακοντα verse": [k for k in ((3, 9), (3, 10)) if q39[2] in SKR[k].split()],
    "sbl τεσσερακοντα verse": [k for k in ((3, 9), (3, 10)) if q39[3] in SKS[k].split()],
    "12:23 rp start": pos_ok(rp[(12, 23)], q40[0], "start"), "12:22 sbl end": pos_ok(sbl[(12, 22)], q40[1], "end"),
    "3:10 rp start": rp[(3, 10)][:25], "3:9 sbl end": sbl[(3, 9)][-30:],
})

# difference / sign-site lists stated in the strategy scrutiny lines
idx = {k: i for i, k in enumerate(BOOK)}


def rng(a, b):
    pa, pb = tuple(map(int, a.split(":"))), tuple(map(int, b.split(":")))
    return BOOK[idx[pa]: idx[pb] + 1]


dset, sset = set(diff), set(sign_verses)
lists = []
for i, l in enumerate(TK, 1):
    for m in re.finditer(r"In (\d+:\d+)-(\d+:\d+) the difference verses are ([\d: ]+?) and the sign-site verses ([\d: ]+?) \(EXTRACTED", l):
        span = rng(m.group(1), m.group(2))
        md_ = ["%d:%d" % k for k in span if k in dset]
        ms_ = ["%d:%d" % k for k in span if k in sset]
        lists.append({"line": i, "span": m.group(1) + "-" + m.group(2), "diff_ok": md_ == m.group(3).split(),
                      "sign_ok": ms_ == m.group(4).split(), "diff_measured": md_, "sign_measured": ms_})
rec("tk.extracted_lists", lists)
rps = set(pm["rp_paragraph_starts"])
rec("tk.rp_pilcrow_claims", {r: ("Heb." + r.replace(":", ".")) in rps for r in ("5:11", "9:11", "9:23", "11:13", "13:20", "13:24", "13:25")})


# MEASURED stems in the strategy section (skeleton substring, RP and SBLGNT)
def stem_in(stem, a, b):
    return {"rp": ["%d:%d" % k for k in rng(a, b) if stem in SKR[k]], "sbl": ["%d:%d" % k for k in rng(a, b) if stem in SKS[k]]}


def ngr(ws, n):
    return {tuple(ws[i:i + n]) for i in range(len(ws) - n + 1)}


stems = {
    "διαθηκ 9:15-9:18": stem_in("διαθηκ", "9:15", "9:18"),
    "απαξ 9:26-10:2": stem_in("απαξ", "9:26", "10:2"),
    "καθαρ 9:21-9:24": stem_in("καθαρ", "9:21", "9:24"),
    "καταπαυ 3:17-4:3": stem_in("καταπαυ", "3:17", "4:3"),
    "εισελθ 3:17-4:3": stem_in("εισελθ", "3:17", "4:3"),
    "μαρτυρ 11:1-12:2": stem_in("μαρτυρ", "11:1", "12:2"),
    "τελει 11:39-12:2": stem_in("τελει", "11:39", "12:2"),
    "αγων 12:1-12:5": stem_in("αγων", "12:1", "12:5"),
    "εκλυ 12:1-12:5": stem_in("εκλυ", "12:1", "12:5"),
    "αρχιερε 3:1|4:14": [("αρχιερε" in SKR[(3, 1)]), ("αρχιερε" in SKR[(4, 14)])],
    "ομολογ 3:1|4:14": [("ομολογ" in SKR[(3, 1)]), ("ομολογ" in SKR[(4, 14)])],
    "μελχισεδεκ 7:1|7:10": [("μελχισεδεκ" in SKR[(7, 1)]), ("μελχισεδεκ" in SKR[(7, 10)])],
    "πιστ 10:39|11:1": [("πιστ" in SKR[(10, 39)]), ("πιστ" in SKR[(11, 1)])],
    "επαγγελ 6:12|6:13": [("επαγγελ" in SKR[(6, 12)]), ("επαγγελ" in SKR[(6, 13)])],
    "μαρτυρηθ 11:2|11:39": [("μαρτυρηθ" in SKR[(11, 2)]), ("μαρτυρηθ" in SKR[(11, 39)])],
    "pistei verse-initial RP 11:1-11:40": ["%d:%d" % k for k in rng("11:1", "11:40") if SKR[k].split()[:1] == ["πιστει"]],
    "shared 3-grams RP 5:10/6:20": [" ".join(g) for g in ngr(SKR[(5, 10)].split(), 3) & ngr(SKR[(6, 20)].split(), 3)],
    "shared 4-grams RP 8:8-12/10:16-17": len(ngr(" ".join(SKR[k] for k in rng("8:8", "8:12")).split(), 4)
                                            & ngr(" ".join(SKR[k] for k in rng("10:16", "10:17")).split(), 4)),
}
rec("tk.stems", stems)

# strategy section vs plan
vcount = lambda s, e: len(rng(s, e))
prow = {}
for i in range(124, 148):
    m = re.match(r"\| (P\d\d) \| (\S+)-(\S+) \| (\d+) \| (.*) \|$", TK[i - 1])
    if m:
        prow[m.group(1)] = (m.group(2), m.group(3), int(m.group(4)), m.group(5))
pp = {p["id"]: (p["start"], p["end"], p["verses"], p["title"]) for p in plan["parents"]}
rec("strat.parents", [len(prow), len(pp), prow == pp, [k for k in pp if prow.get(k) != pp[k]]])
rec("strat.parent_verses_recount", [k for k, v in pp.items() if vcount(v[0], v[1]) != v[2]])
seq = [(pp[k][0], pp[k][1]) for k in sorted(pp)]
tile = [idx[tuple(map(int, seq[0][0].split(":")))] == 0] + [idx[tuple(map(int, seq[j + 1][0].split(":")))] == idx[tuple(map(int, seq[j][1].split(":")))] + 1 for j in range(len(seq) - 1)] + [idx[tuple(map(int, seq[-1][1].split(":")))] == 302]
rec("strat.parents_tile", [all(tile), sum(v[2] for v in pp.values())])
wrow = {}
for i in range(149, 160):
    m = re.match(r"\| (W\d) \| (\S+)-(\S+) \| (\d+) \| ([^|]*) \| ([^|]*) \|$", TK[i - 1])
    if m:
        wrow[m.group(1)] = (m.group(2), m.group(3), int(m.group(4)), m.group(5).split(", "), [x for x in m.group(6).strip().split(", ") if x])
pw = {p["id"]: (p["start"], p["end"], p["verses"], p["parents"], p["internal_parent_seams"]) for p in plan["parts"]}
rec("strat.parts", [len(wrow), len(pw), wrow == pw, [k for k in pw if wrow.get(k) != pw[k]]])
rec("strat.part_verses_recount", [k for k, v in pw.items() if vcount(v[0], v[1]) != v[2]], )
rec("strat.parts_sum", sum(v[2] for v in pw.values()))
bad_members = []
for k, v in pw.items():
    ps, pe = pp[v[3][0]][0], pp[v[3][-1]][1]
    seams = ["%s/%s" % (pp[a][1], pp[b][0]) for a, b in zip(v[3], v[3][1:])]
    if (ps, pe) != (v[0], v[1]) or seams != v[4]:
        bad_members.append(k)
rec("strat.part_membership_bad", bad_members)
st = ["- **%s** (%s). %s" % (s["target"], s["section"], s["disposition"]) for s in plan["scrutiny_targets"]]
rec("strat.scrutiny_lines_equal_plan", [TK[160 + j] == st[j] for j in range(len(st))])
sd = ["- **%s** (%s). %s" % (s["seam"], s["section"], s["disposition"]) for s in plan["seam_dispositions"]]
rec("strat.seam_lines_equal_plan", [TK[170 + j] == sd[j] for j in range(len(sd))])
cal = "**Calendar mentions** (`cal_no_onset`): %s Verses: %s." % (plan["cal_no_onset"]["rule"], ", ".join(plan["cal_no_onset"]["verses_web"]))
rec("strat.cal_equal_plan", TK[174] == cal)
rec("strat.cal_verses_n", len(plan["cal_no_onset"]["verses_web"]))
rec("strat.lens", [plan["lens"]["count"], plan["lens"]["reason"] in TK[176], list(plan["lens"].keys())])
rec("strat.counts", [len(plan["device_review_items"]), len(plan["seam_dispositions"]), len(plan["for_fable_end_review"]), len(plan["scrutiny_targets"])])
MD = tload(H + "book_strategy_Heb.md")
rec("strat.md_parent_spans_found", sum(1 for k, v in pp.items() if k in MD and ("%s-%s" % (v[0], v[1]) in MD or "%s\u2013%s" % (v[0], v[1]) in MD)))
rec("strat.md_part_spans_found", sum(1 for k, v in pw.items() if k in MD and ("%s-%s" % (v[0], v[1]) in MD or "%s\u2013%s" % (v[0], v[1]) in MD)))
rec("strat.md_hardness_refs", {r: r in MD for r in ("10:5", "1:6", "2:7", "3:7-11")})
rec("strat.md_seven_introductions", ["seven introductions" in MD, "verbless" in MD])
rec("tk.how_used_verbatim", [TK[104 + j] == "- " + dev["how_these_are_used"][j] for j in range(12)])

with open(os.path.join(HERE, "k1_measure.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(R, f, ensure_ascii=False, indent=1, default=str)
print("keys:", len(R))
