#!/usr/bin/env python3
"""Generate Acts/tools/TOOLKIT.md from the Acts Phase 0 artifacts (ported from Rom/tools/gen_toolkit_rom.py by lane T4,
acts_p0_toolkit_t4_a1#e1, claude-opus-5-5, grader_fallback (OW-25)).

Every figure in the sections "Book facts" through "Data files" is computed here from the bytes or the JSON artifacts;
none is typed. Every absence claimed in the fabrication list is asserted here against the bytes before the file is
written. The tool facts that can be read from the tools' own code (the suite's member list, ngram7's structural-key
count, citation_sweep's armed claim families, the E-65 floor's source lists, every tool's write calls) are read from
that code, not typed.

What changed from Romans. Romans' zones were two kinds (SBLGNT's missing doxology, one trailing empty WEB marker); Acts
has nine zones of five kinds (web_empty_marker, absent_in_sbl, rp_separate_file_only, rp_alternate_file_differs,
sbl_renumbered), and its empty WEB markers stand INSIDE chapters 8, 15 and 24, so a chapter's verse count is not its
last verse number there. Every Acts key is read before use; Romans' keys that Acts lacks (doxology_note, the inventory's
sbl_absent, verses_per_chapter and web_empty_marker totals) are re-derived from the bytes or their assertion is replaced
by the Acts fact it stood for. Every Acts code point is written as an escape, never typed.

BK, the book directory, is the constant below, derived from this file's own location (this file lives in <BK>/tools),
so the orchestrator runs it unchanged in SP/Acts/tools to install. It reads only the files named below, by exact path,
and writes only its one argument. Usage: PYTHONUTF8=1 python -B gen_toolkit_acts.py OUT.md   (OUT must not exist;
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

BK = Path(__file__).resolve().parent.parent          # SP/Acts when installed; the mirror's Acts when staged
TOOLS = BK / "tools"
GL = BK.parent.parent / "greek_substrate" / "tools" / "greek_lib.py"   # read as text only; never run, no load_* call
SIGNS = "⸀⸁⸂⸃⸄⸅"
BRK = "⟦⟧"
Q037E = ";"
ANO = "·"
PIL = "¶"
APOS = "’"
SELA = "σελα"
KINDS = ("web_empty_marker", "absent_in_sbl", "rp_separate_file_only", "rp_alternate_file_differs", "sbl_renumbered")
TOOL_FILES = ("run_validator_suite.py", "citation_sweep.py", "normalize_greek_in_json.py", "check_marks.py",
              "check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py", "check_register.py",
              "check_role_tokens.py", "check_tiling.py", "check_placeholders.py", "check_brief_vs_suite.py", "ngram7.py",
              "_punct_boundary_sweep.py", "check_atomic_isolation.py", "sweep.py", "_audit_book_token_transform.py",
              "_test_tools_acts.py", "_test_marks_tools_acts.py", "_adapt_tools_acts.py", "acts_lib.py",
              "_test_ngram7_mask.py", "_adapt_tools_acts_spec_ngm.py")   # the last two: lane T4F (V1 install)
WRITE_RX = re.compile(r"\.write_text\(|\.write_bytes\(|\bopen\([^)\n]*['\"][wax]b?\+?['\"]|json\.dump\(|\.mkdir\("
                      r"|py_compile\.compile\(|\bshutil\.|os\.replace\(|os\.rename\(")
EXPECTED_WRITERS = {"run_validator_suite.py", "normalize_greek_in_json.py", "check_brief_vs_suite.py",
                    "check_universals.py", "check_web_quotes.py", "check_atomic_isolation.py", "_adapt_tools_acts.py",
                    "_test_tools_acts.py", "_test_marks_tools_acts.py", "_test_ngram7_mask.py"}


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


def bykey(refs):
    return sorted(refs, key=key)


def cvs(refs):
    return ", ".join(cv(r) for r in refs)


def src(name):
    return (TOOLS / name).read_text(encoding="utf-8")


def heb(s):
    return sum(1 for c in s if "֐" <= c <= "׿" or "יִ" <= c <= "ﭏ")


def and_list(xs):
    xs = [str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


inv, vc, om, pm = j("verse_inventory.json"), j("web_greek_verse_check.json"), j("web_greek_offset_map.json"), \
    j("pmarks_Acts.json")
dev, st, plan = j("acts_device_inventory.json"), j("acts_stage_report.json"), j("strategy_plan_Acts.json")
rp, sbl = rows("Acts_rp.txt"), rows("Acts_sbl.txt")
wraw = (BK / "Acts_web_clean.txt").read_bytes()
assert b"\r" not in wraw
web = wraw.decode("utf-8").split("\n")
web = web[:-1] if web and web[-1] == "" else web
wtext = "\n".join(web)

# ---- measured facts, each asserted where the text below states it ------------------------------------------------
assert all(d["book"] == "Acts" for d in (inv, vc, om, pm, dev, st, plan))
chap = {int(c): n for c, n in inv["chapters"].items()}
nv, nch = inv["total_verses"], len(chap)
assert inv["numbering_face"] == "WEB" and dev["numbering_face"] == "WEB" and plan["face"] == "WEB"
# the zones: nine, five kinds, every one at offset 0, each kind equal to its pmarks list
zones = om["zones"]
assert om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True
assert all(z["offset"] == 0 for z in zones)
zk = Counter(z["kind"] for z in zones)
assert set(zk) == set(KINDS)
kinds_order = list(dict.fromkeys(z["kind"] for z in zones))
zref = {k: [z["ref"] for z in zones if z["kind"] == k] for k in kinds_order}
empty, none_p, absent = pm["web_empty_verse_markers"], pm["none_prints_verses"], pm["sbl_absent_verses"]
rsf = pm["rp_separate_file"]
merged, differs, rfile = rsf["merged_verses"], rsf["differing_verses"], rsf["file"]
renum = pm["sbl_renumbered"]
assert zref["web_empty_marker"] == empty and zref["absent_in_sbl"] == absent
assert zref["rp_separate_file_only"] == merged and zref["rp_alternate_file_differs"] == differs
assert zref["sbl_renumbered"] == list(renum)
assert all(z["file"] == rfile for z in zones if z["kind"] in ("rp_separate_file_only", "rp_alternate_file_differs"))
assert all(z["sbl_ref"] == renum[z["ref"]]["sbl_ref"] for z in zones if z["kind"] == "sbl_renumbered")
zone_verses = bykey({z["ref"] for z in zones})
assert [(z["ref"], z["kind"], z["offset"]) for z in dev["numbering"]["zones"]] == [(z["ref"], z["kind"], z["offset"])
                                                                                  for z in zones]
assert {k: (v["count"], v["verses"]) for k, v in dev["totals"]["zones"].items()} == {k: (len(v), v)
                                                                                    for k, v in zref.items()}
assert dev["totals"]["printed_by_none"] == none_p
assert st["sources"]["rp_separate_csv"]["path"].endswith("/" + rfile) and st["sources"]["rp_csv"]["path"].endswith("/ACT.csv")

# the WEB extract: line classes, empty markers, verse keys
cls, cont, marker_lines, web_keys, pil_before_marker = Counter(), Counter(), [], [], []
ch = 0
for i, line in enumerate(web):
    m = re.match(r"===== ACTS (\d+) =====$", line)
    if m:
        cls["banner"] += 1
        ch = int(m.group(1))
    elif line.startswith("[v] "):
        cls["verse"] += 1
        r = "Acts.%d.%s" % (ch, re.match(r"\[v\] (\d+) ", line).group(1))
        if re.match(r"\[v\] \d+ \[fn\]$", line):
            marker_lines.append((r, line))
            if i and web[i - 1] == PIL:
                pil_before_marker.append(r)
        else:
            web_keys.append(r)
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
wf = dev["web_format"]
assert sum(cls.values()) + sum(cont.values()) == len(web) and cls["banner"] == nch == wf["chapter_banners"]
assert [r for r, _ in marker_lines] == empty
assert wf["empty_marker_lines"] == [{"verse": r, "line": ln} for r, ln in marker_lines]
assert cls["verse"] - len(marker_lines) == len(web_keys) == nv == wf["verse_lines"]
assert cls["pil_bare"] == wf["pilcrow_lines"] == len(pm["web_paragraph_starts"])
assert cls["pil_text"] == len(pm["web_paragraph_midverse"])
assert wf["continuation_lines"] == sum(cont.values()) + cls["pil_text"]

# alignment of the three witnesses
rpk = list(rp)
web_set, rp_set, sbl_set = set(web_keys), set(rp), set(sbl)
assert web_keys == [k for k in rpk if k not in set(merged)]
assert list(sbl) == [k for k in rpk if k not in set(absent) and k not in renum]
assert none_p == [r for r in empty if r not in rp_set] and not (set(none_p) & (rp_set | sbl_set | web_set))
assert merged and all(r in rp_set and r in set(empty) and r not in sbl_set and r not in web_set for r in merged)
assert all(r in rp_set and r not in sbl_set for r in absent)
assert all(r in rp_set and r in web_set and r not in sbl_set and e["sbl_ref"] in sbl_set for r, e in renum.items())
assert all(r in rp_set and r in web_set and r in sbl_set for r in differs)
assert len(rp) == nv + len(merged) and len(sbl) == len(rp) - len(set(absent) | set(renum))
assert dev["totals"]["verses"] == {"rp": len(rp), "sbl": len(sbl), "web": nv} and dev["totals"]["chapters"] == nch
assert (st["web"]["total_verses"], st["rp"]["total_verses"], st["sbl"]["total_verses"]) == (nv, len(rp), len(sbl))
assert st["web"]["chapters"] == st["rp"]["chapters"] == st["sbl"]["chapters"] == nch
assert sorted(chap) == list(range(1, nch + 1)) and min(key(r)[1] for r in rpk) == 1
assert not any(key(r)[0] > nch or key(r)[1] < 1 for r in rpk + list(sbl) + web_keys)
per = {w: Counter(key(k)[0] for k in ks) for w, ks in (("web", web_keys), ("rp", rpk), ("sbl", list(sbl)))}
assert chap == dict(per["web"]) and st["web"]["per_chapter"] == inv["chapters"]
assert len(vc["per_chapter"]) == nch and all(v == {w: per[w][int(c)] for w in ("web", "rp", "sbl")}
                                             for c, v in vc["per_chapter"].items())
assert om["per_chapter"] == vc["per_chapter"]
divergent = sorted(c for c in chap if len({per["web"][c], per["rp"][c], per["sbl"][c]}) > 1)
assert vc["divergent_chapters"] == divergent == st["numbering"]["divergent_chapters"]
nia = vc["verses_not_in_all_three"]
nia_refs = bykey(set(empty) | set(absent) | set(renum))
assert [x["ref"] for x in nia] == nia_refs == st["numbering"]["verses_not_in_all_three"]
assert all((x["web"], x["rp"], x["sbl"]) == (x["ref"] in web_set, x["ref"] in rp_set, x["ref"] in sbl_set) for x in nia)
cwf = bykey(set(empty) | set(differs))
assert [x["ref"] for x in vc["crosswalk_flags"]] == cwf and st["numbering"]["crosswalk_flags"] == vc["crosswalk_flags"]
assert st["numbering"]["identity_throughout"] is False and st["web"]["empty_verse_markers"] == empty
# a count is not a last verse: the chapters holding an interior empty marker
LV = {c: max(key(k)[1] for k in web_keys if key(k)[0] == c) for c in chap}
emp_ch = Counter(key(r)[0] for r in empty)
cnl = [c for c in sorted(chap) if chap[c] != LV[c]]
assert cnl == sorted(emp_ch) and all(LV[c] - chap[c] == emp_ch[c] for c in cnl)
assert all(key(r)[1] < LV[key(r)[0]] for r in empty)                  # every empty marker stands inside its chapter
ranked = sorted(chap.items(), key=lambda kv: (-kv[1], kv[0]))
longest, second = ranked[0], [c for c, n in ranked[1:] if n == ranked[1][1]]
lo = min(chap.values())
shortest = [c for c, n in sorted(chap.items()) if n == lo]

# acts_lib, imported by exact path (greek_lib comes with it, by exact path)
_s = spec_from_file_location("acts_lib", TOOLS / "acts_lib.py")
al = module_from_spec(_s)
_s.loader.exec_module(al)
K = lambda refs: frozenset(key(r) for r in refs)
assert al.WEB_EMPTY == K(empty) and al.NONE_PRINTS == K(none_p) and al.RP_SEPARATE_ONLY == K(merged)
assert al.RP_SEPARATE_DIFFERS == K(differs) and al.RP_SEPARATE_FILE == rfile and al.SBL_ABSENT == K(absent)
assert al.SBL_RENUMBERED == {key(r): key(e["sbl_ref"]) for r, e in renum.items()}
assert al.WEB_VERSES == K(web_keys) and al.RP_VERSES == K(rpk) and al.SBL_VERSES == K(sbl)
assert al.VERSE_COUNT == chap and al.LAST_VERSE == LV and al.TOTAL_VERSES == nv and al.GREEK_TOTAL_VERSES == len(rp)
assert tuple(al.SPACES) == ("web", "rp", "sbl") and al.SIGLA == SIGNS[:6] and al.DOUBLE_BRACKETS == BRK
LIB_EXPORTS = ("WEB_VERSES", "RP_VERSES", "SBL_VERSES", "VERSE_COUNT", "LAST_VERSE", "WEB_EMPTY", "NONE_PRINTS",
               "RP_SEPARATE_ONLY", "RP_SEPARATE_DIFFERS", "SBL_ABSENT", "SBL_RENUMBERED", "web_prints", "rp_prints",
               "sbl_prints", "web_to_greek", "greek_to_web", "sbl_ref", "REF", "SPACES")
assert all(hasattr(al, n) for n in LIB_EXPORTS)
assert all(al.web_to_greek(*key(r)) is None for r in empty) and all(al.greek_to_web(*key(r)) is None for r in merged)
assert all(al.sbl_ref(*key(r)) == key(e["sbl_ref"]) for r, e in renum.items())

rp_tok = sum(len(t.split()) for t in rp.values())
sbl_tok = sum(len(t.split()) for t in sbl.values())
hosts = {e["sbl_ref"]: r for r, e in renum.items()}
rp_cmp = lambda k: rp[k] + " " + rp[hosts[k]] if k in hosts else rp[k]
diff = bykey(k for k in sbl if al.skeleton(rp_cmp(k)) != al.skeleton(sbl[k]))
assert diff == bykey(pm["rp_sbl_differences"]) and len(diff) == dev["totals"]["rp_sbl_differing_verses"]
ren_r, ren_e = next(iter(renum.items()))
assert len(renum) == 1
ren_h = ren_e["sbl_ref"]
assert (len(rp[ren_r].split()), len(sbl[ren_h].split()), len(rp[ren_h].split())) == (
    ren_e["rp_moved_words"], ren_e["sbl_host_words"], ren_e["rp_host_words"])
assert (al.skeleton(rp_cmp(ren_h)) == al.skeleton(sbl[ren_h])) is ren_e["sbl_host_equals_rp_host_plus_moved_at_skeleton"]
assert (ren_h in diff) is (not ren_e["sbl_host_equals_rp_host_plus_moved_at_skeleton"])
assert " ".join(al.skeleton(sbl[ren_h]).split()).endswith(" ".join(al.skeleton(rp[ren_r]).split()))
sign_v = {k for k, v in sbl.items() if set(SIGNS) & set(v)}
nsigns = sum(1 for v in sbl.values() for c in v if c in SIGNS)
assert (nsigns, len(sign_v)) == (dev["totals"]["sbl_critical_signs"]["signs"], dev["totals"]["sbl_critical_signs"]["verses"])
assert set(pm["sbl_variant_sites"]) == sign_v and st["sbl"]["apparatus_sigla_MEASURED"]["verses_carrying_any"] == len(sign_v)
assert not (sign_v - set(sbl))
sign_chars = Counter(c for v in sbl.values() for c in v if c in SIGNS)
assert st["sbl"]["apparatus_sigla_MEASURED"]["chars"] == {"U+%04X" % ord(c): n for c, n in sign_chars.items()}
in_span = dev["totals"]["sbl_hits_with_a_sign_inside_the_span"]
SINGLETONS = {Q037E: ";", ANO: "·"}


def nfc_mod(v):
    for a, b in SINGLETONS.items():
        v = v.replace(a, b)
    return v


assert all(ud.normalize("NFC", v) == nfc_mod(v) for v in list(rp.values()) + list(sbl.values()))
sing = {w: {a: (sum(v.count(a) for v in t.values()), bykey(k for k, v in t.items() if a in v)) for a in SINGLETONS}
        for w, t in (("rp", rp), ("sbl", sbl))}
rp_semi = sum(v.count(";") for v in rp.values())
sbl_semi = sum(v.count(";") for v in sbl.values())
assert sing["rp"][Q037E][0] == 0 and sing["sbl"][Q037E][0] == 0    # stated: neither witness carries U+037E
nbrk = sum(s.count(c) for s in (wtext, *rp.values(), *sbl.values()) for c in BRK)
assert nbrk == 0                                   # no Acts witness carries a double bracket
# absences (fabrication list)
for s in (wtext, *rp.values(), *sbl.values()):
    assert heb(s) == 0
assert not re.search("selah", wtext, re.I) and not any(SELA in v.lower() for v in list(rp.values()) + list(sbl.values()))
assert not any(c in SIGNS or c in BRK or c in (Q037E + PIL) for v in rp.values() for c in v)
assert not any(k in pm for k in ("pe_samekh", "ketiv_qere", "paseq", "puncta", "special_letters", "selah"))
assert not any(k in pm for k in ("rp_pa_alternate_verses", "rp_pa_alternate_note", "doxology_note"))
starts, mid = pm["rp_paragraph_starts"], pm["rp_paragraph_midverse"]
assert set(st["rp"]["pilcrow_verses"]) == set(starts) | set(mid)
both = bykey(set(starts) & set(mid))

t = pm["tally"]
TALLY = (("rp_paragraph_starts", starts), ("rp_paragraph_midverse", mid),
         ("web_paragraph_starts", pm["web_paragraph_starts"]), ("web_paragraph_midverse", pm["web_paragraph_midverse"]),
         ("sbl_variant_site_verses", pm["sbl_variant_sites"]), ("rp_sbl_difference_verses", pm["rp_sbl_differences"]),
         ("web_footnote_verses", pm["web_footnote_verses"]), ("web_empty_verse_markers", empty),
         ("none_prints_verses", none_p), ("sbl_absent_verses", absent), ("sbl_renumbered_verses", renum),
         ("rp_separate_differs", differs))
for k_, lst in TALLY:
    assert t[k_] == len(lst), k_
assert set(t) == {k_ for k_, _ in TALLY} | {"rp_and_web_agree_on_start"}
agree = len(set(starts) & set(pm["web_paragraph_starts"]))
assert agree == t["rp_and_web_agree_on_start"]
wstart_on_marker = [r for r in pm["web_paragraph_starts"] if r in set(empty)]
assert wstart_on_marker == pil_before_marker and wstart_on_marker
fn = sum(line.count("[fn]") for line in web)
assert fn == sum(pm["web_footnote_verses"].values()) == st["web"]["fn_sites"]
assert all(r in pm["web_footnote_verses"] for r in empty)          # each empty marker is one footnote verse
fn_verses_real = [r for r in pm["web_footnote_verses"] if r not in set(empty)]
web_mid_distinct = len(set(pm["web_paragraph_midverse"]))
rp_mid = bykey(mid)
apos = wtext.count(APOS)
assert apos > 0 and wtext.count("'") == 0

fam = Counter(f["family"] for f in dev["formulae"].values())
assert dev["totals"]["formulae"] == len(dev["formulae"])
pc = dev["position_census"]
csc = dev["citation_sweep_constants"]
how = dev["how_these_are_used"]
assert not any(h.startswith("RULE:") for h in how)
nhyp = sum(1 for h in how if "hypothesis" in h.lower())
sa = dev["self_assertions"]
assert sa and all(x.get("result") is True for x in sa)
pb = dev["produced_by"]
assert pb["model"] == "claude-opus-5-5" and pb["grader_role"] == "grader_fallback (OW-25)"
nkey_us = sum(1 for k in dev["formulae"] if "_" in k)
pair_fams = sorted(k[:-len("_PAIRS")] for k in csc if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS"))
assert all(f + "_SBL_ONLY_PAIRS" in csc for f in pair_fams)
assert csc["DEVICE_NO_ONSET"] == []
wso = dev["we_section_overlay"]
assert all(len(al.expand_ref_token(w["range"])) == w["verses"] for w in wso)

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
              'or bool(report["citation_sweep"].get("nfd_degraded_count", 0)))', 'nfd_hard = (norm.get("status") == "ERROR"')
assert all(h in suite_src for h in HARD_TERMS)
assert 'out_path = Path(rows).with_suffix(Path(rows).suffix + ".validator_report.json")' in suite_src
assert 'out_path.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8", newline="\\n")' in suite_src
assert "language_zones" not in members and "absent until it lands" in suite_src
FLAG_MEMBERS = ("web_quotes", "refs_mirror", "mark_symmetry", "universals", "register")
assert re.search(r'for k in \("web_quotes", "refs_mirror", "mark_symmetry",\s+"universals", "register"\)\)', suite_src)


def _ngram_struct_keys():
    tree = ast.parse(src("ngram7.py"))
    fn_ = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "prose")
    for n in ast.walk(fn_):
        if isinstance(n, ast.Compare) and isinstance(n.ops[0], ast.NotIn) and isinstance(n.comparators[0], ast.Tuple):
            return [e.value for e in n.comparators[0].elts]
    raise SystemExit("ngram7 prose() exclusion tuple not found")


def _top_assign(name, var):
    tree = ast.parse(src(name))
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(x, "id", None) == var for x in a.targets):
            return ast.literal_eval(a.value)
    raise SystemExit("%s.%s not found" % (name, var))


struct_keys = _ngram_struct_keys()
ng_src = src("ngram7.py")
ng_gate = _top_assign("ngram7.py", "GATE")
assert _top_assign("ngram7.py", "TOP_LEVEL_KEYS") == ()
lic = _top_assign("ngram7.py", "LICENCE_STRINGS")
S107_KEYS = ("year_word_but_not_a_dateline", "calendar_dates_not_datelines", "month_or_day_word_not_a_date",
             "month_or_day_substring_artifacts")
assert all(k in ng_src for k in S107_KEYS) and not any(k in dev for k in S107_KEYS)
# Rom V1 as installed (lane T4F; it replaces T4's assertion that ngram7.py carries no V1 text). The mask's call is read
# from the code: attribution_lines() must exist and device_key_pattern() must call it; main() must build the pattern
# once, before its row loop. Every clause TOOLKIT.md states about the mask is asserted here against the source.
ng_fns = {n.name: n for n in ast.parse(ng_src).body if isinstance(n, ast.FunctionDef)}


def _ng_calls(fn, callee):
    return [c for c in ast.walk(ng_fns[fn]) if isinstance(c, ast.Call) and getattr(c.func, "id", None) == callee]


if not ("attribution_lines" in ng_fns and _ng_calls("device_key_pattern", "attribution_lines")):
    raise SystemExit("REFUSED: ngram7.py's device_key_pattern() does not call attribution_lines() (Rom V1 mask absent)")
assert len(_ng_calls("main", "device_key_pattern")) == 1
for s_ in ('attr = inv.get("attribution") or {}', 'lines = [attr.get("greek"), attr.get("english")]',
           "if not all(isinstance(s, str) and s.strip() for s in lines):",
           'raise SystemExit(f"ngram7: attribution.greek or attribution.english missing from {INVENTORY.name}")',
           "return sorted(set(lines), key=lambda s: (-len(s), s))",
           'pat = re.compile("|".join(re.escape(s) for s in attribution_lines(inv)) + "|"   # Rom V1: the exact lines first',
           "+ \"|\".join(re.escape(s) for s in LICENCE_STRINGS))", "segments = [s] if no_strip else [p for q in keys_re.split(s) for p in q.split(TAG_BREAK)]",
           'TAG_FIELD, TAG, TAG_BREAK = "strong_or_hebrew_tags_used", re.compile(r"[GH][0-9]{1,5}")', "TAG.fullmatch(x)",
           "Rom V1 (2026-12-09, attempt rom_review_tooling_v1_a1#e1", "exact, case-sensitive occurrence replaced by a SEGMENT BREAK",
           "A missing or empty\nline in the inventory makes the member stop (fail closed)."):
    assert s_ in ng_src, s_
assert ng_src.index("keys_re, n_keys = device_key_pattern()") < ng_src.index("for f in args:")
attr = dev["attribution"]
assert all(isinstance(attr.get(k), str) and attr[k].strip() for k in ("greek", "english"))
attr_first = "greek" if sorted({attr["greek"], attr["english"]}, key=lambda s: (-len(s), s))[0] == attr["greek"] \
    else "english"
# the V1 test, as installed (ported from Romans' by _adapt_tools_acts_spec_ngm.py)
tn_src = src("_test_ngram7_mask.py")
tn_checks = re.findall(r'check\("(([SR]\d) [^"]+)"', tn_src)
assert [c[1] for c in tn_checks] == ["R1", "R2", "R3", "S1", "S2", "S3", "S4", "S5"], tn_checks
tn_pre = re.search(r'NEW, OLD = TOOLS / "ngram7\.py", TOOLS / "(ngram7\.py\.pre_[0-9a-f]{12})"', tn_src).group(1)
for s_ in ('SP = Path(r"', 'TOOLS = SP / "Acts" / "tools"', 'OUT = Path(sys.argv[1])', "OUT.mkdir(parents=True, exist_ok=True)",
           'ATTR = json.loads((SP / "Acts" / "acts_device_inventory.json").read_text(encoding="utf-8"))["attribution"]',
           '_names = list(dict.fromkeys(["W%d_rows.jsonl" % i for i in range(1, 13)] + ["W%02d_rows.jsonl" % i for i in range(1, 13)]))',
           'files = [SP / "Acts" / "writer" / n for n in _names if (SP / "Acts" / "writer" / n).is_file()]',
           '"status": "NOT RUN: no Acts writer rows yet (before W0); R1-R3 not counted"',
           'cmd = [sys.executable, "-B", str(tool)] + [str(f) for f in files] + (["--dump-grams"] if dump else [])',
           'f = OUT / ("syn_%s.jsonl" % tag)', "for i in range(%d):" % ng_gate, 'synth("5", EN.swapcase())',
           '(OUT / "ngram7_mask_test.json").write_text(', 'encoding="utf-8", newline="\\n")', "sys.exit(0 if ok else 1)"):
    assert s_ in tn_src, s_
ngm = {a.targets[0].id: ast.literal_eval(a.value) for a in ast.parse(src("_adapt_tools_acts_spec_ngm.py")).body
       if isinstance(a, ast.Assign)}
assert sorted(ngm) == ["KEEP", "SUBS", "TOOLS"] and ngm["TOOLS"] == ["_test_ngram7_mask.py"] == list(ngm["SUBS"]) \
    == list(ngm["KEEP"])
ngm_subs, ngm_keep = ngm["SUBS"]["_test_ngram7_mask.py"], ngm["KEEP"]["_test_ngram7_mask.py"]
assert all(new in tn_src and old not in tn_src and n_ == 1 for old, new, n_ in ngm_subs)
assert all(k in tn_src for k, _ in ngm_keep)
assert "--extra-spec PATH  adapt ONLY the tools named by that spec file's TOOLS, with its SUBS and KEEP" in src("_adapt_tools_acts.py")
assert 'INVENTORY = Path(__file__).resolve().parent.parent / "acts_device_inventory.json"' in ng_src
for flag in ("--gate", "--full-ids", "--dump-grams", "--no-key-strip"):
    assert '"%s"' % flag in ng_src

claim_fams = list(_top_assign("citation_sweep.py", "DEVICE_CLAIM_ARMED"))
clean = csc["claim_arm_candidates_measured_clean"]
assert sorted(claim_fams) == sorted(clean) and all(f in pair_fams for f in claim_fams)
other_fams = [f for f in pair_fams if f not in claim_fams]
cs_src = src("citation_sweep.py")
for s_ in ("sys.path.insert(0, str(Path(__file__).resolve().parent))", "SP = TOOLS.parent",
           'else SP / "freeze" / "frozen_rows_final.jsonl"', "THE TIER RULE: byte is required.", "zone_ref_warns",
           "sbl_sigla_stripped", "nfd_degraded", "No single capital", "horamati", "Bezae", "Western",
           "eunuch", "golden", "Boismard", "Lamouille", "Marcion", "Origen", "Rufinus", "Irenaeus", "Chrysostom",
           "Ephra?em", "Laudianus", "Mutinensis", "Harclean", "Glazier", "Gigas"):
    assert s_ in cs_src, s_
norm_src = src("normalize_greek_in_json.py")
WITNESS_FILES = _top_assign("normalize_greek_in_json.py", "WITNESSES")
assert WITNESS_FILES == ("Acts_rp.txt", "Acts_sbl.txt", "Acts_web_clean.txt", "Acts_web.usfm")
assert 'if write and stats["fixed"]:' in norm_src and norm_src.count('newline="\\n"') >= 2
cm_src = src("check_marks.py")
assert '"status": "GREEN" if not flags else "FLAGS"' in cm_src and '"status": "RED"' not in cm_src
assert '"--marks3d-selftest"' in cm_src and "24:10 is also a start" in cm_src
rt_src = src("check_role_tokens.py")
assert 'raise SystemExit("REFUSED: zero refs entries read (E-36)")' in rt_src and '"role_tokens_phase.json"' in rt_src
assert 'raise SystemExit("REFUSED: verse_inventory numbering face is not WEB")' in rt_src
assert ".get(\"phase\", \"post\")" in rt_src and ("the RP zone is {%s}" % cv(merged[0])) in rt_src
bvs_src = src("check_brief_vs_suite.py")
assert 'REPORT = Path(__file__).resolve().parent / "brief_vs_suite.v1.json"' in bvs_src
assert 'own = EZ.resolve() in BRIEF.resolve().parents' in bvs_src and '(EZ / "AUTHOR_WAVE_BRIEF.v1.md")' in bvs_src
assert '"REFUSED: brief not found: %s"' in bvs_src and '"language_zones": {"out_of_scope"' in bvs_src
ai_src = src("check_atomic_isolation.py")
assert 'else SPBOOK / "draft_rows_combined.jsonl"' in ai_src and 'out_path = SPBOOK / "review_scope.json"' in ai_src
assert 'out_path.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8", newline="\\n")' in ai_src
ad_src = src("_adapt_tools_acts.py")
assert "py_compile.compile(str(target / name), doraise=True)" in ad_src and "dst = ACTS_TOOLS / name" in ad_src
assert 'if mode == "--stage" and target.resolve() in (ACTS_TOOLS, ROM_TOOLS):' in ad_src
tm_src = src("_test_marks_tools_acts.py")
assert "Path(A.manifest).write_text(" in tm_src and 'ap.add_argument("--tools-dir", default=None)' in tm_src
assert '"predecessor_figures": figures, "results": RESULTS}, ensure_ascii=False, indent=1), encoding="utf-8", newline="\\n")' in tm_src
tt_src = src("_test_tools_acts.py")
assert "TD = tempfile.TemporaryDirectory()" in tt_src
al_src = src("acts_lib.py")
assert 'GREEK_TOOLS = SP.parent / "greek_substrate" / "tools"' in al_src and 'sys.modules["greek_lib"] = mod' in al_src
assert "its signs, or claim skeleton" in al_src
cap_src = src("cap_sweep.py")
assert "Any failure = RED." in cap_src and "v2 == LAST_VERSE.get(c1, -1)" in cap_src
assert "has_count = str(VERSE_COUNT[c1]) in prose" in cap_src and 'else "rows.jsonl"' in cap_src
assert 'r"whole[- ]chapter|chapter[- ]fallback|capped|cap\\b"' in cap_src
sw_src = src("sweep.py")
assert 'needle = norm_english(args.web).lower()' in sw_src and 'needle in norm_english(d["clean"]).lower()' in sw_src
au_src = src("_audit_book_token_transform.py")
assert 'SRC_TOOLS = BOOK_TOOLS.parent.parent / "Rom" / "tools"' in au_src and "It never writes a file." in au_src
ph_src = src("check_placeholders.py")
assert '"status": "RED" if hits else "GREEN"' in ph_src and '"status": "ERROR"' in ph_src
crm_src = src("check_refs_mirror.py")
assert '"REFUSED: this tool does verse arithmetic on the %s face' in crm_src and '"--a4-selftest"' in crm_src
assert '"REFUSED: citation regrouping changed the ARGUED VERSE SET' in crm_src
assert '"--a6-selftest"' in src("check_web_quotes.py")
gl_src = GL.read_text(encoding="utf-8")
assert 'ELISION = "\\u02bc\\u2019\\u1fbd\\u1fbf\'"' in gl_src
assert al.skeleton("αʼβ’γ᾽δ᾿ε'ζ") == "αβγδεζ"
assert al.skeleton("α;β⸀γ") == "α β γ"
assert al.skeleton("ἈΣΆς") == "ασασ"

census = {n: [i for i, l in enumerate(src(n).split("\n"), 1) if WRITE_RX.search(l)] for n in TOOL_FILES}
writers = sorted(n for n, v in census.items() if v)
assert set(writers) == EXPECTED_WRITERS, writers


def _selfcheck_list(var):
    tree = ast.parse(src("_toolkit_selfcheck.py"))
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(x, "id", None) == var for x in a.targets):
            return ast.literal_eval(a.value)
    raise SystemExit("_toolkit_selfcheck.%s not found" % var)


pred_json, pred_tk, own_py = (_selfcheck_list(v) for v in ("PREDECESSOR_JSON", "PREDECESSOR_TOOLKITS", "OWN_PY"))

# ---- the text ------------------------------------------------------------------------------------------------------
ZE, ZN, ZA = cvs(empty), cvs(none_p), cvs(absent)
ZM, ZD = cvs(merged), cvs(differs)
ZR, ZH = cv(ren_r), cv(ren_h)
ZSBLNOT = cvs(bykey(set(absent) | set(renum)))
zone_desc = "; ".join("%d `%s` (%s)" % (len(zref[k]), k, cvs(zref[k])) for k in kinds_order)
cnl_desc = "; ".join("%d: %d verses, last verse %d" % (c, chap[c], LV[c]) for c in cnl)
mk = dict(marker_lines)


def q_status(w):
    parts = []
    for a, name in ((Q037E, "U+037E GREEK QUESTION MARK"), (ANO, "U+0387 GREEK ANO TELEIA")):
        n, vv = sing[w][a]
        if n:
            parts.append("%d %s in %d verse%s (%s)" % (n, name, len(vv), "" if len(vv) == 1 else "s", cvs(vv)))
    return ("NFC except " + " and ".join(parts) + ", kept byte-faithfully: NFC would rewrite each") if parts \
        else "NFC throughout"


pl = []
P = pl.append
P("""# Acts shared verification toolkit (m8-mesh-r3, built Phase 0 by the orchestrator)

**USE these tools. Do NOT rebuild, copy, or re-derive any of them.** Every brief points here. Work in a
UNIQUELY-NAMED private subdirectory of YOUR OWN session scratchpad. Never write scratch into SP/Acts or at any
scratchpad root, and write no debug files anywhere under SP, including SP output directories during self-check.

Run everything with `PYTHONUTF8=1 python -B <tool> ...` from this directory. The tools print Greek, which the default
Windows console codec cannot encode, and `-B` keeps `__pycache__` out of SP.
""")
P("**Acts is one of the five books the Revelation session took next from the owner's stress-first queue (OW-32), with"
  " Hebrews, Matthew, Mark and Luke; its grant is OW-48, on OW-36's terms.** Its witnesses are Greek: RP primary and"
  " SBLGNT secondary (OW-31), with the WEB as the English face. Acts' numbering is NOT identity throughout, though no"
  " verse moves: the WEB prints empty, footnote-only verse markers at %s; RP prints %s only from a separate file; SBLGNT"
  " prints no %s and prints the words of %s at the end of its %s. Under OW-25 every role runs on claude-opus-5-5 and"
  " is recorded as `grader_fallback`. That is a recorded downgrade, not an equivalence. Fable reviews each book at the"
  " campaign's end (OW-28) and has no role in Acts unless the owner says so in Acts' own chat (OW-48).\n" % (
      and_list([cv(r) for r in empty]), ZM, " or ".join(cv(r) for r in absent), ZR, ZH))
P("""The sections from "Book facts" through "Data files" are GENERATED by the orchestrator's script (`gen_toolkit_acts.py`)
from the Acts artifacts named beside each figure; no figure there was typed in. `_toolkit_selfcheck.py` re-checks the
pinned ones (TOOLKIT_PINS). No figure in this file comes from another book unless the text labels it as lineage.

---

## Book facts (Phase 0 verified: trust these, do not re-derive)
""")
P("**%d verses / %d chapters on the WEB face; RP prints %d and SBLGNT %d** (RP adds %s, from its separate file; SBLGNT"
  " has no %s; `../web_greek_verse_check.json`). Longest chapter: %d (%d vv), then %s (%d). Shortest: %s (%d vv)."
  " Chapter counts are on the WEB face (`../verse_inventory.json`), and a count is not a last verse (see Numbering)." % (
      nv, nch, len(rp), len(sbl), ZM, and_list([cv(r) for r in bykey(set(absent) | set(renum))]), longest[0],
      longest[1], " and ".join(map(str, second)), ranked[1][1], ", ".join(map(str, shortest)), lo))
P("")
P("## Numbering\n")
P("- **Not identity, but no verse moves** (`../web_greek_offset_map.json`: `identity_throughout` false,"
  " `ref_offset_zero_throughout` true). Its %d zones, of %d kinds, each at offset 0: %s. They part the faces at %d"
  " verses (%s). The map's `obligation_on_consumers`, verbatim: \"%s\"" % (
      len(zones), len(zk), zone_desc, len(zone_verses), cvs(zone_verses), om["obligation_on_consumers"]))
P("- **A WEB ref is the RP ref in all %d WEB verses, and the SBLGNT ref wherever SBLGNT prints the verse under that"
  " number; no dual is written** (`../pmarks_Acts.json` `numbering`). Three ref spaces, `web:`, `rp:` and `sbl:`"
  " (`acts_lib.REF`, `acts_lib.SPACES`); every ref in the Phase 0 artifacts is on the WEB face." % nv)
P("- **%s are no verses of the book.** The WEB extract carries a line `[v] N [fn]` at each (%s): a verse marker"
  " carrying only a footnote. No witness prints either verse (`../pmarks_Acts.json` `none_prints_verses`;"
  " `printed_by_none` in the device inventory). `citation_sweep.py` makes a ref to either RED on every face, and"
  " `check_marks.py` flags a mark claim of any type at either." % (
      " and ".join(cv(r) for r in none_p), "; ".join("`%s` at %s" % (mk[r], cv(r)) for r in none_p)))
P("- **%s: WEB prints an empty marker, RP prints it only from its separate file `%s`, and SBLGNT prints nothing.** The"
  " WEB line there is `%s`. `greek_lib` merges the verse into `../Acts_rp.txt`; the pmarks note REPORTS that RP's main"
  " file `ACT.csv` lacks it (`../pmarks_Acts.json` `rp_separate_file`). `rp:` %s is a verse; `web:` and `sbl:` %s are"
  " not." % (ZM, rfile, mk[merged[0]], ZM, ZM))
P("- **%s: RP's separate file prints its own text of them**, which differs from the main file's; the RP face keeps the"
  " main file's (`rp_separate_file.differing_verses`, zone kind `rp_alternate_file_differs`; `rp_separate_differs` %d"
  " in the tally). The separate file's own text of them is not staged for reading here." % (
      " and ".join(cv(r) for r in differs), t["rp_separate_differs"]))
P("- **%s is printed by SBLGNT at the end of its %s**: WEB and RP print it as a verse; SBLGNT has no %s"
  " (`sbl_renumbered`). `sbl:Acts.%s` names no SBLGNT verse; WEB %s pairs with `sbl:Acts.%s`. RP %s has %d words,"
  " SBLGNT %s %d and RP %s %d (`../pmarks_Acts.json` `sbl_renumbered`, re-counted here); SBLGNT's %s ends with RP %s's"
  " words at the skeleton, and RP %s + %s %s SBLGNT %s there (MEASURED here)." % (
      ZR, ZH, ZR, ZR.replace(":", "."), ZR, ZH.replace(":", "."), ZR, ren_e["rp_moved_words"], ZH,
      ren_e["sbl_host_words"], ZH, ren_e["rp_host_words"], ZH, ZR, ZH, ZR,
      "equals" if ren_e["sbl_host_equals_rp_host_plus_moved_at_skeleton"] else "does not equal", ZH))
P("- **%s is absent in SBLGNT, never a disagreement.** WEB and RP print it; SBLGNT does not (`sbl_absent_verses`, which"
  " also names %s). A row holding it quotes RP and discloses the SBLGNT absence." % (
      cvs([r for r in absent if r not in set(merged)]), ZM))
P("- **A count is not a last verse.** In chapters %s the WEB count is less than the last verse number (%s), because an"
  " empty marker stands inside each. Every per-chapter figure and every membership test goes through `acts_lib`'s"
  " explicit sets: `VERSE_COUNT` (a count), `LAST_VERSE` (the highest WEB number), `WEB_VERSES`, `RP_VERSES` and"
  " `SBL_VERSES`." % (and_list(cnl), cnl_desc))
P("- **Divergent chapters (counts differ between witnesses): %s; verses not in all three witnesses: %d (%s)**"
  " (`../web_greek_verse_check.json`); its crosswalk flags are %s.\n" % (
      divergent, len(nia), cvs(nia_refs), cvs(cwf)))
P("## Witnesses\n")
P("- **RP, primary** (OW-31): `../Acts_rp.txt`, %d lines, %d whitespace tokens (%s merged from `%s`). **SBLGNT,"
  " secondary**: `../Acts_sbl.txt`, %d lines, %d whitespace tokens. Swete is an OT reference text and plays no part"
  " here." % (len(rp), rp_tok, ZM, rfile, len(sbl), sbl_tok))
P("- **RP and SBLGNT wording differ in %d verses** after the skeleton (`pmarks_Acts.json` `rp_sbl_differences`, over"
  " the %d verses SBLGNT prints, %s compared as RP %s + %s). Where they differ, disclose both and argue from neither"
  " alone." % (len(diff), len(sbl), ZH, ZH, ZR))
P("- **SBLGNT carries %d inline critical signs over %d verses** (%s; kept in the bytes). The skeleton turns a sign"
  " into a space. A quotation that crosses a sign matches SBLGNT byte-exact only when it carries the sign; written"
  " without it, it stands only once the signs are removed, which the normalizer counts `sbl_unsigned` (not a defect)"
  " and `citation_sweep.py` accepts as `sbl_sigla_stripped`. The device inventory reports %d formula-verse pairs with a"
  " sign inside the matched span, and %d that would be missed if signs were glued (`../acts_device_inventory.json`"
  " totals, the file's own count)." % (nsigns, len(sign_v), ", ".join(
      "U+%04X %d" % (ord(c), sign_chars[c]) for c in SIGNS if sign_chars[c]), in_span["formula_verse_pairs"],
      in_span["would_be_missed_if_signs_were_glued"]))
P("- **No Acts witness carries a double bracket**: U+27E6 and U+27E7 occur %d times over `../Acts_rp.txt`,"
  " `../Acts_sbl.txt` and `../Acts_web_clean.txt`." % nbrk)
P("- Hebrew-block characters in the Greek witnesses and the WEB extract: 0.\n")
P("### Fabrication classes for Acts (fabrications; RED where `citation_sweep.py` says so, FLAGS where"
  " `check_marks.py` does)\n")
P("""Every byte-level absence below (code points, words, keys and verses) was byte-swept by the generator of this file over `../Acts_rp.txt`, `../Acts_sbl.txt` and
`../Acts_web_clean.txt` (LF bytes, no CR) and `../pmarks_Acts.json`; it refuses to write the file if one fails.

- **The Hebrew-witness device layers have no site in Acts.** `../pmarks_Acts.json` carries no PE/SAMEKH, Ketiv/Qere,
  paseq, puncta, special-letter or selah key; the three extracts hold zero Hebrew code points; "selah" occurs zero
  times in the WEB and the letters sigma-epsilon-lambda-alpha zero times in either Greek witness. `check_marks.py`
  keeps those rule ids over EMPTY inventories: a positive claim of any of them is FLAGGED there, and a denial passes.
  `check_marks.py` reports only GREEN or FLAGS, and the suite runs it as `mark_symmetry`, a triage member, not a HARD
  one. `citation_sweep.py`'s Hebrew claim arms are RED on a positive claim in a ref annotation. Do not port a
  Hebrew-book claim shape into an Acts row.
- **There is no chapter NCH1 and no verse 0.** A `boundary_evidence_refs` entry outside the book's chapter and verse
  ranges, in any of the three spaces, is RED in `citation_sweep.py` (REFS arm).
- **No witness prints ZNONE.** The WEB lines there are footnote markers. Quote nothing from them and cite nothing to
  them; what other witnesses print there (the eunuch's confession among it) is cross-tradition: prose only
  (`citation_sweep.py` CROSS arm).
- **The WEB prints no ZM, and SBLGNT prints no ZSBLNOT.** A `web:` ref to ZM, or an `sbl:` ref to any of ZSBLNOT, is
  a fabrication; the absence is disclosed, never argued as a variant reading. RP's ZM comes only from its separate
  file: disclose that, and never present it as the main file's text. An `sbl:` binding whose every verse is unprinted
  cannot bind a Greek quote.
- **RP's separate file's own ZD is not staged for reading.** A row that quotes or characterises that wording as if
  measured is a fabrication; the staged RP text of ZD is the main file's.
- **Cross-tradition material is metadata, never evidence.** The Western text and Codex Bezae, papyri (the Acts papyri
  among them), majuscules and their sigla, minuscules, versions, fathers' citations, other critical editions (the
  Textus Receptus among them) and the Septuagint (Swete is reference-only, OW-35) may stand in prose and never in
  `boundary_evidence_refs` (`citation_sweep.py` CROSS arm, E-23, which catches only the names, sigla, numbers and
  phrases of its closed list; any other witness in `boundary_evidence_refs` is a review-lane duty). RP and SBLGNT are
  the book's own witnesses.
- **The Old Testament wording behind a quotation is not an Acts witness.** Where a speech quotes Scripture, the Hebrew
  or Septuagint form of the source is in neither staged witness and no tool here can verify it. Quote the RP (and
  disclose the SBLGNT reading where they differ); name the source in prose only.
- **The SBLGNT apparatus is not read.** It stays local (OW-35, set B2) and no tool or brief opens it. A sign's presence
  at a verse is in `../pmarks_Acts.json` (`sbl_variant_sites`); WHICH manuscripts stand behind a sign is not derivable
  from any staged file, so a row that names them as if measured is a fabrication.
- **RP carries no critical sign, no double bracket, no U+037E and no pilcrow in its text.** A claim that the RP marks a
  variant is false on the bytes. RP's paragraph marks were removed into `../pmarks_Acts.json`.
""".replace("NCH1", "%d" % (nch + 1)).replace("ZNONE", " or ".join(cv(r) for r in none_p))
  .replace("ZSBLNOT", and_list([cv(r) for r in bykey(set(absent) | set(renum))]).replace(" and ", " or "))
  .replace("ZM", ZM).replace("ZD", " and ".join(cv(r) for r in differs)))
P("### Disclosure inventories (`../pmarks_Acts.json`, WEB = Greek face)\n")
P("- **RP paragraph starts: %d**, plus %d mid-verse (%s; %s also a start); **WEB paragraph starts: %d**, plus %d"
  " mid-verse entries in %d distinct verses; the two agree on %d starts. One WEB start is keyed at the empty marker %s"
  " (the WEB extract has a bare `¶` line just before that marker line); the count above includes it, as the file"
  " holds it. Whether that start counts, or belongs to the next verse, is open for Fable's end review. Edition"
  " paragraphing and translation formatting are tier-4 evidence and never drive a boundary (E-23)." % (
      len(starts), len(mid), cvs(rp_mid), cvs(both), len(pm["web_paragraph_starts"]),
      len(pm["web_paragraph_midverse"]), web_mid_distinct, agree, cvs(wstart_on_marker)))
P("- **SBLGNT variant-site verses: %d** (`sbl_variant_sites`). A variant site is disclosed, never argued from alone."
  % len(pm["sbl_variant_sites"]))
P("- **RP/SBLGNT difference verses: %d** (`rp_sbl_differences`)." % len(pm["rp_sbl_differences"]))
P("- **WEB empty verse markers: %d** (%s, `web_empty_verse_markers`); **printed by no witness: %d** (%s,"
  " `none_prints_verses`); **SBLGNT-absent verses: %d** (%s); **SBLGNT-renumbered: %d** (%s, in SBLGNT's %s); **RP"
  " separate-file verses: %d merged** (%s) **and %d differing** (%s)." % (
      len(empty), ZE, len(none_p), ZN, len(absent), ZA, len(renum), ZR, ZH, len(merged), ZM, len(differs), ZD))
P("- **WEB footnote verses: %d**, carrying %d `[fn]` marks; %d of the verses are the empty markers (%s), so %d are"
  " verses of the book.\n" % (len(pm["web_footnote_verses"]), fn, len(empty), ZE, len(fn_verses_real)))
P("### DEVICE SPINE (`../acts_device_inventory.json`, WEB = Greek face)\n")
P("- **%d formula keys in %d families** (%s). Each entry gives its pattern, RP and SBLGNT counts and verses, witness"
  " disagreements, positions and quotes." % (len(dev["formulae"]), len(fam),
                                            ", ".join("%s %d" % (f, n) for f, n in sorted(fam.items()))))
P("- Position census (RP / SBLGNT): %s. A sentence-start position rests on the edition's punctuation." % "; ".join(
    "%s %d / %d" % (k.replace("_", " "), pc["rp"][k], pc["sbl"][k]) for k in sorted(pc["rp"])))
P("- `citation_sweep_constants`: %d keys, %d `<FAMILY>_PAIRS` sets each with its `_SBL_ONLY_PAIRS` set;"
  " `DEVICE_NO_ONSET` has %d entries; the measured-clean claim-arm candidates are %s. Reading candidates: %d. Its %d"
  " self-assertions are all recorded as holding (`result: true`, the file's own report). It was produced by `%s` on"
  " %s, grader_fallback (OW-25)." % (
      len(csc), len(pair_fams), len(csc["DEVICE_NO_ONSET"]), " and ".join(clean), len(dev["reading_candidates"]),
      len(sa), pb["execution_id"], pb["model"]))
P("- `we_section_overlay` reports where family hits fall in %d \"we\" ranges (%s); the verse counts are re-counted"
  " here over the WEB verse set. `romans_key_crosswalk` maps Romans' inventory keys to Acts' (lineage, not an Acts"
  " fact)." % (len(wso), "; ".join("%s, %d vv" % (w["range"], w["verses"]) for w in wso)))
P("\n**How to use the spine** (%d lines, %d of them naming a hypothesis to test, verbatim from the file):" % (
    len(how), nhyp))
for h in how:
    P("- " + h)
P("\n---\n")
P("## Reconciled strategy (`../book_strategy_Acts.md` + `../strategy_plan_Acts.json`)\n")
P("The plan is machine-readable and checked by `../_validate_strategy_acts.py`. The tables below are generated from the"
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
# the orchestrator's correction file (built by script from the K1/K2/K1C review records): its notes print here, and
# its exact corrections apply to the finished text below, each exactly once
CORR = json.loads((BK / "toolkit_review" / "toolkit_corrections.v1.json").read_text(encoding="utf-8"))
for n_ in CORR["notes"]:
    if n_["after"] == "scrutiny_targets":
        P(n_["text"])
P("\n**Zone dispositions** (%d; the plan's):" % len(plan["zone_dispositions"]))
for z in plan["zone_dispositions"]:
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
P("| `../Acts_rp.txt` | RP, `Acts.C.V\\ttext`, %d lines, %s; pilcrows removed (they live in `../pmarks_Acts.json`); %s"
  " merged from `%s` |" % (len(rp), q_status("rp"), ZM, rfile))
P("| `../Acts_sbl.txt` | SBLGNT, same format, %d lines (no %s), critical signs kept, %s |" % (
    len(sbl), cvs(bykey(set(absent) | set(renum))), q_status("sbl")))
P("| `../Acts_web.usfm` | the WEB member verbatim (digest recorded in the stage report); no tool here reads it, and"
  " `normalize_greek_in_json.py` refuses it as an argument |")
P("| `../Acts_web_clean.txt` | WEB extract, %d lines. By prefix: %d `===== ACTS N =====` banners, %d `[v] N` lines"
  " (one per verse, plus the %d empty markers %s, which open no verse), `¶` paragraph lines (%d bare and %d carrying"
  " text), continuation lines that open with a space and a vertical bar (%s), and %d blank lines. The classes sum to"
  " the line count; the device inventory's `continuation_lines` (%d) counts the vertical-bar lines and the `¶` lines"
  " carrying text together. `[fn]` marks %d note sites. Apostrophes are U+2019 (%d of them; no U+0027). |" % (
      len(web), cls["banner"], cls["verse"], len(marker_lines), "; ".join("`%s` at %s" % (ln, cv(r))
                                                                         for r, ln in marker_lines),
      cls["pil_bare"], cls["pil_text"], "; ".join("%s %d" % (k, n) for k, n in sorted(cont.items())), cls["blank"],
      wf["continuation_lines"], fn, apos))
P("| `../acts_device_inventory.json` | the device spine above, with verse lists and the citation-sweep constants |")
P("| `../acts_stage_report.json` | source paths and digests (RP's main file `ACT.csv` and separate file `%s`) and the"
  " staging counts |" % rfile)
P("| `../pmarks_Acts.json` | paragraphing, SBLGNT variant sites, RP/SBLGNT differences, every numbering exception (empty"
  " markers, printed by none, RP's separate file, SBLGNT's absences and renumbering), WEB footnotes, tally |")
P("| `../strategy_plan_Acts.json` | the machine-readable strategy plan, checked by `../_validate_strategy_acts.py` |")
P("| `../verse_inventory.json` | per-chapter WEB counts, total %d (WEB face); a count, not a last verse number |" % nv)
P("| `../web_greek_offset_map.json` | the crosswalk: %d zones of %d kinds, all at offset 0 |" % (len(zones), len(zk)))
P("| `../web_greek_verse_check.json` | per-chapter counts in all three witnesses; divergent = %s |" % divergent)
P("| `../book_strategy_Acts.md` | the reconciled book strategy |\n")
# ---- lane T4F: the V1 mask and its test, every clause asserted above against the source ------------------------------
attr_v1 = (
    "**Rom V1 attribution mask.** `attribution_lines()` reads `attribution.greek` and `attribution.english` of"
    " `../acts_device_inventory.json` at run time; if either is missing, not a string or blank, the tool stops (fail"
    " closed: `SystemExit` with a message naming the inventory, no report printed). `main()` builds the pattern before it"
    " reads any row, so the stop comes even with no file argument. Each exact, case-sensitive occurrence of either line is"
    " a SEGMENT BREAK, as a device key is; the two lines are tried longest first (here the %s line) and ahead of the"
    " device keys and the licence strings, so the whole Greek line is masked, not only its licence substrings, and no"
    " 7-gram holds a token of either exact line. A salted, shortened or re-cased line is not matched and counts as prose."
    " `--no-key-strip` turns the mask off with the key strip (the lines are still read and still required). The test is"
    " `_test_ngram7_mask.py` below; its real-row arm is NOT RUN before W0, and no ngram7 count on real rows is relied on"
    " before then." % attr_first)
tn_names = "; ".join("%s" % c[0] for c in tn_checks)
t4f_rows = [
    "| `_test_ngram7_mask.py OUT_DIR` | the V1 mask test, ported from Romans' by `_adapt_tools_acts_spec_ngm.py`. Its code"
    " names SP by an absolute path, so it always reads the INSTALLED `SP/Acts/tools` and `SP/Acts/acts_device_inventory.json`,"
    " whichever copy of it runs. It runs the pre-V1 pre-image `%s` (kept beside the tool under E-44) and the installed"
    " `ngram7.py` side by side as subprocesses (`python -B`, with `--dump-grams` for the pair checks). SYNTHETIC arm, run"
    " every time: %d rows per case (the gate), unique filler per row, checks S1-S5. REAL arm, checks R1-R3, over Acts'"
    " writer rows `SP/Acts/writer/W<n>_rows.jsonl` and `W<0n>_rows.jsonl` for n up to 12, taking only the files that"
    " exist: before W0 none does, so it prints `NOT RUN` and R1-R3 are not counted. The checks, as its code names them:"
    " %s. It creates OUT_DIR, writes `syn_1.jsonl` to `syn_5.jsonl` and `ngram7_mask_test.json` there (LF), prints PASS"
    " or FAIL per check, and exits 0 only when every check it ran holds. Point OUT_DIR into your own scratch |"
    % (tn_pre, ng_gate, tn_names)]


# ---- lane T4F, item 2: the nine tools T4 left to their docstrings, and the V1 port spec; every clause asserted here ---
def _has(name, *needles):
    s = src(name)
    for x in needles:
        assert x in s, (name, x)
    return s


for t_, m_ in (("check_web_quotes", "web_quotes"), ("check_refs_mirror", "refs_mirror"),
               ("check_universals", "universals"), ("check_register", "register")):
    assert t_ in suite_src and m_ in members and m_ in FLAG_MEMBERS, t_
assert "unique filler per row" in tn_src and len(ast.parse(src("_adapt_tools_acts_spec_ngm.py")).body) == 4
_has("_adapt_tools_acts_spec_ngm.py", "port Romans' _test_ngram7_mask.py to Acts",
     "The pre-image is the pre copy campaign/_replace_inplace.py leaves when Acts' ngram7.py is replaced",
     "cleared for the adapter books by the main M8 session")
assert '"--install"' in ad_src or "--install DIR" in ad_src
a6min = _top_assign("check_web_quotes.py", "A6_MIN_WORDS")
_has("check_web_quotes.py", "Usage: check_web_quotes.py file1.json [file2.jsonl ...]   |   check_web_quotes.py --selftest",
     "Every WEB check here reads Acts_web_clean.txt through acts_lib.load_verse_maps.", "verbatim (ellipsis-aware",
     "one-verse slack on each side", "a one-word curly double quote with no web: ref", "skipped by the VERBATIM arm",
     " e15a UNBALANCED/BROKEN CURLY PAIRING per string field", " e15b GREEK INSIDE CURLY DOUBLE QUOTES",
     " e15c WEB TEXT IN STRAIGHT DOUBLE QUOTES near a web: ref", " span of 3+\n      English words",
     "A6 (#e12 ruling): content decides a quotation, not a delimiter", "names no WEB verse and verifies nothing",
     "widened neighbor steps over", "neighbor_only_warns", "(Acts has no such chapter)", 'if "--selftest" in sys.argv[1:]:',
     "with tempfile.TemporaryDirectory() as td:", '"status": "GREEN" if not flags else "FLAGS"}', "return 1 if flags else 0",
     'if "--a6-selftest" in sys.argv:')
_has("check_refs_mirror.py", 'def main() -> int:\n    _assert_declared_face("WEB")',
     'if not isinstance(row, dict) or "boundary_evidence_refs" not in row:',
     "Prose fields scanned: every string field EXCEPT boundary_evidence_refs entries",
     "bare Acts.C.V tokens and bare C:V colon cites are read as WEB numbering", "token there contributes no verse either",
     "so an sbl: token at any of those contributes no verse", "for rp:%s, which RP prints only from its separate file" % ZM,
     "The unit of every flag and every count is the argued citation", "[first-1, last+1]", "far-side and never a",
     'cnt("IN_SPAN")', 'cnt("MIXED")', 'cnt("AT_SEAM", "single")', '"applied": "UNION of all boundary_evidence_refs entries"',
     "Both are computed on every citation and every disagreement is listed", '"orphan_ref_warns": orphan_warns',
     '"status": "GREEN" if not items else "FLAGS"', "return 1 if items else 0", 'if "--a4-selftest" in sys.argv:')
_has("check_universals.py", "Usage: check_universals.py file...", "Flags only / always / never / unique(ly)", "REQUIRES A DIGIT",
     "SENTENCE-SCOPED SWEEP", "same string field, +-160 chars", "DOMAIN-SIZE digits are rejected",
     "SWEEP accepts spelled numerals one..ten as digit-equivalents", "Matches inside curly-quoted WEB quotations and Greek runs are ignored",
     "s2 = GREEK_RUN.sub(_mask_greek, s)", "def sentence_of(", "Flags are candidates for review", 'if "--selftest" in sys.argv[1:]:',
     "with tempfile.TemporaryDirectory() as d:", '"status": "GREEN" if not flags else "FLAGS"}', "return 1 if flags else 0")
rg_src = _has("check_register.py", "Detects workflow/administrative language in ROW PROSE",
              "strongest_rejected_alternative, device_notes, literature_type_guess, and every",
              "element of boundary_evidence_refs, observed_substrate_signals and", "strong_or_hebrew_tags_used. Identity fields",
              "and Hebrew runs are masked first", "masked = GREEK_RUN.sub(_mask_greek, s)", "EXEMPT by campaign law: self-reference",
              "class mark_as_agent reads boundary_rationale", "the suite carries them as flags, not RED",
              'if "--selftest" in sys.argv[1:]:', '"status": "GREEN" if not flags else "FLAGS"}', "return 1 if flags else 0")
rg_win = int(re.search(r"\{0,(\d+)\}\?\\b\(\?:opens\?\|opening\|marks\?", rg_src).group(1))
assert ("followed within %d characters by a seam verb" % rg_win) in rg_src
_has("check_tiling.py", 'ap.add_argument("--range", required=True, dest="rng")', 'ap.add_argument("file", type=Path)',
     'FILE = part file ({"decisions":[...]}), rows JSONL, or list JSON.', 'a leading "web:" prefix is tolerated',
     "no gaps, no overlaps, no out-of-range verses, canonical order", "from acts_lib import expand_ref_token",
     'print(json.dumps({"status": "RED", "error": f"bad range {args.rng!r}"}))', '"status": "GREEN" if not problems else "RED"}',
     "return 1 if problems else 0")
_has("sweep.py", 'ap.add_argument("--greek")', 'ap.add_argument("--skel")', 'ap.add_argument("--web")',
     'ap.add_argument("--tokens", action="store_true",', "byte, accent-stripped, and skeleton hit-lists", "over the RP witness",
     "case-insensitive phrase over folded WEB", "has no WEB counterpart and is annotated null", "default counts are VERSE counts",
     "Pass --tokens for token", "every prose citation must NAME its unit", "--skel is a contiguous SUBSTRING search over greek_lib skeleton()",
     "applied to BOTH query and source")
ai_doc = _has("check_atomic_isolation.py", "STATUS: STAGED, NOT ARMED.", "(empty = every row goes to model review = full mesh)",
              "measures skeleton-tier content-token overlap with BOTH neighboring verses", "machine_clean", "cohesion_live",
              "Non-atomic rows and low/medium_low rows are always model-reviewed.", "the neighbor across each is the next printed verse")
ai_rate = round(100 * _top_assign("check_atomic_isolation.py", "SAMPLE_RATE"))
ai_clus = int(re.search(r"review clusters of <=(\d+) rows", ai_doc).group(1))
assert ("(%d%%, canonical order, fixed stride" % ai_rate) in ai_doc
_has("_punct_boundary_sweep.py", "Usage: _punct_boundary_sweep.py rows.jsonl [more...]",
     "driver or corroboration work in the two driver fields (boundary_rationale,", "strongest_rejected_alternative).",
     "disposition by content, never auto-suppress, never auto-fail", "for f in sys.argv[1:]:",
     '"status": "GREEN" if not flags else "FLAGS"}', "return 1 if flags else 0")
au_s = _has("_audit_book_token_transform.py", "Usage: _audit_book_token_transform.py [--lines]", 'show = "--lines" in sys.argv',
            'for ez in sorted(BOOK_TOOLS.glob("*.py")):', 'SKIP = {"acts_lib.py", Path(__file__).name}',
            "It gates nothing and classifies nothing", "authored_not_ported", "unpaired")
au_auth = next([k.value for k in a.value.keys] for a in ast.parse(au_s).body
               if isinstance(a, ast.Assign) and getattr(a.targets[0], "id", None) == "AUTHORED")
t4f_rows += [
    "| `_adapt_tools_acts_spec_ngm.py` | data only (a docstring, `TOOLS`, `SUBS` and `KEEP`; it runs nothing and writes nothing):"
    " the extra spec with which `_adapt_tools_acts.py --extra-spec PATH` (staged with `--stage DIR`, installed with"
    " `--install DIR`) ported Romans' `_test_ngram7_mask.py` to Acts. %d exact-count substitutions, each to occur once (the"
    " pre-image name, the REAL arm's docstring line, and the real-row block, made conditional on writer rows existing),"
    " and %d KEEP (the lineage line naming Rom V1). This generator asserts that every NEW text stands in the installed test,"
    " that no OLD text does, and that each KEEP line is there. Its docstring: the pre-image is the pre copy"
    " `campaign/_replace_inplace.py` leaves when Acts' `ngram7.py` is replaced |" % (len(ngm_subs), len(ngm_keep)),
    "| `check_web_quotes.py file.json [more.jsonl ...]`; `--selftest`; `--a6-selftest` | FLAGS member `web_quotes`. It reads"
    " every string field of each JSON or JSONL file, and the WEB through `acts_lib.load_verse_maps` (`../Acts_web_clean.txt`)."
    " VERBATIM arm: a curly-quoted English span near a `web:Acts.C.V` ref in the same field must be a verbatim"
    " (ellipsis-aware, punctuation-normalised) substring of the folded WEB text of that ref or range, with one verse of slack"
    " on each side; a one-word curly quote with no `web:` ref in its field is flagged (TOOLFIX-5); Greek-majority spans are"
    " skipped here and left to the E-15 arms: e15a, broken or unbalanced curly pairing in a field; e15b, Greek inside curly"
    " double quotes; e15c, three or more English words in straight double quotes that match the cited WEB text near a"
    " `web:` ref. A6 arm (#e12): a run of %d or more consecutive words that matches the cited WEB text verbatim is caught"
    " whatever its delimiter. A `web:` ref at an empty WEB marker (%s) names no WEB verse and verifies nothing, and a"
    " widened neighbour steps over the marker. The NEIGHBOR-ONLY WARN arm (`neighbor_only_warns`) is inert in Acts: no"
    " chapter has an offset. Status GREEN or FLAGS (exit 1 on FLAGS; flags are candidates for review). It writes no file;"
    " `--selftest` writes only into a temporary directory and `--a6-selftest` runs the A6 cases |" % (a6min, ZE),
    "| `check_refs_mirror.py rows.jsonl [...]`; `--a4-selftest` | FLAGS member `refs_mirror`. It REFUSES (SystemExit, before"
    " any row is read) unless `../verse_inventory.json` is on the WEB face. For each row that carries"
    " `boundary_evidence_refs`, every Acts verse argued in the row's other string fields (dotted `Acts.C.V`, `web:`, `rp:`"
    " and `sbl:` tokens, bare C:V cites read as WEB numbering, \"MT n:m\" qualifiers) must appear in those refs, ranges"
    " expanded, compared in WEB space. A bare or `web:` token at an empty WEB marker (%s) contributes no verse, nor does an"
    " `sbl:` token at %s or an `rp:` token at %s. The unit of every flag and count is the argued citation: one with a verse in"
    " [first-1, last+1] of the row's span is a worklist item (IN_SPAN, MIXED or AT_SEAM); one wholly outside is far-side,"
    " never a defect. Both mirror readings are computed (the union of all entries, which is applied, and per entry) and"
    " every disagreement is listed; orphan refs are WARNs (`orphan_ref_warns`). It REFUSES when citation regrouping would"
    " change the argued verse set. Status GREEN or FLAGS (exit 1 on FLAGS). It writes no file |" % (ZE, ZSBLNOT, ZM),
    "| `check_universals.py file [...]`; `--selftest` | FLAGS member `universals`. In authored prose it flags a universal or"
    " exclusivity word (only, always, never, unique, first, last, every, all, none, superlatives and the rest of its"
    " lexicon) that has no sweep citation in the SAME sentence. A sweep citation needs a digit (\"sweep: N\", \"N of M\","
    " \"N times\" and the like) or a spelled numeral from one to ten; a domain-size digit (\"of the 8 verses\") does not"
    " count. Matches inside curly-quoted WEB quotations and Greek runs are ignored. Flags are candidates for review, not"
    " fails. Status GREEN or FLAGS (exit 1 on FLAGS). It writes no file; `--selftest` writes only into a temporary"
    " directory. Its docstring's opening still names a window of characters in the same field; its rev-round note (b)"
    " moves the test to the sentence (`sentence_of` in the code) |",
    "| `check_register.py rows.jsonl [...]`; `--selftest` | FLAGS member `register`. It flags workflow and administrative"
    " language in the content fields of each row (`boundary_rationale`, `strongest_rejected_alternative`, `device_notes`,"
    " `literature_type_guess`, and every element of `boundary_evidence_refs`, `observed_substrate_signals` and"
    " `strong_or_hebrew_tags_used`); identity fields are never scanned. Greek runs are masked before matching"
    " (`GREEK_RUN.sub(_mask_greek, s)`; its docstring still says Hebrew runs: lineage). Self-reference (\"this unit\","
    " \"this row\") and the \"(sweep: N verses)\" shorthand are exempt. Class `mark_as_agent` (TF-1) reads"
    " `boundary_rationale`, `strongest_rejected_alternative` and `device_notes` sentence by sentence and flags a pilcrow,"
    " paragraph mark, sign, chapter division or verse division followed within %d characters by a seam verb, unless the"
    " sentence says the mark informs or decides nothing. Flags are triage candidates, never RED. Status GREEN or FLAGS"
    " (exit 1 on FLAGS). It writes no file; `--selftest` runs its selftest |" % rg_win,
    "| `check_tiling.py FILE --range Acts.C.V-Acts.C.V` | FILE is a part file (`{\"decisions\": [...]}`), rows JSONL or a JSON"
    " list; spans are each decision's `span` (`Acts.C.V-Acts.C.V` or one verse; a leading `web:` is tolerated), and it"
    " imports `acts_lib.expand_ref_token`. `--range` is required. The decisions must tile the WEB range exactly: no gaps, no"
    " overlaps, no verse outside the range, canonical order (WEB numbering). A malformed `--range` prints RED with the"
    " error. Status GREEN or RED (exit 1 on RED). It writes no file |",
    "| `sweep.py --greek Q`, `--skel Q` or `--web Q`, with `--tokens` | backs a universal or exclusivity claim: it prints counts"
    " and verse refs and gates nothing. `--greek`: byte, accent-stripped and skeleton hit lists over RP; `--skel`: a"
    " contiguous substring search over greek_lib `skeleton()` forms of query and source, not a lemma search; `--web`: a"
    " case-insensitive phrase over the WEB (`norm_english` of the query and of each verse, both lowercased). `--greek` and"
    " `--skel` refs are RP refs, each annotated with its WEB counterpart (the same numbers; RP's separate-file %s has none"
    " and is annotated null); `--web` refs are WEB refs. Counts are VERSES with at least one hit unless `--tokens` adds"
    " token totals, and every prose citation must name its unit. It writes no file |" % ZM,
    "| `check_atomic_isolation.py [rows.jsonl]` | STAGED, NOT ARMED: its docstring pins `ATOMIC_TYPES` only after an owner"
    " gate, and empty means every row goes to model review. For each atomic-typed row it measures skeleton-tier"
    " content-token overlap with both neighbouring WEB verses (over the verses WEB prints, so the neighbour across an empty"
    " marker is the next printed verse; the Greek from `../Acts_rp.txt`): `machine_clean` or `cohesion_live`; non-atomic"
    " rows and low or medium_low rows are always model-reviewed. It emits the scoped review set: the mandatory rows plus a"
    " deterministic stride sample of %d%% of the machine_clean rows, in review clusters of at most %d rows, canonical order."
    " With no argument it reads `../draft_rows_combined.jsonl`; its write site is below |" % (ai_rate, ai_clus),
    "| `_punct_boundary_sweep.py rows.jsonl [...]` | E-23 FLAGS sweep: it flags translation-layer punctuation, paragraphing"
    " or capitalisation language doing driver or corroboration work in `boundary_rationale` and"
    " `strongest_rejected_alternative`. Flags are candidates for a model lane's triage, never auto-suppressed and never"
    " auto-failed. Status GREEN or FLAGS (exit 1 on FLAGS). It writes no file |",
    "| `_audit_book_token_transform.py [--lines]` | report-only (it gates nothing and classifies nothing): it pairs each Acts"
    " tool except `acts_lib.py` and itself with its source in `Rom/tools` (the file of the same name, else the name the"
    " adapter's book-token transform gives) and reports per file the source lines carrying a Romans token, how many the Acts"
    " copy changed or kept, every Acts line still naming the predecessor, and every Acts line pairing an Acts token with a"
    " lineage word; %s, written for Acts, %s reported as `authored_not_ported`, and any other file with no source as"
    " `unpaired`. **It globs `Acts/tools/*.py` (`BOOK_TOOLS.glob`), a directory listing under E-19: run it only where a"
    " brief allows that listing.** `--lines` is its only option. It writes no file |" % (
        and_list(["`%s`" % k for k in au_auth]), "is" if len(au_auth) == 1 else "are")]
census_txt ="; ".join("`%s` (lines %s)" % (n, ", ".join(map(str, census[n]))) for n in writers)
P("""## Staged tools (Tier-0, m8-mesh-r3)

The tools were ported from Romans' by `_adapt_tools_acts.py` (base spec `_adapt_tools_acts_spec.py`, with the extra
specs `_adapt_tools_acts_spec_t1.py` and `_adapt_tools_acts_spec_t3.py` of lanes T1 and T3); `acts_lib.py` was ported by
hand from Romans' library. In the installed code, `sweep.py --web` compares the query's `norm_english` form with
`norm_english` of each WEB verse's text, both lowercased, and `check_atomic_isolation.py`, `run_validator_suite.py` and
`_test_marks_tools_acts.py` write their reports with `newline="\\n"` (LF). `ngram7.py` carries Romans' V1 attribution
mask (Rom V1, cleared for the books that adapt Romans' tools by the main M8 session on 2026-12-09 and installed in Acts
by the orchestrator; its row below and `_test_ngram7_mask.py`'s row state it from the code). An amendment in Phase 0
goes under E-44 and keeps its `.pre_<sha12>` copy beside the amended file. Where this table and a tool's code differ,
the code is the contract and this table is the defect.

| tool | contract |
|---|---|
| `run_validator_suite.py rows.jsonl` | runs NMEMBERS members (MEMBERLIST) and writes `<rows>.validator_report.json` BESIDE ITS INPUT (LF), so run it only on rows in your own scratch; a missing or flag-shaped first argument writes nothing and exits 2. Any member whose status is ERROR is HARD and listed in `summary.dead_members` (K2 D1); the HARD set lives in its code, not its docstring: citation_sweep RED, ngram7 RED, cap_sweep RED or ERROR, role_tokens FLAGS or ERROR, placeholders RED, the E-01 test (the normalizer ERROR, any `defect_count`, any NFC-only `fixed` run, or any citation_sweep `nfd_degraded_count`), and any member whose status is ERROR. FLAGMEMBERS feed `triage_flags` and are flags only. `--reviews f1.json ...` adds files for the normalizer, web_quotes and universals. There is no language_zones member: Acts is Greek at every verse and every zone is at offset 0. Its docstring's member note still says citation_sweep is absent until its lane lands; `citation_sweep.py` is installed, so that note is stale |
| `citation_sweep.py [ROWS]` | ROWS is `.jsonl`, a JSON array or `{"decisions": [...]}`; with no argument it reads `../freeze/frozen_rows_final.jsonl`. It writes no file. Arms (RED unless WARN): REFS, the grammar `(web\\|rp\\|sbl):Acts.C.V[-...]`, membership per space in `acts_lib`'s explicit verse sets (never a 1..last-number range), verse 0 and the range end; ZNONE are no verse on any face, so a ref to either is RED everywhere; `web:` ZMERGED is RED (the WEB prints only an empty marker) while `rp:` ZMERGED is a verse; the SBLGNT face arm makes an `sbl:` ref at ZSBLNOT RED as a ref start, a range end, a dual cite or a `(SBL n:m)` qualifier; the dual arithmetic (`web:` to `rp:` must equal `acts_lib.web_to_greek`; `web:` to `sbl:` and `(SBL n:m)` must equal `acts_lib.sbl_ref`, so WEB ZRENUM pairs with `sbl:Acts.ZHOSTDOT` and a dual cite of it to `sbl:` ZRENUM is RED; `rp:` or `sbl:` to `web:` and `(WEB n:m)` must equal `acts_lib.greek_to_web`, so any WEB pairing of RP ZMERGED is RED); and the zone-disclosure arm (a ref that starts or ends at a zone verse its face prints, with no dual cite or qualifier, is a WARN, `zone_ref_warns`). CROSS (E-23): a closed list of cross-tradition names, sigla, numbers and phrases: the Western text and Codex Bezae, the papyri (the Acts papyri among them), the uncials by name, symbol or Gregory-Aland number, manuscripts in general, the versions, the fathers it names (Marcion, Origen, Rufinus, Irenaeus, Chrysostom, Ephrem), other editions (NA28, Westcott-Hort, the Textus Receptus, Boismard and Lamouille), the Septuagint, phrases saying what other witnesses print, the eunuch's confession and the golden rule; minuscules by number, an uncial by a bare Latin letter (no single capital matches) and any father it does not name are not in it. GREEK QUOTE BINDING: byte tier required, an nfc-tier match listed as `nfd_degraded`, a sign-free SBLGNT quote listed as `sbl_sigla_stripped`, an `sbl:` binding whose every verse SBLGNT does not print RED. The Hebrew claim arms over empty site sets. The DEVICE arm, whose `_PAIRS` sets and `DEVICE_NO_ONSET` it reads at run time from `../acts_device_inventory.json`, with claim arms on NCLAIM families (CLAIMFAMS), each keyed on its members' Greek formulae (VISION also on its transliteration), the other NOTHER families (OTHERFAMS) kept as constants with no claim arm. The WEB footnote quote WARN. Its docstring lists every arm; `_test_tools_acts.py` asserts them |
| `normalize_greek_in_json.py [--write] file.json ...` | every Greek run in every string at any depth is looked for word-bounded in RP then SBLGNT; its tiers (an NFC-only match is HARD under E-01) are stated in its docstring. A witness file (WITNESSLIST) given as an argument is refused before anything is read (status ERROR, exit 2). `--write` re-serialises the WHOLE input file in place (LF) whenever at least one run is `fixed` (a file with no fixed run is left untouched), so pass it only on scratch copies |
| `check_marks.py rows.jsonl [...]` | RP pilcrows, WEB paragraphs and SBLGNT critical signs kept apart as three claim types, each asked of `acts_lib`'s explicit verse sets; a mark claim of any type at ZNONE, a WEB claim at ZMERGED and an SBLGNT sign claim at ZSBLNOT are flagged, each with its own note, while an SBLGNT absence claim at those three passes; a mid-verse mark at a row's first verse is interior, never the onset seam; the W1 neighbour rule (a claim at N is met by a start at N or at the next verse its own face prints) steps over the empty markers; the Hebrew-witness arms keep their rule ids over empty inventories (see the fabrication list). Its docstring calls such a claim RED; its printed status is only GREEN or FLAGS, and it writes no file. `--marks3d-selftest` runs its selftest |
| `check_role_tokens.py rows.jsonl [--phase pre\\|post]` | role-token face qualifiers verified against verse and span. It REFUSES when `../verse_inventory.json` is not on the WEB face. The phase comes from `--phase`, else from `role_tokens_phase.json` in `Acts/tools` beside the tool (never beside the rows), else STRICT (post); an absent or unreadable phase file means post. An entry whose ref lies in its own face's zone (the RP zone is ZMERGED; the WEB zone is empty) is counted, not derived. It REFUSES a file with zero refs entries (E-36), which is intended. It writes no file; `--selftest` runs its selftest |
| `check_brief_vs_suite.py <brief>` | does the author brief carry a duty for every check the suite will measure it by? It overwrites `Acts/tools/brief_vs_suite.v1.json` whenever the brief resolves anywhere under `SP/Acts` (a lane brief in a subdirectory included, and the default brief); a brief outside `SP/Acts` writes nothing, a missing brief is REFUSED, and `--selftest` writes only to a temporary directory. Read its write sites before running it (E-67). With no argument it defaults to `Acts/AUTHOR_WAVE_BRIEF.v1.md`. It declares language_zones out of scope for Acts |
| `check_placeholders.py rows.jsonl [...]` | HARD (S1-02): RED on a match of the CWO-DAN-01 predicate (a Python percent-format or str.format brace placeholder; it also matches ordinary prose in which a percent sign is followed by a space and a word beginning with s, d, r, i, f or x, such as a percentage followed by "in" or "from", and that is RED too) in any string value at any depth of any row; a placeholder of any other shape is not caught. With no file argument it prints ERROR and exits 2. It writes no file |
| `ngram7.py rows.jsonl [...]` | HARD: with no file argument it reads no row and prints GREEN, so always name the rows; `--gate N` moves the threshold, `--full-ids` lists every row id per offending gram, `--dump-grams` prints every gram with its row set (fixture support) and `--no-key-strip` turns off the key strip (fixture use only). A 7-gram of authored prose shared by NGATE or more rows is RED. It does not see prose inside curly double quotes (stripped whether or not it quotes the WEB), Greek runs, citation apparatus, the NLIC licence strings (LICLIST), any 7-gram found verbatim in the WEB text, or the values of NSTRUCT structural keys (STRUCTKEYS, listed in `prose()`). It strips every formula key of the device inventory that contains "_" (KEYS_WITH_UNDERSCORE of the formula keys) before tokenizing; `TOP_LEVEL_KEYS` is empty, and none of the four top-level keys its docstring names (S107LIST) is a key of `../acts_device_inventory.json` (MEASURED by this generator), so the empty tuple fits Acts' inventory, which its docstring still calls unmeasured. Its docstring still carries predecessor examples (lineage). ATTRV1 It writes no file |
| `cap_sweep.py [rows.jsonl]` | a row whose span is exactly one whole WEB chapter, `Acts.C.1-Acts.C.L` with L the chapter's highest WEB verse number (`LAST_VERSE`; CAPEXLAST), must carry confidence medium_low or low, `frontier_flag_considered` true, and a cap disclosure, which the code takes to be the chapter's WEB verse COUNT (`VERSE_COUNT`; CAPEXCOUNT) as a substring plus a cap phrase, both looked for only in `boundary_rationale`, `device_notes` and `strongest_rejected_alternative` (a disclosure in any other field is not seen, and the phrase test has no left word boundary, so "recap" counts); any failure is RED (E-02); a row with no span field is skipped; with no argument it reads `rows.jsonl` in the working directory. It writes no file |
| `acts_lib.py` | the shared library. It binds `greek_lib` from `greek_substrate/tools/greek_lib.py` by exact path, registering it as `sys.modules["greek_lib"]`, and never changes `sys.path`. It exposes the explicit verse sets `WEB_VERSES`, `RP_VERSES` and `SBL_VERSES`, `VERSE_COUNT` (a count) and `LAST_VERSE` (the highest WEB number), the zone sets `WEB_EMPTY`, `NONE_PRINTS`, `RP_SEPARATE_ONLY`, `RP_SEPARATE_DIFFERS`, `SBL_ABSENT` and `SBL_RENUMBERED`, the predicates `web_prints`, `rp_prints` and `sbl_prints`, the maps `web_to_greek`, `greek_to_web` and `sbl_ref`, and `REF` and `SPACES`; this generator asserts each set against the artifacts |
| `_toolkit_selfcheck.py` | checks the Phase 0 artifacts against their bytes and one another, the zones of every kind, the count-is-not-a-last-verse chapters, the E-65 floor, the import-shadow probe, and the TOOLKIT_PINS of this file plus the existence of every chapter:verse token it names (a range end written as a bare verse number, a dotted Acts.C.V ref, and a token written directly after another book's name, which the verdict lists, are not checked); `--artifacts-only` skips the toolkit checks; `--toolkit PATH` checks another copy; `--absent-ok NAME` declares one named input unread, and the verdict lists it. Every E-65 exemption must still stand in its file (its number inside its context) in every run; an exemption whose number no read source holds fails the run, except in a run that declares a predecessor source unread, which lists it under `e65_exempt_unverified` instead |
| `gen_toolkit_acts.py OUT.md` | writes this file, create-only and LF only; it reads only the files it names and writes only OUT.md |
| `_test_tools_acts.py`, `_test_marks_tools_acts.py` | fixture tests for the T1 and T3 ports; their fixtures go only to a temporary directory. `_test_marks_tools_acts.py --manifest OUT.json` also writes OUT.json (LF), so point it into your own scratch; `--tools-dir DIR` tests the tools in DIR |
T4FROWS

Write sites (E-67):
`check_atomic_isolation.py` writes `SP/Acts/review_scope.json` when its input is `../draft_rows_combined.jsonl`, which
is also its default with no argument, and otherwise `<input>.review_scope.json` beside its input; `check_web_quotes.py
--selftest` and `check_universals.py --selftest` write only to a temporary directory; `_adapt_tools_acts.py --stage DIR`
writes the adapted tools and, through `py_compile`, a `__pycache__` into DIR (it refuses Acts/tools and Rom/tools as
DIR), and `--install DIR` writes into `Acts/tools` (it refuses on any residual, on a staged file that no longer matches
a fresh adaptation, and on a destination that exists and differs; after the residual check it installs tool by tool, so
a refusal on a later tool leaves the tools before it already written into `Acts/tools`). The generator's write-call
census (any `write_text`, `write_bytes`, `open(` in a write mode, `json.dump`, `mkdir`, `py_compile.compile`, `shutil`,
`os.replace` or `os.rename` line in NTOOLFILES tool files) finds write calls in NWRITERS of them: CENSUS; the other
NNOWRITE carry none.

## Encoding + skeleton notes (READ before quoting Greek)

- **Quote tier (the K2-D10 ruling, carried from Romans' toolkit as lineage).** `acts_lib.py`'s docstring still says to
  quote SBLGNT "with its signs, or claim skeleton". That clause is superseded: `citation_sweep.py` requires a byte
  quote, lists an SBLGNT quote without its signs as `sbl_sigla_stripped`, and makes a skeleton-tier quote RED. Quote
  the bytes, with the signs.
- **Quote bytes, never retype.** RP is RPSTATUS; it carries U+003B SEMICOLON RPSEMI times and no U+037E. SBLGNT is
  SBLSTATUS; it carries U+003B SEMICOLON SBLSEMI times and no U+037E. **Never normalize a witness file**, and never
  convert a witness's U+003B to U+037E, or back, when quoting.
- **SBLGNT's critical signs sit inside its text.** A quote across a sign either carries the sign or is judged
  `sbl_unsigned` by the normalizer; disclose the sign in the row where it matters (`check_marks.py`).
- **`acts_lib.skeleton` (greek_lib's) is a comparison key, not a quotation.** It decomposes (NFD) and drops every
  combining mark, casefolds, folds final sigma, deletes the elision marks (U+02BC, U+2019, U+1FBD, U+1FBF and the ASCII
  apostrophe: they become nothing, not a space), and turns all other punctuation, symbols and separators (U+037E and
  the critical signs among them) into spaces; this generator runs it on probe strings and asserts each of those
  behaviours. Use it to compare RP with SBLGNT; never write its output into a row.
- **`greek_lib.py` is READ ONLY: never run it.** Import what you need through `acts_lib`.
- **No morphology layer is staged.** A grammatical claim (case, tense, mood) is the author's reading, not a measured
  fact of these files; say so where it carries a boundary.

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
- **E-65**: no figure of an earlier book in an Acts artifact. `_toolkit_selfcheck.py` runs a FLOOR for it, not a
  proof. Under the E-19 exact-path law it reads no directory: it takes the integer values of three or more digits in
  the predecessor JSON files it names by exact path (NPREDJSON named: PREDJSONLIST) and in the generated sections of
  the predecessor toolkits it names (NPREDTK: PREDTKLIST; a code point written U+XXXX there is set aside), less every integer value in the Acts top-level JSON files
  it names, and searches for them in the string values of those Acts JSON files, the Python string constants of the
  NOWNPY Acts Python files it names, and this file (not under `--artifacts-only`). A named predecessor file that
  cannot be read fails the floor unless the run declares it with `--absent-ok`, and the verdict lists every such
  declaration. It cannot see a number of one or two digits, a number that is also an integer anywhere in a named
  Acts JSON file, a non-integer, a predecessor figure in a file it does not name, an Acts file it does not name, a
  Python comment or integer literal, a number in a JSON key, a number followed directly by a comma or preceded by a
  period, colon or comma, digits joined by a comma with no space (read as one thousands figure), or a number written
  as chapter:verse or joined to a letter, a number written in words, a predecessor figure that stands only in a string value or a key of a named predecessor JSON file (only its integer values are collected), a number the selfcheck's E65_EXEMPT table exempts by file, number and context, any constant assigned at top level to E65_EXEMPT, PREDECESSOR_JSON or PREDECESSOR_TOOLKITS in a named Python file, or the old side of an adapter-spec SUBS entry. Every other case stays a review-lane duty. Tool thresholds, window sizes and
  ruling counts in this file are code constants or rulings, not book figures, so E-65 does not reach them.
- **E-67**: read a tool's write sites before smoke-running it in SP. Run tools on foreign inputs only from scratch
  copies, and re-run every gate that scans a directory after placing a file into it.
- **E-73**: digests are taken on LF bytes; a file written with CR bytes is a defect, not a variant.
- **Absence must be proven, not assumed.** Every byte-level absence in the fabrication list above was byte-swept; its statements about tools and unstaged sources are tool contracts or rulings, not sweeps. If you need a
  new absence claim, sweep for it and cite the sweep.
""".replace("KEYS_WITH_UNDERSCORE", "%d" % nkey_us)
  .replace("NMEMBERS", "%d" % len(members)).replace("MEMBERLIST", ", ".join(members))
  .replace("FLAGMEMBERS", ", ".join(FLAG_MEMBERS))
  .replace("ZNONE", " and ".join(cv(r) for r in none_p)).replace("ZMERGED", ZM)
  .replace("ZSBLNOT", ", ".join(cv(r) for r in bykey(set(absent) | set(renum))))
  .replace("ZRENUM", ZR).replace("ZHOSTDOT", ZH.replace(":", "."))
  .replace("NCLAIM", "%d" % len(claim_fams)).replace("CLAIMFAMS", ", ".join(claim_fams))
  .replace("NOTHER", "%d" % len(other_fams)).replace("OTHERFAMS", ", ".join(other_fams))
  .replace("WITNESSLIST", ", ".join("`%s`" % w for w in WITNESS_FILES))
  .replace("NGATE", "%d" % ng_gate).replace("NSTRUCT", "%d" % len(struct_keys))
  .replace("STRUCTKEYS", ", ".join("`%s`" % k for k in struct_keys))
  .replace("NLIC", "%d" % len(lic)).replace("LICLIST", "; ".join("\"%s\"" % s_ for s_ in lic))
  .replace("S107LIST", ", ".join("`%s`" % k for k in S107_KEYS))
  .replace("CAPEXLAST", "%d in chapter %d" % (LV[cnl[0]], cnl[0]))
  .replace("CAPEXCOUNT", "%d in chapter %d" % (chap[cnl[0]], cnl[0]))
  .replace("NTOOLFILES", "%d" % len(TOOL_FILES)).replace("NWRITERS", "%d" % len(writers))
  .replace("NNOWRITE", "%d" % (len(TOOL_FILES) - len(writers))).replace("CENSUS", census_txt)
  .replace("RPSTATUS", q_status("rp")).replace("RPSEMI", "%d" % rp_semi).replace("SBLSEMI", "%d" % sbl_semi)
  .replace("SBLSTATUS", q_status("sbl"))
  .replace("NPREDJSON", "%d" % len(pred_json)).replace("PREDJSONLIST", ", ".join("`%s`" % p for p in pred_json) or "none")
  .replace("NPREDTK", "%d" % len(pred_tk)).replace("PREDTKLIST", ", ".join("`%s`" % p for p in pred_tk) or "none")
  .replace("NOWNPY", "%d" % len(own_py))
  .replace("ATTRV1", attr_v1).replace("T4FROWS", "\n".join(t4f_rows)))   # last: their text is already formatted

out = Path(sys.argv[1])
body = "\n".join(pl)
for c_ in CORR["corrections"]:                          # review corrections, in file order, each exactly once
    if body.count(c_["find"]) != 1:
        raise SystemExit("gen_toolkit_acts: REFUSED: correction %s matches %d times" % (c_["id"], body.count(c_["find"])))
    body = body.replace(c_["find"], c_["replace"])
assert "\r" not in body
with open(out, "xb") as f:
    f.write(body.encode("utf-8"))
print(json.dumps({"wrote": str(out), "lines": body.count("\n"), "bytes": len(body.encode("utf-8")),
                  "obligation_on_consumers": om["obligation_on_consumers"], "census": census,
                  "sing": {w: {"U+%04X" % ord(a): v[0] for a, v in d.items()} for w, d in sing.items()}},
                 ensure_ascii=False))
