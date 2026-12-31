#!/usr/bin/env python3
"""Generate Matt/tools/TOOLKIT.md from the Matthew Phase 0 artifacts (ported from Rom/tools/gen_toolkit_rom.py by lane
T4, matt_p0_toolkit_t4_a1#e2, claude-opus-5-5, grader_fallback (OW-25)).

Every figure in the sections "Book facts" through "Data files" is computed here from the bytes or the JSON artifacts;
none is typed. Every absence claimed in the fabrication list is asserted here against the bytes before the file is
written. The tool facts that can be read from the tools' own code (the suite's member list and HARD terms, ngram7's
structural keys and gate, citation_sweep's claim families, check_marks' rule ids, the write-call scan, the E-65
floor's source lists) are read from that code, not typed; every other tool statement is anchored by an assertion on
the tool's source text (need() below), and greek_lib's skeleton is exercised on probe strings, not described from
memory. Any failed assertion stops the run before anything is written, and all of them are reported together.

BK, the book directory, is BOOK_DIR when that constant is set, else this file's parent's parent (this file lives in
<BK>/tools), so the orchestrator runs it unchanged in SP/Matt/tools to install. It reads only the files named below, by
exact path, and writes only its one argument. Usage: PYTHONUTF8=1 python -B gen_toolkit_matt.py OUT.md
(OUT must not exist: create-only, LF only). Non-ASCII characters in this file's code are written as escapes.
"""
import ast
import json
import re
import sys
import unicodedata as ud
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

BOOK_DIR = None                       # an absolute path to SP/Matt overrides the derived one; None = derive
BK = Path(BOOK_DIR) if BOOK_DIR else Path(__file__).resolve().parent.parent   # SP/Matt installed; the mirror's Matt staged
TOOLS = BK / "tools"
SIGNS = "⸀⸁⸂⸃⸄⸅"
BRK = "⟦⟧"
Q = ";"
PIL = "¶"
APOS = "’"
FAILS = []


def need(ok, what):
    if not ok:
        FAILS.append(what)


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


def lst(refs, last="and"):
    xs = [cv(r) for r in refs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " " + last + " " + xs[-1]


inv, vc, om, pm = j("verse_inventory.json"), j("web_greek_verse_check.json"), j("web_greek_offset_map.json"), \
    j("pmarks_Matt.json")
dev, st, plan = j("matt_device_inventory.json"), j("matt_stage_report.json"), j("strategy_plan_Matt.json")
rp, sbl = rows("Matt_rp.txt"), rows("Matt_sbl.txt")
wraw = (BK / "Matt_web_clean.txt").read_bytes()
assert b"\r" not in wraw
web = wraw.decode("utf-8").split("\n")
web = web[:-1] if web and web[-1] == "" else web
wtext = "\n".join(web)

# ---- measured facts, each asserted where the text below states it ------------------------------------------------
chap = {int(c): n for c, n in inv["chapters"].items()}
nv, nch = inv["total_verses"], len(chap)
assert inv["numbering_face"] == "WEB" and dev["numbering_face"] == "WEB"
absent = pm["sbl_absent_verses"]
empty = pm["web_empty_verse_markers"]
# Matthew: three separate SBLGNT-absent verses and no empty WEB marker (Romans had a run of three and one marker)
assert absent and empty == [] and list(sbl) == [k for k in rp if k not in absent]
assert len(rp) == nv and len(sbl) == nv - len(absent) and sorted(absent, key=key) == absent
assert all(key(b) != (key(a)[0], key(a)[1] + 1) for a, b in zip(absent, absent[1:]))      # no two adjacent
zones = om["zones"]
assert om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True and om["obligation_on_consumers"]
assert all(z["offset"] == 0 for z in zones)
zk = Counter(z["kind"] for z in zones)
assert set(zk) == {"absent_in_sbl"} and [z["ref"] for z in zones] == absent
assert vc["divergent_chapters"] == sorted({key(r)[0] for r in absent})
nia = vc["verses_not_in_all_three"]
assert [x["ref"] for x in nia] == absent and all(x["web"] and x["rp"] and not x["sbl"] for x in nia)
assert vc["crosswalk_flags"] == []
last = lambda w, c: max(key(r)[1] for r in w if key(r)[0] == c)
nb = []                       # each absent verse is interior in SBLGNT: it prints the verse before and the verse after
for r in absent:
    c, v = key(r)
    assert "Matt.%d.%d" % (c, v - 1) in sbl and "Matt.%d.%d" % (c, v + 1) in sbl and r in rp and r not in sbl
    nb.append("chapter %d runs from %d:%d to %d:%d" % (c, c, v - 1, c, v + 1))
assert all(last(rp, c) == last(sbl, c) == chap[c] for c in chap)          # every chapter ends alike in all three
endc = max(chap)
past = "%d:%d" % (endc, chap[endc] + 1)                                     # the first number past the book's end
assert not any(key(r) == (endc, chap[endc] + 1) for r in list(rp) + list(sbl))
assert dev["totals"]["web_empty_marker"]["count"] == 0 and dev["web_format"]["empty_marker_lines"] == []
assert st["web"]["empty_verse_markers"] == [] and st["numbering"]["identity_throughout"] is False
# the 23:13 displacement, as the plan records it (the offset map is by reference and lists no zone there)
zd = {z["ref"]: z for z in plan["zone_dispositions"]}
assert [z["ref"] for z in plan["zone_dispositions"]] == absent
m_ = re.search(r"\(the (\d+):(\d+) displacement", zd[absent[-1]]["disposition"])
assert m_, "the plan's last zone disposition no longer names a displacement"
disp_ref = "Matt.%s.%s" % m_.groups()
disp = cv(disp_ref)
assert key(absent[-1]) == (key(disp_ref)[0], key(disp_ref)[1] + 1)
assert disp_ref in rp and disp_ref in sbl and disp_ref in pm["rp_sbl_differences"]
assert disp_ref not in [z["ref"] for z in zones]
need(("By content SBLGNT prints this woe under %s" % disp) in zd[absent[-1]]["disposition"], "plan: by-content clause")
disp_q = [q["question"] for q in plan["for_fable_end_review"] if ("%s displacement" % disp) in q.get("question", "")]
assert len(disp_q) == 1
ranked = sorted(chap.items(), key=lambda kv: (-kv[1], kv[0]))
assert ranked[0][1] > ranked[1][1]
longest, second = ranked[0], [c for c, n in ranked if n == ranked[1][1]]
lo = min(chap.values())
shortest = [c for c, n in chap.items() if n == lo]

rp_tok = sum(len(t.split()) for t in rp.values())
sbl_tok = sum(len(t.split()) for t in sbl.values())
_s = spec_from_file_location("matt_lib", TOOLS / "matt_lib.py")
ml = module_from_spec(_s)
_s.loader.exec_module(ml)
assert ml.SBL_ABSENT == frozenset(key(r) for r in absent) and ml.WEB_EMPTY == frozenset()
assert tuple(ml.SPACES) == ("web", "rp", "sbl") and ml.DOUBLE_BRACKETS == BRK and ml.SIGLA == SIGNS
assert all(ml.sbl_prints(*key(r)) for r in sbl) and not any(ml.sbl_prints(*key(r)) for r in absent)
diff = sorted((k for k in sbl if ml.skeleton(rp[k]) != ml.skeleton(sbl[k])), key=key)
assert diff == sorted(pm["rp_sbl_differences"], key=key) and len(diff) == dev["totals"]["rp_sbl_differing_verses"]
sign_v = {k for k, v in sbl.items() if set(SIGNS) & set(v)}
nsigns = sum(1 for v in sbl.values() for c in v if c in SIGNS)
assert (nsigns, len(sign_v)) == (dev["totals"]["sbl_critical_signs"]["signs"], dev["totals"]["sbl_critical_signs"]["verses"])
assert set(pm["sbl_variant_sites"]) == sign_v and not (set(absent) & sign_v)
sign_chars = Counter(c for v in sbl.values() for c in v if c in SIGNS)
need({"U+%04X" % ord(c): n for c, n in sign_chars.items()} == st["sbl"]["apparatus_sigla_MEASURED"]["chars"],
     "stage report sign chars")
in_span = dev["totals"]["sbl_hits_with_a_sign_inside_the_span"]["count"]
q_v = sorted((k for k, v in sbl.items() if Q in v), key=key)
q_n = sum(v.count(Q) for v in sbl.values())
assert all(ud.normalize("NFC", v) == v.replace(Q, ";") for v in sbl.values())
assert all(ud.normalize("NFC", v) == v for v in rp.values())
nbrk = sum(s.count(c) for s in (wtext, *rp.values(), *sbl.values()) for c in BRK)
assert nbrk == 0                                   # no Matthew witness carries a double bracket

# absences (fabrication list)
heb = lambda s: sum(1 for c in s if "֐" <= c <= "׿" or "יִ" <= c <= "ﭏ")
for s in (wtext, *rp.values(), *sbl.values()):
    assert heb(s) == 0
SELA = "σελα"
assert not re.search("selah", wtext, re.I) and not any(SELA in v.lower() for v in list(rp.values()) + list(sbl.values()))
assert not any(c in SIGNS or c in BRK + Q + PIL for v in rp.values() for c in v)
assert not any(k in pm for k in ("pe_samekh", "ketiv_qere", "paseq", "puncta", "special_letters", "selah"))
assert not any(k in pm for k in ("rp_pa_alternate_verses", "rp_pa_alternate_note", "doxology_note"))
assert max(chap) == nch and min(key(r)[1] for r in rp) == 1
assert all(chap[c] == max(key(r)[1] for r in rp if key(r)[0] == c) for c in chap)
assert set(st["rp"]["pilcrow_verses"]) == set(pm["rp_paragraph_starts"]) | set(pm["rp_paragraph_midverse"])

t = pm["tally"]
for k_, lst_ in (("rp_paragraph_starts", "rp_paragraph_starts"), ("rp_paragraph_midverse", "rp_paragraph_midverse"),
                 ("web_paragraph_starts", "web_paragraph_starts"), ("web_paragraph_midverse", "web_paragraph_midverse"),
                 ("sbl_variant_site_verses", "sbl_variant_sites"), ("rp_sbl_difference_verses", "rp_sbl_differences"),
                 ("web_footnote_verses", "web_footnote_verses"), ("sbl_absent_verses", "sbl_absent_verses"),
                 ("web_empty_verse_markers", "web_empty_verse_markers")):
    assert t[k_] == len(pm[lst_]), k_
agree = len(set(pm["rp_paragraph_starts"]) & set(pm["web_paragraph_starts"]))
assert agree == t["rp_and_web_agree_on_start"]
fn = sum(line.count("[fn]") for line in web)
assert fn == sum(pm["web_footnote_verses"].values()) == st["web"]["fn_sites"]
assert all(r in rp for r in pm["web_footnote_verses"])            # every footnote verse is a verse of the book
web_mid_distinct = len(set(pm["web_paragraph_midverse"]))
rp_mid = pm["rp_paragraph_midverse"]                               # Matthew: {ref: character offset}
assert isinstance(rp_mid, dict) and len(rp_mid) == 1
assert all(r in rp and 0 < off <= len(rp[r]) + 2 and r not in pm["rp_paragraph_starts"] for r, off in rp_mid.items())
need("character offset in the RP body before pilcrow removal" in pm["rp_paragraph_midverse_note"], "pmarks mid-verse note")
rp_mid_ref = next(iter(rp_mid))
rp_mid_prev = "Matt.%d.%d" % (key(rp_mid_ref)[0], key(rp_mid_ref)[1] - 1)
assert rp_mid_prev in rp

# WEB line classes
cls, cont, web_keys = Counter(), Counter(), []
ch = 0
for line in web:
    m = re.match(r"===== MATTHEW (\d+) =====$", line)
    if m:
        cls["banner"] += 1
        ch = int(m.group(1))
    elif line.startswith("[v] "):
        cls["verse"] += 1
        assert not re.match(r"\[v\] \d+ \[fn\]$", line), "an empty WEB verse marker: %r" % line
        web_keys.append("Matt.%d.%s" % (ch, line.split()[1]))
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
assert web_keys == list(rp) and cls["verse"] == nv == dev["web_format"]["verse_lines"]
wf = dev["web_format"]
assert (wf["paragraph_lines"], wf["midverse_paragraph_lines"], wf["chapter_banners"]) == (cls["pil_bare"], cls["pil_text"], nch)
assert wf["continuation_lines"] == sum(cont.values()) + cls["pil_text"]
assert cls["pil_text"] == len(pm["web_paragraph_midverse"]) and cls["pil_bare"] == len(pm["web_paragraph_starts"])
apos = wtext.count(APOS)
assert apos > 0 and wtext.count("'") == 0
need("Matt_web.usfm" in st["outputs"], "stage report lists Matt_web.usfm")

# device spine
fam = Counter(f["family"] for f in dev["formulae"].values())
dt = dev["totals"]
assert dt["formulae"] == len(dev["formulae"]) == dt["matthew_formulae"] + dt["rom_controls"]
assert dt["rom_controls"] == fam["rom_control"]
f_common = sorted(set.intersection(*(set(f) for f in dev["formulae"].values())))
pc = dev["position_census"]
csc = dev["citation_sweep_constants"]
how = dev["how_these_are_used"]
assert not any(h.startswith("RULE:") or h.lower().startswith("hypothesis") for h in how)
sa = dev["self_assertions"]
assert all(x.get("result") is True for x in sa)
pb = dev["produced_by"]
assert pb["model"] == "claude-opus-5-5" and pb["grader_role"] == "grader_fallback (OW-25)"
assert "rom_key_crosswalk" in dev and "john_family_comparison" in dev and "john_key_crosswalk" not in dev
nkey_us = sum(1 for k in dev["formulae"] if "_" in k)
pair_fams = sorted(k[:-len("_PAIRS")] for k in csc if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS"))
assert all(f + "_SBL_ONLY_PAIRS" in csc for f in pair_fams)
assert csc["DEVICE_NO_ONSET"] == []

# greek_lib's skeleton, exercised through matt_lib on probe strings (the encoding notes state these behaviours)
sk = ml.skeleton
need(sk("Ἀ") == "α", "skeleton: decompose, drop marks, casefold")
need(sk("λογος") == "λογοσ", "skeleton: final sigma folded")
for e in ("ʼ", "’", "᾽", "᾿", "'"):
    need(sk("δ" + e + "α") == "δα", "skeleton deletes elision mark U+%04X" % ord(e))
for p_ in (Q, ",", ".", "·") + tuple(SIGNS):
    need(sk("α" + p_ + "β") == "α β", "skeleton spaces U+%04X" % ord(p_))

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
need(all(h in suite_src for h in HARD_TERMS), "suite HARD terms")
need('.with_suffix(Path(rows).suffix + ".validator_report.json")' in suite_src, "suite report path")
need('encoding="utf-8", newline="\\n")' in suite_src, "suite report written LF only")
need('if len(sys.argv) < 2 or sys.argv[1].startswith("-"):' in suite_src and "return 2\n" in suite_src
     and "return 1 if hard_red else 0" in suite_src, "suite usage refusal and exit codes")
need(re.search(r'if __name__ == "__main__":\s*\n\s*(?:sys\.exit|raise SystemExit)\(main\(\)\)', suite_src), "suite exit")
need('extra = sys.argv[sys.argv.index("--reviews") + 1:]' in suite_src, "suite --reviews")
assert "language_zones" not in members
FLAG_MEMBERS = ("web_quotes", "refs_mirror", "mark_symmetry", "universals", "register")
need(re.search(r'for k in \("web_quotes", "refs_mirror", "mark_symmetry",\s+"universals", "register"\)\)', suite_src),
     "suite flag members")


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
need(re.search(r"^TOP_LEVEL_KEYS = \(\)", ng_src, re.M), "ngram7 TOP_LEVEL_KEYS empty")
need('keys = [k for k in inv["formulae"] if "_" in k]' in ng_src, "ngram7 key strip")
need('INVENTORY = Path(__file__).resolve().parent.parent / "matt_device_inventory.json"' in ng_src, "ngram7 inventory")
need('"--dump-grams" in sys.argv' in ng_src and '"--full-ids" in sys.argv' in ng_src, "ngram7 options")
need('def attribution_lines(inv):' in ng_src and 'ngram7: attribution.greek or attribution.english missing' in ng_src
     and 'for s in attribution_lines(inv)) + "|"' in ng_src, "ngram7 attribution-line mask (Rom V1, orchestrator patch at install)")
need('for k in ("web_quotes", "refs_mirror", "mark_symmetry",' in src("run_validator_suite.py")
     and 'refs_mirror prints a worklist and no flag_count' in src("run_validator_suite.py")
     and 'def worklists_of(report: dict) -> dict:' in src("run_validator_suite.py"),
     "suite: refs_mirror adds no flag_count to triage_flags (K2-D1, orchestrator reconcile)")
need(r'|\b23[:.]14\s+(?:\w+\s+){0,3}?(?:before|preceding|ahead\s+of)\s+(?:Matt\.?\s*)?23[:.]13\b' in src("citation_sweep.py"),
     "citation_sweep: the one 23:14-before-23:13 wording (K2-D4, orchestrator reconcile)")
need('LICENCE_STRINGS = ("Robinson-Pierpont Byzantine Textform (Unlicense)", "SBLGNT (CC BY 4.0)")' in ng_src, "licences")


def _assign(name, var):
    tree = ast.parse(src(name))
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(x, "id", None) == var for x in a.targets):
            return a.value
    raise SystemExit("%s.%s not found" % (name, var))


claim_fams = [ast.literal_eval(k) for k in _assign("citation_sweep.py", "DEVICE_CLAIM_RX").keys]
clean = csc["claim_arm_candidates_measured_clean"]
assert sorted(claim_fams) == sorted(clean), (claim_fams, clean)
assert all(f in pair_fams for f in claim_fams) and "WOE" in pair_fams and "WOE" not in claim_fams
cs_src = src("citation_sweep.py")
need("sys.path.insert(0, str(Path(__file__).resolve().parent))" in cs_src, "citation_sweep path insert")
need("if SYNOPTIC.search(ref):" in cs_src and "Mar[ck]an|Lu[ck]an" in cs_src, "citation_sweep SYNOPTIC arm")
need(r"23[:.]14\s+(?:\w+\s+){0,3}?(?:before|preceding|ahead\s+of)\s+(?:Matt\.?\s*)?23[:.]13" in cs_src, "CROSS order")
need("WOE has a pair" in cs_src and "never widens a claim arm" in cs_src, "citation_sweep WOE and SBL-only notes")
need("DOUBLE_AMEN" not in cs_src, "no double-amen arm")
need("accent_stripped, skeleton" in cs_src and "sbl_sigla_stripped" in cs_src and "zone_ref_warns" in cs_src, "cs tiers")
norm_src = src("normalize_greek_in_json.py")
need('WITNESSES = ("Matt_rp.txt", "Matt_sbl.txt", "Matt_web_clean.txt")' in norm_src, "normalizer witnesses")
need('if write and stats["fixed"]:' in norm_src, "normalizer writes only when a run is fixed")
cm_src = src("check_marks.py")
need('"status": "GREEN" if not flags else "FLAGS"' in cm_src and '"status": "RED"' not in cm_src, "check_marks statuses")
for rx_, rule_ in (("SELAH", "selah_claim_in_jer"), ("FABRICATED_SEGS", "nonexistent_seg_claim_in_jer"),
                   ("LARGE_LETTER", "large_letter_claim_in_jer")):
    need(re.search(r'for m in %s\.finditer\(text\):\n\s+flags\.append\(\{"decision_id": did, "rule": "%s"' % (rx_, rule_),
                   cm_src), "check_marks %s flags every match" % rule_)
need("Matthew has none (small_inv is empty), so every small-letter claim flags" in cm_src, "small-letter arm")
need("The double-bracket note arm stays disabled" in cm_src, "double-bracket arm disabled")
need("W1 per keying: an RP or" in cm_src and '"--marks3d-selftest"' in cm_src, "check_marks W1 and selftest")
rule_ids = list(dict.fromkeys(re.findall(r'"rule": "([^"]+)"', cm_src)))
rt_src = src("check_role_tokens.py")
need('raise SystemExit("REFUSED: zero refs entries read (E-36)")' in rt_src and '"role_tokens_phase.json"' in rt_src
     and 'raise SystemExit("REFUSED: phase must be pre or post, got %r" % phase)' in rt_src, "role tokens")
bvs_src = src("check_brief_vs_suite.py")
need('REPORT = Path(__file__).resolve().parent / "brief_vs_suite.v1.json"' in bvs_src
     and 'own = EZ.resolve() in BRIEF.resolve().parents' in bvs_src and '(EZ / "AUTHOR_WAVE_BRIEF.v1.md")' in bvs_src
     and 'raise SystemExit("REFUSED: brief not found: %s" % BRIEF)' in bvs_src, "brief_vs_suite")
ai_src = src("check_atomic_isolation.py")
need('else SPBOOK / "draft_rows_combined.jsonl"' in ai_src and 'out_path = SPBOOK / "review_scope.json"' in ai_src
     and "STATUS: STAGED, NOT ARMED" in ai_src, "atomic isolation")
ad_src = src("_adapt_tools_matt.py")
need("py_compile.compile(str(target / name), doraise=True)" in ad_src and "dst = MATT_TOOLS / name" in ad_src
     and 'if mode == "--stage" and target.resolve() in (MATT_TOOLS, ROM_TOOLS):' in ad_src
     and 'raise SystemExit("REFUSED: %d unresolved residual lines" % len(report["residual"]))' in ad_src
     and 'raise SystemExit("REFUSED: %s exists and differs" % dst)' in ad_src, "adapter")
protected = sorted(ast.literal_eval(_assign("_adapt_tools_matt.py", "PROTECTED")))
tm_src = src("_test_marks_tools_matt.py")
need("Path(A.manifest).write_text(" in tm_src and 'ap.add_argument("--tools-dir", default=None)' in tm_src, "test_marks")
need("TD = tempfile.TemporaryDirectory()" in src("_test_tools_matt.py"), "test_tools temp dir")
ml_src = src("matt_lib.py")
need('GREEK_TOOLS = SP.parent / "greek_substrate" / "tools"' in ml_src and 'sys.modules["greek_lib"] = mod' in ml_src
     and "quote SBLGNT with its signs, or claim skeleton" in ml_src, "matt_lib binding and quote clause")
need("Any failure = RED." in src("cap_sweep.py"), "cap_sweep")
for _f in ("lexical_layer.py", "MANIFEST.v1.json", "matt_words.v1.jsonl", "matt_lemmas.v1.jsonl"):
    need((BK / "lexical" / _f).is_file(), "original-language layer file " + _f)
_lx = (BK / "lexical" / "lexical_layer.py").read_text(encoding="utf-8")
need("verse and lemma write nothing" in _lx and "K_AS_LEMMA_UNNUMBERED" in _lx, "original-language layer bullet")
sw_src = src("sweep.py")
need("needle = norm_english(args.web).lower()" in sw_src and 'if needle in norm_english(d["clean"]).lower()' in sw_src
     and 'norm_english(web[r]["clean"]).lower().count(needle) for r in hits)' in sw_src, "sweep --web fix")
need('ap.add_argument("--range", required=True, dest="rng")' in src("check_tiling.py"), "check_tiling")
need('"status": "ERROR"' in src("check_placeholders.py"), "check_placeholders usage")
au_src = src("_audit_book_token_transform.py")
need("It never writes a file." in au_src and 'SRC_TOOLS = BOOK_TOOLS.parent.parent / "Rom" / "tools"' in au_src, "audit")
need("with tempfile.TemporaryDirectory() as td:" in src("check_web_quotes.py")
     and "with tempfile.TemporaryDirectory() as d:" in src("check_universals.py"), "selftest temp dirs")
need("strategy_plan_Matt.json" in (BK / "_validate_strategy_matt.py").read_text(encoding="utf-8"), "strategy validator")
SCANNED = ("run_validator_suite.py", "citation_sweep.py", "normalize_greek_in_json.py", "check_marks.py",
           "check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py", "check_register.py",
           "check_role_tokens.py", "check_tiling.py", "check_placeholders.py", "check_brief_vs_suite.py", "ngram7.py",
           "_punct_boundary_sweep.py", "check_atomic_isolation.py", "sweep.py", "_audit_book_token_transform.py",
           "_test_tools_matt.py", "_test_marks_tools_matt.py", "_adapt_tools_matt.py", "matt_lib.py")
WRX = re.compile(r"write_text|write_bytes|open\([^)]*['\"][wxa]b?['\"]|json\.dump\(|mkdir|shutil\.|os\.replace|"
                 r"\.rename\(|py_compile|TemporaryDirectory|mkdtemp")
no_write = [n for n in SCANNED if not WRX.search(src(n))]
usfm = [n for n in SCANNED if "web.usfm" in src(n)]
need(usfm == ["check_marks.py"] and all(l.lstrip().startswith("#") for l in src("check_marks.py").split("\n")
                                         if "web.usfm" in l), "only a comment in check_marks names the usfm")


def _selfcheck_list(var):
    return ast.literal_eval(_assign("_toolkit_selfcheck.py", var))


pred_json, pred_tk, own_py = (_selfcheck_list(v) for v in ("PREDECESSOR_JSON", "PREDECESSOR_TOOLKITS", "OWN_PY"))

pl = []
P = pl.append
P("""# Matthew shared verification toolkit (m8-mesh-r3, built Phase 0 by the orchestrator)

**USE these tools. Do NOT rebuild, copy, or re-derive any of them.** Every brief points here. Work in a
UNIQUELY-NAMED private subdirectory of YOUR OWN session scratchpad. Never write scratch into SP/Matt or at any
scratchpad root, and write no debug files anywhere under SP, including SP output directories during self-check.

Run everything with `PYTHONUTF8=1 python -B <tool> ...` from this directory. The tools print Greek, which the default
Windows console codec cannot encode, and `-B` keeps `__pycache__` out of SP.
""")
P("**Matthew is one of the six books the owner's OW-36 grant covers (1 Corinthians, John, Romans, Revelation, Hebrews"
  " and Matthew).** Its witnesses are Greek: RP primary and SBLGNT secondary (OW-31), with the WEB as the English face."
  " Matthew's numbering is NOT identity throughout, though no verse moves: SBLGNT prints no %s, which WEB and RP print,"
  " and the WEB prints no empty verse marker. Under OW-25 every role runs on claude-opus-5-5 and is recorded as"
  " `grader_fallback`. That is a recorded downgrade, not an equivalence. At the end of the campaign Fable reviews each"
  " book's least-confident chunks and the orchestrator's notes on them (OW-28). The orchestrator reads that as every"
  " row graded low or medium_low, with its notes; that reading is INFERRED, not the owner's words.\n" % lst(absent, "or"))
P("""The sections from "Book facts" through "Data files" are GENERATED by the orchestrator's script (`gen_toolkit_matt.py`)
from the Matthew artifacts named beside each figure; no figure there was typed in. `_toolkit_selfcheck.py` re-checks the
pinned ones (TOOLKIT_PINS). No figure in this file comes from another book unless the text labels it as lineage.

---

## Book facts (Phase 0 verified: trust these, do not re-derive)
""")
P("**%d verses / %d chapters on the WEB and RP faces; SBLGNT prints %d** (it has no %s;"
  " `../web_greek_verse_check.json`). Longest chapter: %d (%d vv), then %s (%d). Shortest: %s (%d vv). Chapter counts"
  " are on the WEB face (`../verse_inventory.json`)." % (
      nv, nch, len(sbl), lst(absent, "or"), longest[0], longest[1], " and ".join(map(str, second)), ranked[1][1],
      ", ".join(map(str, shortest)), lo))
P("")
P("## Numbering\n")
P("- **Not identity, but no verse moves** (`../web_greek_offset_map.json`: `identity_throughout` false,"
  " `ref_offset_zero_throughout` true). Its %d zones, each at offset 0, are all `absent_in_sbl` (%s); there is no"
  " `web_empty_marker` zone. The map's `obligation_on_consumers` reads: a consumer must assert `identity_throughout` is true and fail closed otherwise, or handle every zone explicitly. `identity_throughout` is false, so a consumer handles every zone explicitly; asserting `ref_offset_zero_throughout` and failing closed if it is false is this toolkit's rule (INFERRED from the map's flags), not the map's words. A WEB"
  " ref is the RP ref in all %d verses, and the SBLGNT ref wherever SBLGNT prints the verse; no dual is written." % (
      len(zones), ", ".join(cv(r) for r in absent), nv))
P("- **%s are absent in SBLGNT, never a disagreement.** WEB and RP print each; SBLGNT does not (`../pmarks_Matt.json`"
  " `sbl_absent_verses`). They are %d separate verses, not a run: SBLGNT prints the verse before and the verse after"
  " each (its %s; measured from `../Matt_sbl.txt`). A row spanning one quotes RP and discloses the SBLGNT absence;"
  " there is no `sbl:` reading to compare, and `citation_sweep.py` makes an `sbl:` ref to one RED (as a ref start, a"
  " range end, a dual cite or an `(SBL n:m)` qualifier), while a `web:` or `rp:` ref there with no dual cite or"
  " qualifier is a WARN (`zone_ref_warns`). Divergent chapters: %s; verses not in all three witnesses: %d, all of them"
  " SBLGNT-absent verses; crosswalk flags: %d (`../web_greek_verse_check.json`)." % (
      lst(absent, "and"), len(absent), "; ".join(nb), vc["divergent_chapters"], len(nia), len(vc["crosswalk_flags"])))
P("- **WEB prints no empty verse marker in Matthew.** `../pmarks_Matt.json` `web_empty_verse_markers` is empty, the"
  " device inventory's `totals.web_empty_marker.count` is %d and its `web_format.empty_marker_lines` is empty, and no"
  " WEB verse line carries only a footnote mark. Every chapter ends at the same verse in all three witnesses, chapter %d"
  " at %d:%d. A number past a chapter's last verse (%s) or a chapter %d names no verse on any face: `citation_sweep.py`"
  " makes such a ref RED on every face, and `check_marks.py` flags a mark claim of any type there with its own"
  " note." % (dev["totals"]["web_empty_marker"]["count"], endc, endc, chap[endc], past, nch + 1))
P("- **The %s displacement (the plan's record, by content).** WEB and RP print %s and %s; SBLGNT prints %s and no %s."
  " %s is one of the RP/SBLGNT difference verses (`../pmarks_Matt.json` `rp_sbl_differences`). The plan's zone"
  " disposition for %s (printed in full below) records that by content SBLGNT prints that woe under %s, and its"
  " `for_fable_end_review` asks: \"%s\" The offset map is a map by reference: it lists no zone at %s, and no tool here"
  " re-numbers. No content alignment of these verses is measured in this file." % (
      disp, disp, cv(absent[-1]), disp, cv(absent[-1]), disp, cv(absent[-1]), disp, disp_q[0], disp))
P("- Three ref spaces, `web:`, `rp:` and `sbl:` (`matt_lib.REF`, `matt_lib.SPACES`); the Phase 0 artifacts are on the"
  " WEB face (`../verse_inventory.json` and `../matt_device_inventory.json` declare `numbering_face` WEB).\n")
P("## Witnesses\n")
P("- **RP, primary** (OW-31): `../Matt_rp.txt`, %d lines, %d whitespace tokens. **SBLGNT, secondary**:"
  " `../Matt_sbl.txt`, %d lines, %d whitespace tokens. Swete is an OT reference text and plays no part here."
  % (len(rp), rp_tok, len(sbl), sbl_tok))
P("- **RP and SBLGNT wording differ in %d verses** after the skeleton (`pmarks_Matt.json` `rp_sbl_differences`,"
  " over the %d verses both print). Where they differ, disclose both and argue from neither alone." % (len(diff), len(sbl)))
P("- **SBLGNT carries %d inline critical signs over %d verses** (%s; kept in the bytes). The skeleton turns a sign"
  " into a space. A quotation that crosses a sign matches SBLGNT byte-exact only when it carries the sign; written"
  " without it, it stands only once the signs are removed, which the normalizer counts `sbl_unsigned` (not a defect)"
  " and `citation_sweep.py` accepts as `sbl_sigla_stripped`. %d device hits have a sign inside the matched span"
  " (`../matt_device_inventory.json` totals)." % (nsigns, len(sign_v), ", ".join(
      "U+%04X %d" % (ord(c), sign_chars[c]) for c in SIGNS if sign_chars[c]), in_span))
P("- **No Matthew witness carries a double bracket**: U+27E6 and U+27E7 occur %d times over `../Matt_rp.txt`,"
  " `../Matt_sbl.txt` and `../Matt_web_clean.txt`. `matt_lib.DOUBLE_BRACKETS` still defines the pair (lineage), and"
  " `check_marks.py`'s double-bracket note arm is disabled." % nbrk)
P("- Hebrew-block characters in the Greek witnesses and the WEB extract: 0.\n")
P("### Fabrication classes for Matthew (fabrications; RED where `citation_sweep.py` says so, FLAGS where"
  " `check_marks.py` does)\n")
P("""Every byte-level absence below (code points, words, keys and verses) was byte-swept by the generator of this file over `../Matt_rp.txt`, `../Matt_sbl.txt` and
`../Matt_web_clean.txt` (LF bytes, no CR) and `../pmarks_Matt.json`; it refuses to write the file if one fails.

- **The Hebrew-witness device layers have no site in Matthew.** `../pmarks_Matt.json` carries no PE/SAMEKH, Ketiv/Qere,
  paseq, puncta, special-letter or selah key; the three extracts hold zero Hebrew code points; "selah" occurs zero
  times in the WEB and SELA zero times in either Greek witness. `check_marks.py` keeps those rule ids over EMPTY
  inventories, and a positive claim of any of them is FLAGGED there. Its docstring says a denial passes, but in its code
  the selah, fabricated-seg and large-letter arms flag every match of their patterns, a denial included, and the
  small-letter arm flags every small-letter claim because Matthew has no small-letter site (read from the code; lane
  T3 reported the same). `check_marks.py` reports only GREEN or FLAGS, and the suite runs it as `mark_symmetry`, a
  triage member, not a HARD one. `citation_sweep.py`'s Hebrew claim arms are RED on a positive claim in a ref
  annotation, and a Hebrew run inside a ref entry is RED. Do not port a Hebrew-book claim shape into a Matthew row.
- **There is no chapter NEXTCH, no verse 0 and no PASTREF.** A `boundary_evidence_refs` entry outside the book's chapter
  and verse ranges, in any of the three spaces, is RED in `citation_sweep.py` (REFS arm).
- **SBLGNT has no ZABSENTOR.** An `sbl:` ref to one, or a claim that SBLGNT reads something there, is a fabrication;
  the absence is disclosed, never argued as a variant reading. An `sbl:` binding whose every verse is unprinted cannot
  bind a Greek quote.
- **The WEB has no empty verse marker in Matthew.** A claim that the WEB carries a footnote-only marker anywhere in the
  book is false on the bytes.
- **The order of the two woes elsewhere belongs to other witnesses.** The staged WEB and RP print ZDISP and ZDNEXT in
  that order and SBLGNT prints no ZDNEXT. A claim that ZDNEXT stands before ZDISP in other witnesses may stand in prose
  only (`citation_sweep.py` CROSS arm).
- **A synoptic parallel is metadata, never evidence.** A ref to Mark or Luke (OSIS or C:V), or the words synoptic,
  Markan or Lukan, anywhere in a `boundary_evidence_refs` entry is RED (`citation_sweep.py` SYNOPTIC arm); the same
  parallel named in prose passes.
- **Cross-tradition material is metadata, never evidence.** Papyri, majuscules and their sigla, minuscules and families
  1 and 13, versions, fathers' citations and reports, other critical editions (the Textus Receptus among them), the
  Septuagint (Swete is reference-only, OW-35), later Hebrew-language Matthew texts and the tradition of a
  Semitic-language Matthew may stand in prose and never in `boundary_evidence_refs` (`citation_sweep.py` CROSS arm,
  E-23, which catches only the names, sigla and numbers of its closed list; any other witness in
  `boundary_evidence_refs` is a review-lane duty). RP and SBLGNT are the book's own witnesses.
- **The Old Testament wording behind a quotation is not a Matthew witness.** Where Matthew quotes Scripture (the
  fulfilment formulas among them), the Hebrew or Septuagint form of the source is in neither staged witness and no tool
  here can verify it. Quote the RP (and disclose the SBLGNT reading where they differ); name the source in prose only.
- **The SBLGNT apparatus is not read.** It stays local (OW-35, set B2) and no tool or brief opens it. A sign's presence
  at a verse is in `../pmarks_Matt.json` (`sbl_variant_sites`); WHICH manuscripts stand behind a sign is not derivable
  from any staged file, so a row that names them as if measured is a fabrication.
- **RP carries no critical sign, no double bracket, no U+037E and no pilcrow in its text.** A claim that the RP marks a
  variant is false on the bytes. RP's paragraph marks were removed into `../pmarks_Matt.json`.
""".replace("SELA", SELA).replace("ZABSENTOR", lst(absent, "or")))
P("### Disclosure inventories (`../pmarks_Matt.json`, WEB = Greek face)\n")
P("- **RP paragraph starts: %d**, plus %d mid-verse (%s, at character %d of its RP body before pilcrow removal,"
  " `rp_paragraph_midverse`; it is no paragraph start); **WEB paragraph starts: %d**, plus %d mid-verse entries in %d"
  " distinct verses; the two agree on %d starts. Edition paragraphing and translation formatting are tier-4 evidence"
  " and never drive a boundary (E-23)." % (
      len(pm["rp_paragraph_starts"]), len(rp_mid), cv(rp_mid_ref), rp_mid[rp_mid_ref], len(pm["web_paragraph_starts"]),
      len(pm["web_paragraph_midverse"]), web_mid_distinct, agree))
P("- **SBLGNT variant-site verses: %d** (`sbl_variant_sites`). A variant site is disclosed, never argued from alone."
  % len(pm["sbl_variant_sites"]))
P("- **RP/SBLGNT difference verses: %d** (`rp_sbl_differences`)." % len(pm["rp_sbl_differences"]))
P("- **SBLGNT-absent verses: %d** (%s); **WEB empty verse markers: %d** (`web_empty_verse_markers`)." % (
    len(absent), ", ".join(cv(r) for r in absent), len(empty)))
P("- **WEB footnote verses: %d**, carrying %d `[fn]` marks; every one is a verse of the book.\n" % (
    len(pm["web_footnote_verses"]), fn))
P("### DEVICE SPINE (`../matt_device_inventory.json`, WEB = Greek face)\n")
P("- **%d formula keys in %d families** (%s). The inventory's totals split them into %d Matthew formulae and %d Romans"
  " controls (`totals.matthew_formulae`, `totals.rom_controls`: the `rom_control` family). Every entry carries %s." % (
      len(dev["formulae"]), len(fam), ", ".join("%s %d" % (f, n) for f, n in sorted(fam.items())),
      dt["matthew_formulae"], dt["rom_controls"], ", ".join("`%s`" % k for k in f_common)))
P("- Position census (RP / SBLGNT): %s. A sentence-start position rests on the edition's punctuation." % "; ".join(
    "%s %d / %d" % (k.replace("_", " "), pc["rp"][k], pc["sbl"][k]) for k in sorted(pc["rp"])))
P("- `citation_sweep_constants`: %d keys, %d `<FAMILY>_PAIRS` sets each with its `_SBL_ONLY_PAIRS` set (%s);"
  " `DEVICE_NO_ONSET` has %d entries; `claim_arm_candidates_measured_clean` names %d families (%s), and `WOE` has pair"
  " sets but no claim arm. Reading candidates: %d. Its %d self-assertions are all recorded as holding (`result: true`,"
  " the file's own report). It was produced by `%s` on %s, %s. It also carries `rom_key_crosswalk` and"
  " `john_family_comparison`, which relate its keys and families to the Romans and John inventories: lineage, not"
  " Matthew figures." % (
      len(csc), len(pair_fams), ", ".join(pair_fams), len(csc["DEVICE_NO_ONSET"]), len(clean), ", ".join(clean),
      len(dev["reading_candidates"]), len(sa), pb["execution_id"], pb["model"], pb["grader_role"]))
P("\n**How to use the spine** (%d lines, verbatim from the file; none opens with \"RULE:\" or \"Hypothesis\"):" % len(how))
for h in how:
    P("- " + h)
P("\n---\n")
P("## Reconciled strategy (`../book_strategy_Matt.md` + `../strategy_plan_Matt.json`)\n")
P("The plan is machine-readable and checked by `../_validate_strategy_matt.py`. The tables below are generated from the"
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
P("\n**Zone dispositions** (%d; the plan's):" % len(plan["zone_dispositions"]))
for z in plan["zone_dispositions"]:
    P("- **%s** (%s). %s" % (cv(z["ref"]), z["section"], z["disposition"]))
P("\n**`cal_no_onset`** (the plan's rule, verbatim): %s Verses: %s." % (plan["cal_no_onset"]["rule"],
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
P("| `../Matt_rp.txt` | RP, `Matt.C.V\\ttext`, %d lines, NFC, pilcrows removed (they live in `../pmarks_Matt.json`);"
  " it prints %s |" % (len(rp), lst(absent, "and")))
if q_n:
    q_txt = (" NFC except %d U+037E GREEK QUESTION MARK in %d verses (%s), kept byte-faithfully: NFC would rewrite each"
             " to U+003B, so never NFC-normalize this file before matching" % (q_n, len(q_v), ", ".join(cv(r) for r in q_v)))
else:
    q_txt = " NFC throughout"
P("| `../Matt_sbl.txt` | SBLGNT, same format, %d lines (no %s), critical signs kept.%s |" % (
    len(sbl), lst(absent, "or"), q_txt))
P("| `../Matt_web.usfm` | the WEB member verbatim (digest recorded in the stage report); no tool here reads it |")
P("| `../Matt_web_clean.txt` | WEB extract, %d lines. By prefix: %d `===== MATTHEW N =====` banners, %d `[v] N` verse"
  " lines (one per verse; no empty marker), `%s` paragraph lines (%d bare and %d carrying text, the mid-verse"
  " paragraph starts), continuation lines that open with a space and a vertical bar (%s), and %d blank lines. The"
  " classes sum to the line count. `[fn]` marks %d note sites. Apostrophes are U+2019 (%d of them; no U+0027). |" % (
      len(web), cls["banner"], cls["verse"], PIL, cls["pil_bare"], cls["pil_text"],
      "; ".join("%s %d" % (k, n) for k, n in sorted(cont.items())), cls["blank"], fn, apos))
P("| `../matt_device_inventory.json` | the device spine above, with verse lists and the citation-sweep constants |")
P("| `../matt_stage_report.json` | source paths and digests and the staging counts |")
P("| `../pmarks_Matt.json` | paragraphing, SBLGNT variant sites, RP/SBLGNT differences, the SBLGNT-absent verses and"
  " their detail note, the empty list of WEB empty markers, WEB footnotes, tally |")
P("| `../strategy_plan_Matt.json` | the machine-readable strategy plan, checked by `../_validate_strategy_matt.py` |")
P("| `../verse_inventory.json` | per-chapter WEB counts, total %d (WEB face) |" % nv)
P("| `../web_greek_offset_map.json` | the crosswalk: %d zones, all at offset 0 |" % len(zones))
P("| `../web_greek_verse_check.json` | per-chapter counts in all three witnesses; divergent = %s |"
  % vc["divergent_chapters"])
P("| `../book_strategy_Matt.md` | the reconciled book strategy |\n")
P("""## Staged tools (Tier-0, m8-mesh-r3)

The tools were ported from Romans' by `_adapt_tools_matt.py` (base spec `_adapt_tools_matt_spec.py`, with the extra
specs `_adapt_tools_matt_spec_t1.py` and `_adapt_tools_matt_spec_t3.py` of lanes T1 and T3). An amendment in Phase 0
goes under E-44 and keeps its `.pre_<sha12>` copy beside the amended file. Where this table and a tool's code differ,
the code is the contract and this table is the defect.

| tool | contract |
|---|---|
| `run_validator_suite.py rows.jsonl` | runs NMEMBERS members (MEMBERLIST) and writes `<rows>.validator_report.json` BESIDE ITS INPUT, LF only, so run it only on rows in your own scratch; a missing or flag-shaped first argument prints a usage line, writes nothing and exits 2; otherwise it exits 1 when a HARD member fails, else 0. Any member whose status is ERROR is HARD and listed in `summary.dead_members` (K2 D1); the HARD set lives in its code, not its docstring: citation_sweep RED, ngram7 RED, cap_sweep RED or ERROR, role_tokens FLAGS or ERROR, placeholders RED, the E-01 test (any normalizer `defect_count`, any NFC-only `fixed` run, or any citation_sweep `nfd_degraded_count`), and any member whose status is ERROR. web_quotes, mark_symmetry, universals and register feed `triage_flags` through their `flag_count`; refs_mirror prints no `flag_count`, so it adds nothing to `triage_flags`, and its worklist count is reported beside it in `summary.worklists` (`refs_mirror`, `refs_mirror_listed`, `refs_mirror_reconciled`). All five are flags only. `--reviews f1.json ...` adds files for the normalizer, web_quotes and universals. There is no language_zones member: Matthew is Greek at every verse and every zone is at offset 0 |
| `citation_sweep.py ROWS` | ROWS is `.jsonl`, a JSON array or `{"decisions": [...]}`. Arms (RED unless WARN): REFS, the grammar `(web\\|rp\\|sbl):Matt.C.V[-...]`, ranges in all three spaces, verse 0, a verse past a chapter's end (PASTREF) or a chapter NEXTCH on any face, the `sbl:` refusal of ZABSENT, the dual arithmetic (a dual cite or qualifier naming PASTREF is RED) and the zone-disclosure arm (a `web:` or `rp:` ref at ZABSENT with no dual cite or qualifier is a WARN, `zone_ref_warns`); SYNOPTIC (created for Matthew by lane T1): a Mark or Luke ref, or the words synoptic, Markan or Lukan, anywhere in a `boundary_evidence_refs` entry is RED, and the same parallel in prose passes; CROSS (E-23), a closed list of cross-tradition names, sigla and numbers, and the claim that ZDNEXT stands before ZDISP in other witnesses, caught only when written as ZDNEXT (or 23.14) followed within three words by before, preceding or ahead of and then ZDISP (any other wording of that claim is a review-lane duty); GREEK QUOTE BINDING, byte tier required, an nfc-tier match listed as `nfd_degraded`, a sign-free SBLGNT quote listed as `sbl_sigla_stripped`, accent_stripped, skeleton and none RED; the Hebrew claim arms over empty site sets; the DEVICE arm, whose `_PAIRS` sets and `DEVICE_NO_ONSET` it reads at run time from `../matt_device_inventory.json`, with claim arms on NCLAIM families (CLAIMFAMS), each keyed on its Greek formula and its transliteration; WOE is unarmed (its pair ZDNEXT is not on the SBLGNT face), an `_SBL_ONLY_PAIRS` set never widens a claim arm, and there is no double-amen arm; and the WEB footnote quote WARN. It writes nothing. Its docstring lists every arm; `_test_tools_matt.py` asserts them |
| `normalize_greek_in_json.py [--write] file.json` | every Greek run in every string value at any depth (JSON keys are not read) is looked for word-bounded in RP then SBLGNT; its tiers (an NFC-only match is HARD under E-01) are stated in its docstring. A witness file (`Matt_rp.txt`, `Matt_sbl.txt`, `Matt_web_clean.txt`) given as an argument is refused before anything is read. `--write` re-serialises the WHOLE input file in place, LF only, whenever at least one run is `fixed` (a file with no fixed run is left untouched), so pass it only on scratch copies |
| `check_marks.py rows.jsonl [...]` | RP pilcrows, WEB paragraphs and SBLGNT critical signs kept apart as three claim types, under NRULES rule ids (RULEIDS); an SBLGNT sign claim at ZABSENT is flagged with its own note (SBLGNT does not print the verse), and a mark claim of any type naming a verse past a chapter's end (PASTREF, or a chapter NEXTCH) with its own note; the RP mid-verse pilcrow is keyed at ZRPMID, and lane T3 reports that the inherited rule W1 (an RP or WEB claim at N is met by a start at N or N+1) lets a claim at ZRPPREV be met by it, a question sent to Fable; the symmetry duty is RP only; the Hebrew-witness arms keep their rule ids over empty inventories (see the fabrication list); the double-bracket note arm is disabled. Its docstring calls a failed claim RED; its printed status is only GREEN or FLAGS. `--marks3d-selftest` runs its selftest. It writes nothing |
| `check_role_tokens.py rows.jsonl [--phase pre\\|post]` | role-token face qualifiers verified against verse and span. The phase comes from `--phase`, else from `role_tokens_phase.json` in `Matt/tools` beside the tool (never beside the rows), else STRICT (post); an absent or unreadable phase file means post, and any other phase is refused. It REFUSES a file with zero refs entries (E-36), which is intended |
| `check_brief_vs_suite.py <brief>` | does the author brief carry a duty for every check the suite will measure it by? It overwrites `Matt/tools/brief_vs_suite.v1.json` whenever the brief resolves anywhere under `SP/Matt` (a lane brief in a subdirectory included, and the default brief); a brief outside `SP/Matt` writes nothing, a missing brief is refused, and `--selftest` writes only to a temporary directory. Read its write sites before running it (E-67). With no argument it defaults to `Matt/AUTHOR_WAVE_BRIEF.v1.md` |
| `check_placeholders.py rows.jsonl [...]` | HARD (S1-02): RED on a match of the CWO-DAN-01 predicate (a Python %-format or str.format brace placeholder; it also matches ordinary prose in which a percent sign is followed by a space and a word beginning with s, d, r, i, f or x, such as a percentage followed by "in" or "from", and that is RED too) in any string value at any depth of any row; a placeholder of any other shape is not caught. With no file it prints a usage line with status ERROR; `--selftest` |
| `ngram7.py rows.jsonl [...]` | HARD: with no file argument it reads no row and prints GREEN, so always name the rows; `--gate N` moves the threshold, `--no-key-strip` turns off the key strip and, with it, the attribution-line and licence-string masks that share its pattern (fixture use only), `--dump-grams` prints every gram with its row set and `--full-ids` lists every row id per offending gram. A 7-gram of authored prose shared by NGATE or more rows is RED. It does not see prose inside curly double quotes (stripped whether or not it quotes the WEB), Greek runs, citation apparatus, the two licence strings, any 7-gram found verbatim in the WEB text, or the values of NSTRUCT structural keys (STRUCTKEYS, listed in `prose()`). It strips every formula key of `../matt_device_inventory.json` that contains "_" (KEYS_WITH_UNDERSCORE of the formula keys) before tokenizing; `TOP_LEVEL_KEYS` is empty. Before grams are built it masks the inventory's two exact attribution lines (`attribution.greek` and `attribution.english`, read at run time; exact and case-sensitive, tried first) as segment breaks, and it stops if either line is missing or empty (Romans' V1 narrowing, re-adapted for Matthew). Its docstring still carries predecessor examples (lineage) |
| `cap_sweep.py rows.jsonl` | a row whose span is exactly one whole WEB chapter must carry confidence medium_low or low, `frontier_flag_considered` true, and a cap disclosure, which the code takes to be the chapter's verse count (as a substring) plus a cap phrase, both looked for only in `boundary_rationale`, `device_notes` and `strongest_rejected_alternative` (a disclosure in any other field is not seen, and the phrase test has no left word boundary, so "recap" counts); any failure is RED (E-02); a row with no span field is skipped |
| `sweep.py` | `--greek Q` (byte, accent-stripped and skeleton hit lists over RP), `--skel Q` (skeleton only) and `--web Q`, a case-insensitive phrase search that compares `norm_english(Q).lower()` with `norm_english(clean).lower()` of each WEB verse; with `--web`, `--tokens` adds the token count over the same normalised text. It counts verses with a hit, not tokens; hit refs are RP refs annotated with their WEB counterpart (the same numbers), or WEB refs for `--web` |
| `check_tiling.py FILE --range Matt.C.V-Matt.C.V` | the decisions must tile a WEB verse range exactly: RED on a gap, an overlap, a verse outside the range or a malformed `--range`, else GREEN |
| `matt_lib.py` | the shared library. It binds `greek_lib` from `greek_substrate/tools/greek_lib.py` by exact path, registering it as `sys.modules["greek_lib"]`, and never changes `sys.path`. It exposes `SBL_ABSENT` (ZABSENT), `WEB_EMPTY` (empty), `sbl_prints`, `REF`, `SPACES` and `DOUBLE_BRACKETS` (defined; no witness carries one). Run directly, it runs its selftest |
| `_toolkit_selfcheck.py` | checks the Phase 0 artifacts against their bytes and one another, the zones and the ZDISP displacement record, the E-65 floor, the import-shadow probe, and the TOOLKIT_PINS of this file plus the existence of every chapter:verse token it names (PASTREF is named as a non-verse and allowed; a range end written as a bare verse number, and a dotted Matt.C.V ref, are not checked); `--artifacts-only` skips the toolkit checks; `--toolkit PATH` checks another copy; `--absent-ok NAME` declares one named input unread, and the verdict lists it |
| `gen_toolkit_matt.py OUT.md` | writes this file, create-only and LF only; it reads only the files it names and writes only OUT.md |
| `_test_tools_matt.py`, `_test_marks_tools_matt.py` | fixture tests for the T1 and T3 ports; their fixtures go only to a temporary directory. `_test_marks_tools_matt.py --manifest OUT.json` also writes OUT.json, so point it into your own scratch; `--tools-dir DIR` tests the tools in DIR |
| `_adapt_tools_matt.py --stage\\|--install DIR [--extra-spec PATH]` | `--stage DIR` writes the adapted tools and, through `py_compile`, a `__pycache__` into DIR (it refuses `Matt/tools` and `Rom/tools` as DIR); `--install DIR` writes into `Matt/tools` (it refuses on any residual, on a staged file that no longer matches a fresh adaptation, and on a destination that exists and differs; after the residual check it installs tool by tool, so a refusal on a later tool leaves the tools before it already written). It refuses a spec that adapts a protected file (PROTLIST) |

The other tools state their contracts in their own docstrings: `check_web_quotes.py` (WEB-quote verbatim check, the
`web_quotes` member), `check_refs_mirror.py` (every verse argued in prose must be in the row's refs, `refs_mirror`; an
`sbl:` token at ZABSENT contributes no verse), `check_universals.py` (universal claims lacking an adjacent sweep
citation, `universals`), `check_register.py` (workflow language in row prose, `register`), `_punct_boundary_sweep.py`
(E-23 FLAGS sweep of translation punctuation doing driver work), `check_atomic_isolation.py` (STAGED, NOT ARMED) and
`_audit_book_token_transform.py` (report-only: each toolkit file against its source in `Rom/tools`). Write sites
(E-67): `check_atomic_isolation.py` writes `SP/Matt/review_scope.json` when its input is `../draft_rows_combined.jsonl`,
which is also its default with no argument, and otherwise `<input>.review_scope.json` beside its input;
`check_web_quotes.py --selftest` and `check_universals.py --selftest` write only to a temporary directory. A scan of
the tools' source for write calls (write_text, write_bytes, open in a write mode, json.dump, mkdir, shutil, os.replace,
rename, py_compile, temporary directories) finds none in NOWRITE.

## Encoding + skeleton notes (READ before quoting Greek)

- **Quote tier (K2-D10 ruling, inherited).** `matt_lib.py`'s docstring still says to quote SBLGNT "with its signs, or claim skeleton". That clause is superseded: `citation_sweep.py` requires a byte quote, lists an SBLGNT quote without its signs as `sbl_sigla_stripped`, and makes a skeleton-tier quote RED. Quote the bytes, with the signs.
- **Quote bytes, never retype.** RP is NFC throughout. SBLGNT is Q037E_STATUS. **Never normalize a witness file**, and
  never quote an SBLGNT question mark as a semicolon.
- **SBLGNT's critical signs sit inside its text.** A quote across a sign either carries the sign or is judged
  `sbl_unsigned` by the normalizer; disclose the sign in the row where it matters (`check_marks.py`).
- **`matt_lib.skeleton` (greek_lib's) is a comparison key, not a quotation.** It decomposes (NFD) and drops every
  combining mark, casefolds, folds final sigma, deletes the elision marks (U+02BC, U+2019, U+1FBD, U+1FBF and the ASCII
  apostrophe: they become nothing, not a space), and turns all other punctuation, symbols and separators (U+037E and
  the critical signs among them) into spaces; this generator checks each of those on probe strings. Use it to compare
  RP with SBLGNT; never write its output into a row.
- **`greek_lib.py` is READ ONLY: never run it.** Import what you need through `matt_lib`.
- **The original-language layer is installed at `SP/Matt/lexical` (owner directive OW-45).** Its `verse` and `lemma`
  commands only print: each word's lemma, parsing, gloss and occurrences, with a tier beside each. A parsing copied
  from it is REPORTED, with `lexical_layer.py` named; an entry keyed `K_AS_LEMMA_UNNUMBERED` has REPORTED text and an
  INFERRED attachment. A grammatical claim (case, tense, mood) of the author's own is a reading (INFERRED), not a
  measured fact of these files; say so where it carries a boundary. Never run the layer's `build` or `--selftest`.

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
- **E-65**: no figure of an earlier book in a Matthew artifact. `_toolkit_selfcheck.py` runs a FLOOR for it, not a
  proof. Under the E-19 exact-path law it reads no directory: it takes the integer values of three or more digits in
  the predecessor JSON files it names by exact path (NPREDJSON named: PREDJSONLIST) and in the generated sections of
  the predecessor toolkits it names (NPREDTK: PREDTKLIST; a code point written U+XXXX there is set aside), less every integer value in the Matthew top-level JSON files
  it names, and searches for them in the string values of those Matthew JSON files, the Python string constants of the
  NOWNPY Matthew Python files it names, and this file (not under `--artifacts-only`). A named predecessor file that
  cannot be read fails the floor unless the run declares it with `--absent-ok`, and the verdict lists every such
  declaration. It cannot see a number of one or two digits, a number that is also an integer anywhere in a named
  Matthew JSON file, a non-integer, a predecessor figure in a file it does not name, a Matthew file it does not name, a
  Python comment, integer literal or bytes literal, a number in a JSON key, a number followed directly by a comma or preceded by a
  period, colon or comma, digits joined by a comma with no space (read as one thousands figure), or a number written
  as chapter:verse or joined to a letter, a number written in words, a predecessor figure that stands only in a string value or a key of a named predecessor JSON file (only its integer values are collected), a number the selfcheck's E65_EXEMPT table exempts by file, number and context (an entry exempts that number everywhere in any string constant of that file that contains its context text, a whole docstring included), any constant assigned at top level to E65_EXEMPT, PREDECESSOR_JSON or PREDECESSOR_TOOLKITS in a named Python file, or the old side of an adapter-spec SUBS entry. Every other case stays a review-lane duty. Tool thresholds, window sizes and
  ruling counts in this file are code constants or rulings, not book figures, so E-65 does not reach them.
- **E-67**: read a tool's write sites before smoke-running it in SP. Run tools on foreign inputs only from scratch
  copies, and re-run every gate that scans a directory after placing a file into it.
- **E-73**: digests are taken on LF bytes; a file written with CR bytes is a defect, not a variant.
- **Absence must be proven, not assumed.** Every byte-level absence in the fabrication list above was byte-swept; its statements about tools and unstaged sources are tool contracts or rulings, not sweeps. If you need a
  new absence claim, sweep for it and cite the sweep.
""")
SUBST = [("KEYS_WITH_UNDERSCORE", "%d" % nkey_us), ("NMEMBERS", "%d" % len(members)), ("MEMBERLIST", ", ".join(members)),
         ("FLAGMEMBERS", ", ".join(FLAG_MEMBERS)), ("ZABSENT", lst(absent, "or")), ("PASTREF", past),
         ("NEXTCH", "%d" % (nch + 1)), ("ZDNEXT", cv(absent[-1])), ("ZDISP", disp), ("NCLAIM", "%d" % len(claim_fams)),
         ("CLAIMFAMS", ", ".join(claim_fams)), ("NGATE", "%d" % ng_gate), ("NSTRUCT", "%d" % len(struct_keys)),
         ("STRUCTKEYS", ", ".join("`%s`" % k for k in struct_keys)), ("NRULES", "%d" % len(rule_ids)),
         ("RULEIDS", ", ".join(rule_ids)), ("ZRPMID", cv(rp_mid_ref)), ("ZRPPREV", cv(rp_mid_prev)),
         ("PROTLIST", ", ".join(protected)), ("NOWRITE", ", ".join("`%s`" % n for n in no_write)),
         ("Q037E_STATUS", ("NFC except U+037E GREEK QUESTION MARK, which it keeps byte-faithfully in %d verses (%s);"
                           " NFC would map it to U+003B" % (len(q_v), ", ".join(cv(r) for r in q_v))) if q_n
          else "NFC throughout"),
         ("NPREDJSON", "%d" % len(pred_json)), ("PREDJSONLIST", ", ".join("`%s`" % p for p in pred_json) or "none"),
         ("NPREDTK", "%d" % len(pred_tk)), ("PREDTKLIST", ", ".join("`%s`" % p for p in pred_tk) or "none"),
         ("NOWNPY", "%d" % len(own_py))]
art = json.dumps([plan, dev], ensure_ascii=False)
assert not [k for k, _ in SUBST if k in art], "a placeholder token occurs in an artifact string"
body = "\n".join(pl)
for k, v in SUBST:
    body = body.replace(k, v)
assert not [k for k, _ in SUBST if k in body] and "\r" not in body
if FAILS:
    raise SystemExit(json.dumps({"refused": "assertions failed; nothing written", "failed": FAILS}, ensure_ascii=False))
out = Path(sys.argv[1])
with open(out, "xb") as f:
    f.write(body.encode("utf-8"))
print(json.dumps({"wrote": str(out), "lines": body.count("\n"), "bytes": len(body.encode("utf-8"))}))
