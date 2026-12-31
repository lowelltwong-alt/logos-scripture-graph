#!/usr/bin/env python3
"""Verify the Matthew Phase 0 artifacts against their bytes and one another, and the pinned factual claims in
TOOLKIT.md against those artifacts.

WHY. The toolkit is the one document every lane reads and none of them re-derives, so a wrong number in it reaches
every brief and every row as though it were established. Lineage: Romans' _toolkit_selfcheck.py (itself from John's,
which came from 1 Corinthians'), ported by lane T4 (matt_p0_toolkit_t4_a1#e2, claude-opus-5-5, grader_fallback
(OW-25)) with port_sc.py, which keeps Romans' helpers, layer checks, digest checks, E-65 floor and import probe
verbatim but for named, counted substitutions. Matthew differs from Romans in its zones: SBLGNT prints no 17:21, 18:11
or 23:14 (three separate verses, which WEB and RP print), the WEB prints no empty verse marker, and the reconciled plan
records a content displacement at 23:13 that the offset map, a map by reference, lists no zone for. Romans' doxology
(14:24-26), its empty 16:25 marker and John's PA have no Matthew counterpart. This file:

1. asserts the faces: verse_inventory.json and the device inventory are on the WEB face, and the offset map declares
   `identity_throughout` false and `ref_offset_zero_throughout` true, with exactly one absent_in_sbl zone per
   SBLGNT-absent verse, each at offset 0, and no other kind (no web_empty_marker zone; pmarks lists no empty marker);
2. re-derives the three-witness alignment from the bytes (RP and the WEB extract carry the same verse keys, with no
   empty marker line; SBLGNT carries them less the SBLGNT-absent verses; the per-chapter counts of verse_inventory.json
   and web_greek_verse_check.json; its divergent chapters, verses not in all three and empty crosswalk flags), that each
   SBLGNT-absent verse is interior to its chapter in SBLGNT and no two are adjacent, that every chapter ends at the
   same verse in all three witnesses, and the displacement record: the verse the plan names is an RP/SBLGNT difference
   verse both print, followed by an SBLGNT-absent verse, with no offset-map zone;
3. re-derives the pmarks tallies from their lists, the RP/SBLGNT difference list through matt_lib.skeleton, the SBLGNT
   critical-sign count and the absence of double brackets from the bytes, the RP pilcrow verses of the stage report,
   the RP mid-verse pilcrow record, matt_lib's SBL_ABSENT, WEB_EMPTY and DOUBLE_BRACKETS, and the device inventory's
   formula totals and WEB-format counts;
4. holds the stage report's output digests and the device inventory's input digests to the current bytes; an input
   amended after the inventory was built must be declared below, and its pre-image must exist with the recorded digest
   (E-44); a named input that cannot be read fails unless declared with --absent-ok;
5. runs E-65's floor: no integer of three or more digits that belongs to a named predecessor source and to no named
   Matthew JSON file may stand in a Matthew JSON string, a Python string constant of a named Matthew Python file, or
   TOOLKIT.md. It is a FLOOR, not a proof: it cannot see a number of one or two digits, a number that is also a true
   Matthew figure, or a non-integer. The review lanes still owe E-65's item;
6. checks TOOLKIT.md's pinned figures and the existence of every chapter:verse it names (the first number past the
   book's end, which TOOLKIT.md names as a non-verse, is allowed). --artifacts-only skips this section, and the output
   then says the verdict covers only the artifacts. --toolkit PATH checks that file instead of the TOOLKIT.md beside
   this one;
7. proves, in a fresh interpreter started in this directory, that importing matt_lib leaves sys.path unchanged and that
   citation_sweep then binds to this book's file, and that no named tool here puts greek_substrate on sys.path.

E-19: this file lists no directory and globs nothing. Every file it reads is named below by exact path. A named file
that cannot be read is a failed check, unless the run passes `--absent-ok NAME` (NAME as written in the lists below, or
an output name of the stage report, or an input name of the device inventory); every such declaration is printed in
the verdict under `declared_unread`.

Read-only. Exit 1 on any failure. Run with PYTHONUTF8=1 python -B. Non-ASCII characters in the code this port added
are written as escapes; the ported code keeps Romans' bytes.
"""
import ast
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
BK = HERE.parent                                  # SP/Matt
SP = BK.parent
TK = HERE / "TOOLKIT.md"
# greek_lib's skeleton and the zone constants, through matt_lib (greek_lib loaded by exact path; sys.path never changed)
from matt_lib import DOUBLE_BRACKETS, SBL_ABSENT, WEB_EMPTY, sbl_prints, skeleton  # noqa: E402

# E-65 sources, by exact path relative to SP (E-19: no directory is read). Romans' list is carried whole (its John
# names are John's own selfcheck's TOP_JSON; its Dan, Ezek and 1Cor names were added by the orchestrator before the
# Romans install). Added by lane T4 for Matthew: Romans' seven book-fact artifacts, by the exact names of Romans'
# TOP_JSON in Rom/tools/_toolkit_selfcheck.py. Revelation and Hebrews are not named: their artifact names are not
# derivable without a listing, which this lane may not run.
PREDECESSOR_JSON = (
    "John/verse_inventory.json", "John/web_greek_verse_check.json", "John/web_greek_offset_map.json",
    "John/pmarks_John.json", "John/john_device_inventory.json", "John/john_stage_report.json",
    "John/strategy_plan_John.json",
    "Dan/dan_device_inventory.json", "Dan/dan_stage_report.json", "Dan/pmarks_Dan.json", "Dan/strategy_plan_Dan.json",
    "Dan/verse_inventory.json", "Dan/web_mt_offset_map.json", "Dan/web_mt_verse_check.json",
    "Ezek/ezek_device_inventory.json", "Ezek/ezek_device_inventory.v2.json", "Ezek/ezek_device_inventory.v3.json",
    "Ezek/ezek_stage_report.json", "Ezek/pmarks_Ezek.json", "Ezek/verse_inventory.json", "Ezek/web_mt_offset_map.json",
    "Ezek/web_mt_verse_check.json",
    "1Cor/1cor_device_inventory.json", "1Cor/1cor_stage_report.json", "1Cor/pmarks_1Cor.json",
    "1Cor/strategy_plan_1Cor.json", "1Cor/verse_inventory.json", "1Cor/web_greek_offset_map.json",
    "1Cor/web_greek_verse_check.json",
    "Rom/verse_inventory.json", "Rom/web_greek_verse_check.json", "Rom/web_greek_offset_map.json", "Rom/pmarks_Rom.json",
    "Rom/rom_device_inventory.json", "Rom/rom_stage_report.json", "Rom/strategy_plan_Rom.json",
)
# predecessor toolkits: only their GENERATED sections (from "## Book facts" up to "## Staged tools") are read, because
# those sections hold the book's computed figures and nothing else
PREDECESSOR_TOOLKITS = ("John/tools/TOOLKIT.md", "Rom/tools/TOOLKIT.md")
TOP_JSON = ("verse_inventory.json", "web_greek_verse_check.json", "web_greek_offset_map.json", "pmarks_Matt.json",
            "matt_device_inventory.json", "matt_stage_report.json", "strategy_plan_Matt.json")
OWN_PY = (  # relative to SP/Matt
    "_validate_strategy_matt.py",
    "tools/run_validator_suite.py", "tools/citation_sweep.py", "tools/normalize_greek_in_json.py",
    "tools/check_marks.py", "tools/check_web_quotes.py", "tools/check_refs_mirror.py", "tools/check_universals.py",
    "tools/cap_sweep.py", "tools/check_register.py", "tools/check_role_tokens.py", "tools/check_tiling.py",
    "tools/check_placeholders.py", "tools/check_brief_vs_suite.py", "tools/ngram7.py",
    "tools/_punct_boundary_sweep.py", "tools/check_atomic_isolation.py", "tools/sweep.py",
    "tools/_audit_book_token_transform.py", "tools/_test_tools_matt.py", "tools/_test_marks_tools_matt.py",
    "tools/_adapt_tools_matt.py", "tools/_adapt_tools_matt_spec.py", "tools/_adapt_tools_matt_spec_t1.py",
    "tools/_adapt_tools_matt_spec_t3.py", "tools/matt_lib.py", "tools/gen_toolkit_matt.py", "tools/_toolkit_selfcheck.py",
)
AMENDED_AFTER_INVENTORY = {  # input -> (digest the device inventory recorded, where the change is recorded)
}
E65_EXEMPT = [  # (file, number, text that must surround it, reason): a floor hit that is not a book fact
    # measured by lane T4 in the mirror, with Rom/tools/TOOLKIT.md the one readable predecessor source (run r1)
    ("_adapt_tools_matt.py", "433", "a Romans-only fact (433 or 430",
     "Romans' verse totals named as facts the adapter must not leave behind: lineage"),
    ("_adapt_tools_matt.py", "430", "a Romans-only fact (433 or 430",
     "Romans' verse totals named as facts the adapter must not leave behind: lineage"),
    ("_adapt_tools_matt_spec_t3.py", "433", "PRED_TOTALS = {357, 437, 879, 878, 433, 430}",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    ("_adapt_tools_matt_spec_t3.py", "430", "PRED_TOTALS = {357, 437, 879, 878, 433, 430}",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    # added by the Matthew orchestrator at install (2026-12-10 UTC): measured with every predecessor source read,
    # each read in place (p0_scripts/t4_hits.py); none is a book fact
    ('citation_sweep.py', '118', '|113|118|119|120|121|122)',
     'manuscript sigla (papyrus or Gregory-Aland numbers) in the cross-tradition regex: a pattern, not a book fact'),
    ('citation_sweep.py', '121', '|113|118|119|120|121|122)',
     'manuscript sigla (papyrus or Gregory-Aland numbers) in the cross-tradition regex: a pattern, not a book fact'),
    ('citation_sweep.py', '209', '|209|210|219|220|221',
     'manuscript sigla (papyrus or Gregory-Aland numbers) in the cross-tradition regex: a pattern, not a book fact'),
    ('citation_sweep.py', '220', '|209|210|219|220|221',
     'manuscript sigla (papyrus or Gregory-Aland numbers) in the cross-tradition regex: a pattern, not a book fact'),
    ('citation_sweep.py', '233', '|233|250|260|285|290)',
     'manuscript sigla (papyrus or Gregory-Aland numbers) in the cross-tradition regex: a pattern, not a book fact'),
    ('_adapt_tools_matt_spec_t1.py', '118', '|113|118|119|120|121|122)',
     'manuscript sigla (papyrus or Gregory-Aland numbers) in the cross-tradition regex: a pattern, not a book fact'),
    ('_adapt_tools_matt_spec_t1.py', '121', '|113|118|119|120|121|122)',
     'manuscript sigla (papyrus or Gregory-Aland numbers) in the cross-tradition regex: a pattern, not a book fact'),
    ('_adapt_tools_matt_spec_t1.py', '209', '|209|210|219|220|221',
     'manuscript sigla (papyrus or Gregory-Aland numbers) in the cross-tradition regex: a pattern, not a book fact'),
    ('_adapt_tools_matt_spec_t1.py', '220', '|209|210|219|220|221',
     'manuscript sigla (papyrus or Gregory-Aland numbers) in the cross-tradition regex: a pattern, not a book fact'),
    ('_adapt_tools_matt_spec_t1.py', '233', '|233|250|260|285|290)',
     'manuscript sigla (papyrus or Gregory-Aland numbers) in the cross-tradition regex: a pattern, not a book fact'),
    ('_test_marks_tools_matt.py', '318', '§5 lines 318-330 (t1_02)',
     "lineage: a predecessor test's line number or a predecessor verse total, named as history, not a Matthew fact"),
    ('_adapt_tools_matt.py', '879', 'John, 879/878',
     "lineage: a predecessor test's line number or a predecessor verse total, named as history, not a Matthew fact"),
    ('_adapt_tools_matt_spec_t3.py', '136', 'PC(136)',
     "lineage: a predecessor test's line number or a predecessor verse total, named as history, not a Matthew fact"),
    ('_adapt_tools_matt_spec_t3.py', '157', 'PC(157)',
     "lineage: a predecessor test's line number or a predecessor verse total, named as history, not a Matthew fact"),
    ('_adapt_tools_matt_spec_t3.py', '310', 'PD(310)',
     "lineage: a predecessor test's line number or a predecessor verse total, named as history, not a Matthew fact"),
    ('_adapt_tools_matt_spec_t3.py', '318', '§5 lines 318-330 (t1_02)',
     "lineage: a predecessor test's line number or a predecessor verse total, named as history, not a Matthew fact"),
    ('_adapt_tools_matt_spec_t3.py', '879', 'John 879/878',
     "lineage: a predecessor test's line number or a predecessor verse total, named as history, not a Matthew fact"),
]
PIL = "¶"
CODEPOINT = re.compile(r"U\+[0-9A-Fa-f]{4,6}")
SIGNS = set("⸀⸁⸂⸃⸄⸅")
BRACKETS = "⟦⟧"
NUM = re.compile(r"(?<![\w.:])\d{1,3}(?:,\d{3})+(?!\w)|(?<![\w.:,])\d+(?![\w:,]|\.\d)")
CV = re.compile(r"(?<![\w.:+])(\d{1,2}):(\d{1,2})(?![\w:])")
ABSENT_OK = set()


def _j(p):
    return json.loads(p.read_text(encoding="utf-8"))


def _sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _key(r):
    return tuple(map(int, r.split(".")[1:]))


def _cv(r):
    return "%d:%d" % _key(r)


def _rows(name):
    out = {}
    for line in (BK / name).read_text(encoding="utf-8").split("\n"):
        if line:
            ref, text = line.split("\t", 1)
            out[ref] = text
    return out


def _web_lines():
    L = (BK / "Matt_web_clean.txt").read_text(encoding="utf-8").split("\n")
    return L[:-1] if L and L[-1] == "" else L


def _strings(v, out):
    if isinstance(v, dict):
        for x in v.values():
            _strings(x, out)
    elif isinstance(v, list):
        for x in v:
            _strings(x, out)
    elif isinstance(v, str):
        out.append(v)


def _ints(v, out):
    if isinstance(v, dict):
        for x in v.values():
            _ints(x, out)
    elif isinstance(v, list):
        for x in v:
            _ints(x, out)
    elif isinstance(v, int) and not isinstance(v, bool):
        out.add(v)


def _generated_region(text):
    a, b = text.find("\n## Book facts"), text.find("\n## Staged tools")
    return text[a:b] if 0 <= a < b else ""


def _consts(p):
    """Every string constant of p. In an adapter spec (_adapt_tools_matt_spec*.py) the OLD element of each SUBS
    (old, new, count) is the predecessor text the adapter removes, so it is skipped: what the spec emits is its NEW
    text, and the tool it writes is scanned on its own. The E65_EXEMPT table and the E-65 source lists (this file's)
    are the floor's own data, so their constants are skipped too; nothing else in this file is."""
    tree = ast.parse(p.read_text(encoding="utf-8"))
    skip = set()
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(t, "id", None) in ("E65_EXEMPT", "PREDECESSOR_JSON",
                                                                         "PREDECESSOR_TOOLKITS") for t in a.targets):
            skip.update(id(n) for n in ast.walk(a.value))
    if p.name.startswith("_adapt_tools_matt_spec"):
        for a in tree.body:
            if (isinstance(a, ast.Assign) and any(getattr(t, "id", None) == "SUBS" for t in a.targets)
                    and isinstance(a.value, ast.Dict)):
                for lst in a.value.values:
                    for tup in getattr(lst, "elts", []):
                        if isinstance(tup, ast.Tuple) and tup.elts:
                            skip.update(id(n) for n in ast.walk(tup.elts[0]))
    return [n.value for n in ast.walk(tree)
            if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in skip]


def _greek_path_edits(p):
    """Code in p that mutates sys.path (insert/append/extend, or an assignment to sys.path) with an argument naming
    GREEK_TOOLS or greek_substrate. Strings and comments that only mention them do not count."""
    src = p.read_text(encoding="utf-8")
    hits = []
    for n in ast.walk(ast.parse(src)):
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                and n.func.attr in ("insert", "append", "extend") and ast.unparse(n.func.value) == "sys.path"):
            seg = " ".join(ast.unparse(a) for a in n.args)
        elif isinstance(n, (ast.Assign, ast.AugAssign)) and any(
                ast.unparse(t) == "sys.path" for t in (n.targets if isinstance(n, ast.Assign) else [n.target])):
            seg = ast.unparse(n.value)
        else:
            continue
        if "GREEK_TOOLS" in seg or "greek_substrate" in seg:
            hits.append(n.lineno)
    return hits


def _families(dev):
    return Counter(f["family"] for f in dev["formulae"].values())


def e65_sources(ck):
    """The floor's number set: predecessor integers >= 100 that are no integer of a named Matthew JSON file."""
    pred_ints, own_ints, read = set(), set(), []
    for rel in PREDECESSOR_JSON:
        p = SP / rel
        try:
            _ints(_j(p), pred_ints)
            read.append(rel)
        except (OSError, ValueError):
            ck("E-65 predecessor source %s is readable" % rel, rel in ABSENT_OK)
    for rel in PREDECESSOR_TOOLKITS:
        p = SP / rel
        try:
            reg = _generated_region(p.read_text(encoding="utf-8"))
        except OSError:
            ck("E-65 predecessor source %s is readable" % rel, rel in ABSENT_OK)
            continue
        ck("E-65 predecessor toolkit %s has a generated region" % rel, bool(reg))
        reg = CODEPOINT.sub(" ", reg)     # a code point written U+2019 is no book figure (measured by lane T4, 2026-12-09 UTC)
        pred_ints.update(int(x.replace(",", "")) for x in NUM.findall(reg))
        read.append(rel)
    for n in TOP_JSON:
        _ints(_j(BK / n), own_ints)
    return {x for x in pred_ints - own_ints if x >= 100}, read


def _lst(refs, last):
    xs = [_cv(r) for r in refs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " " + last + " " + xs[-1]


def _interior(sbl, r):
    """The SBLGNT verses printed just before and just after r in r's chapter (from the bytes), or None."""
    c, v = _key(r)
    vs = [_key(k)[1] for k in sbl if _key(k)[0] == c]
    before, after = [x for x in vs if x < v], [x for x in vs if x > v]
    return (max(before), min(after)) if before and after else None


def _disp(plan, absent):
    """The displacement verse the plan's disposition for the last SBLGNT-absent verse names, as a Matt.C.V ref."""
    z = [z for z in plan["zone_dispositions"] if z["ref"] == absent[-1]]
    m = re.search(r"\(the (\d+):(\d+) displacement", z[0]["disposition"]) if z else None
    return "Matt.%s.%s" % m.groups() if m else None


TOOLKIT_PINS = [  # (claim, predicate over the loaded data); every figure is formatted from the data, never typed
    ("TOOLKIT.md states the verse and chapter totals and the SBLGNT total, naming the absent verses",
     lambda d: "**%d verses / %d chapters on the WEB and RP faces; SBLGNT prints %d** (it has no %s;" % (
         d["inv"]["total_verses"], len(d["inv"]["chapters"]), len(d["sbl"]), _lst(d["absent"], "or")) in d["text"]),
    ("TOOLKIT.md states the offset map's flags and zones (all absent_in_sbl)",
     lambda d: all(z["kind"] == "absent_in_sbl" for z in d["om"]["zones"])
     and ("`identity_throughout` %s, `ref_offset_zero_throughout` %s). Its %d zones, each at offset 0, are all"
          " `absent_in_sbl` (%s); there is no `web_empty_marker` zone." % (
              str(d["om"]["identity_throughout"]).lower(), str(d["om"]["ref_offset_zero_throughout"]).lower(),
              len(d["om"]["zones"]), ", ".join(_cv(z["ref"]) for z in d["om"]["zones"]))) in d["text"]),
    ("TOOLKIT.md states the SBLGNT-absent verses, where SBLGNT runs past each, and the verses not in all three",
     lambda d: all(_interior(d["sbl"], r) for r in d["absent"])
     and ("**%s are absent in SBLGNT, never a disagreement.**" % _lst(d["absent"], "and")) in d["text"]
     and ("They are %d separate verses, not a run: SBLGNT prints the verse before and the verse after each (its %s;" % (
         len(d["absent"]), "; ".join("chapter %d runs from %d:%d to %d:%d" % (
             _key(r)[0], _key(r)[0], _interior(d["sbl"], r)[0], _key(r)[0], _interior(d["sbl"], r)[1])
             for r in d["absent"]))) in d["text"]
     and ("verses not in all three witnesses: %d, all of them SBLGNT-absent verses; crosswalk flags: %d" % (
         len(d["vc"]["verses_not_in_all_three"]), len(d["vc"]["crosswalk_flags"]))) in d["text"]),
    ("TOOLKIT.md states that the WEB prints no empty marker, the book's last verse and the first number past it",
     lambda d: not d["empty"] and ("**WEB prints no empty verse marker in Matthew.** `../pmarks_Matt.json`"
                                   " `web_empty_verse_markers` is empty, the device inventory's"
                                   " `totals.web_empty_marker.count` is %d" % d["dev"]["totals"]["web_empty_marker"]["count"]
                                   ) in d["text"]
     and ("Every chapter ends at the same verse in all three witnesses, chapter %d at %d:%d. A number past a chapter's"
          " last verse (%d:%d) or a chapter %d names no verse on any face" % (
              max(d["per"]), max(d["per"]), d["last"]["sbl"][max(d["per"])], max(d["per"]),
              d["last"]["rp"][max(d["per"])] + 1, max(d["per"]) + 1)) in d["text"]),
    ("TOOLKIT.md states the plan's displacement verse, that both print it, that it is a difference verse, and that the"
     " offset map lists no zone there",
     lambda d: bool(_disp(d["plan"], d["absent"])) and _disp(d["plan"], d["absent"]) in d["diffset"]
     and _disp(d["plan"], d["absent"]) not in [z["ref"] for z in d["om"]["zones"]]
     and ("**The {0} displacement (the plan's record, by content).** WEB and RP print {0} and {1}; SBLGNT prints {0} and"
          " no {1}. {0} is one of the RP/SBLGNT difference verses".format(
              _cv(_disp(d["plan"], d["absent"])), _cv(d["absent"][-1]))) in d["text"]
     and ("it lists no zone at %s" % _cv(_disp(d["plan"], d["absent"]))) in d["text"]),
    ("TOOLKIT.md states the RP line and token counts",
     lambda d: "`../Matt_rp.txt`, %d lines, %d whitespace tokens" % (
         len(d["rp"]), sum(len(t.split()) for t in d["rp"].values())) in d["text"]),
    ("TOOLKIT.md states the SBLGNT line and token counts",
     lambda d: "`../Matt_sbl.txt`, %d lines, %d whitespace tokens" % (
         len(d["sbl"]), sum(len(t.split()) for t in d["sbl"].values())) in d["text"]),
    ("TOOLKIT.md states the RP/SBLGNT difference count (re-derived through the skeleton)",
     lambda d: "wording differ in %d verses" % d["ndiff"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT critical-sign count (re-counted from the bytes)",
     lambda d: "%d inline critical signs over %d verses" % d["signs"] in d["text"]),
    ("TOOLKIT.md states the double-bracket count of the three witness files and matt_lib's defined pair",
     lambda d: "U+27E6 and U+27E7 occur %d times over" % d["nbrk"] in d["text"] and DOUBLE_BRACKETS == "⟦⟧"
     and "`matt_lib.DOUBLE_BRACKETS` still defines the pair" in d["text"]),
    ("TOOLKIT.md states the SBLGNT U+037E exception to NFC",
     lambda d: ("NFC except %d U+037E GREEK QUESTION MARK in %d verses" % d["q037e"] in d["text"]) if d["q037e"][0]
     else ("critical signs kept. NFC throughout" in d["text"])),
    ("TOOLKIT.md states the paragraph-start tallies and the RP mid-verse pilcrow with its offset",
     lambda d: len(d["pm"]["rp_paragraph_midverse"]) == 1
     and "**RP paragraph starts: %d**, plus %d mid-verse (%s, at character %d of its RP body before pilcrow removal" % (
         len(d["pm"]["rp_paragraph_starts"]), len(d["pm"]["rp_paragraph_midverse"]),
         _cv(next(iter(d["pm"]["rp_paragraph_midverse"]))), next(iter(d["pm"]["rp_paragraph_midverse"].values())))
     in d["text"]
     and "**WEB paragraph starts: %d**, plus %d mid-verse entries in %d distinct verses; the two agree on %d starts" % (
         len(d["pm"]["web_paragraph_starts"]), len(d["pm"]["web_paragraph_midverse"]),
         len(set(d["pm"]["web_paragraph_midverse"])), d["pm"]["tally"]["rp_and_web_agree_on_start"]) in d["text"]),
    ("TOOLKIT.md states the SBLGNT-absent verses and the (zero) WEB empty markers",
     lambda d: "**SBLGNT-absent verses: %d** (%s); **WEB empty verse markers: %d**" % (
         len(d["absent"]), ", ".join(_cv(r) for r in d["absent"]), len(d["empty"])) in d["text"]),
    ("TOOLKIT.md states the WEB footnote verses and marks",
     lambda d: "**WEB footnote verses: %d**, carrying %d `[fn]` marks" % (
         len(d["pm"]["web_footnote_verses"]), d["fn"]) in d["text"]),
    ("TOOLKIT.md states the formula keys and families and the inventory's Matthew/Romans-control split",
     lambda d: "**%d formula keys in %d families**" % (len(d["dev"]["formulae"]), len(_families(d["dev"]))) in d["text"]
     and "split them into %d Matthew formulae and %d Romans controls" % (
         d["dev"]["totals"]["matthew_formulae"], d["dev"]["totals"]["rom_controls"]) in d["text"]),
    ("TOOLKIT.md states the device inventory's self-assertions",
     lambda d: "%d self-assertions are all recorded as holding" % len(d["dev"]["self_assertions"]) in d["text"]
     and all(x.get("result") is True for x in d["dev"]["self_assertions"])),
    ("TOOLKIT.md carries every how-to-use line of the device inventory verbatim",
     lambda d: all("- " + h in d["text"] for h in d["dev"]["how_these_are_used"])),
    ("TOOLKIT.md states the WEB extract line count and its verse-line count",
     lambda d: "WEB extract, %d lines" % len(d["web"]) in d["text"]
     and "%d `[v] N` verse lines" % d["dev"]["web_format"]["verse_lines"] in d["text"]),
    ("TOOLKIT.md carries every plan parent row",
     lambda d: all("| %s | %s-%s | %d |" % (p["id"], p["start"], p["end"],
                                             p["verses"]) in d["text"] for p in d["plan"]["parents"])),
    ("TOOLKIT.md carries every plan part row",
     lambda d: all("| %s | %s-%s | %d |" % (p["id"], p["start"], p["end"],
                                             p["verses"]) in d["text"] for p in d["plan"]["parts"])),
    ("TOOLKIT.md carries every plan scrutiny-target disposition",
     lambda d: all(s["disposition"] in d["text"] for s in d["plan"]["scrutiny_targets"])),
    ("TOOLKIT.md carries every plan zone disposition",
     lambda d: all(z["disposition"] in d["text"] for z in d["plan"]["zone_dispositions"])),
    ("TOOLKIT.md carries no predecessor-only number of three or more digits (E-65 floor)",
     lambda d: not [t for t in NUM.findall(d["text"]) if int(t.replace(",", "")) in d["want"]]),
]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    artifacts_only = "--artifacts-only" in sys.argv
    tk = Path(sys.argv[sys.argv.index("--toolkit") + 1]).resolve() if "--toolkit" in sys.argv else TK
    ABSENT_OK.update(sys.argv[i + 1] for i, a in enumerate(sys.argv[:-1]) if a == "--absent-ok")
    checks = []

    def ck(name, ok):
        checks.append((name, bool(ok)))

    inv, vc, om, pm, dev, st, plan = (_j(BK / n) for n in TOP_JSON)
    rp, sbl, web = _rows("Matt_rp.txt"), _rows("Matt_sbl.txt"), _web_lines()
    absent = pm["sbl_absent_verses"]
    empty = pm["web_empty_verse_markers"]

    # 1. faces and zones ---------------------------------------------------------------------------------------------
    ck("verse_inventory.json is on the WEB face", inv["numbering_face"] == "WEB")
    ck("the device inventory is on the WEB face", dev["numbering_face"] == "WEB")
    ck("the offset map declares not-identity with every offset zero",
       om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True)
    ck("every offset-map zone is at offset 0", all(z["offset"] == 0 for z in om["zones"]))
    ck("the absent_in_sbl zones equal pmarks sbl_absent_verses",
       [z["ref"] for z in om["zones"] if z["kind"] == "absent_in_sbl"] == absent and bool(absent))
    ck("pmarks lists no empty WEB marker and the offset map has no web_empty_marker zone (Matthew)",
       empty == [] and not any(z["kind"] == "web_empty_marker" for z in om["zones"]))
    ck("the offset map has no other zone kind", len(om["zones"]) == len(absent) + len(empty))
    ck("the stage report declares not-identity", st["numbering"]["identity_throughout"] is False)
    ck("the device inventory's zones equal the offset map's (ref, kind, offset)",
       [(z["ref"], z["kind"], z["offset"]) for z in dev["numbering"]["zones"]]
       == [(z["ref"], z["kind"], z["offset"]) for z in om["zones"]])
    ck("matt_lib SBL_ABSENT and WEB_EMPTY equal pmarks",
       SBL_ABSENT == frozenset(_key(r) for r in absent) and WEB_EMPTY == frozenset(_key(r) for r in empty))

    # 2. alignment, the SBLGNT-absent verses and the displacement record ----------------------------------------------
    web_keys, marker_lines, ch = [], [], 0
    for line in web:
        m = re.match(r"===== MATTHEW (\d+) =====$", line)
        if m:
            ch = int(m.group(1))
        m = re.match(r"\[v\] (\d+) ", line)
        if m:
            if re.match(r"\[v\] \d+ \[fn\]$", line):
                marker_lines.append(line)
            else:
                web_keys.append("Matt.%d.%s" % (ch, m.group(1)))
    ck("the WEB extract carries no empty marker line, and pmarks and the device inventory record none",
       marker_lines == [] and empty == [] and dev["web_format"]["empty_marker_lines"] == []
       and dev["totals"]["web_empty_marker"]["count"] == 0
       and dev["web_format"]["verse_lines"] == len(web_keys))
    ck("the stage report records no empty marker", st["web"]["empty_verse_markers"] == [])
    ck("the WEB extract carries the RP verse keys in the same order", web_keys == list(rp))
    ck("SBLGNT carries the RP verse keys less the SBLGNT-absent verses, in order",
       list(sbl) == [k for k in rp if k not in set(absent)])
    ck("every SBLGNT-absent verse is printed by RP and the WEB", all(k in rp for k in absent) and bool(absent))
    per = Counter(_key(k)[0] for k in rp)
    per_sbl = Counter(_key(k)[0] for k in sbl)
    last = {"rp": {}, "sbl": {}}
    for w, name in ((rp, "rp"), (sbl, "sbl")):
        for k in w:
            c, v = _key(k)
            last[name][c] = max(last[name].get(c, 0), v)
    ck("verse_inventory.json per-chapter counts equal the bytes",
       {int(c): n for c, n in inv["chapters"].items()} == dict(per) and inv["total_verses"] == len(rp))
    ck("web_greek_verse_check.json per-chapter counts equal the bytes",
       all(v["web"] == per[int(c)] and v["rp"] == per[int(c)] and v["sbl"] == per_sbl[int(c)]
           for c, v in vc["per_chapter"].items()) and len(vc["per_chapter"]) == len(per))
    ck("the offset map's per-chapter counts equal the verse check's", om["per_chapter"] == vc["per_chapter"])
    ck("the verse check's divergent chapters are those of the absent verses",
       vc["divergent_chapters"] == sorted({c for c in per if per[c] != per_sbl[c]})
       == sorted({_key(r)[0] for r in absent}))
    nia = vc["verses_not_in_all_three"]
    ck("the verse check's verses_not_in_all_three are the absent verses, each as recorded",
       [x["ref"] for x in nia] == absent and all(x["web"] and x["rp"] and not x["sbl"] for x in nia))
    ck("the verse check has no crosswalk flag", vc["crosswalk_flags"] == [])
    ck("each SBLGNT-absent verse is interior to its chapter in SBLGNT (it prints the verses on both sides)",
       all(_interior(sbl, r) == (_key(r)[1] - 1, _key(r)[1] + 1) for r in absent))
    ck("no two SBLGNT-absent verses are adjacent",
       all(_key(b) != (_key(a)[0], _key(a)[1] + 1) for a, b in zip(absent, absent[1:])))
    ck("every chapter ends at the same verse in RP and SBLGNT and the chapters run 1..N with verses from 1",
       all(last["rp"][c] == last["sbl"][c] == per[c] for c in per) and sorted(per) == list(range(1, max(per) + 1))
       and min(_key(k)[1] for k in rp) == 1)
    dref = _disp(plan, absent)
    ck("the plan's zone dispositions are the SBLGNT-absent verses, in order",
       [z["ref"] for z in plan["zone_dispositions"]] == absent)
    ck("the plan's displacement verse (%s) is printed by both, precedes the last absent verse, and has no zone" % dref,
       bool(dref) and dref in rp and dref in sbl and _key(absent[-1]) == (_key(dref)[0], _key(dref)[1] + 1)
       and dref not in [z["ref"] for z in om["zones"]] and sbl_prints(*_key(dref)))

    # 3. layers -----------------------------------------------------------------------------------------------------
    t = pm["tally"]
    for key, lst in (("rp_paragraph_starts", "rp_paragraph_starts"), ("rp_paragraph_midverse", "rp_paragraph_midverse"),
                     ("web_paragraph_starts", "web_paragraph_starts"),
                     ("web_paragraph_midverse", "web_paragraph_midverse"),
                     ("sbl_variant_site_verses", "sbl_variant_sites"),
                     ("rp_sbl_difference_verses", "rp_sbl_differences"), ("web_footnote_verses", "web_footnote_verses"),
                     ("sbl_absent_verses", "sbl_absent_verses"), ("web_empty_verse_markers", "web_empty_verse_markers")):
        ck("pmarks tally %s equals its list" % key, t[key] == len(pm[lst]))
    ck("pmarks carries no PA-alternate key (John's; no Matthew meaning)",
       not any(k in pm for k in ("rp_pa_alternate_verses", "rp_pa_alternate_note")) and "rp_pa_alternate_verses" not in t)
    ck("pmarks rp_and_web_agree_on_start equals the overlap",
       t["rp_and_web_agree_on_start"] == len(set(pm["rp_paragraph_starts"]) & set(pm["web_paragraph_starts"])))
    ck("the stage report's RP pilcrow verses equal the pmarks starts and mid-verse marks",
       set(st["rp"]["pilcrow_verses"]) == set(pm["rp_paragraph_starts"]) | set(pm["rp_paragraph_midverse"]))
    diff = sorted((k for k in sbl if skeleton(rp[k]) != skeleton(sbl[k])), key=_key)
    ck("rp_sbl_differences equals the skeleton re-derivation (%d)" % len(diff),
       sorted(pm["rp_sbl_differences"], key=_key) == diff)
    ck("the device inventory's differing-verse count equals it", dev["totals"]["rp_sbl_differing_verses"] == len(diff))
    sign_v = {k for k, v in sbl.items() if SIGNS & set(v)}
    signs = (sum(1 for v in sbl.values() for c in v if c in SIGNS), len(sign_v))
    ck("the device inventory's critical-sign count equals the bytes %s" % (signs,),
       (dev["totals"]["sbl_critical_signs"]["signs"], dev["totals"]["sbl_critical_signs"]["verses"]) == signs)
    ck("the SBLGNT variant-site verses equal the signed verses", set(pm["sbl_variant_sites"]) == sign_v)
    ck("the stage report's signed-verse count equals the bytes",
       st["sbl"]["apparatus_sigla_MEASURED"]["verses_carrying_any"] == len(sign_v))
    nbrk = sum(s.count(c) for s in list(rp.values()) + list(sbl.values()) + web for c in BRACKETS)
    ck("no Matthew witness carries a double bracket", nbrk == 0)
    ck("RP carries no critical sign, double bracket, U+037E or pilcrow",
       not any(c in SIGNS or c in BRACKETS or c in ";¶" for v in rp.values() for c in v))
    ck("the device inventory's SBLGNT-absent list equals pmarks", dev["totals"]["sbl_absent"]["verses"] == absent
       and dev["totals"]["sbl_absent"]["count"] == len(absent))
    fn = sum(line.count("[fn]") for line in web)
    q037e = (sum(v.count(";") for v in sbl.values()), sum(1 for v in sbl.values() if ";" in v))
    ck("the WEB footnote marks equal the per-verse footnote counts and the stage report",
       sum(pm["web_footnote_verses"].values()) == fn == st["web"]["fn_sites"])
    ck("every WEB footnote verse is a verse of the book (Matthew has no empty marker)",
       bool(pm["web_footnote_verses"]) and all(r in rp for r in pm["web_footnote_verses"]))
    ck("the device inventory's verse totals equal the bytes",
       dev["totals"]["verses"] == {"rp": len(rp), "sbl": len(sbl), "web": len(web_keys)})
    heb = sum(1 for s in list(rp.values()) + list(sbl.values()) + web for c in s if "֐" <= c <= "׿" or "יִ" <= c <= "ﭏ")
    ck("the witnesses carry no Hebrew-block character", heb == 0)

    # 3x. Matthew layers this port adds ------------------------------------------------------------------------------
    ck("pmarks carries no doxology_note (Romans'; no Matthew meaning)", "doxology_note" not in pm)
    rpm = pm["rp_paragraph_midverse"]
    ck("the RP mid-verse pilcrow record is {verse: offset}, a verse of RP, no paragraph start, inside its verse",
       isinstance(rpm, dict) and bool(rpm) and all(r in rp and r not in pm["rp_paragraph_starts"]
                                                   and 0 < off <= len(rp[r]) + 2 for r, off in rpm.items()))
    ck("the plan's displacement verse is an RP/SBLGNT difference verse (re-derived)", _disp(plan, absent) in set(diff))
    ck("matt_lib DOUBLE_BRACKETS is the pair the witnesses never carry", DOUBLE_BRACKETS == BRACKETS and nbrk == 0)
    dt = dev["totals"]
    ck("the device inventory's formula totals equal its formulae and the rom_control family",
       dt["formulae"] == len(dev["formulae"]) == dt["matthew_formulae"] + dt["rom_controls"]
       and dt["rom_controls"] == _families(dev)["rom_control"])
    wcls = Counter("bare" if ln == PIL else "text" if ln.startswith(PIL) else "cont" if ln.startswith(" |")
                   else "banner" if ln.startswith("===== ") else "other" for ln in web)
    wf = dev["web_format"]
    ck("the device inventory's WEB-format counts equal the extract",
       (wf["paragraph_lines"], wf["midverse_paragraph_lines"], wf["chapter_banners"], wf["continuation_lines"])
       == (wcls["bare"], wcls["text"], wcls["banner"], wcls["cont"] + wcls["text"]))
    ck("the device inventory's SBLGNT-absent zones agree with matt_lib.sbl_prints",
       all(not sbl_prints(*_key(r)) for r in absent) and all(sbl_prints(*_key(k)) for k in sbl))

    # 4. digests ----------------------------------------------------------------------------------------------------
    for name, rec in st["outputs"].items():
        try:
            ck("stage report digest of %s equals the bytes" % name, _sha(BK / name) == rec["sha256"])
        except OSError:
            ck("stage report output %s is readable" % name, name in ABSENT_OK)
    used = set()
    for rel, want_sha in dev["inputs"].items():
        p = (BK / rel).resolve()
        if rel in AMENDED_AFTER_INVENTORY:
            used.add(rel)
            recorded, _why = AMENDED_AFTER_INVENTORY[rel]
            pre = p.with_name(p.name + ".pre_" + recorded[:12])
            ck("device-inventory input %s was amended as declared, pre-image kept" % rel,
               want_sha == recorded and pre.is_file() and _sha(pre) == recorded and _sha(p) != recorded)
        else:
            try:
                ck("device-inventory input %s equals the bytes" % rel, _sha(p) == want_sha)
            except OSError:
                ck("device-inventory input %s is readable" % rel, rel in ABSENT_OK)
    ck("every declared amendment is still used", used == set(AMENDED_AFTER_INVENTORY))

    # 5. E-65 floor -------------------------------------------------------------------------------------------------
    want, read = e65_sources(ck)
    ck("the E-65 floor has predecessor facts to look for (%d, from %d named sources)" % (len(want), len(read)),
       len(want) >= 5)
    exempt_used = set()

    def floor_hits(name, strings):
        hits = set()
        for v in strings:
            for x in NUM.findall(v):
                if int(x.replace(",", "")) not in want:
                    continue
                ex = [i for i, e in enumerate(E65_EXEMPT) if e[0] == name and e[1] == x and e[2] in v]
                if ex:
                    exempt_used.update(ex)
                else:
                    hits.add(x)
        return sorted(hits)

    for n in TOP_JSON:
        ss = []
        _strings(_j(BK / n), ss)
        hits = floor_hits(n, ss)
        ck("%s carries no predecessor-only number%s" % (n, (" (has %s)" % hits) if hits else ""), not hits)
    for rel in OWN_PY:
        p = BK / rel
        try:
            hits = floor_hits(p.name, _consts(p))
        except OSError:
            ck("E-65 Matthew source %s is readable" % rel, rel in ABSENT_OK)
            continue
        ck("%s emits no predecessor-only number%s" % (p.name, (" (has %s)" % hits) if hits else ""), not hits)
    ck("every E-65 exemption is still used", exempt_used == set(range(len(E65_EXEMPT))))

    # 6. TOOLKIT.md claims ------------------------------------------------------------------------------------------
    if not artifacts_only:
        try:
            text = tk.read_text(encoding="utf-8")
            ck("TOOLKIT.md is readable", True)
        except OSError:
            text = ""
            ck("TOOLKIT.md is readable", False)
        ck("TOOLKIT.md has no CR byte (E-73)", "\r" not in text)
        ck("TOOLKIT.md pins at least one claim", bool(TOOLKIT_PINS))
        data = dict(inv=inv, vc=vc, om=om, pm=pm, dev=dev, plan=plan, rp=rp, sbl=sbl, web=web, text=text, want=want,
                    ndiff=len(diff), signs=signs, q037e=q037e, fn=fn, absent=absent, empty=empty, nbrk=nbrk, last=last, diffset=set(diff), per=per)
        for claim, pred in TOOLKIT_PINS:
            ck(claim, pred(data))
        refs = set(rp)
        non_verse = {"%d:%d" % (max(per), last["rp"][max(per)] + 1)}   # the first number past the book's end, named in TOOLKIT.md as a non-verse, by design
        bad = sorted({"%s:%s" % m.groups() for m in CV.finditer(text)
                      if "Matt.%d.%d" % tuple(map(int, m.groups())) not in refs
                      and "%d:%d" % tuple(map(int, m.groups())) not in non_verse})
        ck("every chapter:verse named in TOOLKIT.md exists or is a named non-verse%s" % (
            (" (not: %s)" % bad) if bad else ""), not bad)

    # 7. import shadow (2026-10-15: a book library once put greek_substrate/tools at sys.path[0], and its
    # citation_sweep.py replaced the book's for every importer) -----------------------------------------------------
    probe = ("import sys, pathlib\nb = list(sys.path)\nimport matt_lib\n"
             "assert sys.path == b, 'matt_lib changed sys.path'\n"
             "import citation_sweep\nprint(pathlib.Path(citation_sweep.__file__).resolve().parent)\n")
    r = subprocess.run([sys.executable, "-B", "-c", probe], cwd=HERE, capture_output=True, text=True,
                       encoding="utf-8", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1"))
    ck("importing matt_lib leaves sys.path unchanged and citation_sweep binds to this book's tools",
       r.returncode == 0 and r.stdout.strip() == str(HERE))
    sp_edits = []
    for rel in OWN_PY:
        if rel.startswith("tools/"):
            try:
                if _greek_path_edits(BK / rel):
                    sp_edits.append(Path(rel).name)
            except OSError:
                pass          # an unreadable named file already failed (or was declared) in section 5
    sp_edits.sort()
    ck("no named tool here puts greek_substrate on sys.path%s" % ((" (%s)" % sp_edits) if sp_edits else ""),
       not sp_edits)

    failed = [n for n, ok in checks if not ok]
    print(json.dumps({"checks": len(checks), "passed": len(checks) - len(failed), "failed": failed,
                      "scope": "artifacts_only" if artifacts_only else "full",
                      "toolkit": None if artifacts_only else str(tk),
                      "declared_unread": sorted(ABSENT_OK),
                      "e65_sources_read": read,
                      "declared": {"amended_after_inventory": len(AMENDED_AFTER_INVENTORY), "e65_exempt": len(E65_EXEMPT)},
                      "verdict": "GREEN" if not failed else "RED"}, ensure_ascii=False, indent=1))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
