#!/usr/bin/env python3
"""Generate Luke/tools/TOOLKIT.md from the Luke Phase 0 artifacts (ported from Rom/tools/gen_toolkit_rom.py by lane T4,
luke_p0_toolkit_t4_a1#e1, claude-opus-5-5, grader_fallback (OW-25)). The T4 brief named this file
gen_toolkit_acts.py, an orchestrator template slip; it is installed as gen_toolkit_luke.py, and the text names this file by its own name.

Every figure in the sections "Book facts" through "Data files" is computed here from the bytes or the JSON artifacts;
none is typed. Every absence claimed in the fabrication list is asserted here against the bytes before the file is
written. The tool facts that can be read from the tools' own code (the suite's member list, ngram7's structural keys
and masking, citation_sweep's claim families and cross-tradition verse list, the write-site scan, the E-65 floor's
source lists, greek_lib's skeleton behaviour) are read from that code or executed, not typed.

BK, the book directory, is the constant below, derived from this file's own location (this file lives in <BK>/tools),
so the orchestrator runs it unchanged in SP/Luke/tools to install. It reads only the files named below, by exact path,
and writes only its one argument. Usage: PYTHONUTF8=1 python -B gen_toolkit_luke.py OUT.md   (OUT must not exist;
create-only, LF only)
"""
import ast
import hashlib
import json
import re
import sys
import unicodedata as ud
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

BK = Path(__file__).resolve().parent.parent          # SP/Luke when installed; the mirror's Luke when staged
TOOLS = BK / "tools"
ME = Path(__file__).name
SIGNS = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
TOOL_FILES = ("run_validator_suite.py", "citation_sweep.py", "check_marks.py", "normalize_greek_in_json.py", "ngram7.py",
              "sweep.py", "check_atomic_isolation.py", "check_web_quotes.py", "check_refs_mirror.py",
              "check_universals.py", "cap_sweep.py", "check_register.py", "check_role_tokens.py",
              "check_placeholders.py", "check_tiling.py", "check_brief_vs_suite.py", "_punct_boundary_sweep.py",
              "_audit_book_token_transform.py", "_test_tools_luke.py", "_test_marks_tools_luke.py",
              "_test_ngram7_mask_luke.py", "_test_ngram7_tags_luke.py", "_adapt_tools_luke_spec.py",
              "_adapt_tools_luke_spec_t1.py",
              "_adapt_tools_luke_spec_t3.py", "_adapt_tools_luke_spec_mask.py", "luke_lib.py")
WRITE_RX = re.compile(r"write_text|write_bytes|\.write\(|open\([^)]*[\"'](?:w|a|x)b?[\"']|json\.dump\(|\.mkdir\(|"
                      r"os\.makedirs|os\.mkdir|shutil\.|os\.replace|\.rename\(|unlink|os\.remove|mkdtemp|"
                      r"TemporaryDirectory|py_compile|print\([^)]*file=")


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


def n_of(v):
    return v if isinstance(v, int) and not isinstance(v, bool) else len(v)


inv, vc, om, pm = j("verse_inventory.json"), j("web_greek_verse_check.json"), j("web_greek_offset_map.json"), \
    j("pmarks_Luke.json")
dev, st, plan = j("luke_device_inventory.json"), j("luke_stage_report.json"), j("strategy_plan_Luke.json")
rp, sbl = rows("Luke_rp.txt"), rows("Luke_sbl.txt")
wraw = (BK / "Luke_web_clean.txt").read_bytes()
assert b"\r" not in wraw
wall = wraw.decode("utf-8").split("\n")
web = wall[:-1] if wall and wall[-1] == "" else wall
wtext = "\n".join(web)
_s = spec_from_file_location("luke_lib", TOOLS / "luke_lib.py")
ll = module_from_spec(_s)
_s.loader.exec_module(ll)

# ---- measured facts, each asserted where the text below states it ------------------------------------------------
chap = {int(c): n for c, n in inv["chapters"].items()}
nv, nch = inv["total_verses"], len(chap)
assert inv["numbering_face"] == "WEB" and dev["numbering_face"] == "WEB" and plan["face"] == "WEB"
absent = pm["sbl_absent_verses"]
empty = pm["web_empty_verse_markers"]
assert len(absent) == 1 and len(empty) == 1          # the text names each zone as one verse
assert list(rp) == sorted(rp, key=key) and len(set(rp)) == len(rp)
assert list(sbl) == [k for k in rp if k not in absent]
assert len(rp) == nv and len(sbl) == nv - len(absent)
assert all(r not in rp and r not in sbl for r in empty)
zones = om["zones"]
assert om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True
assert all(z["offset"] == 0 for z in zones)
zk = Counter(z["kind"] for z in zones)
assert set(zk) == {"absent_in_sbl", "web_empty_marker"} and len(zones) == len(absent) + len(empty)
assert [z["ref"] for z in zones if z["kind"] == "absent_in_sbl"] == absent
assert [z["ref"] for z in zones if z["kind"] == "web_empty_marker"] == empty
assert sorted((z["ref"], z["kind"], z["offset"]) for z in dev["numbering"]["zones"]) == \
    sorted((z["ref"], z["kind"], z["offset"]) for z in zones)
assert vc["divergent_chapters"] == sorted({key(r)[0] for r in absent}) and om["per_chapter"] == vc["per_chapter"]
nia = vc["verses_not_in_all_three"]
assert [x["ref"] for x in nia] == sorted(absent + empty, key=key)
assert all(x["web"] and x["rp"] and not x["sbl"] for x in nia if x["ref"] in absent)
assert all(not (x["web"] or x["rp"] or x["sbl"]) and x.get("web_empty_marker") for x in nia if x["ref"] in empty)
assert [x["ref"] for x in vc["crosswalk_flags"]] == empty and all(x.get("web_empty_marker") for x in vc["crosswalk_flags"])
# luke_lib's explicit sets
assert ll.SBL_ABSENT == frozenset(key(r) for r in absent) and ll.WEB_EMPTY == frozenset(key(r) for r in empty)
assert ll.VERSES == ll.GREEK_VERSES == frozenset(key(r) for r in rp) and ll.TOTAL_VERSES == nv
assert frozenset(p for p in ll.GREEK_VERSES if ll.sbl_prints(*p)) == frozenset(key(r) for r in sbl)
assert tuple(ll.SPACES) == ("web", "rp", "sbl") and ll.SIGLA == SIGNS and ll.SQUARE_BRACKETS == "[]"
assert ll.DOUBLE_BRACKETS == "\u27e6\u27e7" and ll.VERSE_COUNT == chap
last = lambda w, c: max(key(r)[1] for r in w if key(r)[0] == c)          # noqa: E731
cnt = lambda w, c: sum(1 for r in w if key(r)[0] == c)                   # noqa: E731
# 17:36: the empty marker sits INSIDE chapter 17, so that chapter's count is not its last verse number
emp_ch, emp_v = key(empty[0])
assert last(rp, emp_ch) == last(sbl, emp_ch) == ll.LAST_VERSE[emp_ch] == emp_v + 1 \
    == dev["totals"]["last_verse_number_ch17"]
assert cnt(rp, emp_ch) == cnt(sbl, emp_ch) == chap[emp_ch] == ll.VERSE_COUNT[emp_ch] == emp_v
assert all("Luke.%d.%d" % (emp_ch, emp_v + d) in w for d in (-1, 1) for w in (rp, sbl))
count_ne_last = sorted(c for c in chap if ll.LAST_VERSE[c] != chap[c])
assert count_ne_last == [emp_ch]
assert all(chap[c] == cnt(rp, c) for c in chap) and max(chap) == nch and min(key(r)[1] for r in rp) == 1
# 23:17: SBLGNT's omission inside its chapter
abs_ch, abs_v = key(absent[0])
assert absent[0] in rp and absent[0] not in sbl
assert all("Luke.%d.%d" % (abs_ch, abs_v + d) in sbl for d in (-1, 1))
assert last(rp, abs_ch) == last(sbl, abs_ch) == chap[abs_ch]
sbl_abs_ch = cnt(sbl, abs_ch)
assert sbl_abs_ch == chap[abs_ch] - 1 == vc["per_chapter"][str(abs_ch)]["sbl"]
assert "luke_23_17_note" in pm and "doxology_note" not in pm
assert absent[0] in pm["web_paragraph_starts"] and absent[0] not in pm["sbl_variant_sites"]
ranked = sorted(chap.items(), key=lambda kv: (-kv[1], kv[0]))
longest, second = ranked[0], [c for c, n in ranked if n == ranked[1][1]]
lo = min(chap.values())
shortest = [c for c, n in chap.items() if n == lo]

rp_tok = sum(len(t.split()) for t in rp.values())
sbl_tok = sum(len(t.split()) for t in sbl.values())
diff = sorted((k for k in sbl if ll.skeleton(rp[k]) != ll.skeleton(sbl[k])), key=key)
assert diff == sorted(pm["rp_sbl_differences"], key=key) and len(diff) == dev["totals"]["rp_sbl_differing_verses"]
sign_v = {k for k, v in sbl.items() if set(SIGNS) & set(v)}
sign_chars = Counter(c for v in sbl.values() for c in v if c in SIGNS)
nsigns = sum(sign_chars.values())
chars = {"U+%04X" % ord(c): n for c, n in sign_chars.items()}
assert chars == dev["totals"]["sbl_critical_signs"]["chars"] == st["sbl"]["apparatus_sigla_MEASURED"]["chars"]
assert len(sign_v) == dev["totals"]["sbl_critical_signs"]["verses"] \
    == st["sbl"]["apparatus_sigla_MEASURED"]["verses_carrying_any"]
assert set(pm["sbl_variant_sites"]) == sign_v and not (set(absent) & sign_v)
fields0 = list(next(iter(dev["formulae"].values())))
assert all(list(f) == fields0 for f in dev["formulae"].values())
in_sign = sum(n_of(f["sbl_hits_with_a_critical_sign_inside"]) for f in dev["formulae"].values())
in_sq = sum(n_of(f["sbl_hits_with_a_square_bracket_inside"]) for f in dev["formulae"].values())
# SBLGNT's ASCII square brackets
sqm = st["sbl"]["apparatus_sigla_MEASURED"]["square_brackets_MEASURED"]
sqd = dev["totals"]["sbl_square_brackets"]
sq_v = sorted((k for k, v in sbl.items() if "[" in v or "]" in v), key=key)
n_open, n_close = sum(v.count("[") for v in sbl.values()), sum(v.count("]") for v in sbl.values())
sq_pairs, depth, at = [], 0, None
for k_ in sbl:
    for c_ in sbl[k_]:
        if c_ == "[":
            assert depth == 0, k_
            depth, at = 1, k_
        elif c_ == "]":
            assert depth == 1, k_
            depth = 0
            sq_pairs.append((at, k_))
assert depth == 0 and len(sq_pairs) == n_open == n_close == sqm["U+005B"] == sqm["U+005D"] == sqd["U+005B"] \
    == sqd["U+005D"]
assert sq_v == sqm["verses"] == sqd["verses"] and sqm["in_rp"] == 0
assert set(sq_v) <= sign_v
open_after = sum(v.count("\u2e02[") for v in sbl.values())
close_before = sum(v.count("]\u2e03") for v in sbl.values())
pair_lbl = ", ".join(cv(a) if a == b else "%s-%s" % (cv(a), cv(b)) for a, b in sq_pairs)
# U+037E and NFC
q_v = sorted((k for k, v in sbl.items() if "\u037e" in v), key=key)
q_n = sum(v.count("\u037e") for v in sbl.values())
assert all(ud.normalize("NFC", v) == v.replace("\u037e", ";") for v in sbl.values())
assert all(ud.normalize("NFC", v) == v for v in rp.values())
nbrk = sum(s.count(c) for s in (wtext, *rp.values(), *sbl.values()) for c in "\u27e6\u27e7")
assert nbrk == 0                                   # no Luke witness carries a double bracket
dbm = st["sbl"]["apparatus_sigla_MEASURED"]["double_brackets_MEASURED"]
assert dbm["U+27E6"] == dbm["U+27E7"] == dbm["in_rp"] == 0 and dev["totals"]["double_brackets"] == {"U+27E6": 0, "U+27E7": 0}
# absences (fabrication list)
heb = lambda s: sum(1 for c in s if "\u0590" <= c <= "\u05ff" or "\ufb1d" <= c <= "\ufb4f")   # noqa: E731
for s in (wtext, *rp.values(), *sbl.values()):
    assert heb(s) == 0
assert not re.search(r"\bselah\b", wtext, re.I)
selah_sub = sorted(set(re.findall(r"\w*selah\w*", wtext, re.I)))
assert all(w.lower() != "selah" for w in selah_sub)
assert not any("σελα" in v.lower() for v in list(rp.values()) + list(sbl.values()))
assert not any(c in SIGNS or c in "\u27e6\u27e7\u037e\u00b6[]" for v in rp.values() for c in v)
assert not any(k in pm for k in ("pe_samekh", "ketiv_qere", "paseq", "puncta", "special_letters", "selah"))
assert not any(k in pm for k in ("rp_pa_alternate_verses", "rp_pa_alternate_note"))
starts, mid = pm["rp_paragraph_starts"], pm["rp_paragraph_midverse"]
assert set(st["rp"]["pilcrow_verses"]) == set(starts) | set(mid) and len(st["rp"]["pilcrow_verses"]) == len(set(starts) | set(mid))
both = sorted(set(starts) & set(mid), key=key)
assert dev["totals"]["rp_pilcrows"] == {"verse_start": len(starts), "midverse": len(mid),
                                        "total": len(starts) + len(mid), "verses": len(set(starts) | set(mid))}
assert st["web"]["empty_verse_markers"] == empty and st["numbering"]["identity_throughout"] is False
# greek_lib's skeleton, executed (the encoding note below states exactly this)
sk = ll.skeleton
assert all(sk("δ" + m + "α") == "δα" for m in ("\u02bc", "\u2019", "\u1fbd", "\u1fbf", "'"))
assert all(sk("α" + m + "β").split() == ["α", "β"] for m in SIGNS + "\u037e;[]·,.")
assert sk("ἀγάπη") == "αγαπη" and sk("ΛΌΓΟΣ") == sk("λόγος") == "λογοσ"

t = pm["tally"]
for k_, lst in (("rp_paragraph_starts", "rp_paragraph_starts"), ("rp_paragraph_midverse", "rp_paragraph_midverse"),
                ("web_paragraph_starts", "web_paragraph_starts"), ("web_paragraph_midverse", "web_paragraph_midverse"),
                ("sbl_variant_site_verses", "sbl_variant_sites"), ("rp_sbl_difference_verses", "rp_sbl_differences"),
                ("web_footnote_verses", "web_footnote_verses"), ("sbl_absent_verses", "sbl_absent_verses"),
                ("web_empty_verse_markers", "web_empty_verse_markers")):
    assert t[k_] == len(pm[lst]), k_
agree = len(set(starts) & set(pm["web_paragraph_starts"]))
assert agree == t["rp_and_web_agree_on_start"]
fn = sum(line.count("[fn]") for line in web)
assert fn == sum(pm["web_footnote_verses"].values()) == st["web"]["fn_sites"]
assert all(r in pm["web_footnote_verses"] for r in empty)          # the empty marker is one footnote verse
fn_verses_real = [r for r in pm["web_footnote_verses"] if r not in empty]
web_mid_distinct = len(set(pm["web_paragraph_midverse"]))
rp_mid = sorted(mid, key=key)

# WEB line classes
cls, cont = Counter(), Counter()
marker_lines, poetry, cur, bp_after, web_last = [], set(), None, None, Counter()
ch = 0
for line in web:
    m = re.match(r"===== %s (\d+) =====$" % ll.BANNER, line)
    if m:
        cls["banner"] += 1
        ch = int(m.group(1))
    elif line.startswith("[v] "):
        cls["verse"] += 1
        if re.match(r"\[v\] \d+ \[fn\]$", line):
            marker_lines.append(("Luke.%d.%s" % (ch, line.split()[1]), line))
            cur = None
        else:
            cur = "Luke.%d.%s" % (ch, line.split()[1])
            web_last[ch] = max(web_last[ch], int(line.split()[1]))
    elif line == "\u00b6":
        cls["pil_bare"] += 1
    elif line.startswith("\u00b6"):
        cls["pil_text"] += 1
    elif line == "":
        cls["blank"] += 1
    elif line == " " + ll.BLANK_POETRY_LINE:
        cls["blank_poetry"] += 1
        bp_after = cur
    elif line.startswith(" |"):
        tag = line[2:].split(" ", 1)[0]
        cont[tag] += 1
        if tag in ("q1", "q2") and cur:
            poetry.add(cur)
    else:
        raise SystemExit("unclassified WEB line: %r" % line[:40])
wf = dev["web_format"]
assert sum(cls.values()) + sum(cont.values()) == len(web) and cls["banner"] == nch == wf["banner_lines"]
assert cls["verse"] == nv + len(empty) == wf["verse_lines"] and wf["verses"] == nv
assert web_last[emp_ch] == last(rp, emp_ch)
assert cls["pil_bare"] == wf["pilcrow_lines"] == len(pm["web_paragraph_starts"])
assert cls["pil_text"] == len(pm["web_paragraph_midverse"]) == web_mid_distinct
assert set(cont) == {"q1", "q2"} and cls["pil_text"] + cont["q1"] + cont["q2"] == wf["continuation_lines"]
assert cls["blank_poetry"] == wf["blank_poetry_lines"] == 1 and bp_after is not None
n_empty_split = sum(1 for x in wall if x == "")
assert wall[-1] == "" and wf["empty_lines"] == n_empty_split == cls["blank"] + 1
assert [r for r, _ in marker_lines] == empty and [ln for _, ln in marker_lines] == wf["empty_marker_line"]
zt = dev["totals"]["zones"]
assert zt["web_empty_marker"]["verses"] == empty and zt["web_empty_marker"]["count"] == len(empty)
assert zt["web_empty_marker"]["listed_as_a_verse"] is False
assert zt["absent_in_sbl"]["verses"] == absent and zt["absent_in_sbl"]["count"] == len(absent)
npoetry = dev["web_poetry_line_verses"]["count"]
assert npoetry == dev["totals"]["web_poetry_line_verses"] == len(poetry), (npoetry, len(poetry))
apos = wtext.count("\u2019")
assert apos > 0 and wtext.count("'") == 0

# the device inventory
fam = Counter(f["family"] for f in dev["formulae"].values())
assert len(dev["formulae"]) == dev["totals"]["formulae"]
fc = dev["form_census"]
csc = dev["citation_sweep_constants"]
how = dev["how_these_are_used"]
assert not any(h.startswith("RULE:") for h in how)
nhyp = sum(1 for h in how if h.lower().startswith("hypothesis"))
assert 0 < nhyp < len(how)
sa, stt = dev["self_assertions"], dev["selftest"]
assert sa and all(x.get("result") == "PASS" for x in sa) and stt and all(x.get("result") == "PASS" for x in stt)
pb = dev["produced_by"]
nkey_us = sum(1 for k in dev["formulae"] if "_" in k)
pair_fams = sorted(k[:-len("_PAIRS")] for k in csc if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS"))
assert all(f + "_SBL_ONLY_PAIRS" in csc for f in pair_fams)
assert csc["DEVICE_NO_ONSET"] == [] and csc["claim_arm_candidates_measured_clean"] == []
for k_ in ("position_census", "john_key_crosswalk"):
    assert k_ not in dev
for k_ in ("form_census", "romans_key_crosswalk", "selftest", "travel_narrative_range", "web_poetry_line_verses"):
    assert k_ in dev
for k_ in ("sbl_absent", "sbl_hits_with_a_sign_inside_the_span", "web_empty_marker"):
    assert k_ not in dev["totals"]
attr = dev["attribution"]
assert all(isinstance(attr.get(k), str) and attr[k].strip() for k in ("greek", "english"))
tnr = dev["travel_narrative_range"]

# the plan: spans counted over luke_lib.VERSES (a count is not a last verse), tiling in order
order = sorted(ll.VERSES)
pos = {p: i for i, p in enumerate(order)}
sp_ = lambda s: tuple(map(int, s.split(":")))                           # noqa: E731
for grp in ("parents", "parts"):
    g = plan[grp]
    assert sum(p["verses"] for p in g) == nv
    assert all(pos[sp_(p["end"])] - pos[sp_(p["start"])] + 1 == p["verses"] for p in g)
    assert pos[sp_(g[0]["start"])] == 0 and pos[sp_(g[-1]["end"])] == nv - 1
    assert all(pos[sp_(a["end"])] + 1 == pos[sp_(b["start"])] for a, b in zip(g, g[1:]))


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
assert 'if len(sys.argv) < 2 or sys.argv[1].startswith("-"):' in suite_src and "return 2" in suite_src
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


def _assign(name, var):
    tree = ast.parse(src(name))
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(x, "id", None) == var for x in a.targets):
            return a.value
    raise SystemExit("%s.%s not found" % (name, var))


struct_keys = _ngram_struct_keys()
ng_src = src("ngram7.py")
ng_gate = int(re.search(r"^GATE = (\d+)$", ng_src, re.M).group(1))
assert re.search(r"^TOP_LEVEL_KEYS = \(\)", ng_src, re.M)
DAN_TOP = ("year_word_but_not_a_dateline", "calendar_dates_not_datelines", "month_or_day_word_not_a_date",
           "month_or_day_substring_artifacts")
assert all(k in ng_src for k in DAN_TOP) and not any(k in dev for k in DAN_TOP)
licence = ast.literal_eval(_assign("ngram7.py", "LICENCE_STRINGS"))
assert all(s in attr["greek"] for s in licence)
assert "def attribution_lines(inv):" in ng_src and 'attribution_lines(inv)) + "|"' in ng_src
assert 'raise SystemExit(f"ngram7: attribution.greek or attribution.english missing from {INVENTORY.name}")' in ng_src
assert 'INVENTORY = Path(__file__).resolve().parent.parent / "luke_device_inventory.json"' in ng_src
assert 'if "--dump-grams" in sys.argv:' in ng_src and '"--full-ids" in sys.argv' in ng_src
mt_src = src("_test_ngram7_mask_luke.py")
pre_v1 = re.search(r'TOOLS / "(ngram7\.py\.pre_[0-9a-f]{12})"', mt_src).group(1)
assert "OUT.mkdir(parents=True, exist_ok=True)" in mt_src and '(OUT / "ngram7_mask_test.json").write_text(' in mt_src
assert 'f = OUT / ("syn_%s.jsonl" % tag)' in mt_src and 'NOT_RUN.append(name)' in mt_src
assert 'SP = Path(r"C:\\wt\\logos-t423-m8-fable' in mt_src
n_synth = len(re.findall(r'^o, n = synth\("', mt_src, re.M))

claim_fams = [ast.literal_eval(k) for k in _assign("citation_sweep.py", "DEVICE_CLAIM_RX").keys]
assert all(f in pair_fams for f in claim_fams)
cae = csc["claim_arm_evidence"]
PASS3_UNARMED = sorted(f for f, v in cae.items() if f not in claim_fams and v.get("rp_sbl_disagreement_verses") == [] and v.get("sbl_only_pairs") == 0 and v.get("pairs_in_23_17") == [])  # K1 D4
for f in claim_fams:            # the three tests citation_sweep arms on (its comment at DEVICE_CLAIM_RX)
    assert cae[f]["rp_sbl_disagreement_verses"] == [] and cae[f]["sbl_only_pairs"] == 0 and cae[f]["pairs_in_23_17"] == []
cs_src = src("citation_sweep.py")
assert "sys.path.insert(0, str(Path(__file__).resolve().parent))" in cs_src and "SP = TOOLS.parent" in cs_src
assert 'else SP / "freeze" / "frozen_rows_final.jsonl"' in cs_src
assert 'INVENTORY = TOOLS.parent / "luke_device_inventory.json"' in cs_src
cs_doc = " ".join(ast.get_docstring(ast.parse(cs_src)).split())
cross_verses = re.search(r"A claim about what such witnesses print at (.+?) names them", cs_doc).group(1)
assert "Magnificat (1:46) to Elizabeth" in cs_doc
norm_src = src("normalize_greek_in_json.py")
assert 'WITNESSES = ("Luke_rp.txt", "Luke_sbl.txt", "Luke_web_clean.txt", "Luke_web.usfm")' in norm_src
cm_src = src("check_marks.py")
assert '"status": "GREEN" if not flags else "FLAGS"' in cm_src and '"status": "RED"' not in cm_src
assert "def loaded_sets(" in cm_src and 'if "--marks3d-selftest" in sys.argv:' in cm_src
rt_src = src("check_role_tokens.py")
assert 'raise SystemExit("REFUSED: zero refs entries read (E-36)")' in rt_src and '"role_tokens_phase.json"' in rt_src
assert 'raise SystemExit("REFUSED: verse_inventory numbering face is not WEB")' in rt_src
assert 'raise SystemExit("REFUSED: phase must be pre or post, got %r" % phase)' in rt_src
bvs_src = src("check_brief_vs_suite.py")
assert 'REPORT = Path(__file__).resolve().parent / "brief_vs_suite.v1.json"' in bvs_src
assert 'own = EZ.resolve() in BRIEF.resolve().parents' in bvs_src and '(EZ / "AUTHOR_WAVE_BRIEF.v1.md")' in bvs_src
ai_src = src("check_atomic_isolation.py")
assert 'else SPBOOK / "draft_rows_combined.jsonl"' in ai_src and 'out_path = SPBOOK / "review_scope.json"' in ai_src
tm_src = src("_test_marks_tools_luke.py")
assert "Path(A.manifest).write_text(" in tm_src and 'ap.add_argument("--tools-dir", default=None)' in tm_src
tt_src = src("_test_tools_luke.py")
assert len(re.findall(r"^\s*p = Path\(TD\.name\) / ", tt_src, re.M)) == 3 and "TD = tempfile.TemporaryDirectory()" in tt_src
rl_src = src("luke_lib.py")
assert 'GREEK_TOOLS = SP.parent / "greek_substrate" / "tools"' in rl_src and 'sys.modules["greek_lib"] = mod' in rl_src
assert "quote SBLGNT with its signs, or claim skeleton" in rl_src
cap_src = src("cap_sweep.py")
assert "Any failure = RED." in cap_src and "has_count = str(VERSE_COUNT[c1]) in prose" in cap_src
assert 'PROSE_FIELDS = ("boundary_rationale", "device_notes", "strongest_rejected_alternative")' in cap_src
assert r're.search(r"whole[- ]chapter|chapter[- ]fallback|capped|cap\b", prose, re.I)' in cap_src
assert "v2 == LAST_VERSE.get(c1, -1)" in cap_src and 'else "rows.jsonl"' in cap_src
ph_src = src("check_placeholders.py")
assert r'PRED = re.compile(r"%(?:\([A-Za-z_]\w*\))?[-+ #0]*\d*(?:\.\d+)?[sdrifx]"' in ph_src
sw_src = src("sweep.py")
assert 'needle = norm_english(args.web).lower()' in sw_src and 'needle in norm_english(d["clean"]).lower()' in sw_src
assert "_adapt_tools_luke.py" in src("_adapt_tools_luke_spec.py") and "_adapt_tools_luke.py" in src("_adapt_tools_luke_spec_t1.py")
assert "reinstall_readapt_luke.py" in src("_adapt_tools_luke_spec_mask.py")
for nm in ("check_web_quotes.py", "check_universals.py", "check_brief_vs_suite.py"):
    assert "tempfile.TemporaryDirectory()" in src(nm)
write_scan = {nm: [i for i, ln in enumerate(src(nm).split("\n"), 1) if WRITE_RX.search(ln)] for nm in TOOL_FILES}


def _selfcheck_list(var):
    tree = ast.parse(src("_toolkit_selfcheck.py"))
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(x, "id", None) == var for x in a.targets):
            return ast.literal_eval(a.value)
    raise SystemExit("_toolkit_selfcheck.%s not found" % var)


pred_json, pred_tk, own_py = (_selfcheck_list(v) for v in ("PREDECESSOR_JSON", "PREDECESSOR_TOOLKITS", "OWN_PY"))
assert "tools/" + ME in own_py

ZA, ZE = cv(absent[0]), cv(empty[0])
pl = []
P = pl.append
P("""# Luke shared verification toolkit (m8-mesh-r3, built Phase 0 by the orchestrator)

**USE these tools. Do NOT rebuild, copy, or re-derive any of them.** Every brief points here. Work in a
UNIQUELY-NAMED private subdirectory of YOUR OWN session scratchpad. Never write scratch into SP/Luke or at any
scratchpad root, and write no debug files anywhere under SP, including SP output directories during self-check.

Run everything with `PYTHONUTF8=1 python -B <tool> ...` from this directory. The tools print Greek, which the default
Windows console codec cannot encode, and `-B` keeps `__pycache__` out of SP.

**Luke is one of the three books the owner added under OW-48 (Acts, Mark and Luke), on OW-36's terms.** Its witnesses
are Greek: RP primary and SBLGNT secondary (OW-31), with the WEB as the English face. Luke's numbering is NOT identity
throughout, though no verse moves: SBLGNT prints no %s, and the WEB prints an empty, footnote-only verse marker at
%s, INSIDE chapter %d, so that chapter's verse count is not its last verse number. Under OW-25 every role runs on
claude-opus-5-5 and is recorded as `grader_fallback`. That is a recorded downgrade, not an equivalence. At the end of
the campaign Fable reviews each book's least-confident chunks and the orchestrator's notes on them (OW-28). The
orchestrator reads that as every row graded low or medium_low, with its notes; that reading is INFERRED, not the
owner's words.

The sections from "Book facts" through "Data files" are GENERATED by the orchestrator's script (`%s`)
from the Luke artifacts named beside each figure; no figure there was typed in. `_toolkit_selfcheck.py` re-checks the
pinned ones (TOOLKIT_PINS). No figure in this file comes from another book unless the text labels it as lineage.

---

## Book facts (Phase 0 verified: trust these, do not re-derive)
""" % (ZA, ZE, emp_ch, ME))
P("**%d verses / %d chapters on the WEB and RP faces; SBLGNT prints %d** (it has no %s;"
  " `../web_greek_verse_check.json`). Longest chapter: %d (%d vv), then %s (%d). Shortest: %s (%d vv). Chapter counts"
  " are verse COUNTS on the WEB face (`../verse_inventory.json`); a count is not a last verse number (chapter %d,"
  " below)." % (nv, nch, len(sbl), ZA, longest[0], longest[1], " and ".join(map(str, second)), ranked[1][1],
                ", ".join(map(str, shortest)), lo, emp_ch))
P("")
P("## Numbering\n")
P("- **Not identity, but no verse moves** (`../web_greek_offset_map.json`: `identity_throughout` false,"
  " `ref_offset_zero_throughout` true). Its %d zones, each at offset 0: %d `absent_in_sbl` (%s) and %d"
  " `web_empty_marker` (%s). The map's `obligation_on_consumers` asks a consumer to assert `identity_throughout` is true and fail"
  " closed otherwise, or to handle every zone explicitly; because `identity_throughout` is false, a consumer"
  " handles every zone explicitly. Asserting `ref_offset_zero_throughout` and failing closed if it is false is"
  " this toolkit's rule, not the map's words. A WEB ref is the RP ref in all %d verses, and the SBLGNT ref wherever SBLGNT prints"
  " the verse; no dual is written." % (len(zones), zk["absent_in_sbl"], ZA, zk["web_empty_marker"], ZE, nv))
P("- **%s is absent in SBLGNT, never a disagreement.** WEB and RP print it; SBLGNT does not (`../pmarks_Luke.json`"
  " `sbl_absent_verses`). A row spanning it quotes RP and discloses the SBLGNT absence; there is no `sbl:` reading to"
  " compare. `citation_sweep.py` makes an `sbl:` ref that starts or ends at it RED, and a dual cite or qualifier"
  " that sends WEB %s to SBLGNT RED; a `web:` or `rp:` ref that starts or ends there with no dual cite or qualifier"
  " is a WARN (`zone_ref_warns`); an `sbl:` range across it (`sbl:Luke.%d.%d-%d`) names the verses SBLGNT prints"
  " there. Divergent chapters: %s; verses not in all three witnesses: %d, %d of them the SBLGNT-absent verse and %d"
  " the empty WEB marker (`../web_greek_verse_check.json`)." % (
      ZA, ZA, abs_ch, abs_v - 1, abs_v + 1, vc["divergent_chapters"], len(nia), len(absent), len(empty)))
P("- **%s is no verse of the book.** The WEB extract carries the line `%s` there: a verse marker carrying only a"
  " footnote, INSIDE chapter %d, between %d:%d and %d:%d. No witness prints that verse (`../pmarks_Luke.json`"
  " `web_empty_verse_markers`; `../luke_device_inventory.json` `totals.zones.web_empty_marker.listed_as_a_verse` is false). So chapter %d holds %d verses and its"
  " last verse number is %d in all three witnesses: `luke_lib.VERSE_COUNT[%d]` is %d and `luke_lib.LAST_VERSE[%d]` is"
  " %d, and chapter %d is the only chapter where the two differ. Walk `luke_lib.VERSES` (or `iter_verses()`); never"
  " walk `range(1, count + 1)`, which drops %d:%d, nor `range(1, LAST_VERSE + 1)` without skipping `WEB_EMPTY`."
  " `citation_sweep.py` makes any ref to %s RED on every face, and `check_marks.py` flags a positive mark claim of any"
  " type there with its own note when that verse is the claim's first named verse and no other verse the claim"
  " names carries the mark; its W1 neighbour rule steps from %d:%d to %d:%d." % (
      ZE, marker_lines[0][1], emp_ch, emp_ch, emp_v - 1, emp_ch, emp_v + 1, emp_ch, chap[emp_ch], last(rp, emp_ch),
      emp_ch, ll.VERSE_COUNT[emp_ch], emp_ch, ll.LAST_VERSE[emp_ch], emp_ch, emp_ch, emp_v + 1, ZE, emp_ch, emp_v - 1,
      emp_ch, emp_v + 1))
P("- **%s and SBLGNT.** WEB and RP print %s, between %d:%d and %d:%d, and SBLGNT prints both neighbours; SBLGNT's"
  " chapter %d prints %d verses and ends at %d:%d; RP and the WEB also print the verse SBLGNT omits, so"
  " their chapter holds one verse more and ends at the same verse. SBLGNT's gap is an omission, not a"
  " renumbering. The WEB starts a paragraph at %s (`../pmarks_Luke.json` `web_paragraph_starts`); no SBLGNT sign"
  " site stands there. `../pmarks_Luke.json` `luke_23_17_note`, verbatim: \"%s\" The plan's disposition"
  " (`../strategy_plan_Luke.json` `zone_dispositions`) governs how a row holds and discloses it." % (
      ZA, ZA, abs_ch, abs_v - 1, abs_ch, abs_v + 1, abs_ch, sbl_abs_ch, abs_ch, last(sbl, abs_ch), ZA,
      pm["luke_23_17_note"]))
P("- Three ref spaces, `web:`, `rp:` and `sbl:` (`luke_lib.REF`, `luke_lib.SPACES`), each checked against its own"
  " explicit verse set: `web:` against `luke_lib.VERSES` (%d), `rp:` against `luke_lib.GREEK_VERSES` (%d), `sbl:`"
  " against the verses `luke_lib.sbl_prints` accepts (%d). Every ref in the Phase 0 artifacts is on the WEB face"
  " (`../pmarks_Luke.json` `numbering`).\n" % (len(ll.VERSES), len(ll.GREEK_VERSES), len(sbl)))
P("## Witnesses\n")
P("- **RP, primary** (OW-31): `../Luke_rp.txt`, %d lines, %d whitespace tokens. **SBLGNT, secondary**:"
  " `../Luke_sbl.txt`, %d lines, %d whitespace tokens. Swete is an OT reference text and plays no part here."
  % (len(rp), rp_tok, len(sbl), sbl_tok))
P("- **RP and SBLGNT wording differ in %d verses** after the skeleton (`pmarks_Luke.json` `rp_sbl_differences`,"
  " over the %d verses both print). Where they differ, disclose both and argue from neither alone." % (len(diff), len(sbl)))
P("- **SBLGNT carries %d inline critical signs over %d verses** (%s; kept in the bytes). The skeleton turns a sign"
  " into a space. A quotation that crosses a sign matches SBLGNT byte-exact only when it carries the sign; written"
  " without it, it stands only once the signs are removed, which the normalizer counts `sbl_unsigned` (not a defect)"
  " and `citation_sweep.py` accepts as `sbl_sigla_stripped`. Summed over the device inventory's %d formula entries,"
  " %d SBLGNT formula hits have a critical sign inside the matched span (`sbl_hits_with_a_critical_sign_inside`) and %d"
  " a square bracket (`sbl_hits_with_a_square_bracket_inside`); an entry and its controls can count the same hit." % (
      nsigns, len(sign_v), ", ".join("U+%04X %d" % (ord(c), sign_chars[c]) for c in SIGNS if sign_chars[c]),
      len(dev["formulae"]), in_sign, in_sq))
P("- **SBLGNT carries %d pairs of ASCII square brackets** (U+005B and U+005D, %d each) in %d verses: %s"
  " (`../luke_stage_report.json` `square_brackets_MEASURED`, `../luke_device_inventory.json` totals); RP carries none."
  " They balance and never nest; a pair may cross a verse boundary. Every bracket verse is also an SBLGNT sign site:"
  " %d of the %d opening brackets stand directly after U+2E02 and %d of the %d closing brackets directly before"
  " U+2E03. The skeleton turns them into spaces, as it does all punctuation but the elision marks, which it deletes. `citation_sweep.py` accepts an `sbl:` quote that drops"
  " them only when it is byte-true against the verse with the critical signs and square brackets removed, and lists"
  " it under `sbl_sigla_stripped` for review; `normalize_greek_in_json.py` splits a run at a bracket, and a run that"
  " drops one is ok from RP where RP prints those words, else the defect `in_neither_witness` (its `sbl_unsigned`"
  " tier removes the signs only); `check_marks.py` has no claim arm for square brackets." % (
      len(sq_pairs), n_open, len(sq_v), pair_lbl, open_after, n_open, close_before, n_close))
P("- **No Luke witness carries a double bracket**: U+27E6 and U+27E7 occur %d times over `../Luke_rp.txt`,"
  " `../Luke_sbl.txt` and `../Luke_web_clean.txt`." % nbrk)
P("- Hebrew-block characters in the Greek witnesses and the WEB extract: 0.\n")
P("### Fabrication classes for Luke (fabrications; RED where `citation_sweep.py` says so, FLAGS where"
  " `check_marks.py` does)\n")
P("""Every byte-level absence below (code points, words, keys and verses) was byte-swept by the generator of this file over `../Luke_rp.txt`, `../Luke_sbl.txt` and
`../Luke_web_clean.txt` (LF bytes, no CR) and `../pmarks_Luke.json`; it refuses to write the file if one fails.

- **The Hebrew-witness device layers have no site in Luke.** `../pmarks_Luke.json` carries no PE/SAMEKH, Ketiv/Qere,
  paseq, puncta, special-letter or selah key; the three extracts hold zero Hebrew code points; the word "selah"
  occurs zero times in the WEB (word-bounded; the letters stand only inside SELAHWORDS) and σελα zero times in either
  Greek witness. `check_marks.py` keeps those rule ids over EMPTY inventories: a positive claim of any of them is
  FLAGGED there; a denial passes in the PE/SAMEKH, K/Q, paseq and puncta arms, while the selah, special-letter and
  fabricated-seg arms flag every mention, a denial included. `check_marks.py` reports only GREEN or FLAGS, and the
  suite runs it as `mark_symmetry`, a triage member, not a HARD one. `citation_sweep.py`'s Hebrew claim arms are RED
  on a positive claim in a ref annotation. Do not port a Hebrew-book claim shape into a Luke row.
- **There is no chapter NOCHAP and no verse 0.** A `boundary_evidence_refs` entry outside a space's explicit verse set
  (a chapter past NCH, a verse past its chapter's last verse number, or ZEMPTY), in any of the three spaces, is RED in
  `citation_sweep.py` (REFS arm), which also makes RED a refs entry that does not open with a `web:`, `rp:` or `sbl:` Luke ref, such as another book's ref; another book named in the annotation after a valid Luke ref is not caught.
- **SBLGNT has no ZABSENT.** An `sbl:` ref to it, or a claim that SBLGNT reads something there, is a fabrication; the
  absence is disclosed, never argued as a variant reading. An `sbl:` binding whose every verse is unprinted cannot
  bind a Greek quote.
- **ZEMPTY is a footnote marker, not a verse.** No witness prints it; a ref to it names no verse on any face. Quote
  nothing from it and cite nothing to it.
- **What other witnesses print at Luke's disputed passages is cross-tradition.** A claim about what papyri, uncials,
  the Western text and its non-interpolations, versions, fathers or Marcion print at CROSSVERSES names them, and so
  does a reading that gives the Magnificat (1:46) to Elizabeth: prose only, never `boundary_evidence_refs`
  (`citation_sweep.py` CROSS arm, matched by the name; the verse list is its docstring's). What RP and SBLGNT print
  at those verses is the book's own evidence.
- **Cross-tradition material is metadata, never evidence.** Papyri, majuscules and their sigla, the f1 and f13
  families, versions, fathers' citations (Marcion, Origen, Rufinus, Irenaeus, Tertullian and Epiphanius by name),
  other critical editions (the Textus Receptus among them) and the Septuagint (Swete is reference-only, OW-35) may
  stand in prose and never in `boundary_evidence_refs` (`citation_sweep.py` CROSS arm, E-23, which catches only the
  names, sigla and numbers of its closed list; minuscules by number outside the f1 and f13 families, and uncials by a
  bare Latin letter, are not in it, so any other witness in `boundary_evidence_refs` is a review-lane duty). RP and
  SBLGNT are the book's own witnesses.
- **The Old Testament wording behind a quotation is not a Luke witness.** Where Luke quotes Scripture, the Hebrew or
  Septuagint form of the source is in neither staged witness and no tool here can verify it. Quote the RP (and disclose
  the SBLGNT reading where they differ); name the source in prose only.
- **The SBLGNT apparatus is not read.** It stays local (OW-35, set B2) and no tool or brief opens it. A sign's presence
  at a verse is in `../pmarks_Luke.json` (`sbl_variant_sites`); WHICH manuscripts stand behind a sign or a square
  bracket is not derivable from any staged file, so a row that names them as if measured is a fabrication.
- **RP carries no critical sign, no double bracket, no square bracket, no U+037E and no pilcrow in its text.** A claim
  that the RP marks a variant is false on the bytes. RP's paragraph marks were removed into `../pmarks_Luke.json`.
""".replace("SELAHWORDS", " and ".join(selah_sub) if selah_sub else "no other word")
  .replace("NOCHAP", "%d" % (nch + 1)).replace("NCH", "%d" % nch).replace("ZABSENT", ZA).replace("ZEMPTY", ZE)
  .replace("CROSSVERSES", cross_verses))
P("### Disclosure inventories (`../pmarks_Luke.json`, WEB = Greek face)\n")
P("- **RP paragraph starts: %d**, plus %d mid-verse (%s; each with the code-point offset of its pilcrow in the RP"
  " body before pilcrow removal, `rp_paragraph_midverse`); %d of those verses (%s) also open with a pilcrow, so %d"
  " pilcrows stand in %d verses (`../luke_stage_report.json` `pilcrow_verses`, `../luke_device_inventory.json`"
  " `rp_pilcrows`). **WEB paragraph starts: %d**, plus %d mid-verse entries in %d distinct verses; the two agree on %d"
  " starts. The file's %d WEB starts include one at %s, the verse SBLGNT does not print; the tally is stated as the"
  " file holds it. Edition paragraphing and translation formatting are tier-4 evidence and never drive a boundary"
  " (E-23)." % (
      len(starts), len(mid), ", ".join("%s at %d" % (cv(r), mid[r]) for r in rp_mid), len(both),
      ", ".join(cv(r) for r in both), len(starts) + len(mid), len(set(starts) | set(mid)),
      len(pm["web_paragraph_starts"]), len(pm["web_paragraph_midverse"]), web_mid_distinct, agree,
      len(pm["web_paragraph_starts"]), ZA))
P("- **SBLGNT variant-site verses: %d** (`sbl_variant_sites`). A variant site is disclosed, never argued from alone."
  % len(pm["sbl_variant_sites"]))
P("- **RP/SBLGNT difference verses: %d** (`rp_sbl_differences`)." % len(pm["rp_sbl_differences"]))
P("- **SBLGNT-absent verses: %d** (%s); **WEB empty verse markers: %d** (%s, `web_empty_verse_markers`)." % (
    len(absent), ", ".join(cv(r) for r in absent), len(empty), ", ".join(cv(r) for r in empty)))
P("- **WEB footnote verses: %d**, carrying %d `[fn]` marks; %d of the verses is the empty %s marker, so %d are"
  " verses of the book.\n" % (len(pm["web_footnote_verses"]), fn, len(empty), ZE, len(fn_verses_real)))
P("### DEVICE SPINE (`../luke_device_inventory.json`, WEB = Greek face)\n")
P("- **%d formula keys in %d families** (%s). Each entry carries the same %d fields (%s)." % (
    len(dev["formulae"]), len(fam), ", ".join("%s %d" % (f, n) for f, n in sorted(fam.items())), len(fields0),
    ", ".join("`%s`" % f for f in fields0)))
P("- Form census (`form_census`, %d stems): %s." % (len(fc), "; ".join(
    "%s %d forms in Luke, %d not in the pattern list, %d listed but not in Luke" % (
        k, len(v["forms_in_luke"]), n_of(v["not_in_the_pattern_list"]), n_of(v["listed_but_not_in_luke"]))
    for k, v in fc.items())))
P("- `citation_sweep_constants`: %d keys, %d `<FAMILY>_PAIRS` sets each with its `_SBL_ONLY_PAIRS` set;"
  " `DEVICE_NO_ONSET` has %d entries. `claim_arm_candidates_measured_clean` is empty: every Luke family fails at least"
  " one of Romans' four arming tests. `citation_sweep.py` arms %d families (%s) that pass the first three tests"
  " (`claim_arm_evidence`: no RP/SBLGNT disagreement verse, no SBLGNT-only pair, no pair in %s; this generator"
  " asserts all three for each armed family) and drops the WEB-trigger test because no arm reads English (its comment"
  " at `DEVICE_CLAIM_RX`). Those three tests do not select the armed families: %d other families (%s) pass all"
  " three in `claim_arm_evidence` too and are not armed, so the tool's code decides arming, not these tests."
  " Reading candidates: %d. Its %d self-assertions are all recorded as `PASS`, and its %d"
  " selftest cases too (the file's own report). It was produced by `%s` on %s, grader_fallback (OW-25)." % (
      len(csc), len(pair_fams), len(csc["DEVICE_NO_ONSET"]), len(claim_fams), ", ".join(claim_fams), ZA, len(PASS3_UNARMED), ", ".join(PASS3_UNARMED),
      len(dev["reading_candidates"]), len(sa), len(stt), pb["execution_id"], pb["model"]))
_inp = {rel: (rec, hashlib.sha256((BK / rel).read_bytes()).hexdigest()) for rel, rec in dev["inputs"].items()}
_drift = {rel: v for rel, v in _inp.items() if v[0] != v[1]}
assert set(_drift) <= {"tools/luke_lib.py"}, sorted(_drift)
if _drift:
    P("- **Provenance gap (measured):** the inventory's `inputs` record `tools/luke_lib.py` at sha256 %s..., but the"
      " installed file is %s...; the other %d recorded inputs equal their bytes. The inventory does not record the"
      " change. `_toolkit_selfcheck.py` declares it in `AMENDED_AFTER_INVENTORY` (E-44, the norm_english footnote"
      " fix) and passes that input only when `tools/luke_lib.py.pre_%s` holds the recorded digest and the"
      " installed file differs from it; otherwise it fails. Rebuilding the inventory against the installed library"
      " does not clear it alone: the check also requires the inventory to record the old digest, so the"
      " `AMENDED_AFTER_INVENTORY` entry is removed in the same step." % (
          _drift["tools/luke_lib.py"][0][:12], _drift["tools/luke_lib.py"][1][:12], len(_inp) - len(_drift),
          _drift["tools/luke_lib.py"][0][:12]))
else:
    P("- The inventory's `inputs` record all %d of its input files at the digests of their bytes now." % len(_inp))
P("- `travel_narrative_range`: %s, status \"%s\"; it shows where %d families fall against that range. %d WEB verses"
  " carry a `|q1` or `|q2` poetry line (`web_poetry_line_verses`; re-derived here from the WEB extract)." % (
      tnr["range"], tnr["status"], len(tnr["per_family"]), npoetry))
P("\n**Attribution lines** (`attribution`, verbatim; `ngram7.py` masks each exact occurrence as a segment break, Rom V1"
  " adopted, see Staged tools):\n")
P("- `attribution.greek`: %s" % attr["greek"])
P("- `attribution.english`: %s" % attr["english"])
P("\n**How to use the spine** (%d lines, %d of them opening as a hypothesis to test, verbatim from the file):" % (
    len(how), nhyp))
for h in how:
    P("- " + h)
P("\n---\n")
P("## Reconciled strategy (`../book_strategy_Luke.md` + `../strategy_plan_Luke.json`)\n")
P("The plan is machine-readable and checked by `../_validate_strategy_luke.py`. The tables below are generated from the"
  " plan. Where they and the plan differ, the plan is the contract. Each span's verse count below is the plan's, and"
  " this generator confirmed it by counting `luke_lib.VERSES` (so %s is never counted); the parents and the parts"
  " each tile the book's %d verses in order.\n" % (ZE, nv))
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
P("\n**Device-onset decision** (`cal_no_onset`; the rule, then the %d device verses that open no parent under it): %s Verses: %s." % (
    len(plan["cal_no_onset"]["verses_web"]), plan["cal_no_onset"]["rule"],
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
P("| `../Luke_rp.txt` | RP, `Luke.C.V\\ttext`, %d lines, NFC, pilcrows removed (they live in `../pmarks_Luke.json`);"
  " it prints %s |" % (len(rp), ZA))
if q_n:
    q_txt = (" NFC except %d U+037E GREEK QUESTION MARK in %d verses (%s), kept byte-faithfully: NFC would rewrite each"
             " to U+003B, so never NFC-normalize this file before matching" % (q_n, len(q_v), ", ".join(cv(r) for r in q_v)))
else:
    q_txt = " NFC throughout"
P("| `../Luke_sbl.txt` | SBLGNT, same format, %d lines (no %s), critical signs and square brackets kept.%s |" % (
    len(sbl), ZA, q_txt))
P("| `../Luke_web.usfm` | the WEB member verbatim (digest recorded in the stage report); no tool here reads it, and"
  " `normalize_greek_in_json.py` refuses it as an argument |")
P("| `../Luke_web_clean.txt` | WEB extract, %d lines. By prefix: %d `===== %s N =====` banners, %d `[v] N` verse"
  " lines (one per verse, plus the empty marker `%s` at %s, which opens no verse), `¶` paragraph lines (%d bare and %d"
  " carrying text, one per mid-verse WEB paragraph), continuation lines that open with a space and a vertical bar (%s),"
  " %d blank-poetry-line marker ` %s` (after %s; it carries no text), and %d blank lines. The classes sum to the line"
  " count; the device inventory's `empty_lines` (%d) also counts the empty remainder after the final LF. `[fn]` marks"
  " %d note sites. Apostrophes are U+2019 (%d of them; no U+0027). |" % (
      len(web), cls["banner"], ll.BANNER, cls["verse"], marker_lines[0][1], ZE, cls["pil_bare"], cls["pil_text"],
      "; ".join("%s %d" % (k, n) for k, n in sorted(cont.items())), cls["blank_poetry"], ll.BLANK_POETRY_LINE,
      cv(bp_after), cls["blank"], wf["empty_lines"], fn, apos))
P("| `../luke_device_inventory.json` | the device spine above, with verse lists and the citation-sweep constants |")
P("| `../luke_stage_report.json` | source paths and digests and the staging counts (signs, square brackets, double"
  " brackets) |")
P("| `../pmarks_Luke.json` | paragraphing, SBLGNT variant sites, RP/SBLGNT differences, the SBLGNT absence and its"
  " `luke_23_17_note`, the empty WEB marker, WEB footnotes, tally |")
P("| `../strategy_plan_Luke.json` | the machine-readable strategy plan, checked by `../_validate_strategy_luke.py` |")
P("| `../verse_inventory.json` | per-chapter WEB verse counts, total %d (WEB face); a count, not a last verse number |" % nv)
P("| `../web_greek_offset_map.json` | the crosswalk: %d zones, all at offset 0 |" % len(zones))
P("| `../web_greek_verse_check.json` | per-chapter counts in all three witnesses; divergent = %s |"
  % vc["divergent_chapters"])
P("| `../book_strategy_Luke.md` | the reconciled book strategy |\n")
scan_txt = "; ".join("`%s` %s" % (nm, ", ".join(map(str, ln)) if ln else "none") for nm, ln in write_scan.items())
P("""## Staged tools (Tier-0, m8-mesh-r3)

The tools were ported from Romans' by `_adapt_tools_luke.py` (base spec `_adapt_tools_luke_spec.py`, with the extra specs
`_adapt_tools_luke_spec_t1.py`, `_adapt_tools_luke_spec_t3.py` and `_adapt_tools_luke_spec_mask.py`); the mask spec
names `reinstall_readapt_luke.py`, which kept `PREV1`. The specs are data (TOOLS, SUBS, KEEP, RENAME literals). The
adapter and the reinstall script are not inputs of this file; the adapter's write sites (its lines 211-226): `--stage DIR` creates DIR with parents and writes each adapted tool there, and its `py_compile` step also writes each tool's `.pyc` into `DIR/__pycache__` whatever `-B` says; `--install DIR` writes each tool into `Luke/tools`, refusing on an unresolved residual, a staged file that no longer matches a fresh adaptation, or an existing target that differs. The reinstall script's write sites are not stated here, so read them in its source before running it (E-67). An amendment in Phase 0 goes under E-44 and keeps its `.pre_<sha12>` copy
beside the amended file. Where this table and a tool's code differ, the code is the contract and this table is the
defect.

| tool | contract |
|---|---|
| `run_validator_suite.py rows.jsonl` | runs NMEMBERS members (MEMBERLIST) and writes `<rows>.validator_report.json` BESIDE ITS INPUT, so run it only on rows in your own scratch; a missing or flag-shaped first argument writes nothing and exits 2. Any member whose status is ERROR (a crash, or stdout that is not one JSON object) is HARD and listed in `summary.dead_members` (K2 D1); the HARD set lives in its code, not its docstring: citation_sweep RED, ngram7 RED, cap_sweep RED or ERROR, role_tokens FLAGS or ERROR, placeholders RED, the E-01 test (the normalizer ERROR, any `defect_count`, any NFC-only `fixed` run, or any citation_sweep `nfd_degraded_count`), and any member whose status is ERROR. FLAGMEMBERS are flags only. All of them but refs_mirror feed `triage_flags` through their `flag_count`; refs_mirror prints no `flag_count`, so it adds nothing to `triage_flags`, and its worklist count goes to `summary.worklists.refs_mirror` (with `refs_mirror_listed` and `refs_mirror_reconciled`). `--reviews f1.json ...` adds files for the normalizer, web_quotes and universals. There is no language_zones member: Luke is Greek at every verse and both zones are at offset 0 |
| `citation_sweep.py ROWS` | ROWS is `.jsonl`, a JSON array or `{"decisions": [...]}`; with no argument it reads `Luke/freeze/frozen_rows_final.jsonl`. It writes nothing. Arms (RED unless WARN): REFS, the grammar `(web\\|rp\\|sbl):Luke.C.V[-...]`, chapter and verse membership per space in `luke_lib`'s explicit verse sets (never a number bound), verse 0, any ref to ZEMPTY on any face, an `sbl:` ref that starts or ends at ZABSENT, a refs entry that does not open with a Luke ref (another book named after a valid Luke ref is not caught), the dual arithmetic (a dual cite or qualifier naming ZEMPTY, or sending WEB ZABSENT to SBLGNT, is RED) and the zone-disclosure arm (a `web:` or `rp:` ref that starts or ends at ZABSENT with no dual cite or qualifier is a WARN, `zone_ref_warns`); CROSS (E-23), a closed list of cross-tradition names, sigla and numbers, and the readings named in the fabrication list; GREEK QUOTE BINDING, byte tier required, an nfc-tier match listed as `nfd_degraded`, accent_stripped, skeleton and none RED, and a sign- and bracket-free SBLGNT quote that is byte-true once the critical signs and square brackets are removed listed as `sbl_sigla_stripped`; an `sbl:` binding whose every verse is unprinted, or a binding at ZEMPTY, is RED; the Hebrew claim arms over empty site sets; the DEVICE arm, whose `_PAIRS` sets and `DEVICE_NO_ONSET` it reads at run time from `../luke_device_inventory.json`, with claim arms on NCLAIM families (CLAIMFAMS), each keyed on its closed Greek formula and its transliteration, never on an English word (a claim naming a verse outside that family's `_PAIRS` is RED); and the WEB footnote quote WARN. Its docstring lists every arm; `_test_tools_luke.py` asserts them |
| `normalize_greek_in_json.py [--write] file.json` | every Greek run in every string value at any depth (dict keys are not read) is looked for word-bounded in RP then SBLGNT; its tiers (an NFC-only match is HARD under E-01) are stated in its docstring. A witness file (`Luke_rp.txt`, `Luke_sbl.txt`, `Luke_web_clean.txt`, `Luke_web.usfm`) given as an argument is refused before anything is read, and a witness verse whose letters and marks are not NFC stops the run (status ERROR, exit 2). `--write` re-serialises the WHOLE input file in place whenever at least one run is `fixed` (a file with no fixed run is left untouched), so pass it only on scratch copies. Exits 1 on any defect |
| `check_marks.py rows.jsonl [...]` | RP pilcrows, WEB paragraphs and SBLGNT critical signs kept apart as three claim types, each asked of `luke_lib`'s explicit verse sets; `loaded_sets()` returns the five mark sets as read (RP starts, RP mid-verse, WEB starts, WEB mid-verse, SBL sites). A positive mark claim of any type whose first named verse is ZEMPTY, and an SBLGNT sign claim whose first named verse is ZABSENT, are flagged with their own notes, unless another verse the same claim names carries a mark of the claimed type (W1 then passes the whole claim); an absence claim there passes; an RP or WEB claim at ZABSENT is judged against that face's marks. The W1 neighbour rule (a start claim at N is met at N or the next verse) steps over ZEMPTY. The RP mid-verse pilcrow is keyed at its verse. It has no claim arm for square brackets. The Hebrew-witness arms keep their rule ids over empty inventories (see the fabrication list). Its docstring calls such a claim RED; its printed status is only GREEN or FLAGS. `--marks3d-selftest` runs its selftest |
| `check_role_tokens.py rows.jsonl [--phase pre\\|post]` | role-token face qualifiers verified against verse and span. The phase comes from `--phase`, else from `role_tokens_phase.json` in `Luke/tools` beside the tool (never beside the rows), else STRICT (post); an absent or unreadable phase file means post, and any other phase value is REFUSED. It REFUSES a file with zero refs entries (E-36), which is intended, and refuses when `verse_inventory.json` is not on the WEB face |
| `check_brief_vs_suite.py <brief>` | does the author brief carry a duty for every check the suite will measure it by? It overwrites `Luke/tools/brief_vs_suite.v1.json` whenever the brief resolves anywhere under `SP/Luke` (a lane brief in a subdirectory included, and the default brief); a brief outside `SP/Luke` writes nothing, and `--selftest` writes only to a temporary directory. Read its write sites before running it (E-67). With no argument it defaults to `Luke/AUTHOR_WAVE_BRIEF.v1.md` |
| `check_placeholders.py rows.jsonl [...]` | HARD (S1-02): RED on a match of the CWO-DAN-01 predicate (a Python %-format or str.format brace placeholder; it also matches ordinary prose in which a percent sign is followed by a space and a word beginning with s, d, r, i, f or x, such as a percentage followed by "in" or "from", and that is RED too) in any string value at any depth of any row; a placeholder of any other shape is not caught |
| `ngram7.py rows.jsonl [...]` | HARD: with no file argument it reads no row and prints GREEN, so always name the rows; `--gate N` moves the threshold, `--full-ids` lists every row id per offending gram, `--dump-grams` prints every gram with its rows and exits 0 with no status (fixture use), and `--no-key-strip` turns off the masking (fixture use only). A 7-gram of authored prose shared by NGATE or more rows is RED. Before tokenizing it masks, each as a SEGMENT BREAK so no 7-gram bridges it: first the device inventory's two exact attribution lines (`attribution.greek` and `attribution.english`, read at run time from `../luke_device_inventory.json` and quoted above; Romans' ruling "Rom V1", which Luke adopted unchanged in code), then every formula key that contains "_" (KEYS_WITH_UNDERSCORE of the formula keys, whole-identifier, case-sensitive), then the two licence strings LICENCE. In the row's own `strong_or_hebrew_tags_used` list, an item that is wholly one Strong's number (G or H and 1 to 5 digits) is a segment break too, so a list of bare numbers never counts as repeated wording; any other item there, and a number in any other field, still counts. A missing or empty attribution line stops the tool (no JSON on stdout), which the suite records as ERROR, a HARD dead member. `TOP_LEVEL_KEYS` is empty, and none of the four keys its docstring names for it is a top-level key of Luke's inventory (measured by this file's generator; the tool's docstring still calls the choice UNMEASURED). It does not see prose inside curly double quotes, Greek runs, the citation apparatus it strips (`web:`, `rp:` and `sbl:` refs and bare prefixes, `WEB c:v` and `MT c:v` qualifiers; a bare `Luke.C.V` still yields the token \"luke\", contrary to its docstring, and an `(RP c:v)` or `(SBL c:v)` qualifier, which the docstring does not name, yields the token \"rp\" or \"sbl\"), any 7-gram found verbatim in the WEB text, or the values of NSTRUCT structural keys (STRUCTKEYS, listed in `prose()`). The masking test `_test_ngram7_mask_luke.py` runs the pre-V1 copy `PREV1` beside the installed tool: its NSYNTH synthetic checks run now, and its three real-row checks are NOT RUN (and say so) until Luke has writer rows to name. Its docstring still carries predecessor examples (lineage) |
| `cap_sweep.py rows.jsonl` | a row whose span is exactly one whole WEB chapter (`Luke.C.1-Luke.C.L`, L the chapter's last verse NUMBER, so chapter EMPCH runs to EMPLAST) must carry confidence medium_low or low, `frontier_flag_considered` true, and a cap disclosure, which the code takes to be the chapter's verse COUNT (EMPCOUNT for chapter EMPCH, as a substring) plus a cap phrase, both looked for only in `boundary_rationale`, `device_notes` and `strongest_rejected_alternative` (a disclosure in any other field is not seen, and the phrase test has no left word boundary, so "recap" counts); any failure is RED (E-02); a row with no span field is skipped; with no argument it reads `rows.jsonl` in the working directory |
| `luke_lib.py` | the shared library. It binds `greek_lib` from `greek_substrate/tools/greek_lib.py` by exact path, registering it as `sys.modules["greek_lib"]`, and never changes `sys.path` (2026-10-15: inserting that directory let its `citation_sweep.py` shadow a book's). It exposes `SBL_ABSENT`, `WEB_EMPTY`, `sbl_prints`, `VERSES`, `GREEK_VERSES`, `VERSE_COUNT`, `LAST_VERSE` (a number, not a count), `SIGLA`, `SQUARE_BRACKETS`, `DOUBLE_BRACKETS`, `REF` and `SPACES`. Its selftest (`python -B luke_lib.py`) is the orchestrator's |
| `_toolkit_selfcheck.py` | checks the Phase 0 artifacts against their bytes and one another, the zones (ZEMPTY printed by no witness; ZABSENT absent in SBLGNT), chapter EMPCH's count against its last verse number, the SBLGNT square brackets, the ngram7 masking of the attribution lines, the E-65 floor, the import-shadow probe, and the TOOLKIT_PINS of this file plus the existence of every chapter:verse token it names (a range end written as a bare verse number, and a dotted Luke.C.V ref, are not checked); `--artifacts-only` skips the toolkit checks; `--toolkit PATH` checks another copy; `--absent-ok NAME` declares one named input unread (TOOLKIT.md included; never one of the 7 Luke top-level JSON files, the three witness extracts, `tools/luke_lib.py` or `tools/ngram7.py`, which it loads unguarded: an unreadable one stops the run with a traceback), and the verdict lists it; `--book-dir DIR` checks another book directory and `--pred-sp DIR` reads the E-65 predecessor sources under another SP root, both printed in the verdict |
| `ME OUT.md` | writes this file, create-only and LF only; it reads only the files it names and writes only OUT.md |
| `_test_tools_luke.py`, `_test_marks_tools_luke.py` | fixture tests for the T1 and T3 ports; their fixtures go only to a temporary directory (set TMP, TEMP and TMPDIR to choose it). `_test_marks_tools_luke.py --manifest OUT.json` also writes OUT.json, so point it into your own scratch; `--tools-dir DIR` tests the tools in DIR |
| `_test_ngram7_tags_luke.py PRE_IMAGE CURRENT WORKDIR [ROWS.jsonl]` | compares two copies of `ngram7.py` on the tag rule and writes one file, `tags_case.jsonl`, in WORKDIR, which it deletes after each case. Point WORKDIR into your own scratch |
| `_test_ngram7_mask_luke.py OUT_DIR [ROWS.jsonl ...]` | creates OUT_DIR (with parents) and writes there one `syn_<n>.jsonl` per synthetic check and `ngram7_mask_test.json`; it reads the tools from the absolute SP path written in its source, not from its own location. Point OUT_DIR into your own scratch |

The other members (`check_web_quotes.py`, `check_refs_mirror.py`, `check_universals.py`, `check_register.py`,
`check_tiling.py`, `sweep.py`, `check_atomic_isolation.py`, `_punct_boundary_sweep.py`, `_audit_book_token_transform.py`)
state their contracts in their own docstrings (not all of them are suite members). `sweep.py --web` compares the
query with `luke_lib.norm_english` of each WEB verse's text, both lowercased. Write sites (E-67):
`check_atomic_isolation.py` writes `SP/Luke/review_scope.json` when its input is `../draft_rows_combined.jsonl`, which is
also its default with no argument, and otherwise `<input>.review_scope.json` beside its input; `check_web_quotes.py
--selftest` and `check_universals.py --selftest` write only to a temporary directory. The write-site scan this file's
generator ran (a line of a tool's source matching WRITERX is listed by line number, whether it is code or text):
SCANTXT.

## Encoding + skeleton notes (READ before quoting Greek)

- **Quote tier (K2-D10 ruling).** `luke_lib.py`'s docstring still says to quote SBLGNT "with its signs, or claim skeleton". That clause is superseded: `citation_sweep.py` requires a byte quote, lists an SBLGNT quote without its signs (or its square brackets) as `sbl_sigla_stripped`, and makes a skeleton-tier quote RED. Quote the bytes, with the signs.
- **Quote bytes, never retype.** RP is NFC throughout. SBLGNT is Q037E_STATUS. **Never normalize a witness file**, and
  never quote an SBLGNT question mark as a semicolon.
- **SBLGNT's critical signs and square brackets sit inside its text.** A quote across a sign either carries the sign or
  is judged `sbl_unsigned` by the normalizer; a quote that drops a square bracket is judged as described under
  Witnesses. Disclose the sign in the row where it matters (`check_marks.py`).
- **`luke_lib.skeleton` (greek_lib's) is a comparison key, not a quotation.** It decomposes (NFD) and drops every
  combining mark, casefolds, folds final sigma, deletes the elision marks (U+02BC, U+2019, U+1FBD, U+1FBF and the ASCII
  apostrophe: they become nothing, not a space), and turns all other punctuation, symbols and separators (U+037E, the
  square brackets and the critical signs among them) into spaces; this generator executed each of those cases. Use it
  to compare RP with SBLGNT; never write its output into a row.
- **`greek_lib.py` is READ ONLY: never run it.** Import what you need through `luke_lib`.
- **The original-language layer is installed at `SP/Luke/lexical` (owner directive OW-45).** Its `verse` and `lemma`
  commands only print: each word's lemma, parsing, gloss and occurrences, with a tier beside each. A lemma, parsing
  or gloss copied from it keeps the tier printed beside it, with its source named in the sentence as the writer brief says:
  (REPORTED) for most; (INFERRED) for a few RP parsings, and for an SBLGNT word's number and so its gloss; (ASSUMED) for an SBLGNT
  vocative case. What it prints as UNRESOLVED or contested is written as that, or left out. A grammatical claim (case,
  tense, mood) of the author's own is a reading (INFERRED), not a measured fact of these files; say so where it
  carries a boundary. Never run the layer's `build` or `--selftest`.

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
- **E-65**: no figure of an earlier book in a Luke artifact. `_toolkit_selfcheck.py` runs a FLOOR for it, not a
  proof. Under the E-19 exact-path law it reads no directory: it takes the integer values of three or more digits in
  the predecessor JSON files it names by exact path (NPREDJSON named: PREDJSONLIST) and in the generated sections of
  the predecessor toolkits it names (NPREDTK: PREDTKLIST; a code point written U+XXXX there is set aside), less every integer value in the Luke top-level JSON files
  it names, and searches for them in the string values of those Luke JSON files, the Python string constants of the
  NOWNPY Luke Python files it names (every installed Luke tool and spec, the adapter and this pair), and this file (not under `--artifacts-only`). A named predecessor or Luke file that
  cannot be read fails the floor unless the run declares it with `--absent-ok` (for a Luke file, only this file or a Python one other than `tools/luke_lib.py` and `tools/ngram7.py`: an unreadable one of those two, or of the 7 named Luke JSON files, stops the run with a traceback before any verdict, declared or not), and the verdict lists every such
  declaration. It cannot see a number of one or two digits, a number that is also an integer anywhere in a named
  Luke JSON file, a non-integer, a predecessor figure in a file it does not name, a Luke file it does not name, a
  Python comment or integer literal, a number in a JSON key, a number followed directly by a comma or preceded by a
  period, colon or comma, digits joined by a comma with no space (read as one thousands figure), or a number written
  as chapter:verse, joined to a letter or followed directly by a colon, a number written in words, a predecessor figure that stands only in a string value or a key of a named predecessor JSON file (only its integer values are collected), a number the selfcheck's E65_EXEMPT table exempts (one row per file and number, each with its reason, and only where the row's text stands in the same string constant, in this file the same line), any constant assigned at top level to E65_EXEMPT, PREDECESSOR_JSON or PREDECESSOR_TOOLKITS in a named Python file, or the old side of an adapter-spec SUBS entry. Every other case stays a review-lane duty. Tool thresholds, window sizes and
  ruling counts in this file are code constants or rulings, not book figures, so E-65 does not reach them. The tool-contract figures that this generator computes (the suite's member count, ngram7's gate, structural-key and synthetic-check counts, the sizes of the selfcheck's lists, and the line numbers of the write-site scan, which change with any edit and are refreshed by regenerating) are EXTRACTED from the tools' source. The exit codes, the count of 7 Luke JSON files, the list of inputs the selfcheck reads unguarded and the adapter's line numbers are typed in the generator (TRANSCRIBED), so regenerating does not refresh them; the code review lane confirms them, and the bytes review lane does not re-measure them.
- **E-67**: read a tool's write sites before smoke-running it in SP. Run tools on foreign inputs only from scratch
  copies, and re-run every gate that scans a directory after placing a file into it.
- **E-73**: digests are taken on LF bytes; a file written with CR bytes is a defect, not a variant.
- **Absence must be proven, not assumed.** Every byte-level absence in the fabrication list above was byte-swept; its statements about tools and unstaged sources are tool contracts or rulings, not sweeps. If you need a
  new absence claim, sweep for it and cite the sweep.
""".replace("KEYS_WITH_UNDERSCORE", "%d" % nkey_us)
  .replace("NMEMBERS", "%d" % len(members)).replace("MEMBERLIST", ", ".join(members))
  .replace("FLAGMEMBERS", ", ".join(FLAG_MEMBERS))
  .replace("ZABSENT", ZA).replace("ZEMPTY", ZE)
  .replace("NCLAIM", "%d" % len(claim_fams)).replace("CLAIMFAMS", ", ".join(claim_fams))
  .replace("NGATE", "%d" % ng_gate).replace("NSTRUCT", "%d" % len(struct_keys))
  .replace("STRUCTKEYS", ", ".join("`%s`" % k for k in struct_keys))
  .replace("LICENCE", " and ".join('"%s"' % s for s in licence))
  .replace("PREV1", "`%s`" % pre_v1).replace("NSYNTH", "%d" % n_synth)
  .replace("EMPCH", "%d" % emp_ch).replace("EMPLAST", "%d" % ll.LAST_VERSE[emp_ch])
  .replace("EMPCOUNT", "%d" % ll.VERSE_COUNT[emp_ch])
  .replace("Q037E_STATUS", ("NFC except U+037E GREEK QUESTION MARK, which it keeps byte-faithfully in %d verses (%s);"
                            " NFC would map it to U+003B" % (len(q_v), ", ".join(cv(r) for r in q_v))) if q_n
           else "NFC throughout")
  .replace("NPREDJSON", "%d" % len(pred_json)).replace("PREDJSONLIST", ", ".join("`%s`" % p for p in pred_json) or "none")
  .replace("NPREDTK", "%d" % len(pred_tk)).replace("PREDTKLIST", ", ".join("`%s`" % p for p in pred_tk) or "none")
  .replace("NOWNPY", "%d" % len(own_py)).replace("`ME OUT.md`", "`%s OUT.md`" % ME)
  .replace("WRITERX", "`%s`" % WRITE_RX.pattern.replace("|", "\\|")).replace("SCANTXT", scan_txt))

out = Path(sys.argv[1])
body = "\n".join(pl)
assert "\r" not in body
with open(out, "xb") as f:
    f.write(body.encode("utf-8"))
print(json.dumps({"wrote": str(out), "lines": body.count("\n"), "bytes": len(body.encode("utf-8")),
                  "write_scan": {k: v for k, v in write_scan.items() if v}}))
