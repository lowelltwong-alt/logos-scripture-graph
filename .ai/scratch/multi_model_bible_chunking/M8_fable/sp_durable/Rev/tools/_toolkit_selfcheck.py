#!/usr/bin/env python3
"""Verify the Revelation Phase 0 artifacts against their bytes and one another, and the pinned factual claims in
TOOLKIT.md against those artifacts.

WHY. The toolkit is the one document every lane reads and none of them re-derives, so a wrong number in it reaches
every brief and every row as though it were established. Lineage: Romans' _toolkit_selfcheck.py (itself from John's,
which came from 1 Corinthians'), ported by lane T4 (rev_p0_toolkit_t4_a1#e1, claude-opus-5-5, an Opus build lane under
OW-42 that Fable checks). Revelation differs from Romans in its zones: SBLGNT alone prints 12:18 (kind sbl_only_verse,
the standing clause in the third person), and its 13:1 lacks that clause, which WEB and RP print at the head of 13:1
(kind sbl_split_remainder). Romans' SBLGNT-absent doxology, its empty WEB marker and their keys have no Revelation
counterpart. This file:

1. asserts the faces: verse_inventory.json and the device inventory are on the WEB face, and the offset map declares
   `identity_throughout` false and `ref_offset_zero_throughout` true, with exactly one zone per SBLGNT-only verse
   (sbl_only_verse) and per split remainder (sbl_split_remainder), each at offset 0, partnered with each other, and no
   other kind; rev_lib's zone sets equal pmarks' and its Romans-parity sets are empty;
2. re-derives the three-witness alignment from the bytes (RP and the WEB extract carry the same verse keys and the
   extract carries no empty marker; SBLGNT carries them plus the SBLGNT-only verse; the per-chapter counts of
   verse_inventory.json and web_greek_verse_check.json; its divergent chapters, verses not in all three and crosswalk
   flags), and the seam: where each witness ends the zone chapter, and that RP's split verse opens with the clause
   SBLGNT prints as its own verse (one word apart after the skeleton) while SBLGNT's split verse does not;
3. re-derives the pmarks tallies from their lists (the RP mid-verse offsets, sites and mid-verse-only verses among
   them), the RP/SBLGNT difference list through rev_lib.skeleton, the SBLGNT critical-sign counts per code point and the
   absence of double brackets from the bytes, the device inventory's paragraph-mark counts, and the RP pilcrow verses
   of the stage report;
4. holds the stage report's output digests and the device inventory's input digests to the current bytes; an input
   amended after the inventory was built must be declared below, and its pre-image must exist with the recorded digest
   (E-44);
5. runs E-65's floor: no integer of three or more digits that belongs to a named predecessor source and to no named
   Revelation JSON file may stand in a Revelation JSON string, a Python string constant of a named Revelation Python
   file, or TOOLKIT.md. It is a FLOOR, not a proof: it cannot see a number of one or two digits, a number that is also a
   true Revelation figure, or a non-integer. The review lanes still owe E-65's item;
6. checks TOOLKIT.md's pinned figures and the existence, on the RP or SBLGNT face, of every chapter:verse it names
   (a line opening with "> " quotes a tool's own docstring and is not checked). --artifacts-only skips this section,
   and the output then says the verdict covers only the artifacts. --toolkit PATH checks that file instead of the
   TOOLKIT.md beside this one;
7. proves, in a fresh interpreter started in this directory, that importing rev_lib leaves sys.path unchanged and that
   citation_sweep then binds to this book's file, and that no named tool here puts greek_substrate on sys.path.

E-19: this file lists no directory and globs nothing. Every file it reads is named below by exact path. A named file
that cannot be read is a failed check, unless the run passes `--absent-ok NAME` (NAME as written in the lists below, or
an output name of the stage report); every such declaration is printed in the verdict under `declared_unread`.

Read-only. Exit 1 on any failure. Run with PYTHONUTF8=1 python -B.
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
BK = HERE.parent                                  # SP/Rev
SP = BK.parent
TK = HERE / "TOOLKIT.md"
from rev_lib import (GREEK_LAST_VERSE, LAST_VERSE, SBL_ABSENT, SBL_LAST_VERSE, SBL_ONLY,  # noqa: E402
                     SBL_SPLIT_REMAINDER, WEB_EMPTY, skeleton)  # greek_lib's skeleton, loaded by exact path

# E-65 sources, by exact path relative to SP (E-19: no directory is read). Romans' list, unweakened, plus Romans' own
# seven book-fact artifacts (the names of Romans' TOP_JSON) and Romans' toolkit.
PREDECESSOR_JSON = (
    "John/verse_inventory.json", "John/web_greek_verse_check.json", "John/web_greek_offset_map.json",
    "John/pmarks_John.json", "John/john_device_inventory.json", "John/john_stage_report.json",
    "John/strategy_plan_John.json",
    "Dan/dan_device_inventory.json",
    "Dan/dan_stage_report.json",
    "Dan/pmarks_Dan.json",
    "Dan/strategy_plan_Dan.json",
    "Dan/verse_inventory.json",
    "Dan/web_mt_offset_map.json",
    "Dan/web_mt_verse_check.json",
    "Ezek/ezek_device_inventory.json",
    "Ezek/ezek_device_inventory.v2.json",
    "Ezek/ezek_device_inventory.v3.json",
    "Ezek/ezek_stage_report.json",
    "Ezek/pmarks_Ezek.json",
    "Ezek/verse_inventory.json",
    "Ezek/web_mt_offset_map.json",
    "Ezek/web_mt_verse_check.json",
    "1Cor/1cor_device_inventory.json",
    "1Cor/1cor_stage_report.json",
    "1Cor/pmarks_1Cor.json",
    "1Cor/strategy_plan_1Cor.json",
    "1Cor/verse_inventory.json",
    "1Cor/web_greek_offset_map.json",
    "1Cor/web_greek_verse_check.json",
    "Rom/verse_inventory.json", "Rom/web_greek_verse_check.json", "Rom/web_greek_offset_map.json",
    "Rom/pmarks_Rom.json", "Rom/rom_device_inventory.json", "Rom/rom_stage_report.json",
    "Rom/strategy_plan_Rom.json",
)
# predecessor toolkits: only their GENERATED sections (from "## Book facts" up to "## Staged tools") are read, because
# those sections hold the book's computed figures and nothing else
PREDECESSOR_TOOLKITS = ("John/tools/TOOLKIT.md", "Rom/tools/TOOLKIT.md")
TOP_JSON = ("verse_inventory.json", "web_greek_verse_check.json", "web_greek_offset_map.json", "pmarks_Rev.json",
            "rev_device_inventory.json", "rev_stage_report.json", "strategy_plan_Rev.json")
OWN_PY = (  # relative to SP/Rev
    "_validate_strategy_rev.py",
    "tools/run_validator_suite.py", "tools/citation_sweep.py", "tools/normalize_greek_in_json.py",
    "tools/check_marks.py", "tools/check_web_quotes.py", "tools/check_refs_mirror.py", "tools/check_universals.py",
    "tools/cap_sweep.py", "tools/check_register.py", "tools/check_role_tokens.py", "tools/check_tiling.py",
    "tools/check_placeholders.py", "tools/check_brief_vs_suite.py", "tools/ngram7.py",
    "tools/_punct_boundary_sweep.py", "tools/check_atomic_isolation.py", "tools/sweep.py",
    "tools/_audit_book_token_transform.py", "tools/_test_tools_rev.py", "tools/_test_marks_tools_rev.py",
    "tools/_adapt_tools_rev.py", "tools/_adapt_tools_rev_spec.py", "tool_specs/spec_t1.py", "tool_specs/spec_t3.py",
    "tools/rev_lib.py", "tools/gen_toolkit_rev.py", "tools/_toolkit_selfcheck.py",
)
SPEC_FILES = ("_adapt_tools_rev_spec.py", "spec_t1.py", "spec_t3.py")   # adapter specs: SUBS old sides are skipped
AMENDED_AFTER_INVENTORY = {  # input -> (digest the device inventory recorded, where the change is recorded)
}
E65_EXEMPT = [  # (file, number, text that must surround it, reason): a floor hit that is not a book fact
    ("citation_sweep.py", "163", "|162|163|169|",
     "the uncial 0163 in the cross-tradition regex (its digits after the leading 0), not a count"),
    ("spec_t1.py", "163", "|162|163|169|", "the same uncial, in the spec that writes the regex"),
    ("check_register.py", "134", "tier-[134]", "a regex character class naming tiers 1, 3 and 4, not a count"),
    ("_adapt_tools_rev.py", "433", "a Romans-only fact (433 or 430",
     "Romans' verse totals named as facts the adapter must not leave behind: lineage"),
    ("_adapt_tools_rev.py", "430", "a Romans-only fact (433 or 430",
     "Romans' verse totals named as facts the adapter must not leave behind: lineage"),
    ("spec_t3.py", "433", "PRED_TOTALS = {357, 437, 879, 878, 433, 430}",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    ("spec_t3.py", "430", "PRED_TOTALS = {357, 437, 879, 878, 433, 430}",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    ("citation_sweep.py", "107", "|106|107|108|109|113|115|118|119|120|121|122)",
     "the papyrus P107 in the cross-tradition regex, not a count"),
    ("citation_sweep.py", "113", "|106|107|108|109|113|115|118|119|120|121|122)",
     "the papyrus P113 in the cross-tradition regex, not a count"),
    ("citation_sweep.py", "115", "|106|107|108|109|113|115|118|119|120|121|122)",
     "the papyrus P115 in the cross-tradition regex, not a count"),
    ("citation_sweep.py", "118", "|106|107|108|109|113|115|118|119|120|121|122)",
     "the papyrus P118 in the cross-tradition regex, not a count"),
    ("citation_sweep.py", "121", "|106|107|108|109|113|115|118|119|120|121|122)",
     "the papyrus P121 in the cross-tradition regex, not a count"),
    ("citation_sweep.py", "122", "|106|107|108|109|113|115|118|119|120|121|122)",
     "the papyrus P122 in the cross-tradition regex, not a count"),
    ("citation_sweep.py", "209", "|209|210|219|220|221|229|233|250|260|285|290)",
     "the uncial 0209 in the cross-tradition regex (its digits after the leading 0), not a count"),
    ("citation_sweep.py", "220", "|209|210|219|220|221|229|233|250|260|285|290)",
     "the uncial 0220 in the cross-tradition regex (its digits after the leading 0), not a count"),
    ("citation_sweep.py", "233", "|209|210|219|220|221|229|233|250|260|285|290)",
     "the uncial 0233 in the cross-tradition regex (its digits after the leading 0), not a count"),
    ("spec_t1.py", "107", "|106|107|108|109|113|115|118|119|120|121|122)",
     "the same papyrus, in the spec that writes the regex"),
    ("spec_t1.py", "113", "|106|107|108|109|113|115|118|119|120|121|122)",
     "the same papyrus, in the spec that writes the regex"),
    ("spec_t1.py", "115", "|106|107|108|109|113|115|118|119|120|121|122)",
     "the same papyrus, in the spec that writes the regex"),
    ("spec_t1.py", "118", "|106|107|108|109|113|115|118|119|120|121|122)",
     "the same papyrus, in the spec that writes the regex"),
    ("spec_t1.py", "121", "|106|107|108|109|113|115|118|119|120|121|122)",
     "the same papyrus, in the spec that writes the regex"),
    ("spec_t1.py", "122", "|106|107|108|109|113|115|118|119|120|121|122)",
     "the same papyrus, in the spec that writes the regex"),
    ("spec_t1.py", "209", "|209|210|219|220|221|229|233|250|260|285|290)",
     "the same uncial, in the spec that writes the regex"),
    ("spec_t1.py", "220", "|209|210|219|220|221|229|233|250|260|285|290)",
     "the same uncial, in the spec that writes the regex"),
    ("spec_t1.py", "233", "|209|210|219|220|221|229|233|250|260|285|290)",
     "the same uncial, in the spec that writes the regex"),
    ("spec_t1.py", "115", "per RP 115",
     "the CROSS control fixture beside the papyrus P115, in the spec that writes the test"),
    ("_test_tools_rev.py", "115", "per RP 115",
     "the CROSS control fixture beside the papyrus P115: a must-pass string, not a count"),
    ("_test_marks_tools_rev.py", "318", "lines 318-330 (t1_02)",
     "a line range of the predecessor test this vector was ported from: a lineage pointer, not a count"),
    ("_adapt_tools_rev.py", "879", "(879/878, 21 chapters",
     "John's verse total named as a fact the residual scan must not leave behind: lineage"),
    ("_adapt_tools_rev.py", "437", "(1Cor, 437)",
     "1 Corinthians' verse total named as a fact the residual scan must not leave behind: lineage"),
    ("spec_t3.py", "879", "John 879/878, Romans 433/430",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    ("spec_t3.py", "310", "JL(371, PD(310))",
     "a line number of the predecessor test in a lineage pointer of the emitted test, not a count"),
]
CODEPOINT = re.compile(r"U\+[0-9A-Fa-f]{4,6}")
LINE_LIST = re.compile(r"\(line \d+(?:, \d+)*\)")   # a source-line list the generator prints after a site count: no figure
SIGNS = "⸀⸁⸂⸃⸄⸅"
BRACKETS = "⟦⟧"
Q037E = ";"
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
    L = (BK / "Rev_web_clean.txt").read_text(encoding="utf-8").split("\n")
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
    """Every string constant of p. In an adapter spec (SPEC_FILES) the OLD element of each SUBS (old, new, count) is
    the predecessor text the adapter removes, so it is skipped: what the spec emits is its NEW text, and the tool it
    writes is scanned on its own. The E65_EXEMPT table and the E-65 source lists (this file's) are the floor's own
    data, so their constants are skipped too; nothing else in this file is."""
    tree = ast.parse(p.read_text(encoding="utf-8"))
    skip = set()
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(t, "id", None) in ("E65_EXEMPT", "PREDECESSOR_JSON",
                                                                         "PREDECESSOR_TOOLKITS") for t in a.targets):
            skip.update(id(n) for n in ast.walk(a.value))
    if p.name in SPEC_FILES:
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
    """The floor's number set: predecessor integers >= 100 that are no integer of a named Revelation JSON file."""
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
        reg = CODEPOINT.sub(" ", reg)     # a code point written U+2019 is no book figure
        pred_ints.update(int(x.replace(",", "")) for x in NUM.findall(reg))
        read.append(rel)
    for n in TOP_JSON:
        _ints(_j(BK / n), own_ints)
    return {x for x in pred_ints - own_ints if x >= 100}, read


def _clause(d):
    """(SBLGNT-only verse text, RP split verse's opening clause, SBLGNT split verse's first two words), from bytes."""
    o, s = d["only"][0], d["split"][0]
    n = len(skeleton(d["sbl"][o]).split())
    return d["sbl"][o], " ".join(d["rp"][s].split()[:n]), " ".join(d["sbl"][s].split()[:2])


TOOLKIT_PINS = [  # (claim, predicate over the loaded data); every figure is formatted from the data, never typed
    ("TOOLKIT.md states the verse and chapter totals and the SBLGNT total",
     lambda d: "**%d verses / %d chapters on the WEB and RP faces; SBLGNT prints %d** (it alone prints %s;" % (
         d["inv"]["total_verses"], len(d["inv"]["chapters"]), len(d["sbl"]), _cv(d["only"][0])) in d["text"]),
    ("TOOLKIT.md states the offset map's flags and zones",
     lambda d: ("`identity_throughout` %s, `ref_offset_zero_throughout` %s). Its %d zones, each at offset 0: %d "
                "`sbl_only_verse` (%s) and %d `sbl_split_remainder` (%s)." % (
                    str(d["om"]["identity_throughout"]).lower(), str(d["om"]["ref_offset_zero_throughout"]).lower(),
                    len(d["om"]["zones"]),
                    sum(1 for z in d["om"]["zones"] if z["kind"] == "sbl_only_verse"),
                    ", ".join(_cv(z["ref"]) for z in d["om"]["zones"] if z["kind"] == "sbl_only_verse"),
                    sum(1 for z in d["om"]["zones"] if z["kind"] == "sbl_split_remainder"),
                    ", ".join(_cv(z["ref"]) for z in d["om"]["zones"] if z["kind"] == "sbl_split_remainder")))
     in d["text"]),
    ("TOOLKIT.md states the SBLGNT-only verse, where WEB and RP end its chapter, and the verses not in all three",
     lambda d: ("**%s is SBLGNT's alone.** SBLGNT prints it; WEB and RP do not number it, and end chapter %d at %d:%d"
                % (_cv(d["only"][0]), _key(d["only"][0])[0], _key(d["only"][0])[0],
                   d["last"]["rp"][_key(d["only"][0])[0]]) in d["text"])
     and d["last"]["sbl"][_key(d["only"][0])[0]] == _key(d["only"][0])[1]
     and ("Divergent chapters: %s; verses not in all three witnesses: %d (%s, printed by SBLGNT only); crosswalk"
          " flags: %d" % (d["vc"]["divergent_chapters"], len(d["vc"]["verses_not_in_all_three"]),
                          ", ".join(_cv(x["ref"]) for x in d["vc"]["verses_not_in_all_three"]),
                          len(d["vc"]["crosswalk_flags"])) in d["text"])),
    ("TOOLKIT.md states the split remainder and quotes the clause from the bytes",
     lambda d: ("**%s is SBLGNT's split remainder.** SBLGNT's %s reads `%s`," % (
         _cv(d["split"][0]), _cv(d["only"][0]), _clause(d)[0]) in d["text"])
     and ("(RP `%s`;" % _clause(d)[1]) in d["text"]
     and ("so SBLGNT's %s opens at `%s`" % (_cv(d["split"][0]), _clause(d)[2])) in d["text"]),
    ("TOOLKIT.md states the RP line and token counts",
     lambda d: "`../Rev_rp.txt`, %d lines, %d whitespace tokens" % (
         len(d["rp"]), sum(len(t.split()) for t in d["rp"].values())) in d["text"]),
    ("TOOLKIT.md states the SBLGNT line and token counts",
     lambda d: "`../Rev_sbl.txt`, %d lines, %d whitespace tokens" % (
         len(d["sbl"]), sum(len(t.split()) for t in d["sbl"].values())) in d["text"]),
    ("TOOLKIT.md states the RP/SBLGNT difference count (re-derived through the skeleton)",
     lambda d: "wording differ in %d verses" % d["ndiff"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT critical-sign count and its count per code point (re-counted from the bytes)",
     lambda d: "%d inline critical signs over %d verses** (%s;" % (
         d["signs"][0], d["signs"][1], ", ".join("U+%04X %d" % (ord(c), d["sign_chars"][c]) for c in SIGNS
                                                 if d["sign_chars"][c])) in d["text"]),
    ("TOOLKIT.md states the double-bracket count of the three witness files (re-counted from the bytes)",
     lambda d: "U+27E6 and U+27E7 occur %d times over" % d["nbrk"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT U+037E exception to NFC, RP's absence of it, and both U+003B counts",
     lambda d: (("NFC except %d U+037E GREEK QUESTION MARK in %d verses" % d["q037e"] in d["text"]) if d["q037e"][0]
                else ("critical signs kept. NFC throughout" in d["text"]))
     and "NFC throughout (no U+037E; it carries %d U+003B semicolons in %d verses)" % d["semi"]["rp"] in d["text"]
     and "it also carries %d U+003B semicolons in %d verses" % d["semi"]["sbl"] in d["text"]),
    ("TOOLKIT.md states the paragraph-start tallies, the RP mid-verse sites and the mid-verse-only verses",
     lambda d: "**RP paragraph starts: %d** (none of them on a chapter's first verse), plus %d mid-verse verses holding"
               " %d pilcrows" % (len(d["pm"]["rp_paragraph_starts"]), len(d["pm"]["rp_paragraph_midverse"]),
                                 d["mid_sites"]) in d["text"]
     and not [r for r in d["pm"]["rp_paragraph_starts"] if _key(r)[1] == 1]
     and "**%d of the mid-verse verses carry no verse-start pilcrow** (%s," % (
         len(d["mid_only"]), ", ".join(_cv(r) for r in d["mid_only"])) in d["text"]
     and "**WEB paragraph starts: %d**, plus %d mid-verse entries in %d distinct verses; the two agree on %d starts." % (
         len(d["pm"]["web_paragraph_starts"]), len(d["pm"]["web_paragraph_midverse"]),
         len(set(d["pm"]["web_paragraph_midverse"])), d["agree"]) in d["text"]),
    ("TOOLKIT.md states the SBLGNT variant-site verses and the SBLGNT-only one among them",
     lambda d: "**SBLGNT variant-site verses: %d** (`sbl_variant_sites`; %d of them %s, SBLGNT's own verse)." % (
         len(d["pm"]["sbl_variant_sites"]), len([r for r in d["only"] if r in d["pm"]["sbl_variant_sites"]]),
         ", ".join(_cv(r) for r in d["only"] if r in d["pm"]["sbl_variant_sites"]) or "none") in d["text"]),
    ("TOOLKIT.md states the SBLGNT-only and split-remainder verses",
     lambda d: "**SBLGNT-only verses: %d** (%s, `sbl_only_verses`); **SBLGNT split-remainder verses: %d** (%s," % (
         len(d["only"]), ", ".join(_cv(r) for r in d["only"]), len(d["split"]),
         ", ".join(_cv(r) for r in d["split"])) in d["text"]),
    ("TOOLKIT.md states the WEB footnote verses and marks",
     lambda d: "**WEB footnote verses: %d**, carrying %d `[fn]` marks; %s is one of them." % (
         len(d["pm"]["web_footnote_verses"]), d["fn"], _cv(d["split"][0])) in d["text"]
     and d["split"][0] in d["pm"]["web_footnote_verses"]),
    ("TOOLKIT.md states the formula keys and families",
     lambda d: "**%d formula keys in %d families**" % (len(d["dev"]["formulae"]), len(_families(d["dev"])))
     in d["text"]),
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
     lambda d: not [t for t in NUM.findall(LINE_LIST.sub(" ", d["text"])) if int(t.replace(",", "")) in d["want"]]),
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
    rp, sbl, web = _rows("Rev_rp.txt"), _rows("Rev_sbl.txt"), _web_lines()
    only = pm["sbl_only_verses"]
    split = pm["sbl_split_remainder"]

    # 1. faces and zones ---------------------------------------------------------------------------------------------
    ck("verse_inventory.json is on the WEB face", inv["numbering_face"] == "WEB")
    ck("the device inventory is on the WEB face", dev["numbering_face"] == "WEB")
    ck("the offset map declares not-identity with every offset zero",
       om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True)
    ck("every offset-map zone is at offset 0", all(z["offset"] == 0 for z in om["zones"]))
    z_only = [z for z in om["zones"] if z["kind"] == "sbl_only_verse"]
    z_split = [z for z in om["zones"] if z["kind"] == "sbl_split_remainder"]
    ck("the sbl_only_verse zones equal pmarks sbl_only_verses", [z["ref"] for z in z_only] == only and bool(only))
    ck("the sbl_split_remainder zones equal pmarks sbl_split_remainder",
       [z["ref"] for z in z_split] == split and bool(split))
    ck("the offset map has no other zone kind", len(om["zones"]) == len(only) + len(split))
    ck("the two zones name each other (web_rp_home, sbl_only_partner)",
       len(z_only) == len(z_split) == 1 and z_only[0].get("web_rp_home") == split[0]
       and z_split[0].get("sbl_only_partner") == only[0])
    ck("the stage report declares not-identity", st["numbering"]["identity_throughout"] is False)
    ck("the device inventory's zones equal the offset map's (ref, kind, offset)",
       [(z["ref"], z["kind"], z["offset"]) for z in dev["numbering"]["zones"]]
       == [(z["ref"], z["kind"], z["offset"]) for z in om["zones"]])
    ck("rev_lib SBL_ONLY and SBL_SPLIT_REMAINDER equal pmarks; SBL_ABSENT and WEB_EMPTY are empty",
       SBL_ONLY == frozenset(_key(r) for r in only) and SBL_SPLIT_REMAINDER == frozenset(_key(r) for r in split)
       and SBL_ABSENT == frozenset() and WEB_EMPTY == frozenset())

    # 2. alignment and the seam -------------------------------------------------------------------------------------
    web_keys, marker_keys, ch = [], [], 0
    for line in web:
        m = re.match(r"===== REVELATION (\d+) =====$", line)
        if m:
            ch = int(m.group(1))
        m = re.match(r"\[v\] (\d+) ", line)
        if m:
            k = "Rev.%d.%s" % (ch, m.group(1))
            (marker_keys if re.match(r"\[v\] \d+ \[fn\]$", line) else web_keys).append(k)
    ck("the WEB extract carries no empty verse marker, and the stage report records none",
       not marker_keys and st["web"]["empty_verse_markers"] == [])
    ck("the WEB extract carries the RP verse keys in the same order", web_keys == list(rp))
    ck("SBLGNT carries the RP verse keys plus the SBLGNT-only verses, in order",
       list(sbl) == sorted(list(rp) + list(only), key=_key))
    ck("every SBLGNT-only verse is printed by SBLGNT and by no other witness",
       all(k in sbl and k not in rp and k not in web_keys for k in only) and bool(only))
    ck("every split-remainder verse is printed by all three witnesses",
       all(k in sbl and k in rp and k in web_keys for k in split) and bool(split))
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
    ck("the verse check's divergent chapters are those of the SBLGNT-only verses",
       vc["divergent_chapters"] == sorted({c for c in per_sbl if per[c] != per_sbl[c]})
       == sorted({_key(r)[0] for r in only}))
    nia = vc["verses_not_in_all_three"]
    ck("the verse check's verses_not_in_all_three are the SBLGNT-only verses, each SBLGNT only",
       [x["ref"] for x in nia] == only and all(x["sbl"] and not x["web"] and not x["rp"] for x in nia))
    ck("the verse check and the stage report carry no crosswalk flag",
       vc["crosswalk_flags"] == [] and st["numbering"]["crosswalk_flags"] == []
       and st["numbering"]["verses_not_in_all_three"] == only)
    oc, ov = _key(only[0])
    sc, sv = _key(split[0])
    ck("the SBLGNT-only verse follows the last WEB/RP verse of its chapter, and the split remainder opens the next",
       last["rp"][oc] == per[oc] == ov - 1 and last["sbl"][oc] == ov and sc == oc + 1 and sv == 1)
    ck("rev_lib's last-verse tables agree at the zone chapter",
       LAST_VERSE[oc] == GREEK_LAST_VERSE[oc] == ov - 1 and SBL_LAST_VERSE[oc] == ov)
    sk_o, sk_r, sk_s = (skeleton(x).split() for x in (sbl[only[0]], rp[split[0]], sbl[split[0]]))
    n = len(sk_o)
    dw = [i for i in range(n) if sk_o[i] != sk_r[i]]
    ck("RP's split verse opens with the SBLGNT-only clause, one word apart (person) after the skeleton",
       len(dw) == 1 and sk_r[dw[0]] == sk_o[dw[0]] + "ν")
    ck("SBLGNT's split verse lacks the clause and opens with the words that follow it in RP",
       sk_s[:2] == sk_r[n:n + 2] and sk_s[:n] != sk_r[:n])

    # 3. layers -----------------------------------------------------------------------------------------------------
    t = pm["tally"]
    for key, lst in (("rp_paragraph_starts", "rp_paragraph_starts"), ("rp_paragraph_midverse", "rp_paragraph_midverse"),
                     ("rp_paragraph_midverse_without_start", "rp_paragraph_midverse_without_start"),
                     ("web_paragraph_starts", "web_paragraph_starts"),
                     ("web_paragraph_midverse", "web_paragraph_midverse"),
                     ("sbl_variant_site_verses", "sbl_variant_sites"),
                     ("rp_sbl_difference_verses", "rp_sbl_differences"), ("web_footnote_verses", "web_footnote_verses"),
                     ("sbl_only_verses", "sbl_only_verses"), ("sbl_split_remainder_verses", "sbl_split_remainder")):
        ck("pmarks tally %s equals its list" % key, t[key] == len(pm[lst]))
    mid, offs = pm["rp_paragraph_midverse"], pm["rp_paragraph_midverse_offsets"]
    mid_sites = sum(len(v) for v in offs.values())
    ck("pmarks mid-verse offsets carry the mid-verse verses, first offset first, and the tally counts their sites",
       list(mid) == list(offs) and all(mid[k] == offs[k][0] for k in mid) and t["rp_paragraph_midverse_sites"] == mid_sites)
    mid_only = sorted(set(mid) - set(pm["rp_paragraph_starts"]), key=_key)
    ck("pmarks rp_paragraph_midverse_without_start equals the mid-verse verses with no verse-start pilcrow",
       mid_only == sorted(pm["rp_paragraph_midverse_without_start"], key=_key))
    ck("pmarks carries no PA-alternate key and none of Romans' zone keys (no Revelation meaning)",
       not any(k in pm for k in ("rp_pa_alternate_verses", "rp_pa_alternate_note", "sbl_absent_verses",
                                 "sbl_absent_note", "web_empty_verse_markers", "web_empty_note", "doxology_note")))
    agree = len(set(pm["rp_paragraph_starts"]) & set(pm["web_paragraph_starts"]))
    ck("pmarks rp_and_web_agree_on_start equals the overlap", t["rp_and_web_agree_on_start"] == agree)
    ck("the stage report's RP pilcrow verses equal the pmarks starts and mid-verse marks",
       set(st["rp"]["pilcrow_verses"]) == set(pm["rp_paragraph_starts"]) | set(mid))
    pmk = dev["paragraph_marks"]
    ck("the device inventory's paragraph-mark counts equal pmarks",
       pmk["rp_pilcrow"]["count"] == len(pm["rp_paragraph_starts"]) and pmk["rp_pilcrow_midverse"]["count"] == len(mid)
       and pmk["rp_pilcrow_midverse"]["sites"] == mid_sites
       and pmk["web_paragraph_start"]["count"] == len(pm["web_paragraph_starts"])
       and pmk["web_paragraph_midverse"]["entries"] == len(pm["web_paragraph_midverse"])
       and pmk["web_paragraph_midverse"]["distinct_verses"] == len(set(pm["web_paragraph_midverse"]))
       and pmk["overlap"]["count"] == agree)
    diff = sorted((k for k in rp if skeleton(rp[k]) != skeleton(sbl[k])), key=_key)
    ck("rp_sbl_differences equals the skeleton re-derivation (%d)" % len(diff),
       sorted(pm["rp_sbl_differences"], key=_key) == diff)
    ck("the device inventory's differing-verse count equals it", dev["totals"]["rp_sbl_differing_verses"] == len(diff))
    sign_v = {k for k, v in sbl.items() if set(SIGNS) & set(v)}
    sign_chars = Counter(c for v in sbl.values() for c in v if c in SIGNS)
    signs = (sum(sign_chars.values()), len(sign_v))
    ck("the device inventory's critical-sign counts per code point equal the bytes %s" % (signs,),
       dev["totals"]["sbl_critical_signs"]["chars"] == {"U+%04X" % ord(c): sign_chars[c] for c in SIGNS}
       and dev["totals"]["sbl_critical_signs"]["site_verses"] == len(sign_v))
    ck("the SBLGNT variant-site verses equal the signed verses", set(pm["sbl_variant_sites"]) == sign_v)
    ck("the stage report's sign counts equal the bytes",
       st["sbl"]["apparatus_sigla_MEASURED"]["verses_carrying_any"] == len(sign_v)
       and st["sbl"]["apparatus_sigla_MEASURED"]["chars"] == {"U+%04X" % ord(c): k for c, k in sign_chars.items()})
    nbrk = sum(s.count(c) for s in list(rp.values()) + list(sbl.values()) + web for c in BRACKETS)
    ck("no Revelation witness carries a double bracket", nbrk == 0)
    ck("RP carries no critical sign, double bracket, U+037E or pilcrow",
       not any(c in SIGNS or c in BRACKETS or c in Q037E + "¶" for v in rp.values() for c in v))
    ck("the device inventory's SBLGNT-only and split-remainder lists equal pmarks",
       dev["totals"]["sbl_only"]["verses"] == only and dev["totals"]["sbl_only"]["count"] == len(only)
       and dev["totals"]["sbl_split_remainder"]["verses"] == split
       and dev["totals"]["sbl_split_remainder"]["count"] == len(split))
    fn = sum(line.count("[fn]") for line in web)
    q037e = (sum(v.count(Q037E) for v in sbl.values()), sum(1 for v in sbl.values() if Q037E in v))
    semi = {w: (sum(v.count(";") for v in d_.values()), sum(1 for v in d_.values() if ";" in v))
            for w, d_ in (("rp", rp), ("sbl", sbl))}
    ck("the WEB footnote marks equal the per-verse footnote counts and the stage report",
       sum(pm["web_footnote_verses"].values()) == fn == st["web"]["fn_sites"])
    ck("the device inventory's verse totals equal the bytes",
       dev["totals"]["verses"] == {"rp": len(rp), "sbl": len(sbl), "web": len(web_keys)})
    heb = sum(1 for s in list(rp.values()) + list(sbl.values()) + web for c in s
              if "֐" <= c <= "׿" or "יִ" <= c <= "ﭏ")
    ck("the witnesses carry no Hebrew-block character", heb == 0)

    # 4. digests ----------------------------------------------------------------------------------------------------
    for name, rec in st["outputs"].items():
        try:
            ck("stage report digest of %s equals the bytes" % name, _sha(BK / name) == rec["sha256"])
        except OSError:
            ck("stage report output %s is readable" % name, name in ABSENT_OK)
    used = set()
    for rel, want_sha in dev["inputs"].items():
        p = (BK / rel).resolve()
        try:
            if rel in AMENDED_AFTER_INVENTORY:
                used.add(rel)
                recorded, _why = AMENDED_AFTER_INVENTORY[rel]
                pre = p.with_name(p.name + ".pre_" + recorded[:12])
                ck("device-inventory input %s was amended as declared, pre-image kept" % rel,
                   want_sha == recorded and pre.is_file() and _sha(pre) == recorded and _sha(p) != recorded)
            else:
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

    for n_ in TOP_JSON:
        ss = []
        _strings(_j(BK / n_), ss)
        hits = floor_hits(n_, ss)
        ck("%s carries no predecessor-only number%s" % (n_, (" (has %s)" % hits) if hits else ""), not hits)
    for rel in OWN_PY:
        p = BK / rel
        try:
            hits = floor_hits(p.name, _consts(p))
        except OSError:
            ck("E-65 Revelation source %s is readable" % rel, rel in ABSENT_OK)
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
        ck("TOOLKIT.md has no CR byte (E-73)", bool(text) and b"\r" not in tk.read_bytes())
        ck("TOOLKIT.md pins at least one claim", bool(TOOLKIT_PINS))
        data = dict(inv=inv, vc=vc, om=om, pm=pm, dev=dev, plan=plan, rp=rp, sbl=sbl, web=web, text=text, want=want,
                    ndiff=len(diff), signs=signs, sign_chars=sign_chars, q037e=q037e, semi=semi, fn=fn, only=only,
                    split=split, nbrk=nbrk, last=last, mid_sites=mid_sites, mid_only=mid_only, agree=agree)
        for claim, pred in TOOLKIT_PINS:
            try:
                ok = pred(data)
            except (KeyError, IndexError, TypeError, ValueError):
                ok = False
            ck(claim, ok)
        refs = set(rp) | set(sbl)
        own_lines = "\n".join(ln for ln in text.split("\n") if not ln.startswith("> "))
        bad = sorted({"%s:%s" % m.groups() for m in CV.finditer(own_lines)
                      if "Rev.%d.%d" % tuple(map(int, m.groups())) not in refs})
        ck("every chapter:verse named in TOOLKIT.md exists on the RP or SBLGNT face%s" % (
            (" (not: %s)" % bad) if bad else ""), not bad)

    # 7. import shadow (2026-10-15: a book library once put greek_substrate/tools at sys.path[0], and its
    # citation_sweep.py replaced the book's for every importer) -----------------------------------------------------
    probe = ("import sys, pathlib\nb = list(sys.path)\nimport rev_lib\n"
             "assert sys.path == b, 'rev_lib changed sys.path'\n"
             "import citation_sweep\nprint(pathlib.Path(citation_sweep.__file__).resolve().parent)\n")
    r = subprocess.run([sys.executable, "-B", "-c", probe], cwd=HERE, capture_output=True, text=True,
                       encoding="utf-8", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1"))
    ck("importing rev_lib leaves sys.path unchanged and citation_sweep binds to this book's tools",
       r.returncode == 0 and r.stdout.strip() == str(HERE))
    sp_edits = []
    for rel in OWN_PY:
        if rel.startswith(("tools/", "tool_specs/")):
            try:
                if _greek_path_edits(BK / rel):
                    sp_edits.append(Path(rel).name)
            except OSError:
                pass          # an unreadable named file already failed (or was declared) in section 5
    sp_edits.sort()
    ck("no named tool here puts greek_substrate on sys.path%s" % ((" (%s)" % sp_edits) if sp_edits else ""),
       not sp_edits)

    failed = [n_ for n_, ok in checks if not ok]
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
