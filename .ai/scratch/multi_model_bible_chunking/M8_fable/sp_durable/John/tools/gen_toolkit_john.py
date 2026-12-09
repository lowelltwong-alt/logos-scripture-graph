#!/usr/bin/env python3
"""Generate John/tools/TOOLKIT.md from the John Phase 0 artifacts (orchestrator scratch generator).

Every figure in the sections "Book facts" through "Data files" is computed here from the bytes or the JSON artifacts;
none is typed. Every absence claimed in the fabrication list is asserted here against the bytes before the file is
written. Usage: PYTHONUTF8=1 python -B gen_toolkit_john.py OUT.md   (OUT must not exist; create-only)
"""
import json
import re
import sys
import unicodedata as ud
from collections import Counter
from pathlib import Path

BK = Path("C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/John")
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


inv, vc, om, pm = j("verse_inventory.json"), j("web_greek_verse_check.json"), j("web_greek_offset_map.json"), \
    j("pmarks_John.json")
dev, st, plan = j("john_device_inventory.json"), j("john_stage_report.json"), j("strategy_plan_John.json")
rp, sbl = rows("John_rp.txt"), rows("John_sbl.txt")
wraw = (BK / "John_web_clean.txt").read_bytes()
assert b"\r" not in wraw
web = wraw.decode("utf-8").split("\n")
web = web[:-1] if web and web[-1] == "" else web
wtext = "\n".join(web)

# ---- measured facts, each asserted where the text below states it ------------------------------------------------
chap = {int(c): n for c, n in inv["chapters"].items()}
nv, nch = inv["total_verses"], len(chap)
assert inv["numbering_face"] == "WEB" and dev["numbering_face"] == "WEB"
absent = pm["sbl_absent_verses"]
pa_alt = pm["rp_pa_alternate_verses"]
assert absent == ["John.5.4"] and list(sbl) == [k for k in rp if k not in absent]
assert len(rp) == nv and len(sbl) == nv - len(absent)
pa_all = dev["totals"]["pa"]["verses"]
pa_unflagged = dev["totals"]["pa"]["not_flagged"]
assert pa_all[0] == "John.7.53" and pa_all[-1] == "John.8.11" and set(pa_all) - set(pa_alt) == set(pa_unflagged)
assert all(k in rp and k in sbl for k in pa_all)
zones = om["zones"]
assert om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True
assert all(z["offset"] == 0 for z in zones)
zk = Counter(z["kind"] for z in zones)
assert [z["ref"] for z in zones if z["kind"] == "absent_in_sbl"] == absent
assert [z["ref"] for z in zones if z["kind"] == "rp_alternate_file_differs"] == pa_alt
assert vc["divergent_chapters"] == sorted({key(r)[0] for r in absent})
assert [x["ref"] for x in vc["verses_not_in_all_three"]] == absent if vc["verses_not_in_all_three"] and \
    isinstance(vc["verses_not_in_all_three"][0], dict) else True
assert [x["ref"] for x in vc["crosswalk_flags"]] == pa_alt
assert all(x.get("rp_separate_file_differs") == "PA.csv" for x in vc["crosswalk_flags"])
ranked = sorted(chap.items(), key=lambda kv: (-kv[1], kv[0]))
longest, second = ranked[0], [c for c, n in ranked if n == ranked[1][1]]
lo = min(chap.values())
shortest = [c for c, n in chap.items() if n == lo]

rp_tok = sum(len(t.split()) for t in rp.values())
sbl_tok = sum(len(t.split()) for t in sbl.values())
from importlib.util import spec_from_file_location, module_from_spec  # noqa: E402
_s = spec_from_file_location("john_lib", BK / "tools" / "john_lib.py")
jl = module_from_spec(_s)
_s.loader.exec_module(jl)
diff = sorted((k for k in sbl if jl.skeleton(rp[k]) != jl.skeleton(sbl[k])), key=key)
assert diff == sorted(pm["rp_sbl_differences"], key=key) and len(diff) == dev["totals"]["rp_sbl_differing_verses"]
sign_v = {k for k, v in sbl.items() if set(SIGNS) & set(v)}
nsigns = sum(1 for v in sbl.values() for c in v if c in SIGNS)
assert (nsigns, len(sign_v)) == (dev["totals"]["sbl_critical_signs"]["signs"], dev["totals"]["sbl_critical_signs"]["verses"])
assert set(pm["sbl_variant_sites"]) == sign_v
assert not (set(pa_all) & sign_v)
sign_chars = Counter(c for v in sbl.values() for c in v if c in SIGNS)
in_span = dev["totals"]["sbl_hits_with_a_sign_inside_the_span"]["count"]
q_v = sorted((k for k, v in sbl.items() if "\u037e" in v), key=key)
q_n = sum(v.count("\u037e") for v in sbl.values())
assert all(ud.normalize("NFC", v) == v.replace("\u037e", ";") for v in sbl.values())
assert all(ud.normalize("NFC", v) == v for v in rp.values())
brk = {k: (v.count("⟦"), v.count("⟧")) for k, v in sbl.items() if "⟦" in v or "⟧" in v}
assert brk == {"John.7.53": (1, 0), "John.8.11": (0, 1)}
assert dev["totals"]["sbl_double_brackets"]["chars"] == 2
assert not (set(brk) & set(pm["sbl_variant_sites"]))
# absences (fabrication list)
heb = lambda s: sum(1 for c in s if "\u0590" <= c <= "\u05ff" or "\ufb1d" <= c <= "\ufb4f")
for s in (wtext, *rp.values(), *sbl.values()):
    assert heb(s) == 0
assert dev["totals"]["hebrew_block_characters_in_greek_witnesses"] == 0
assert not re.search("selah", wtext, re.I) and not any("σελα" in v.lower() for v in list(rp.values()) + list(sbl.values()))
assert not any(c in SIGNS or c in "⟦⟧\u037e¶" for v in rp.values() for c in v)
assert not any(k in pm for k in ("pe_samekh", "ketiv_qere", "paseq", "puncta", "special_letters", "selah"))
assert max(chap) == nch and min(key(r)[1] for r in rp) == 1
assert all(chap[c] == max(key(r)[1] for r in rp if key(r)[0] == c) for c in chap)
assert set(st["rp"]["pilcrow_verses"]) == set(pm["rp_paragraph_starts"]) | set(pm["rp_paragraph_midverse"])

t = pm["tally"]
for k_, lst in (("rp_paragraph_starts", "rp_paragraph_starts"), ("rp_paragraph_midverse", "rp_paragraph_midverse"),
                ("web_paragraph_starts", "web_paragraph_starts"), ("web_paragraph_midverse", "web_paragraph_midverse"),
                ("sbl_variant_site_verses", "sbl_variant_sites"), ("rp_sbl_difference_verses", "rp_sbl_differences"),
                ("web_footnote_verses", "web_footnote_verses"), ("sbl_absent_verses", "sbl_absent_verses"),
                ("rp_pa_alternate_verses", "rp_pa_alternate_verses")):
    assert t[k_] == len(pm[lst]), k_
agree = len(set(pm["rp_paragraph_starts"]) & set(pm["web_paragraph_starts"]))
assert agree == t["rp_and_web_agree_on_start"]
fn = sum(line.count("[fn]") for line in web)
assert fn == sum(pm["web_footnote_verses"].values()) == st["web"]["fn_sites"]
web_mid_distinct = len(set(pm["web_paragraph_midverse"]))

# WEB line classes
cls = Counter()
cont = Counter()
for line in web:
    if re.match(r"===== JOHN \d+ =====$", line):
        cls["banner"] += 1
    elif line.startswith("[v] "):
        cls["verse"] += 1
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
assert sum(cls.values()) + sum(cont.values()) == len(web) and cls["verse"] == nv and cls["banner"] == nch
apos = wtext.count("\u2019")
assert apos > 0 and wtext.count("'") == 0

fam = Counter(f["family"] for f in dev["formulae"].values())
pc = dev["position_census"]
csc = dev["citation_sweep_constants"]
how = dev["how_these_are_used"]
nrule = sum(1 for h in how if h.startswith("RULE:"))
nhyp = sum(1 for h in how if h.startswith("HYPOTHESIS"))
assert nrule + nhyp == len(how)
sa = dev["self_assertions"]
assert all(x["holds"] for x in sa)
pb = dev["produced_by"]
nkey_us = sum(1 for k in dev["formulae"] if "_" in k)

pl = []
P = pl.append
P("""# John shared verification toolkit (m8-mesh-r3, built Phase 0 by the orchestrator)

**USE these tools. Do NOT rebuild, copy, or re-derive any of them.** Every brief points here. Work in a
UNIQUELY-NAMED private subdirectory of YOUR OWN session scratchpad. Never write scratch into SP/John or at any
scratchpad root, and write no debug files anywhere under SP, including SP output directories during self-check.

Run everything with `PYTHONUTF8=1 python -B <tool> ...` from this directory. The tools print Greek, which the default
Windows console codec cannot encode, and `-B` keeps `__pycache__` out of SP.

**John is the campaign's second New Testament book and follows 1 Corinthians in the owner's stress-first queue
(OW-32, OW-36).** Its witnesses are Greek: RP primary and SBLGNT secondary (OW-31), with the WEB as the English face.
Unlike 1 Corinthians, John's numbering is NOT identity throughout: SBLGNT prints no 5:4, and RP ships an alternate
text of the Pericope Adulterae (PA) in a file that is not staged. Under OW-25 every role runs on claude-opus-5-5 and is
recorded as `grader_fallback`. That is a recorded downgrade, not an equivalence. At the end of the campaign Fable
reviews each book's least-confident chunks and the orchestrator's notes on them (OW-28). The orchestrator reads that
as every row graded low or medium_low, with its notes; that reading is INFERRED, not the owner's words.

The sections from "Book facts" through "Data files" are GENERATED by the orchestrator's script from the John
artifacts named beside each figure; no figure there was typed in. `_toolkit_selfcheck.py` re-checks the pinned ones
(TOOLKIT_PINS). No figure in this file comes from another book unless the text labels it as lineage.

---

## Book facts (Phase 0 verified: trust these, do not re-derive)
""")
P("**%d verses / %d chapters on the WEB and RP faces; SBLGNT prints %d** (it has no %s; `../web_greek_verse_check.json`)."
  " Longest chapter: %d (%d vv), then %s (%d). Shortest: %s (%d vv). Chapter counts are on the WEB face"
  " (`../verse_inventory.json`)." % (nv, nch, len(sbl), cv(absent[0]), longest[0], longest[1],
                                     " and ".join(map(str, second)), ranked[1][1], ", ".join(map(str, shortest)), lo))
P("")
P("## Numbering\n")
P("- **Not identity, but no verse moves** (`../web_greek_offset_map.json`: `identity_throughout` false,"
  " `ref_offset_zero_throughout` true). Its %d zones, each at offset 0: %d `absent_in_sbl` (%s) and %d"
  " `rp_alternate_file_differs` (the PA verses %s). A consumer asserts both flags, fails closed if"
  " `ref_offset_zero_throughout` is false, and, because `identity_throughout` is false, handles every"
  " zone explicitly (the map's `obligation_on_consumers`)." % (len(zones), zk["absent_in_sbl"], cv(absent[0]),
                                               zk["rp_alternate_file_differs"], ", ".join(cv(r) for r in pa_alt)))
P("- **%s is absent in SBLGNT, never a disagreement.** WEB and RP print it; SBLGNT does not (`../pmarks_John.json`"
  " `sbl_absent_verses`). A row spanning it quotes RP and discloses the SBLGNT absence; there is no `sbl:` reading to"
  " compare, and `citation_sweep.py` refuses an `sbl:` ref to it in `boundary_evidence_refs` (in prose it is RED only when it governs a Greek quote, which then cannot bind). Divergent chapters: %s; verses not in all three"
  " witnesses: %d (`../web_greek_verse_check.json`)." % (cv(absent[0]), vc["divergent_chapters"],
                                                       len(vc["verses_not_in_all_three"])))
P("- **The PA is %s-%s, %d verses, printed by all three witnesses.** %d of them carry a crosswalk flag"
  " (`rp_separate_file_differs` PA.csv); %s is in the PA and is not flagged. The plan's disposition"
  " (`../strategy_plan_John.json` `zone_dispositions`): quote the RP running text; PA.csv's wording is not staged"
  " and is disclosed as metadata in prose only." % (cv(pa_all[0]), cv(pa_all[-1]), len(pa_all), len(pa_alt),
                                                   ", ".join(cv(r) for r in pa_unflagged)))
P("- Three ref spaces, `web:`, `rp:` and `sbl:` (`john_lib.REF`); a bare `John.C.V` is a WEB ref.\n")
P("## Witnesses\n")
P("- **RP, primary** (OW-31): `../John_rp.txt`, %d lines, %d whitespace tokens. **SBLGNT, secondary**:"
  " `../John_sbl.txt`, %d lines, %d whitespace tokens. Swete is an OT reference text and plays no part here."
  % (len(rp), rp_tok, len(sbl), sbl_tok))
P("- **RP and SBLGNT wording differ in %d verses** after the skeleton (`pmarks_John.json` `rp_sbl_differences`,"
  " over the %d verses both print). Where they differ, disclose both and argue from neither alone." % (len(diff), len(sbl)))
P("- **SBLGNT carries %d inline critical signs over %d verses** (%s; kept in the bytes). The skeleton turns a sign"
  " into a space. A quotation that crosses a sign matches SBLGNT byte-exact only when it carries the sign; written"
  " without it, it stands only once the signs are removed, which the normalizer counts `sbl_unsigned` (not a defect)"
  " and `citation_sweep.py` accepts as `sigla_stripped`. %d device hits have a sign inside the matched span"
  " (`../john_device_inventory.json` totals)." % (nsigns, len(sign_v), ", ".join(
      "U+%04X %d" % (ord(c), sign_chars[c]) for c in SIGNS), in_span))
P("- **SBLGNT brackets the PA with %d double-bracket characters**: U+27E6 opens at %s, U+27E7 closes at %s. They are"
  " not critical signs and are not in `sbl_variant_sites`." % (sum(map(sum, brk.values())), cv("John.7.53"),
                                                              cv("John.8.11")))
P("- Hebrew-block characters in the Greek witnesses and the WEB extract: 0.\n")
P("### Fabrication classes for John (fabrications; RED where `citation_sweep.py` says so, FLAGS where `check_marks.py`"
  " does)\n")
P("""Every absence below was byte-swept by the generator of this file over `../John_rp.txt`, `../John_sbl.txt` and
`../John_web_clean.txt` (LF bytes, no CR) and `../pmarks_John.json`; it refuses to write the file if one fails.

- **The Hebrew-witness device layers have no site in John.** `../pmarks_John.json` carries no PE/SAMEKH, Ketiv/Qere,
  paseq, puncta, special-letter or selah key; the three extracts hold zero Hebrew code points; "selah" occurs zero
  times in the WEB and σελα zero times in either Greek witness. `check_marks.py` keeps those rule ids over EMPTY
  inventories: a positive claim of any of them is FLAGGED there, and a denial passes. `check_marks.py` reports only
  GREEN or FLAGS, and the suite runs it as `mark_symmetry`, a triage member, not a HARD one. Do not port a Hebrew-book
  claim shape into a John row.
- **There is no chapter %d and no verse 0.** A `boundary_evidence_refs` entry outside the book's chapter and verse ranges (the `span` field is checked for its form only, and a ref in prose only when it governs a Greek quote), in any of the three
  spaces, is RED in `citation_sweep.py` (REFS arm).
- **SBLGNT has no %s.** An `sbl:` ref to it, or a claim that SBLGNT reads something there, is a fabrication; the
  absence is disclosed, never argued as a variant reading.
- **PA.csv is not staged and no tool reads it.** A claim about the wording of RP's alternate PA text cannot be
  measured from any staged file; say only that RP ships one and that it differs on the flagged verses. An `rp:` PA
  quote binds to the RP running text in `../John_rp.txt`.
- **The PA's place elsewhere belongs to other witnesses.** All three staged witnesses print it at %s-%s. A placement
  after another verse, or in another book, is cross-tradition: prose only.
- **Cross-tradition material is metadata, never evidence.** Papyri, majuscules and their sigla, minuscules, versions,
  other critical editions and the Septuagint (Swete is reference-only, OW-35) may stand in prose and never in
  `boundary_evidence_refs` (`citation_sweep.py` CROSS arm, E-23). RP and SBLGNT are the book's own witnesses.
- **The Old Testament wording behind a quotation is not a John witness.** Where John quotes Scripture, the Hebrew or
  Septuagint form of the source is in neither staged witness and no tool here can verify it. Quote the RP (and disclose
  the SBLGNT reading where they differ); name the source in prose only.
- **The SBLGNT apparatus is not read.** It stays local (OW-35, set B2) and no tool or brief opens it. A sign's presence
  at a verse is in `../pmarks_John.json` (`sbl_variant_sites`); WHICH manuscripts stand behind a sign is not derivable
  from any staged file, so a row that names them as if measured is a fabrication.
- **RP carries no critical sign, no double bracket, no U+037E and no pilcrow in its text.** A claim that the RP marks a
  variant or brackets the PA is false on the bytes. RP's paragraph marks were removed into `../pmarks_John.json`.
""" % (nch + 1, cv(absent[0]), cv(pa_all[0]), cv(pa_all[-1])))
P("### Disclosure inventories (`../pmarks_John.json`, WEB = Greek face)\n")
P("- **RP paragraph starts: %d**, plus %d mid-verse (%s); **WEB paragraph starts: %d**, plus %d mid-verse entries in"
  " %d distinct verses; the two agree on %d starts. Edition paragraphing and translation formatting are tier-4"
  " evidence and never drive a boundary (E-23)." % (
      len(pm["rp_paragraph_starts"]), len(pm["rp_paragraph_midverse"]),
      ", ".join(cv(r) for r in sorted(pm["rp_paragraph_midverse"], key=key)), len(pm["web_paragraph_starts"]),
      len(pm["web_paragraph_midverse"]), web_mid_distinct, agree))
P("- **SBLGNT variant-site verses: %d** (`sbl_variant_sites`). A variant site is disclosed, never argued from alone."
  % len(pm["sbl_variant_sites"]))
P("- **RP/SBLGNT difference verses: %d** (`rp_sbl_differences`)." % len(pm["rp_sbl_differences"]))
P("- **SBLGNT-absent verses: %d** (%s); **RP PA-alternate verses: %d** (`rp_pa_alternate_verses`)." % (
    len(absent), cv(absent[0]), len(pa_alt)))
P("- **WEB footnote verses: %d**, carrying %d `[fn]` marks.\n" % (len(pm["web_footnote_verses"]), fn))
P("### DEVICE SPINE (`../john_device_inventory.json`, WEB = Greek face)\n")
P("- **%d formula keys in %d families** (%s). Each entry gives its pattern, RP and SBLGNT counts and verses, witness"
  " disagreements, positions and quotes." % (len(dev["formulae"]), len(fam),
                                            ", ".join("%s %d" % (f, n) for f, n in sorted(fam.items()))))
P("- Position census (RP / SBLGNT): %s. A sentence-start position rests on the edition's punctuation." % "; ".join(
    "%s %d / %d" % (k.replace("_", " "), pc["rp"][k], pc["sbl"][k]) for k in sorted(pc["rp"])))
P("- `citation_sweep_constants`: %d keys; `DEVICE_NO_ONSET` has %d entries. Reading candidates: %d. Its %d"
  " self-assertions are all recorded as holding (`holds: true`, the file's own report). It was produced by `%s` on"
  " %s, grader_fallback (OW-25)." % (len(csc), len(csc["DEVICE_NO_ONSET"]), len(dev["reading_candidates"]), len(sa),
                                     pb["execution_id"], pb["model"]))
P("\n**How to use the spine** (%d RULEs and %d HYPOTHESES, verbatim from the file):" % (nrule, nhyp))
for h in how:
    P("- " + h)
P("\n---\n")
P("## Reconciled strategy (`../book_strategy_John.md` + `../strategy_plan_John.json`)\n")
P("The plan is machine-readable and checked by `../_validate_strategy_john.py`. The tables below are generated from the"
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
P("| `../John_rp.txt` | RP, `John.C.V\\ttext`, %d lines, NFC, pilcrows removed (they live in `../pmarks_John.json`);"
  " the PA is RP's running text, not PA.csv |" % len(rp))
P("| `../John_sbl.txt` | SBLGNT, same format, %d lines (no %s), critical signs and the PA double brackets kept. NFC"
  " except %d U+037E GREEK QUESTION MARK in %d verses (%s), kept byte-faithfully: NFC would rewrite each to U+003B,"
  " so never NFC-normalize this file before matching |" % (len(sbl), cv(absent[0]), q_n, len(q_v),
                                                           ", ".join(cv(r) for r in q_v)))
P("| `../John_web.usfm` | the WEB member verbatim (digest recorded in the stage report) |")
P("| `../John_web_clean.txt` | WEB extract, %d lines. By prefix: %d `===== JOHN N =====` banners, %d `[v] N` verse"
  " lines (one per verse), `¶` paragraph lines (%d bare and %d carrying text), continuation lines that open with a"
  " space and a vertical bar (%s), and %d blank lines. The classes sum to the line count. `[fn]` marks %d note"
  " sites. Apostrophes are U+2019 (%d of them; no U+0027). |" % (
      len(web), cls["banner"], cls["verse"], cls["pil_bare"], cls["pil_text"],
      "; ".join("%s %d" % (k, n) for k, n in sorted(cont.items())), cls["blank"], fn, apos))
P("| `../john_device_inventory.json` | the device spine above, with verse lists and the citation-sweep constants |")
P("| `../john_stage_report.json` | source paths and digests and the staging counts |")
P("| `../pmarks_John.json` | paragraphing, SBLGNT variant sites, RP/SBLGNT differences, the SBLGNT absence, the PA"
  " flags, WEB footnotes, tally |")
P("| `../strategy_plan_John.json` | the machine-readable strategy plan, checked by `../_validate_strategy_john.py` |")
P("| `../verse_inventory.json` | per-chapter WEB counts, total %d (WEB face) |" % nv)
P("| `../web_greek_offset_map.json` | the crosswalk: %d zones, all at offset 0 |" % len(zones))
P("| `../web_greek_verse_check.json` | per-chapter counts in all three witnesses; divergent = %s |"
  % vc["divergent_chapters"])
P("| `../book_strategy_John.md` | the reconciled book strategy |\n")
P("""## Staged tools (Tier-0, m8-mesh-r3)

The tools were ported from 1 Corinthians' by `_adapt_tools_john.py` (base spec `_adapt_tools_john_spec.py`, with the
extra specs `_adapt_tools_john_spec_t1.py` and `_adapt_tools_john_spec_t3.py` of lanes T1 and T3). An amendment in
Phase 0 goes under E-44 and keeps its `.pre_<sha12>` copy beside the amended file. Where this table and a tool's code
differ, the code is the contract and this table is the defect.

| tool | contract |
|---|---|
| `run_validator_suite.py rows.jsonl` | runs eleven members (citation_sweep, greek_normalize_dryrun, web_quotes, refs_mirror, mark_symmetry, universals, ngram7, cap_sweep, register, role_tokens, placeholders) and writes `<rows>.validator_report.json` BESIDE ITS INPUT, so run it only on rows in your own scratch. Any member whose status is ERROR is HARD and listed in `summary.dead_members` (K2 D1); the HARD set lives in its code, not its docstring: citation_sweep RED, ngram7 RED, cap_sweep RED or ERROR, role_tokens FLAGS or ERROR, placeholders RED, the E-01 test (the normalizer ERROR, any `defect_count`, any NFC-only `fixed` run, or any citation_sweep `nfd_degraded_count`), and any member whose status is ERROR. The other members are flags only. `--reviews f1.json ...` adds files for the normalizer, web_quotes and universals. There is no language_zones member: John is Greek at every verse and every zone is at offset 0 |
| `citation_sweep.py` | `boundary_evidence_refs` grammar `(web\\|rp\\|sbl):John.C.V[-...]` and ranges in all three spaces; the zone-disclosure arm (a zone ref without a disclosure is a WARN, `zone_ref_warns`, never RED); the `sbl:` refusal of the SBLGNT-absent verse; cross-tradition refs (CROSS); Greek quote binding; the DEVICE arm read from the device inventory's constants. Its docstring lists every arm; `_test_tools_john.py` asserts them |
| `normalize_greek_in_json.py [--write] file.json` | every Greek run in every string at any depth is looked for word-bounded in RP then SBLGNT; its tiers (an NFC-only match is HARD under E-01) are stated in its docstring. `--write` re-serialises the WHOLE file in place, so pass it only on scratch copies |
| `check_marks.py` | RP pilcrows, WEB paragraphs and SBLGNT critical signs kept apart as three claim types; the Hebrew-witness arms keep their rule ids over empty inventories (see the fabrication list) |
| `check_role_tokens.py` | role-token face qualifiers verified against verse and span. There is no `role_tokens_phase.json` in John/tools, so it runs STRICT (post) unless `--phase` is passed. It REFUSES a file with zero refs entries (E-36), which is intended |
| `check_brief_vs_suite.py <brief>` | does the author brief carry a duty for every check the suite will measure it by? It overwrites `John/tools/brief_vs_suite.v1.json` whenever the brief resolves anywhere under `SP/John` (a lane brief in a subdirectory included, and the default brief); a brief outside `SP/John` writes nothing, and `--selftest` writes only to a temporary directory. Read its write sites before running it (E-67). With no argument it defaults to `John/AUTHOR_WAVE_BRIEF.v1.md` |
| `check_placeholders.py` | HARD (S1-02): RED on a match of the CWO-DAN-01 predicate (a Python %-format or str.format brace placeholder) in any string value at any depth of any row; a placeholder of any other shape is not caught |
| `ngram7.py` | HARD: a 7-gram of authored prose shared by 10 or more rows is RED. It does not see prose inside curly double quotes (stripped whether or not it quotes the WEB), Greek runs, citation apparatus, the two licence strings, any 7-gram found verbatim in the WEB text, or the values of sixteen structural keys (`span`, `decision_id`, `confidence`, `book` and the rest listed in `prose()`). It strips every formula key of the device inventory that contains "_" (KEYS_WITH_UNDERSCORE of the formula keys) before tokenizing; `TOP_LEVEL_KEYS` is empty. Its docstring still carries predecessor examples (lineage) |
| `cap_sweep.py` | a row whose span is exactly one whole WEB chapter must carry confidence medium_low or low, `frontier_flag_considered` true, and a cap disclosure, which the code takes to be the chapter's verse count (as a substring) plus a cap phrase (whole chapter, chapter fallback, capped, cap) in `boundary_rationale`, `device_notes` or `strongest_rejected_alternative`; any failure is RED (E-02), and a span of malformed form is skipped (citation_sweep's arm) |
| `john_lib.py` | the shared library. It binds `greek_lib` from `greek_substrate/tools/greek_lib.py` by exact path and never changes `sys.path` (2026-10-15: inserting that directory let its `citation_sweep.py` shadow a book's). It exposes `SBL_ABSENT`, `PA_ALTERNATE`, `sbl_prints` and `REF` |
| `_toolkit_selfcheck.py` | checks the Phase 0 artifacts against their bytes and one another, the zones, the E-65 floor, the import-shadow probe, and the TOOLKIT_PINS of this file plus the existence of every chapter:verse it names; `--artifacts-only` skips the toolkit checks |
| `_test_tools_john.py`, `_test_marks_tools_john.py` | fixture tests for the T1 and T3 ports; their fixtures go only to a temporary directory. `_test_marks_tools_john.py --manifest OUT.json` also writes OUT.json, so point it into your own scratch |

The other members (`check_web_quotes.py`, `check_refs_mirror.py`, `check_universals.py`, `check_register.py`,
`check_tiling.py`, `sweep.py`, `check_atomic_isolation.py`, `_punct_boundary_sweep.py`, `_audit_book_token_transform.py`)
state their contracts in their own docstrings (not all of them are suite members). Write sites (E-67): `check_atomic_isolation.py` writes `SP/John/review_scope.json` when its input is `../draft_rows_combined.jsonl`, which is also its default with no argument, and otherwise `<input>.review_scope.json` beside its input; `_adapt_tools_john.py --stage DIR` writes the adapted tools and a `__pycache__` into DIR, and `--install DIR` writes into `John/tools`.

## Encoding + skeleton notes (READ before quoting Greek)

- **Quote bytes, never retype.** RP is NFC throughout. SBLGNT is NFC except U+037E GREEK QUESTION MARK, which it keeps
  byte-faithfully in Q037E_VERSES; NFC would map it to U+003B. **Never normalize a witness file**, and never quote an
  SBLGNT question mark as a semicolon.
- **SBLGNT's critical signs and the PA double brackets sit inside its text.** A quote across a sign either carries the
  sign or is judged `sbl_unsigned` by the normalizer; disclose the sign in the row where it matters (`check_marks.py`).
  The double brackets are not part of a Greek run, so an SBLGNT PA quote binds with or without them.
- **`john_lib.skeleton` (greek_lib's) is a comparison key, not a quotation.** It decomposes (NFD) and drops every
  combining mark, casefolds, folds final sigma, deletes the elision marks (U+02BC, U+2019, U+1FBD, U+1FBF and the ASCII apostrophe: they become nothing, not a space), and turns all other punctuation, symbols and separators (U+037E and the critical
  signs among them) into spaces. Use it to compare RP with SBLGNT; never write its output into a row.
- **`greek_lib.py` is READ ONLY: never run it.** Import what you need through `john_lib`.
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
- **E-65**: no Daniel, Ezekiel or 1 Corinthians figure in a John artifact. `_toolkit_selfcheck.py` runs a FLOOR for
  it, not a proof. It takes the integer values of three or more digits in the top-level `SP/Dan/*.json`,
  `SP/Ezek/*.json` and `SP/1Cor/*.json` files that are integer values in no top-level `SP/John/*.json` file, and
  searches for them in the string values of the top-level `SP/John/*.json` files, the Python string constants of
  `SP/John/*.py` and `SP/John/tools/*.py`, and this file (not under `--artifacts-only`). It cannot see a number of one
  or two digits, a number that is also an integer anywhere in a top-level John JSON file, a non-integer, a predecessor
  figure that lives only in a string, a `.md`, `.py` or `.jsonl` file or a subdirectory, a John `.jsonl` row, `.md`
  file or subdirectory file, a Python comment or integer literal, a number in a JSON key, a number followed directly by a comma (the first items of a list written `a, b`) or preceded by a period, colon or comma, digits joined by a comma with no space (read as one thousands figure), or a number written as chapter:verse or joined to a
  letter. Every other case stays a review-lane duty. Tool thresholds, window sizes and ruling counts in this file are
  code constants or rulings, not book figures, so E-65 does not reach them.
- **E-67**: read a tool's write sites before smoke-running it in SP. Run tools on foreign inputs only from scratch
  copies, and re-run every gate that scans a directory after placing a file into it.
- **E-73**: digests are taken on LF bytes; a file written with CR bytes is a defect, not a variant.
- **Absence must be proven, not assumed.** Every absence in the fabrication list above was byte-swept. If you need a
  new absence claim, sweep for it and cite the sweep.
""".replace("KEYS_WITH_UNDERSCORE", "%d" % nkey_us).replace("Q037E_VERSES", "%s (%s)" % (
    "%d verses" % len(q_v), ", ".join(cv(r) for r in q_v))))

out = Path(sys.argv[1])
body = "\n".join(pl)
assert "\r" not in body
with open(out, "xb") as f:
    f.write(body.encode("utf-8"))
print(json.dumps({"wrote": str(out), "lines": body.count("\n"), "bytes": len(body.encode("utf-8"))}))
