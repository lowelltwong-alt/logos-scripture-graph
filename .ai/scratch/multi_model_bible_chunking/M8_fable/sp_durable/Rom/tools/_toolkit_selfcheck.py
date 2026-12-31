#!/usr/bin/env python3
"""Verify the Romans Phase 0 artifacts against their bytes and one another, and the pinned factual claims in
TOOLKIT.md against those artifacts.

WHY. The toolkit is the one document every lane reads and none of them re-derives, so a wrong number in it reaches
every brief and every row as though it were established. Lineage: John's _toolkit_selfcheck.py (itself from
1 Corinthians'), ported by lane T4 (rom_p0_toolkit_t4_a1#e1, claude-opus-5-5, grader_fallback (OW-25)). Romans
differs from John in its zones: SBLGNT prints no 14:24-26 (the closing doxology, which WEB and RP print there) and the
WEB prints an empty, footnote-only marker at 16:25 that is no verse of any witness; John's PA, its PA.csv flags and its
double brackets have no Romans counterpart. This file:

1. asserts the faces: verse_inventory.json and the device inventory are on the WEB face, and the offset map declares
   `identity_throughout` false and `ref_offset_zero_throughout` true, with exactly one zone per SBLGNT-absent verse
   (absent_in_sbl) and per empty WEB marker (web_empty_marker), each at offset 0, and no other kind;
2. re-derives the three-witness alignment from the bytes (RP and the WEB extract carry the same verse keys once the
   empty marker line is set aside; SBLGNT carries them less the SBLGNT-absent verses; the per-chapter counts of
   verse_inventory.json and web_greek_verse_check.json; its divergent chapters, verses not in all three and crosswalk
   flags), and the doxology: where each witness ends chapters 14 and 16, and that nothing prints 16:25 or later;
3. re-derives the pmarks tallies from their lists, the RP/SBLGNT difference list through rom_lib.skeleton, the SBLGNT
   critical-sign count and the absence of double brackets from the bytes, and the RP pilcrow verses of the stage report;
4. holds the stage report's output digests and the device inventory's input digests to the current bytes; an input
   amended after the inventory was built must be declared below, and its pre-image must exist with the recorded digest
   (E-44);
5. runs E-65's floor: no integer of three or more digits that belongs to a named predecessor source and to no named
   Romans JSON file may stand in a Romans JSON string, a Python string constant of a named Romans Python file, or
   TOOLKIT.md. It is a FLOOR, not a proof: it cannot see a number of one or two digits, a number that is also a true
   Romans figure, or a non-integer. The review lanes still owe E-65's item;
6. checks TOOLKIT.md's pinned figures and the existence of every chapter:verse it names (the empty WEB marker is named
   as a non-verse and is allowed). --artifacts-only skips this section, and the output then says the verdict covers
   only the artifacts. --toolkit PATH checks that file instead of the TOOLKIT.md beside this one;
7. proves, in a fresh interpreter started in this directory, that importing rom_lib leaves sys.path unchanged and that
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
BK = HERE.parent                                  # SP/Rom
SP = BK.parent
TK = HERE / "TOOLKIT.md"
from rom_lib import skeleton  # noqa: E402  (greek_lib's, loaded by exact path; sys.path is never changed)

# E-65 sources, by exact path relative to SP (E-19: no directory is read). The John names are John's own selfcheck's
# TOP_JSON. The orchestrator extends PREDECESSOR_JSON with the exact top-level JSON paths of SP/Dan, SP/Ezek and
# SP/1Cor (their names are not derivable without a listing, which this lane may not run).
PREDECESSOR_JSON = (
    "John/verse_inventory.json", "John/web_greek_verse_check.json", "John/web_greek_offset_map.json",
    "John/pmarks_John.json", "John/john_device_inventory.json", "John/john_stage_report.json",
    "John/strategy_plan_John.json",
    # added by the orchestrator before install (t4_patch2.py): each predecessor's BOOK-FACT artifacts, by the
    # seven roles named for John above. NARROWER than John's floor, which globbed every *.json of SP/Dan,
    # SP/Ezek and SP/1Cor: their operational files made the floor flag almost every 3-digit integer
    # (MEASURED: 12 RED checks with all 136 files). Routed to K2 and to Fable's end review.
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
)
# predecessor toolkits: only their GENERATED sections (from "## Book facts" up to "## Staged tools") are read, because
# those sections hold the book's computed figures and nothing else
PREDECESSOR_TOOLKITS = ("John/tools/TOOLKIT.md",)
TOP_JSON = ("verse_inventory.json", "web_greek_verse_check.json", "web_greek_offset_map.json", "pmarks_Rom.json",
            "rom_device_inventory.json", "rom_stage_report.json", "strategy_plan_Rom.json")
OWN_PY = (  # relative to SP/Rom
    "_validate_strategy_rom.py",
    "tools/run_validator_suite.py", "tools/citation_sweep.py", "tools/normalize_greek_in_json.py",
    "tools/check_marks.py", "tools/check_web_quotes.py", "tools/check_refs_mirror.py", "tools/check_universals.py",
    "tools/cap_sweep.py", "tools/check_register.py", "tools/check_role_tokens.py", "tools/check_tiling.py",
    "tools/check_placeholders.py", "tools/check_brief_vs_suite.py", "tools/ngram7.py",
    "tools/_punct_boundary_sweep.py", "tools/check_atomic_isolation.py", "tools/sweep.py",
    "tools/_audit_book_token_transform.py", "tools/_test_tools_rom.py", "tools/_test_marks_tools_rom.py",
    "tools/_adapt_tools_rom.py", "tools/_adapt_tools_rom_spec.py", "tools/_adapt_tools_rom_spec_t1.py",
    "tools/_adapt_tools_rom_spec_t3.py", "tools/rom_lib.py", "tools/gen_toolkit_rom.py", "tools/_toolkit_selfcheck.py",
)
AMENDED_AFTER_INVENTORY = {  # input -> (digest the device inventory recorded, where the change is recorded)
}
E65_EXEMPT = [  # (file, number, text that must surround it, reason): a floor hit that is not a book fact
    ("rom_device_inventory.json", "155", "(lines 155-157)", "a source line range in the inventory's own record, not a count"),
    ("rom_device_inventory.json", "107", "(citation_sweep lines 107-119)",
     "the line range of John's removed DOUBLE_AMEN arm, labelled as John's: lineage"),
    ("citation_sweep.py", "107", "|107|", "a papyrus siglum in the cross-tradition regex, not a count"),
    ("citation_sweep.py", "118", "|118|", "a papyrus siglum in the cross-tradition regex, not a count"),
    ("_adapt_tools_rom_spec_t1.py", "107", "|107|", "the same siglum, in the spec that writes the regex"),
    ("_adapt_tools_rom_spec_t1.py", "118", "|118|", "the same siglum, in the spec that writes the regex"),
    ("_test_marks_tools_rom.py", "318", "lines 318-330", "a line range of a ported test file: lineage"),
    ("_adapt_tools_rom_spec_t3.py", "318", "lines 318-330", "a line range of a ported test file: lineage"),
    ("_adapt_tools_rom.py", "879", "(879 or 878 verses",
     "John's verse totals named as facts the adapter must not leave behind: lineage"),
    ("_adapt_tools_rom.py", "878", "(879 or 878 verses",
     "John's verse totals named as facts the adapter must not leave behind: lineage"),
    ("_adapt_tools_rom_spec_t3.py", "879", "PRED_TOTALS = {357, 437, 879, 878}",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    ("_adapt_tools_rom_spec_t3.py", "878", "PRED_TOTALS = {357, 437, 879, 878}",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    ('rom_device_inventory.json', '157', '(lines 155-157)', "a source line range in the inventory's own record, not a count (orchestrator, before install)"),
    ('citation_sweep.py', '113', '|113|', 'a papyrus siglum in the cross-tradition regex, not a count (orchestrator, before install)'),
    ('citation_sweep.py', '121', '|121|', 'a papyrus siglum in the cross-tradition regex, not a count (orchestrator, before install)'),
    ('citation_sweep.py', '122', '|122)', 'a papyrus siglum in the cross-tradition regex, not a count (orchestrator, before install)'),
    ('citation_sweep.py', '220', '|220|', 'the uncial 0220 in the cross-tradition regex, not a count (orchestrator, before install)'),
    ('_adapt_tools_rom_spec_t1.py', '113', '|113|', 'the same siglum, in the spec that writes the regex (orchestrator, before install)'),
    ('_adapt_tools_rom_spec_t1.py', '121', '|121|', 'the same siglum, in the spec that writes the regex (orchestrator, before install)'),
    ('_adapt_tools_rom_spec_t1.py', '122', '|122)', 'the same siglum, in the spec that writes the regex (orchestrator, before install)'),
    ('_adapt_tools_rom_spec_t1.py', '220', '|220|', 'the same siglum, in the spec that writes the regex (orchestrator, before install)'),
    ('_adapt_tools_rom_spec_t3.py', '136', 'PC(136)', 'a John test-line lineage citation inside a SUBS string, not a count (orchestrator, before install)'),
    ('_adapt_tools_rom_spec_t3.py', '157', 'PC(157)', 'a John test-line lineage citation inside a SUBS string, not a count (orchestrator, before install)'),
]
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
    L = (BK / "Rom_web_clean.txt").read_text(encoding="utf-8").split("\n")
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
    """Every string constant of p. In an adapter spec (_adapt_tools_rom_spec*.py) the OLD element of each SUBS
    (old, new, count) is the predecessor text the adapter removes, so it is skipped: what the spec emits is its NEW
    text, and the tool it writes is scanned on its own. The E65_EXEMPT table and the E-65 source lists (this file's)
    are the floor's own data, so their constants are skipped too; nothing else in this file is."""
    tree = ast.parse(p.read_text(encoding="utf-8"))
    skip = set()
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(t, "id", None) in ("E65_EXEMPT", "PREDECESSOR_JSON",
                                                                         "PREDECESSOR_TOOLKITS") for t in a.targets):
            skip.update(id(n) for n in ast.walk(a.value))
    if p.name.startswith("_adapt_tools_rom_spec"):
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
    """The floor's number set: predecessor integers >= 100 that are no integer of a named Romans JSON file."""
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


TOOLKIT_PINS = [  # (claim, predicate over the loaded data); every figure is formatted from the data, never typed
    ("TOOLKIT.md states the verse and chapter totals and the SBLGNT total",
     lambda d: "**%d verses / %d chapters on the WEB and RP faces; SBLGNT prints %d** (it has no %s-%s;" % (
         d["inv"]["total_verses"], len(d["inv"]["chapters"]), len(d["sbl"]), _cv(d["absent"][0]),
         _cv(d["absent"][-1])) in d["text"]),
    ("TOOLKIT.md states the offset map's flags and zones",
     lambda d: ("`identity_throughout` %s, `ref_offset_zero_throughout` %s). Its %d zones, each at offset 0: %d "
                "`absent_in_sbl` (%s) and %d `web_empty_marker` (%s)." % (
                    str(d["om"]["identity_throughout"]).lower(), str(d["om"]["ref_offset_zero_throughout"]).lower(),
                    len(d["om"]["zones"]),
                    sum(1 for z in d["om"]["zones"] if z["kind"] == "absent_in_sbl"),
                    ", ".join(_cv(z["ref"]) for z in d["om"]["zones"] if z["kind"] == "absent_in_sbl"),
                    sum(1 for z in d["om"]["zones"] if z["kind"] == "web_empty_marker"),
                    ", ".join(_cv(z["ref"]) for z in d["om"]["zones"] if z["kind"] == "web_empty_marker")))
     in d["text"]),
    ("TOOLKIT.md states the SBLGNT-absent span and the verses not in all three",
     lambda d: ("**%s-%s is absent in SBLGNT, never a disagreement.**" % (_cv(d["absent"][0]), _cv(d["absent"][-1]))
                in d["text"]) and ("verses not in all three witnesses: %d, %d of them the SBLGNT-absent verses and %d"
                                   " the empty WEB marker" % (len(d["vc"]["verses_not_in_all_three"]),
                                                              len(d["absent"]), len(d["empty"]))) in d["text"]),
    ("TOOLKIT.md states the empty WEB marker, its line and the last verse of its chapter",
     lambda d: ("**%s is no verse of the book.** The WEB extract carries the line `%s` there" % (
         _cv(d["empty"][0]), d["dev"]["web_format"]["empty_marker_line"][0]) in d["text"])
     and ("chapter %d ends at %d:%d in all three witnesses" % (
         _key(d["empty"][0])[0], _key(d["empty"][0])[0], d["last"]["rp"][_key(d["empty"][0])[0]]) in d["text"])),
    ("TOOLKIT.md states where each witness prints the doxology and ends its chapters",
     lambda d: ("WEB and RP print it at %s-%s, after %d:%d; the staged SBLGNT text prints it nowhere (its chapter %d"
                " ends at %d:%d and its chapter %d at %d:%d)" % (
                    _cv(d["absent"][0]), _cv(d["absent"][-1]), _key(d["absent"][0])[0], _key(d["absent"][0])[1] - 1,
                    _key(d["absent"][0])[0], _key(d["absent"][0])[0], d["last"]["sbl"][_key(d["absent"][0])[0]],
                    _key(d["empty"][0])[0], _key(d["empty"][0])[0], d["last"]["sbl"][_key(d["empty"][0])[0]]))
     in d["text"]),
    ("TOOLKIT.md states the RP line and token counts",
     lambda d: "`../Rom_rp.txt`, %d lines, %d whitespace tokens" % (
         len(d["rp"]), sum(len(t.split()) for t in d["rp"].values())) in d["text"]),
    ("TOOLKIT.md states the SBLGNT line and token counts",
     lambda d: "`../Rom_sbl.txt`, %d lines, %d whitespace tokens" % (
         len(d["sbl"]), sum(len(t.split()) for t in d["sbl"].values())) in d["text"]),
    ("TOOLKIT.md states the RP/SBLGNT difference count (re-derived through the skeleton)",
     lambda d: "wording differ in %d verses" % d["ndiff"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT critical-sign count (re-counted from the bytes)",
     lambda d: "%d inline critical signs over %d verses" % d["signs"] in d["text"]),
    ("TOOLKIT.md states the double-bracket count of the three witness files (re-counted from the bytes)",
     lambda d: "U+27E6 and U+27E7 occur %d times over" % d["nbrk"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT U+037E exception to NFC",
     lambda d: ("NFC except %d U+037E GREEK QUESTION MARK in %d verses" % d["q037e"] in d["text"]) if d["q037e"][0]
     else ("critical signs kept. NFC throughout" in d["text"])),
    ("TOOLKIT.md states the paragraph-start tallies",
     lambda d: "**RP paragraph starts: %d**, plus %d mid-verse" % (
         len(d["pm"]["rp_paragraph_starts"]), len(d["pm"]["rp_paragraph_midverse"])) in d["text"]
     and "**WEB paragraph starts: %d**, plus %d mid-verse entries" % (
         len(d["pm"]["web_paragraph_starts"]), len(d["pm"]["web_paragraph_midverse"])) in d["text"]),
    ("TOOLKIT.md states the SBLGNT-absent verses and the empty WEB markers",
     lambda d: "**SBLGNT-absent verses: %d** (%s); **WEB empty verse markers: %d** (%s," % (
         len(d["absent"]), ", ".join(_cv(r) for r in d["absent"]), len(d["empty"]),
         ", ".join(_cv(r) for r in d["empty"])) in d["text"]),
    ("TOOLKIT.md states the WEB footnote verses and marks",
     lambda d: "**WEB footnote verses: %d**, carrying %d `[fn]` marks; %d of the verses is the empty %s marker" % (
         len(d["pm"]["web_footnote_verses"]), d["fn"], len(d["empty"]), _cv(d["empty"][0])) in d["text"]),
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
    rp, sbl, web = _rows("Rom_rp.txt"), _rows("Rom_sbl.txt"), _web_lines()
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
    ck("the web_empty_marker zones equal pmarks web_empty_verse_markers",
       [z["ref"] for z in om["zones"] if z["kind"] == "web_empty_marker"] == empty and bool(empty))
    ck("the offset map has no other zone kind", len(om["zones"]) == len(absent) + len(empty))
    ck("the stage report declares not-identity", st["numbering"]["identity_throughout"] is False)
    ck("the device inventory's zones equal the offset map's (ref, kind, offset)",
       [(z["ref"], z["kind"], z["offset"]) for z in dev["numbering"]["zones"]]
       == [(z["ref"], z["kind"], z["offset"]) for z in om["zones"]])

    # 2. alignment and the doxology ---------------------------------------------------------------------------------
    web_keys, marker_keys, marker_lines, ch = [], [], [], 0
    for line in web:
        m = re.match(r"===== ROMANS (\d+) =====$", line)
        if m:
            ch = int(m.group(1))
        m = re.match(r"\[v\] (\d+) ", line)
        if m:
            k = "Rom.%d.%s" % (ch, m.group(1))
            if re.match(r"\[v\] \d+ \[fn\]$", line):
                marker_keys.append(k)
                marker_lines.append(line)
            else:
                web_keys.append(k)
    ck("the WEB extract's empty marker lines are exactly the pmarks web_empty_verse_markers", marker_keys == empty)
    ck("the device inventory records the same empty marker line and does not list it as a verse",
       dev["web_format"]["empty_marker_line"] == marker_lines
       and dev["totals"]["web_empty_marker"]["ref"] == empty[0]
       and dev["totals"]["web_empty_marker"]["listed_as_a_verse"] is False
       and dev["web_format"]["verse_lines"] == len(web_keys) + len(marker_keys))
    ck("the stage report records the same empty markers", st["web"]["empty_verse_markers"] == empty)
    ck("the WEB extract carries the RP verse keys in the same order", web_keys == list(rp))
    ck("SBLGNT carries the RP verse keys less the SBLGNT-absent verses, in order",
       list(sbl) == [k for k in rp if k not in set(absent)])
    ck("every SBLGNT-absent verse is printed by RP and the WEB", all(k in rp for k in absent) and bool(absent))
    ck("no witness prints an empty-marker verse", not any(k in rp or k in sbl for k in empty))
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
    ck("the verse check's verses_not_in_all_three are the absent verses and the empty markers, each as recorded",
       [x["ref"] for x in nia] == absent + empty
       and all(x["web"] and x["rp"] and not x["sbl"] for x in nia if x["ref"] in absent)
       and all(not (x["web"] or x["rp"] or x["sbl"]) and x.get("web_empty_marker") for x in nia if x["ref"] in empty))
    ck("the verse check's crosswalk flags are the empty markers",
       [x["ref"] for x in vc["crosswalk_flags"]] == empty and all(x.get("web_empty_marker") for x in vc["crosswalk_flags"]))
    dch, d0, d1 = _key(absent[0])[0], _key(absent[0])[1], _key(absent[-1])[1]
    ech, ev = _key(empty[0])
    ck("the SBLGNT-absent verses are one run that closes its chapter in RP",
       [_key(r) for r in absent] == [(dch, v) for v in range(d0, d1 + 1)] and last["rp"][dch] == d1)
    ck("SBLGNT ends the doxology chapter just before the absent run", last["sbl"][dch] == d0 - 1)
    ck("the empty marker follows the last verse of its chapter in every witness, and nothing prints at or past it",
       last["rp"][ech] == last["sbl"][ech] == per[ech] == ev - 1
       and not any(_key(k)[0] == ech and _key(k)[1] >= ev for k in list(rp) + list(sbl)))

    # 3. layers -----------------------------------------------------------------------------------------------------
    t = pm["tally"]
    for key, lst in (("rp_paragraph_starts", "rp_paragraph_starts"), ("rp_paragraph_midverse", "rp_paragraph_midverse"),
                     ("web_paragraph_starts", "web_paragraph_starts"),
                     ("web_paragraph_midverse", "web_paragraph_midverse"),
                     ("sbl_variant_site_verses", "sbl_variant_sites"),
                     ("rp_sbl_difference_verses", "rp_sbl_differences"), ("web_footnote_verses", "web_footnote_verses"),
                     ("sbl_absent_verses", "sbl_absent_verses"), ("web_empty_verse_markers", "web_empty_verse_markers")):
        ck("pmarks tally %s equals its list" % key, t[key] == len(pm[lst]))
    ck("pmarks carries no PA-alternate key (John's; no Romans meaning)",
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
    ck("no Romans witness carries a double bracket", nbrk == 0)
    ck("RP carries no critical sign, double bracket, U+037E or pilcrow",
       not any(c in SIGNS or c in BRACKETS or c in ";¶" for v in rp.values() for c in v))
    ck("the device inventory's SBLGNT-absent list equals pmarks", dev["totals"]["sbl_absent"]["verses"] == absent
       and dev["totals"]["sbl_absent"]["count"] == len(absent))
    fn = sum(line.count("[fn]") for line in web)
    q037e = (sum(v.count(";") for v in sbl.values()), sum(1 for v in sbl.values() if ";" in v))
    ck("the WEB footnote marks equal the per-verse footnote counts and the stage report",
       sum(pm["web_footnote_verses"].values()) == fn == st["web"]["fn_sites"])
    ck("every empty WEB marker is one WEB footnote verse", all(r in pm["web_footnote_verses"] for r in empty))
    ck("the device inventory's verse totals equal the bytes",
       dev["totals"]["verses"] == {"rp": len(rp), "sbl": len(sbl), "web": len(web_keys)})
    heb = sum(1 for s in list(rp.values()) + list(sbl.values()) + web for c in s if "֐" <= c <= "׿" or "יִ" <= c <= "ﭏ")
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
        if rel in AMENDED_AFTER_INVENTORY:
            used.add(rel)
            recorded, _why = AMENDED_AFTER_INVENTORY[rel]
            pre = p.with_name(p.name + ".pre_" + recorded[:12])
            ck("device-inventory input %s was amended as declared, pre-image kept" % rel,
               want_sha == recorded and pre.is_file() and _sha(pre) == recorded and _sha(p) != recorded)
        else:
            ck("device-inventory input %s equals the bytes" % rel, _sha(p) == want_sha)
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
            ck("E-65 Romans source %s is readable" % rel, rel in ABSENT_OK)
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
                    ndiff=len(diff), signs=signs, q037e=q037e, fn=fn, absent=absent, empty=empty, nbrk=nbrk, last=last)
        for claim, pred in TOOLKIT_PINS:
            ck(claim, pred(data))
        refs = set(rp)
        non_verse = {"%d:%d" % _key(r) for r in empty}       # named in TOOLKIT.md as a non-verse, by design
        bad = sorted({"%s:%s" % m.groups() for m in CV.finditer(text)
                      if "Rom.%d.%d" % tuple(map(int, m.groups())) not in refs
                      and "%d:%d" % tuple(map(int, m.groups())) not in non_verse})
        ck("every chapter:verse named in TOOLKIT.md exists or is a named non-verse%s" % (
            (" (not: %s)" % bad) if bad else ""), not bad)

    # 7. import shadow (2026-10-15: a book library once put greek_substrate/tools at sys.path[0], and its
    # citation_sweep.py replaced the book's for every importer) -----------------------------------------------------
    probe = ("import sys, pathlib\nb = list(sys.path)\nimport rom_lib\n"
             "assert sys.path == b, 'rom_lib changed sys.path'\n"
             "import citation_sweep\nprint(pathlib.Path(citation_sweep.__file__).resolve().parent)\n")
    r = subprocess.run([sys.executable, "-B", "-c", probe], cwd=HERE, capture_output=True, text=True,
                       encoding="utf-8", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1"))
    ck("importing rom_lib leaves sys.path unchanged and citation_sweep binds to this book's tools",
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
