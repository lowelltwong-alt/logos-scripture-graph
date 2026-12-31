#!/usr/bin/env python3
"""Verify the Acts Phase 0 artifacts against their bytes and one another, and the pinned factual claims in
TOOLKIT.md against those artifacts.

WHY. The toolkit is the one document every lane reads and none of them re-derives, so a wrong number in it reaches
every brief and every row as though it were established. Lineage: Romans' _toolkit_selfcheck.py (itself from John's,
and 1 Corinthians' before it), ported by lane T4 (acts_p0_toolkit_t4_a1#e1, claude-opus-5-5, grader_fallback (OW-25)).
Acts differs from Romans in its zones: Romans had two kinds (SBLGNT's missing doxology run and one trailing empty WEB
marker); Acts has nine zones of five kinds (web_empty_marker, absent_in_sbl, rp_separate_file_only,
rp_alternate_file_differs, sbl_renumbered), and its empty WEB markers stand INSIDE chapters, so a chapter's WEB verse
count is not its last verse number there. Romans' doxology checks have no Acts meaning and are replaced by the Acts
facts they stood for (where each witness prints, or does not print, each zone verse). This file:

1. asserts the faces: verse_inventory.json and the device inventory are on the WEB face, and the offset map declares
   `identity_throughout` false and `ref_offset_zero_throughout` true, with zones of exactly the five Acts kinds, each at
   offset 0, each kind equal to its pmarks list (web_empty_verse_markers, sbl_absent_verses, rp_separate_file's
   merged_verses and differing_verses, sbl_renumbered with its SBLGNT host);
2. re-derives the three-witness alignment from the bytes (the WEB extract carries RP's verse keys less RP's merged
   separate-file verse, once the empty-marker lines are set aside; SBLGNT carries RP's keys less the SBLGNT-absent and
   renumbered verses; no witness prints the none_prints verses; the per-chapter counts of verse_inventory.json and
   web_greek_verse_check.json; its divergent chapters, verses not in all three and crosswalk flags), and the
   count-is-not-a-last-verse chapters: exactly the chapters holding an empty marker, each short by its markers;
3. re-derives the pmarks tallies from their lists, the RP/SBLGNT difference list through acts_lib.skeleton (the SBLGNT
   host verse compared with RP's host + its renumbered verse), the renumbered verse's word counts, the SBLGNT
   critical-sign count and the absence of double brackets from the bytes, and the RP pilcrow verses of the stage report;
4. holds the stage report's output digests and the device inventory's input digests to the current bytes; an input
   amended after the inventory was built must be declared below, and its pre-image must exist with the recorded digest
   (E-44);
5. runs E-65's floor: no integer of three or more digits that belongs to a named predecessor source and to no named
   Acts JSON file may stand in an Acts JSON string, a Python string constant of a named Acts Python file, or
   TOOLKIT.md. It is a FLOOR, not a proof: it cannot see a number of one or two digits, a number that is also a true
   Acts figure, or a non-integer. The review lanes still owe E-65's item. In TOOLKIT.md a number escapes the floor
   only inside a span this file has first asserted equal to its own re-derivation (lane T4F2): a clause of the
   generator's write-call census (its WRITE_RX over its tool list, line by line, re-run here) inside the census
   sentence's re-derived frame, and the apostrophe count (re-counted from Acts_web_clean.txt). No other number does;
6. checks TOOLKIT.md's pinned figures and the existence of every chapter:verse it names (the verses no witness prints
   are named as non-verses and are allowed; a token written directly after another book's name is a cross-book
   reference, not an Acts verse: it is not checked and the verdict lists it). --artifacts-only skips this section, and
   the output then says the verdict covers only the artifacts. --toolkit PATH checks that file instead of the
   TOOLKIT.md beside this one;
7. proves, in a fresh interpreter started in this directory, that importing acts_lib leaves sys.path unchanged and that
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
BK = HERE.parent                                  # SP/Acts
SP = BK.parent
TK = HERE / "TOOLKIT.md"
from acts_lib import skeleton  # noqa: E402  (greek_lib's, loaded by exact path; sys.path is never changed)

# E-65 sources, by exact path relative to SP (E-19: no directory is read). Romans' own floor list is kept whole, and
# Romans' seven book-fact JSON files (the names of Romans' TOP_JSON) and Romans' toolkit are added: Romans is the
# predecessor these tools were ported from.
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
TOP_JSON = ("verse_inventory.json", "web_greek_verse_check.json", "web_greek_offset_map.json", "pmarks_Acts.json",
            "acts_device_inventory.json", "acts_stage_report.json", "strategy_plan_Acts.json")
OWN_PY = (  # relative to SP/Acts
    "_validate_strategy_acts.py",
    "tools/run_validator_suite.py", "tools/citation_sweep.py", "tools/normalize_greek_in_json.py",
    "tools/check_marks.py", "tools/check_web_quotes.py", "tools/check_refs_mirror.py", "tools/check_universals.py",
    "tools/cap_sweep.py", "tools/check_register.py", "tools/check_role_tokens.py", "tools/check_tiling.py",
    "tools/check_placeholders.py", "tools/check_brief_vs_suite.py", "tools/ngram7.py",
    "tools/_punct_boundary_sweep.py", "tools/check_atomic_isolation.py", "tools/sweep.py",
    "tools/_audit_book_token_transform.py", "tools/_test_tools_acts.py", "tools/_test_marks_tools_acts.py",
    "tools/_adapt_tools_acts.py", "tools/_adapt_tools_acts_spec.py", "tools/_adapt_tools_acts_spec_t1.py",
    "tools/_adapt_tools_acts_spec_t3.py", "tools/acts_lib.py", "tools/gen_toolkit_acts.py",
    "tools/_toolkit_selfcheck.py", "tools/_test_ngram7_mask.py", "tools/_adapt_tools_acts_spec_ngm.py",
)
AMENDED_AFTER_INVENTORY = {  # input -> (digest the device inventory recorded, where the change is recorded)
}
E65_EXEMPT = [  # (file, number, text that must surround it, reason): a floor hit that is not a book fact
    # each MEASURED by lane T4 on the mirror run (2026-12-09), with the floor reading Romans' toolkit
    ("check_register.py", "134", "tier-[134]",
     "a regex character class (tier-1, tier-3, tier-4), not a count; Romans' apostrophe count is the same digits"),
    ("_adapt_tools_acts.py", "433", "(433 or 430 verses",
     "Romans' verse totals named as facts the adapter must not leave behind: lineage"),
    ("_adapt_tools_acts.py", "430", "(433 or 430 verses",
     "Romans' verse totals named as facts the adapter must not leave behind: lineage"),
    ("_adapt_tools_acts_spec_t3.py", "433", "John 879/878, Romans 433/430)",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    ("_adapt_tools_acts_spec_t3.py", "430", "John 879/878, Romans 433/430)",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    # lane T4F (acts_p0_toolkit_t4f_a1#e1): the five hits the orchestrator MEASURED on SP (read-only run, 2026-12-09),
    # one row per (file, number); each context was located in the scanned string constant and its reason read there
    ("_test_marks_tools_acts.py", "318", "§5 lines 318-330 (t1_02)",
     "a line range of the predecessor test the vector was ported from, in the vector's label: lineage, not a book figure"),
    ("_adapt_tools_acts.py", "437", "1Cor, cor_lib, 437);",
     "1 Corinthians' verse total, in the docstring's list of foreign facts the adapter must not leave behind: lineage"),
    ("_adapt_tools_acts_spec_t3.py", "879", "John 879/878, Romans 433/430)",
     "John's verse total among the predecessor totals the emitted test asserts no string carries: lineage (the hit is"
     " the NEW side of the LINEAGE substitution; the floor skips a number followed by a comma)"),
] + [(f_, x_, ctx_, why_ + ("" if f_ == "citation_sweep.py" else ", in the CROSS regex this spec writes into citation_sweep.py"))
     for f_ in ("citation_sweep.py", "_adapt_tools_acts_spec_t1.py")
     for ctx_, why_, xs_ in (
         ("|106|107|108|109|112|113|118|119|120|121|122|127)",
          "a papyrus number in the CROSS arm's closed list of Gregory-Aland sigla (P-numbers): a manuscript name, not a"
          " book figure", ("107", "112", "113", "118", "121", "122")),
         ("|172|209|210|219|220", "an uncial number in the CROSS arm's closed list of Gregory-Aland sigla (0-numbers): a"
          " manuscript name, not a book figure", ("209", "220")),
         ("|221|233|250|260|285|290)", "an uncial number in the CROSS arm's closed list of Gregory-Aland sigla (0-numbers):"
          " a manuscript name, not a book figure", ("233",)))
     for x_ in xs_]
KINDS = ("web_empty_marker", "absent_in_sbl", "rp_separate_file_only", "rp_alternate_file_differs", "sbl_renumbered")
CODEPOINT = re.compile(r"U\+[0-9A-Fa-f]{4,6}")
SIGNS = set("⸀⸁⸂⸃⸄⸅")
BRACKETS = "⟦⟧"
Q037E = ";"
PIL = "¶"
NUM = re.compile(r"(?<![\w.:])\d{1,3}(?:,\d{3})+(?!\w)|(?<![\w.:,])\d+(?![\w:,]|\.\d)")
CV = re.compile(r"(?<![\w.:+])(\d{1,2}):(\d{1,2})(?![\w:])")
# a chapter:verse token written directly after another book's name is a cross-book reference (the plan's "Luke 24:36"),
# not an Acts verse; the verdict lists every token this skips
OTHER_BOOK = re.compile(
    r"\b(?:Genesis|Gen|Exodus|Exod|Leviticus|Numbers|Deuteronomy|Deut|Joshua|Judges|Ruth|Samuel|Kings|Chronicles|Ezra"
    r"|Nehemiah|Esther|Job|Psalms?|Ps|Proverbs|Ecclesiastes|Isaiah|Isa|Jeremiah|Jer|Lamentations|Ezekiel|Ezek|Daniel"
    r"|Dan|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Matt|Mark"
    r"|Luke|John|Romans|Rom|Corinthians|Cor|Galatians|Ephesians|Philippians|Colossians|Thessalonians|Timothy|Titus"
    r"|Philemon|Hebrews|Heb|James|Peter|Jude|Revelation|Rev)\.?\s+$")
ABSENT_OK = set()
e65_unverified = []   # lane T4F: filled in section 5 (unused exemptions, only when a predecessor source is declared unread)
# lane T4F2 (acts_p0_toolkit_t4f2_a1#e1): the generator's write-call census, re-derived here exactly as gen_toolkit_acts.py
# builds it (its WRITE_RX over its TOOL_FILES, line by line). Section 6 asserts that both constants equal the generator's
# own, read by ast and never by import (importing the generator would run it and write TOOLKIT.md).
CENSUS_TOOLS = ("run_validator_suite.py", "citation_sweep.py", "normalize_greek_in_json.py", "check_marks.py",
                "check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py", "check_register.py",
                "check_role_tokens.py", "check_tiling.py", "check_placeholders.py", "check_brief_vs_suite.py", "ngram7.py",
                "_punct_boundary_sweep.py", "check_atomic_isolation.py", "sweep.py", "_audit_book_token_transform.py",
                "_test_tools_acts.py", "_test_marks_tools_acts.py", "_adapt_tools_acts.py", "acts_lib.py",
                "_test_ngram7_mask.py", "_adapt_tools_acts_spec_ngm.py")
WRITE_RX = re.compile(r"\.write_text\(|\.write_bytes\(|\bopen\([^)\n]*['\"][wax]b?\+?['\"]|json\.dump\(|\.mkdir\("
                      r"|py_compile\.compile\(|\bshutil\.|os\.replace\(|os\.rename\(")
CENSUS_SENTENCE = ("The generator's write-call\ncensus (any `write_text`, `write_bytes`, `open(` in a write mode, `json.dump`,"
                   " `mkdir`, `py_compile.compile`, `shutil`,\n`os.replace` or `os.rename` line in %d tool files) finds write"
                   " calls in %d of them: %s; the other\n%d carry none.")
APOS_CLAUSE = ("Apostrophes and closing single quotation marks are both U+%04X (%s in all; no U+%04X)."
               )   # formatted with 0x2019, the count, 0x27; wording per review correction K1-D2 (toolkit_corrections)


def _j(p):
    return json.loads(p.read_text(encoding="utf-8"))


def _sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _key(r):
    return tuple(map(int, r.split(".")[1:]))


def _cv(r):
    return "%d:%d" % _key(r)


def _cvs(refs):
    return ", ".join(_cv(r) for r in refs)


def _bykey(refs):
    return sorted(refs, key=_key)


def _and_list(xs):
    xs = [str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def _rows(name):
    out = {}
    for line in (BK / name).read_text(encoding="utf-8").split("\n"):
        if line:
            ref, text = line.split("\t", 1)
            out[ref] = text
    return out


def _web_lines():
    L = (BK / "Acts_web_clean.txt").read_text(encoding="utf-8").split("\n")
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


def _gen_constant(tree, name):
    """A top-level constant of the generator, by ast: a literal, or the pattern of a re.compile call."""
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(t, "id", None) == name for t in a.targets):
            v = a.value
            return ast.literal_eval(v.args[0] if isinstance(v, ast.Call) else v)
    return None


def _census_mask(text):
    """lane T4F2. Returns (ok, floor_text). ok: the generator's TOOL_FILES and WRITE_RX equal this file's, and TOOLKIT.md
    carries exactly once the census sentence built from this file's re-derivation. floor_text: text with the line
    numbers removed from each census clause that equals its re-derivation, and only inside the census sentence's frame
    (its head and tail, counts included, as re-derived; each clause masked at most once). Every other number stays."""
    census = {n: [i for i, l in enumerate((HERE / n).read_text(encoding="utf-8").split("\n"), 1) if WRITE_RX.search(l)]
              for n in CENSUS_TOOLS}
    writers = sorted(n for n, v in census.items() if v)
    clauses = ["`%s` (lines %s)" % (n, ", ".join(map(str, census[n]))) for n in writers]
    gen = ast.parse((HERE / "gen_toolkit_acts.py").read_text(encoding="utf-8"))
    same = _gen_constant(gen, "TOOL_FILES") == CENSUS_TOOLS and _gen_constant(gen, "WRITE_RX") == WRITE_RX.pattern
    head, tail = (CENSUS_SENTENCE % (len(CENSUS_TOOLS), len(writers), "\0", len(CENSUS_TOOLS) - len(writers))).split("\0")
    ok = same and text.count(head + "; ".join(clauses) + tail) == 1
    a = text.find(head) + len(head) if same and text.count(head) == 1 else -1
    b = text.find(tail, a) if a >= 0 else -1
    if b < 0:
        return ok, text
    left, out = list(clauses), []
    for c in text[a:b].split("; "):
        if c in left:
            left.remove(c)
            c = c[:c.index(" (lines ")] + " (lines )"
        out.append(c)
    return ok, text[:a] + "; ".join(out) + text[b:]


def _apos_mask(text, floor_text):
    """lane T4F2. Returns (ok, floor_text). ok: Acts_web_clean.txt, re-counted from its bytes, has no ASCII apostrophe,
    and TOOLKIT.md carries its right-single-quote count in the apostrophe clause exactly once. Only then is that one
    count removed from floor_text."""
    w = (BK / "Acts_web_clean.txt").read_bytes().decode("utf-8")
    clause = APOS_CLAUSE % (0x2019, w.count("’"), 0x27)
    ok = w.count("'") == 0 and text.count(clause) == 1 and floor_text.count(clause) == 1
    return ok, (floor_text.replace(clause, APOS_CLAUSE % (0x2019, "", 0x27), 1) if ok else floor_text)


def _consts(p):
    """Every string constant of p. In an adapter spec (_adapt_tools_acts_spec*.py) the OLD element of each SUBS
    (old, new, count) is the predecessor text the adapter removes, so it is skipped: what the spec emits is its NEW
    text, and the tool it writes is scanned on its own. The E65_EXEMPT table and the E-65 source lists (this file's)
    are the floor's own data, so their constants are skipped too; nothing else in this file is."""
    tree = ast.parse(p.read_text(encoding="utf-8"))
    skip = set()
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(t, "id", None) in ("E65_EXEMPT", "PREDECESSOR_JSON",
                                                                         "PREDECESSOR_TOOLKITS") for t in a.targets):
            skip.update(id(n) for n in ast.walk(a.value))
    if p.name.startswith("_adapt_tools_acts_spec"):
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
    """The floor's number set: predecessor integers >= 100 that are no integer of a named Acts JSON file."""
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


def _zone_desc(om):
    order = list(dict.fromkeys(z["kind"] for z in om["zones"]))
    return "; ".join("%d `%s` (%s)" % (sum(1 for z in om["zones"] if z["kind"] == k), k,
                                       _cvs([z["ref"] for z in om["zones"] if z["kind"] == k])) for k in order)


def _q_status(t):
    """The NFC-exception phrase TOOLKIT.md writes for one witness, from its bytes (the generator's q_status)."""
    parts = []
    for a, name in ((Q037E, "U+037E GREEK QUESTION MARK"), ("·", "U+0387 GREEK ANO TELEIA")):
        vv = _bykey(k for k, v in t.items() if a in v)
        n = sum(v.count(a) for v in t.values())
        if n:
            parts.append("%d %s in %d verse%s (%s)" % (n, name, len(vv), "" if len(vv) == 1 else "s", _cvs(vv)))
    return ("NFC except " + " and ".join(parts) + ", kept byte-faithfully: NFC would rewrite each") if parts \
        else "NFC throughout"


def _renum_text(d):
    (r, e), = d["pm"]["sbl_renumbered"].items()
    h = e["sbl_ref"]
    eq = skeleton(d["rp"][h] + " " + d["rp"][r]) == skeleton(d["sbl"][h])
    return ("**%s is printed by SBLGNT at the end of its %s**" % (_cv(r), _cv(h)) in d["text"]
            and "RP %s has %d words, SBLGNT %s %d and RP %s %d" % (
                _cv(r), len(d["rp"][r].split()), _cv(h), len(d["sbl"][h].split()), _cv(h), len(d["rp"][h].split()))
            in d["text"]
            and "RP %s + %s %s SBLGNT %s there" % (_cv(h), _cv(r), "equals" if eq else "does not equal", _cv(h))
            in d["text"])


TOOLKIT_PINS = [  # (claim, predicate over the loaded data); every figure is formatted from the data, never typed
    ("TOOLKIT.md states the WEB verse and chapter totals and the RP and SBLGNT totals",
     lambda d: "**%d verses / %d chapters on the WEB face; RP prints %d and SBLGNT %d** (RP adds %s, from its separate"
               " file; SBLGNT has no %s;" % (
                   d["inv"]["total_verses"], len(d["inv"]["chapters"]), len(d["rp"]), len(d["sbl"]),
                   _cvs(d["merged"]), _and_list([_cv(r) for r in _bykey(set(d["absent"]) | set(d["renum"]))]))
     in d["text"]),
    ("TOOLKIT.md states the offset map's flags and every zone by kind",
     lambda d: ("`identity_throughout` %s, `ref_offset_zero_throughout` %s). Its %d zones, of %d kinds, each at offset"
                " 0: %s. They part the faces at %d verses (%s)." % (
                    str(d["om"]["identity_throughout"]).lower(), str(d["om"]["ref_offset_zero_throughout"]).lower(),
                    len(d["om"]["zones"]), len({z["kind"] for z in d["om"]["zones"]}), _zone_desc(d["om"]),
                    len({z["ref"] for z in d["om"]["zones"]}), _cvs(_bykey({z["ref"] for z in d["om"]["zones"]}))))
     in d["text"]),
    ("TOOLKIT.md quotes the offset map's obligation on consumers verbatim",
     lambda d: 'verbatim: "%s"' % d["om"]["obligation_on_consumers"] in d["text"]),
    ("TOOLKIT.md states the verses no witness prints and their WEB marker lines",
     lambda d: "**%s are no verses of the book.** The WEB extract carries a line `[v] N [fn]` at each (%s)" % (
         " and ".join(_cv(r) for r in d["none_p"]),
         "; ".join("`%s` at %s" % (d["mlines"][r], _cv(r)) for r in d["none_p"])) in d["text"]),
    ("TOOLKIT.md states RP's separate-file verse, its file and its WEB marker line",
     lambda d: "**%s: WEB prints an empty marker, RP prints it only from its separate file `%s`, and SBLGNT prints"
               " nothing.** The WEB line there is `%s`." % (_cvs(d["merged"]), d["rfile"], d["mlines"][d["merged"][0]])
     in d["text"]),
    ("TOOLKIT.md states the verses RP's separate file prints differently, and the tally",
     lambda d: "**%s: RP's separate file prints its own text of them**" % " and ".join(_cv(r) for r in d["differs"])
     in d["text"] and "`rp_separate_differs` %d in the tally" % d["pm"]["tally"]["rp_separate_differs"] in d["text"]),
    ("TOOLKIT.md states SBLGNT's renumbering, its word counts and its skeleton comparison (re-derived from the bytes)",
     _renum_text),
    ("TOOLKIT.md states the verses absent in SBLGNT only",
     lambda d: "**%s is absent in SBLGNT, never a disagreement.**" % _cvs([r for r in d["absent"]
                                                                          if r not in set(d["merged"])]) in d["text"]),
    ("TOOLKIT.md states the chapters whose WEB count is not the last verse (re-derived from the bytes)",
     lambda d: "In chapters %s the WEB count is less than the last verse number (%s)" % (
         _and_list(d["cnl"]), "; ".join("%d: %d verses, last verse %d" % (c, d["chap"][c], d["lv"][c])
                                        for c in d["cnl"])) in d["text"]),
    ("TOOLKIT.md states the divergent chapters and the verses not in all three",
     lambda d: "**Divergent chapters (counts differ between witnesses): %s; verses not in all three witnesses: %d (%s)**"
               % (d["vc"]["divergent_chapters"], len(d["vc"]["verses_not_in_all_three"]),
                  _cvs([x["ref"] for x in d["vc"]["verses_not_in_all_three"]])) in d["text"]),
    ("TOOLKIT.md states the RP line and token counts",
     lambda d: "`../Acts_rp.txt`, %d lines, %d whitespace tokens" % (
         len(d["rp"]), sum(len(t.split()) for t in d["rp"].values())) in d["text"]),
    ("TOOLKIT.md states the SBLGNT line and token counts",
     lambda d: "`../Acts_sbl.txt`, %d lines, %d whitespace tokens" % (
         len(d["sbl"]), sum(len(t.split()) for t in d["sbl"].values())) in d["text"]),
    ("TOOLKIT.md states the RP/SBLGNT difference count (re-derived through the skeleton)",
     lambda d: "wording differ in %d verses" % d["ndiff"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT critical-sign count (re-counted from the bytes)",
     lambda d: "%d inline critical signs over %d verses" % d["signs"] in d["text"]),
    ("TOOLKIT.md states the double-bracket count of the three witness files (re-counted from the bytes)",
     lambda d: "U+27E6 and U+27E7 occur %d times over" % d["nbrk"] in d["text"]),
    ("TOOLKIT.md states each witness's exceptions to NFC (U+037E, U+0387), re-counted from the bytes",
     lambda d: "RP is %s; it carries U+003B SEMICOLON %d times and no U+037E." % (
         _q_status(d["rp"]), sum(v.count(";") for v in d["rp"].values())) in d["text"]
     and "critical signs kept, %s |" % _q_status(d["sbl"]) in d["text"]
     and "it carries U+003B SEMICOLON %d times and no U+037E." % sum(v.count(";") for v in d["sbl"].values())
     in d["text"]
     and not any(Q037E in v for v in list(d["rp"].values()) + list(d["sbl"].values()))),
    ("TOOLKIT.md states the paragraph-start tallies",
     lambda d: "**RP paragraph starts: %d**, plus %d mid-verse" % (
         len(d["pm"]["rp_paragraph_starts"]), len(d["pm"]["rp_paragraph_midverse"])) in d["text"]
     and "**WEB paragraph starts: %d**, plus %d mid-verse entries" % (
         len(d["pm"]["web_paragraph_starts"]), len(d["pm"]["web_paragraph_midverse"])) in d["text"]),
    ("TOOLKIT.md states the WEB paragraph start keyed at an empty marker",
     lambda d: "One WEB start is keyed at the empty marker %s" % _cvs(
         [r for r in d["pm"]["web_paragraph_starts"] if r in set(d["empty"])]) in d["text"]),
    ("TOOLKIT.md states every numbering-exception list of pmarks",
     lambda d: ("**WEB empty verse markers: %d** (%s, `web_empty_verse_markers`); **printed by no witness: %d** (%s,"
                " `none_prints_verses`); **SBLGNT-absent verses: %d** (%s); **SBLGNT-renumbered: %d** (%s, in SBLGNT's"
                " %s); **RP separate-file verses: %d merged** (%s) **and %d differing** (%s)." % (
                    len(d["empty"]), _cvs(d["empty"]), len(d["none_p"]), _cvs(d["none_p"]), len(d["absent"]),
                    _cvs(d["absent"]), len(d["renum"]), _cvs(list(d["renum"])),
                    _cvs([e["sbl_ref"] for e in d["renum"].values()]), len(d["merged"]), _cvs(d["merged"]),
                    len(d["differs"]), _cvs(d["differs"]))) in d["text"]),
    ("TOOLKIT.md states the WEB footnote verses and marks",
     lambda d: "**WEB footnote verses: %d**, carrying %d `[fn]` marks; %d of the verses are the empty markers (%s), so"
               " %d are" % (len(d["pm"]["web_footnote_verses"]), d["fn"], len(d["empty"]), _cvs(d["empty"]),
                            len([r for r in d["pm"]["web_footnote_verses"] if r not in set(d["empty"])]))
     in d["text"]),
    ("TOOLKIT.md states the formula keys and families",
     lambda d: "**%d formula keys in %d families**" % (len(d["dev"]["formulae"]), len(_families(d["dev"])))
     in d["text"]),
    ("TOOLKIT.md states the device inventory's self-assertions",
     lambda d: "%d self-assertions are all recorded as holding" % len(d["dev"]["self_assertions"]) in d["text"]
     and all(x.get("result") is True for x in d["dev"]["self_assertions"])),
    ("TOOLKIT.md carries every how-to-use line of the device inventory verbatim",
     lambda d: all("- " + h in d["text"] for h in d["dev"]["how_these_are_used"])),
    ("TOOLKIT.md states the WEB extract line count, its `[v] N` line count and its empty markers",
     lambda d: "WEB extract, %d lines" % len(d["web"]) in d["text"]
     and "%d `[v] N` lines (one per verse, plus the %d empty markers" % (
         d["dev"]["web_format"]["verse_lines"] + len(d["empty"]), len(d["empty"])) in d["text"]),
    ("TOOLKIT.md states the offset map's zone and kind counts in the data-file table",
     lambda d: "the crosswalk: %d zones of %d kinds, all at offset 0" % (
         len(d["om"]["zones"]), len({z["kind"] for z in d["om"]["zones"]})) in d["text"]),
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
     lambda d: not [t for t in NUM.findall(d["floor_text"]) if int(t.replace(",", "")) in d["want"]]),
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
    rp, sbl, web = _rows("Acts_rp.txt"), _rows("Acts_sbl.txt"), _web_lines()
    empty, none_p, absent = pm["web_empty_verse_markers"], pm["none_prints_verses"], pm["sbl_absent_verses"]
    rsf = pm["rp_separate_file"]
    merged, differs, rfile = rsf["merged_verses"], rsf["differing_verses"], rsf["file"]
    renum = pm["sbl_renumbered"]

    # 1. faces and zones ---------------------------------------------------------------------------------------------
    ck("verse_inventory.json is on the WEB face", inv["numbering_face"] == "WEB")
    ck("the device inventory is on the WEB face", dev["numbering_face"] == "WEB")
    ck("the offset map declares not-identity with every offset zero",
       om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True)
    ck("every offset-map zone is at offset 0", all(z["offset"] == 0 for z in om["zones"]))
    zref = {}
    for z in om["zones"]:
        zref.setdefault(z["kind"], []).append(z["ref"])
    ck("the offset map's zone kinds are exactly the five Acts kinds", set(zref) == set(KINDS))
    ck("the web_empty_marker zones equal pmarks web_empty_verse_markers", zref.get("web_empty_marker") == empty and bool(empty))
    ck("the absent_in_sbl zones equal pmarks sbl_absent_verses", zref.get("absent_in_sbl") == absent and bool(absent))
    ck("the rp_separate_file_only zones equal pmarks rp_separate_file.merged_verses",
       zref.get("rp_separate_file_only") == merged and bool(merged))
    ck("the rp_alternate_file_differs zones equal pmarks rp_separate_file.differing_verses",
       zref.get("rp_alternate_file_differs") == differs and bool(differs))
    ck("the sbl_renumbered zones equal pmarks sbl_renumbered, with the same SBLGNT host",
       zref.get("sbl_renumbered") == list(renum) and bool(renum)
       and all(z["sbl_ref"] == renum[z["ref"]]["sbl_ref"] for z in om["zones"] if z["kind"] == "sbl_renumbered"))
    ck("the separate-file zones name pmarks' separate file",
       all(z.get("file") == rfile for z in om["zones"] if z["kind"] in ("rp_separate_file_only", "rp_alternate_file_differs")))
    ck("the stage report declares not-identity", st["numbering"]["identity_throughout"] is False)
    ck("the device inventory's zones equal the offset map's (ref, kind, offset)",
       [(z["ref"], z["kind"], z["offset"]) for z in dev["numbering"]["zones"]]
       == [(z["ref"], z["kind"], z["offset"]) for z in om["zones"]])
    ck("the device inventory's zone totals equal the offset map's zones",
       {k: (v["count"], v["verses"]) for k, v in dev["totals"]["zones"].items()} == {k: (len(v), v) for k, v in zref.items()})
    ck("the device inventory's printed_by_none equals pmarks none_prints_verses", dev["totals"]["printed_by_none"] == none_p)
    ck("the stage report names RP's separate file", st["sources"]["rp_separate_csv"]["path"].endswith("/" + rfile))

    # 2. alignment and the count-is-not-a-last-verse chapters -------------------------------------------------------
    web_keys, marker_keys, marker_lines, ch = [], [], [], 0
    for line in web:
        m = re.match(r"===== ACTS (\d+) =====$", line)
        if m:
            ch = int(m.group(1))
        m = re.match(r"\[v\] (\d+) ", line)
        if m:
            k = "Acts.%d.%s" % (ch, m.group(1))
            if re.match(r"\[v\] \d+ \[fn\]$", line):
                marker_keys.append(k)
                marker_lines.append(line)
            else:
                web_keys.append(k)
    mlines = dict(zip(marker_keys, marker_lines))
    ck("the WEB extract's empty marker lines are exactly the pmarks web_empty_verse_markers", marker_keys == empty)
    ck("the device inventory records the same empty marker lines and counts no marker as a verse line",
       dev["web_format"]["empty_marker_lines"] == [{"verse": k, "line": l} for k, l in zip(marker_keys, marker_lines)]
       and dev["web_format"]["verse_lines"] == len(web_keys))
    ck("the stage report records the same empty markers", st["web"]["empty_verse_markers"] == empty)
    rp_set, sbl_set, web_set = set(rp), set(sbl), set(web_keys)
    ck("the WEB extract carries the RP verse keys less RP's merged separate-file verses, in order",
       web_keys == [k for k in rp if k not in set(merged)])
    ck("SBLGNT carries the RP verse keys less the SBLGNT-absent and renumbered verses, in order",
       list(sbl) == [k for k in rp if k not in set(absent) and k not in renum])
    ck("no witness prints a none_prints verse, and they are the empty markers RP does not print",
       none_p == [r for r in empty if r not in rp_set] and not (set(none_p) & (rp_set | sbl_set | web_set)))
    ck("each merged separate-file verse is an RP verse, an empty WEB marker and no SBLGNT verse",
       all(r in rp_set and r in set(empty) and r not in sbl_set and r not in web_set for r in merged))
    ck("every SBLGNT-absent verse is printed by RP", all(r in rp_set and r not in sbl_set for r in absent))
    ck("every renumbered verse is printed by WEB and RP, not by SBLGNT, and its SBLGNT host is an SBLGNT verse",
       all(r in rp_set and r in web_set and r not in sbl_set and e["sbl_ref"] in sbl_set for r, e in renum.items()))
    ck("every differing separate-file verse is printed by all three",
       all(r in rp_set and r in web_set and r in sbl_set for r in differs))
    per = {"web": Counter(_key(k)[0] for k in web_keys), "rp": Counter(_key(k)[0] for k in rp),
           "sbl": Counter(_key(k)[0] for k in sbl)}
    chap = {int(c): n for c, n in inv["chapters"].items()}
    ck("verse_inventory.json per-chapter counts equal the WEB bytes",
       chap == dict(per["web"]) and inv["total_verses"] == len(web_keys))
    ck("web_greek_verse_check.json per-chapter counts equal the bytes",
       all(v == {w: per[w][int(c)] for w in ("web", "rp", "sbl")} for c, v in vc["per_chapter"].items())
       and len(vc["per_chapter"]) == len(per["rp"]))
    ck("the offset map's per-chapter counts equal the verse check's", om["per_chapter"] == vc["per_chapter"])
    divergent = sorted(c for c in per["rp"] if len({per["web"][c], per["rp"][c], per["sbl"][c]}) > 1)
    ck("the verse check's divergent chapters equal the bytes'",
       vc["divergent_chapters"] == divergent == st["numbering"]["divergent_chapters"])
    nia = vc["verses_not_in_all_three"]
    ck("the verse check's verses_not_in_all_three are the zone verses some witness lacks, each as printed",
       [x["ref"] for x in nia] == _bykey(set(empty) | set(absent) | set(renum)) == st["numbering"]["verses_not_in_all_three"]
       and all((x["web"], x["rp"], x["sbl"]) == (x["ref"] in web_set, x["ref"] in rp_set, x["ref"] in sbl_set)
               for x in nia))
    ck("the verse check's crosswalk flags are the empty markers and the differing separate-file verses",
       [x["ref"] for x in vc["crosswalk_flags"]] == _bykey(set(empty) | set(differs))
       and st["numbering"]["crosswalk_flags"] == vc["crosswalk_flags"])
    lv = {c: max(_key(k)[1] for k in web_keys if _key(k)[0] == c) for c in chap}
    emp_ch = Counter(_key(r)[0] for r in empty)
    cnl = [c for c in sorted(chap) if chap[c] != lv[c]]
    ck("the chapters whose WEB count is not the last verse are exactly those holding an empty marker, each short by"
       " its markers", cnl == sorted(emp_ch) and all(lv[c] - chap[c] == emp_ch[c] for c in cnl))
    ck("every empty marker stands inside its chapter", all(_key(r)[1] < lv[_key(r)[0]] for r in empty))
    ck("the device inventory's verse totals equal the bytes",
       dev["totals"]["verses"] == {"rp": len(rp), "sbl": len(sbl), "web": len(web_keys)})
    ck("the stage report's verse totals equal the bytes",
       (st["web"]["total_verses"], st["rp"]["total_verses"], st["sbl"]["total_verses"]) == (len(web_keys), len(rp), len(sbl)))

    # 3. layers -----------------------------------------------------------------------------------------------------
    t = pm["tally"]
    tally = (("rp_paragraph_starts", pm["rp_paragraph_starts"]), ("rp_paragraph_midverse", pm["rp_paragraph_midverse"]),
             ("web_paragraph_starts", pm["web_paragraph_starts"]), ("web_paragraph_midverse", pm["web_paragraph_midverse"]),
             ("sbl_variant_site_verses", pm["sbl_variant_sites"]), ("rp_sbl_difference_verses", pm["rp_sbl_differences"]),
             ("web_footnote_verses", pm["web_footnote_verses"]), ("web_empty_verse_markers", empty),
             ("none_prints_verses", none_p), ("sbl_absent_verses", absent), ("sbl_renumbered_verses", renum),
             ("rp_separate_differs", differs))
    for key, lst in tally:
        ck("pmarks tally %s equals its list" % key, t.get(key) == len(lst))
    ck("pmarks tally carries no key beyond its lists and the agreement count",
       set(t) == {k for k, _ in tally} | {"rp_and_web_agree_on_start"})
    ck("pmarks carries no PA-alternate or doxology key (John's and Romans'; no Acts meaning)",
       not any(k in pm for k in ("rp_pa_alternate_verses", "rp_pa_alternate_note", "doxology_note")))
    ck("pmarks rp_and_web_agree_on_start equals the overlap",
       t["rp_and_web_agree_on_start"] == len(set(pm["rp_paragraph_starts"]) & set(pm["web_paragraph_starts"])))
    ck("the stage report's RP pilcrow verses equal the pmarks starts and mid-verse marks",
       set(st["rp"]["pilcrow_verses"]) == set(pm["rp_paragraph_starts"]) | set(pm["rp_paragraph_midverse"]))
    hosts = {e["sbl_ref"]: r for r, e in renum.items()}
    diff = _bykey(k for k in sbl if skeleton(rp[k] + " " + rp[hosts[k]] if k in hosts else rp[k]) != skeleton(sbl[k]))
    ck("rp_sbl_differences equals the skeleton re-derivation, the SBLGNT host compared with RP host + moved (%d)"
       % len(diff), _bykey(pm["rp_sbl_differences"]) == diff)
    ck("the device inventory's differing-verse count equals it", dev["totals"]["rp_sbl_differing_verses"] == len(diff))
    ck("pmarks sbl_renumbered word counts and skeleton flag equal the bytes",
       all((len(rp[r].split()), len(sbl[e["sbl_ref"]].split()), len(rp[e["sbl_ref"]].split()),
            skeleton(rp[e["sbl_ref"]] + " " + rp[r]) == skeleton(sbl[e["sbl_ref"]]))
           == (e["rp_moved_words"], e["sbl_host_words"], e["rp_host_words"],
               e["sbl_host_equals_rp_host_plus_moved_at_skeleton"]) for r, e in renum.items()))
    ck("SBLGNT's host verse ends with the renumbered verse's words at the skeleton",
       all(" ".join(skeleton(sbl[e["sbl_ref"]]).split()).endswith(" ".join(skeleton(rp[r]).split()))
           for r, e in renum.items()))
    sign_v = {k for k, v in sbl.items() if SIGNS & set(v)}
    signs = (sum(1 for v in sbl.values() for c in v if c in SIGNS), len(sign_v))
    ck("the device inventory's critical-sign count equals the bytes %s" % (signs,),
       (dev["totals"]["sbl_critical_signs"]["signs"], dev["totals"]["sbl_critical_signs"]["verses"]) == signs)
    ck("the SBLGNT variant-site verses equal the signed verses", set(pm["sbl_variant_sites"]) == sign_v)
    ck("the stage report's signed-verse count equals the bytes",
       st["sbl"]["apparatus_sigla_MEASURED"]["verses_carrying_any"] == len(sign_v))
    nbrk = sum(s.count(c) for s in list(rp.values()) + list(sbl.values()) + web for c in BRACKETS)
    ck("no Acts witness carries a double bracket", nbrk == 0)
    ck("RP carries no critical sign, double bracket, U+037E or pilcrow",
       not any(c in SIGNS or c in BRACKETS or c in (Q037E + PIL) for v in rp.values() for c in v))
    fn = sum(line.count("[fn]") for line in web)
    q037e = (sum(v.count(Q037E) for v in sbl.values()), sum(1 for v in sbl.values() if Q037E in v))
    ck("the WEB footnote marks equal the per-verse footnote counts and the stage report",
       sum(pm["web_footnote_verses"].values()) == fn == st["web"]["fn_sites"])
    ck("every empty WEB marker is one WEB footnote verse", all(r in pm["web_footnote_verses"] for r in empty))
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
    exempt_used, exempt_stands = set(), set()

    def floor_hits(name, strings):
        hits = set()
        for i, e in enumerate(E65_EXEMPT):   # lane T4F: does the exempted number still stand inside its context?
            if e[0] == name and any(e[2] in v and e[1] in NUM.findall(v) for v in strings):
                exempt_stands.add(i)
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
            ck("E-65 Acts source %s is readable" % rel, rel in ABSENT_OK)
            continue
        ck("%s emits no predecessor-only number%s" % (p.name, (" (has %s)" % hits) if hits else ""), not hits)
    # lane T4F: an exemption must stand in its file in every run. Whether its number is still a predecessor fact can be
    # known only when every named predecessor source was read; a run that declares one unread (--absent-ok) lists its
    # unused exemptions under e65_exempt_unverified instead of failing them. The SP run declares none: strict there.
    unstood = ["%s %s" % E65_EXEMPT[i][:2] for i in range(len(E65_EXEMPT)) if i not in exempt_stands]
    ck("every E-65 exemption still stands in its file%s" % ((" (not: %s)" % unstood) if unstood else ""), not unstood)
    pred_unread = [r for r in PREDECESSOR_JSON + PREDECESSOR_TOOLKITS if r in ABSENT_OK]
    unused = ["%s %s" % E65_EXEMPT[i][:2] for i in range(len(E65_EXEMPT)) if i not in exempt_used]
    e65_unverified[:] = unused if pred_unread else []
    ck("every E-65 exemption is still used%s" % (
        (" (%d unverifiable: %d predecessor sources declared unread)" % (len(unused), len(pred_unread))) if unused and
        pred_unread else (" (not: %s)" % unused) if unused else ""), not unused or bool(pred_unread))

    # 6. TOOLKIT.md claims ------------------------------------------------------------------------------------------
    cross_book = []
    if not artifacts_only:
        try:
            text = tk.read_text(encoding="utf-8")
            ck("TOOLKIT.md is readable", True)
        except OSError:
            text = ""
            ck("TOOLKIT.md is readable", False)
        ck("TOOLKIT.md has no CR byte (E-73)", "\r" not in text)
        ck("TOOLKIT.md pins at least one claim", bool(TOOLKIT_PINS))
        # lane T4F2: the floor reads floor_text, in which a number is masked only inside a span asserted just here
        try:
            census_ok, floor_text = _census_mask(text)
        except (OSError, ValueError, SyntaxError, IndexError, AttributeError):
            census_ok, floor_text = False, text
        ck("TOOLKIT.md's write-call census equals this file's re-derivation (the generator's WRITE_RX over its tool"
           " list, line by line)", census_ok)
        try:
            apos_ok, floor_text = _apos_mask(text, floor_text)
        except (OSError, ValueError):
            apos_ok = False
        ck("TOOLKIT.md's apostrophe clause equals the re-count of Acts_web_clean.txt", apos_ok)
        data = dict(inv=inv, vc=vc, om=om, pm=pm, dev=dev, plan=plan, rp=rp, sbl=sbl, web=web, text=text, want=want,
                    floor_text=floor_text,
                    ndiff=len(diff), signs=signs, q037e=q037e, fn=fn, empty=empty, none_p=none_p, absent=absent,
                    merged=merged, differs=differs, rfile=rfile, renum=renum, nbrk=nbrk, mlines=mlines, cnl=cnl,
                    chap=chap, lv=lv)
        for claim, pred in TOOLKIT_PINS:
            try:
                ok = pred(data)
            except (KeyError, IndexError, ValueError, TypeError):
                ok = False
            ck(claim, ok)
        refs = set(rp)
        non_verse = {"%d:%d" % _key(r) for r in none_p}       # named in TOOLKIT.md as non-verses, by design
        bad = set()
        for m in CV.finditer(text):
            tok = "%s:%s" % m.groups()
            if OTHER_BOOK.search(text[max(0, m.start() - 24):m.start()]):
                cross_book.append(text[max(0, m.start() - 12):m.end()].split("\n")[-1])
                continue
            if "Acts.%d.%d" % tuple(map(int, m.groups())) not in refs and "%d:%d" % tuple(map(int, m.groups())) not in non_verse:
                bad.add(tok)
        bad = sorted(bad)
        ck("every chapter:verse named in TOOLKIT.md exists or is a named non-verse%s" % (
            (" (not: %s)" % bad) if bad else ""), not bad)

    # 7. import shadow (2026-10-15: a book library once put greek_substrate/tools at sys.path[0], and its
    # citation_sweep.py replaced the book's for every importer) -----------------------------------------------------
    probe = ("import sys, pathlib\nb = list(sys.path)\nimport acts_lib\n"
             "assert sys.path == b, 'acts_lib changed sys.path'\n"
             "import citation_sweep\nprint(pathlib.Path(citation_sweep.__file__).resolve().parent)\n")
    r = subprocess.run([sys.executable, "-B", "-c", probe], cwd=HERE, capture_output=True, text=True,
                       encoding="utf-8", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1"))
    ck("importing acts_lib leaves sys.path unchanged and citation_sweep binds to this book's tools",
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
                      "cross_book_cv_skipped": cross_book,
                      "declared": {"amended_after_inventory": len(AMENDED_AFTER_INVENTORY), "e65_exempt": len(E65_EXEMPT)},
                      "e65_exempt_unverified": e65_unverified,
                      "verdict": "GREEN" if not failed else "RED"}, ensure_ascii=False, indent=1))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
