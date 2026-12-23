#!/usr/bin/env python3
"""Generate Mark/tools/TOOLKIT.md from the Mark Phase 0 artifacts (ported from Rom/tools/gen_toolkit_rom.py by lane T4,
mark_p0_toolkit_t4_a1#e1, claude-opus-5-5, grader_fallback (OW-25); the live double-bracket statements follow the
lineage of John/tools/gen_toolkit_john.py, where SBLGNT brackets the pericope).

Every figure in the sections "Book facts" through "Data files" is computed here from the bytes or the JSON artifacts;
none is typed. Every absence claimed in the fabrication list is asserted here against the bytes before the file is
written. The tool facts that can be read from the tools' own code (the suite's member list and HARD terms, ngram7's
structural keys, gate and attribution mask, citation_sweep's claim families and other-gospel pattern, the adapter's
protected set, every tool that carries a write call, the E-65 floor's source lists) are read from that code, not
typed. Special characters in this file's code are written as \\u escapes (a retyped literal can be NFC-normalised on
the way in: U+037E becomes U+003B and U+FB1D becomes two code points, both MEASURED by this lane).

BK, the book directory, is the constant below, derived from this file's own location (this file lives in <BK>/tools),
so the orchestrator runs it unchanged in SP/Mark/tools to install. It reads only the files named below, by exact path,
and writes only its one argument. Usage: PYTHONUTF8=1 python -B gen_toolkit_mark.py OUT.md   (OUT must not exist;
create-only, LF only)
"""
import ast
import json
import re
import sys
import unicodedata as ud
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

BK = Path(__file__).resolve().parent.parent          # SP/Mark when installed; the mirror's Mark when staged
TOOLS = BK / "tools"
SIGNS = "⸀⸁⸂⸃⸄⸅"
BRK = "⟦⟧"
Q037E = ";"
PIL = "¶"
APOS = "’"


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


def key(r):
    return tuple(map(int, r.split(".")[1:]))


def cv(r):
    return "%d:%d" % key(r)


def cvs(refs):
    return ", ".join(cv(r) for r in refs)


def src(name):
    return (TOOLS / name).read_text(encoding="utf-8")


inv, vc, om, pm = j("verse_inventory.json"), j("web_greek_verse_check.json"), j("web_greek_offset_map.json"), \
    j("pmarks_Mark.json")
dev, st, plan = j("mark_device_inventory.json"), j("mark_stage_report.json"), j("strategy_plan_Mark.json")
strat = (BK / "book_strategy_Mark.md").read_bytes()
assert b"\r" not in strat
strat = strat.decode("utf-8")
rp, sbl = rows("Mark_rp.txt"), rows("Mark_sbl.txt")
wraw = (BK / "Mark_web_clean.txt").read_bytes()
assert b"\r" not in wraw
web = wraw.decode("utf-8").split("\n")
web = web[:-1] if web and web[-1] == "" else web
wtext = "\n".join(web)
_s = spec_from_file_location("mark_lib", TOOLS / "mark_lib.py")
ml = module_from_spec(_s)
_s.loader.exec_module(ml)

# ---- measured facts, each asserted where the text below states it ------------------------------------------------
chap = {int(c): n for c, n in inv["chapters"].items()}
nv, nch = inv["total_verses"], len(chap)
assert inv["numbering_face"] == "WEB" and dev["numbering_face"] == "WEB" and plan["face"] == "WEB"
assert sorted(chap) == list(range(1, nch + 1)) and sum(chap.values()) == nv
absent = sorted(pm["sbl_absent_verses"], key=key)
empty = pm["web_empty_verse_markers"]
assert absent and empty == [] and list(sbl) == [k for k in rp if k not in set(absent)]
assert len(rp) == nv and len(sbl) == nv - len(absent) and all(r in rp for r in absent)
zones = om["zones"]
assert om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True
assert all(z["offset"] == 0 for z in zones)
zk = Counter(z["kind"] for z in zones)
assert set(zk) == {"absent_in_sbl"} and sorted((z["ref"] for z in zones), key=key) == absent
_zt = lambda zs: sorted(((z["ref"], z["kind"], z["offset"]) for z in zs), key=lambda x: key(x[0]))
assert _zt(dev["numbering"]["zones"]) == _zt(zones)
zone_order = [cv(z["ref"]) for z in zones]                      # the map's own order (string-sorted refs)
assert vc["divergent_chapters"] == sorted({key(r)[0] for r in absent})
nia = vc["verses_not_in_all_three"]
assert sorted((x["ref"] for x in nia), key=key) == absent and all(x["web"] and x["rp"] and not x["sbl"] for x in nia)
assert vc["crosswalk_flags"] == [] and st["numbering"]["crosswalk_flags"] == []
assert sorted(st["numbering"]["verses_not_in_all_three"], key=key) == absent
assert st["numbering"]["identity_throughout"] is False and st["web"]["empty_verse_markers"] == []
assert dev["web_format"]["empty_marker_lines"] == 0
lastw = lambda w, c: max(key(r)[1] for r in w if key(r)[0] == c)
assert all(lastw(rp, c) == chap[c] for c in chap) and all(lastw(sbl, c) == chap[c] for c in chap)
per_sbl = Counter(key(r)[0] for r in sbl)
cdl = dev["totals"]["count_differs_from_last_verse_number"]
assert cdl["web"] == {} and cdl["rp"] == {}
assert cdl["sbl"] == {str(c): {"count": per_sbl[c], "last_verse": chap[c],
                               "missing_numbers": sorted(key(r)[1] for r in absent if key(r)[0] == c)}
                      for c in vc["divergent_chapters"]}
LC = max(chap)
LV = chap[LC]
book_last = "Mark.%d.%d" % (LC, LV)
past = "%d:%d" % (LC, LV + 1)
assert not any(key(r) > (LC, LV) for r in list(rp) + list(sbl))
ranked = sorted(chap.items(), key=lambda kv: (-kv[1], kv[0]))
longest, second = ranked[0], [c for c, n in ranked if n == ranked[1][1]]
lo = min(chap.values())
shortest = [c for c, n in chap.items() if n == lo]

rp_tok = sum(len(t.split()) for t in rp.values())
sbl_tok = sum(len(t.split()) for t in sbl.values())
assert ml.SBL_ABSENT == frozenset(key(r) for r in absent) and ml.WEB_EMPTY == frozenset()
assert tuple(ml.SPACES) == ("web", "rp", "sbl") and ml.SIGLA == SIGNS and ml.DOUBLE_BRACKETS == BRK
assert ml.TOTAL_VERSES == nv == ml.GREEK_TOTAL_VERSES and dict(ml.LAST_VERSE) == chap == dict(ml.GREEK_LAST_VERSE)
wj = sorted(ml.WJ_SPACE_VERSES)
diff = sorted((k for k in sbl if ml.skeleton(rp[k]) != ml.skeleton(sbl[k])), key=key)
assert diff == sorted(pm["rp_sbl_differences"], key=key) and len(diff) == dev["totals"]["rp_sbl_differing_verses"]
sign_v = {k for k, v in sbl.items() if set(SIGNS) & set(v)}
nsigns = sum(1 for v in sbl.values() for c in v if c in SIGNS)
assert (nsigns, len(sign_v)) == (dev["totals"]["sbl_critical_signs"]["signs"], dev["totals"]["sbl_critical_signs"]["verses"])
assert set(pm["sbl_variant_sites"]) == sign_v and not (set(absent) & sign_v)
sign_chars = Counter(c for v in sbl.values() for c in v if c in SIGNS)
assert {"U+%04X" % ord(c): n for c, n in sign_chars.items()} == st["sbl"]["apparatus_sigla_MEASURED"]["chars"]
assert st["sbl"]["apparatus_sigla_MEASURED"]["verses_carrying_any"] == len(sign_v)
rare = [c for c in SIGNS if sign_chars[c] == 1]
rare_v = sorted({k for k, v in sbl.items() if set(rare) & set(v)}, key=key)
in_span = dev["totals"]["sbl_hits_with_a_sign_inside_the_span"]["count"]

# ---- the ending and the double brackets (live in Mark) -------------------------------------------------------------
def brk_sites(w):
    out = {}
    for k, v in w.items():
        o = [i for i, c in enumerate(v) if c == BRK[0]]
        c_ = [i for i, c in enumerate(v) if c == BRK[1]]
        if o or c_:
            out[k] = {"open": o, "close": c_}
    return out


db = brk_sites(sbl)
assert db == pm["sbl_double_brackets"] == dev["totals"]["double_bracket_sites"]["sites"]
assert brk_sites(rp) == {} and not any(c in wtext for c in BRK)
db_refs = sorted(db, key=key)
n_open, n_close = sum(len(x["open"]) for x in db.values()), sum(len(x["close"]) for x in db.values())
nbrk_rpweb = sum(s.count(c) for s in (wtext, *rp.values()) for c in BRK)
assert nbrk_rpweb == 0
dbm = st["sbl"]["apparatus_sigla_MEASURED"]["double_brackets_MEASURED"]
assert (dbm["U+27E6"], dbm["U+27E7"]) == (n_open, n_close) and sorted(dbm["verses"], key=key) == db_refs
assert dbm["in_rp"] == 0
assert ml.SBL_BRACKET_VERSES == frozenset(key(r) for r in db_refs)
assert pm["tally"]["sbl_double_bracket_verses"] == len(db)
inner = [r for r in db_refs if db[r]["open"] and db[r]["close"]]
opens = [r for r in db_refs if db[r]["open"] and not db[r]["close"]]
closes = [r for r in db_refs if db[r]["close"] and not db[r]["open"]]
assert len(inner) == len(opens) == len(closes) == 1 and len(db_refs) == 3
se, lo_, hi_ = inner[0], opens[0], closes[0]
se_o, se_c = db[se]["open"][0], db[se]["close"][0]
assert len(db[se]["open"]) == len(db[se]["close"]) == 1 and se_o < se_c == len(sbl[se]) - 1
assert db[lo_]["open"] == [0] and db[hi_]["close"] == [len(sbl[hi_]) - 1] and hi_ == book_last
assert key(lo_) == (key(se)[0], key(se)[1] + 1)
ending = ["Mark.%d.%d" % (LC, v) for v in range(key(lo_)[1], LV + 1)]
assert all(r in rp and r in sbl for r in ending)
se_skel = ml.skeleton(sbl[se][se_o + 1:se_c]).split()
assert len(se_skel) >= 5 and not any(" ".join(se_skel) in ml.skeleton(v) for v in rp.values())
assert all(r in sign_v for r in db_refs)
fn_end = sorted((r for r in pm["web_footnote_verses"] if key(r) >= key(se)), key=key)
assert fn_end[:2] == [se, lo_]
end_rng = "%s-%d" % (cv(lo_), LV)
oq = [ln for ln in strat.split("\n") if ln.startswith("- Open owner questions")]
assert len(oq) == 1 and "how rows holding %s are graded" % end_rng in oq[0] \
    and "whether %s is one parent" % end_rng in oq[0] and oq[0].count("working answer") == 2
assert "ending_note" in pm and "sbl_double_brackets_note" in pm

# ---- encoding facts ------------------------------------------------------------------------------------------------
q_v = sorted((k for k, v in sbl.items() if Q037E in v), key=key)
q_n = sum(v.count(Q037E) for v in sbl.values())
assert all(ud.normalize("NFC", v) == v.replace(Q037E, ";") for v in sbl.values())
assert all(ud.normalize("NFC", v) == v for v in rp.values())
semi_rp, semi_sbl = sum(v.count(";") for v in rp.values()), sum(v.count(";") for v in sbl.values())
sk = ml.skeleton
_g = "ἀλλ%s ἐγώ"                 # alla-elided + ego
assert all(sk(_g % m) == sk(_g % "").replace(" ", "", 0) and sk(_g % m) == "αλλ εγω"
           for m in ("ʼ", "’", "᾽", "᾿", "'"))
assert sk("⟦καὶ⟧") == sk(" καὶ ").strip() or \
    sk("⟦καὶ⟧").split() == ["και"]
assert sk("καὶ⟧τί").split() == ["και", "τι"]
assert sk("καὶ⸀τί").split() == ["και", "τι"]
assert sk("τί;καὶ").split() == ["τι", "και"]
assert sk("λόγος") == "λογοσ"
assert sk("Ἰησοῦς") == "ιησουσ"

# ---- absences (fabrication list) -----------------------------------------------------------------------------------
heb = lambda s: sum(1 for c in s if "֐" <= c <= "׿" or "יִ" <= c <= "ﭏ")
for s in (wtext, *rp.values(), *sbl.values()):
    assert heb(s) == 0
assert not re.search("selah", wtext, re.I) and not any("σελα" in v.lower()
                                                       for v in list(rp.values()) + list(sbl.values()))
assert not any(c in SIGNS or c in BRK or c == Q037E or c == PIL for v in rp.values() for c in v)
assert not any(k in pm for k in ("pe_samekh", "ketiv_qere", "paseq", "puncta", "special_letters", "selah"))
assert not any(k in pm for k in ("rp_pa_alternate_verses", "rp_pa_alternate_note"))
assert min(key(r)[1] for r in rp) == 1
assert set(st["rp"]["pilcrow_verses"]) == set(pm["rp_paragraph_starts"]) | set(pm["rp_paragraph_midverse"])

t = pm["tally"]
for k_, lst in (("rp_paragraph_starts", "rp_paragraph_starts"), ("rp_paragraph_midverse", "rp_paragraph_midverse"),
                ("web_paragraph_starts", "web_paragraph_starts"), ("web_paragraph_midverse", "web_paragraph_midverse"),
                ("sbl_variant_site_verses", "sbl_variant_sites"), ("rp_sbl_difference_verses", "rp_sbl_differences"),
                ("web_footnote_verses", "web_footnote_verses"), ("sbl_absent_verses", "sbl_absent_verses"),
                ("web_empty_verse_markers", "web_empty_verse_markers"),
                ("sbl_double_bracket_verses", "sbl_double_brackets")):
    assert t[k_] == len(pm[lst]), k_
agree = len(set(pm["rp_paragraph_starts"]) & set(pm["web_paragraph_starts"]))
assert agree == t["rp_and_web_agree_on_start"]
fn = sum(line.count("[fn]") for line in web)
assert fn == sum(pm["web_footnote_verses"].values()) == st["web"]["fn_sites"]
web_mid_distinct = len(set(pm["web_paragraph_midverse"]))
rp_mid = sorted(pm["rp_paragraph_midverse"], key=key)
assert rp_mid and not (set(rp_mid) & set(pm["rp_paragraph_starts"]))
rp_mid_off = [pm["rp_paragraph_midverse"][r] for r in rp_mid]

# WEB line classes
cls, cont, web_keys, ch = Counter(), Counter(), [], 0
for line in web:
    m = re.match(r"===== MARK (\d+) =====$", line)
    if m:
        cls["banner"] += 1
        ch = int(m.group(1))
    elif line.startswith("[v] "):
        cls["verse"] += 1
        assert not re.match(r"\[v\] \d+ \[fn\]$", line)              # no footnote-only marker line
        web_keys.append("Mark.%d.%s" % (ch, re.match(r"\[v\] (\d+)\b", line).group(1)))
    elif line == PIL:
        cls["pil_bare"] += 1
    elif line.startswith(PIL):
        cls["pil_text"] += 1
    elif line == "":
        cls["blank"] += 1
    elif line.startswith(" |"):
        cont[line[2:].split(" ", 1)[0]] += 1
    else:
        raise SystemExit("unclassified WEB line: %r" % line[:40])
assert sum(cls.values()) + sum(cont.values()) == len(web) and cls["banner"] == nch
assert cls["verse"] == nv == dev["web_format"]["verse_lines"] == dev["web_format"]["verses"] and web_keys == list(rp)
assert all(r in web_keys for r in ending)
cont_bytes = cls["pil_text"] + sum(cont.values())
cont_dev = dev["web_format"]["continuation_lines"]
def _carries_text(line):  # the builder's parse_web rule: strip the WEB marks in its order; text must remain
    s = line.strip()
    for mk_ in ("|q1", "|q2", "|nb", "|m", PIL):
        if s.startswith(mk_):
            s = s[len(mk_):].strip()
    return bool(s)
cont_lines = [l for l in web if l.startswith(" |") or (l.startswith(PIL) and l != PIL)]
assert len(cont_lines) == cont_bytes
cont_marker_only = [l for l in cont_lines if not _carries_text(l)]
assert all(l.startswith(" |") for l in cont_marker_only)   # every marker-only line is a poetry line
assert cont_bytes - len(cont_marker_only) == cont_dev, (cont_bytes, len(cont_marker_only), cont_dev)
apos = wtext.count(APOS)
assert apos > 0 and wtext.count("'") == 0

fam = Counter(f["family"] for f in dev["formulae"].values())
pc = dev["position_census"]
csc = dev["citation_sweep_constants"]
how = dev["how_these_are_used"]
assert not any(h.startswith("RULE:") for h in how)
nhyp = sum(1 for h in how if h.lower().startswith("hypothesis"))
assert 0 < nhyp < len(how)
sa = dev["self_assertions"]
assert sa and all(x.get("result") is True for x in sa)
pb = dev["produced_by"]
assert pb["model"] == "claude-opus-5-5"
nkey_us = sum(1 for k in dev["formulae"] if "_" in k)
pair_fams = sorted(k[:-len("_PAIRS")] for k in csc if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS"))
assert all(f + "_SBL_ONLY_PAIRS" in csc for f in pair_fams)
assert csc["DEVICE_NO_ONSET"] == []
assert isinstance(dev["attribution"]["greek"], str) and dev["attribution"]["greek"] \
    and isinstance(dev["attribution"]["english"], str) and dev["attribution"]["english"]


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
assert 'if len(sys.argv) < 2 or sys.argv[1].startswith("-"):' in suite_src
assert 'out_path.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8", newline="\\n")' in suite_src
assert "language_zones" not in members
FLAG_MEMBERS = ("web_quotes", "refs_mirror", "mark_symmetry", "universals", "register")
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
ng_doc = ast.get_docstring(ast.parse(ng_src))
ng_gate = int(re.search(r"^GATE = (\d+)$", ng_src, re.M).group(1))
assert re.search(r"^TOP_LEVEL_KEYS = \(\)", ng_src, re.M)
_tl = re.search(r"plus the top-level keys\s+([a-z_,\s]+?)\)", ng_doc)
tl_names = [x.strip() for x in _tl.group(1).split(",")]
assert len(tl_names) == 4 and not any(x in dev for x in tl_names)
assert "attribution.greek or attribution.english missing from" in ng_src and "def attribution_lines(inv):" in ng_src
assert 'args = [a for a in sys.argv[1:] if not a.startswith("--")]' in ng_src and "for f in args:" in ng_src
assert '"status": "GREEN" if not offenders else "RED"' in ng_src and "UNMEASURED" in ng_doc


def _assign(name, var):
    tree = ast.parse(src(name))
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(x, "id", None) == var for x in a.targets):
            return a.value
    raise SystemExit("%s.%s not found" % (name, var))


claim_fams = [ast.literal_eval(k) for k in _assign("citation_sweep.py", "DEVICE_CLAIM_RX").keys]
clean = csc["claim_arm_candidates_measured_clean"]
assert sorted(claim_fams) == sorted(clean) and all(f in pair_fams for f in claim_fams)
_og = _assign("citation_sweep.py", "OTHER_GOSPEL")
og = re.compile(ast.literal_eval(_og.args[0]))
assert og.search("Matt.24.15") and og.search("rp:Luke.1.1") and og.search("web:Matt.3.3")
assert not og.search("Matthew 24") and not og.search("Mt 24.15") and not og.search("Luke 1 1") \
    and not og.search("Mark.1.1") and not og.search("xMatt.1.1")
cs_src = src("citation_sweep.py")
assert "sys.path.insert(0, str(Path(__file__).resolve().parent))" in cs_src and "if OTHER_GOSPEL.search(ref):" in cs_src
assert "DEVICE_CLAIM_FAMILIES = tuple(DEVICE_CLAIM_RX)" in cs_src
norm_src = src("normalize_greek_in_json.py")
assert 'WITNESSES = ("Mark_rp.txt", "Mark_sbl.txt", "Mark_web_clean.txt")' in norm_src
assert 'if write and stats["fixed"]:' in norm_src and "def refused_args(args):" in norm_src
cm_src = src("check_marks.py")
assert '"status": "GREEN" if not flags else "FLAGS"' in cm_src and '"status": "RED"' not in cm_src
assert '"DB_RPWEB"' in cm_src and 'for k in pm.get("sbl_double_brackets", {}):' in cm_src
rt_src = src("check_role_tokens.py")
assert 'raise SystemExit("REFUSED: zero refs entries read (E-36)")' in rt_src and '"role_tokens_phase.json"' in rt_src
assert "REFUSED: verse_inventory numbering face is not WEB" in rt_src and "REFUSED: phase must be pre or post" in rt_src
bvs_src = src("check_brief_vs_suite.py")
assert 'REPORT = Path(__file__).resolve().parent / "brief_vs_suite.v1.json"' in bvs_src
assert 'own = EZ.resolve() in BRIEF.resolve().parents' in bvs_src and '(EZ / "AUTHOR_WAVE_BRIEF.v1.md")' in bvs_src
assert "with tempfile.TemporaryDirectory() as td:" in bvs_src and "\nif own:\n" in bvs_src
ai_src = src("check_atomic_isolation.py")
assert 'else SPBOOK / "draft_rows_combined.jsonl"' in ai_src and 'out_path = SPBOOK / "review_scope.json"' in ai_src
assert 'out_path.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8", newline="\\n")' in ai_src
ad_src = src("_adapt_tools_mark.py")
assert "py_compile.compile(str(target / name), doraise=True)" in ad_src and "dst = MARK_TOOLS / name" in ad_src
assert 'SRC_TOOLS = SP / "Rom" / "tools"' in ad_src
for _r in ("REFUSED: --stage writes to a scratch directory, never a toolkit directory",
           "REFUSED: %d unresolved residual lines", "no longer matches a fresh adaptation", "exists and differs",
           "REFUSED: %s is protected"):
    assert _r in ad_src, _r
protected = sorted(ast.literal_eval(_assign("_adapt_tools_mark.py", "PROTECTED")))
tm_src = src("_test_marks_tools_mark.py")
assert "Path(A.manifest).write_text(" in tm_src and tm_src.count("tempfile.TemporaryDirectory()") >= 2
tt_src = src("_test_tools_mark.py")
assert "TD = tempfile.TemporaryDirectory()" in tt_src and tt_src.count("Path(TD.name) /") == 3
tng_src = src("_test_ngram7_mask.py")
assert "OUT = Path(sys.argv[1])" in tng_src and "OUT.mkdir(parents=True, exist_ok=True)" in tng_src
assert "if not OUT.is_absolute() or OUT.resolve().is_relative_to(SP.resolve().parent):" in tng_src
assert tng_src.index("OUT.is_absolute()") < tng_src.index("OUT.mkdir(parents=True, exist_ok=True)")
for _f in ("lexical_layer.py", "MANIFEST.v1.json", "mark_words.v1.jsonl", "mark_lemmas.v1.jsonl"):
    assert (BK / "lexical" / _f).is_file(), _f
assert "verse and lemma write nothing" in (BK / "lexical" / "lexical_layer.py").read_text(encoding="utf-8")
assert '(OUT / "ngram7_mask_test.json")' in tng_src and 'f = OUT / ("syn_%s.jsonl" % tag)' in tng_src
pre_ng = re.search(r'TOOLS / "(ngram7\.py\.pre_[0-9a-f]{12})"', tng_src).group(1)
ml_src = src("mark_lib.py")
assert 'GREEK_TOOLS = SP.parent / "greek_substrate" / "tools"' in ml_src and 'sys.modules["greek_lib"] = mod' in ml_src
assert "quote SBLGNT with its signs, or claim skeleton" in ml_src
cap_src = src("cap_sweep.py")
assert "Any failure = RED." in cap_src
sw_src = src("sweep.py")
assert "needle = norm_english(args.web).lower()" in sw_src and "needle in norm_english(d[\"clean\"]).lower()" in sw_src
for _n in ("check_web_quotes.py", "check_universals.py"):
    assert "tempfile.TemporaryDirectory()" in src(_n), _n

# every tool here that carries a write call, read from the code (E-67); the text below states each one's write site
ALL_TOOLS = ["run_validator_suite.py", "citation_sweep.py", "normalize_greek_in_json.py", "check_marks.py",
             "check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py", "check_register.py",
             "check_role_tokens.py", "check_tiling.py", "check_placeholders.py", "check_brief_vs_suite.py",
             "ngram7.py", "_punct_boundary_sweep.py", "check_atomic_isolation.py", "sweep.py",
             "_audit_book_token_transform.py", "_test_tools_mark.py", "_test_marks_tools_mark.py",
             "_test_ngram7_mask.py", "_adapt_tools_mark.py", "_adapt_tools_mark_spec.py", "_spec_t1.py", "_spec_t3.py",
             "_spec_ngram7_mask.py", "mark_lib.py"]
WRITE_RX = re.compile(r"open\([^)]*['\"](w|a|x|wb|ab|xb|w\+)['\"]|write_text\(|write_bytes\(|json\.dump\(|"
                      r"py_compile\.compile\(|mkdir\(|shutil\.(copy|move)|os\.replace\(|os\.rename\(|\.unlink\(|"
                      r"os\.remove\(|\.write\(")
writers = sorted(n for n in ALL_TOOLS if any(WRITE_RX.search(ln) and not ln.strip().startswith("#")
                                             for ln in src(n).split("\n")))
WRITE_SITES_STATED = ["_adapt_tools_mark.py", "_test_marks_tools_mark.py", "_test_ngram7_mask.py", "_test_tools_mark.py",
                      "check_atomic_isolation.py", "check_brief_vs_suite.py", "check_universals.py",
                      "check_web_quotes.py", "normalize_greek_in_json.py", "run_validator_suite.py"]
assert writers == WRITE_SITES_STATED, writers
non_writers = [n for n in ALL_TOOLS if n not in writers]
MEMBER_TOOL = {"citation_sweep": "citation_sweep.py", "greek_normalize_dryrun": "normalize_greek_in_json.py",
               "web_quotes": "check_web_quotes.py", "refs_mirror": "check_refs_mirror.py",
               "mark_symmetry": "check_marks.py", "universals": "check_universals.py", "ngram7": "ngram7.py",
               "cap_sweep": "cap_sweep.py", "register": "check_register.py", "role_tokens": "check_role_tokens.py",
               "placeholders": "check_placeholders.py"}
assert sorted(MEMBER_TOOL) == sorted(members)
for _m, _t in MEMBER_TOOL.items():
    assert _t.split(".")[0] in suite_src, _t
OTHERS = ["check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "check_register.py", "check_tiling.py",
          "_punct_boundary_sweep.py", "_audit_book_token_transform.py"]


def _usage(n):
    d = ast.get_docstring(ast.parse(src(n))) or ""
    u = [ln.strip() for ln in d.split("\n") if ln.strip().startswith("Usage:")]
    return u[0][len("Usage:"):].strip() if u else None


def _statuses(n):
    s = src(n)
    return sorted(set(re.findall(r'"status":\s*"(\w+)"', s)) | set(re.findall(r'"(GREEN|RED|FLAGS|WARN|ERROR)"', s)))


def _refusals(n):
    return sorted(set(re.findall(r'(REFUSED: [^"\n%]*)', src(n))))


def _selfcheck_list(var):
    tree = ast.parse(src("_toolkit_selfcheck.py"))
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(x, "id", None) == var for x in a.targets):
            return ast.literal_eval(a.value)
    raise SystemExit("_toolkit_selfcheck.%s not found" % var)


pred_json, pred_tk, own_py = (_selfcheck_list(v) for v in ("PREDECESSOR_JSON", "PREDECESSOR_TOOLKITS", "OWN_PY"))

pl = []
P = pl.append
P("""# Mark shared verification toolkit (m8-mesh-r3, built Phase 0 by the orchestrator)

**USE these tools. Do NOT rebuild, copy, or re-derive any of them.** Every brief points here. Work in a
UNIQUELY-NAMED private subdirectory of YOUR OWN session scratchpad. Never write scratch into SP/Mark or at any
scratchpad root, and write no debug files anywhere under SP, including SP output directories during self-check.

Run everything with `PYTHONUTF8=1 python -B <tool> ...` from this directory. The tools print Greek, which the default
Windows console codec cannot encode, and `-B` keeps `__pycache__` out of SP.

**Mark is one of the three books OW-48 added to the campaign (Acts, Mark and Luke) from the owner's stress-first queue
(OW-32).** Its witnesses are Greek: RP primary and SBLGNT secondary (OW-31), with the WEB as the English face. Mark's
numbering is NOT identity throughout, though no verse moves: SBLGNT prints no %s. The book's ending is a witness matter,
not a numbering one: all three witnesses print %s under the same numbers, and SBLGNT encloses it, and a shorter ending
inside its %s line, in double brackets. Under OW-25 every role runs on claude-opus-5-5 and is recorded as
`grader_fallback`. That is a recorded downgrade, not an equivalence. At the end of the campaign Fable reviews each
book's least-confident chunks and the orchestrator's notes on them (OW-28). The orchestrator reads that as every row
graded low or medium_low, with its notes; that reading is INFERRED, not the owner's words.

The sections from "Book facts" through "Data files" are GENERATED by the orchestrator's script (`gen_toolkit_mark.py`)
from the Mark artifacts named beside each figure; no figure there was typed in. `_toolkit_selfcheck.py` re-checks the
pinned ones (TOOLKIT_PINS). No figure in this file comes from another book unless the text labels it as lineage.

---

## Book facts (Phase 0 verified: trust these, do not re-derive)
""" % (cvs(absent), end_rng, cv(se)))
P("**%d verses / %d chapters on the WEB and RP faces; SBLGNT prints %d** (it has no %s;"
  " `../web_greek_verse_check.json`). Longest chapter: %d (%d vv), then %s (%d). Shortest: %s (%d vv). Chapter counts"
  " are on the WEB face (`../verse_inventory.json`). In every chapter the count equals the last verse number on the WEB"
  " and RP faces; SBLGNT ends every chapter at the same verse, and in chapters %s it prints fewer verses than that"
  " number (`../mark_device_inventory.json` `totals.count_differs_from_last_verse_number`)." % (
      nv, nch, len(sbl), cvs(absent), longest[0], longest[1], " and ".join(map(str, second)), ranked[1][1],
      ", ".join(map(str, shortest)), lo, ", ".join(map(str, vc["divergent_chapters"]))))
P("")
P("## Numbering\n")
P("- **Not identity, but no verse moves** (`../web_greek_offset_map.json`: `identity_throughout` false,"
  " `ref_offset_zero_throughout` true). Its %d zones, each at offset 0: %d `absent_in_sbl` (%s) and no other kind."
  " The map's `obligation_on_consumers` requires a consumer to assert `identity_throughout` and fail closed"
  " otherwise, or to handle every zone explicitly; because `identity_throughout` is false, a consumer handles every"
  " zone explicitly. Asserting `ref_offset_zero_throughout` and failing closed if it is false is this toolkit's"
  " added rule, not the map's words. A WEB ref is"
  " the RP ref in all %d verses, and the SBLGNT ref wherever SBLGNT prints the verse; no dual is written." % (
      len(zones), zk["absent_in_sbl"], cvs(absent), nv))
P("- **%s are absent in SBLGNT, never a disagreement.** WEB and RP print them; SBLGNT does not (`../pmarks_Mark.json`"
  " `sbl_absent_verses`). A row spanning one quotes RP and discloses the SBLGNT absence; there is no `sbl:` reading to"
  " compare, and `citation_sweep.py` makes an `sbl:` ref to one RED (as a ref start, a range end, a dual cite or an"
  " `(SBL n:m)` qualifier), while a `web:` or `rp:` ref that starts or ends there with no dual cite or qualifier is a WARN"
  " (`zone_ref_warns`; a range that only passes through one is not listed); `check_marks.py` flags an SBLGNT sign claim there. Divergent chapters: %s; verses not in all"
  " three witnesses: %d, every one an SBLGNT-absent verse; crosswalk flags: %d (`../web_greek_verse_check.json`)." % (
      cvs(absent), vc["divergent_chapters"], len(nia), len(vc["crosswalk_flags"])))
P("- **Mark has no empty WEB marker and no verse after %s.** `../pmarks_Mark.json` `web_empty_verse_markers` is empty,"
  " the WEB extract carries no footnote-only `[v]` line, and `mark_lib.WEB_EMPTY` is empty. Chapter %d ends at %s in"
  " all three witnesses and nothing prints %s or later: `citation_sweep.py` makes a ref to %s RED on every face, and"
  " `check_marks.py` flags a mark claim of any type there." % (
      cv(book_last), LC, cv(book_last), past, past))
P("- **The ending is a witness matter, not a numbering one.** All three witnesses print %s-%s (%d verses) under the"
  " same numbers. SBLGNT carries %d double-bracket characters at %d verses (`../pmarks_Mark.json` `sbl_double_brackets`,"
  " code-point offsets in each SBLGNT verse text): inside its %s line a pair opens at character %d and closes at"
  " character %d, the line's last character, around the shorter ending, which has no verse number in any witness; a"
  " bracket opens at character %d of %s and closes at character %d of %s, that line's last character, around %s. RP and"
  " the WEB extract carry no double bracket, and the skeleton of the bracketed text inside SBLGNT's %s (%d words) occurs"
  " in no RP verse: RP prints no shorter ending. The WEB carries footnotes at %s and %s (`web_footnote_verses`); their"
  " text is in `../Mark_web.usfm`, which no tool here reads. `../pmarks_Mark.json` `ending_note` REPORTS how the"
  " witnesses print the ending." % (
      cv(lo_), cv(hi_), len(ending), n_open + n_close, len(db_refs), cv(se), se_o, se_c, db[lo_]["open"][0], cv(lo_),
      db[hi_]["close"][0], cv(hi_), end_rng, cv(se), len(se_skel), cv(se), cv(lo_)))
P("- **Two owner questions on the ending are open**: how rows holding %s are graded, and whether %s is one parent."
  " `../book_strategy_Mark.md` (section 7, \"Open owner questions\") carries working answers only, and the plan below"
  " carries the ending as an ordinary parent, with no working-answer label and no grading entry,"
  " while its scrutiny target says both owner questions stay open. This toolkit states no position on the ending's status." % (end_rng, end_rng))
P("- Three ref spaces, `web:`, `rp:` and `sbl:` (`mark_lib.REF`, `mark_lib.SPACES`); every ref in the Phase 0 artifacts"
  " is on the WEB face (`../pmarks_Mark.json` `numbering`).\n")
P("## Witnesses\n")
P("- **RP, primary** (OW-31): `../Mark_rp.txt`, %d lines, %d whitespace tokens in its verse texts (the `Mark.C.V` keys not"
  " counted). **SBLGNT, secondary**:"
  " `../Mark_sbl.txt`, %d lines, %d whitespace tokens in its verse texts (the keys not counted). Swete is an OT reference text and plays no part here."
  % (len(rp), rp_tok, len(sbl), sbl_tok))
P("- **RP and SBLGNT wording differ in %d verses** after the skeleton (`pmarks_Mark.json` `rp_sbl_differences`,"
  " over the %d verses both print). Where they differ, disclose both and argue from neither alone." % (len(diff), len(sbl)))
P("- **SBLGNT carries %d inline critical signs over %d verses** (%s; kept in the bytes; %s only at %s). The skeleton"
  " turns a sign into a space. A quotation that crosses a sign matches SBLGNT byte-exact only when it carries the sign;"
  " written without it, it stands only once the signs are removed, which the normalizer counts `sbl_unsigned` (not a"
  " defect) and `citation_sweep.py` accepts as `sbl_sigla_stripped`. %d device hits have a sign inside the matched span"
  " (`../mark_device_inventory.json` totals)." % (nsigns, len(sign_v), ", ".join(
      "U+%04X %d" % (ord(c), sign_chars[c]) for c in SIGNS if sign_chars[c]),
      " and ".join("U+%04X" % ord(c) for c in rare), cvs(rare_v), in_span))
P("- **SBLGNT carries %d double-bracket characters (U+27E6 %d, U+27E7 %d) at %s; RP and the WEB extract carry %d.**"
  " They are not critical signs: `mark_lib.SIGLA` excludes them and `mark_lib.DOUBLE_BRACKETS` holds them. All %d"
  " bracket verses are also critical-sign sites (`sbl_variant_sites`); the two inventories stay separate types in"
  " `check_marks.py` (SBL and DB), and neither satisfies the other's claim." % (
      n_open + n_close, n_open, n_close, cvs(db_refs), nbrk_rpweb, len(db_refs)))
P("- Hebrew-block characters in the Greek witnesses and the WEB extract: 0.\n")
P("### Fabrication classes for Mark (fabrications; RED where `citation_sweep.py` says so, FLAGS where"
  " `check_marks.py` does)\n")
P("""Every byte-level absence below (code points, words, keys and verses) was byte-swept by the generator of this file over `../Mark_rp.txt`, `../Mark_sbl.txt` and
`../Mark_web_clean.txt` (LF bytes, no CR) and `../pmarks_Mark.json`; it refuses to write the file if one fails.

- **The Hebrew-witness device layers have no site in Mark.** `../pmarks_Mark.json` carries no PE/SAMEKH, Ketiv/Qere,
  paseq, puncta, special-letter or selah key; the three extracts hold zero Hebrew code points; "selah" occurs zero
  times in the WEB and its Greek spelling zero times in either Greek witness. `check_marks.py` keeps those rule ids over
  EMPTY inventories: a positive claim of any of them is FLAGGED there, and a denial passes. `check_marks.py` reports
  only GREEN or FLAGS, and the suite runs it as `mark_symmetry`, a triage member, not a HARD one. `citation_sweep.py`'s
  Hebrew claim arms are RED on a positive claim in a ref annotation. Do not port a Hebrew-book claim shape into a Mark
  row. An Aramaic word Mark prints in Greek letters makes no Hebrew claim.
- **There is no chapter %d and no verse 0.** A `boundary_evidence_refs` entry outside the book's chapter and verse
  ranges, in any of the three spaces, is RED in `citation_sweep.py` (REFS arm).
- **SBLGNT has no %s.** An `sbl:` ref to one, or a claim that SBLGNT reads something there, is a fabrication; the
  absence is disclosed, never argued as a variant reading. An `sbl:` binding whose every verse is unprinted cannot
  bind a Greek quote.
- **%s is no verse.** No witness prints anything after %s; quote nothing from %s and cite nothing to it.
- **RP prints no shorter ending.** Its words stand only inside SBLGNT's %s line, between the double brackets; bound to
  `rp:` they reach no tier and are RED in `citation_sweep.py`. Which manuscripts, versions or fathers end the book at
  %s, carry the shorter ending, or carry other material at the ending is not derivable from any staged file: such a
  claim names witnesses outside RP and SBLGNT and is cross-tradition, prose only (`citation_sweep.py` CROSS arm).
- **Cross-tradition material is metadata, never evidence.** Papyri, majuscules and their sigla, minuscules, versions,
  fathers' citations, other critical editions (the Textus Receptus among them) and the Septuagint (Swete is
  reference-only, OW-35) may stand in prose and never in `boundary_evidence_refs` (`citation_sweep.py` CROSS arm,
  E-23, which catches only the names, sigla and numbers of its closed list; any other witness in `boundary_evidence_refs` is a review-lane duty). RP and SBLGNT are the book's own witnesses.
- **The other gospels are metadata, never evidence.** A Matthew or Luke parallel may stand in prose. A dotted
  `Matt.C.V` or `Luke.C.V` token, bare or with a `web:`, `rp:` or `sbl:` prefix, in a `boundary_evidence_refs` entry is
  RED (`citation_sweep.py` OTHER_GOSPEL arm); the same token in prose passes, and a spelled-out or abbreviated form
  (the book's name written out, or a space-separated or colon-separated reference) is not caught there: a review-lane
  duty.
- **The Old Testament wording behind a quotation is not a Mark witness.** Where Mark quotes Scripture, the Hebrew or
  Septuagint form of the source is in neither staged witness and no tool here can verify it. Quote the RP (and disclose
  the SBLGNT reading where they differ); name the source in prose only.
- **The SBLGNT apparatus is not read.** It stays local (OW-35, set B2) and no tool or brief opens it. A sign's presence
  at a verse is in `../pmarks_Mark.json` (`sbl_variant_sites`); WHICH manuscripts stand behind a sign is not derivable
  from any staged file, so a row that names them as if measured is a fabrication.
- **RP carries no critical sign, no double bracket, no U+037E and no pilcrow in its text.** A claim that the RP marks a
  variant or brackets the ending is false on the bytes. RP's paragraph marks were removed into `../pmarks_Mark.json`.
""" % (nch + 1, cvs(absent), past, cv(book_last), past, cv(se), cv(se)))
P("### Disclosure inventories (`../pmarks_Mark.json`, WEB = Greek face)\n")
P("- **RP paragraph starts: %d**, plus %d mid-verse (%s; neither is itself a start; `rp_paragraph_midverse` records"
  " the pilcrow at character %s of the RP body before pilcrow removal); **WEB paragraph starts: %d**, plus %d"
  " mid-verse entries in %d distinct verses; the two agree on %d starts. Edition paragraphing and translation"
  " formatting are tier-4 evidence and never drive a boundary (E-23)." % (
      len(pm["rp_paragraph_starts"]), len(rp_mid), cvs(rp_mid), " and ".join(map(str, rp_mid_off)),
      len(pm["web_paragraph_starts"]), len(pm["web_paragraph_midverse"]), web_mid_distinct, agree))
P("- **SBLGNT variant-site verses: %d** (`sbl_variant_sites`). A variant site is disclosed, never argued from alone."
  % len(pm["sbl_variant_sites"]))
P("- **RP/SBLGNT difference verses: %d** (`rp_sbl_differences`)." % len(pm["rp_sbl_differences"]))
P("- **SBLGNT-absent verses: %d** (%s); **WEB empty verse markers: %d** (`web_empty_verse_markers`);"
  " **SBLGNT double-bracket verses: %d** (%s, `sbl_double_brackets`)." % (
      len(absent), cvs(absent), len(empty), len(db_refs), cvs(db_refs)))
P("- **WEB footnote verses: %d**, carrying %d `[fn]` marks; %s and %s among them.\n" % (
    len(pm["web_footnote_verses"]), fn, cv(se), cv(lo_)))
P("### DEVICE SPINE (`../mark_device_inventory.json`, WEB = Greek face)\n")
P("- **%d formula keys in %d families** (%s). Each entry gives its pattern, RP and SBLGNT counts and verses, witness"
  " disagreements, positions and quotes." % (len(dev["formulae"]), len(fam),
                                            ", ".join("%s %d" % (f, n) for f, n in sorted(fam.items()))))
P("- Position census (RP / SBLGNT): %s. A sentence-start position rests on the edition's punctuation." % "; ".join(
    "%s %d / %d" % (k.replace("_", " "), pc["rp"][k], pc["sbl"][k]) for k in sorted(pc["rp"])))
P("- `citation_sweep_constants`: %d keys, %d `<FAMILY>_PAIRS` sets each with its `_SBL_ONLY_PAIRS` set;"
  " `DEVICE_NO_ONSET` has %d entries. Its claim-arm candidates measured clean are %s, the families"
  " `citation_sweep.py` arms. Reading candidates: %d. Its %d self-assertions are all recorded as holding"
  " (`result: true`, the file's own report). It was produced by `%s` on %s, grader_fallback (OW-25)." % (
      len(csc), len(pair_fams), len(csc["DEVICE_NO_ONSET"]), " and ".join(clean), len(dev["reading_candidates"]),
      len(sa), pb["execution_id"], pb["model"]))
P("- `romans_key_crosswalk` (%d keys) maps the Romans inventory's keys to Mark's, and `structure_candidates_overlay`"
  " (%d keys) lays family hits over candidate ranges; both are the inventory's own records." % (
      len(dev["romans_key_crosswalk"]), len(dev["structure_candidates_overlay"])))
P("\n**How to use the spine** (%d lines, %d of them opening as a hypothesis to test, verbatim from the file):" % (
    len(how), nhyp))
for h in how:
    P("- " + h)
P("\n---\n")
P("## Reconciled strategy (`../book_strategy_Mark.md` + `../strategy_plan_Mark.json`)\n")
P("The plan is machine-readable and checked by `../_validate_strategy_mark.py`. The tables below are generated from the"
  " plan. Where they and the plan differ, the plan is the contract. The parent count and the grading of the ending are"
  " the owner's open questions; the strategy md labels its answers to them working answers, and the plan's scrutiny target says both stay open.\n")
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
P("\n**Zone dispositions** (%d; the plan's):" % len(plan["zone_dispositions"]))
for z in sorted(plan["zone_dispositions"], key=lambda z: key(z["ref"])):
    P("- **%s** (%s). %s" % (cv(z["ref"]), z["section"], z["disposition"]))
P("\n**Calendar mentions** (`cal_no_onset`): %s Verses: %s." % (plan["cal_no_onset"]["rule"],
                                                              ", ".join(plan["cal_no_onset"]["verses_web"])))
P("\n**Lenses:** %d (%s; third lens %s)." % (plan["lens"]["count"], plan["lens"]["reason"],
                                            plan["lens"]["third_lens_kind"]))
P("\nThe plan carries %d device review items and %d zone dispositions, and queues %d questions for Fable's end review;"
  " the device inventory lists %d in its own `for_fable_end_review`.\n" % (
      len(plan["device_review_items"]), len(plan["zone_dispositions"]), len(plan["for_fable_end_review"]),
      len(dev["for_fable_end_review"])))
P("---\n")
P("## Data files (consume directly)\n")
P("| file | what it is |\n|---|---|")
P("| `../Mark_rp.txt` | RP, `Mark.C.V\\ttext`, %d lines, NFC throughout, pilcrows removed (they live in"
  " `../pmarks_Mark.json`); it carries U+003B SEMICOLON %d times and no U+037E |" % (len(rp), semi_rp))
P("| `../Mark_sbl.txt` | SBLGNT, same format, %d lines (no %s), critical signs and the double brackets kept. NFC except"
  " %d U+037E GREEK QUESTION MARK in %d verses (%s), kept byte-faithfully: NFC would rewrite each to U+003B, so never"
  " NFC-normalize this file before matching; it also carries U+003B SEMICOLON %d times |" % (
      len(sbl), cvs(absent), q_n, len(q_v), cvs(q_v), semi_sbl))
P("| `../Mark_web.usfm` | the WEB member verbatim (digest recorded in the stage report); no tool here reads it |")
P("| `../Mark_web_clean.txt` | WEB extract, %d lines. By prefix: %d `===== MARK N =====` banners, %d `[v] N` verse"
  " lines (one per verse; no footnote-only marker line), `¶` paragraph lines (%d bare and %d carrying text),"
  " continuation lines that open with a space and a vertical bar (%s), and %d blank lines. The classes sum to the line"
  " count. `[fn]` marks %d note sites. Apostrophes are U+2019 (%d of them; no U+0027). The device inventory's"
  " `web_format.continuation_lines` records %d; the bytes carry %d continuation lines (%d `¶` lines with text and %d"
  " poetry lines); %d of the poetry lines hold only their marker, so the inventory's %d counts the continuation"
  " lines that carry text and agrees with the bytes |" % (
      len(web), cls["banner"], cls["verse"], cls["pil_bare"], cls["pil_text"],
      "; ".join("%s %d" % (k, n) for k, n in sorted(cont.items())), cls["blank"], fn, apos, cont_dev, cont_bytes,
      cls["pil_text"], sum(cont.values()), len(cont_marker_only), cont_dev))
P("| `../mark_device_inventory.json` | the device spine above, with verse lists and the citation-sweep constants |")
P("| `../mark_stage_report.json` | source paths and digests and the staging counts |")
P("| `../pmarks_Mark.json` | paragraphing, SBLGNT variant sites, RP/SBLGNT differences, the SBLGNT absences, the"
  " double brackets and the ending note, the (empty) WEB marker list, WEB footnotes, tally |")
P("| `../strategy_plan_Mark.json` | the machine-readable strategy plan, checked by `../_validate_strategy_mark.py` |")
P("| `../verse_inventory.json` | per-chapter WEB counts, total %d (WEB face) |" % nv)
P("| `../web_greek_offset_map.json` | the crosswalk: %d zones, all at offset 0, listed in the map's own order (%s) |"
  % (len(zones), ", ".join(zone_order)))
P("| `../web_greek_verse_check.json` | per-chapter counts in all three witnesses; divergent = %s |"
  % vc["divergent_chapters"])
P("| `../book_strategy_Mark.md` | the reconciled book strategy |\n")
P("""## Staged tools (Tier-0, m8-mesh-r3)

The tools were ported from Romans' by `_adapt_tools_mark.py` (base spec `_adapt_tools_mark_spec.py`, with the extra
specs `_spec_t1.py` and `_spec_t3.py` of lanes T1 and T3 and `_spec_ngram7_mask.py` for the ngram7 masking test); the
orchestrator re-adapted `ngram7.py`, `sweep.py` and `check_atomic_isolation.py` after T1 and T3. An amendment in Phase 0
goes under E-44 and keeps its `.pre_<sha12>` copy beside the amended file; those copies are not tools and this file
describes none of them. Where this table and a tool's code differ, the code is the contract and this table is the
defect.

| tool | contract |
|---|---|
| `run_validator_suite.py rows.jsonl` | runs NMEMBERS members (MEMBERLIST) and writes `<rows>.validator_report.json` BESIDE ITS INPUT (LF), so run it only on rows in your own scratch; a missing or flag-shaped first argument writes nothing and exits 2. Any member whose status is ERROR is HARD and listed in `summary.dead_members` (K2 D1); the HARD set lives in its code, not its docstring: citation_sweep RED, ngram7 RED, cap_sweep RED or ERROR, role_tokens FLAGS or ERROR, placeholders RED, the E-01 test (the normalizer ERROR, any `defect_count`, any NFC-only `fixed` run, or any citation_sweep `nfd_degraded_count`), and any member whose status is ERROR. FLAGMEMBERS feed `triage_flags` and are flags only. `--reviews f1.json ...` adds files for the normalizer, web_quotes and universals. There is no language_zones member: Mark is Greek at every verse and every zone is at offset 0 |
| `citation_sweep.py ROWS` | ROWS is `.jsonl`, a JSON array or `{"decisions": [...]}`; it writes nothing. Arms (RED unless WARN): REFS, the grammar `(web\\|rp\\|sbl):Mark.C.V[-...]`, ranges in all three spaces, verse 0, PASTREF on every face, the `sbl:` refusal at ZABSENT (a ref start, a range end, a dual cite or an `(SBL n:m)` qualifier), the dual arithmetic and the zone-disclosure arm (a `web:` or `rp:` ref that starts or ends at one of those verses with no dual cite or qualifier is a WARN, `zone_ref_warns`; a range that only passes through one is not listed); CROSS (E-23), a closed list of cross-tradition names, sigla and numbers, which catches a claim about which witnesses end the book or carry the shorter ending only when the claim names a member of that list (a claim that names no listed witness passes); OTHER_GOSPEL, a dotted Matthew or Luke ref in `boundary_evidence_refs` (prose passes; a spelled-out form is not caught); GREEK QUOTE BINDING, byte tier required, an nfc-tier match listed as `nfd_degraded`, a sign-free SBLGNT quote listed as `sbl_sigla_stripped`, the double brackets in no Greek run (an SBLGNT quote from the ending binds at byte with or without them), the shorter ending's words bound to `rp:` RED; the Hebrew claim arms over empty site sets; the DEVICE arm, whose `_PAIRS` sets and `DEVICE_NO_ONSET` it reads at run time from `../mark_device_inventory.json`, with claim arms on NCLAIM families (CLAIMFAMS), each keyed on its closed Greek formula and its transliteration, never on an English word; and the WEB footnote quote WARN. Its docstring lists every arm; `_test_tools_mark.py` asserts them. It encodes no position on the ending's status |
| `normalize_greek_in_json.py [--write] file.json` | every Greek run in every string at any depth is looked for word-bounded in RP then SBLGNT; its tiers (an NFC-only match is HARD under E-01) are stated in its docstring. A witness file (`Mark_rp.txt`, `Mark_sbl.txt`, `Mark_web_clean.txt`) given as an argument, by name or by path, is refused (status ERROR) before anything is read. `--write` re-serialises the WHOLE input file in place whenever at least one run is `fixed` (a file with no fixed run is left untouched), so pass it only on scratch copies |
| `check_marks.py rows.jsonl [...]` | it writes nothing. RP pilcrows, WEB paragraphs, SBLGNT critical signs and SBLGNT double brackets kept apart as claim types (RP, WEB, SBL, DB); a double-bracket claim qualified by RP or WEB (DB_RPWEB) is flagged; an SBLGNT sign claim at an SBLGNT-absent verse and a mark claim of any type at PASTREF are flagged with their own notes; the RP mid-verse pilcrows are keyed at their verses (RPMID); a bracket or sign glyph touching a quoted Greek run is no claim; the Hebrew-witness arms keep their rule ids over empty inventories (see the fabrication list). Its docstring calls such a claim RED; its printed status is only GREEN or FLAGS. `--marks3d-selftest` runs its selftest |
| `check_role_tokens.py rows.jsonl [--phase pre\\|post]` | it writes nothing. Role-token face qualifiers verified against verse and span. The phase comes from `--phase`, else from `role_tokens_phase.json` in `Mark/tools` beside the tool (never beside the rows), else STRICT (post); an absent or unreadable phase file means post. It REFUSES a file with zero refs entries (E-36), which is intended, a phase other than pre or post, and a verse inventory whose numbering face is not WEB |
| `check_brief_vs_suite.py <brief>` | does the author brief carry a duty for every check the suite will measure it by? It overwrites `Mark/tools/brief_vs_suite.v1.json` whenever the brief resolves anywhere under `SP/Mark` (a lane brief in a subdirectory included, and the default brief); a brief outside `SP/Mark` writes nothing, and `--selftest` writes only to a temporary directory. Read its write sites before running it (E-67). With no argument it defaults to `Mark/AUTHOR_WAVE_BRIEF.v1.md` |
| `check_placeholders.py rows.jsonl [...]` | HARD (S1-02): RED on a match of the CWO-DAN-01 predicate (a Python %-format or str.format brace placeholder; it also matches ordinary prose in which a percent sign is followed by a space and a word beginning with s, d, r, i, f or x, such as a percentage followed by "in" or "from", and that is RED too) in any string value at any depth of any row; a placeholder of any other shape is not caught. It writes nothing |
| `ngram7.py rows.jsonl [...]` | HARD; it writes nothing. With no file argument it reads no row and prints GREEN, so always name the rows; `--gate N` moves the threshold and `--no-key-strip` turns off the key strip and, because the same split masks them, the masking of the two licence strings and the two attribution lines (fixture use only; the attribution lines are still read and a missing one still stops the member). A 7-gram of authored prose shared by NGATE or more rows is RED. It does not see prose inside curly double quotes (stripped whether or not it quotes the WEB), Greek runs, witness-prefixed `Mark.C.V` refs and ranges, `MT` or `WEB` n:m qualifiers and bare `web:`, `rp:` and `sbl:` prefixes (a bare `Mark.C.V` ref and an `RP` or `SBL` n:m qualifier are not stripped, so their letters are tokenized), the two licence strings, the inventory's two attribution lines (`attribution.greek` and `attribution.english`, read at run time; either missing or empty stops the member, fail closed), any 7-gram found verbatim in the WEB text, or the values of NSTRUCT structural keys (STRUCTKEYS, listed in `prose()`). It strips every formula key of the device inventory that contains "_" (KEYS_WITH_UNDERSCORE of the formula keys) before tokenizing; `TOP_LEVEL_KEYS` is empty, and none of the four top-level key names its docstring lists (TLNAMES) is a top-level key of `../mark_device_inventory.json` (MEASURED by the generator; its docstring still calls the empty set UNMEASURED). Its docstring still carries predecessor examples (lineage) |
| `cap_sweep.py rows.jsonl` | a row whose span is exactly one whole WEB chapter must carry confidence medium_low or low, `frontier_flag_considered` true, and a cap disclosure, which the code takes to be the chapter's verse count (as a substring) plus a cap phrase, both looked for only in `boundary_rationale`, `device_notes` and `strongest_rejected_alternative` (a disclosure in any other field is not seen, and the phrase test has no left word boundary, so "recap" counts); any failure is RED (E-02); a row with no span field is skipped. It writes nothing |
| `sweep.py --greek Q \\| --skel Q \\| --web Q [--tokens]` | it writes nothing. A book-wide occurrence sweep: `--greek` gives byte, accent-stripped and skeleton hit lists over RP (refs are RP refs, each with its WEB counterpart, the same numbers), `--skel` a skeleton substring search, `--web` a case-insensitive phrase search over the WEB, folding the query and the WEB text alike (`norm_english`, then lower case). Counts are VERSE counts unless `--tokens` is given; name the unit in any citation |
| `check_atomic_isolation.py [rows]` | writes `SP/Mark/review_scope.json` when its input resolves to `../draft_rows_combined.jsonl`, which is also its default with no argument, and otherwise `<input>.review_scope.json` beside its input; LF only |
| `mark_lib.py` | the shared library. It binds `greek_lib` from `greek_substrate/tools/greek_lib.py` by exact path, registering it as `sys.modules["greek_lib"]`, and never changes `sys.path` (2026-10-15: inserting that directory let its `citation_sweep.py` shadow a book's). It exposes `SBL_ABSENT` (the five SBLGNT-absent verses), `WEB_EMPTY` (empty), `SBL_BRACKET_VERSES` (the three bracket verses), `SIGLA` (U+2E00-U+2E05), `DOUBLE_BRACKETS` (U+27E6, U+27E7), `WJ_SPACE_VERSES` (WJVERSES: its docstring's one WEB-cleaning exception), `sbl_prints`, `web_to_greek`, `greek_to_web`, `REF` and `SPACES`. It writes nothing; never run its selftest from a lane |
| `_toolkit_selfcheck.py` | checks the Phase 0 artifacts against their bytes and one another, the zones, the ending and the double brackets, the E-65 floor, the import-shadow probe, and the TOOLKIT_PINS of this file plus the existence of every chapter:verse token it names (PASTREF is named as a non-verse and allowed; a range end written as a bare verse number, and a dotted Mark.C.V ref, are not checked); `--artifacts-only` skips the toolkit checks; `--toolkit PATH` checks another copy; `--absent-ok NAME` declares one named input unread, and the verdict lists it. It writes nothing; its import-shadow probe starts one Python subprocess in this directory |
| `gen_toolkit_mark.py OUT.md` | writes this file, create-only and LF only; it reads only the files it names and writes only OUT.md |
| `_test_tools_mark.py`, `_test_marks_tools_mark.py` | fixture tests for the T1 and T3 ports; their fixtures go only to a temporary directory. `_test_marks_tools_mark.py --manifest OUT.json` also writes OUT.json, so point it into your own scratch |
| `_test_ngram7_mask.py OUTDIR` | runs the pre-image `PRENG` (read by exact path, digest asserted) and the current `ngram7.py` side by side on synthetic rows; it refuses a relative OUTDIR or one inside `M8_fable` (exit 1, nothing created), and otherwise creates OUTDIR and writes `syn_<tag>.jsonl` files and `ngram7_mask_test.json` there, so point it into your own scratch. Its real-row checks report NOT RUN until Mark's writer parts land, never a vacuous pass |
| `_adapt_tools_mark.py --stage\\|--install DIR [--extra-spec PATH]` | `--stage DIR` writes the adapted tools and, through `py_compile`, a `__pycache__` into DIR (it refuses Mark/tools and Rom/tools as DIR); `--install DIR` writes into `Mark/tools` (it refuses on any residual, on a staged file that no longer matches a fresh adaptation, and on a destination that exists and differs; after the residual check it installs tool by tool, so a refusal on a later tool leaves the tools before it already written into `Mark/tools`). It refuses to adapt PROTECTEDLIST. The specs (`_adapt_tools_mark_spec.py`, `_spec_t1.py`, `_spec_t3.py`, `_spec_ngram7_mask.py`) are data: they write nothing |
""".replace("KEYS_WITH_UNDERSCORE", "%d" % nkey_us)
  .replace("NMEMBERS", "%d" % len(members)).replace("MEMBERLIST", ", ".join(members))
  .replace("FLAGMEMBERS", ", ".join(FLAG_MEMBERS))
  .replace("ZABSENT", cvs(absent)).replace("PASTREF", past).replace("RPMID", cvs(rp_mid))
  .replace("NCLAIM", "%d" % len(claim_fams)).replace("CLAIMFAMS", ", ".join(claim_fams))
  .replace("NGATE", "%d" % ng_gate).replace("NSTRUCT", "%d" % len(struct_keys))
  .replace("STRUCTKEYS", ", ".join("`%s`" % k for k in struct_keys))
  .replace("TLNAMES", ", ".join("`%s`" % k for k in tl_names))
  .replace("WJVERSES", ", ".join("%d:%d" % p for p in wj))
  .replace("PRENG", pre_ng).replace("PROTECTEDLIST", ", ".join("`%s`" % p for p in protected)))
P("The other tools state their checks in their own docstrings; their usage lines (from those docstrings), the status"
  " words found in their code (string literals, selftest words among them), their suite member names and their"
  " refusals, all read from their code:\n")
P("| tool | usage | status words | suite member | refusals |\n|---|---|---|---|---|")
for n in OTHERS:
    mem = [m for m, tl in MEMBER_TOOL.items() if tl == n]
    P("| `%s` | %s | %s | %s | %s |" % (
        n, ("`%s`" % _usage(n).replace("|", "\\|")) if _usage(n) else "its docstring carries no usage line",
        ", ".join(_statuses(n)) or "none", ", ".join(mem) or "not a member",
        "; ".join("`%s`" % r.strip() for r in _refusals(n)) or "none"))
P("\nWrite sites (E-67), read from the code: of the %d files of the port named here (this file's generator and selfcheck are stated in the table above), %d carry a write call and every one is stated above"
  " or here: %s. `check_web_quotes.py --selftest` and `check_universals.py --selftest` write only to a temporary"
  " directory. The other %d write nothing: %s.\n" % (
      len(ALL_TOOLS), len(writers), ", ".join("`%s`" % w for w in writers), len(non_writers),
      ", ".join("`%s`" % w for w in non_writers)))
P("""## Encoding + skeleton notes (READ before quoting Greek)

- **Quote tier.** `mark_lib.py`'s docstring still says to quote SBLGNT "with its signs, or claim skeleton". That clause is superseded (lineage: Romans' K2-D10 ruling): `citation_sweep.py` requires a byte quote, lists an SBLGNT quote without its signs as `sbl_sigla_stripped`, and makes a skeleton-tier quote RED. Quote the bytes, with the signs.
- **Quote bytes, never retype.** RP is NFC throughout. SBLGNT is Q037E_STATUS. RP carries U+003B SEMICOLON SEMIRP times and
  SBLGNT SEMISBL times. **Never normalize a witness file**, and never quote an SBLGNT U+037E as a semicolon.
- **SBLGNT's critical signs and double brackets sit inside its text.** A quote across a sign either carries the sign
  or is judged `sbl_unsigned` by the normalizer; disclose the sign in the row where it matters (`check_marks.py`). The
  double brackets are not part of a Greek run, so an SBLGNT quote from the bracketed passages binds with or without
  them.
- **`mark_lib.skeleton` (greek_lib's) is a comparison key, not a quotation.** It decomposes (NFD) and drops every
  nonspacing mark (Unicode category Mn: the accents, breathings, diaeresis and iota subscript; a spacing or enclosing combining mark, Mc or Me, is kept), casefolds, folds final sigma, deletes the elision marks (U+02BC, U+2019, U+1FBD, U+1FBF and the ASCII
  apostrophe: they become nothing, not a space), and turns all other punctuation, symbols and separators (U+037E, the
  critical signs and the double brackets among them) into spaces; the generator of this file asserted each of these on
  test strings. Use it to compare RP with SBLGNT; never write its output into a row.
- **`greek_lib.py` is READ ONLY: never run it.** Import what you need through `mark_lib`.
- **The original-language layer is installed at `SP/Mark/lexical` (owner directive OW-45).** Its `verse` and `lemma`
  commands only print: each word's lemma, parsing, gloss and occurrences, with a tier beside each. A parsing copied
  from it is REPORTED, with `lexical_layer.py` named. A grammatical claim (case, tense, mood) of the author's own is
  a reading (INFERRED), not a measured fact of these files; say so where it carries a boundary. Never run the
  layer's `build` or `--selftest`.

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
- **E-65**: no figure of another book in a Mark artifact. The floor below reads earlier books only; the books
  running beside Mark (Revelation, Hebrews, Matthew, Acts, Luke) are not among its sources, so their figures are a
  review-lane duty. `_toolkit_selfcheck.py` runs a FLOOR for it, not a
  proof. Under the E-19 exact-path law it reads no directory: it takes the integer values of three or more digits in
  the predecessor JSON files it names by exact path (NPREDJSON named: PREDJSONLIST) and in the generated sections of
  the predecessor toolkits it names (NPREDTK: PREDTKLIST; a code point written U+XXXX there is set aside), less every integer value in the Mark top-level JSON files
  it names, and searches for them in the string values of those Mark JSON files, the Python string constants of the
  NOWNPY Mark Python files it names, and this file (not under `--artifacts-only`). A named predecessor file that
  cannot be read fails the floor unless the run declares it with `--absent-ok`, and the verdict lists every such
  declaration. It cannot see a number of one or two digits, a number that is also an integer anywhere in a named
  Mark JSON file, a non-integer, a predecessor figure in a file it does not name, a Mark file it does not name, a
  Python comment or integer literal, a number in a JSON key, a number followed directly by a comma or preceded by a
  period, colon or comma, digits joined by a comma with no space (read as one thousands figure), or a number written
  as chapter:verse or joined to a letter, a number written in words, a predecessor figure that stands only in a string value or a key of a named predecessor JSON file (only its integer values are collected), any occurrence of a number in a string (a whole JSON string value or a whole Python string constant, a module docstring included) when an E65_EXEMPT entry names that file by base name and that number and its context text stands anywhere in that same string, any constant assigned at top level to E65_EXEMPT, PREDECESSOR_JSON or PREDECESSOR_TOOLKITS in a named Python file, or the old side of an adapter-spec SUBS entry. Every other case stays a review-lane duty. Tool thresholds, window sizes and
  ruling counts in this file, and the exit codes, n-gram lengths, row and digit thresholds and counts of a tool's
  own named files it states, are code constants or rulings of the named tools, not book figures, so E-65 does not reach them.
- **E-67**: read a tool's write sites before smoke-running it in SP. Run tools on foreign inputs only from scratch
  copies, and re-run every gate that scans a directory after placing a file into it.
- **E-73**: digests are taken on LF bytes; a file written with CR bytes is a defect, not a variant.
- **Absence must be proven, not assumed.** Every byte-level absence in the fabrication list above was byte-swept; its statements about tools and unstaged sources are tool contracts or rulings, not sweeps. If you need a
  new absence claim, sweep for it and cite the sweep.
""".replace("Q037E_STATUS", ("NFC except U+037E GREEK QUESTION MARK, which it keeps byte-faithfully in %d verses (%s);"
                             " NFC would map it to U+003B" % (len(q_v), cvs(q_v))) if q_n else "NFC throughout")
  .replace("SEMIRP", "%d" % semi_rp).replace("SEMISBL", "%d" % semi_sbl)
  .replace("NPREDJSON", "%d" % len(pred_json)).replace("PREDJSONLIST", ", ".join("`%s`" % p for p in pred_json) or "none")
  .replace("NPREDTK", "%d" % len(pred_tk)).replace("PREDTKLIST", ", ".join("`%s`" % p for p in pred_tk) or "none")
  .replace("NOWNPY", "%d" % len(own_py)))

out = Path(sys.argv[1])
body = "\n".join(pl)
assert "\r" not in body
for _ph in ("NMEMBERS", "MEMBERLIST", "ZABSENT", "PASTREF", "NCLAIM", "CLAIMFAMS", "NGATE", "NSTRUCT", "STRUCTKEYS",
            "TLNAMES", "WJVERSES", "PRENG", "PROTECTEDLIST", "Q037E_STATUS", "NPREDJSON", "PREDJSONLIST", "NPREDTK",
            "PREDTKLIST", "NOWNPY", "RPMID", "KEYS_WITH_UNDERSCORE", "FLAGMEMBERS", "SEMIRP", "SEMISBL"):
    assert _ph not in body, _ph
with open(out, "xb") as f:
    f.write(body.encode("utf-8"))
print(json.dumps({"wrote": str(out), "lines": body.count("\n"), "bytes": len(body.encode("utf-8"))}))
