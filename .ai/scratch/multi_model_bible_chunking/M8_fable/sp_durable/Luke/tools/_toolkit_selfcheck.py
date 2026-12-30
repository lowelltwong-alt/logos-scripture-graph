#!/usr/bin/env python3
"""Verify the Luke Phase 0 artifacts against their bytes and one another, and the pinned factual claims in
TOOLKIT.md against those artifacts.

WHY. The toolkit is the one document every lane reads and none of them re-derives, so a wrong number in it reaches
every brief and every row as though it were established. Lineage: Romans' _toolkit_selfcheck.py (itself from John's
and 1 Corinthians'), ported by lane T4 (luke_p0_toolkit_t4_a1#e1, claude-opus-5-5, grader_fallback (OW-25)). Luke
differs from Romans in its zones: SBLGNT prints no 23:17 (WEB and RP print it, inside chapter 23), and the WEB prints an
empty, footnote-only marker at 17:36 that is no verse of any witness and sits INSIDE chapter 17, so that chapter's
verse count is one less than its last verse number. Romans' doxology checks have no Luke meaning and are replaced by
the Luke facts they stood for. This file:

1. asserts the faces: verse_inventory.json, the device inventory and the plan are on the WEB face, and the offset map
   declares `identity_throughout` false and `ref_offset_zero_throughout` true, with exactly one zone per SBLGNT-absent
   verse (absent_in_sbl) and per empty WEB marker (web_empty_marker), each at offset 0, and no other kind; the device
   inventory records the same zones (compared as sets: the two files list them in different orders);
2. re-derives the three-witness alignment from the bytes (RP and the WEB extract carry the same verse keys once the
   empty marker line is set aside; SBLGNT carries them less the SBLGNT-absent verse; the per-chapter counts of
   verse_inventory.json and web_greek_verse_check.json; its divergent chapters, verses not in all three and crosswalk
   flags), luke_lib's explicit verse sets, chapter 17's count against its last verse number, and 23:17's neighbours;
3. re-derives the pmarks tallies from their lists, the RP/SBLGNT difference list through luke_lib.skeleton, the SBLGNT
   critical signs, square brackets and double brackets from the bytes, the RP pilcrow totals, the WEB line classes
   the device inventory records, and the ngram7 masking of the inventory's two attribution lines;
4. holds the stage report's output digests and the device inventory's input digests to the current bytes; an input
   amended after the inventory was built must be declared below, and its pre-image must exist with the recorded digest
   (E-44);
5. runs E-65's floor: no integer of three or more digits that belongs to a named predecessor source and to no named
   Luke JSON file may stand in a Luke JSON string, a Python string constant of a named Luke Python file, or
   TOOLKIT.md. It is a FLOOR, not a proof: it cannot see a number of one or two digits, a number that is also a true
   Luke figure, or a non-integer. The review lanes still owe E-65's item;
6. checks TOOLKIT.md's pinned figures and the existence of every chapter:verse it names (the empty WEB marker is named
   as a non-verse and is allowed). --artifacts-only skips this section, and the output then says the verdict covers
   only the artifacts. --toolkit PATH checks that file instead of TOOLKIT.md in the book's tools directory; a
   TOOLKIT.md declared with --absent-ok TOOLKIT.md that cannot be read skips this section the same way, and the
   verdict lists the declaration;
7. proves, in a fresh interpreter started in the book's tools directory, that importing luke_lib leaves sys.path
   unchanged and that citation_sweep then binds to this book's file, and that no named tool puts greek_substrate on
   sys.path.

PATHS. The book directory is this file's parent's parent (SP/Luke when installed in SP/Luke/tools), unless
`--book-dir DIR` names another; SP is its parent. `--pred-sp DIR` reads the E-65 predecessor sources under DIR instead
of SP (a staging mirror holds no predecessor book). Both are printed in the verdict.

E-19: this file lists no directory and globs nothing. Every file it reads is named below by exact path. A named file
that cannot be read is a failed check, unless the run passes `--absent-ok NAME` (NAME as written in the lists below,
an output name of the stage report, or TOOLKIT.md); every such declaration is printed in the verdict under
`declared_unread`.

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
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

HERE = Path(__file__).resolve().parent
CFG = {"BK": HERE.parent, "SP": HERE.parent.parent, "PRED_SP": HERE.parent.parent}

# E-65 sources, by exact path relative to SP (E-19: no directory is read). Romans' own list (John, Daniel, Ezekiel and
# 1 Corinthians, by the seven book-fact roles), extended by Romans' seven top-level JSON files (Romans' selfcheck
# TOP_JSON, by exact name): Luke's tools were ported from Romans', so Romans is the nearest predecessor.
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
    "Rom/verse_inventory.json", "Rom/web_greek_verse_check.json", "Rom/web_greek_offset_map.json",
    "Rom/pmarks_Rom.json", "Rom/rom_device_inventory.json", "Rom/rom_stage_report.json", "Rom/strategy_plan_Rom.json",
)
# predecessor toolkits: only their GENERATED sections (from "## Book facts" up to "## Staged tools") are read, because
# those sections hold the book's computed figures and nothing else
PREDECESSOR_TOOLKITS = ("Rom/tools/TOOLKIT.md", "John/tools/TOOLKIT.md")
TOP_JSON = ("verse_inventory.json", "web_greek_verse_check.json", "web_greek_offset_map.json", "pmarks_Luke.json",
            "luke_device_inventory.json", "luke_stage_report.json", "strategy_plan_Luke.json")
OWN_PY = (  # relative to SP/Luke: every installed Luke tool and spec, the adapter the specs drive, and this pair
    "_validate_strategy_luke.py",
    "tools/run_validator_suite.py", "tools/citation_sweep.py", "tools/normalize_greek_in_json.py",
    "tools/check_marks.py", "tools/check_web_quotes.py", "tools/check_refs_mirror.py", "tools/check_universals.py",
    "tools/cap_sweep.py", "tools/check_register.py", "tools/check_role_tokens.py", "tools/check_tiling.py",
    "tools/check_placeholders.py", "tools/check_brief_vs_suite.py", "tools/ngram7.py",
    "tools/_punct_boundary_sweep.py", "tools/check_atomic_isolation.py", "tools/sweep.py",
    "tools/_audit_book_token_transform.py", "tools/_test_tools_luke.py", "tools/_test_marks_tools_luke.py",
    "tools/_test_ngram7_mask_luke.py", "tools/_test_ngram7_tags_luke.py", "tools/_adapt_tools_luke.py", "tools/_adapt_tools_luke_spec.py",
    "tools/_adapt_tools_luke_spec_t1.py", "tools/_adapt_tools_luke_spec_t3.py", "tools/_adapt_tools_luke_spec_mask.py",
    "tools/luke_lib.py", "tools/gen_toolkit_luke.py", "tools/_toolkit_selfcheck.py",
)
AMENDED_AFTER_INVENTORY = {  # input -> (digest the device inventory recorded, where the change is recorded)
    "tools/luke_lib.py": ("192a8a08225c7e753a6f187cc3bf493cc352d4f07ae89318734d075d56e8a2b9",
                          "the orchestrator's norm_english footnote fix (T1 finding at Luke 12:6), applied in three pinned steps after the inventory was built; recorded in SP/Luke/freeze/CYCLE_STATE.md, the entry titled 'CF2 landed (7 wording); strategy accepted as a3; luke_lib [fn] fix'"),
}
E65_EXEMPT = [row for group in (  # (file, number, text that must surround it, reason): a floor hit that is not a
    # book fact. One row per (file, number); the text must contain the number and stand in the same string constant
    # (TOOLKIT.md: the same line). Every string here stands inside this one assignment, which the floor skips.
    [(f, n, "106|107|108|109|111|113|118|119|120|121|122)",
      "a papyrus number (P%s) in the closed witness list of citation_sweep.py's CROSS arm (E-23): a manuscript name, "
      "not a book figure%s" % (n, sfx))
     for f, sfx in (("citation_sweep.py", ""), ("_adapt_tools_luke_spec_t1.py", "; the spec's SUBS new text, which "
                                                "the adapter writes into citation_sweep.py"))
     for n in ("107", "113", "118", "121")],
    [(f, n, ctx, "a majuscule number (0%s) in the closed witness list of citation_sweep.py's CROSS arm (E-23): a "
                 "manuscript name, not a book figure%s" % (n, sfx))
     for f, sfx in (("citation_sweep.py", ""), ("_adapt_tools_luke_spec_t1.py", "; the spec's SUBS new text, which "
                                                "the adapter writes into citation_sweep.py"))
     for n, ctx in (("209", "171|172|209|210|219"), ("220", "|220|221|233|250|260|285|290)"),
                    ("233", "|220|221|233|250|260|285|290)"))],
    [("check_register.py", "134", "tier-[134]",
      "a regex character class [134] (tier-1, tier-3 or tier-4) in check_register.py's pattern at line 133, not a "
      "figure"),
     ("_test_marks_tools_luke.py", "318", " \u00a75 lines 318-330 (t1_02)",
      "lineage: a source line range (lines 318-330 of section 5, case t1_02) in the label of a ported fixture case, "
      "appended to JL(197, PD(186)); a provenance pointer, not a book figure"),
     ("TOOLKIT.md", "155", "`check_atomic_isolation.py` 155;",
      "a source line number in the generated write-site scan: check_atomic_isolation.py line 155 is its "
      "out_path.write_text call"),
     ("TOOLKIT.md", "174", "`check_brief_vs_suite.py` 91, 93, 94, 174;",
      "a source line number in the generated write-site scan: check_brief_vs_suite.py line 174 is its "
      "REPORT.write_bytes call")],
    [("_adapt_tools_luke_spec_t3.py", n, ctx,
      "lineage: PRED_TOTALS, the predecessor verse totals (Dan 357, 1Cor 437, John 879/878, Romans 433/430) that "
      "_test_marks_tools_luke.py line 821 holds and line 869 uses to refuse them in any figure a tool emits (an E-65 "
      "guard), carried by the spec as a KEEP entry and as the SUBS new text")
     for n, ctx in (("430", "433, 430}"), ("433", "Romans 433/430"), ("879", "John 879/878"))],
    [("_adapt_tools_luke.py", n, ctx,
      "lineage: the adapter's docstring names this as another book's figure, labelled by book, in its list of the "
      "predecessor facts a Luke tool must not carry")
     for n, ctx in (("433", "a Romans-only fact (433 or 430 verses"), ("430", "a Romans-only fact (433 or 430 verses"),
                    ("879", "(John, 879/878, 21 chapters"), ("437", "(1Cor, 437)"))],
) for row in group]
EXEMPT_USED, FLOOR_READ = set(), set()
CODEPOINT = re.compile(r"U\+[0-9A-Fa-f]{4,6}")
SIGNS = set("⸀⸁⸂⸃⸄⸅")
BRACKETS = "⟦⟧"
NUM = re.compile(r"(?<![\w.:])\d{1,3}(?:,\d{3})+(?!\w)|(?<![\w.:,])\d+(?![\w:,]|\.\d)")
CV = re.compile(r"(?<![\w.:+])(\d{1,2}):(\d{1,2})(?![\w:])")
ABSENT_OK = set()
E65_HITS = []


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
    for line in (CFG["BK"] / name).read_text(encoding="utf-8").split("\n"):
        if line:
            ref, text = line.split("\t", 1)
            out[ref] = text
    return out


def _web_lines():
    L = (CFG["BK"] / "Luke_web_clean.txt").read_text(encoding="utf-8").split("\n")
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
    """Every string constant of p. In an adapter spec (_adapt_tools_luke_spec*.py) the OLD element of each SUBS
    (old, new, count) is the predecessor text the adapter removes, so it is skipped: what the spec emits is its NEW
    text, and the tool it writes is scanned on its own. The E65_EXEMPT table and the E-65 source lists (this file's)
    are the floor's own data, so their constants are skipped too; nothing else in this file is."""
    tree = ast.parse(p.read_text(encoding="utf-8"))
    skip = set()
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(t, "id", None) in ("E65_EXEMPT", "PREDECESSOR_JSON",
                                                                         "PREDECESSOR_TOOLKITS") for t in a.targets):
            skip.update(id(n) for n in ast.walk(a.value))
    if p.name.startswith("_adapt_tools_luke_spec"):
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


def _sq_pairs(sbl):
    """SBLGNT's ASCII square brackets, walked in canonical order: (open ref, close ref) per pair; None if they nest or
    do not balance."""
    pairs, depth, at = [], 0, None
    for k in sorted(sbl, key=_key):
        for c in sbl[k]:
            if c == "[":
                if depth:
                    return None
                depth, at = 1, k
            elif c == "]":
                if not depth:
                    return None
                depth = 0
                pairs.append((at, k))
    return pairs if depth == 0 else None


def _pair_label(a, b):
    return _cv(a) if a == b else "%s-%s" % (_cv(a), _cv(b))


def _floor_hits(name, strings, want):
    """The floor's numbers in strings, less the E65_EXEMPT rows of this file whose text stands in the same string."""
    FLOOR_READ.add(name)
    hits = set()
    for v in strings:
        for m in NUM.finditer(v):
            x = m.group(0)
            if int(x.replace(",", "")) not in want:
                continue
            ex = [i for i, e in enumerate(E65_EXEMPT) if e[0] == name and e[1] == x and x in e[2] and e[2] in v]
            if ex:
                EXEMPT_USED.update(ex)
            else:
                hits.add(x)
                E65_HITS.append({"file": name, "number": x, "context": v[max(0, m.start() - 60): m.end() + 60]})
    return sorted(hits)


def e65_sources(ck):
    """The floor's number set: predecessor integers >= 100 that are no integer of a named Luke JSON file."""
    pred_ints, own_ints, read = set(), set(), []
    for rel in PREDECESSOR_JSON:
        p = CFG["PRED_SP"] / rel
        try:
            _ints(_j(p), pred_ints)
            read.append(rel)
        except (OSError, ValueError):
            ck("E-65 predecessor source %s is readable" % rel, rel in ABSENT_OK)
    for rel in PREDECESSOR_TOOLKITS:
        p = CFG["PRED_SP"] / rel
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
        _ints(_j(CFG["BK"] / n), own_ints)
    return {x for x in pred_ints - own_ints if x >= 100}, read, pred_ints, own_ints


def _attr_masked(ng_src):
    return ("def attribution_lines(inv):" in ng_src and "attribution_lines(inv)) + \"|\"" in ng_src
            and 'raise SystemExit(f"ngram7: attribution.greek or attribution.english missing from {INVENTORY.name}")'
            in ng_src and 'INVENTORY = Path(__file__).resolve().parent.parent / "luke_device_inventory.json"' in ng_src)


TOOLKIT_PINS = [  # (claim, predicate over the loaded data); every figure is formatted from the data, never typed
    ("TOOLKIT.md states the verse and chapter totals and the SBLGNT total",
     lambda d: "**%d verses / %d chapters on the WEB and RP faces; SBLGNT prints %d** (it has no %s;" % (
         d["inv"]["total_verses"], len(d["inv"]["chapters"]), len(d["sbl"]), _cv(d["absent"][0])) in d["text"]),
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
    ("TOOLKIT.md states the SBLGNT-absent verse and the verses not in all three",
     lambda d: ("**%s is absent in SBLGNT, never a disagreement.**" % _cv(d["absent"][0]) in d["text"])
     and ("verses not in all three witnesses: %d, %d of them the SBLGNT-absent verse and %d the empty WEB marker" % (
         len(d["vc"]["verses_not_in_all_three"]), len(d["absent"]), len(d["empty"]))) in d["text"]),
    ("TOOLKIT.md states the empty WEB marker and its line (a zone verse printed by no witness)",
     lambda d: "**%s is no verse of the book.** The WEB extract carries the line `%s` there" % (
         _cv(d["empty"][0]), d["dev"]["web_format"]["empty_marker_line"][0]) in d["text"]
     and not any(k in d["rp"] or k in d["sbl"] for k in d["empty"])),
    ("TOOLKIT.md states that chapter 17's verse count is not its last verse number (count from verse_inventory.json,"
     " last number from the RP and SBLGNT bytes)",
     lambda d: "chapter %d holds %d verses and its last verse number is %d in all three witnesses" % (
         _key(d["empty"][0])[0], d["inv"]["chapters"][str(_key(d["empty"][0])[0])],
         d["last"]["rp"][_key(d["empty"][0])[0]]) in d["text"]
     and d["last"]["rp"][_key(d["empty"][0])[0]] == d["last"]["sbl"][_key(d["empty"][0])[0]]
     and d["inv"]["chapters"][str(_key(d["empty"][0])[0])] != d["last"]["rp"][_key(d["empty"][0])[0]]),
    ("TOOLKIT.md states where SBLGNT's gap at the absent verse lies and how its chapter ends",
     lambda d: ("WEB and RP print %s, between %d:%d and %d:%d, and SBLGNT prints both neighbours; SBLGNT's chapter %d"
                " prints %d verses and ends at %d:%d; RP and the WEB also print the verse SBLGNT omits, so their"
                " chapter holds one verse more and ends at the same verse" % (
                    _cv(d["absent"][0]), _key(d["absent"][0])[0], _key(d["absent"][0])[1] - 1,
                    _key(d["absent"][0])[0], _key(d["absent"][0])[1] + 1, _key(d["absent"][0])[0],
                    sum(1 for k in d["sbl"] if _key(k)[0] == _key(d["absent"][0])[0]), _key(d["absent"][0])[0],
                    d["last"]["sbl"][_key(d["absent"][0])[0]])) in d["text"]
     # K1 D1: measure the sentence's claims, not only its wording.
     and d["absent"][0] in d["rp"] and d["absent"][0] not in d["sbl"]
     and sum(1 for k in d["rp"] if _key(k)[0] == _key(d["absent"][0])[0])
     == sum(1 for k in d["sbl"] if _key(k)[0] == _key(d["absent"][0])[0]) + 1
     == d["inv"]["chapters"][str(_key(d["absent"][0])[0])]
     and d["last"]["rp"][_key(d["absent"][0])[0]] == d["last"]["sbl"][_key(d["absent"][0])[0]]),
    ("TOOLKIT.md states the RP line and token counts",
     lambda d: "`../Luke_rp.txt`, %d lines, %d whitespace tokens" % (
         len(d["rp"]), sum(len(t.split()) for t in d["rp"].values())) in d["text"]),
    ("TOOLKIT.md states the SBLGNT line and token counts",
     lambda d: "`../Luke_sbl.txt`, %d lines, %d whitespace tokens" % (
         len(d["sbl"]), sum(len(t.split()) for t in d["sbl"].values())) in d["text"]),
    ("TOOLKIT.md states the RP/SBLGNT difference count (re-derived through the skeleton)",
     lambda d: "wording differ in %d verses" % d["ndiff"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT critical-sign count (re-counted from the bytes)",
     lambda d: "%d inline critical signs over %d verses" % d["signs"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT square brackets (re-counted and paired from the bytes)",
     lambda d: d["sq_pairs"] is not None and "**SBLGNT carries %d pairs of ASCII square brackets** (U+005B and U+005D,"
     " %d each) in %d verses: %s" % (len(d["sq_pairs"]), len(d["sq_pairs"]), d["sq_verses"],
                                     ", ".join(_pair_label(a, b) for a, b in d["sq_pairs"])) in d["text"]),
    ("TOOLKIT.md states the double-bracket count of the three witness files (re-counted from the bytes)",
     lambda d: "U+27E6 and U+27E7 occur %d times over" % d["nbrk"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT U+037E exception to NFC",
     lambda d: ("NFC except %d U+037E GREEK QUESTION MARK in %d verses" % d["q037e"] in d["text"]) if d["q037e"][0]
     else ("critical signs and square brackets kept. NFC throughout" in d["text"])),
    ("TOOLKIT.md states the paragraph-start tallies",
     lambda d: "**RP paragraph starts: %d**, plus %d mid-verse" % (
         len(d["pm"]["rp_paragraph_starts"]), len(d["pm"]["rp_paragraph_midverse"])) in d["text"]
     and "**WEB paragraph starts: %d**, plus %d mid-verse entries" % (
         len(d["pm"]["web_paragraph_starts"]), len(d["pm"]["web_paragraph_midverse"])) in d["text"]),
    ("TOOLKIT.md states the RP pilcrow total and the verses that carry them",
     lambda d: "%d pilcrows stand in %d verses" % (
         len(d["pm"]["rp_paragraph_starts"]) + len(d["pm"]["rp_paragraph_midverse"]),
         len(set(d["pm"]["rp_paragraph_starts"]) | set(d["pm"]["rp_paragraph_midverse"]))) in d["text"]),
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
     lambda d: "%d self-assertions are all recorded as `PASS`" % len(d["dev"]["self_assertions"]) in d["text"]
     and all(x.get("result") == "PASS" for x in d["dev"]["self_assertions"])),
    ("TOOLKIT.md carries every how-to-use line of the device inventory verbatim",
     lambda d: all("- " + h in d["text"] for h in d["dev"]["how_these_are_used"])),
    ("TOOLKIT.md carries both attribution lines verbatim, and ngram7.py still masks them (Rom V1, adopted)",
     lambda d: all("`attribution.%s`: %s" % (k, d["dev"]["attribution"][k]) in d["text"] for k in ("greek", "english"))
     and _attr_masked(d["ng_src"])),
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
     lambda d: not _floor_hits("TOOLKIT.md", d["text"].split("\n"), d["want"])),
]


def _arg(flag):
    return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv[:-1] else None


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if _arg("--book-dir"):
        CFG["BK"] = Path(_arg("--book-dir")).resolve()
        CFG["SP"] = CFG["PRED_SP"] = CFG["BK"].parent
    if _arg("--pred-sp"):
        CFG["PRED_SP"] = Path(_arg("--pred-sp")).resolve()
    BK = CFG["BK"]
    artifacts_only = "--artifacts-only" in sys.argv
    tk = Path(_arg("--toolkit")).resolve() if _arg("--toolkit") else BK / "tools" / "TOOLKIT.md"
    ABSENT_OK.update(sys.argv[i + 1] for i, a in enumerate(sys.argv[:-1]) if a == "--absent-ok")
    _s = spec_from_file_location("luke_lib", BK / "tools" / "luke_lib.py")
    ll = module_from_spec(_s)
    _s.loader.exec_module(ll)
    checks = []

    def ck(name, ok):
        checks.append((name, bool(ok)))

    inv, vc, om, pm, dev, st, plan = (_j(BK / n) for n in TOP_JSON)
    rp, sbl, web = _rows("Luke_rp.txt"), _rows("Luke_sbl.txt"), _web_lines()
    absent = pm["sbl_absent_verses"]
    empty = pm["web_empty_verse_markers"]

    # 1. faces and zones ---------------------------------------------------------------------------------------------
    ck("verse_inventory.json is on the WEB face", inv["numbering_face"] == "WEB")
    ck("the device inventory and the plan are on the WEB face", dev["numbering_face"] == "WEB" and plan["face"] == "WEB")
    ck("the offset map declares not-identity with every offset zero",
       om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True)
    ck("every offset-map zone is at offset 0", all(z["offset"] == 0 for z in om["zones"]))
    ck("the absent_in_sbl zones equal pmarks sbl_absent_verses",
       [z["ref"] for z in om["zones"] if z["kind"] == "absent_in_sbl"] == absent and bool(absent))
    ck("the web_empty_marker zones equal pmarks web_empty_verse_markers",
       [z["ref"] for z in om["zones"] if z["kind"] == "web_empty_marker"] == empty and bool(empty))
    ck("the offset map has no other zone kind", len(om["zones"]) == len(absent) + len(empty))
    ck("the stage report declares not-identity", st["numbering"]["identity_throughout"] is False)
    ck("the device inventory's zones equal the offset map's (ref, kind, offset), as sets",
       sorted((z["ref"], z["kind"], z["offset"]) for z in dev["numbering"]["zones"])
       == sorted((z["ref"], z["kind"], z["offset"]) for z in om["zones"]))
    zt = dev["totals"]["zones"]
    ck("the device inventory's zone totals equal pmarks",
       zt["absent_in_sbl"]["verses"] == absent and zt["absent_in_sbl"]["count"] == len(absent)
       and zt["web_empty_marker"]["verses"] == empty and zt["web_empty_marker"]["count"] == len(empty)
       and zt["web_empty_marker"]["listed_as_a_verse"] is False)

    # 2. alignment, chapter 17 and 23:17 ----------------------------------------------------------------------------
    web_keys, marker_keys, marker_lines, ch = [], [], [], 0
    for line in web:
        m = re.match(r"===== LUKE (\d+) =====$", line)
        if m:
            ch = int(m.group(1))
        m = re.match(r"\[v\] (\d+) ", line)
        if m:
            k = "Luke.%d.%s" % (ch, m.group(1))
            if re.match(r"\[v\] \d+ \[fn\]$", line):
                marker_keys.append(k)
                marker_lines.append(line)
            else:
                web_keys.append(k)
    ck("the WEB extract's empty marker lines are exactly the pmarks web_empty_verse_markers", marker_keys == empty)
    ck("the device inventory records the same empty marker line and the verse-line count",
       dev["web_format"]["empty_marker_line"] == marker_lines
       and dev["web_format"]["verse_lines"] == len(web_keys) + len(marker_keys)
       and dev["web_format"]["verses"] == len(web_keys))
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
       [x["ref"] for x in nia] == sorted(absent + empty, key=_key)
       and all(x["web"] and x["rp"] and not x["sbl"] for x in nia if x["ref"] in absent)
       and all(not (x["web"] or x["rp"] or x["sbl"]) and x.get("web_empty_marker") for x in nia if x["ref"] in empty))
    ck("the verse check's crosswalk flags are the empty markers",
       [x["ref"] for x in vc["crosswalk_flags"]] == empty and all(x.get("web_empty_marker") for x in vc["crosswalk_flags"]))
    ck("luke_lib's explicit sets equal the bytes (VERSES = GREEK_VERSES = the RP keys; sbl_prints = the SBLGNT keys;"
       " SBL_ABSENT and WEB_EMPTY = pmarks)",
       ll.VERSES == ll.GREEK_VERSES == frozenset(_key(k) for k in rp)
       and frozenset(p for p in ll.GREEK_VERSES if ll.sbl_prints(*p)) == frozenset(_key(k) for k in sbl)
       and ll.SBL_ABSENT == frozenset(_key(r) for r in absent) and ll.WEB_EMPTY == frozenset(_key(r) for r in empty)
       and ll.VERSE_COUNT == dict(per))
    ech, ev = _key(empty[0])
    ck("the empty marker sits inside its chapter: every witness prints the verses on either side of it",
       all("Luke.%d.%d" % (ech, ev + d) in w for d in (-1, 1) for w in (rp, sbl)))
    ck("the empty marker's chapter counts one verse less than its last verse number in every witness and in luke_lib",
       per[ech] == per_sbl[ech] == ev == last["rp"][ech] - 1 == last["sbl"][ech] - 1
       and ll.LAST_VERSE[ech] == last["rp"][ech] and ll.VERSE_COUNT[ech] == per[ech]
       and dev["totals"]["last_verse_number_ch17"] == last["rp"][ech])
    ck("only the empty marker's chapter has a last verse number other than its count",
       sorted(c for c in per if last["rp"][c] != per[c]) == sorted({_key(r)[0] for r in empty})
       and sorted(c for c in ll.LAST_VERSE if ll.LAST_VERSE[c] != ll.VERSE_COUNT[c]) == sorted({_key(r)[0] for r in empty}))
    ach, av = _key(absent[0])
    ck("SBLGNT prints both neighbours of the absent verse and ends that chapter where RP and the WEB do",
       all("Luke.%d.%d" % (ach, av + d) in sbl for d in (-1, 1)) and last["sbl"][ach] == last["rp"][ach] == per[ach]
       and per_sbl[ach] == per[ach] - len(absent))
    ck("pmarks carries the Luke 23:17 note and no Romans doxology note",
       "luke_23_17_note" in pm and "doxology_note" not in pm)

    # 3. layers -----------------------------------------------------------------------------------------------------
    t = pm["tally"]
    for key, lst in (("rp_paragraph_starts", "rp_paragraph_starts"), ("rp_paragraph_midverse", "rp_paragraph_midverse"),
                     ("web_paragraph_starts", "web_paragraph_starts"),
                     ("web_paragraph_midverse", "web_paragraph_midverse"),
                     ("sbl_variant_site_verses", "sbl_variant_sites"),
                     ("rp_sbl_difference_verses", "rp_sbl_differences"), ("web_footnote_verses", "web_footnote_verses"),
                     ("sbl_absent_verses", "sbl_absent_verses"), ("web_empty_verse_markers", "web_empty_verse_markers")):
        ck("pmarks tally %s equals its list" % key, t[key] == len(pm[lst]))
    ck("pmarks carries no PA-alternate key (John's; no Luke meaning)",
       not any(k in pm for k in ("rp_pa_alternate_verses", "rp_pa_alternate_note")) and "rp_pa_alternate_verses" not in t)
    ck("pmarks rp_and_web_agree_on_start equals the overlap",
       t["rp_and_web_agree_on_start"] == len(set(pm["rp_paragraph_starts"]) & set(pm["web_paragraph_starts"])))
    starts, mid = pm["rp_paragraph_starts"], pm["rp_paragraph_midverse"]
    ck("the stage report's RP pilcrow verses equal the pmarks starts and mid-verse marks",
       set(st["rp"]["pilcrow_verses"]) == set(starts) | set(mid)
       and len(st["rp"]["pilcrow_verses"]) == len(set(st["rp"]["pilcrow_verses"])))
    ck("the device inventory's RP pilcrow totals equal pmarks",
       dev["totals"]["rp_pilcrows"] == {"verse_start": len(starts), "midverse": len(mid),
                                        "total": len(starts) + len(mid), "verses": len(set(starts) | set(mid))})
    diff = sorted((k for k in sbl if ll.skeleton(rp[k]) != ll.skeleton(sbl[k])), key=_key)
    ck("rp_sbl_differences equals the skeleton re-derivation (%d)" % len(diff),
       sorted(pm["rp_sbl_differences"], key=_key) == diff)
    ck("the device inventory's differing-verse count equals it", dev["totals"]["rp_sbl_differing_verses"] == len(diff))
    sign_v = {k for k, v in sbl.items() if SIGNS & set(v)}
    sign_chars = Counter(c for v in sbl.values() for c in v if c in SIGNS)
    signs = (sum(sign_chars.values()), len(sign_v))
    chars = {"U+%04X" % ord(c): n for c, n in sign_chars.items()}
    ck("the device inventory's and the stage report's critical-sign counts equal the bytes %s" % (signs,),
       dev["totals"]["sbl_critical_signs"]["chars"] == chars == st["sbl"]["apparatus_sigla_MEASURED"]["chars"]
       and dev["totals"]["sbl_critical_signs"]["verses"] == len(sign_v)
       == st["sbl"]["apparatus_sigla_MEASURED"]["verses_carrying_any"])
    ck("the SBLGNT variant-site verses equal the signed verses", set(pm["sbl_variant_sites"]) == sign_v)
    sqm = st["sbl"]["apparatus_sigla_MEASURED"]["square_brackets_MEASURED"]
    sqd = dev["totals"]["sbl_square_brackets"]
    sq_v = sorted((k for k, v in sbl.items() if "[" in v or "]" in v), key=_key)
    n_open, n_close = sum(v.count("[") for v in sbl.values()), sum(v.count("]") for v in sbl.values())
    sq_pairs = _sq_pairs(sbl)
    ck("SBLGNT's square brackets balance without nesting, and the stage report and the device inventory record the"
       " same counts and verses",
       sq_pairs is not None and len(sq_pairs) == n_open == n_close == sqm["U+005B"] == sqm["U+005D"]
       == sqd["U+005B"] == sqd["U+005D"] and sq_v == sqm["verses"] == sqd["verses"] and sqm["in_rp"] == 0)
    ck("every SBLGNT square-bracket verse is also a sign site", set(sq_v) <= sign_v)
    nbrk = sum(s.count(c) for s in list(rp.values()) + list(sbl.values()) + web for c in BRACKETS)
    ck("no Luke witness carries a double bracket, as the stage report and the device inventory record",
       nbrk == 0 and st["sbl"]["apparatus_sigla_MEASURED"]["double_brackets_MEASURED"]["U+27E6"] == 0
       and st["sbl"]["apparatus_sigla_MEASURED"]["double_brackets_MEASURED"]["U+27E7"] == 0
       and dev["totals"]["double_brackets"] == {"U+27E6": 0, "U+27E7": 0})
    ck("RP carries no critical sign, double bracket, U+037E, pilcrow or square bracket",
       not any(c in SIGNS or c in BRACKETS or c in ";¶[]" for v in rp.values() for c in v))
    fn = sum(line.count("[fn]") for line in web)
    q037e = (sum(v.count(";") for v in sbl.values()), sum(1 for v in sbl.values() if ";" in v))
    ck("the WEB footnote marks equal the per-verse footnote counts and the stage report",
       sum(pm["web_footnote_verses"].values()) == fn == st["web"]["fn_sites"])
    ck("every empty WEB marker is one WEB footnote verse", all(r in pm["web_footnote_verses"] for r in empty))
    ck("the device inventory's verse totals equal the bytes",
       dev["totals"]["verses"] == {"rp": len(rp), "sbl": len(sbl), "web": len(web_keys)})
    heb = sum(1 for s in list(rp.values()) + list(sbl.values()) + web for c in s
              if "֐" <= c <= "׿" or "יִ" <= c <= "ﭏ")
    ck("the witnesses carry no Hebrew-block character", heb == 0)
    wtext = "\n".join(web)
    ck("the WEB carries no word 'selah' (its only substring hits are inside another word)",
       not re.search(r"\bselah\b", wtext, re.I)
       and all(w.lower() != "selah" for w in re.findall(r"\w*selah\w*", wtext, re.I)))
    ng_src = (BK / "tools" / "ngram7.py").read_text(encoding="utf-8")
    attr = dev["attribution"]
    ck("ngram7.py masks the device inventory's two attribution lines, both present and non-empty (Rom V1, adopted)",
       _attr_masked(ng_src) and all(isinstance(attr.get(k), str) and attr[k].strip() for k in ("greek", "english")))

    # 4. digests ----------------------------------------------------------------------------------------------------
    for name, rec in st["outputs"].items():
        try:
            ck("stage report digest of %s equals the bytes" % name, _sha(BK / name) == rec["sha256"])
        except OSError:
            ck("stage report output %s is readable" % name, name in ABSENT_OK)
    used = set()
    for rel, want_sha in dev["inputs"].items():
        p = (BK / rel).resolve()
        try:                                       # read by exact path; an unreadable input fails unless declared
            _sha(p)
        except OSError:
            ck("device-inventory input %s is readable" % rel, rel in ABSENT_OK)
            continue
        if rel in AMENDED_AFTER_INVENTORY:
            used.add(rel)
            recorded, _why = AMENDED_AFTER_INVENTORY[rel]
            pre = p.with_name(p.name + ".pre_" + recorded[:12])
            try:                                   # read by exact path; never an existence check (E-19)
                pre_ok = _sha(pre) == recorded
            except OSError:
                pre_ok = False
            ck("device-inventory input %s was amended as declared, pre-image kept" % rel,
               want_sha == recorded and pre_ok and _sha(p) != recorded)
        else:
            now = _sha(p)
            ck("device-inventory input %s equals the bytes%s" % (rel, "" if now == want_sha else
               " (the inventory records %s, the bytes are %s; declare the change in AMENDED_AFTER_INVENTORY with "
               "its pre-image, or rebuild the inventory)" % (want_sha[:12], now[:12])), now == want_sha)
    ck("every declared amendment is still used", used == set(AMENDED_AFTER_INVENTORY))

    # 5. E-65 floor -------------------------------------------------------------------------------------------------
    want, read, _p, _o = e65_sources(ck)
    ck("the E-65 floor has predecessor facts to look for (%d, from %d named sources)" % (len(want), len(read)),
       len(want) >= 5)
    floor_hits = lambda name, strings: _floor_hits(name, strings, want)   # noqa: E731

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
            ck("E-65 Luke source %s is readable" % rel, rel in ABSENT_OK)
            continue
        ck("%s emits no predecessor-only number%s" % (p.name, (" (has %s)" % hits) if hits else ""), not hits)

    # 6. TOOLKIT.md claims ------------------------------------------------------------------------------------------
    scope = "artifacts_only" if artifacts_only else "full"
    if not artifacts_only:
        try:
            text = tk.read_text(encoding="utf-8")
            ck("TOOLKIT.md is readable", True)
        except OSError:
            text = None
            if "TOOLKIT.md" in ABSENT_OK:
                scope = "artifacts_only (TOOLKIT.md declared unread)"
            else:
                ck("TOOLKIT.md is readable", False)
        if text is not None:
            ck("TOOLKIT.md has no CR byte (E-73)", "\r" not in text)
            ck("TOOLKIT.md pins at least one claim", bool(TOOLKIT_PINS))
            data = dict(inv=inv, vc=vc, om=om, pm=pm, dev=dev, plan=plan, rp=rp, sbl=sbl, web=web, text=text,
                        want=want, ndiff=len(diff), signs=signs, q037e=q037e, fn=fn, absent=absent, empty=empty,
                        nbrk=nbrk, last=last, sq_pairs=sq_pairs, sq_verses=len(sq_v), ng_src=ng_src)
            for claim, pred in TOOLKIT_PINS:
                ck(claim, pred(data))
            refs = set(rp)
            non_verse = {"%d:%d" % _key(r) for r in empty}       # named in TOOLKIT.md as a non-verse, by design
            bad = sorted({"%s:%s" % m.groups() for m in CV.finditer(text)
                          if "Luke.%d.%d" % tuple(map(int, m.groups())) not in refs
                          and "%d:%d" % tuple(map(int, m.groups())) not in non_verse})
            ck("every chapter:verse named in TOOLKIT.md exists or is a named non-verse%s" % (
                (" (not: %s)" % bad) if bad else ""), not bad)
    unused = [e[:2] for i, e in enumerate(E65_EXEMPT) if e[0] in FLOOR_READ and i not in EXEMPT_USED]
    ck("every E-65 exemption of a file the floor read in this run is still used%s" % (
        (" (unused: %s)" % unused) if unused else ""), not unused)

    # 7. import shadow (2026-10-15: a book library once put greek_substrate/tools at sys.path[0], and its
    # citation_sweep.py replaced the book's for every importer) -----------------------------------------------------
    probe = ("import sys, pathlib\nb = list(sys.path)\nimport luke_lib\n"
             "assert sys.path == b, 'luke_lib changed sys.path'\n"
             "import citation_sweep\nprint(pathlib.Path(citation_sweep.__file__).resolve().parent)\n")
    r = subprocess.run([sys.executable, "-B", "-c", probe], cwd=BK / "tools", capture_output=True, text=True,
                       encoding="utf-8", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1"))
    ck("importing luke_lib leaves sys.path unchanged and citation_sweep binds to this book's tools",
       r.returncode == 0 and r.stdout.strip() == str((BK / "tools").resolve()))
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
                      "scope": scope, "book_dir": str(BK), "pred_sp": str(CFG["PRED_SP"]),
                      "toolkit": None if scope != "full" else str(tk),
                      "declared_unread": sorted(ABSENT_OK),
                      "e65_sources_read": read, "e65_numbers": len(want), "e65_hits": E65_HITS[:60],
                      "declared": {"amended_after_inventory": len(AMENDED_AFTER_INVENTORY), "e65_exempt": len(E65_EXEMPT)},
                      "verdict": "GREEN" if not failed else "RED"}, ensure_ascii=False, indent=1))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
