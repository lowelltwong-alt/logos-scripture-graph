#!/usr/bin/env python3
"""Generate Rom/tools/TOOLKIT.md from the Romans Phase 0 artifacts (ported from John/tools/gen_toolkit_john.py by
lane T4, rom_p0_toolkit_t4_a1#e1, claude-opus-5-5, grader_fallback (OW-25)).

Every figure in the sections "Book facts" through "Data files" is computed here from the bytes or the JSON artifacts;
none is typed. Every absence claimed in the fabrication list is asserted here against the bytes before the file is
written. The tool facts that can be read from the tools' own code (the suite's member list, ngram7's structural-key
count, citation_sweep's claim families, the E-65 floor's source lists) are read from that code, not typed.

BK, the book directory, is derived from this file's own location (this file lives in <BK>/tools), so the orchestrator
runs it unchanged in SP/Rom/tools to install. It reads only the files named below, by exact path, and writes only its
one argument. Usage: PYTHONUTF8=1 python -B gen_toolkit_rom.py OUT.md   (OUT must not exist; create-only, LF only)
"""
import ast
import json
import re
import sys
import unicodedata as ud
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

BK = Path(__file__).resolve().parent.parent          # SP/Rom when installed; the mirror's Rom when staged
TOOLS = BK / "tools"
SIGNS = "⸀⸁⸂⸃⸄⸅"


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


inv, vc, om, pm = j("verse_inventory.json"), j("web_greek_verse_check.json"), j("web_greek_offset_map.json"), \
    j("pmarks_Rom.json")
dev, st, plan = j("rom_device_inventory.json"), j("rom_stage_report.json"), j("strategy_plan_Rom.json")
rp, sbl = rows("Rom_rp.txt"), rows("Rom_sbl.txt")
wraw = (BK / "Rom_web_clean.txt").read_bytes()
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
assert absent and empty and list(sbl) == [k for k in rp if k not in absent]
assert len(rp) == nv and len(sbl) == nv - len(absent)
assert [key(r) for r in absent] == [(key(absent[0])[0], key(absent[0])[1] + i) for i in range(len(absent))]
assert all(r not in rp and r not in sbl for r in empty)
zones = om["zones"]
assert om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True
assert all(z["offset"] == 0 for z in zones)
zk = Counter(z["kind"] for z in zones)
assert set(zk) == {"absent_in_sbl", "web_empty_marker"}
assert [z["ref"] for z in zones if z["kind"] == "absent_in_sbl"] == absent
assert [z["ref"] for z in zones if z["kind"] == "web_empty_marker"] == empty
assert vc["divergent_chapters"] == sorted({key(r)[0] for r in absent})
nia = vc["verses_not_in_all_three"]
assert [x["ref"] for x in nia] == absent + empty
assert all(x["web"] and x["rp"] and not x["sbl"] for x in nia if x["ref"] in absent)
assert all(not (x["web"] or x["rp"] or x["sbl"]) and x.get("web_empty_marker") for x in nia if x["ref"] in empty)
assert [x["ref"] for x in vc["crosswalk_flags"]] == empty and all(x.get("web_empty_marker") for x in vc["crosswalk_flags"])
# the doxology: where each witness prints it, where each chapter ends
dox_ch = key(absent[0])[0]
last = lambda w, c: max(key(r)[1] for r in w if key(r)[0] == c)
assert last(rp, dox_ch) == key(absent[-1])[1] and last(sbl, dox_ch) == key(absent[0])[1] - 1
emp_ch, emp_v = key(empty[0])
assert last(rp, emp_ch) == last(sbl, emp_ch) == chap[emp_ch] == emp_v - 1    # nothing prints a verse past 16:24
assert not any(key(r)[0] == emp_ch and key(r)[1] >= emp_v for r in list(rp) + list(sbl))
assert all(r in rp for r in absent) and all(r not in sbl for r in absent)
ranked = sorted(chap.items(), key=lambda kv: (-kv[1], kv[0]))
longest, second = ranked[0], [c for c, n in ranked if n == ranked[1][1]]
lo = min(chap.values())
shortest = [c for c, n in chap.items() if n == lo]

rp_tok = sum(len(t.split()) for t in rp.values())
sbl_tok = sum(len(t.split()) for t in sbl.values())
_s = spec_from_file_location("rom_lib", TOOLS / "rom_lib.py")
rl = module_from_spec(_s)
_s.loader.exec_module(rl)
assert rl.SBL_ABSENT == frozenset(key(r) for r in absent) and rl.WEB_EMPTY == frozenset(key(r) for r in empty)
assert tuple(rl.SPACES) == ("web", "rp", "sbl")
diff = sorted((k for k in sbl if rl.skeleton(rp[k]) != rl.skeleton(sbl[k])), key=key)
assert diff == sorted(pm["rp_sbl_differences"], key=key) and len(diff) == dev["totals"]["rp_sbl_differing_verses"]
sign_v = {k for k, v in sbl.items() if set(SIGNS) & set(v)}
nsigns = sum(1 for v in sbl.values() for c in v if c in SIGNS)
assert (nsigns, len(sign_v)) == (dev["totals"]["sbl_critical_signs"]["signs"], dev["totals"]["sbl_critical_signs"]["verses"])
assert set(pm["sbl_variant_sites"]) == sign_v
assert not (set(absent) & sign_v)
sign_chars = Counter(c for v in sbl.values() for c in v if c in SIGNS)
in_span = dev["totals"]["sbl_hits_with_a_sign_inside_the_span"]["count"]
q_v = sorted((k for k, v in sbl.items() if ";" in v), key=key)
q_n = sum(v.count(";") for v in sbl.values())
assert all(ud.normalize("NFC", v) == v.replace(";", ";") for v in sbl.values())
assert all(ud.normalize("NFC", v) == v for v in rp.values())
nbrk = sum(s.count(c) for s in (wtext, *rp.values(), *sbl.values()) for c in "⟦⟧")
assert nbrk == 0                                   # no Romans witness carries a double bracket
# absences (fabrication list)
heb = lambda s: sum(1 for c in s if "֐" <= c <= "׿" or "יִ" <= c <= "ﭏ")
for s in (wtext, *rp.values(), *sbl.values()):
    assert heb(s) == 0
assert not re.search("selah", wtext, re.I) and not any("σελα" in v.lower() for v in list(rp.values()) + list(sbl.values()))
assert not any(c in SIGNS or c in "⟦⟧;¶" for v in rp.values() for c in v)
assert not any(k in pm for k in ("pe_samekh", "ketiv_qere", "paseq", "puncta", "special_letters", "selah"))
assert not any(k in pm for k in ("rp_pa_alternate_verses", "rp_pa_alternate_note"))
assert max(chap) == nch and min(key(r)[1] for r in rp) == 1
assert all(chap[c] == max(key(r)[1] for r in rp if key(r)[0] == c) for c in chap)
assert set(st["rp"]["pilcrow_verses"]) == set(pm["rp_paragraph_starts"]) | set(pm["rp_paragraph_midverse"])
assert st["web"]["empty_verse_markers"] == empty and st["numbering"]["identity_throughout"] is False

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
assert all(r in pm["web_footnote_verses"] for r in empty)          # the empty marker is one footnote verse
fn_verses_real = [r for r in pm["web_footnote_verses"] if r not in empty]
web_mid_distinct = len(set(pm["web_paragraph_midverse"]))
rp_mid = sorted(pm["rp_paragraph_midverse"], key=key)

# WEB line classes
cls = Counter()
cont = Counter()
marker_lines = []
ch = 0
for line in web:
    m = re.match(r"===== ROMANS (\d+) =====$", line)
    if m:
        cls["banner"] += 1
        ch = int(m.group(1))
    elif line.startswith("[v] "):
        cls["verse"] += 1
        if re.match(r"\[v\] \d+ \[fn\]$", line):
            marker_lines.append(("Rom.%d.%s" % (ch, line.split()[1]), line))
    elif line == "¶":
        cls["pil_bare"] += 1
    elif line.startswith("¶"):
        cls["pil_text"] += 1
    elif line == "":
        cls["blank"] += 1
    elif line.startswith(" |"):
        cont[line[2:].split(" ", 1)[0]] += 1
    else:
        raise SystemExit("unclassified WEB line: %r" % line[:40])
assert sum(cls.values()) + sum(cont.values()) == len(web) and cls["banner"] == nch
assert cls["verse"] == nv + len(empty) == dev["web_format"]["verse_lines"]
assert [r for r, _ in marker_lines] == empty and [ln for _, ln in marker_lines] == dev["web_format"]["empty_marker_line"]
assert dev["totals"]["web_empty_marker"]["ref"] == empty[0] and dev["totals"]["web_empty_marker"]["listed_as_a_verse"] is False
apos = wtext.count("’")
assert apos > 0 and wtext.count("'") == 0

fam = Counter(f["family"] for f in dev["formulae"].values())
pc = dev["position_census"]
csc = dev["citation_sweep_constants"]
how = dev["how_these_are_used"]
# John's lines carried "RULE:" / "HYPOTHESIS" prefixes; Romans' carry none, and some open with "Hypothesis"
assert not any(h.startswith("RULE:") for h in how)
nhyp = sum(1 for h in how if h.lower().startswith("hypothesis"))
assert 0 < nhyp < len(how)
sa = dev["self_assertions"]
assert all(x.get("result") is True for x in sa)
pb = dev["produced_by"]
nkey_us = sum(1 for k in dev["formulae"] if "_" in k)
pair_fams = sorted(k[:-len("_PAIRS")] for k in csc if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS"))
assert all(f + "_SBL_ONLY_PAIRS" in csc for f in pair_fams)
assert csc["DEVICE_NO_ONSET"] == []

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
ng_gate = int(re.search(r"^GATE = (\d+)$", ng_src, re.M).group(1))
assert re.search(r"^TOP_LEVEL_KEYS = \(\)", ng_src, re.M)


def _assign_keys(name, var):
    tree = ast.parse(src(name))
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(x, "id", None) == var for x in a.targets):
            return [ast.literal_eval(k) for k in a.value.keys]
    raise SystemExit("%s.%s not found" % (name, var))


claim_fams = _assign_keys("citation_sweep.py", "DEVICE_CLAIM_RX")
clean = csc["claim_arm_candidates_measured_clean"]
clean_names = sorted(clean) if isinstance(clean, (list, dict)) else clean
assert sorted(claim_fams) == sorted(x if isinstance(x, str) else x for x in clean_names), (claim_fams, clean_names)
assert all(f in pair_fams for f in claim_fams)
cs_src = src("citation_sweep.py")
assert "sys.path.insert(0, str(Path(__file__).resolve().parent))" in cs_src
norm_src = src("normalize_greek_in_json.py")
assert 'WITNESSES = ("Rom_rp.txt", "Rom_sbl.txt", "Rom_web_clean.txt")' in norm_src
cm_src = src("check_marks.py")
assert '"status": "GREEN" if not flags else "FLAGS"' in cm_src and '"status": "RED"' not in cm_src
rt_src = src("check_role_tokens.py")
assert 'raise SystemExit("REFUSED: zero refs entries read (E-36)")' in rt_src and '"role_tokens_phase.json"' in rt_src
bvs_src = src("check_brief_vs_suite.py")
assert 'REPORT = Path(__file__).resolve().parent / "brief_vs_suite.v1.json"' in bvs_src
assert 'own = EZ.resolve() in BRIEF.resolve().parents' in bvs_src and '(EZ / "AUTHOR_WAVE_BRIEF.v1.md")' in bvs_src
ai_src = src("check_atomic_isolation.py")
assert 'else SPBOOK / "draft_rows_combined.jsonl"' in ai_src and 'out_path = SPBOOK / "review_scope.json"' in ai_src
ad_src = src("_adapt_tools_rom.py")
assert "py_compile.compile(str(target / name), doraise=True)" in ad_src and "dst = ROM_TOOLS / name" in ad_src
tm_src = src("_test_marks_tools_rom.py")
assert "Path(A.manifest).write_text(" in tm_src
rl_src = src("rom_lib.py")
assert 'GREEK_TOOLS = SP.parent / "greek_substrate" / "tools"' in rl_src and 'sys.modules["greek_lib"] = mod' in rl_src
cap_src = src("cap_sweep.py")
assert "Any failure = RED." in cap_src


def _selfcheck_list(var):
    tree = ast.parse(src("_toolkit_selfcheck.py"))
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(x, "id", None) == var for x in a.targets):
            return ast.literal_eval(a.value)
    raise SystemExit("_toolkit_selfcheck.%s not found" % var)


pred_json, pred_tk, own_py = (_selfcheck_list(v) for v in ("PREDECESSOR_JSON", "PREDECESSOR_TOOLKITS", "OWN_PY"))
pred_books = sorted({p.split("/")[0] for p in list(pred_json) + list(pred_tk)})

pl = []
P = pl.append
P("""# Romans shared verification toolkit (m8-mesh-r3, built Phase 0 by the orchestrator)

**USE these tools. Do NOT rebuild, copy, or re-derive any of them.** Every brief points here. Work in a
UNIQUELY-NAMED private subdirectory of YOUR OWN session scratchpad. Never write scratch into SP/Rom or at any
scratchpad root, and write no debug files anywhere under SP, including SP output directories during self-check.

Run everything with `PYTHONUTF8=1 python -B <tool> ...` from this directory. The tools print Greek, which the default
Windows console codec cannot encode, and `-B` keeps `__pycache__` out of SP.

**Romans is the campaign's third New Testament book and follows John in the owner's stress-first queue (OW-32,
OW-36).** Its witnesses are Greek: RP primary and SBLGNT secondary (OW-31), with the WEB as the English face. Like
John, Romans' numbering is NOT identity throughout, though no verse moves: SBLGNT prints no closing doxology at the
end of chapter 14, and the WEB prints an empty, footnote-only verse marker after the last verse of chapter 16. Under
OW-25 every role runs on claude-opus-5-5 and is recorded as `grader_fallback`. That is a recorded downgrade, not an
equivalence. At the end of the campaign Fable reviews each book's least-confident chunks and the orchestrator's notes
on them (OW-28). The orchestrator reads that as every row graded low or medium_low, with its notes; that reading is
INFERRED, not the owner's words.

The sections from "Book facts" through "Data files" are GENERATED by the orchestrator's script (`gen_toolkit_rom.py`)
from the Romans artifacts named beside each figure; no figure there was typed in. `_toolkit_selfcheck.py` re-checks the
pinned ones (TOOLKIT_PINS). No figure in this file comes from another book unless the text labels it as lineage.

---

## Book facts (Phase 0 verified: trust these, do not re-derive)
""")
P("**%d verses / %d chapters on the WEB and RP faces; SBLGNT prints %d** (it has no %s-%s;"
  " `../web_greek_verse_check.json`). Longest chapter: %d (%d vv), then %s (%d). Shortest: %s (%d vv). Chapter counts"
  " are on the WEB face (`../verse_inventory.json`)." % (
      nv, nch, len(sbl), cv(absent[0]), cv(absent[-1]), longest[0], longest[1], " and ".join(map(str, second)),
      ranked[1][1], ", ".join(map(str, shortest)), lo))
P("")
P("## Numbering\n")
P("- **Not identity, but no verse moves** (`../web_greek_offset_map.json`: `identity_throughout` false,"
  " `ref_offset_zero_throughout` true). Its %d zones, each at offset 0: %d `absent_in_sbl` (%s) and %d"
  " `web_empty_marker` (%s). A consumer asserts both flags, fails closed if `ref_offset_zero_throughout` is false,"
  " and, because `identity_throughout` is false, handles every zone explicitly (the map's"
  " `obligation_on_consumers`). A WEB ref is the RP ref in all %d verses, and the SBLGNT ref wherever SBLGNT prints"
  " the verse; no dual is written." % (len(zones), zk["absent_in_sbl"], ", ".join(cv(r) for r in absent),
                                     zk["web_empty_marker"], ", ".join(cv(r) for r in empty), nv))
P("- **%s-%s is absent in SBLGNT, never a disagreement.** WEB and RP print it; SBLGNT does not (`../pmarks_Rom.json`"
  " `sbl_absent_verses`). A row spanning it quotes RP and discloses the SBLGNT absence; there is no `sbl:` reading to"
  " compare, and `citation_sweep.py` makes an `sbl:` ref to it RED (as a ref start, a range end, a dual cite or an"
  " `(SBL n:m)` qualifier), while a `web:` or `rp:` ref there with no dual cite or qualifier is a WARN"
  " (`zone_ref_warns`). Divergent chapters: %s; verses not in all three witnesses: %d, %d of them the SBLGNT-absent"
  " verses and %d the empty WEB marker (`../web_greek_verse_check.json`)." % (
      cv(absent[0]), cv(absent[-1]), vc["divergent_chapters"], len(nia), len(absent), len(empty)))
P("- **%s is no verse of the book.** The WEB extract carries the line `%s` there: a verse marker carrying only a"
  " footnote. No witness prints that verse (`../pmarks_Rom.json` `web_empty_verse_markers`; the inventory's"
  " `listed_as_a_verse` is false), chapter %d ends at %s in all three witnesses, and `citation_sweep.py` makes any"
  " ref to %s-%d RED on every face, and `check_marks.py` flags a mark claim there when that verse is the first its clause names, the clause holds no absence phrase, and no verse named in the clause carries the claimed mark type." % (
      cv(empty[0]), marker_lines[0][1], emp_ch, cv("Rom.%d.%d" % (emp_ch, emp_v - 1)), cv(empty[0]), emp_v + 2))
P("- **The closing doxology.** WEB and RP print it at %s-%s, after %s; the staged SBLGNT text prints it nowhere (its"
  " chapter %d ends at %s and its chapter %d at %s). `../pmarks_Rom.json` `doxology_note` REPORTS that the WEB footnote"
  " at the empty %s marker places these verses, after the TR, at the end of the letter; the footnote's text is in"
  " `../Rom_web.usfm`, which no tool here reads. The plan's disposition (`../strategy_plan_Rom.json`"
  " `zone_dispositions`) governs how a row holds and discloses it." % (
      cv(absent[0]), cv(absent[-1]), cv("Rom.%d.%d" % (dox_ch, key(absent[0])[1] - 1)), dox_ch,
      cv("Rom.%d.%d" % (dox_ch, last(sbl, dox_ch))), emp_ch, cv("Rom.%d.%d" % (emp_ch, last(sbl, emp_ch))),
      cv(empty[0])))
P("- Three ref spaces, `web:`, `rp:` and `sbl:` (`rom_lib.REF`, `rom_lib.SPACES`); every ref in the Phase 0 artifacts"
  " is on the WEB face (`../pmarks_Rom.json` `numbering`).\n")
P("## Witnesses\n")
P("- **RP, primary** (OW-31): `../Rom_rp.txt`, %d lines, %d whitespace tokens. **SBLGNT, secondary**:"
  " `../Rom_sbl.txt`, %d lines, %d whitespace tokens. Swete is an OT reference text and plays no part here."
  % (len(rp), rp_tok, len(sbl), sbl_tok))
P("- **RP and SBLGNT wording differ in %d verses** after the skeleton (`pmarks_Rom.json` `rp_sbl_differences`,"
  " over the %d verses both print). Where they differ, disclose both and argue from neither alone." % (len(diff), len(sbl)))
P("- **SBLGNT carries %d inline critical signs over %d verses** (%s; kept in the bytes). The skeleton turns a sign"
  " into a space. A quotation that crosses a sign matches SBLGNT byte-exact only when it carries the sign; written"
  " without it, it stands only once the signs are removed, which the normalizer counts `sbl_unsigned` (not a defect)"
  " and `citation_sweep.py` accepts as `sbl_sigla_stripped`. %d device hits have a sign inside the matched span"
  " (`../rom_device_inventory.json` totals)." % (nsigns, len(sign_v), ", ".join(
      "U+%04X %d" % (ord(c), sign_chars[c]) for c in SIGNS if sign_chars[c]), in_span))
P("- **No Romans witness carries a double bracket**: U+27E6 and U+27E7 occur %d times over `../Rom_rp.txt`,"
  " `../Rom_sbl.txt` and `../Rom_web_clean.txt`." % nbrk)
P("- Hebrew-block characters in the Greek witnesses and the WEB extract: 0.\n")
P("### Fabrication classes for Romans (fabrications; RED where `citation_sweep.py` says so, FLAGS where"
  " `check_marks.py` does)\n")
P("""Every byte-level absence below (code points, words, keys and verses) was byte-swept by the generator of this file over `../Rom_rp.txt`, `../Rom_sbl.txt` and
`../Rom_web_clean.txt` (LF bytes, no CR) and `../pmarks_Rom.json`; it refuses to write the file if one fails.

- **The Hebrew-witness device layers have no site in Romans.** `../pmarks_Rom.json` carries no PE/SAMEKH, Ketiv/Qere,
  paseq, puncta, special-letter or selah key; the three extracts hold zero Hebrew code points; "selah" occurs zero
  times in the WEB and σελα zero times in either Greek witness. `check_marks.py` keeps those rule ids over EMPTY
  inventories: a positive claim of any of them is FLAGGED there, and a denial passes. `check_marks.py` reports only
  GREEN or FLAGS, and the suite runs it as `mark_symmetry`, a triage member, not a HARD one. `citation_sweep.py`'s
  Hebrew claim arms are RED on a positive claim in a ref annotation. Do not port a Hebrew-book claim shape into a
  Romans row.
- **There is no chapter %d and no verse 0.** A `boundary_evidence_refs` entry outside the book's chapter and verse
  ranges, in any of the three spaces, is RED in `citation_sweep.py` (REFS arm).
- **SBLGNT has no %s-%s.** An `sbl:` ref to it, or a claim that SBLGNT reads something there, is a fabrication; the
  absence is disclosed, never argued as a variant reading. An `sbl:` binding whose every verse is unprinted cannot
  bind a Greek quote.
- **%s is a footnote marker, not a verse.** No witness prints it; a ref to %s-%d names no verse on any face. Quote
  nothing from it and cite nothing to it.
- **The doxology's place elsewhere belongs to other witnesses.** The staged WEB and RP print it at %s-%s and SBLGNT
  prints it nowhere. A placement after another verse, as %s-%d, at the end of the letter, or a claim about a
  fourteen- or fifteen-chapter form of the letter, is cross-tradition: prose only (`citation_sweep.py` CROSS arm).
- **Cross-tradition material is metadata, never evidence.** Papyri, majuscules and their sigla, minuscules, versions,
  fathers' citations, other critical editions (the Textus Receptus among them) and the Septuagint (Swete is
  reference-only, OW-35) may stand in prose and never in `boundary_evidence_refs` (`citation_sweep.py` CROSS arm,
  E-23, which catches only the names, sigla and numbers of its closed list; any other witness in `boundary_evidence_refs` is a review-lane duty). RP and SBLGNT are the book's own witnesses.
- **The Old Testament wording behind a quotation is not a Romans witness.** Where Paul quotes Scripture, the Hebrew or
  Septuagint form of the source is in neither staged witness and no tool here can verify it. Quote the RP (and disclose
  the SBLGNT reading where they differ); name the source in prose only.
- **The SBLGNT apparatus is not read.** It stays local (OW-35, set B2) and no tool or brief opens it. A sign's presence
  at a verse is in `../pmarks_Rom.json` (`sbl_variant_sites`); WHICH manuscripts stand behind a sign is not derivable
  from any staged file, so a row that names them as if measured is a fabrication.
- **RP carries no critical sign, no double bracket, no U+037E and no pilcrow in its text.** A claim that the RP marks a
  variant is false on the bytes. RP's paragraph marks were removed into `../pmarks_Rom.json`.
""" % (nch + 1, cv(absent[0]), cv(absent[-1]), cv(empty[0]), cv(empty[0]), emp_v + 2, cv(absent[0]), cv(absent[-1]),
       cv(empty[0]), emp_v + 2))
P("### Disclosure inventories (`../pmarks_Rom.json`, WEB = Greek face)\n")
P("- **RP paragraph starts: %d**, plus %d mid-verse (%s); **WEB paragraph starts: %d**, plus %d mid-verse entries in"
  " %d distinct verses; the two agree on %d starts. Edition paragraphing and translation formatting are tier-4"
  " evidence and never drive a boundary (E-23)." % (
      len(pm["rp_paragraph_starts"]), len(pm["rp_paragraph_midverse"]), ", ".join(cv(r) for r in rp_mid),
      len(pm["web_paragraph_starts"]), len(pm["web_paragraph_midverse"]), web_mid_distinct, agree))
P("- **SBLGNT variant-site verses: %d** (`sbl_variant_sites`). A variant site is disclosed, never argued from alone."
  % len(pm["sbl_variant_sites"]))
P("- **RP/SBLGNT difference verses: %d** (`rp_sbl_differences`)." % len(pm["rp_sbl_differences"]))
P("- **SBLGNT-absent verses: %d** (%s); **WEB empty verse markers: %d** (%s, `web_empty_verse_markers`)." % (
    len(absent), ", ".join(cv(r) for r in absent), len(empty), ", ".join(cv(r) for r in empty)))
P("- **WEB footnote verses: %d**, carrying %d `[fn]` marks; %d of the verses is the empty %s marker, so %d are"
  " verses of the book.\n" % (len(pm["web_footnote_verses"]), fn, len(empty), cv(empty[0]), len(fn_verses_real)))
P("### DEVICE SPINE (`../rom_device_inventory.json`, WEB = Greek face)\n")
P("- **%d formula keys in %d families** (%s). Each entry gives its pattern, RP and SBLGNT counts and verses, witness"
  " disagreements, positions and quotes." % (len(dev["formulae"]), len(fam),
                                            ", ".join("%s %d" % (f, n) for f, n in sorted(fam.items()))))
P("- Position census (RP / SBLGNT): %s. A sentence-start position rests on the edition's punctuation." % "; ".join(
    "%s %d / %d" % (k.replace("_", " "), pc["rp"][k], pc["sbl"][k]) for k in sorted(pc["rp"])))
P("- `citation_sweep_constants`: %d keys, %d `<FAMILY>_PAIRS` sets each with its `_SBL_ONLY_PAIRS` set;"
  " `DEVICE_NO_ONSET` has %d entries. Reading candidates: %d. Its %d self-assertions are all recorded as holding"
  " (`result: true`, the file's own report). It was produced by `%s` on %s, grader_fallback (OW-25)." % (
      len(csc), len(pair_fams), len(csc["DEVICE_NO_ONSET"]), len(dev["reading_candidates"]), len(sa),
      pb["execution_id"], pb["model"]))
P("\n**How to use the spine** (%d lines, %d of them opening as a hypothesis to test, verbatim from the file):" % (
    len(how), nhyp))
for h in how:
    P("- " + h)
P("\n---\n")
P("## Reconciled strategy (`../book_strategy_Rom.md` + `../strategy_plan_Rom.json`)\n")
P("The plan is machine-readable and checked by `../_validate_strategy_rom.py`. The tables below are generated from the"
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
P("| `../Rom_rp.txt` | RP, `Rom.C.V\\ttext`, %d lines, NFC, pilcrows removed (they live in `../pmarks_Rom.json`);"
  " it prints the doxology at %s-%s |" % (len(rp), cv(absent[0]), cv(absent[-1])))
if q_n:
    q_txt = (" NFC except %d U+037E GREEK QUESTION MARK in %d verses (%s), kept byte-faithfully: NFC would rewrite each"
             " to U+003B, so never NFC-normalize this file before matching" % (q_n, len(q_v), ", ".join(cv(r) for r in q_v)))
else:
    q_txt = " NFC throughout"
P("| `../Rom_sbl.txt` | SBLGNT, same format, %d lines (no %s-%s), critical signs kept.%s |" % (
    len(sbl), cv(absent[0]), cv(absent[-1]), q_txt))
P("| `../Rom_web.usfm` | the WEB member verbatim (digest recorded in the stage report); no tool here reads it |")
P("| `../Rom_web_clean.txt` | WEB extract, %d lines. By prefix: %d `===== ROMANS N =====` banners, %d `[v] N` verse"
  " lines (one per verse, plus the empty marker `%s` at %s, which opens no verse), `¶` paragraph lines (%d bare and %d"
  " carrying text), continuation lines that open with a space and a vertical bar (%s), and %d blank lines. The classes"
  " sum to the line count. `[fn]` marks %d note sites. Apostrophes are U+2019 (%d of them; no U+0027). |" % (
      len(web), cls["banner"], cls["verse"], marker_lines[0][1], cv(empty[0]), cls["pil_bare"], cls["pil_text"],
      "; ".join("%s %d" % (k, n) for k, n in sorted(cont.items())), cls["blank"], fn, apos))
P("| `../rom_device_inventory.json` | the device spine above, with verse lists and the citation-sweep constants |")
P("| `../rom_stage_report.json` | source paths and digests and the staging counts |")
P("| `../pmarks_Rom.json` | paragraphing, SBLGNT variant sites, RP/SBLGNT differences, the SBLGNT absence, the doxology"
  " note, the empty WEB marker, WEB footnotes, tally |")
P("| `../strategy_plan_Rom.json` | the machine-readable strategy plan, checked by `../_validate_strategy_rom.py` |")
P("| `../verse_inventory.json` | per-chapter WEB counts, total %d (WEB face) |" % nv)
P("| `../web_greek_offset_map.json` | the crosswalk: %d zones, all at offset 0 |" % len(zones))
P("| `../web_greek_verse_check.json` | per-chapter counts in all three witnesses; divergent = %s |"
  % vc["divergent_chapters"])
P("| `../book_strategy_Rom.md` | the reconciled book strategy |\n")
P("""## Staged tools (Tier-0, m8-mesh-r3)

The tools were ported from John's by `_adapt_tools_rom.py` (base spec `_adapt_tools_rom_spec.py`, with the extra specs
`_adapt_tools_rom_spec_t1.py` and `_adapt_tools_rom_spec_t3.py` of lanes T1 and T3). An amendment in Phase 0 goes under
E-44 and keeps its `.pre_<sha12>` copy beside the amended file. Where this table and a tool's code differ, the code is
the contract and this table is the defect.

| tool | contract |
|---|---|
| `run_validator_suite.py rows.jsonl` | runs NMEMBERS members (MEMBERLIST) and writes `<rows>.validator_report.json` BESIDE ITS INPUT, so run it only on rows in your own scratch; a missing or flag-shaped first argument writes nothing and exits 2. Any member whose status is ERROR is HARD and listed in `summary.dead_members` (K2 D1); the HARD set lives in its code, not its docstring: citation_sweep RED, ngram7 RED, cap_sweep RED or ERROR, role_tokens FLAGS or ERROR, placeholders RED, the E-01 test (the normalizer ERROR, any `defect_count`, any NFC-only `fixed` run, or any citation_sweep `nfd_degraded_count`), and any member whose status is ERROR. FLAGMEMBERS feed `triage_flags` and are flags only. `--reviews f1.json ...` adds files for the normalizer, web_quotes and universals. There is no language_zones member: Romans is Greek at every verse and every zone is at offset 0 |
| `citation_sweep.py ROWS` | ROWS is `.jsonl`, a JSON array or `{"decisions": [...]}`. Arms (RED unless WARN): REFS, the grammar `(web\\|rp\\|sbl):Rom.C.V[-...]`, ranges in all three spaces, verse 0, the `sbl:` refusal of ZABSENT, any ref to ZEMPTY on any face, the dual arithmetic and the zone-disclosure arm (a `web:` or `rp:` ref at ZABSENT with no dual cite or qualifier is a WARN, `zone_ref_warns`); CROSS (E-23), a closed list of cross-tradition names, sigla and numbers (minuscules by number, uncials by a bare Latin letter and fathers other than Marcion, Origen and Rufinus are not in it), and doxology placements the book's witnesses do not make; GREEK QUOTE BINDING, byte tier required, an nfc-tier match listed as `nfd_degraded`, a sign-free SBLGNT quote listed as `sbl_sigla_stripped`; the Hebrew claim arms over empty site sets; the DEVICE arm, whose `_PAIRS` sets and `DEVICE_NO_ONSET` it reads at run time from `../rom_device_inventory.json`, with claim arms on NCLAIM families (CLAIMFAMS), each keyed on its Greek formula; and the WEB footnote quote WARN. Its docstring lists every arm; `_test_tools_rom.py` asserts them |
| `normalize_greek_in_json.py [--write] file.json` | every Greek run in every string at any depth is looked for word-bounded in RP then SBLGNT; its tiers (an NFC-only match is HARD under E-01) are stated in its docstring. A witness file (`Rom_rp.txt`, `Rom_sbl.txt`, `Rom_web_clean.txt`) given as an argument is refused before anything is read. `--write` re-serialises the WHOLE input file in place whenever at least one run is `fixed` (a file with no fixed run is left untouched), so pass it only on scratch copies |
| `check_marks.py rows.jsonl [...]` | RP pilcrows, WEB paragraphs and SBLGNT critical signs kept apart as three claim types; an SBLGNT sign claim at ZABSENT and a mark claim of any type at ZEMPTY are flagged (16:25 and an SBLGNT sign claim at the absent verses with their own notes, a claim naming a verse after 16:25 with the generic no-verse note) when the zone verse is the first verse the claim's clause names, the clause holds no absence phrase, and no verse named in the clause carries the claimed type; the RP mid-verse pilcrow is keyed at its verse; the Hebrew-witness arms keep their rule ids over empty inventories (see the fabrication list). Its docstring calls such a claim RED; its printed status is only GREEN or FLAGS. `--marks3d-selftest` runs its selftest |
| `check_role_tokens.py rows.jsonl [--phase pre\\|post]` | role-token face qualifiers verified against verse and span. The phase comes from `--phase`, else from `role_tokens_phase.json` in `Rom/tools` beside the tool (never beside the rows), else STRICT (post); an absent or unreadable phase file means post. It REFUSES a file with zero refs entries (E-36), which is intended |
| `check_brief_vs_suite.py <brief>` | does the author brief carry a duty for every check the suite will measure it by? It overwrites `Rom/tools/brief_vs_suite.v1.json` whenever the brief resolves anywhere under `SP/Rom` (a lane brief in a subdirectory included, and the default brief); a brief outside `SP/Rom` writes nothing, and `--selftest` writes only to a temporary directory. Read its write sites before running it (E-67). With no argument it defaults to `Rom/AUTHOR_WAVE_BRIEF.v1.md` |
| `check_placeholders.py rows.jsonl [...]` | HARD (S1-02): RED on a match of the CWO-DAN-01 predicate (a Python %-format or str.format brace placeholder; it also matches ordinary prose in which a percent sign is followed by a space and a word beginning with s, d, r, i, f or x, such as a percentage followed by "in" or "from", and that is RED too) in any string value at any depth of any row; a placeholder of any other shape is not caught |
| `ngram7.py rows.jsonl [...]` | HARD: with no file argument it reads no row and prints GREEN, so always name the rows; `--gate N` moves the threshold and `--no-key-strip` turns off the key strip (fixture use only). A 7-gram of authored prose shared by NGATE or more rows is RED. It does not see prose inside curly double quotes (stripped whether or not it quotes the WEB), Greek runs, citation apparatus, the two licence strings, any 7-gram found verbatim in the WEB text, or the values of NSTRUCT structural keys (STRUCTKEYS, listed in `prose()`). It strips every formula key of the device inventory that contains "_" (KEYS_WITH_UNDERSCORE of the formula keys) before tokenizing; `TOP_LEVEL_KEYS` is empty. Its docstring still carries predecessor examples (lineage) |
| `cap_sweep.py rows.jsonl` | a row whose span is exactly one whole WEB chapter must carry confidence medium_low or low, `frontier_flag_considered` true, and a cap disclosure, which the code takes to be the chapter's verse count (as a substring) plus a cap phrase, both looked for only in `boundary_rationale`, `device_notes` and `strongest_rejected_alternative` (a disclosure in any other field is not seen, and the phrase test has no left word boundary, so "recap" counts); any failure is RED (E-02); a row with no span field is skipped |
| `rom_lib.py` | the shared library. It binds `greek_lib` from `greek_substrate/tools/greek_lib.py` by exact path, registering it as `sys.modules["greek_lib"]`, and never changes `sys.path` (2026-10-15: inserting that directory let its `citation_sweep.py` shadow a book's). It exposes `SBL_ABSENT`, `WEB_EMPTY`, `sbl_prints`, `REF` and `SPACES` |
| `_toolkit_selfcheck.py` | checks the Phase 0 artifacts against their bytes and one another, the zones and the doxology, the E-65 floor, the import-shadow probe, and the TOOLKIT_PINS of this file plus the existence of every chapter:verse token it names (a range end written as a bare verse number, and a dotted Rom.C.V ref, are not checked); `--artifacts-only` skips the toolkit checks; `--toolkit PATH` checks another copy; `--absent-ok NAME` declares one named input unread, and the verdict lists it |
| `gen_toolkit_rom.py OUT.md` | writes this file, create-only and LF only; it reads only the files it names and writes only OUT.md |
| `_test_tools_rom.py`, `_test_marks_tools_rom.py` | fixture tests for the T1 and T3 ports; their fixtures go only to a temporary directory. `_test_marks_tools_rom.py --manifest OUT.json` also writes OUT.json, so point it into your own scratch |

The other members (`check_web_quotes.py`, `check_refs_mirror.py`, `check_universals.py`, `check_register.py`,
`check_tiling.py`, `sweep.py`, `check_atomic_isolation.py`, `_punct_boundary_sweep.py`, `_audit_book_token_transform.py`)
state their contracts in their own docstrings (not all of them are suite members). Write sites (E-67):
`check_atomic_isolation.py` writes `SP/Rom/review_scope.json` when its input is `../draft_rows_combined.jsonl`, which is
also its default with no argument, and otherwise `<input>.review_scope.json` beside its input; `check_web_quotes.py
--selftest` and `check_universals.py --selftest` write only to a temporary directory; `_adapt_tools_rom.py --stage DIR`
writes the adapted tools and, through `py_compile`, a `__pycache__` into DIR (it refuses Rom/tools and John/tools as
DIR), and `--install DIR` writes into `Rom/tools` (it refuses on any residual, on a staged file that no longer matches a
fresh adaptation, and on a destination that exists and differs; after the residual check it installs tool by tool, so a refusal on a later tool leaves the tools before it already written into `Rom/tools`).

## Encoding + skeleton notes (READ before quoting Greek)

- **Quote tier (K2-D10 ruling).** `rom_lib.py`'s docstring still says to quote SBLGNT "with its signs, or claim skeleton". That clause is superseded: `citation_sweep.py` requires a byte quote, lists an SBLGNT quote without its signs as `sbl_sigla_stripped`, and makes a skeleton-tier quote RED. Quote the bytes, with the signs.
- **Quote bytes, never retype.** RP is NFC throughout. SBLGNT is Q037E_STATUS. **Never normalize a witness file**, and
  never quote an SBLGNT question mark as a semicolon.
- **SBLGNT's critical signs sit inside its text.** A quote across a sign either carries the sign or is judged
  `sbl_unsigned` by the normalizer; disclose the sign in the row where it matters (`check_marks.py`).
- **`rom_lib.skeleton` (greek_lib's) is a comparison key, not a quotation.** It decomposes (NFD) and drops every
  combining mark, casefolds, folds final sigma, deletes the elision marks (U+02BC, U+2019, U+1FBD, U+1FBF and the ASCII
  apostrophe: they become nothing, not a space), and turns all other punctuation, symbols and separators (U+037E and
  the critical signs among them) into spaces. Use it to compare RP with SBLGNT; never write its output into a row.
- **`greek_lib.py` is READ ONLY: never run it.** Import what you need through `rom_lib`.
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
- **E-65**: no figure of an earlier book in a Romans artifact. `_toolkit_selfcheck.py` runs a FLOOR for it, not a
  proof. Under the E-19 exact-path law it reads no directory: it takes the integer values of three or more digits in
  the predecessor JSON files it names by exact path (NPREDJSON named: PREDJSONLIST) and in the generated sections of
  the predecessor toolkits it names (NPREDTK: PREDTKLIST; a code point written U+XXXX there is set aside), less every integer value in the Romans top-level JSON files
  it names, and searches for them in the string values of those Romans JSON files, the Python string constants of the
  NOWNPY Romans Python files it names, and this file (not under `--artifacts-only`). A named predecessor file that
  cannot be read fails the floor unless the run declares it with `--absent-ok`, and the verdict lists every such
  declaration. It cannot see a number of one or two digits, a number that is also an integer anywhere in a named
  Romans JSON file, a non-integer, a predecessor figure in a file it does not name, a Romans file it does not name, a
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
  .replace("ZABSENT", "%s-%s" % (cv(absent[0]), cv(absent[-1])))
  .replace("ZEMPTY", "%s-%d" % (cv(empty[0]), emp_v + 2))
  .replace("NCLAIM", "%d" % len(claim_fams)).replace("CLAIMFAMS", ", ".join(claim_fams))
  .replace("NGATE", "%d" % ng_gate).replace("NSTRUCT", "%d" % len(struct_keys))
  .replace("STRUCTKEYS", ", ".join("`%s`" % k for k in struct_keys))
  .replace("Q037E_STATUS", ("NFC except U+037E GREEK QUESTION MARK, which it keeps byte-faithfully in %d verses (%s);"
                            " NFC would map it to U+003B" % (len(q_v), ", ".join(cv(r) for r in q_v))) if q_n
           else "NFC throughout")
  .replace("NPREDJSON", "%d" % len(pred_json)).replace("PREDJSONLIST", ", ".join("`%s`" % p for p in pred_json) or "none")
  .replace("NPREDTK", "%d" % len(pred_tk)).replace("PREDTKLIST", ", ".join("`%s`" % p for p in pred_tk) or "none")
  .replace("NOWNPY", "%d" % len(own_py)))

out = Path(sys.argv[1])
body = "\n".join(pl)
assert "\r" not in body
with open(out, "xb") as f:
    f.write(body.encode("utf-8"))
print(json.dumps({"wrote": str(out), "lines": body.count("\n"), "bytes": len(body.encode("utf-8"))}))
