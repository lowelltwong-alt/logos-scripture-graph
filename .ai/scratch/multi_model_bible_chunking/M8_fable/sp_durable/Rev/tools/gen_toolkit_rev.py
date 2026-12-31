#!/usr/bin/env python3
"""Generate Rev/tools/TOOLKIT.md from the Revelation Phase 0 artifacts and the installed Revelation tools (ported from
Rom/tools/gen_toolkit_rom.py by lane T4, rev_p0_toolkit_t4_a1#e1, claude-opus-5-5, an Opus build lane under OW-42 that
Fable checks).

Every figure in the sections "Book facts" through "Data files" is computed here from the bytes or the JSON artifacts;
none is typed. Every absence claimed in the fabrication list is asserted here against the bytes before the file is
written. Every tool fact is read from the installed tool's bytes when this runs, never from a reading of an earlier
copy: the suite's member list and HARD set, each tool's usage line, command-line flags, status words, REFUSED messages,
write sites and subprocess sites (E-67), ngram7's gate and structural keys, citation_sweep's armed claim families, the
adapter specs' tool lists, the sentences each tool's docstring states about the 12:18 / 13:1 seam, rev_lib's zone sets,
greek_lib's skeleton (probed through rev_lib), and the E-65 floor's source lists. A tool whose write-site count differs
from the count this file describes makes it refuse (E-67: an unstated write site is a defect); for the two fixture
tests the count and lines are stated as computed.

BK, the book directory, is a constant derived from this file's own location (this file lives in <BK>/tools), so the
orchestrator runs it unchanged in SP/Rev/tools to install. It reads only the files named below, by exact path, and
writes only its one argument. It checks every condition before writing and, if any fails, writes nothing and prints
every failed condition. Usage: PYTHONUTF8=1 python -B gen_toolkit_rev.py OUT.md   (OUT must not exist; create-only, LF)
"""
import ast
import json
import re
import sys
import unicodedata as ud
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

BK = Path(__file__).resolve().parent.parent          # SP/Rev when installed; the mirror's Rev when staged
TOOLS = BK / "tools"
SPECS = BK / "tool_specs"
SIGNS = "⸀⸁⸂⸃⸄⸅"
Q037E = ";"
BRK = "⟦⟧"
PIL = "¶"
FAILS = []


def need(ok, what):
    if not ok:
        FAILS.append(what)
    return bool(ok)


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
    j("pmarks_Rev.json")
dev, st, plan = j("rev_device_inventory.json"), j("rev_stage_report.json"), j("strategy_plan_Rev.json")
rp, sbl = rows("Rev_rp.txt"), rows("Rev_sbl.txt")
wraw = (BK / "Rev_web_clean.txt").read_bytes()
assert b"\r" not in wraw
web = wraw.decode("utf-8").split("\n")
web = web[:-1] if web and web[-1] == "" else web
wtext = "\n".join(web)

# ---- measured facts, each checked where the text below states it -------------------------------------------------
chap = {int(c): n for c, n in inv["chapters"].items()}
nv, nch = inv["total_verses"], len(chap)
need(inv["numbering_face"] == "WEB" and dev["numbering_face"] == "WEB", "inventories on the WEB face")
only = pm["sbl_only_verses"]
split = pm["sbl_split_remainder"]
assert len(only) == 1 and len(split) == 1, "the text below names one SBLGNT-only verse and one split remainder"
oc, ov = key(only[0])
sc, sv = key(split[0])
need(sc == oc + 1 and sv == 1 and ov == chap[oc] + 1,
     "the SBLGNT-only verse follows the last WEB verse of its chapter and the split remainder opens the next chapter")
need(len(rp) == nv and len(sbl) == nv + len(only), "verse totals")
need(list(sbl) == sorted(list(rp) + only, key=key), "SBLGNT carries the RP keys plus the SBLGNT-only verse, in order")
need(all(r not in rp and r in sbl for r in only) and all(r in rp and r in sbl for r in split), "zone verses by witness")
zones = om["zones"]
need(om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True, "offset-map flags")
need(all(z["offset"] == 0 for z in zones), "zones at offset 0")
zk = Counter(z["kind"] for z in zones)
need(set(zk) == {"sbl_only_verse", "sbl_split_remainder"}, "zone kinds")
z_only = [z for z in zones if z["kind"] == "sbl_only_verse"]
z_split = [z for z in zones if z["kind"] == "sbl_split_remainder"]
need([z["ref"] for z in z_only] == only and [z["ref"] for z in z_split] == split, "zone refs equal pmarks")
need(z_only[0].get("web_rp_home") == split[0] and z_split[0].get("sbl_only_partner") == only[0], "zone partners")
need([(z["ref"], z["kind"], z["offset"]) for z in dev["numbering"]["zones"]]
     == [(z["ref"], z["kind"], z["offset"]) for z in zones], "device inventory zones equal the offset map's")
need(vc["divergent_chapters"] == sorted({key(r)[0] for r in only}), "divergent chapters")
nia = vc["verses_not_in_all_three"]
need([x["ref"] for x in nia] == only and all(x["sbl"] and not x["web"] and not x["rp"] for x in nia), "verses not in all")
need(vc["crosswalk_flags"] == [], "no crosswalk flag")
last = lambda w, c: max(key(r)[1] for r in w if key(r)[0] == c)  # noqa: E731
need(last(rp, oc) == chap[oc] == ov - 1 and last(sbl, oc) == ov, "where each witness ends the zone chapter")
ranked = sorted(chap.items(), key=lambda kv: (-kv[1], kv[0]))
longest, second = ranked[0], [c for c, n in ranked if n == ranked[1][1]]
lo = min(chap.values())
shortest = [c for c, n in chap.items() if n == lo]

rp_tok = sum(len(t.split()) for t in rp.values())
sbl_tok = sum(len(t.split()) for t in sbl.values())
_s = spec_from_file_location("rev_lib", TOOLS / "rev_lib.py")
rl = module_from_spec(_s)
_s.loader.exec_module(rl)
need(rl.SBL_ONLY == frozenset(key(r) for r in only) and rl.SBL_SPLIT_REMAINDER == frozenset(key(r) for r in split),
     "rev_lib zone sets equal pmarks")
need(rl.SBL_ABSENT == frozenset() and rl.WEB_EMPTY == frozenset(), "rev_lib SBL_ABSENT and WEB_EMPTY empty")
need(tuple(rl.SPACES) == ("web", "rp", "sbl"), "rev_lib SPACES")
need(rl.LAST_VERSE[oc] == ov - 1 and rl.GREEK_LAST_VERSE[oc] == ov - 1 and rl.SBL_LAST_VERSE[oc] == ov,
     "rev_lib last-verse tables at the zone chapter")
# the standing clause: SBLGNT's only verse against the head of RP's split verse, compared through the skeleton
sk_only = rl.skeleton(sbl[only[0]]).split()
sk_rp_split = rl.skeleton(rp[split[0]]).split()
sk_sbl_split = rl.skeleton(sbl[split[0]]).split()
ncl = len(sk_only)
cl_diff = [i for i in range(ncl) if sk_only[i] != sk_rp_split[i]]
need(len(cl_diff) == 1 and sk_rp_split[cl_diff[0]] == sk_only[cl_diff[0]] + "ν",
     "the RP split verse opens with the SBLGNT-only clause, differing in one word by a final nu")
need(sk_sbl_split[:2] == sk_rp_split[ncl:ncl + 2], "SBLGNT's split verse opens with the words that follow the clause in RP")
rest_equal = sk_rp_split[ncl:] == sk_sbl_split
rp_clause = " ".join(rp[split[0]].split()[:ncl])
sbl_split_open = " ".join(sbl[split[0]].split()[:2])
need(rp[split[0]].startswith(rp_clause) and sbl[split[0]].startswith(sbl_split_open), "byte slices")
wl_split = [ln for ln in web[[i for i, ln in enumerate(web) if ln == "===== REVELATION %d =====" % sc][0]:]
            if ln.startswith("[v] %d " % sv)][0]
web_split_open = wl_split[len("[v] %d " % sv):wl_split.index("[fn]") + len("[fn]")] if "[fn]" in wl_split else ""
need(web_split_open and len(web_split_open.split()) <= 4, "the WEB split verse carries a footnote mark in its opening")
fn_note = re.search(r"footnote: '([^']+)'", pm["sbl_only_note"])
need(fn_note is not None, "pmarks sbl_only_note reports the WEB footnote")
fn_note = fn_note.group(1) if fn_note else ""

diff = sorted((k for k in rp if rl.skeleton(rp[k]) != rl.skeleton(sbl[k])), key=key)
need(diff == sorted(pm["rp_sbl_differences"], key=key) and len(diff) == dev["totals"]["rp_sbl_differing_verses"],
     "RP/SBLGNT differences re-derived")
need(split[0] in diff, "the split verse is among the differences")
sign_v = {k for k, v in sbl.items() if set(SIGNS) & set(v)}
nsigns = sum(1 for v in sbl.values() for c in v if c in SIGNS)
sign_chars = Counter(c for v in sbl.values() for c in v if c in SIGNS)
need(dev["totals"]["sbl_critical_signs"]["chars"] == {"U+%04X" % ord(c): sign_chars[c] for c in SIGNS}
     and dev["totals"]["sbl_critical_signs"]["site_verses"] == len(sign_v), "device inventory sign counts")
need(st["sbl"]["apparatus_sigla_MEASURED"]["chars"] == {"U+%04X" % ord(c): n for c, n in sign_chars.items()}
     and st["sbl"]["apparatus_sigla_MEASURED"]["verses_carrying_any"] == len(sign_v), "stage report sign counts")
need(set(pm["sbl_variant_sites"]) == sign_v, "variant sites equal the signed verses")
only_signed = [r for r in only if r in sign_v]
in_span = dev["totals"]["sbl_hits_with_a_sign_inside_the_span"]["count"]
q_v = sorted((k for k, v in sbl.items() if Q037E in v), key=key)
q_n = sum(v.count(Q037E) for v in sbl.values())
semi = {w: (sum(v.count(";") for v in d.values()), sum(1 for v in d.values() if ";" in v)) for w, d in
        (("rp", rp), ("sbl", sbl))}
need(all(ud.normalize("NFC", v) == v.replace(Q037E, ";") for v in sbl.values()), "SBLGNT NFC but for U+037E")
need(all(ud.normalize("NFC", v) == v for v in rp.values()), "RP NFC")
nbrk = sum(s.count(c) for s in (wtext, *rp.values(), *sbl.values()) for c in BRK)
need(nbrk == 0, "no double bracket")
# absences (fabrication list)
heb = lambda s: sum(1 for c in s if "֐" <= c <= "׿" or "יִ" <= c <= "ﭏ")  # noqa: E731
need(all(heb(s) == 0 for s in (wtext, *rp.values(), *sbl.values())), "no Hebrew-block code point")
need(not re.search("selah", wtext, re.I) and not any("σελα" in v.lower()
                                                      for v in list(rp.values()) + list(sbl.values())), "no selah")
need(not any(c in SIGNS or c in BRK or c in Q037E + PIL for v in rp.values() for c in v), "RP carries no sign etc.")
need(not any(k in pm for k in ("pe_samekh", "ketiv_qere", "paseq", "puncta", "special_letters", "selah")), "no Heb keys")
need(not any(k in pm for k in ("rp_pa_alternate_verses", "rp_pa_alternate_note")), "no PA keys")
ROM_ZONE_KEYS = ("sbl_absent_verses", "sbl_absent_note", "web_empty_verse_markers", "web_empty_note", "doxology_note")
need(not any(k in pm for k in ROM_ZONE_KEYS), "no Romans zone keys in pmarks")
need(max(chap) == nch and min(key(r)[1] for r in rp) == 1, "chapter and verse ranges")
need(all(chap[c] == last(rp, c) for c in chap), "chapter counts equal RP's last verses")
need(set(st["rp"]["pilcrow_verses"]) == set(pm["rp_paragraph_starts"]) | set(pm["rp_paragraph_midverse"]),
     "stage report pilcrow verses")
need(st["web"]["empty_verse_markers"] == [] and st["numbering"]["identity_throughout"] is False
     and st["numbering"]["verses_not_in_all_three"] == only and st["numbering"]["crosswalk_flags"] == [],
     "stage report numbering")
wrong_face = [r for r in only if r in pm["sbl_variant_sites"]]   # a ref no WEB verse carries, in a 'WEB' file

t = pm["tally"]
for k_, lst in (("rp_paragraph_starts", "rp_paragraph_starts"), ("rp_paragraph_midverse", "rp_paragraph_midverse"),
                ("rp_paragraph_midverse_without_start", "rp_paragraph_midverse_without_start"),
                ("web_paragraph_starts", "web_paragraph_starts"), ("web_paragraph_midverse", "web_paragraph_midverse"),
                ("sbl_variant_site_verses", "sbl_variant_sites"), ("rp_sbl_difference_verses", "rp_sbl_differences"),
                ("web_footnote_verses", "web_footnote_verses"), ("sbl_only_verses", "sbl_only_verses"),
                ("sbl_split_remainder_verses", "sbl_split_remainder")):
    need(t[k_] == len(pm[lst]), "tally " + k_)
mid = pm["rp_paragraph_midverse"]
offs = pm["rp_paragraph_midverse_offsets"]
mid_sites = sum(len(v) for v in offs.values())
need(list(mid) == list(offs) and all(mid[k] == offs[k][0] for k in mid) and t["rp_paragraph_midverse_sites"] == mid_sites,
     "mid-verse offsets")
mid_only = sorted(set(mid) - set(pm["rp_paragraph_starts"]), key=key)
need(mid_only == sorted(pm["rp_paragraph_midverse_without_start"], key=key), "mid-verse-only verses re-derived")
two_site = sorted((k for k, v in offs.items() if len(v) > 1), key=key)
need(all(len(offs[k]) == 2 for k in two_site), "every verse with more than one mid-verse pilcrow holds exactly two")
starts_v1 = [r for r in pm["rp_paragraph_starts"] if key(r)[1] == 1]
need(not starts_v1, "no RP verse-start pilcrow on a chapter's first verse")
agree = len(set(pm["rp_paragraph_starts"]) & set(pm["web_paragraph_starts"]))
need(agree == t["rp_and_web_agree_on_start"], "agree on start")
fn = sum(line.count("[fn]") for line in web)
need(fn == sum(pm["web_footnote_verses"].values()) == st["web"]["fn_sites"], "footnote marks")
need(split[0] in pm["web_footnote_verses"], "the WEB split verse is a footnote verse")
web_mid_distinct = len(set(pm["web_paragraph_midverse"]))
rp_mid = sorted(mid, key=key)
pmk = dev["paragraph_marks"]
need(pmk["rp_pilcrow"]["count"] == len(pm["rp_paragraph_starts"]) and pmk["rp_pilcrow_midverse"]["count"] == len(mid)
     and pmk["rp_pilcrow_midverse"]["sites"] == mid_sites
     and pmk["web_paragraph_start"]["count"] == len(pm["web_paragraph_starts"])
     and pmk["web_paragraph_midverse"]["entries"] == len(pm["web_paragraph_midverse"])
     and pmk["web_paragraph_midverse"]["distinct_verses"] == web_mid_distinct and pmk["overlap"]["count"] == agree,
     "device inventory paragraph marks equal pmarks")

# WEB line classes
cls = Counter()
cont = Counter()
web_keys, marker_lines = [], []
ch = 0
for line in web:
    m = re.match(r"===== REVELATION (\d+) =====$", line)
    if m:
        cls["banner"] += 1
        ch = int(m.group(1))
    elif line.startswith("[v] "):
        cls["verse"] += 1
        if re.match(r"\[v\] \d+ \[fn\]$", line):
            marker_lines.append(line)
        else:
            web_keys.append("Rev.%d.%s" % (ch, line.split()[1]))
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
need(sum(cls.values()) + sum(cont.values()) == len(web) and cls["banner"] == nch, "WEB classes sum")
need(not marker_lines and web_keys == list(rp), "the WEB extract carries the RP keys and no empty marker")
wf = dev["web_format"]
need(cls["verse"] == nv == wf["verse_lines"] == wf["verses"] and wf["chapter_banners"] == cls["banner"]
     and wf["paragraph_lines"] == cls["pil_bare"] + cls["pil_text"], "device inventory web_format")
need(cls["pil_bare"] == len(pm["web_paragraph_starts"]) and cls["pil_text"] == len(pm["web_paragraph_midverse"]),
     "WEB paragraph lines equal the pmarks starts and mid-verse entries")
apos = wtext.count("’")
need(apos > 0 and wtext.count("'") == 0, "apostrophes")

fam = Counter(f["family"] for f in dev["formulae"].values())
pc = dev["position_census"]
csc = dev["citation_sweep_constants"]
how = dev["how_these_are_used"]
need(not any(h.startswith("RULE:") for h in how), "no RULE: prefix")
nhyp = sum(1 for h in how if h.lower().startswith("hypothesis"))
need(0 < nhyp < len(how), "some how lines are hypotheses")
sa = dev["self_assertions"]
need(all(x.get("result") is True for x in sa), "self-assertions hold")
pb = dev["produced_by"]
corr = re.match(r"(\S+)", pb.get("corrected_by", ""))
nkey_us = sum(1 for k in dev["formulae"] if "_" in k)
pair_fams = sorted(k[:-len("_PAIRS")] for k in csc if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS"))
need(all(f + "_SBL_ONLY_PAIRS" in csc for f in pair_fams), "every _PAIRS set has its companion")
sbl_only_pair_fams = [f for f in pair_fams if csc[f + "_SBL_ONLY_PAIRS"]]
need(csc["DEVICE_NO_ONSET"] == [] and csc["split_zone_hits"] == {}, "DEVICE_NO_ONSET and split_zone_hits empty")

# ---- tool facts read from the tools' own code --------------------------------------------------------------------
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
need("language_zones" not in members and "--write" not in suite_src, "no language_zones member; no --write")
FLAG_MEMBERS = ("web_quotes", "refs_mirror", "mark_symmetry", "universals", "register")
need(re.search(r'for k in \("web_quotes", "refs_mirror", "mark_symmetry",\s+"universals", "register"\)\)', suite_src),
     "suite flag members")
suite_usage_exit = None
for n in ast.walk(ast.parse(suite_src)):
    if isinstance(n, ast.If) and ast.unparse(n.test) == "len(sys.argv) < 2 or sys.argv[1].startswith('-')":
        rets = [r.value.value for r in ast.walk(n) if isinstance(r, ast.Return) and isinstance(r.value, ast.Constant)]
        suite_usage_exit = rets[0] if rets else None
need(suite_usage_exit is not None, "suite usage branch returns a code")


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
need("args = [a for a in sys.argv[1:] if not a.startswith(\"--\")]" in ng_src and "if not args" not in ng_src,
     "ngram7 reads no row when no file is named")
need("def attribution_strings():" in ng_src and 'for k in ("greek", "english")' in ng_src
     and '+ "|".join(re.escape(s) for s in attribution_strings() + LICENCE_STRINGS))' in ng_src and '.get("attribution")' in ng_src and 'raise SystemExit(f"ngram7: attribution.greek or attribution.english missing' in ng_src and "re.I" not in ng_src.split("def device_key_pattern():")[1].split("def rows_from")[0],
     "ngram7 breaks segments at the inventory's two attribution lines before the licence strings (Rev W0B, W0A1-D8)")


def _top_assign(text, var):
    for a in ast.parse(text).body:
        if isinstance(a, ast.Assign) and any(getattr(x, "id", None) == var for x in a.targets):
            return ast.literal_eval(a.value)
    raise SystemExit("%s not found" % var)


cs_src = src("citation_sweep.py")
armed = list(_top_assign(cs_src, "DEVICE_CLAIM_ARMED"))
translit = sorted(_top_assign(cs_src, "DEVICE_CLAIM_TRANSLIT"))
clean = csc["claim_arm_candidates_measured_clean"]
not_armed = sorted(set(clean) - set(armed))
need(set(armed) <= set(clean) and all(f in pair_fams for f in armed), "armed families are measured clean and paired")
need("for fam in DEVICE_CLAIM_ARMED}" in cs_src, "DEVICE_CLAIM_RX is built over DEVICE_CLAIM_ARMED")
need("sys.path.insert(0, str(Path(__file__).resolve().parent))" in cs_src, "citation_sweep puts its own dir first")
need("ZONE_PAIRS = frozenset(SBL_ONLY) | frozenset(SBL_SPLIT_REMAINDER)" in cs_src, "citation_sweep zone set")
for anchor in ("zone_ref_warns", "sbl_sigla_stripped", "nfd_degraded", "THE TIER RULE: byte is required.",
               "accent_stripped, skeleton and none are RED", "WEB FOOTNOTE QUOTE (WARN)", "Andreas", "Rufinus",
               "Complutensian", "Marcion's text (a Pauline witness)", "PROSE dual-pair arithmetic",
               "# TAIL REF arm (", "# PROSE REF arm (", '"status": "GREEN" if not problems else "RED"'):
    need(anchor in cs_src, "citation_sweep anchor %r" % anchor)
norm_src = src("normalize_greek_in_json.py")
need('WITNESSES = ("Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt")' in norm_src and 'if write and stats["fixed"]:'
     in norm_src, "normalizer witnesses and --write condition")
cm_src = src("check_marks.py")
need('"status": "GREEN" if not flags else "FLAGS"' in cm_src and '"status": "RED"' not in cm_src, "check_marks status")
need("t3b_own.append((len(prose_of(row)), len(text)))" in cm_src
     and "if not any(a_ <= n_.start() and n_.end() <= b_ for a_, b_ in t3b_own))" in cm_src
     and "for f in sys.argv[1:]:" in cm_src, "check_marks rule 2 under the T3B ruling (C5)")
rt_src = src("check_role_tokens.py")
need('"role_tokens_phase.json"' in rt_src and "elif qual == \"interior\" and not DEVICE_WORD.search(note):" in rt_src,
     "role_tokens phase file and the :interior device gate")
bvs_src = src("check_brief_vs_suite.py")
need('REPORT = Path(__file__).resolve().parent / "brief_vs_suite.v1.json"' in bvs_src
     and 'own = EZ.resolve() in BRIEF.resolve().parents' in bvs_src and '(EZ / "AUTHOR_WAVE_BRIEF.v1.md")' in bvs_src
     and "EZ = Path(__file__).resolve().parent.parent" in bvs_src, "brief checker write site")
ai_src = src("check_atomic_isolation.py")
need('else SPBOOK / "draft_rows_combined.jsonl"' in ai_src and 'out_path = SPBOOK / "review_scope.json"' in ai_src
     and 'out_path = rows_path.with_suffix(rows_path.suffix + ".review_scope.json")' in ai_src, "atomic isolation")
ad_src = src("_adapt_tools_rev.py")
need("py_compile.compile(str(target / name), doraise=True)" in ad_src and "dst = REV_TOOLS / name" in ad_src
     and 'if mode == "--stage" and target.resolve() in (REV_TOOLS, ROM_TOOLS):' in ad_src
     and "# verify every tool first: no partial install (K2-D3)" in ad_src, "adapter stage/install")
protected = sorted(_top_assign(ad_src, "PROTECTED"))
tm_src = src("_test_marks_tools_rev.py")
need("Path(A.manifest).write_text(" in tm_src and 'ap.add_argument("--tools-dir", default=None)' in tm_src,
     "marks test manifest and tools-dir")
rl_src = src("rev_lib.py")
need('GREEK_TOOLS = SP.parent / "greek_substrate" / "tools"' in rl_src and 'sys.modules["greek_lib"] = mod' in rl_src,
     "rev_lib binds greek_lib by path")
need("quote SBLGNT with its signs, or claim skeleton" in rl_src, "rev_lib docstring's superseded quote clause")
cap_src = src("cap_sweep.py")
need("Any failure = RED." in cap_src and 'else "rows.jsonl"' in cap_src and all(
    f in cap_src for f in ("boundary_rationale", "device_notes", "strongest_rejected_alternative",
                           "frontier_flag_considered", "medium_low")), "cap_sweep")
ph_src = src("check_placeholders.py")
need('needle in norm_english(d["clean"]).lower()' in src("sweep.py"), "sweep.py folds the WEB haystack (TB I09)")
need("CWO-DAN-01" in ph_src, "placeholders predicate id")
base_tools = list(_top_assign(src("_adapt_tools_rev_spec.py"), "TOOLS"))
t1_tools = list(_top_assign((SPECS / "spec_t1.py").read_text(encoding="utf-8"), "TOOLS"))
t3_tools = list(_top_assign((SPECS / "spec_t3.py").read_text(encoding="utf-8"), "TOOLS"))
TOOL_FILES = ("run_validator_suite.py", "citation_sweep.py", "normalize_greek_in_json.py", "check_marks.py",
              "check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py",
              "check_register.py", "check_role_tokens.py", "check_tiling.py", "check_placeholders.py",
              "check_brief_vs_suite.py", "ngram7.py", "_punct_boundary_sweep.py", "check_atomic_isolation.py",
              "sweep.py", "_audit_book_token_transform.py", "_test_tools_rev.py", "_test_marks_tools_rev.py",
              "_adapt_tools_rev.py", "_adapt_tools_rev_spec.py", "rev_lib.py", "gen_toolkit_rev.py",
              "_toolkit_selfcheck.py")
need(set(base_tools + t1_tools + t3_tools) <= set(TOOL_FILES) and len(set(base_tools + t1_tools + t3_tools))
     == len(base_tools) + len(t1_tools) + len(t3_tools), "the specs adapt disjoint installed tools")

# skeleton behaviour, probed through rev_lib (greek_lib's skeleton): each statement in the encoding notes
sk = rl.skeleton
need(sk("ἈΝΘΡΩΠΟΣ") == "ανθρωποσ"
     and sk("λόγος") == "λογοσ", "skeleton: marks, case, final sigma")
need(all(sk("δ" + e + "α") == "δα" for e in ("ʼ", "’", "᾽", "᾿", "'")),
     "skeleton deletes the elision marks")
need(all(sk("α" + p + "β") == "α β" for p in (Q037E, ";", "·", "·", ".", ",") + tuple(SIGNS)),
     "skeleton turns punctuation and the signs into a space")

# E-67: write and subprocess sites, read from each tool's syntax tree
WRITE_ATTRS = {"write_text", "write_bytes", "mkdir", "touch", "unlink", "rmdir", "symlink_to", "hardlink_to"}
WRITE_FUNCS = {"py_compile.compile", "json.dump", "shutil.copy", "shutil.copy2", "shutil.copyfile", "shutil.copytree",
               "shutil.move", "shutil.rmtree", "os.remove", "os.unlink", "os.rename", "os.replace", "os.makedirs",
               "os.mkdir", "os.rmdir", "tempfile.TemporaryDirectory", "tempfile.mkdtemp", "tempfile.mkstemp",
               "tempfile.NamedTemporaryFile", "tempfile.TemporaryFile", "TemporaryDirectory", "mkdtemp",
               "NamedTemporaryFile", "copyfile", "copy2", "rmtree", "makedirs"}
SPAWN_FUNCS = {"subprocess.run", "subprocess.Popen", "subprocess.call", "subprocess.check_call",
               "subprocess.check_output", "os.system", "os.popen", "run", "Popen"}


def scan(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    writes, spawns = [], []
    for n in ast.walk(tree):
        if not isinstance(n, ast.Call):
            continue
        f = ast.unparse(n.func)
        if isinstance(n.func, ast.Attribute) and n.func.attr in WRITE_ATTRS or f in WRITE_FUNCS:
            writes.append(n.lineno)
        elif f == "open":
            mode = n.args[1] if len(n.args) > 1 else next((k.value for k in n.keywords if k.arg == "mode"), None)
            if mode is not None and (not isinstance(mode, ast.Constant) or set(str(mode.value)) & set("wxa+")):
                writes.append(n.lineno)
        elif f in SPAWN_FUNCS:
            spawns.append(n.lineno)
    return sorted(writes), sorted(spawns)


WRITES_DESCRIBED = {   # tool -> (write sites, where they write and when); every other scanned file has none
    "run_validator_suite.py": (1, "`<rows>.validator_report.json` BESIDE ITS INPUT"),
    "normalize_greek_in_json.py": (2, "only under `--write` and only when at least one run is `fixed`: the input file"
                                      " itself, re-serialised whole (one site for `.jsonl`, one for JSON)"),
    "check_web_quotes.py": (2, "`--selftest` only: a temporary directory and a fixture inside it"),
    "check_universals.py": (2, "`--selftest` only: a temporary directory and a fixture inside it"),
    "check_brief_vs_suite.py": (4, "`--selftest`: a temporary directory and two fixture briefs in it; otherwise"
                                   " `Rev/tools/brief_vs_suite.v1.json`, overwritten whenever the brief resolves anywhere"
                                   " under `SP/Rev`"),
    "check_atomic_isolation.py": (1, "`SP/Rev/review_scope.json` when its input resolves to `../draft_rows_combined.jsonl`"
                                     " (also its default with no argument), otherwise `<input>.review_scope.json` beside"
                                     " its input"),
    "_adapt_tools_rev.py": (4, "`--stage DIR`: DIR (created) and each adapted tool in it, compiled by `py_compile` (so a"
                               " `__pycache__` too); `--install DIR`: each tool into `Rev/tools`"),
    "gen_toolkit_rev.py": (1, "its one argument, create-only"),
}
COMPUTED_ONLY = ("_test_tools_rev.py", "_test_marks_tools_rev.py")   # stated as computed, not held to a count
scan_paths = [(n, TOOLS / n) for n in TOOL_FILES] + [("_validate_strategy_rev.py", BK / "_validate_strategy_rev.py")]
site = {}
for n, p in scan_paths:
    w, s_ = scan(p)
    site[n] = (w, s_)
    if n not in COMPUTED_ONLY:
        need(len(w) == WRITES_DESCRIBED.get(n, (0, ""))[0],
             "E-67: %s has %d write sites (lines %s); this generator describes %d" % (
                 n, len(w), w, WRITES_DESCRIBED.get(n, (0, ""))[0]))


def doc_of(path):
    return ast.get_docstring(ast.parse(path.read_text(encoding="utf-8"))) or ""


def usage_of(name):
    doc = doc_of(TOOLS / name).split("\n")
    for i, ln in enumerate(doc):
        m = re.match(r"\s*(?:Usage|usage):?\s*(.*)$", ln)
        if m:
            u = m.group(1).strip() or (doc[i + 1].strip() if i + 1 < len(doc) else "")
            nxt = doc[i + 1].strip() if i + 1 < len(doc) else ""
            if m.group(1).strip() and nxt.startswith("python ") and name in nxt:
                u += " | " + nxt
            return u
    return None


def flags_of(name):
    out = set()
    for n in ast.walk(ast.parse(src(name))):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and re.fullmatch(r"--[a-z][a-z0-9-]*", n.value):
            out.add(n.value)
    return sorted(out)


def words_of(name):
    tree = ast.parse(src(name))
    docs = {id(b.body[0].value) for b in ast.walk(tree) if isinstance(b, (ast.Module, ast.FunctionDef, ast.ClassDef))
            and b.body and isinstance(b.body[0], ast.Expr) and isinstance(b.body[0].value, ast.Constant)}
    return sorted({n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and id(n) not in docs
                   and n.value in ("GREEN", "RED", "FLAGS", "ERROR", "WARN", "PASS", "FAIL")})


def refused_of(name):
    return sorted({n.value.split("%")[0].strip()[:90] for n in ast.walk(ast.parse(src(name)))
                   if isinstance(n, ast.Constant) and isinstance(n.value, str) and n.value.startswith("REFUSED")})


SEAM = re.compile(r"(?<![\d.:])(?:%d:%d|%d:%d)(?![\d])|Rev\.%d\.%d\b|Rev\.%d\.%d\b" % (oc, ov, sc, sv, oc, ov, sc, sv))


def seam_sentences(path):
    flat = re.sub(r"\s+", " ", doc_of(path)).strip()
    sents = re.split(r"(?<=[.;:])\s+(?=- )|(?<=[.])\s+(?=[A-Z(])", flat)   # sentences, and each list item apart
    return [s for s in sents if SEAM.search(s)]


def _selfcheck_list(var):
    return _top_assign(src("_toolkit_selfcheck.py"), var)


pred_json, pred_tk, own_py = (_selfcheck_list(v) for v in ("PREDECESSOR_JSON", "PREDECESSOR_TOOLKITS", "OWN_PY"))
if FAILS:
    print(json.dumps({"refused": True, "failed": FAILS}, ensure_ascii=False, indent=1))
    raise SystemExit(1)

pl = []
P = pl.append
P("""# Revelation shared verification toolkit (built in Phase 0 by the orchestrator; Fable mesh, OW-42)

**USE these tools. Do NOT rebuild, copy, or re-derive any of them.** Every brief points here. Work in a
UNIQUELY-NAMED private subdirectory of YOUR OWN session scratchpad. Never write scratch into SP/Rev or at any
scratchpad root, and write no debug files anywhere under SP, including SP output directories during self-check.

Run everything with `PYTHONUTF8=1 python -B <tool> ...` from this directory. The tools print Greek, which the default
Windows console codec cannot encode, and `-B` keeps `__pycache__` out of SP.

**Revelation is one of the six books of the owner's OW-36 queue.** Its witnesses are Greek: RP primary and SBLGNT
secondary (OW-31), with the WEB as the English face. Revelation's numbering is NOT identity, though no verse moves:
SBLGNT alone prints a verse at the seam between chapters 12 and 13, and its next verse lacks the clause that WEB and RP
print there. Under OW-42 (Revelation only) Fable subagents are architect, checker and boss, Opus 5.5 subagents do
bounded build and writer work that Fable checks, and the orchestrator never stands in for a Fable ruling. At the end of
the campaign Fable reviews each book's least-confident chunks and the orchestrator's notes on them (OW-28). The
orchestrator reads that as every row graded low or medium_low, with its notes; that reading is INFERRED, not the
owner's words.

The sections from "Book facts" through "Data files" are GENERATED by a script the orchestrator runs (`gen_toolkit_rev.py`,
written by the Opus build lane T4 and corrected under a Fable ruling, OW-42)
from the Revelation artifacts named beside each figure; no figure there was typed in. In "Staged tools" the bracketed facts
of each row and the seam quotations are read from the installed tools' bytes by the same script, and so are the figures
and name lists it formats into a row from a tool's code; the wording of each contract sentence is written by hand, and
the script holds some of it to the tool's code by text anchors, refusing to write when one is missing, which is a weaker
hold than a test of the tool. `_toolkit_selfcheck.py` re-checks the pinned figures
(TOOLKIT_PINS). No figure in this file comes from another book unless the text labels it as lineage.

---

## Book facts (Phase 0 verified: trust these, do not re-derive)
""")
P("**%d verses / %d chapters on the WEB and RP faces; SBLGNT prints %d** (it alone prints %s;"
  " `../web_greek_verse_check.json`). Longest chapter: %d (%d vv), then %s (%d). Shortest: %s (%d vv). Chapter counts"
  " are on the WEB face (`../verse_inventory.json`)." % (
      nv, nch, len(sbl), cv(only[0]), longest[0], longest[1], " and ".join(map(str, second)), ranked[1][1],
      ", ".join(map(str, shortest)), lo))
P("")
P("## Numbering\n")
P("- **Not identity, but no verse moves** (`../web_greek_offset_map.json`: `identity_throughout` false,"
  " `ref_offset_zero_throughout` true). Its %d zones, each at offset 0: %d `sbl_only_verse` (%s) and %d"
  " `sbl_split_remainder` (%s). A consumer asserts both flags and fails closed if `ref_offset_zero_throughout` is false (this file's rule; the map does not state it),"
  " and, because `identity_throughout` is false, handles every zone explicitly (the map's"
  " `obligation_on_consumers`). A WEB ref is the RP ref in all %d verses, and the SBLGNT ref for every WEB verse; no"
  " dual is written." % (len(zones), zk["sbl_only_verse"], ", ".join(cv(r) for r in only),
                         zk["sbl_split_remainder"], ", ".join(cv(r) for r in split), nv))
P("- **%s is SBLGNT's alone.** SBLGNT prints it; WEB and RP do not number it, and end chapter %d at %s"
  " (`../pmarks_Rev.json` `sbl_only_verses`; `rev_lib.SBL_ONLY`). A bare, `web:` or `rp:` citation of %s names no"
  " verse; an `sbl:` citation of %s is real. Divergent chapters: %s; verses not in all three witnesses: %d (%s,"
  " printed by SBLGNT only); crosswalk flags: %d (`../web_greek_verse_check.json`)." % (
      cv(only[0]), oc, cv("Rev.%d.%d" % (oc, ov - 1)), cv(only[0]), cv(only[0]), vc["divergent_chapters"], len(nia),
      ", ".join(cv(x["ref"]) for x in nia), len(vc["crosswalk_flags"])))
o_tok, r_tok = sbl[only[0]].split(), rp[split[0]].split()
need(all(len(rl.skeleton(x).split()) == 1 for x in o_tok + r_tok[:ncl]), "clause tokens align with skeleton words")
nu_in_cs = bool(re.search(r"(?<![A-Za-z])NU(?![A-Za-z])", cs_src))
if FAILS:
    print(json.dumps({"refused": True, "failed": FAILS}, ensure_ascii=False, indent=1))
    raise SystemExit(1)
P("- **%s is SBLGNT's split remainder.** SBLGNT's %s reads `%s`, the standing clause, in the third person as"
  " `../pmarks_Rev.json` `sbl_only_note` reads it. WEB and RP print that clause at the head of %s, in the first person"
  " by the same note (RP `%s`; WEB `%s`), so SBLGNT's %s opens at `%s` (`../pmarks_Rev.json` `sbl_split_remainder`;"
  " `rev_lib.SBL_SPLIT_REMAINDER`). After the skeleton the two forms of the clause differ in %d word (SBLGNT `%s`,"
  " RP `%s`), and %s. `../pmarks_Rev.json` `sbl_only_note` REPORTS that the WEB footnote at %s reads '%s'; the"
  " footnote's text is in `../Rev_web.usfm`, which no tool here reads. Whether the clause closes the dragon narrative"
  " or opens the beast vision is a strategy question: the plan's `zone_dispositions` (`../strategy_plan_Rev.json`)"
  " govern how a row holds and discloses it." % (
      cv(split[0]), cv(only[0]), sbl[only[0]], cv(split[0]), rp_clause, web_split_open, cv(split[0]), sbl_split_open,
      len(cl_diff), o_tok[cl_diff[0]], r_tok[cl_diff[0]],
      ("the rest of RP's %s equals SBLGNT's %s" % (cv(split[0]), cv(split[0]))) if rest_equal else
      ("RP's and SBLGNT's %s still differ after the clause" % cv(split[0])), cv(split[0]), fn_note))
P("- Three ref spaces, `web:`, `rp:` and `sbl:` (`rev_lib.REF`, `rev_lib.SPACES`), each read on its own last-verse"
  " table (`rev_lib.LAST_VERSE`, `GREEK_LAST_VERSE`, `SBL_LAST_VERSE`). Every ref in the Phase 0 artifacts is on the"
  " WEB face (`../pmarks_Rev.json` `numbering`) except %s, which no WEB verse carries: it stands in `sbl_only_verses`%s"
  " on SBLGNT's face.\n" % (", ".join(cv(r) for r in only), (" and in `sbl_variant_sites`" if wrong_face else "")))
P("## Witnesses\n")
P("- **RP, primary** (OW-31): `../Rev_rp.txt`, %d lines, %d whitespace tokens. **SBLGNT, secondary**:"
  " `../Rev_sbl.txt`, %d lines, %d whitespace tokens. Swete is an OT reference text and plays no part here."
  % (len(rp), rp_tok, len(sbl), sbl_tok))
P("- **RP and SBLGNT wording differ in %d verses** after the skeleton (`pmarks_Rev.json` `rp_sbl_differences`,"
  " over the %d verses both print; %s is among them). Where they differ, disclose both and argue from neither alone."
  % (len(diff), len(rp), cv(split[0])))
P("- **SBLGNT carries %d inline critical signs over %d verses** (%s; kept in the bytes; %s among the signed verses)."
  " The skeleton turns a sign into a space. A quotation that crosses a sign matches SBLGNT byte-exact only when it"
  " carries the sign; written without it, it stands only once the signs are removed, which the normalizer counts"
  " `sbl_unsigned` (not a defect) and `citation_sweep.py` accepts as `sbl_sigla_stripped`. %d device hits have a sign"
  " inside the matched span (`../rev_device_inventory.json` totals)." % (
      nsigns, len(sign_v), ", ".join("U+%04X %d" % (ord(c), sign_chars[c]) for c in SIGNS if sign_chars[c]),
      ", ".join(cv(r) for r in only_signed) or "no SBLGNT-only verse", in_span))
P("- **No Revelation witness carries a double bracket**: U+27E6 and U+27E7 occur %d times over `../Rev_rp.txt`,"
  " `../Rev_sbl.txt` and `../Rev_web_clean.txt`." % nbrk)
P("- Hebrew-block characters (U+0590-U+05FF, U+FB1D-U+FB4F) in the Greek witnesses and the WEB extract: 0.\n")
P("### Fabrication classes for Revelation (fabrications; RED where `citation_sweep.py` says so, FLAGS where"
  " `check_marks.py` does)\n")
P("""Every byte-level absence below (code points, words, keys and verses) was byte-swept by the generator of this file over `../Rev_rp.txt`, `../Rev_sbl.txt` and
`../Rev_web_clean.txt` (LF bytes, no CR) and `../pmarks_Rev.json`; it refuses to write the file if one fails.

- **The Hebrew-witness device layers have no site in Revelation.** `../pmarks_Rev.json` carries no PE/SAMEKH,
  Ketiv/Qere, paseq, puncta, special-letter or selah key; the three extracts hold zero Hebrew code points; "selah"
  occurs zero times in the WEB and σελα zero times in either Greek witness. `check_marks.py` keeps those rule ids over EMPTY
  inventories: a positive claim of any of them is FLAGGED there, and a denial passes. The suite runs `check_marks.py`
  as `mark_symmetry`, a triage member, not a HARD one. `citation_sweep.py`'s Hebrew claim arms are RED on a positive
  claim in a ref annotation. Do not port a Hebrew-book claim shape into a Revelation row.
- **There is no chapter %d and no verse 0.** A `boundary_evidence_refs` entry outside the book's chapter and verse
  ranges, in any of the three spaces, is RED in `citation_sweep.py` (REFS arm).
- **%s is no WEB or RP verse.** A bare, `web:` or `rp:` ref to it names no verse; quote nothing from WEB or RP there.
  Only `sbl:%s` names it, and `citation_sweep.py` always lists that ref under `zone_ref_warns`.
- **SBLGNT's %s has no standing clause.** A row that cites `sbl:%s` for the clause cites the wrong verse
  (`../pmarks_Rev.json` `sbl_split_note`). A Greek quote of the clause binds to RP %s (first person) or SBLGNT %s
  (third person), each against its own verse, never across (`citation_sweep.py` GREEK QUOTE BINDING).
- **Cross-tradition material is metadata, never evidence.** Papyri, majuscules and their sigla, minuscules, the
  commentators' texts, versions, fathers' citations, other critical editions (the Textus Receptus among them, and the
  NU text, which `../pmarks_Rev.json` `sbl_only_note` reports the WEB footnote at %s names) and the Septuagint (Swete
  is reference-only, OW-35) may stand in prose and never in `boundary_evidence_refs` (`citation_sweep.py` CROSS arm,
  E-23, which catches only the names, sigla and numbers of its closed list; any other witness in
  `boundary_evidence_refs` is a review-lane duty). NU_STATUS RP and SBLGNT are the book's own witnesses.
- **The Old Testament wording behind an allusion is not a Revelation witness.** Where the book alludes to Scripture,
  the Hebrew or Septuagint form of the source is in neither staged witness and no tool here can verify it. Quote the
  RP (and disclose the SBLGNT reading where they differ); name the source in prose only.
- **The SBLGNT apparatus is not read.** It stays local (OW-35, set B2) and no tool or brief opens it. A sign's
  presence at a verse is in `../pmarks_Rev.json` (`sbl_variant_sites`); WHICH manuscripts stand behind a sign is not
  derivable from any staged file, so a row that names them as if measured is a fabrication.
- **RP carries no critical sign, no double bracket, no U+037E and no pilcrow in its text.** A claim that the RP marks
  a variant is false on the bytes. RP's paragraph marks were removed into `../pmarks_Rev.json`.
""" % (nch + 1, cv(only[0]), only[0], cv(split[0]), split[0], cv(split[0]), cv(only[0]), cv(split[0])))
pl[-1] = pl[-1].replace("NU_STATUS", (
    "The token `NU` occurs in `citation_sweep.py`; whether its CROSS arm catches it is for its own tests to show."
    if nu_in_cs else "The token `NU` does not occur in `citation_sweep.py` at all (byte-swept by the generator), so"
    " its CROSS arm cannot catch it: a review-lane duty."))
P("### Disclosure inventories (`../pmarks_Rev.json`, WEB = Greek face)\n")
P("- **RP paragraph starts: %d** (none of them on a chapter's first verse), plus %d mid-verse verses holding %d"
  " pilcrows (%s; two each in %s); **%d of the mid-verse verses carry no verse-start pilcrow** (%s,"
  " `rp_paragraph_midverse_without_start`). **WEB paragraph starts: %d**, plus %d mid-verse entries in %d distinct"
  " verses; the two agree on %d starts. Edition paragraphing and translation formatting are tier-4 evidence and never"
  " drive a boundary (E-23)." % (
      len(pm["rp_paragraph_starts"]), len(mid), mid_sites, ", ".join(cv(r) for r in rp_mid),
      ", ".join(cv(r) for r in two_site), len(mid_only), ", ".join(cv(r) for r in mid_only),
      len(pm["web_paragraph_starts"]), len(pm["web_paragraph_midverse"]), web_mid_distinct, agree))
P("- **SBLGNT variant-site verses: %d** (`sbl_variant_sites`; %d of them %s, SBLGNT's own verse). A variant site is"
  " disclosed, never argued from alone." % (len(pm["sbl_variant_sites"]), len(wrong_face),
                                            ", ".join(cv(r) for r in wrong_face) or "none"))
P("- **RP/SBLGNT difference verses: %d** (`rp_sbl_differences`)." % len(pm["rp_sbl_differences"]))
P("- **SBLGNT-only verses: %d** (%s, `sbl_only_verses`); **SBLGNT split-remainder verses: %d** (%s,"
  " `sbl_split_remainder`)." % (len(only), ", ".join(cv(r) for r in only), len(split), ", ".join(cv(r) for r in split)))
P("- **WEB footnote verses: %d**, carrying %d `[fn]` marks; %s is one of them.\n" % (
    len(pm["web_footnote_verses"]), fn, cv(split[0])))
P("### DEVICE SPINE (`../rev_device_inventory.json`, WEB = Greek face)\n")
P("- **%d formula keys in %d families** (%s). Each entry gives its pattern, RP and SBLGNT counts and verses, witness"
  " disagreements, positions and quotes." % (len(dev["formulae"]), len(fam),
                                            ", ".join("%s %d" % (f, n) for f, n in sorted(fam.items()))))
P("- Position census (RP / SBLGNT): %s. A sentence-start position rests on the edition's punctuation." % "; ".join(
    "%s %s" % (k.replace("_", " "), ", ".join("%s %d / %d" % (k2.replace("_", " "), pc["rp"][k][k2], pc["sbl"][k][k2])
                                               for k2 in sorted(pc["rp"][k]))) for k in sorted(pc["rp"])))
P("- `citation_sweep_constants`: %d keys, %d `<FAMILY>_PAIRS` sets each with its `_SBL_ONLY_PAIRS` set (non-empty for"
  " %s); `DEVICE_NO_ONSET` has %d entries and `split_zone_hits` %d. Reading candidates: %d. Its %d self-assertions are"
  " all recorded as holding (`result: true`, the file's own report). It was produced by `%s` on %s, recorded as `%s`%s."
  % (len(csc), len(pair_fams), ", ".join(sbl_only_pair_fams) or "none", len(csc["DEVICE_NO_ONSET"]),
     len(csc["split_zone_hits"]), len(dev["reading_candidates"]), len(sa), pb["execution_id"], pb["model"],
     pb["grader_role"], (", and corrected under `%s` (its `produced_by.corrected_by`)" % corr.group(1)) if corr else ""))
P("\n**How to use the spine** (%d lines, %d of them opening as a hypothesis to test, verbatim from the file):" % (
    len(how), nhyp))
for h in how:
    P("- " + h)
P("\n---\n")
P("## Reconciled strategy (`../book_strategy_Rev.md` + `../strategy_plan_Rev.json`)\n")
P("The plan is machine-readable and checked by `../_validate_strategy_rev.py`. The tables below are generated from the"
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
P("\n**`cal_no_onset`** (the plan's): %s Verses: %s." % (plan["cal_no_onset"]["rule"],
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
P("| `../Rev_rp.txt` | RP, `Rev.C.V\\ttext`, %d lines, NFC throughout (no U+037E; it carries %d U+003B semicolons in"
  " %d verses), pilcrows removed (they live in `../pmarks_Rev.json`); it has no %s and opens %s with the standing"
  " clause |" % (len(rp), semi["rp"][0], semi["rp"][1], cv(only[0]), cv(split[0])))
if q_n:
    q_txt = (" NFC except %d U+037E GREEK QUESTION MARK in %d verses (%s), kept byte-faithfully: NFC would rewrite each"
             " to U+003B, so never NFC-normalize this file before matching" % (q_n, len(q_v), ", ".join(cv(r) for r in q_v)))
else:
    q_txt = " NFC throughout"
P("| `../Rev_sbl.txt` | SBLGNT, same format, %d lines (it alone prints %s), critical signs kept.%s; it also carries %d"
  " U+003B semicolons in %d verses |" % (len(sbl), cv(only[0]), q_txt, semi["sbl"][0], semi["sbl"][1]))
P("| `../Rev_web.usfm` | the WEB member verbatim (digest recorded in the stage report); no tool here reads it |")
P("| `../Rev_web_clean.txt` | WEB extract, %d lines. By prefix: %d `===== REVELATION N =====` banners, %d `[v] N` verse"
  " lines (one per verse; no empty verse marker), `¶` paragraph lines (%d bare and %d carrying text: the %d WEB"
  " paragraph starts and the %d mid-verse entries), continuation lines that open with a space and a vertical bar (%s),"
  " and %d blank lines. The classes sum to the line count. `[fn]` marks %d note sites. U+2019 serves as the apostrophe and as the closing single quotation mark (%d of"
  " them; no U+0027). |" % (
      len(web), cls["banner"], cls["verse"], cls["pil_bare"], cls["pil_text"], len(pm["web_paragraph_starts"]),
      len(pm["web_paragraph_midverse"]), "; ".join("%s %d" % (k, n) for k, n in sorted(cont.items())), cls["blank"],
      fn, apos))
P("| `../rev_device_inventory.json` | the device spine above, with verse lists and the citation-sweep constants |")
P("| `../rev_stage_report.json` | source paths and digests and the staging counts |")
P("| `../pmarks_Rev.json` | paragraphing (with the RP mid-verse offsets), SBLGNT variant sites, RP/SBLGNT differences,"
  " the SBLGNT-only verse and the split remainder with their notes, WEB footnotes, tally |")
P("| `../strategy_plan_Rev.json` | the machine-readable strategy plan, checked by `../_validate_strategy_rev.py` |")
P("| `../verse_inventory.json` | per-chapter WEB counts, total %d (WEB face) |" % nv)
P("| `../web_greek_offset_map.json` | the crosswalk: %d zones, all at offset 0 |" % len(zones))
P("| `../web_greek_verse_check.json` | per-chapter counts in all three witnesses; divergent = %s |"
  % vc["divergent_chapters"])
P("| `../book_strategy_Rev.md` | the reconciled book strategy |\n")

# ---- staged tools: read from the tools' bytes --------------------------------------------------------------------


def facts(name):
    w, s_ = site[name]
    u = usage_of(name)
    bits = ["usage: `%s`" % u.replace("|", "\\|") if u else "no usage line in its docstring"]
    fl = flags_of(name)
    if fl:
        bits.append("flags read: %s" % ", ".join("`%s`" % f for f in fl))
    wd = words_of(name)
    if wd:
        bits.append("status words in its code: %s" % ", ".join(wd))
    rf = refused_of(name)
    if rf:
        bits.append("REFUSED messages: %s" % "; ".join('"%s"' % r.replace("|", "\\|") for r in rf))
    bits.append(("write sites: %d (line %s)" % (len(w), ", ".join(map(str, w)))) if w else "write sites: none")
    if s_:
        bits.append("spawn or wrapper calls, by name: %d (line %s)" % (len(s_), ", ".join(map(str, s_))))
    return " [" + "; ".join(bits) + "]"


ROWS = []
R = ROWS.append
R(("run_validator_suite.py rows.jsonl",
   "runs %d members (%s) and writes `<rows>.validator_report.json` BESIDE ITS INPUT, so run it only on rows in your own"
   " scratch; a missing or flag-shaped first argument writes nothing and exits %d. Any member whose status is ERROR is"
   " HARD and listed in `summary.dead_members` (K2 D1); the HARD set lives in its code, not its docstring:"
   " citation_sweep RED, ngram7 RED, cap_sweep RED or ERROR, role_tokens FLAGS or ERROR, placeholders RED, the E-01"
   " test (the normalizer ERROR, any `defect_count`, any NFC-only `fixed` run, or any citation_sweep"
   " `nfd_degraded_count`), and any member whose status is ERROR. %s feed `triage_flags` and are flags only."
   " `--reviews f1.json ...` adds files for the normalizer, web_quotes and universals. It never passes `--write` to the"
   " normalizer. There is no language_zones member (its docstring gives the reason)" % (
       len(members), ", ".join(members), suite_usage_exit, ", ".join(FLAG_MEMBERS)), "run_validator_suite.py"))
R(("citation_sweep.py ROWS",
   "ROWS is `.jsonl`, a JSON array or `{\"decisions\": [...]}`. Arms (RED unless WARN), as its docstring lists them:"
   " REFS, the grammar `(web\\|rp\\|sbl):Rev.C.V[-...]`, chapter and verse range per face (each face on its own"
   " last-verse table, so `sbl:%s` is a verse and a `web:` or `rp:` ref at %s is RED), verse 0, a range end that names"
   " no verse (never clamped), the TAIL REF arm (the T1B ruling: every further Rev ref written in an entry's tail must"
   " name a verse on its own face, a bare one on the entry's face, and a range joined by a dash other than a plain"
   " hyphen is refused), the dual arithmetic and the zone-disclosure arm (a ref that starts or ends at %s on any"
   " face, or at `sbl:%s`, with no dual cite or qualifier is a WARN, `zone_ref_warns`; `sbl:%s` is always listed, and a"
   " `= web:` dual or `(WEB n:m)` qualifier on it is RED); CROSS (E-23), a closed list of cross-tradition names, sigla"
   " and numbers; GREEK QUOTE BINDING, byte tier required, an nfc-tier match listed as `nfd_degraded`, a sign-free"
   " SBLGNT quote listed as `sbl_sigla_stripped`, accent_stripped, skeleton and none RED, and the standing clause bound"
   " to RP %s or SBLGNT %s, never across; the Hebrew claim arms over empty site sets; the DEVICE arm, whose `_PAIRS`"
   " sets, `DEVICE_NO_ONSET` and `split_zone_hits` it reads at run time from `../rev_device_inventory.json`, with claim"
   " arms on %d families (%s; %s also on its transliteration), each keyed on its Greek formulae; %d measured-clean"
   " candidates are not armed (%s; its code comment gives the reason); the WEB footnote quote WARN; and the prose"
   " dual-pair arithmetic, which is listed under `prose_pair_problems` and changes neither the status nor the exit"
   " code; and the PROSE REF arm (the T1B ruling), RED: a Rev ref written in any prose field, quote-bound or not, must"
   " name a verse on its own face (a bare dotted ref on the WEB face), so a `web:`, `rp:` or bare dotted ref to the"
   " SBLGNT-only verse is RED in prose too, while a number written chapter:verse without `Rev.` is not read."
   " `_test_tools_rev.py` asserts its arms" % (
       only[0], cv(only[0]), cv(split[0]), only[0], only[0], cv(split[0]), cv(only[0]), len(armed),
       ", ".join(armed), ", ".join(translit), len(not_armed), ", ".join(not_armed)), "citation_sweep.py"))
R(("normalize_greek_in_json.py [--write] file.json",
   "every Greek run in every string at any depth is looked for word-bounded in RP then SBLGNT; its tiers (an NFC-only"
   " match is HARD under E-01) are stated in its docstring. A witness file (`Rev_rp.txt`, `Rev_sbl.txt`,"
   " `Rev_web_clean.txt`) given as an argument is refused before anything is read. `--write` re-serialises the WHOLE"
   " input file in place whenever at least one run is `fixed` (a file with no fixed run is left untouched), so pass it"
   " only on scratch copies", "normalize_greek_in_json.py"))
R(("check_marks.py rows.jsonl [...]",
   "RP pilcrows, WEB paragraphs and SBLGNT critical signs kept apart as three claim types. Rule 2 (symmetry, RP only):"
   " an RP start at the row's onset seam, interior or close seam, or an RP mid-verse pilcrow in a span verse, is flagged"
   " unless an RP claim stands near that verse's number (the window is a constant of its code); under the T3B ruling (C5)"
   " a number inside the row's own span string or in `boundary_evidence_refs` discloses nothing, while a number in any"
   " other string field of the row still does. With no file argument it reads no row and prints GREEN. Its handling of"
   " the %s / %s"
   " seam is quoted from its docstring below; the Hebrew-witness arms keep their rule ids over empty inventories (see"
   " the fabrication list). Its printed status is only GREEN or FLAGS; the suite runs it as `mark_symmetry`, a triage"
   " member" % (cv(only[0]), cv(split[0])), "check_marks.py"))
R(("check_role_tokens.py rows.jsonl [--phase pre\\|post]",
   "role-token face qualifiers verified against verse and span. The phase comes from `--phase`, else from"
   " `role_tokens_phase.json` in `Rev/tools` beside the tool (never beside the rows), else STRICT (post); an absent or"
   " unreadable phase file means post. It refuses a file with zero refs entries (E-36), which is intended. An"
   " `:interior` qualifier on WARRANT-onset or WARRANT-close passes only when the entry's annotation carries a word of"
   " `DEVICE_WORD`, Revelation's device vocabulary under the TB ruling (I13): a lexical, word-initial test on Latin"
   " letters, so an ordinary word such as \"letter\", \"hearing\" or \"vision\" meets it and a device named only in Greek"
   " does not. Its seam"
   " handling is quoted below", "check_role_tokens.py"))
R(("check_brief_vs_suite.py <brief>",
   "does the author brief carry a duty for every check the suite will measure it by? It overwrites"
   " `Rev/tools/brief_vs_suite.v1.json` whenever the brief resolves anywhere under `SP/Rev` (a lane brief in a"
   " subdirectory included, and the default brief); a brief outside `SP/Rev` writes nothing, and `--selftest` writes"
   " only to a temporary directory. Read its write sites before running it (E-67). With no argument it defaults to"
   " `Rev/AUTHOR_WAVE_BRIEF.v1.md`", "check_brief_vs_suite.py"))
R(("check_placeholders.py rows.jsonl [...]",
   "HARD (S1-02): RED on a match of the CWO-DAN-01 predicate (a Python %-format or str.format brace placeholder; it"
   " also matches ordinary prose in which a percent sign is followed by a space and a word beginning with s, d, r, i, f"
   " or x, such as a percentage followed by \"in\" or \"from\", and that is RED too) in any string value at any depth of"
   " any row; a placeholder of any other shape is not caught", "check_placeholders.py"))
R(("ngram7.py rows.jsonl [...]",
   "HARD: with no file argument it reads no row and prints GREEN, so always name the rows; `--gate N` moves the"
   " threshold and `--no-key-strip` turns off the key strip (fixture use only). A 7-gram of authored prose shared by %d"
   " or more rows is RED. It does not see prose inside curly double quotes (stripped whether or not it quotes the WEB),"
   " Greek runs, citation apparatus, the two licence strings, the two attribution lines (read at run time from the"
   " device inventory's `attribution.greek` and `attribution.english`, matched exactly and case-sensitively before the"
   " licence strings; it stops with an error if either is absent, per the Fable W0B ruling), any 7-gram found"
   " verbatim in the WEB text, or the values"
   " of %d structural keys (%s, listed in `prose()`). It strips every formula key of the device inventory that"
   " contains \"_\" (%d of the formula keys) before tokenizing; `TOP_LEVEL_KEYS` is empty. Its docstring still carries"
   " predecessor examples (lineage)" % (ng_gate, len(struct_keys), ", ".join("`%s`" % k for k in struct_keys), nkey_us),
   "ngram7.py"))
R(("cap_sweep.py rows.jsonl",
   "a row whose span is exactly one whole WEB chapter must carry confidence medium_low or low,"
   " `frontier_flag_considered` true, and a cap disclosure, which the code takes to be the chapter's verse count (as a"
   " substring) plus a cap phrase, both looked for only in `boundary_rationale`, `device_notes` and"
   " `strongest_rejected_alternative` (a disclosure in any other field is not seen, and the phrase test has no left word"
   " boundary, so \"recap\" counts); any failure is RED (E-02); a row with no span field is skipped; with no argument it"
   " reads `rows.jsonl` in the current directory", "cap_sweep.py"))
R(("rev_lib.py",
   "the shared library. It binds `greek_lib` from `greek_substrate/tools/greek_lib.py` by exact path, registering it"
   " as `sys.modules[\"greek_lib\"]`, and never changes `sys.path`. It exposes `SBL_ONLY` = {%s} and"
   " `SBL_SPLIT_REMAINDER` = {%s} (read from `../pmarks_Rev.json`), `SBL_ABSENT` and `WEB_EMPTY` (both empty, kept for"
   " API parity with Romans' library), `LAST_VERSE`, `GREEK_LAST_VERSE`, `SBL_LAST_VERSE`, `sbl_prints`, `REF` and"
   " `SPACES`" % (cv(only[0]), cv(split[0])), "rev_lib.py"))
R(("_toolkit_selfcheck.py",
   "checks the Phase 0 artifacts against their bytes and one another, the %s and %s zones and the standing clause, the"
   " E-65 floor, the import-shadow probe, and the TOOLKIT_PINS of this file plus the existence of every chapter:verse"
   " token it names on the RP or SBLGNT face (a range end written as a bare verse number, a dotted Rev.C.V ref, and a"
   " line opening with `> `, which quotes a tool's own docstring, are not checked); `--artifacts-only` skips the"
   " toolkit checks; `--toolkit PATH` checks another copy; `--absent-ok NAME` declares one named input unread, and the"
   " verdict lists it" % (cv(only[0]), cv(split[0])), "_toolkit_selfcheck.py"))
R(("gen_toolkit_rev.py OUT.md",
   "writes this file, create-only and LF only; it reads only the files it names and writes only OUT.md; it refuses,"
   " writing nothing, when any condition it checks fails", "gen_toolkit_rev.py"))
R(("_test_tools_rev.py, _test_marks_tools_rev.py",
   "fixture tests for the T1 and T3 ports; their fixtures go only to a temporary directory (the write sites listed"
   " here are the generator's syntax-tree count, not a trace of each target). `_test_marks_tools_rev.py --manifest"
   " OUT.json` also writes OUT.json, so point it into your own scratch; `--tools-dir DIR` tests the tools in DIR", None))
P("""## Staged tools (Tier-0, ported from Romans)

The tools were ported from Romans' by `_adapt_tools_rev.py`: its base spec `_adapt_tools_rev_spec.py` adapts BASETOOLS;
the extra spec `../tool_specs/spec_t1.py` (lane T1) adapts T1TOOLS, and `../tool_specs/spec_t3.py` (lane T3) adapts
T3TOOLS. The adapter never writes PROTECTEDLIST. An amendment in Phase 0 goes under E-44 and keeps its `.pre_<sha12>`
copy beside the amended file. Where this table and a tool's code differ, the code is the contract and this table is
the defect. The bracketed facts in each row were read from the tool's bytes when this file was generated.

| tool | contract |
|---|---|""".replace("BASETOOLS", ", ".join("`%s`" % x for x in base_tools))
  .replace("T1TOOLS", ", ".join("`%s`" % x for x in t1_tools)).replace("T3TOOLS", ", ".join("`%s`" % x for x in t3_tools))
  .replace("PROTECTEDLIST", ", ".join("`%s`" % x for x in protected)))
for inv_, text, name in ROWS:
    if name is None:
        extra = " [%s]" % "; ".join("%s: write sites %d (line %s)" % (n, len(site[n][0]), ", ".join(map(str, site[n][0])))
                                    for n in COMPUTED_ONLY)
    elif name == "gen_toolkit_rev.py":         # its own constants hold the words it searches for: only its sites
        extra = " [write sites: %d (line %s)]" % (len(site[name][0]), ", ".join(map(str, site[name][0])))
    else:
        extra = facts(name)
    P("| `%s` | %s%s |" % (inv_, text, extra))
others = ("check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "check_register.py", "check_tiling.py",
          "sweep.py", "check_atomic_isolation.py", "_punct_boundary_sweep.py", "_audit_book_token_transform.py")
P("\nThe other tools (%s) state their contracts in their own docstrings (not all of them are suite members); their"
  " usage lines, as read: %s. `sweep.py --web` folds the WEB text as it folds the query (`rev_lib.norm_english`; the TB"
  " ruling, I09), so a phrase that crosses a `[fn]` mark is found." % (", ".join("`%s`" % x for x in others),
                                  "; ".join("`%s`" % (usage_of(x) or "%s: none" % x) for x in others)))
P("\n**Write sites (E-67).** The generator scanned the syntax tree of every installed tool, of"
  " `../_validate_strategy_rev.py` and of itself for calls that write, create or remove a file or directory, and"
  " refuses to write this file when a tool's count differs from what follows. %s. The two fixture tests (`_test_tools_rev.py`,"
  " `_test_marks_tools_rev.py`) are held to no count: their sites stand in their table row as the scan found them."
  " Every other scanned file has no"
  " write site. `_adapt_tools_rev.py --stage DIR` refuses `Rev/tools` and `Rom/tools` as DIR, and `--install DIR`"
  " refuses on any residual, on a staged file that no longer matches a fresh adaptation, and on a destination that"
  " exists and differs; it verifies every tool before it writes any, so a refusal leaves no partial install. Subprocess"
  " and wrapper-call sites (calls of `subprocess.*`, `os.system`, `os.popen` or of any function named `run` or `Popen`,"
  " counted by name in the syntax tree: neither the number of spawn statements nor of processes started; they run other"
  " tools, whose own write sites apply): %s.\n" % (
      "; ".join("`%s`: %d, %s" % (n, d[0], d[1]) for n, d in WRITES_DESCRIBED.items()),
      "; ".join("`%s` %d" % (n, len(site[n][1])) for n, _ in scan_paths if site[n][1]) or "none"))
P("### The %s / %s seam, in each tool's own words\n" % (cv(only[0]), cv(split[0])))
P("Read from each installed tool's docstring when this file was generated (sentences naming %s or %s); a line opening"
  " with `> ` quotes the tool and is the tool's claim, tested by its own tests, not this file's.\n" % (
      cv(only[0]), cv(split[0])))
for n in TOOL_FILES:
    if n in ("gen_toolkit_rev.py", "_toolkit_selfcheck.py"):
        continue
    ss = seam_sentences(TOOLS / n)
    if ss:
        P("**`%s`**\n" % n)
        for s_ in ss:
            P("> " + s_)
        P("")
P("""## Encoding + skeleton notes (READ before quoting Greek)

- **Quote tier.** `rev_lib.py`'s docstring still says to quote SBLGNT "with its signs, or claim skeleton" (carried
  from Romans' library, where the K2-D10 ruling superseded it). `citation_sweep.py` is the contract: it requires a byte
  quote, lists an SBLGNT quote without its signs as `sbl_sigla_stripped`, and makes a skeleton-tier quote RED. Quote
  the bytes, with the signs.
- **Quote bytes, never retype.** RP is NFC throughout and carries no U+037E. SBLGNT is Q037E_STATUS. Both carry U+003B
  semicolons in their text (counts in the data-file table). **Never normalize a witness file**, and never rewrite one
  semicolon form as the other.
- **SBLGNT's critical signs sit inside its text.** A quote across a sign either carries the sign or is judged
  `sbl_unsigned` by the normalizer; disclose the sign in the row where it matters (`check_marks.py`).
- **`rev_lib.skeleton` (greek_lib's) is a comparison key, not a quotation.** It decomposes and drops every combining
  mark, casefolds, folds final sigma, deletes the elision marks (U+02BC, U+2019, U+1FBD, U+1FBF and the ASCII
  apostrophe: they become nothing, not a space), and turns punctuation and the critical signs (U+037E, U+003B, U+00B7,
  U+0387, the full stop, the comma and U+2E00-U+2E05 among them) into spaces; the generator probed each of these
  through `rev_lib` before writing. Use it to compare RP with SBLGNT; never write its output into a row.
- **`greek_lib.py` is READ ONLY: never run it.** Import what you need through `rev_lib`.
- **No morphology layer is staged.** A grammatical claim (case, tense, mood, person) is the author's reading, not a
  measured fact of these files; say so where it carries a boundary.

## Standing rules (campaign governance)

- **No M7, comparison data, A/B lanes, or mixed-lane context, ever.** Re-derive every decision from the M8 witnesses.
- **Witness order (OW-31):** RP primary, SBLGNT secondary, Swete reference-only. The SBLGNT apparatus and the Swete
  files stay local and are never committed (OW-35).
- **OW-42 (Revelation):** every check lane is a Fable lane (or one Fable and one Opus lane for decorrelation), Fable
  rules every reconciliation, and Opus is never substituted into a Fable role.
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
- **E-65**: no figure of an earlier book in a Revelation artifact. `_toolkit_selfcheck.py` runs a FLOOR for it, not a
  proof. Under the E-19 exact-path law it reads no directory: it takes the integer values of three or more digits in
  the predecessor JSON files it names by exact path (NPREDJSON named: PREDJSONLIST) and in the generated sections of
  the predecessor toolkits it names (NPREDTK: PREDTKLIST; a code point written U+XXXX there is set aside), less every
  integer value in the Revelation top-level JSON files it names, and searches for them in the string values of those
  Revelation JSON files, the Python string constants of the NOWNPY Revelation Python files it names, and this file (not
  under `--artifacts-only`). A named predecessor file that cannot be read fails the floor unless the run declares it
  with `--absent-ok`, and the verdict lists every such declaration. It cannot see a number of one or two digits, a
  number that is also an integer anywhere in a named Revelation JSON file, a non-integer, a predecessor figure in a file
  it does not name, a Revelation file it does not name, a Python comment or integer literal, a number in a JSON key, a
  number followed directly by a comma or preceded by a period, colon or comma, digits joined by a comma with no space
  (read as one thousands figure), or a number written as chapter:verse or joined to a letter, a number written in
  words, a predecessor figure that stands only in a string value or a key of a named predecessor JSON file (only its
  integer values are collected), a number the selfcheck's E65_EXEMPT table exempts by file, number and context, any
  constant assigned at top level to E65_EXEMPT, PREDECESSOR_JSON or PREDECESSOR_TOOLKITS in a named Python file, or the
  old side of a SUBS entry in an adapter spec (`_adapt_tools_rev_spec.py`, `spec_t1.py`, `spec_t3.py`), or, in this
  file only, a source line number inside a `(line N, ...)` list after a site count (the table is not consulted for
  this file). Every other
  case stays a review-lane duty. Tool thresholds, window sizes and ruling counts in this file are code constants or
  rulings, not book figures, so E-65 does not reach them.
- **E-67**: read a tool's write sites before smoke-running it in SP. Run tools on foreign inputs only from scratch
  copies, and re-run every gate that scans a directory after placing a file into it.
- **E-73**: digests are taken on LF bytes; a file written with CR bytes is a defect, not a variant.
- **Absence must be proven, not assumed.** Every byte-level absence in the fabrication list above was byte-swept; its
  statements about tools and unstaged sources are tool contracts or rulings, not sweeps. If you need a new absence
  claim, sweep for it and cite the sweep.
""".replace("Q037E_STATUS", ("NFC except U+037E GREEK QUESTION MARK, which it keeps byte-faithfully in %d verses (%s);"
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
print(json.dumps({"wrote": str(out), "lines": body.count("\n"), "bytes": len(body.encode("utf-8")),
                  "write_sites": {n: site[n][0] for n, _ in scan_paths if site[n][0]}}))
