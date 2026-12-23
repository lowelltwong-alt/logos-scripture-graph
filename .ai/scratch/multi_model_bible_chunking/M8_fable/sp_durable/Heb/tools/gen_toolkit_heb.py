#!/usr/bin/env python3
"""Generate Heb/tools/TOOLKIT.md from the Hebrews Phase 0 artifacts (ported from Rom/tools/gen_toolkit_rom.py by
lane T4, heb_p0_toolkit_t4_a1#e1, claude-opus-5-5, grader_fallback (OW-25)).

Every figure in the sections "Book facts" through "Data files" is computed here from the bytes or the JSON artifacts;
none is typed. Every absence claimed in the fabrication list is asserted here against the bytes before the file is
written. The tool facts that can be read from the tools' own code (the suite's member list, ngram7's structural-key
count, citation_sweep's claim families and cross-tradition list, the E-65 floor's source lists, the write sites that
carry no newline argument) are read from that code, not typed. Code points that matter are written as escapes.

Changed from Romans: Hebrews numbering is identity (no zone, no SBLGNT-absent verse, no empty WEB marker, no doxology
displacement), so the Romans zone, doxology and empty-marker facts are replaced by the facts they stood for: identity,
the refusal of the first number past the book (13:26 and 14:1 are formatted from verse_inventory.json), and the three
allocation seams, which this file re-derives from the bytes (LCS of the RP and SBLGNT skeleton words of two adjacent
verses taken together, less the sum over each verse alone) and checks word for word against the device inventory.

BK, the book directory, is the constant below, derived from this file's own location (this file lives in <BK>/tools),
so the orchestrator runs it unchanged in SP/Heb/tools to install. It reads only the files named below, by exact path,
and writes only its one argument. Usage: PYTHONUTF8=1 python -B gen_toolkit_heb.py OUT.md   (OUT must not exist;
create-only, LF only). It prints one JSON object: the path written, its size, and the computed facts with sources.
"""
import ast
import json
import re
import sys
import unicodedata as ud
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

BK = Path(__file__).resolve().parent.parent          # SP/Heb when installed; the mirror's Heb when staged
TOOLS = BK / "tools"
SIGNS = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
BRACKETS = "\u27e6\u27e7"
Q037E, QMARK, PILCROW, RSQ, MODAPOS = "\u037e", "\u003b", "\u00b6", "\u2019", "\u02bc"
FACTS = {}


def fact(name, value, source):
    FACTS[name] = {"value": value, "source": source}
    return value


def j(n):
    return json.loads((BK / n).read_text(encoding="utf-8"))


def rows(n):
    raw = (BK / n).read_bytes()
    assert b"\r" not in raw, n
    out = {}
    for line in raw.decode("utf-8").split("\n"):
        if line:
            k, t = line.split("\t", 1)
            out[k] = t
    return out


def cv(r):
    _, c, v = r.split(".")
    return "%s:%s" % (c, v)


def key(r):
    return tuple(map(int, r.split(".")[1:]))


def src(name):
    return (TOOLS / name).read_text(encoding="utf-8")


def hebrew(s):
    return sum(1 for c in s if 0x0590 <= ord(c) <= 0x05FF or 0xFB1D <= ord(c) <= 0xFB4F)


def lcs(a, b):
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0]
        for i, y in enumerate(b):
            cur.append(prev[i] + 1 if x == y else max(prev[i + 1], cur[i]))
        prev = cur
    return prev[-1]


inv, vc, om, pm = j("verse_inventory.json"), j("web_greek_verse_check.json"), j("web_greek_offset_map.json"), \
    j("pmarks_Heb.json")
dev, st, plan = j("heb_device_inventory.json"), j("heb_stage_report.json"), j("strategy_plan_Heb.json")
rp, sbl = rows("Heb_rp.txt"), rows("Heb_sbl.txt")
wraw = (BK / "Heb_web_clean.txt").read_bytes()
assert b"\r" not in wraw
web = wraw.decode("utf-8").split("\n")
web = web[:-1] if web and web[-1] == "" else web
wtext = "\n".join(web)

# ---- numbering: identity, asserted on every artifact that records it ----------------------------------------------
chap = {int(c): n for c, n in inv["chapters"].items()}
nv, nch = inv["total_verses"], len(chap)
assert inv["numbering_face"] == "WEB" and dev["numbering_face"] == "WEB" and plan["face"] == "WEB"
assert sum(chap.values()) == nv and sorted(chap) == list(range(1, nch + 1))
assert om["identity_throughout"] is True and om["ref_offset_zero_throughout"] is True and om["zones"] == []
assert dev["numbering"]["identity_throughout"] is True and dev["numbering"]["ref_offset_zero_throughout"] is True
assert dev["numbering"]["zones"] == [] and st["numbering"]["identity_throughout"] is True
assert pm["sbl_absent_verses"] == [] and pm["web_empty_verse_markers"] == []
assert vc["divergent_chapters"] == [] and vc["verses_not_in_all_three"] == [] and vc["crosswalk_flags"] == []
assert st["numbering"]["divergent_chapters"] == [] and st["numbering"]["verses_not_in_all_three"] == []
assert st["numbering"]["crosswalk_flags"] == []
assert [key(r) for r in rp] == [(c, v) for c in sorted(chap) for v in range(1, chap[c] + 1)]
assert list(sbl) == list(rp) and len(rp) == nv
assert len(vc["per_chapter"]) == nch and om["per_chapter"] == vc["per_chapter"]
assert all(p["web"] == p["rp"] == p["sbl"] == chap[int(c)] for c, p in vc["per_chapter"].items())
assert dev["totals"]["verses"] == {"rp": nv, "sbl": nv, "web": nv} and dev["totals"]["chapters"] == nch
assert {int(c): n for c, n in dev["totals"]["verses_per_chapter"].items()} == chap
assert st["web"]["total_verses"] == st["rp"]["total_verses"] == st["sbl"]["total_verses"] == nv
ranked = sorted(chap.items(), key=lambda kv: (-kv[1], kv[0]))
longest, second = ranked[0], [c for c, n in ranked if n == ranked[1][1]]
lo = min(chap.values())
shortest = [c for c, n in chap.items() if n == lo]
PAST = "%d:%d" % (nch, chap[nch] + 1)                 # the first number past the book's last verse
NEXTCH = nch + 1
NEXT = "%d:1" % NEXTCH

_s = spec_from_file_location("heb_lib", TOOLS / "heb_lib.py")
hl = module_from_spec(_s)
_s.loader.exec_module(hl)
assert hl.SBL_ABSENT == frozenset() and hl.WEB_EMPTY == frozenset() and tuple(hl.SPACES) == ("web", "rp", "sbl")
assert all(hl.web_to_greek(*key(r)) == key(r) and hl.greek_to_web(*key(r)) == key(r) and hl.sbl_prints(*key(r))
           for r in rp)
assert hl.web_to_greek(nch, chap[nch] + 1) is None and hl.web_to_greek(NEXTCH, 1) is None
assert not hl.sbl_prints(nch, chap[nch] + 1) and not hl.sbl_prints(NEXTCH, 1)

# ---- witnesses -----------------------------------------------------------------------------------------------------
rp_tok = sum(len(t.split()) for t in rp.values())
sbl_tok = sum(len(t.split()) for t in sbl.values())
diff = sorted((k for k in sbl if hl.skeleton(rp[k]) != hl.skeleton(sbl[k])), key=key)
assert diff == sorted(pm["rp_sbl_differences"], key=key) and len(diff) == dev["totals"]["rp_sbl_differing_verses"]
sign_v = {k for k, v in sbl.items() if set(SIGNS) & set(v)}
sign_chars = Counter(c for v in sbl.values() for c in v if c in SIGNS)
nsigns = sum(sign_chars.values())
assert {"U+%04X" % ord(c): n for c, n in sign_chars.items()} == dev["totals"]["sbl_critical_signs"]
assert len(sign_v) == dev["totals"]["sbl_sign_site_verses"] == st["sbl"]["apparatus_sigla_MEASURED"]["verses_carrying_any"]
assert set(pm["sbl_variant_sites"]) == sign_v
in_span = dev["totals"]["sbl_hits_with_a_sign_inside_the_span"]
assert isinstance(in_span, int)
q037e = sum(v.count(Q037E) for v in list(rp.values()) + list(sbl.values()))
assert q037e == 0                                     # neither Greek witness carries U+037E (both are NFC)
qm = {w: (sum(v.count(QMARK) for v in d.values()), sum(1 for v in d.values() if QMARK in v))
      for w, d in (("rp", rp), ("sbl", sbl))}
el = {"rp": (sum(v.count(RSQ) for v in rp.values()), sum(1 for v in rp.values() if RSQ in v)),
      "sbl": (sum(v.count(MODAPOS) for v in sbl.values()), sum(1 for v in sbl.values() if MODAPOS in v))}
assert sum(v.count(MODAPOS) for v in rp.values()) == 0 and sum(v.count(RSQ) for v in sbl.values()) == 0
assert el["rp"][0] > 0 and el["sbl"][0] > 0
assert all(ud.normalize("NFC", v) == v for v in list(rp.values()) + list(sbl.values()))
nbrk = sum(s.count(c) for s in (wtext, *rp.values(), *sbl.values()) for c in BRACKETS)
assert nbrk == 0                                      # no Hebrews witness carries a double bracket
# absences (fabrication list)
nheb = sum(hebrew(s) for s in (wtext, *rp.values(), *sbl.values()))
assert nheb == 0
assert not re.search("selah", wtext, re.I)
assert not any("\u03c3\u03b5\u03bb\u03b1" in v.lower() for v in list(rp.values()) + list(sbl.values()))
assert not any(c in SIGNS or c in BRACKETS or c in Q037E + PILCROW for v in rp.values() for c in v)
assert not any(k in pm for k in ("pe_samekh", "ketiv_qere", "paseq", "puncta", "special_letters", "selah"))
assert not any(k in pm for k in ("rp_pa_alternate_verses", "rp_pa_alternate_note", "doxology_note"))
assert set(st["rp"]["pilcrow_verses"]) == set(pm["rp_paragraph_starts"]) | set(pm["rp_paragraph_midverse"])
assert st["web"]["empty_verse_markers"] == []
# greek_lib's skeleton, tested here so the encoding note below stays true of it
S = hl.skeleton
assert all(S("\u1f10\u03c0" + e) == "\u03b5\u03c0" for e in "\u02bc\u2019\u1fbd\u1fbf'")   # elision: deleted, not a space
assert S("\u03b1\u2e00\u03b2").split() == S("\u03b1\u037e\u03b2").split() == ["\u03b1", "\u03b2"]
assert S("\u0391\u03a3") == "\u03b1\u03c3" and S("\u03c2") == "\u03c3" and S("\u03ac") == "\u03b1"

t = pm["tally"]
for k_, lst in (("rp_paragraph_starts", "rp_paragraph_starts"), ("rp_paragraph_midverse", "rp_paragraph_midverse"),
                ("web_paragraph_starts", "web_paragraph_starts"), ("web_paragraph_midverse", "web_paragraph_midverse"),
                ("sbl_variant_site_verses", "sbl_variant_sites"), ("rp_sbl_difference_verses", "rp_sbl_differences"),
                ("web_footnote_verses", "web_footnote_verses"), ("sbl_absent_verses", "sbl_absent_verses"),
                ("web_empty_verse_markers", "web_empty_verse_markers")):
    assert t[k_] == len(pm[lst]), k_
agree = len(set(pm["rp_paragraph_starts"]) & set(pm["web_paragraph_starts"]))
assert agree == t["rp_and_web_agree_on_start"]
fn = sum(line.count("[fn]") for line in web)
assert fn == sum(pm["web_footnote_verses"].values()) == st["web"]["fn_sites"]
web_mid_distinct = len(set(pm["web_paragraph_midverse"]))
rp_mid = sorted(pm["rp_paragraph_midverse"], key=key)

# WEB line classes
cls = Counter()
cont = Counter()
web_keys = []
ch = 0
for line in web:
    m = re.match(r"===== HEBREWS (\d+) =====$", line)
    if m:
        cls["banner"] += 1
        ch = int(m.group(1))
    elif line.startswith("[v] "):
        cls["verse"] += 1
        assert not re.match(r"\[v\] \d+ \[fn\]$", line), line       # no empty, footnote-only marker in Hebrews
        web_keys.append("Heb.%d.%s" % (ch, line.split()[1]))
    elif line == PILCROW:
        cls["pil_bare"] += 1
    elif line.startswith(PILCROW):
        cls["pil_text"] += 1
    elif line == "":
        cls["blank"] += 1
    elif line.startswith(" |"):
        cont[line[2:].split(" ", 1)[0]] += 1
    else:
        raise SystemExit("unclassified WEB line: %r" % line[:40])
assert sum(cls.values()) + sum(cont.values()) == len(web) and cls["banner"] == nch
assert web_keys == list(rp) and cls["verse"] == nv
lc = dev["web_format"]["line_counts"]
assert lc == dict({"continuation_|" + k: n for k, n in cont.items()}, **{
    "continuation_" + PILCROW: cls["pil_text"], "bare_pilcrow_lines": cls["pil_bare"], "verse_lines": cls["verse"]})
assert sorted(dev["web_format"]["midverse_lines"], key=key) == sorted(pm["web_paragraph_midverse"], key=key)
apos = wtext.count(RSQ)
apos_letter = sum(1 for i, ch in enumerate(wtext) if ch == RSQ and i and wtext[i - 1].isalpha())  # K1-D3
apos_other = [i for i, ch in enumerate(wtext) if ch == RSQ and not (i and wtext[i - 1].isalpha())]
lsq = wtext.count("\u2018")
assert all(i and not wtext[i - 1].isspace() and not wtext[i - 1].isalnum() for i in apos_other)
assert len(apos_other) == lsq, (len(apos_other), lsq)  # each closes a quotation one U+2018 opened
assert apos > 0 and wtext.count("'") == 0

# ---- allocation seams: re-derived from the bytes, checked against the inventory word for word ---------------------
sk = {w: {k: hl.skeleton(x).split() for k, x in d.items()} for w, d in (("rp", rp), ("sbl", sbl))}
keys_ = list(rp)
gains, ident = {}, 0
for a, b in zip(keys_, keys_[1:]):
    g = lcs(sk["rp"][a] + sk["rp"][b], sk["sbl"][a] + sk["sbl"][b]) - lcs(sk["rp"][a], sk["sbl"][a]) \
        - lcs(sk["rp"][b], sk["sbl"][b])
    if g:
        gains["%s|%s" % (cv(a), cv(b))] = g
    if sk["rp"][a] == sk["sbl"][a] and sk["rp"][b] == sk["sbl"][b]:
        ident += 1
G3 = dev["gaps"]["G3"]
seams = dev["totals"]["allocation_seams"]
assert seams == [s["seam"] for s in G3["allocation_seams"]] == list(gains)
assert {s["seam"]: s["lcs_gain_from_crossing"] for s in G3["allocation_seams"]} == gains
assert G3["seams_measured"] == nv - 1 == sum(G3["classes"].values())
assert G3["classes"]["allocation_differs"] == len(seams) and G3["classes"]["identical"] == ident
ties = [x["seam"] for x in G3["alignment_ties_not_counted"]]
assert all(x not in gains for x in ties)
assert [s["seam"] for s in plan["seam_dispositions"]] == seams
POS = {"rp_left_sbl_right": ("end", "start"), "rp_right_sbl_left": ("start", "end")}
seam_lines = []
cross = {}  # K1-D1/D2: words that cross each seam, spelling variants included
EDGE_PUNCT = ".,;:\u00b7\u0387\u037e"


def _edge_run(text, n, at_end):
    # the n words at one edge of a verse, sliced from its bytes, edge punctuation dropped (K1-D1)
    tok = text.split()
    return " ".join(tok[-n:] if at_end else tok[:n]).strip(EDGE_PUNCT)


for s in G3["allocation_seams"]:
    a, b = "Heb.%s.%s" % tuple(s["left"].split(".")[1:]), "Heb.%s.%s" % tuple(s["right"].split(".")[1:])
    wd = {x["direction"]: x for x in s.get("moved_with_a_wording_difference", [])}
    parts_ = []
    for m in s["moved"]:
        d = m["direction"]
        words = m["words"].split()
        assert m["count"] == len(words) and m["contiguous"] is True
        rv, sv = (a, b) if d == "rp_left_sbl_right" else (b, a)
        assert m["rp_verse"] == rv and m["sbl_verse"] == sv
        assert m["rp_text"] in rp[rv] and m["sbl_text"] in sbl[sv]
        assert hl.skeleton(m["rp_text"]).split() == words == hl.skeleton(m["sbl_text"]).split()
        w_rp = (wd[d]["rp_words"].split() if d in wd else []) + words
        w_sb = (wd[d]["sbl_words"].split() if d in wd else []) + words
        if d == "rp_left_sbl_right":
            assert sk["rp"][rv][-len(w_rp):] == w_rp and sk["sbl"][sv][:len(w_sb)] == w_sb
        else:
            assert sk["rp"][rv][:len(w_rp)] == w_rp and sk["sbl"][sv][-len(w_sb):] == w_sb
        pr, ps = POS[d]
        if d in wd:  # K1-D1: the differently spelled words cross too; the whole run is sliced from the bytes
            n = len(w_rp)
            assert n == len(w_sb)
            run_rp, run_sb = _edge_run(rp[rv], n, pr == "end"), _edge_run(sbl[sv], n, ps == "end")
            assert hl.skeleton(run_rp).split() == w_rp and hl.skeleton(run_sb).split() == w_sb, (run_rp, run_sb)
            nv_ = len(wd[d]["rp_words"].split())
            txt = ("%d words cross: RP %s %s with `%s` and SBLGNT %s %s with `%s`. The LCS gain counts only `%s`,"
                   " because the witnesses spell %s differently (skeleton): RP `%s`, SBLGNT `%s`" % (
                       n, "ends" if pr == "end" else "opens", cv(rv), run_rp, "opens" if ps == "start" else "ends",
                       cv(sv), run_sb, m["rp_text"], "a word" if nv_ == 1 else "%d words" % nv_,
                       wd[d]["rp_words"], wd[d]["sbl_words"]))
        else:
            txt = ("%d word%s RP puts at the %s of %s and SBLGNT at the %s of %s: RP `%s`, SBLGNT `%s`" % (
                m["count"], "" if m["count"] == 1 else "s", pr, cv(rv), ps, cv(sv), m["rp_text"], m["sbl_text"]))
        cross[s["seam"]] = cross.get(s["seam"], 0) + len(w_rp)
        parts_.append(txt)
    seam_lines.append("- **%s** (LCS gain %d). %s." % (s["seam"], gains[s["seam"]], "; ".join(parts_)))

# ---- device spine --------------------------------------------------------------------------------------------------
fam = Counter(f["family"] for f in dev["formulae"].values())
pc = dev["position_census"]
csc = dev["citation_sweep_constants"]
how = dev["how_these_are_used"]
assert not any(h.startswith("RULE:") for h in how)
nhyp = sum(1 for h in how if h.lower().startswith("hypothesis"))
sa = dev["self_assertions"]
assert all(x.get("result") is True for x in sa)
pb = dev["produced_by"]
nkey_us = sum(1 for k in dev["formulae"] if "_" in k)
pair_fams = sorted(k[:-len("_PAIRS")] for k in csc if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS"))
assert all(f + "_SBL_ONLY_PAIRS" in csc for f in pair_fams)
assert csc["DEVICE_NO_ONSET"] == []
rcc = dev["reading_candidate_classes"]
assert sum(rcc.values()) == len(dev["reading_candidates"])
assert Counter(x["class"] for x in dev["reading_candidates"]) == Counter(rcc)
absent_keys = csc["consumer_keys_absent_in_heb"]
absent_pred = [k for k in absent_keys if k != "note"]  # K1-D4: the list carries a note beside the keys
assert "rom_key_crosswalk" in dev and "john_key_crosswalk" not in dev

# ---- tool facts read from the tools' own code ----------------------------------------------------------------------
def _suite_members():
    tree = ast.parse(src("run_validator_suite.py"))
    for n in ast.walk(tree):
        if isinstance(n, ast.Assign) and any(getattr(x, "id", None) == "report" for x in n.targets) \
                and isinstance(n.value, ast.Dict):
            return [k.value for k in n.value.keys if k.value != "rows_file"]
    raise SystemExit("suite member dict not found")


members = _suite_members()
suite_src = src("run_validator_suite.py")
HARD_TERMS = ('report["citation_sweep"].get("status") == "RED"', 'report["ngram7"].get("status") == "RED"',
              'report["cap_sweep"].get("status") == "RED"', 'report["cap_sweep"].get("status") == "ERROR"',
              'report["role_tokens"].get("status") in ("FLAGS", "ERROR")',
              'report["placeholders"].get("status") == "RED"', 'or bool(dead))',
              'or bool(norm.get("fixed", 0))', 'or bool(norm.get("defect_count", 0))',
              'or bool(report["citation_sweep"].get("nfd_degraded_count", 0)))')
assert all(h in suite_src for h in HARD_TERMS)
assert '.with_suffix(Path(rows).suffix + ".validator_report.json")' in suite_src
assert 'encoding="utf-8", newline="\\n")   # Heb T3: LF on every platform (E-73)' in suite_src
assert "language_zones" not in members and "language_zones        OUT OF SCOPE" in suite_src
FLAG_MEMBERS = ("web_quotes", "mark_symmetry", "universals", "register")  # K2-H1: refs_mirror counts no flag
assert re.search(r'for k in \("web_quotes", "refs_mirror", "mark_symmetry",\s+"universals", "register"\)\)', suite_src)


def _ngram_struct_keys():
    tree = ast.parse(src("ngram7.py"))
    fn_ = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "prose")
    for n in ast.walk(fn_):
        if isinstance(n, ast.Compare) and isinstance(n.ops[0], ast.NotIn) and isinstance(n.comparators[0], ast.Tuple):
            return [e.value for e in n.comparators[0].elts]
    raise SystemExit("ngram7 prose() exclusion tuple not found")


struct_keys = _ngram_struct_keys()
ng_src = src("ngram7.py")
ng_gate = int(re.search(r"^GATE = (\d+)$", ng_src, re.M).group(1))
assert re.search(r"^TOP_LEVEL_KEYS = \(\)", ng_src, re.M)
# Heb orchestrator amendment (2026-12-09, after lane T4 landed): Romans' V1 attribution-line masking was re-adapted
# into ngram7.py after T4's run; the row states it only when ngram7's own code carries it (AST, never assumed).
ng_attr = any(isinstance(n, ast.FunctionDef) and n.name == "attribution_lines" for n in ast.parse(ng_src).body)
ng7_test = src("_test_ngram7_mask.py") if ng_attr else ""
assert not ng_attr or ('TOOLS / "ngram7.py.pre_' in ng7_test
                       and 'SP / "Heb" / "heb_device_inventory.json"' in ng7_test and "UNAVAILABLE" in ng7_test)


def _assign(name, var):
    tree = ast.parse(src(name))
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(x, "id", None) == var for x in a.targets):
            return a.value
    raise SystemExit("%s.%s not found" % (name, var))


cs_src = src("citation_sweep.py")
claim_fams = [ast.literal_eval(k) for k in _assign("citation_sweep.py", "DEVICE_CLAIM_RX").keys]
clean = csc["claim_arm_candidates_measured_clean"]
unarmed = sorted(set(clean) - set(claim_fams))
assert set(claim_fams) <= set(clean) and all(f in pair_fams for f in claim_fams)
assert unarmed and all("%s is left unarmed" % u in cs_src for u in unarmed)     # each with its reason in the code
REMOVED = "(ME_GENOITO, APOSTROPHE, OU_MONON_DE, PRESCRIPT, COMMENDATION) are removed"
assert REMOVED in cs_src
assert "sys.path.insert(0, str(Path(__file__).resolve().parent))" in cs_src
assert 'for s in _INV["totals"]["allocation_seams"])' in cs_src and "SEAM_NEIGHBOUR" in cs_src
assert 'else SP / "freeze" / "frozen_rows_final.jsonl"' in cs_src and "THE TIER RULE: byte is" in cs_src
assert ("a ref to %s is out of range on every face, a ref to chapter %d is a chapter out of range" % (PAST, NEXTCH)
        in cs_src.replace("\n", " "))
assert "ZONE_PAIRS = frozenset(SBL_ABSENT) | frozenset(WEB_EMPTY)" in cs_src
_cx = _assign("citation_sweep.py", "CROSS")
assert isinstance(_cx, ast.Call) and isinstance(_cx.args[0], ast.Constant) and ast.unparse(_cx.args[1]) == "re.I"
CROSS = re.compile(_cx.args[0].value, re.I)
papyri = re.search(r"\\bP\(\?:([\d|]+)\)", _cx.args[0].value).group(1).split("|")
ga = re.search(r"\]\)0\(\?:([\d|]+)\)", _cx.args[0].value).group(1).split("|")
for s_ in ("P46", "P13", "\U0001d513 46", "papyrus", "Sinaiticus", "\u2135", "\u05d0", "0243", "f13", "Vulgate",
           "Marcion", "Origen", "Rufinus", "NA28", "Westcott", "Textus Receptus", "Septuagint", "LXX", "Swete",
           "Masoretic", "MT", "BHS", "WLC", "Hebrew Bible", "Targum", "Qumran"):
    assert CROSS.search(s_), s_
for s_ in ("Heb.1.1", "Hebrews", "Hebrew", "RP", "SBLGNT", "1739", "B", "Chrysostom", "web:Heb.13.25"):
    assert not CROSS.search(s_), s_
norm_src = src("normalize_greek_in_json.py")
assert 'WITNESSES = ("Heb_rp.txt", "Heb_sbl.txt", "Heb_web_clean.txt")' in norm_src
assert "refused before anything is read" in norm_src and '"refused": refused' in norm_src
assert 'newline="\\n")   # K2-D5: LF on every platform (E-73)' in norm_src
cm_src = src("check_marks.py")
assert '"status": "GREEN" if not flags else "FLAGS"' in cm_src and '"status": "RED"' not in cm_src
assert "(%s, %s)" % (PAST, NEXT) in cm_src and "--marks3d-selftest" in cm_src
assert "test all %d verses on each face, %s and %s" % (nv, PAST, NEXT) in cm_src
rt_src = src("check_role_tokens.py")
assert 'raise SystemExit("REFUSED: zero refs entries read (E-36)")' in rt_src and '"role_tokens_phase.json"' in rt_src
bvs_src = src("check_brief_vs_suite.py")
assert 'REPORT = Path(__file__).resolve().parent / "brief_vs_suite.v1.json"' in bvs_src
assert 'own = EZ.resolve() in BRIEF.resolve().parents' in bvs_src and '(EZ / "AUTHOR_WAVE_BRIEF.v1.md")' in bvs_src
assert "EZ = Path(__file__).resolve().parent.parent" in bvs_src
ai_src = src("check_atomic_isolation.py")
assert 'else SPBOOK / "draft_rows_combined.jsonl"' in ai_src and 'out_path = SPBOOK / "review_scope.json"' in ai_src
ad_src = src("_adapt_tools_heb.py")
assert "py_compile.compile(str(target / name), doraise=True)" in ad_src and "dst = HEB_TOOLS / name" in ad_src
assert 'target.resolve() in (HEB_TOOLS, ROM_TOOLS)' in ad_src and "--extra-spec PATH" in ad_src
tm_src = src("_test_marks_tools_heb.py")
assert "Path(A.manifest).write_text(" in tm_src
hl_src = src("heb_lib.py")
assert 'GREEK_TOOLS = SP.parent / "greek_substrate" / "tools"' in hl_src and 'sys.modules["greek_lib"] = mod' in hl_src
assert "quote SBLGNT with its signs, or claim skeleton" in hl_src
cap_src = src("cap_sweep.py")
assert "Any failure = RED." in cap_src
assert 'PROSE_FIELDS = ("boundary_rationale", "device_notes", "strongest_rejected_alternative")' in cap_src
assert 'if r.get("confidence") not in ("medium_low", "low"):' in cap_src
assert 'sys.argv[1] if len(sys.argv) > 1 else "rows.jsonl"' in cap_src
TOOLNAMES = ("run_validator_suite.py", "citation_sweep.py", "normalize_greek_in_json.py", "check_marks.py",
             "check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py", "check_register.py",
             "check_role_tokens.py", "check_tiling.py", "check_placeholders.py", "check_brief_vs_suite.py", "ngram7.py",
             "_punct_boundary_sweep.py", "check_atomic_isolation.py", "sweep.py", "_audit_book_token_transform.py",
             "_test_tools_heb.py", "_test_marks_tools_heb.py", "_adapt_tools_heb.py", "heb_lib.py")
assert not any("Heb_web.usfm" in src(n) for n in TOOLNAMES) and "Heb_web.usfm" in st["outputs"]


def _write_text_no_newline(name):
    """(line, receiver) of every write_text call in name's code that passes no newline argument."""
    return [(n.lineno, ast.unparse(n.func.value)) for n in ast.walk(ast.parse(src(name)))
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "write_text"
            and not any(k.arg == "newline" for k in n.keywords)]


ai_nonl = [ln for ln, rcv in _write_text_no_newline("check_atomic_isolation.py") if rcv == "out_path"]
tm_nonl = [ln for ln, rcv in _write_text_no_newline("_test_marks_tools_heb.py") if rcv == "Path(A.manifest)"]


def _selfcheck_list(var):
    tree = ast.parse(src("_toolkit_selfcheck.py"))
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(x, "id", None) == var for x in a.targets):
            return ast.literal_eval(a.value)
    raise SystemExit("_toolkit_selfcheck.%s not found" % var)


pred_json, pred_tk, own_py = (_selfcheck_list(v) for v in ("PREDECESSOR_JSON", "PREDECESSOR_TOOLKITS", "OWN_PY"))

# ---- the text ------------------------------------------------------------------------------------------------------
pl = []
P = pl.append
P("""# Hebrews shared verification toolkit (m8-mesh-r3, built Phase 0 by the orchestrator)

**USE these tools. Do NOT rebuild, copy, or re-derive any of them.** Every brief points here. Work in a
UNIQUELY-NAMED private subdirectory of YOUR OWN session scratchpad. Never write scratch into SP/Heb or at any
scratchpad root, and write no debug files anywhere under SP, including SP output directories during self-check.

Run everything with `PYTHONUTF8=1 python -B <tool> ...` from this directory. The tools print Greek, which the default
Windows console codec cannot encode, and `-B` keeps `__pycache__` out of SP.

**Hebrews is the fifth book of the owner's six-book Opus queue (OW-36: 1 Corinthians, John, Romans, Revelation,
Hebrews, Matthew).** Its witnesses are Greek: RP primary and SBLGNT secondary (OW-31), with the WEB as the English
face. Unlike Romans, Hebrews' numbering is IDENTITY throughout: all three witnesses print the same verses under the
same numbers. Identity of refs is not identity of words: at three verse seams RP and SBLGNT put some words on different
sides of the seam (see "Allocation seams"). Under OW-25 every role runs on claude-opus-5-5 and is recorded as
`grader_fallback`. That is a recorded downgrade, not an equivalence. At the end of the campaign Fable reviews each
book's least-confident chunks and the orchestrator's notes on them (OW-28). The orchestrator reads that as every row
graded low or medium_low, with its notes; that reading is INFERRED, not the owner's words.

The sections from "Book facts" through "Data files" are GENERATED by the orchestrator's script (`gen_toolkit_heb.py`)
from the Hebrews artifacts named beside each figure; no figure there was typed in. `_toolkit_selfcheck.py` re-checks the
pinned ones (TOOLKIT_PINS). No figure in this file comes from another book unless the text labels it as lineage.

---

## Book facts (Phase 0 verified: trust these, do not re-derive)
""")
P("**%d verses / %d chapters on the WEB, RP and SBLGNT faces** (identity; `../web_greek_verse_check.json`)."
  " Longest chapter: %d (%d vv), then %s (%d). Shortest: %s (%d vv). Chapter counts are on the WEB face"
  " (`../verse_inventory.json`), and the RP and SBLGNT counts equal them in every chapter." % (
      nv, nch, longest[0], longest[1], " and ".join(map(str, second)), ranked[1][1],
      ", ".join(map(str, shortest)), lo))
P("")
P("## Numbering\n")
P("- **Identity throughout** (`../web_greek_offset_map.json`: `identity_throughout` %s, `ref_offset_zero_throughout`"
  " %s, %d zones). WEB, RP and SBLGNT print the same %d verses in %d chapters in the same order; a WEB ref is the RP"
  " ref and the SBLGNT ref, and no dual is written. Divergent chapters: %s; verses not in all three witnesses: %d;"
  " crosswalk flags: %d (`../web_greek_verse_check.json`). A consumer still asserts both flags and fails closed"
  " otherwise (the map's `obligation_on_consumers`). `heb_lib.SBL_ABSENT` and `heb_lib.WEB_EMPTY` are empty, kept as"
  " names for API parity; `../pmarks_Heb.json` lists no SBLGNT-absent verse and no empty WEB marker." % (
      str(om["identity_throughout"]).lower(), str(om["ref_offset_zero_throughout"]).lower(), len(om["zones"]), nv,
      nch, vc["divergent_chapters"], len(vc["verses_not_in_all_three"]), len(vc["crosswalk_flags"])))
P("- **%s and %s name no verse.** %d:%d is the book's last verse on every face; `heb_lib.web_to_greek` returns None"
  " for both numbers and `heb_lib.sbl_prints` is false there. `citation_sweep.py` makes a ref to %s, or to any verse of"
  " chapter %d, RED on every face (REFS arm), and `check_marks.py` flags a mark claim of any type at a number past its"
  " chapter's end with its own note." % (PAST, NEXT, nch, chap[nch], PAST, NEXTCH))
P("- Three ref spaces, `web:`, `rp:` and `sbl:` (`heb_lib.REF`, `heb_lib.SPACES`); a witness prefix does not change"
  " a ref's numbers. Every ref in the Phase 0 artifacts is on the WEB face (`../pmarks_Heb.json` `numbering`).\n")
P("## Allocation seams\n")
P("- **The refs agree at every seam; the words do not always.** `../heb_device_inventory.json` measured all %d seams"
  " (`gaps.G3`; classes: %s) and lists %d allocation seams in `totals.allocation_seams`: %s. The generator of this"
  " file re-derived them from the bytes: a seam is an allocation seam when the longest common subsequence of the RP"
  " and SBLGNT skeleton words of its two verses taken together exceeds the sum of the two verses taken alone; the"
  " excess (the LCS gain) counts the crossing words whose skeletons agree in both witnesses; a crossing word the"
  " witnesses spell differently adds nothing to it (%s). %d seams are identical in both witnesses on both sides." % (
      G3["seams_measured"], ", ".join("%s %d" % kv for kv in sorted(G3["classes"].items())), len(seams),
      ", ".join(seams), "; ".join("at %s, %d words cross and the gain is %d" % (z, cross[z], gains[z])
                                 for z in seams if cross[z] != gains[z]) or "at every seam here the two agree",
      ident))
for ln in seam_lines:
    P(ln)
P("- %s %s an alignment tie, not a move (LCS gain 0; `gaps.G3.alignment_ties_not_counted`)." % (
    " and ".join(ties), "is" if len(ties) == 1 else "are"))
P("- **No row boundary may stand at an allocation seam:** it would cut different Greek in RP and SBLGNT. The plan's"
  " `seam_dispositions` govern each one (below). `citation_sweep.py` reads the seams at run time and makes a Greek"
  " quote bound to the verse of a witness that does not hold its words RED, naming the seam and the verse that does."
  " A row that quotes across a seam quotes RP and discloses the SBLGNT allocation.\n")
P("## Witnesses\n")
P("- **RP, primary** (OW-31): `../Heb_rp.txt`, %d lines, %d whitespace tokens. **SBLGNT, secondary**:"
  " `../Heb_sbl.txt`, %d lines, %d whitespace tokens. Swete is an OT reference text and plays no part here."
  % (len(rp), rp_tok, len(sbl), sbl_tok))
P("- **RP and SBLGNT wording differ in %d verses** after the skeleton (`pmarks_Heb.json` `rp_sbl_differences`,"
  " over the %d verses both print). Where they differ, disclose both and argue from neither alone." % (len(diff), len(sbl)))
P("- **SBLGNT carries %d inline critical signs over %d verses** (%s; kept in the bytes; no other sign occurs). The"
  " skeleton turns a sign into a space. A quotation that crosses a sign matches SBLGNT byte-exact only when it carries"
  " the sign; written without it, it stands only once the signs are removed, which the normalizer counts"
  " `sbl_unsigned` (not a defect) and `citation_sweep.py` accepts as `sbl_sigla_stripped`. %d device hits have a sign"
  " inside the matched span (`../heb_device_inventory.json` totals)." % (nsigns, len(sign_v), ", ".join(
      "U+%04X %d" % (ord(c), sign_chars[c]) for c in SIGNS if sign_chars[c]), in_span))
P("- **No Hebrews witness carries a double bracket**: U+27E6 and U+27E7 occur %d times over `../Heb_rp.txt`,"
  " `../Heb_sbl.txt` and `../Heb_web_clean.txt`." % nbrk)
P("- Hebrew-block characters (U+0590-U+05FF, U+FB1D-U+FB4F) in the Greek witnesses and the WEB extract: %d.\n" % nheb)
P("### Fabrication classes for Hebrews (fabrications; RED where `citation_sweep.py` says so, FLAGS where"
  " `check_marks.py` does)\n")
P("""Every byte-level absence below (code points, words, keys and verses) was byte-swept by the generator of this file over `../Heb_rp.txt`, `../Heb_sbl.txt` and
`../Heb_web_clean.txt` (LF bytes, no CR) and `../pmarks_Heb.json`; it refuses to write the file if one fails.

- **The Hebrew-witness device layers have no site in Hebrews.** `../pmarks_Heb.json` carries no PE/SAMEKH, Ketiv/Qere,
  paseq, puncta, special-letter or selah key; the three extracts hold zero Hebrew code points; "selah" occurs zero
  times in the WEB and σελα zero times in either Greek witness. `check_marks.py` keeps those rule ids over EMPTY
  inventories: a positive claim of any of them is FLAGGED there, and a denial passes. `check_marks.py` reports only
  GREEN or FLAGS, and the suite runs it as `mark_symmetry`, a triage member, not a HARD one. `citation_sweep.py`'s
  Hebrew claim arms are RED on a positive claim in a ref annotation. The book's name is no claim: "Hebrews" and
  "Hebrew" trigger no arm. Do not port a Hebrew-book claim shape into a Hebrews row.
- **There is no chapter NEXTCH and no verse 0.** A `boundary_evidence_refs` entry outside the book's chapter and verse
  ranges, in any of the three spaces, is RED in `citation_sweep.py` (REFS arm).
- **PASTV and NEXTV name no verse.** No witness prints a verse past PASTEND; quote nothing from such a number and cite
  nothing to it.
- **The allocation seams are not divided alike.** At SEAMLIST the witnesses put some words on different sides of
  the seam. A Greek quote bound to the verse of a witness that does not hold its words is RED (`citation_sweep.py`,
  GREEK QUOTE BINDING, naming the seam); a prose claim that RP and SBLGNT divide such a seam alike is false on the
  bytes and a review-lane duty.
- **Cross-tradition material is metadata, never evidence.** Papyri, majuscules and their sigla, minuscules, versions,
  fathers' citations, other critical editions (the Textus Receptus among them), the Septuagint (Swete is
  reference-only, OW-35) and the Hebrew Bible (named as such, or as the Masoretic text, MT, BHS or WLC) may stand in
  prose and never in `boundary_evidence_refs` (`citation_sweep.py` CROSS arm, E-23, which catches only the names,
  sigla and numbers of its closed list: NPAPYRI papyri by number, the papyri by the word or the papyrus symbol, the
  uncials by name, by the sigla of its list and by NGA Gregory-Aland numbers, families 1 and 13, the versions, Marcion,
  Origen and Rufinus, the editions of its list, the class words majuscule, minuscule, uncial, codex and codices, the Septuagint names of its list (LXX, Septuagint, Old Greek, Swete, Rahlfs, Göttingen), the Hebrew Bible names of its list (Masoretic, MT, BHS, WLC, Hebrew Bible, Hebrew text, Hebrew Scripture), DSS, and the Targums and Qumran; it matches case-insensitively over the whole ref entry, annotation included. Minuscules by number, uncials by a bare
  Latin letter and fathers other than Marcion, Origen and Rufinus are not in it; any other witness in
  `boundary_evidence_refs` is a review-lane duty). RP and SBLGNT are the book's own witnesses.
- **The Old Testament wording behind a quotation is not a Hebrews witness.** Where the letter quotes Scripture, the
  Hebrew or Septuagint form of the source is in neither staged witness and no tool here can verify it. Quote the RP
  (and disclose the SBLGNT reading where they differ); name the source in prose only.
- **The SBLGNT apparatus is not read.** It stays local (OW-35, set B2) and no tool or brief opens it. A sign's presence
  at a verse is in `../pmarks_Heb.json` (`sbl_variant_sites`); WHICH manuscripts stand behind a sign is not derivable
  from any staged file, so a row that names them as if measured is a fabrication.
- **RP carries no critical sign, no double bracket, no U+037E and no pilcrow in its text.** A claim that the RP marks a
  variant is false on the bytes. RP's paragraph marks were removed into `../pmarks_Heb.json`.
""".replace("NEXTCH", "%d" % NEXTCH).replace("PASTV", PAST).replace("NEXTV", NEXT)
  .replace("PASTEND", "%d:%d" % (nch, chap[nch])).replace("SEAMLIST", ", ".join(seams))
  .replace("NPAPYRI", "%d" % len(papyri)).replace("NGA", "%d" % len(ga)))
P("### Disclosure inventories (`../pmarks_Heb.json`, WEB = Greek face)\n")
P("- **RP paragraph starts: %d**, plus %d mid-verse%s; **WEB paragraph starts: %d**, plus %d mid-verse entries in"
  " %d distinct verses (%s); the two agree on %d starts. Edition paragraphing and translation formatting are tier-4"
  " evidence and never drive a boundary (E-23)." % (
      len(pm["rp_paragraph_starts"]), len(pm["rp_paragraph_midverse"]),
      (" (%s)" % ", ".join(cv(r) for r in rp_mid)) if rp_mid else "",
      len(pm["web_paragraph_starts"]), len(pm["web_paragraph_midverse"]), web_mid_distinct,
      ", ".join(cv(r) for r in pm["web_paragraph_midverse"]), agree))
P("- **SBLGNT variant-site verses: %d** (`sbl_variant_sites`). A variant site is disclosed, never argued from alone."
  % len(pm["sbl_variant_sites"]))
P("- **RP/SBLGNT difference verses: %d** (`rp_sbl_differences`)." % len(pm["rp_sbl_differences"]))
P("- **SBLGNT-absent verses: %d**; **WEB empty verse markers: %d** (`sbl_absent_verses` and"
  " `web_empty_verse_markers` are empty lists)." % (len(pm["sbl_absent_verses"]), len(pm["web_empty_verse_markers"])))
P("- **WEB footnote verses: %d**, carrying %d `[fn]` marks.\n" % (len(pm["web_footnote_verses"]), fn))
P("### DEVICE SPINE (`../heb_device_inventory.json`, WEB = Greek face)\n")
P("- **%d formula keys in %d families** (%s). Each entry gives its pattern, RP and SBLGNT counts and verses, witness"
  " disagreements, positions and quotes." % (len(dev["formulae"]), len(fam),
                                            ", ".join("%s %d" % (f, n) for f, n in sorted(fam.items()))))
P("- Position census (RP / SBLGNT): %s. A sentence-start position rests on the edition's punctuation." % "; ".join(
    "%s %d / %d" % (k.replace("_", " "), pc["rp"][k], pc["sbl"][k]) for k in sorted(pc["rp"])))
P("- `citation_sweep_constants`: %d keys, %d `<FAMILY>_PAIRS` sets each with its `_SBL_ONLY_PAIRS` set;"
  " `DEVICE_NO_ONSET` has %d entries; `claim_arm_candidates_measured_clean` names %d families;"
  " `consumer_keys_absent_in_heb` has %d entries: %d predecessor keys a ported consumer will not find (%s)%s."
  " Reading candidates: %d"
  " (%s). Its %d self-assertions are all recorded as holding (`result: true`, the file's own report). It was"
  " produced by `%s` on %s, grader_fallback (OW-25). Its `rom_key_crosswalk` maps the Romans inventory's keys to"
  " Hebrews' (lineage)." % (
      len(csc), len(pair_fams), len(csc["DEVICE_NO_ONSET"]), len(clean), len(absent_keys), len(absent_pred),
      ", ".join("`%s`" % k for k in absent_pred), " and a `note`" if "note" in absent_keys else "",
      len(dev["reading_candidates"]), ", ".join("%s %d" % kv for kv in sorted(rcc.items())), len(sa),
      pb["execution_id"], pb["model"]))
P("\n**How to use the spine** (%d lines%s, verbatim from the file):" % (
    len(how), (", %d of them opening as a hypothesis to test" % nhyp) if nhyp else ""))
for h in how:
    P("- " + h)
P("\n---\n")
P("## Reconciled strategy (`../book_strategy_Heb.md` + `../strategy_plan_Heb.json`)\n")
P("The plan is machine-readable and checked by `../_validate_strategy_heb.py`. The tables below are generated from the"
  " plan. Where they and the plan differ, the plan is the contract.\n")
P("| parent | WEB span | verses | title |\n|---|---|---|---|")
for p in plan["parents"]:
    P("| %s | %s-%s | %d | %s |" % (p["id"], p["start"], p["end"], p["verses"], p["title"]))
P("\n| part | WEB span | verses | parents | internal parent seams |\n|---|---|---|---|---|")
for p in plan["parts"]:
    P("| %s | %s-%s | %d | %s | %s |" % (p["id"], p["start"], p["end"], p["verses"], ", ".join(p["parents"]),
                                        ", ".join(p["internal_parent_seams"])))
P("\n**Scrutiny targets** (%d; the disposition is the plan's):" % len(plan["scrutiny_targets"]))
for s in plan["scrutiny_targets"]:
    P("- **%s** (%s). %s" % (s["target"], s["section"], s["disposition"]))
P("\n**Seam dispositions** (%d, one per allocation seam; the plan's):" % len(plan["seam_dispositions"]))
for z in plan["seam_dispositions"]:
    P("- **%s** (%s). %s" % (z["seam"], z["section"], z["disposition"]))
P("\n**Calendar mentions** (`cal_no_onset`): %s Verses: %s." % (plan["cal_no_onset"]["rule"],
                                                              ", ".join(plan["cal_no_onset"]["verses_web"])))
P("\n**Lenses:** %d (%s; third lens %s)." % (plan["lens"]["count"], plan["lens"]["reason"],
                                            plan["lens"]["third_lens_kind"]))
P("\nThe plan carries %d device review items and %d seam dispositions, and queues %d questions for Fable's end review;"
  " the device inventory lists %d in its own `for_fable_end_review`.\n" % (
      len(plan["device_review_items"]), len(plan["seam_dispositions"]), len(plan["for_fable_end_review"]),
      len(dev["for_fable_end_review"])))
P("---\n")
P("## Data files (consume directly)\n")
P("| file | what it is |\n|---|---|")
P("| `../Heb_rp.txt` | RP, `Heb.C.V\\ttext`, %d lines, NFC, pilcrows removed (they live in `../pmarks_Heb.json`) |"
  % len(rp))
P("| `../Heb_sbl.txt` | SBLGNT, same format, %d lines, critical signs kept. NFC throughout |" % len(sbl))
P("| `../Heb_web.usfm` | the WEB member verbatim (digest recorded in the stage report); no tool here reads it |")
P("| `../Heb_web_clean.txt` | WEB extract, %d lines. By prefix: %d `===== HEBREWS N =====` banners, %d `[v] N` verse"
  " lines (one per verse; no empty marker line), `\u00b6` paragraph lines (%d bare and %d carrying text), continuation"
  " lines that open with a space and a vertical bar (%s), and %d blank lines. The classes sum to the line count."
  " `[fn]` marks %d note sites. U+2019 occurs %d times: %d follow a letter (apostrophes) and %d follow"
  " punctuation and close a quotation opened by U+2018 (%d of them); no U+0027. |" % (
      len(web), cls["banner"], lc["verse_lines"], cls["pil_bare"], cls["pil_text"],
      "; ".join("%s %d" % (k, n) for k, n in sorted(cont.items())), cls["blank"], fn, apos, apos_letter, len(apos_other), lsq))
P("| `../heb_device_inventory.json` | the device spine above, with verse lists, the allocation seams (`gaps.G3`) and"
  " the citation-sweep constants |")
P("| `../heb_stage_report.json` | source paths and digests and the staging counts |")
P("| `../pmarks_Heb.json` | paragraphing, SBLGNT variant sites, RP/SBLGNT differences, WEB footnotes, tally; its"
  " SBLGNT-absent and empty-marker lists are empty |")
P("| `../strategy_plan_Heb.json` | the machine-readable strategy plan, checked by `../_validate_strategy_heb.py` |")
P("| `../verse_inventory.json` | per-chapter WEB counts, total %d (WEB face) |" % nv)
P("| `../web_greek_offset_map.json` | the crosswalk: identity throughout, %d zones |" % len(om["zones"]))
P("| `../web_greek_verse_check.json` | per-chapter counts in all three witnesses; divergent = %s |"
  % vc["divergent_chapters"])
P("| `../book_strategy_Heb.md` | the reconciled book strategy |\n")
P("""## Staged tools (Tier-0, m8-mesh-r3)

The tools were ported from Romans' by `_adapt_tools_heb.py` (base spec `_adapt_tools_heb_spec.py`, with the extra specs
`_adapt_tools_heb_spec_t1.py` and `_adapt_tools_heb_spec_t3.py` of lanes T1 and T3). An amendment in Phase 0 goes under
E-44 and keeps its `.pre_<sha12>` copy beside the amended file. Where this table and a tool's code differ, the code is
the contract and this table is the defect.

| tool | contract |
|---|---|
| `run_validator_suite.py rows.jsonl` | runs NMEMBERS members (MEMBERLIST) and writes `<rows>.validator_report.json` BESIDE ITS INPUT, LF on every platform, so run it only on rows in your own scratch; a missing or flag-shaped first argument writes nothing and exits 2. Any member whose status is ERROR is HARD and listed in `summary.dead_members` (K2 D1); the HARD set lives in its code, not its docstring: citation_sweep RED, ngram7 RED, cap_sweep RED or ERROR, role_tokens FLAGS or ERROR, placeholders RED, the E-01 test (the normalizer ERROR, any `defect_count`, any NFC-only `fixed` run, or any citation_sweep `nfd_degraded_count`), and any member whose status is ERROR. FLAGMEMBERS feed `triage_flags` and are flags only. refs_mirror prints no `flag_count`, so it adds nothing to `triage_flags`: its worklist count is reported apart, in `summary.worklists` (`refs_mirror`, `refs_mirror_listed`, `refs_mirror_reconciled`), and its FLAGS status is neither HARD nor counted. `--reviews f1.json ...` adds files for the normalizer, web_quotes and universals. There is no language_zones member: Hebrews is Greek at every verse, and the suite's docstring declares it out of scope |
| `citation_sweep.py ROWS` | ROWS is `.jsonl`, a JSON array or `{"decisions": [...]}`; with no argument it reads `../freeze/frozen_rows_final.jsonl`. Arms (RED unless WARN): REFS, the grammar `(web\\|rp\\|sbl):Heb.C.V[-...]`, ranges in all three spaces, verse 0, a ref to PASTV or to chapter NEXTCH on every face, the `sbl:` face arm (it adds nothing past the range guard), the dual arithmetic through the range-guarded crosswalk (no dual is written in Hebrews; an unequal pairing is RED) and the zone-disclosure WARN, which lists nothing (its zone set is computed from `heb_lib` and empty); CROSS (E-23), the closed list described in the fabrication list; GREEK QUOTE BINDING, byte tier required, an nfc-tier match listed as `nfd_degraded`, a sign-free SBLGNT quote listed as `sbl_sigla_stripped`, and at an allocation seam (read at run time from `../heb_device_inventory.json` `totals.allocation_seams`) a quote bound to the verse that does not hold its words RED, naming the seam; the Hebrew claim arms over empty site sets; the DEVICE arm, whose `_PAIRS` sets and `DEVICE_NO_ONSET` it reads at run time from `../heb_device_inventory.json`, with claim arms on NCLAIM families (CLAIMFAMS), each keyed on its closed Greek formula (ECHONTES_OUN also on its transliteration) and never on an English word; UNARMED stays unarmed, with its reason in the code; the predecessor's ME_GENOITO, APOSTROPHE, OU_MONON_DE, PRESCRIPT and COMMENDATION arms are removed; and the WEB footnote quote WARN. Its docstring lists every arm; `_test_tools_heb.py` asserts them |
| `normalize_greek_in_json.py [--write] file.json` | every Greek run in every string at any depth is looked for word-bounded in RP then SBLGNT; its tiers (an NFC-only match is HARD under E-01) are stated in its docstring. A witness file (`Heb_rp.txt`, `Heb_sbl.txt`, `Heb_web_clean.txt`) given as an argument is refused before anything is read (status ERROR, `refused`). `--write` re-serialises the WHOLE input file in place, LF, whenever at least one run is `fixed` (a file with no fixed run is left untouched), so pass it only on scratch copies |
| `check_marks.py rows.jsonl [...]` | RP pilcrows, WEB paragraphs and SBLGNT critical signs kept apart as three claim types; a mark claim of any type at a number past its chapter's end (PASTV, NEXTV) is flagged with its own note; the predecessor's note arms for an empty WEB marker, an SBLGNT print gap and double brackets have no Hebrews instance and are disabled; the RP mid-verse pilcrow rule holds on an empty set; the Hebrew-witness arms keep their rule ids over empty inventories (see the fabrication list). Its docstring calls such a claim RED; its printed status is only GREEN or FLAGS. `--marks3d-selftest` runs its selftest over all NVERSES verses on each face, PASTV and NEXTV |
| `check_role_tokens.py rows.jsonl [--phase pre\\|post]` | role-token face qualifiers verified against verse and span. The phase comes from `--phase`, else from `role_tokens_phase.json` in `Heb/tools` beside the tool (never beside the rows), else STRICT (post); an absent or unreadable phase file means post. It REFUSES a file with zero refs entries (E-36), which is intended |
| `check_brief_vs_suite.py <brief>` | does the author brief carry a duty for every check the suite will measure it by? It overwrites `Heb/tools/brief_vs_suite.v1.json` whenever the brief resolves anywhere under `SP/Heb` (a lane brief in a subdirectory included, and the default brief); a brief outside `SP/Heb` writes nothing, and `--selftest` writes only to a temporary directory. Read its write sites before running it (E-67). With no argument it defaults to `Heb/AUTHOR_WAVE_BRIEF.v1.md` |
| `check_placeholders.py rows.jsonl [...]` | HARD (S1-02): RED on a match of the CWO-DAN-01 predicate (a Python %-format or str.format brace placeholder; it also matches ordinary prose in which a percent sign is followed by a space and a word beginning with s, d, r, i, f or x, such as a percentage followed by "in" or "from", and that is RED too) in any string value at any depth of any row; a placeholder of any other shape is not caught. `--selftest` runs its selftest |
| `ngram7.py rows.jsonl [...]` | HARD: with no file argument it reads no row and prints GREEN, so always name the rows; `--gate N` moves the threshold and `--no-key-strip` turns off the key strip and with it the attribution-line and licence-string masks, which share its one pattern (fixture use only). A 7-gram of authored prose shared by NGATE or more rows is RED. It does not see prose inside curly double quotes (stripped whether or not it quotes the WEB), Greek runs, the citation apparatus its REF_TOKENS strips (witness-prefixed `web:`/`rp:`/`sbl:` Heb refs and bare prefixes, bare `Ps.C.V` tokens, and `MT c:v`/`WEB c:v` qualifiers; a bare `Heb.C.V` still yields the token `heb`, and an `(RP c:v)` or `(SBL c:v)` qualifier yields `rp` or `sbl`), the two licence strings, any 7-gram found verbatim in the WEB text, or the values of NSTRUCT structural keys (STRUCTKEYS, listed in `prose()`). It strips every formula key of the device inventory that contains "_" (KEYS_WITH_UNDERSCORE of the formula keys) before tokenizing; `TOP_LEVEL_KEYS` is empty.ATTRNOTE Its docstring still carries predecessor examples (lineage) |
| `cap_sweep.py rows.jsonl` | a row whose span is exactly one whole WEB chapter must carry confidence medium_low or low, `frontier_flag_considered` true, and a cap disclosure, looked for only in `boundary_rationale`, `device_notes` and `strongest_rejected_alternative` (PROSE_FIELDS; a disclosure in any other field is not seen) and met only when those fields, joined, hold BOTH the chapter's verse count in digits (a bare substring test: the digits anywhere, even inside a ref, satisfy it) AND a match of `whole[- ]chapter|chapter[- ]fallback|capped|cap\\b` (case-insensitive); any failure is RED (E-02); a row whose span is not a string is skipped, and a span that does not parse is left to `citation_sweep.py`. With no argument it reads `rows.jsonl` in the working directory |
| `heb_lib.py` | the shared library. It binds `greek_lib` from `greek_substrate/tools/greek_lib.py` by exact path, registering it as `sys.modules["greek_lib"]`, and never changes `sys.path` (2026-10-15: inserting that directory let its `citation_sweep.py` shadow a book's). It exposes `SBL_ABSENT` and `WEB_EMPTY` (both empty), `sbl_prints`, the range-guarded `web_to_greek` and `greek_to_web`, `REF` and `SPACES`. Its docstring states the identity numbering and the three allocation seams, and its selftest asserts them; never run the selftest from a lane |
| `_toolkit_selfcheck.py` | checks the Phase 0 artifacts against their bytes and one another (identity, the allocation seams re-derived by LCS, the layers and digests), the E-65 floor, the import-shadow probe, and the TOOLKIT_PINS of this file plus the existence of every chapter:verse token it names (PASTV and NEXTV are named non-verses; a range end written as a bare verse number, and a dotted Heb.C.V ref, are not checked); `--artifacts-only` skips the toolkit checks; `--toolkit PATH` checks another copy; `--absent-ok NAME` declares one named input unread: it is not opened, and the verdict lists it; `--pred-root DIR` reads the E-65 predecessor sources under DIR instead of SP |
| `gen_toolkit_heb.py OUT.md` | writes this file, create-only and LF only; it reads only the files it names and writes only OUT.md |
| `_test_tools_heb.py`, `_test_marks_tools_heb.py` | fixture tests for the T1 and T3 ports; their fixtures go only to a temporary directory. `_test_marks_tools_heb.py --manifest OUT.json` also writes OUT.jsonMANIFESTNOTE, so point it into your own scratch |

The other members (`check_web_quotes.py`, `check_refs_mirror.py`, `check_universals.py`, `check_register.py`,
`check_tiling.py`, `sweep.py`, `check_atomic_isolation.py`, `_punct_boundary_sweep.py`, `_audit_book_token_transform.py`)
state their contracts in their own docstrings (not all of them are suite members). Write sites (E-67):
`check_atomic_isolation.py` writes `SP/Heb/review_scope.json` when its input is `../draft_rows_combined.jsonl`, which is
also its default with no argument, and otherwise `<input>.review_scope.json` beside its inputAINOTE; `check_web_quotes.py
--selftest` and `check_universals.py --selftest` write only to a temporary directory; `_adapt_tools_heb.py --stage DIR`
writes the adapted tools and, through `py_compile`, a `__pycache__` into DIR (it refuses Heb/tools and Rom/tools as
DIR), and `--install DIR` writes into `Heb/tools` (it refuses on any residual, on a staged file that no longer matches a
fresh adaptation, and on a destination that exists and differs; after the residual check it installs tool by tool, so a refusal on a later tool leaves the tools before it already written into `Heb/tools`); `--extra-spec PATH` adds a spec.

## Encoding + skeleton notes (READ before quoting Greek)

- **Quote tier (K2-D10 ruling).** `heb_lib.py`'s docstring still says to quote SBLGNT "with its signs, or claim skeleton". That clause is superseded: `citation_sweep.py` requires a byte quote, lists an SBLGNT quote without its signs as `sbl_sigla_stripped`, and makes a skeleton-tier quote RED. Quote the bytes, with the signs.
- **Quote bytes, never retype.** RP and SBLGNT are NFC throughout; neither carries U+037E. Both write the question mark as U+003B (QMARKS). **Never normalize a witness file.**
- **The witnesses write the elision mark differently.** RP writes it as U+2019 (ELRP) and SBLGNT as U+02BC (ELSBL); neither carries the other's. A quote that carries an elided word, copied from one witness and bound to the other, reaches skeleton tier at best and is RED in `citation_sweep.py`.
- **SBLGNT's critical signs sit inside its text.** A quote across a sign either carries the sign or is judged
  `sbl_unsigned` by the normalizer; disclose the sign in the row where it matters (`check_marks.py`).
- **`heb_lib.skeleton` (greek_lib's) is a comparison key, not a quotation.** It decomposes (NFD) and drops every
  combining mark, casefolds, folds final sigma, deletes the elision marks (U+02BC, U+2019, U+1FBD, U+1FBF and the ASCII
  apostrophe: they become nothing, not a space), and turns all other punctuation, symbols and separators (U+037E and
  the critical signs among them) into spaces; the generator of this file tests each of those on `heb_lib.skeleton`. greek_lib's own docstring says punctuation is "removed"; its code turns it into a space, so trust this note over that docstring. Use it to compare RP with SBLGNT; never write its output into a row.
- **`greek_lib.py` is READ ONLY: never run it.** Import what you need through `heb_lib`.
- **The original-language layer is staged at `Heb/lexical/`** (OW-45): parsing, lemmas, glosses and every occurrence.
  Use its `verse` and `lemma` commands only. A grammatical label (case, tense, mood) copied from it is REPORTED; the
  author's own reading is INFERRED. Neither is a measured fact of the witnesses; say so where it carries a boundary.

## Standing rules (campaign governance)

- **No M7, comparison data, A/B lanes, or mixed-lane context, ever.** Re-derive every decision from the M8 witnesses.
- **Witness order (OW-31):** RP primary, SBLGNT secondary, Swete reference-only. The SBLGNT apparatus and the Swete
  files stay local and are never committed (OW-35).
- **Tier-4 metadata never drives a boundary** (E-23): translation punctuation, editorial headings, paragraphing.
- **Corpus-wide orders execute as their OWN sweep** (E-18), never folded per-row, with the narrowed-predicate label
  stamped in every report.
- **E-19 exact-path law**: no directory listings and no globs; open what your brief names, by exact path. Say so
  affirmatively in your report.
- **Single review is banned (OW-19)**: two blind lanes are the floor, and a same-family third lane is one voice.
- **A cure is not cured because its author says so (OW-10)**: verification results must be bound to the exact
  resulting artifact (`artifact_sha256_at_run` = the shipped digest) plus a distinct-checker review. Enforced by
  `SP/campaign/_cure_verification.py`.
- **Every attempt records under its EXECUTION id** (`<attempt_id>#e<N>`), with layers A/B/C kept separate and never
  merged (OW-7/OW-8/OW-10; `SP/campaign/CAPTURE_CONTRACT.v3.md`).
- **E-62**: every launch message is a file that `SP/campaign/_launch_message_check.py` MATCHes before launch.
- **E-65**: no figure of an earlier book in a Hebrews artifact. `_toolkit_selfcheck.py` runs a FLOOR for it, not a
  proof. Under the E-19 exact-path law it reads no directory: it takes the integer values of three or more digits in
  the predecessor JSON files it names by exact path (NPREDJSON named: PREDJSONLIST) and in the generated sections of
  the predecessor toolkits it names (NPREDTK: PREDTKLIST; a code point written U+XXXX there is set aside), less every integer value in the Hebrews top-level JSON files
  it names, and searches for them in the string values of those Hebrews JSON files, the Python string constants of the
  NOWNPY Hebrews Python files it names, and this file (not under `--artifacts-only`). A named predecessor file that
  cannot be read fails the floor unless the run declares it with `--absent-ok`, in which case it is not opened, and the verdict lists every such
  declaration. It cannot see a number of one or two digits, a number that is also an integer anywhere in a named
  Hebrews JSON file, a non-integer, a predecessor figure in a file it does not name, a Hebrews file it does not name, a
  Python comment or integer literal, a number in a JSON key, a number followed directly by a comma or preceded by a
  period, colon or comma, digits joined by a comma with no space (read as one thousands figure), or a number written
  as chapter:verse or joined to a letter, a number written in words, a predecessor figure that stands only in a string value or a key of a named predecessor JSON file (only its integer values are collected), a number the selfcheck's E65_EXEMPT table exempts by file and number wherever the entry's context text occurs anywhere in the same string constant (not only around that occurrence, so one context exempts every copy of that number in that string), any constant assigned at top level to E65_EXEMPT, PREDECESSOR_JSON or PREDECESSOR_TOOLKITS in a named Python file, or the old side of an adapter-spec SUBS entry, or a number inside the two phrases of this file that the selfcheck deletes before its scan when their number equals the Hebrews bytes (`WEB extract, N lines` and `Reading candidates: N (`). Every run prints `e65_probe`, the measured size of the first three blind spots on the sources it read. Every other case stays a review-lane duty. Tool thresholds, window sizes and
  ruling counts in this file are code constants or rulings, not book figures, so E-65 does not reach them.
- **E-67**: read a tool's write sites before smoke-running it in SP. Run tools on foreign inputs only from scratch
  copies, and re-run every gate that scans a directory after placing a file into it.
- **E-73**: digests are taken on LF bytes; a file written with CR bytes is a defect, not a variant.
- **Absence must be proven, not assumed.** Every byte-level absence in the fabrication list above was byte-swept; its statements about tools and unstaged sources are tool contracts or rulings, not sweeps. If you need a
  new absence claim, sweep for it and cite the sweep.
""".replace("KEYS_WITH_UNDERSCORE", "%d" % nkey_us)
  .replace("NMEMBERS", "%d" % len(members)).replace("MEMBERLIST", ", ".join(members))
  .replace("FLAGMEMBERS", ", ".join(FLAG_MEMBERS[:-1]) + " and " + FLAG_MEMBERS[-1])
  .replace("PASTV", PAST).replace("NEXTV", NEXT).replace("NEXTCH", "%d" % NEXTCH).replace("NVERSES", "%d" % nv)
  .replace("NCLAIM", "%d" % len(claim_fams)).replace("CLAIMFAMS", ", ".join(claim_fams))
  .replace("UNARMED", ", ".join(unarmed))
  .replace("NGATE", "%d" % ng_gate).replace("NSTRUCT", "%d" % len(struct_keys))
  .replace("STRUCTKEYS", ", ".join("`%s`" % k for k in struct_keys))
  .replace("QMARKS", "RP %d in %d verses, SBLGNT %d in %d verses" % (qm["rp"] + qm["sbl"]))
  .replace("ELRP", "%d times in %d verses" % el["rp"]).replace("ELSBL", "%d times in %d verses" % el["sbl"])
  .replace("MANIFESTNOTE", (" through `write_text` with no newline argument, so on Windows its line ends are CRLF"
                            if tm_nonl else ""))
  .replace("AINOTE", ("; it writes either through `write_text` with no newline argument, so on Windows its line ends"
                      " are CRLF (E-73)" if ai_nonl else ""))
  .replace("ATTRNOTE", (" Before any gram is built it replaces every exact occurrence of the device inventory's two attribution lines"
                      " (`attribution.greek` and `attribution.english`, read at run time) with a segment break,"
                      " whole line and case-sensitive only (Romans' V1 narrowing, ported after lane T4): the words"
                      " of such an occurrence form no 7-gram, while the same words elsewhere, authored words beside"
                      " a line, and any salted, shortened or re-cased line still count as prose; a missing or empty"
                      " line makes it stop (fail closed). A list item of `strong_or_hebrew_tags_used` that is nothing but one Strong's number (G or H and 1 to 5 digits) breaks the segment and is not prose; any other item of that list still counts (coordinating ruling R1, 2026-12-14; `_test_ngram7_tags.py PRE_IMAGE CURRENT WORKDIR [ROWS]`). `_test_ngram7_mask.py OUT_DIR` runs the pre-change copy and"
                      " the tool side by side (synthetic checks S1-S5; the real-row checks R1-R3 report UNAVAILABLE"
                      " until Hebrews writer rows exist). It creates OUT_DIR (parents included) and writes its fixtures"
                      " `syn_1.jsonl` to `syn_5.jsonl` and its report `ngram7_mask_test.json` there; before any"
                      " write it refuses an OUT_DIR that is not absolute or lies under M8_fable (E-67), so give it"
                      " an absolute path in your own scratch."
                      if ng_attr else ""))
  .replace("NPREDJSON", "%d" % len(pred_json)).replace("PREDJSONLIST", ", ".join("`%s`" % p for p in pred_json) or "none")
  .replace("NPREDTK", "%d" % len(pred_tk)).replace("PREDTKLIST", ", ".join("`%s`" % p for p in pred_tk) or "none")
  .replace("NOWNPY", "%d" % len(own_py)))

for name, value, source in (
        ("total_verses", nv, "verse_inventory.json total_verses; Heb_rp.txt/Heb_sbl.txt/web line counts"),
        ("chapters", nch, "verse_inventory.json chapters"), ("past_refusal", [PAST, NEXT], "verse_inventory.json; heb_lib.web_to_greek"),
        ("zones", len(om["zones"]), "web_greek_offset_map.json zones"),
        ("allocation_seams", seams, "heb_device_inventory.json totals.allocation_seams; LCS re-derivation"),
        ("seam_gains", gains, "LCS over heb_lib.skeleton words of Heb_rp.txt/Heb_sbl.txt"),
        ("identical_seams", ident, "bytes; heb_device_inventory.json gaps.G3.classes.identical"),
        ("ties", ties, "heb_device_inventory.json gaps.G3.alignment_ties_not_counted"),
        ("rp_lines_tokens", [len(rp), rp_tok], "Heb_rp.txt"), ("sbl_lines_tokens", [len(sbl), sbl_tok], "Heb_sbl.txt"),
        ("rp_sbl_diff", len(diff), "heb_lib.skeleton over the bytes; pmarks rp_sbl_differences"),
        ("signs", [nsigns, len(sign_v), {"U+%04X" % ord(c): n for c, n in sign_chars.items()}], "Heb_sbl.txt bytes; inventory totals"),
        ("double_brackets", nbrk, "three witness files"), ("hebrew_cp", nheb, "three witness files"),
        ("u037e", q037e, "Heb_rp.txt + Heb_sbl.txt"), ("qmark_u003b", qm, "Heb_rp.txt, Heb_sbl.txt"),
        ("elision", el, "Heb_rp.txt U+2019, Heb_sbl.txt U+02BC"),
        ("rp_starts_mid", [len(pm["rp_paragraph_starts"]), len(pm["rp_paragraph_midverse"])], "pmarks_Heb.json"),
        ("web_starts_mid", [len(pm["web_paragraph_starts"]), len(pm["web_paragraph_midverse"])], "pmarks_Heb.json"),
        ("agree", agree, "pmarks_Heb.json"), ("variant_site_verses", len(pm["sbl_variant_sites"]), "pmarks_Heb.json"),
        ("fn", [len(pm["web_footnote_verses"]), fn], "pmarks_Heb.json; Heb_web_clean.txt"),
        ("formulae_families", [len(dev["formulae"]), len(fam)], "heb_device_inventory.json"),
        ("self_assertions", len(sa), "heb_device_inventory.json"), ("how_lines", [len(how), nhyp], "heb_device_inventory.json"),
        ("web_lines", [len(web), dict(cls), dict(cont)], "Heb_web_clean.txt; inventory web_format.line_counts"),
        ("apostrophes", apos, "Heb_web_clean.txt"), ("suite_members", members, "run_validator_suite.py report dict (AST)"),
        ("claim_fams", claim_fams, "citation_sweep.py DEVICE_CLAIM_RX (AST)"), ("unarmed", unarmed, "inventory clean list minus claim arms"),
        ("cross_papyri_ga", [len(papyri), len(ga)], "citation_sweep.py CROSS (AST)"), ("ngram_gate_struct", [ng_gate, struct_keys], "ngram7.py"),
        ("ngram_attribution_mask", ng_attr, "ngram7.py attribution_lines (AST; Heb orchestrator amendment)"),
        ("write_text_no_newline", {"check_atomic_isolation.py": ai_nonl, "_test_marks_tools_heb.py manifest": tm_nonl}, "AST"),
        ("e65_lists", [len(pred_json), len(pred_tk), len(own_py)], "_toolkit_selfcheck.py (AST)")):
    fact(name, value, source)

assert all((BK / "lexical" / f).is_file() for f in ("lexical_layer.py", "MANIFEST.v1.json", "heb_words.v1.jsonl",
                                                     "heb_lemmas.v1.jsonl")), "the toolkit says the layer is staged"
out = Path(sys.argv[1])
body = "\n".join(pl)
assert "\r" not in body
with open(out, "xb") as f:
    f.write(body.encode("utf-8"))
print(json.dumps({"wrote": str(out), "lines": body.count("\n"), "bytes": len(body.encode("utf-8")), "facts": FACTS},
                 ensure_ascii=False))
