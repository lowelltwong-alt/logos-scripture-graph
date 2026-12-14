#!/usr/bin/env python3
"""Verify the Hebrews Phase 0 artifacts against their bytes and one another, and the pinned factual claims in
TOOLKIT.md against those artifacts.

WHY. The toolkit is the one document every lane reads and none of them re-derives, so a wrong number in it reaches
every brief and every row as though it were established. Lineage: Romans' _toolkit_selfcheck.py (itself from John's
and 1 Corinthians'), ported by lane T4 (heb_p0_toolkit_t4_a1#e1, claude-opus-5-5, grader_fallback (OW-25)). Hebrews
differs from Romans in its numbering: it is identity throughout, so Romans' zones, its SBLGNT-absent doxology and its
empty WEB marker have no Hebrews counterpart; in their place Hebrews has three allocation seams, where the refs agree
but RP and SBLGNT put some words on different sides of the verse boundary. This file:

1. asserts the faces and identity: verse_inventory.json, the device inventory and the plan are on the WEB face; the
   offset map, the device inventory and the stage report declare identity with every offset zero and no zone; pmarks
   lists no SBLGNT-absent verse and no empty WEB marker; heb_lib maps every verse to itself and refuses the first
   number past the book's last verse and the first verse of the next chapter number (both formatted from
   verse_inventory.json, never typed);
2. re-derives the three-witness alignment from the bytes (RP, SBLGNT and the WEB extract carry the same verse keys in
   the same order, with no empty marker line; the per-chapter counts of verse_inventory.json, web_greek_verse_check.json
   and the device inventory; empty divergence lists), and the allocation seams: over every seam, the longest common
   subsequence of the RP and SBLGNT skeleton words of the two verses together, less the sum over each verse alone, must
   be positive at exactly the seams of totals.allocation_seams, with the gains of gaps.G3, and each moved word run must
   stand in the bytes where gaps.G3 says it does;
3. re-derives the pmarks tallies from their lists, the RP/SBLGNT difference list through heb_lib.skeleton, the SBLGNT
   critical signs per code point, the absence of double brackets, U+037E and Hebrew code points from the bytes, and the
   RP pilcrow verses of the stage report;
4. holds the stage report's output digests and the device inventory's input digests to the current bytes; an input
   amended after the inventory was built must be declared below, and its pre-image must exist with the recorded digest
   (E-44);
5. runs E-65's floor: no integer of three or more digits that belongs to a named predecessor source and to no named
   Hebrews JSON file may stand in a Hebrews JSON string, a Python string constant of a named Hebrews Python file, or
   TOOLKIT.md. It is a FLOOR, not a proof: it cannot see a number of one or two digits, a number that is also a true
   Hebrews figure, or a non-integer; every run prints `e65_probe`, the measured size of those three blind spots on the
   sources it read. The review lanes still owe E-65's item;
6. checks TOOLKIT.md's pinned figures and the existence of every chapter:verse it names (the two refused numbers are
   named as non-verses and are allowed). --artifacts-only skips this section, and the output then says the verdict
   covers only the artifacts. --toolkit PATH checks that file instead of the TOOLKIT.md beside this one;
7. proves, in a fresh interpreter started in this directory, that importing heb_lib leaves sys.path unchanged and that
   citation_sweep then binds to this book's file, and that no named tool here puts greek_substrate on sys.path.

E-19: this file lists no directory and globs nothing. Every file it reads is named below by exact path. A named file
that cannot be read is a failed check, unless the run passes `--absent-ok NAME` (NAME as written in the lists below, an
output name of the stage report, or an amended input's pre-image name `<input>.pre_<sha12>`); a declared name is not
opened at all, and every declaration is printed in the verdict under `declared_unread`. `--pred-root DIR` reads the
E-65 predecessor sources under DIR instead of SP (a staging mirror holds no predecessor book).

Read-only. Exit 1 on any failure. Run with PYTHONUTF8=1 python -B.
"""
import ast
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata as ud
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
BK = HERE.parent                                  # SP/Heb
SP = BK.parent
TK = HERE / "TOOLKIT.md"
from heb_lib import sbl_prints, skeleton, web_to_greek  # noqa: E402  (greek_lib's skeleton, loaded by exact path)

# E-65 sources, by exact path relative to SP (E-19: no directory is read). Romans' own list is carried unchanged; the
# Romans names added are Romans' selfcheck's TOP_JSON and its toolkit (the predecessor of this book).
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
    "Rom/pmarks_Rom.json", "Rom/rom_device_inventory.json", "Rom/rom_stage_report.json",
    "Rom/strategy_plan_Rom.json",
)
# predecessor toolkits: only their GENERATED sections (from "## Book facts" up to "## Staged tools") are read, because
# those sections hold the book's computed figures and nothing else
PREDECESSOR_TOOLKITS = ("John/tools/TOOLKIT.md", "Rom/tools/TOOLKIT.md")
TOP_JSON = ("verse_inventory.json", "web_greek_verse_check.json", "web_greek_offset_map.json", "pmarks_Heb.json",
            "heb_device_inventory.json", "heb_stage_report.json", "strategy_plan_Heb.json")
OWN_PY = (  # relative to SP/Heb
    "_validate_strategy_heb.py",
    "tools/run_validator_suite.py", "tools/citation_sweep.py", "tools/normalize_greek_in_json.py",
    "tools/check_marks.py", "tools/check_web_quotes.py", "tools/check_refs_mirror.py", "tools/check_universals.py",
    "tools/cap_sweep.py", "tools/check_register.py", "tools/check_role_tokens.py", "tools/check_tiling.py",
    "tools/check_placeholders.py", "tools/check_brief_vs_suite.py", "tools/ngram7.py",
    "tools/_punct_boundary_sweep.py", "tools/check_atomic_isolation.py", "tools/sweep.py",
    "tools/_audit_book_token_transform.py", "tools/_test_tools_heb.py", "tools/_test_marks_tools_heb.py",
    "tools/_test_ngram7_mask.py",  # Heb orchestrator amendment: the Rom V1 port's test
    "tools/_adapt_tools_heb.py", "tools/_adapt_tools_heb_spec.py", "tools/_adapt_tools_heb_spec_t1.py",
    "tools/_adapt_tools_heb_spec_t3.py", "tools/heb_lib.py", "tools/gen_toolkit_heb.py", "tools/_toolkit_selfcheck.py",
)
AMENDED_AFTER_INVENTORY = {  # input -> (digest the device inventory recorded, where the change is recorded)
    "tools/heb_lib.py": ("da23847961f443e960a85d9ac196b9744f0d38584669fe69134284f1daac8cd7",
                         "MEASURED by lane T4 (heb_p0_toolkit_t4_a1#e1): the installed heb_lib.py differs from the digest"
                         " the device inventory recorded, and its docstring and selftest cite the inventory's gaps.G3,"
                         " so the change followed the inventory. No amendment record or pre-image was among that lane's"
                         " pinned inputs: the orchestrator confirms the pre-image (E-44) before install"),
}
E65_EXEMPT = [  # (file, number, text that must surround it, reason): a floor hit that is not a book fact
    # each entry MEASURED by lane T4 on the mirror run (predecessor source read: Rom/tools/TOOLKIT.md); a run that reads
    # more predecessor sources may flag more lineage, which is the orchestrator's to exempt or fix before install
    ("check_register.py", "134", "tier-[134]", "a regex character class (tier-1, tier-3, tier-4), not a count"),
    ("_adapt_tools_heb.py", "433", "(433 or 430 verses",
     "Romans' verse totals named as facts the adapter must not leave behind: lineage"),
    ("_adapt_tools_heb.py", "430", "(433 or 430 verses",
     "Romans' verse totals named as facts the adapter must not leave behind: lineage"),
    ("_adapt_tools_heb_spec_t3.py", "134", "JL(145, PC(134))",
     "a predecessor test-line lineage citation inside a spec string, not a count"),
    ("_adapt_tools_heb_spec_t3.py", "166", "JL(177, PC(166))",
     "a predecessor test-line lineage citation inside a spec string, not a count"),
    ("_adapt_tools_heb_spec_t3.py", "433", "Romans 433/430",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    ("_adapt_tools_heb_spec_t3.py", "430", "Romans 433/430",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    ("_adapt_tools_heb_spec_t3.py", "430", "PRED_TOTALS = {357, 437, 879, 878, 433, 430}",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    # Heb orchestrator amendment (2026-12-09, after lane T4 landed): MEASURED on a dry mirror whose selfcheck read
    # all 38 named E-65 sources; each hit traced to its bytes (see CYCLE_STATE).
    ('citation_sweep.py', '107', '|107|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('citation_sweep.py', '116', '|116|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('citation_sweep.py', '118', '|118|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('citation_sweep.py', '121', '|121|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('citation_sweep.py', '122', '|122|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('citation_sweep.py', '126', '|126)',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('citation_sweep.py', '209', '|209|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('citation_sweep.py', '220', '|220|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('citation_sweep.py', '233', '|233|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('citation_sweep.py', '252', '|252|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('_adapt_tools_heb_spec_t1.py', '107', '|107|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('_adapt_tools_heb_spec_t1.py', '116', '|116|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('_adapt_tools_heb_spec_t1.py', '118', '|118|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('_adapt_tools_heb_spec_t1.py', '121', '|121|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('_adapt_tools_heb_spec_t1.py', '122', '|122|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('_adapt_tools_heb_spec_t1.py', '126', 'per RP 126',
     'the negative half of the CROSS case for papyrus P126 (a Hebrews witness): a manuscript catalogue number, not a count'),
    ('_adapt_tools_heb_spec_t1.py', '126', '|126)',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('_adapt_tools_heb_spec_t1.py', '209', '|209|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('_adapt_tools_heb_spec_t1.py', '220', '|220|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('_adapt_tools_heb_spec_t1.py', '233', '|233|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('_adapt_tools_heb_spec_t1.py', '252', '|252|',
     'a Gregory-Aland manuscript catalogue number inside the CROSS regex alternation (papyri or manuscripts): a domain constant, not a book figure'),
    ('_test_tools_heb.py', '126', 'per RP 126',
     'the negative half of the CROSS case for papyrus P126 (a Hebrews witness): a manuscript catalogue number, not a count'),
    ('_test_marks_tools_heb.py', '318', '§5 lines 318-330',
     'a predecessor test-line lineage citation inside a spec or test string, not a count'),
    ('_adapt_tools_heb_spec_t3.py', '136', 'JL(147, PC(136))',
     'a predecessor test-line lineage citation inside a spec or test string, not a count'),
    ('_adapt_tools_heb_spec_t3.py', '157', 'JL(168, PC(157))',
     'a predecessor test-line lineage citation inside a spec or test string, not a count'),
    ('_adapt_tools_heb_spec_t3.py', '174', 'PD(174)',
     'a predecessor test-line lineage citation inside a spec or test string, not a count'),
    ('_adapt_tools_heb_spec_t3.py', '310', 'PD(310)',
     'a predecessor test-line lineage citation inside a spec or test string, not a count'),
    ('_adapt_tools_heb_spec_t3.py', '318', '§5 lines 318-330',
     'a predecessor test-line lineage citation inside a spec or test string, not a count'),
    ('_adapt_tools_heb_spec_t3.py', '879', 'John 879/878',
     "John's verse totals in PRED_TOTALS, the predecessor totals the emitted test asserts no string carries: lineage"),
]

def _tk_minus_verified(d):
    """Heb orchestrator amendment: TOOLKIT phrases whose number this selfcheck re-derives from the Hebrews bytes are
    removed before the E-65 floor scan, each only when its number equals the bytes (a leaked figure in the same
    phrase still fails the floor)."""
    text = d["text"]
    for phrase in ("WEB extract, %d lines" % len(d["web"]),
                   "Reading candidates: %d (" % len(d["dev"]["reading_candidates"])):
        text = text.replace(phrase, "")
    return text


def _seam_move_ok(text, s, m):
    """K reconcile (K1-D1): a move beside a spelling variant is stated as one crossing run (count, both edges, the
    gain clause and the variant pair, all read from the inventory); any other move keeps the plain form."""
    wd = {x["direction"]: x for x in s.get("moved_with_a_wording_difference", [])}
    pr, ps = POS[m["direction"]]
    if m["direction"] not in wd:
        return ("%d word%s RP puts at the %s of %s and SBLGNT at the %s of %s: RP `%s`, SBLGNT `%s`" % (
            m["count"], "" if m["count"] == 1 else "s", pr, _cv(m["rp_verse"]), ps, _cv(m["sbl_verse"]),
            m["rp_text"], m["sbl_text"])) in text
    w = wd[m["direction"]]
    n = len(w["rp_words"].split()) + m["count"]
    return all(x in text for x in (
        "%d words cross: RP %s %s with `" % (n, "ends" if pr == "end" else "opens", _cv(m["rp_verse"])),
        "SBLGNT %s %s with `" % ("opens" if ps == "start" else "ends", _cv(m["sbl_verse"])),
        "The LCS gain counts only `%s`," % m["rp_text"],
        "differently (skeleton): RP `%s`, SBLGNT `%s`" % (w["rp_words"], w["sbl_words"])))


CODEPOINT = re.compile(r"U\+[0-9A-Fa-f]{4,6}")
SIGNS = set("⸀⸁⸂⸃⸄⸅")
BRACKETS = "⟦⟧"
Q037E, QMARK, PILCROW, RSQ, MODAPOS = ";", ";", "¶", "’", "ʼ"
NUM = re.compile(r"(?<![\w.:])\d{1,3}(?:,\d{3})+(?!\w)|(?<![\w.:,])\d+(?![\w:,]|\.\d)")
DECIMAL = re.compile(r"(?<![\w.:,])\d+\.\d+(?![\w.])")
CV = re.compile(r"(?<![\w.:+])(\d{1,2}):(\d{1,2})(?![\w:])")
ABSENT_OK = set()
POS = {"rp_left_sbl_right": ("end", "start"), "rp_right_sbl_left": ("start", "end")}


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
    L = (BK / "Heb_web_clean.txt").read_text(encoding="utf-8").split("\n")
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


def _ints(v, out, floats=None):
    if isinstance(v, dict):
        for x in v.values():
            _ints(x, out, floats)
    elif isinstance(v, list):
        for x in v:
            _ints(x, out, floats)
    elif isinstance(v, int) and not isinstance(v, bool):
        out.add(v)
    elif isinstance(v, float) and floats is not None:
        floats.append(v)


def _hebrew(s):
    return sum(1 for c in s if 0x0590 <= ord(c) <= 0x05FF or 0xFB1D <= ord(c) <= 0xFB4F)


def _lcs(a, b):
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0]
        for i, y in enumerate(b):
            cur.append(prev[i] + 1 if x == y else max(prev[i + 1], cur[i]))
        prev = cur
    return prev[-1]


def _generated_region(text):
    a, b = text.find("\n## Book facts"), text.find("\n## Staged tools")
    return text[a:b] if 0 <= a < b else ""


def _consts(p):
    """Every string constant of p. In an adapter spec (_adapt_tools_heb_spec*.py) the OLD element of each SUBS
    (old, new, count) is the predecessor text the adapter removes, so it is skipped: what the spec emits is its NEW
    text, and the tool it writes is scanned on its own. The E65_EXEMPT table and the E-65 source lists (this file's)
    are the floor's own data, so their constants are skipped too; nothing else in this file is."""
    tree = ast.parse(p.read_text(encoding="utf-8"))
    skip = set()
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(t, "id", None) in ("E65_EXEMPT", "PREDECESSOR_JSON",
                                                                         "PREDECESSOR_TOOLKITS") for t in a.targets):
            skip.update(id(n) for n in ast.walk(a.value))
    if p.name.startswith("_adapt_tools_heb_spec"):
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


def e65_sources(ck, pred_root):
    """The floor's number set: predecessor integers >= 100 that are no integer of a named Hebrews JSON file; and the
    probe's raw material for the three blind spots (all predecessor integers, the Hebrews integers, non-integers)."""
    pred_ints, own_ints, read, floats, decimals = set(), set(), [], [], []
    for rel in PREDECESSOR_JSON:
        if rel in ABSENT_OK:
            continue                      # declared unread: not opened (E-19), listed in the verdict
        try:
            _ints(_j(pred_root / rel), pred_ints, floats)
            read.append(rel)
        except (OSError, ValueError):
            ck("E-65 predecessor source %s is readable" % rel, False)
    for rel in PREDECESSOR_TOOLKITS:
        if rel in ABSENT_OK:
            continue
        try:
            reg = _generated_region((pred_root / rel).read_text(encoding="utf-8"))
        except OSError:
            ck("E-65 predecessor source %s is readable" % rel, False)
            continue
        ck("E-65 predecessor toolkit %s has a generated region" % rel, bool(reg))
        reg = CODEPOINT.sub(" ", reg)     # a code point written U+2019 is no book figure
        pred_ints.update(int(x.replace(",", "")) for x in NUM.findall(reg))
        decimals.extend(DECIMAL.findall(reg))
        read.append(rel)
    for n in TOP_JSON:
        _ints(_j(BK / n), own_ints)
    return {x for x in pred_ints - own_ints if x >= 100}, read, pred_ints, own_ints, floats, decimals


TOOLKIT_PINS = [  # (claim, predicate over the loaded data); every figure is formatted from the data, never typed
    ("TOOLKIT.md states the verse and chapter totals on all three faces",
     lambda d: "**%d verses / %d chapters on the WEB, RP and SBLGNT faces** (identity;" % (
         d["inv"]["total_verses"], len(d["inv"]["chapters"])) in d["text"]
     and len(d["rp"]) == len(d["sbl"]) == d["inv"]["total_verses"]),
    ("TOOLKIT.md states the offset map's identity flags and zone count",
     lambda d: "(`../web_greek_offset_map.json`: `identity_throughout` %s, `ref_offset_zero_throughout` %s, %d zones)" % (
         str(d["om"]["identity_throughout"]).lower(), str(d["om"]["ref_offset_zero_throughout"]).lower(),
         len(d["om"]["zones"])) in d["text"]),
    ("TOOLKIT.md states the verse check's divergences",
     lambda d: "Divergent chapters: %s; verses not in all three witnesses: %d; crosswalk flags: %d" % (
         d["vc"]["divergent_chapters"], len(d["vc"]["verses_not_in_all_three"]), len(d["vc"]["crosswalk_flags"]))
     in d["text"]),
    ("TOOLKIT.md states the refusal of the two numbers past the book, and heb_lib refuses them",
     lambda d: ("**%s and %s name no verse.** %d:%d is the book's last verse on every face" % (
         d["past"], d["next"], d["nch"], d["lastv"]) in d["text"])
     and ("a ref to %s, or to any verse of chapter %d, RED on every face" % (d["past"], d["nch"] + 1) in d["text"])
     and web_to_greek(d["nch"], d["lastv"] + 1) is None and web_to_greek(d["nch"] + 1, 1) is None
     and not sbl_prints(d["nch"], d["lastv"] + 1) and not sbl_prints(d["nch"] + 1, 1)),
    ("TOOLKIT.md states the seams measured, the allocation seams and the identical seams",
     lambda d: ("measured all %d seams" % d["G3"]["seams_measured"] in d["text"])
     and ("lists %d allocation seams in `totals.allocation_seams`: %s." % (
         len(d["dev"]["totals"]["allocation_seams"]), ", ".join(d["dev"]["totals"]["allocation_seams"])) in d["text"])
     and ("%d seams are identical in both witnesses on both sides" % d["ident"] in d["text"])),
    ("TOOLKIT.md states each allocation seam's gain (re-derived from the bytes) and the words each moves",
     lambda d: all(("- **%s** (LCS gain %d)." % (s["seam"], d["gains"].get(s["seam"], -1)) in d["text"])
                   and all(_seam_move_ok(d["text"], s, m) for m in s["moved"])  # K1-D1
                   for s in d["G3"]["allocation_seams"])),
    ("TOOLKIT.md states the RP line and token counts",
     lambda d: "`../Heb_rp.txt`, %d lines, %d whitespace tokens" % (
         len(d["rp"]), sum(len(t.split()) for t in d["rp"].values())) in d["text"]),
    ("TOOLKIT.md states the SBLGNT line and token counts",
     lambda d: "`../Heb_sbl.txt`, %d lines, %d whitespace tokens" % (
         len(d["sbl"]), sum(len(t.split()) for t in d["sbl"].values())) in d["text"]),
    ("TOOLKIT.md states the RP/SBLGNT difference count (re-derived through the skeleton)",
     lambda d: "wording differ in %d verses" % d["ndiff"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT critical-sign count (re-counted from the bytes)",
     lambda d: "%d inline critical signs over %d verses" % d["signs"] in d["text"]),
    ("TOOLKIT.md states the double-bracket count of the three witness files (re-counted from the bytes)",
     lambda d: "U+27E6 and U+27E7 occur %d times over" % d["nbrk"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT NFC status and the question-mark code point (re-counted from the bytes)",
     lambda d: ("NFC except %d U+037E GREEK QUESTION MARK in %d verses" % d["q037e"] in d["text"]) if d["q037e"][0]
     else ("critical signs kept. NFC throughout" in d["text"]
           and "Both write the question mark as U+003B (RP %d in %d verses, SBLGNT %d in %d verses)" % (
               d["qm"]["rp"] + d["qm"]["sbl"]) in d["text"])),
    ("TOOLKIT.md states each witness's elision mark (re-counted from the bytes)",
     lambda d: "RP writes it as U+2019 (%d times in %d verses) and SBLGNT as U+02BC (%d times in %d verses)" % (
         d["el"]["rp"] + d["el"]["sbl"]) in d["text"]),
    ("TOOLKIT.md states the Hebrew code-point count of the witnesses (re-counted from the bytes)",
     lambda d: "in the Greek witnesses and the WEB extract: %d." % d["nheb"] in d["text"]),
    ("TOOLKIT.md states the paragraph-start tallies",
     lambda d: "**RP paragraph starts: %d**, plus %d mid-verse" % (
         len(d["pm"]["rp_paragraph_starts"]), len(d["pm"]["rp_paragraph_midverse"])) in d["text"]
     and "**WEB paragraph starts: %d**, plus %d mid-verse entries" % (
         len(d["pm"]["web_paragraph_starts"]), len(d["pm"]["web_paragraph_midverse"])) in d["text"]),
    ("TOOLKIT.md states the SBLGNT-absent verses and the empty WEB markers",
     lambda d: "**SBLGNT-absent verses: %d**; **WEB empty verse markers: %d**" % (
         len(d["pm"]["sbl_absent_verses"]), len(d["pm"]["web_empty_verse_markers"])) in d["text"]),
    ("TOOLKIT.md states the WEB footnote verses and marks",
     lambda d: "**WEB footnote verses: %d**, carrying %d `[fn]` marks" % (
         len(d["pm"]["web_footnote_verses"]), d["fn"]) in d["text"]),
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
     and "%d `[v] N` verse lines" % d["dev"]["web_format"]["line_counts"]["verse_lines"] in d["text"]),
    ("TOOLKIT.md carries every plan parent row",
     lambda d: all("| %s | %s-%s | %d |" % (p["id"], p["start"], p["end"],
                                             p["verses"]) in d["text"] for p in d["plan"]["parents"])),
    ("TOOLKIT.md carries every plan part row",
     lambda d: all("| %s | %s-%s | %d |" % (p["id"], p["start"], p["end"],
                                             p["verses"]) in d["text"] for p in d["plan"]["parts"])),
    ("TOOLKIT.md carries every plan scrutiny-target disposition",
     lambda d: all(s["disposition"] in d["text"] for s in d["plan"]["scrutiny_targets"])),
    ("TOOLKIT.md carries every plan seam disposition, one per allocation seam",
     lambda d: all("- **%s** (%s). %s" % (z["seam"], z["section"], z["disposition"]) in d["text"]
                   for z in d["plan"]["seam_dispositions"])
     and [z["seam"] for z in d["plan"]["seam_dispositions"]] == d["dev"]["totals"]["allocation_seams"]),
    ("TOOLKIT.md states the inventory's reading-candidate count",  # Heb orchestrator amendment
     lambda d: "Reading candidates: %d (" % len(d["dev"]["reading_candidates"]) in d["text"]),
    ("TOOLKIT.md carries no predecessor-only number of three or more digits (E-65 floor)",
     lambda d: not [t for t in NUM.findall(_tk_minus_verified(d)) if int(t.replace(",", "")) in d["want"]]),
]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    artifacts_only = "--artifacts-only" in sys.argv
    tk = Path(sys.argv[sys.argv.index("--toolkit") + 1]).resolve() if "--toolkit" in sys.argv else TK
    pred_root = Path(sys.argv[sys.argv.index("--pred-root") + 1]).resolve() if "--pred-root" in sys.argv else SP
    ABSENT_OK.update(sys.argv[i + 1] for i, a in enumerate(sys.argv[:-1]) if a == "--absent-ok")
    checks = []

    def ck(name, ok):
        checks.append((name, bool(ok)))

    inv, vc, om, pm, dev, st, plan = (_j(BK / n) for n in TOP_JSON)
    rp, sbl, web = _rows("Heb_rp.txt"), _rows("Heb_sbl.txt"), _web_lines()
    chap = {int(c): n for c, n in inv["chapters"].items()}
    nch = len(chap)
    lastv = chap[nch]

    # 1. faces and identity --------------------------------------------------------------------------------------------
    ck("verse_inventory.json is on the WEB face", inv["numbering_face"] == "WEB")
    ck("the device inventory and the plan are on the WEB face", dev["numbering_face"] == "WEB" and plan["face"] == "WEB")
    ck("the offset map declares identity with every offset zero and no zone",
       om["identity_throughout"] is True and om["ref_offset_zero_throughout"] is True and om["zones"] == [])
    ck("the device inventory declares the same identity and no zone",
       dev["numbering"]["identity_throughout"] is True and dev["numbering"]["ref_offset_zero_throughout"] is True
       and dev["numbering"]["zones"] == [])
    ck("the stage report declares identity with empty divergence lists",
       st["numbering"]["identity_throughout"] is True and st["numbering"]["divergent_chapters"] == []
       and st["numbering"]["verses_not_in_all_three"] == [] and st["numbering"]["crosswalk_flags"] == [])
    ck("pmarks lists no SBLGNT-absent verse and no empty WEB marker, and the stage report none",
       pm["sbl_absent_verses"] == [] and pm["web_empty_verse_markers"] == [] and st["web"]["empty_verse_markers"] == [])
    ck("heb_lib maps every verse to itself and SBLGNT prints every verse",
       all(web_to_greek(*_key(k)) == _key(k) and sbl_prints(*_key(k)) for k in rp))
    ck("heb_lib refuses the first number past the last verse and the first verse of the next chapter number",
       web_to_greek(nch, lastv + 1) is None and web_to_greek(nch + 1, 1) is None
       and not sbl_prints(nch, lastv + 1) and not sbl_prints(nch + 1, 1))

    # 2. alignment and the allocation seams ----------------------------------------------------------------------------
    web_keys, marker_lines, ch = [], [], 0
    for line in web:
        m = re.match(r"===== HEBREWS (\d+) =====$", line)
        if m:
            ch = int(m.group(1))
        m = re.match(r"\[v\] (\d+) ", line)
        if m:
            if re.match(r"\[v\] \d+ \[fn\]$", line):
                marker_lines.append(line)
            else:
                web_keys.append("Heb.%d.%s" % (ch, m.group(1)))
    ck("the WEB extract carries no empty, footnote-only verse marker line", not marker_lines)
    ck("the WEB extract carries the RP verse keys in the same order", web_keys == list(rp))
    ck("SBLGNT carries the RP verse keys in the same order", list(sbl) == list(rp))
    ck("RP carries every verse of every chapter, in order, from verse 1",
       [_key(k) for k in rp] == [(c, v) for c in sorted(chap) for v in range(1, chap[c] + 1)])
    per = Counter(_key(k)[0] for k in rp)
    per_sbl = Counter(_key(k)[0] for k in sbl)
    ck("verse_inventory.json per-chapter counts equal the bytes",
       chap == dict(per) and inv["total_verses"] == len(rp))
    ck("web_greek_verse_check.json per-chapter counts equal the bytes",
       all(v["web"] == per[int(c)] and v["rp"] == per[int(c)] and v["sbl"] == per_sbl[int(c)]
           for c, v in vc["per_chapter"].items()) and len(vc["per_chapter"]) == len(per))
    ck("the offset map's per-chapter counts equal the verse check's", om["per_chapter"] == vc["per_chapter"])
    ck("the verse check lists no divergent chapter, no verse missing from a witness and no crosswalk flag",
       vc["divergent_chapters"] == [] and vc["verses_not_in_all_three"] == [] and vc["crosswalk_flags"] == []
       and per == per_sbl)
    ck("the device inventory's verse totals and per-chapter counts equal the bytes",
       dev["totals"]["verses"] == {"rp": len(rp), "sbl": len(sbl), "web": len(web_keys)}
       and dev["totals"]["chapters"] == nch
       and {int(c): n for c, n in dev["totals"]["verses_per_chapter"].items()} == dict(per))
    sk = {w: {k: skeleton(x).split() for k, x in d_.items()} for w, d_ in (("rp", rp), ("sbl", sbl))}
    keys_ = list(rp)
    gains, ident = {}, 0
    for a, b in zip(keys_, keys_[1:]):
        g = (_lcs(sk["rp"][a] + sk["rp"][b], sk["sbl"][a] + sk["sbl"][b]) - _lcs(sk["rp"][a], sk["sbl"][a])
             - _lcs(sk["rp"][b], sk["sbl"][b]))
        if g:
            gains["%s|%s" % (_cv(a), _cv(b))] = g
        if sk["rp"][a] == sk["sbl"][a] and sk["rp"][b] == sk["sbl"][b]:
            ident += 1
    G3 = dev["gaps"]["G3"]
    seams = dev["totals"]["allocation_seams"]
    ck("the allocation seams re-derived from the bytes (%s) are totals.allocation_seams and gaps.G3's, in order"
       % ", ".join("%s +%d" % kv for kv in gains.items()),
       list(gains) == seams == [s["seam"] for s in G3["allocation_seams"]])
    ck("each allocation seam's LCS gain equals gaps.G3's",
       {s["seam"]: s["lcs_gain_from_crossing"] for s in G3["allocation_seams"]} == gains)
    ck("gaps.G3 measured every seam of the book and its classes sum to them; its identical count equals the bytes",
       G3["seams_measured"] == len(rp) - 1 == sum(G3["classes"].values())
       and G3["classes"]["allocation_differs"] == len(seams) and G3["classes"]["identical"] == ident)
    ck("every alignment tie of gaps.G3 has no LCS gain",
       all(x["seam"] not in gains for x in G3["alignment_ties_not_counted"]))
    moved_ok = True
    for s in G3["allocation_seams"]:
        a, b = s["left"], s["right"]
        wd = {x["direction"]: x for x in s.get("moved_with_a_wording_difference", [])}
        for m in s["moved"]:
            d_ = m["direction"]
            words = m["words"].split()
            rv, sv = (a, b) if d_ == "rp_left_sbl_right" else (b, a)
            w_rp = (wd[d_]["rp_words"].split() if d_ in wd else []) + words
            w_sb = (wd[d_]["sbl_words"].split() if d_ in wd else []) + words
            ok = (m["count"] == len(words) and m["rp_verse"] == rv and m["sbl_verse"] == sv
                  and m["rp_text"] in rp[rv] and m["sbl_text"] in sbl[sv]
                  and skeleton(m["rp_text"]).split() == words == skeleton(m["sbl_text"]).split())
            if d_ == "rp_left_sbl_right":
                ok = ok and sk["rp"][rv][-len(w_rp):] == w_rp and sk["sbl"][sv][:len(w_sb)] == w_sb
            elif d_ == "rp_right_sbl_left":
                ok = ok and sk["rp"][rv][:len(w_rp)] == w_rp and sk["sbl"][sv][-len(w_sb):] == w_sb
            else:
                ok = False
            moved_ok = moved_ok and ok
    ck("every moved word run of gaps.G3 stands in the bytes at the side of the seam it names", moved_ok)
    ck("the plan disposes of each allocation seam once", [z["seam"] for z in plan["seam_dispositions"]] == seams)

    # 3. layers -----------------------------------------------------------------------------------------------------
    t = pm["tally"]
    for key, lst in (("rp_paragraph_starts", "rp_paragraph_starts"), ("rp_paragraph_midverse", "rp_paragraph_midverse"),
                     ("web_paragraph_starts", "web_paragraph_starts"),
                     ("web_paragraph_midverse", "web_paragraph_midverse"),
                     ("sbl_variant_site_verses", "sbl_variant_sites"),
                     ("rp_sbl_difference_verses", "rp_sbl_differences"), ("web_footnote_verses", "web_footnote_verses"),
                     ("sbl_absent_verses", "sbl_absent_verses"), ("web_empty_verse_markers", "web_empty_verse_markers")):
        ck("pmarks tally %s equals its list" % key, t[key] == len(pm[lst]))
    ck("pmarks carries no PA-alternate key (John's) and no doxology note (Romans'); no Hebrews meaning",
       not any(k in pm for k in ("rp_pa_alternate_verses", "rp_pa_alternate_note", "doxology_note"))
       and "rp_pa_alternate_verses" not in t)
    ck("pmarks rp_and_web_agree_on_start equals the overlap",
       t["rp_and_web_agree_on_start"] == len(set(pm["rp_paragraph_starts"]) & set(pm["web_paragraph_starts"])))
    ck("the stage report's RP pilcrow verses equal the pmarks starts and mid-verse marks",
       set(st["rp"]["pilcrow_verses"]) == set(pm["rp_paragraph_starts"]) | set(pm["rp_paragraph_midverse"]))
    diff = sorted((k for k in sbl if skeleton(rp[k]) != skeleton(sbl[k])), key=_key)
    ck("rp_sbl_differences equals the skeleton re-derivation (%d)" % len(diff),
       sorted(pm["rp_sbl_differences"], key=_key) == diff)
    ck("the device inventory's differing-verse count equals it", dev["totals"]["rp_sbl_differing_verses"] == len(diff))
    sign_v = {k for k, v in sbl.items() if SIGNS & set(v)}
    per_cp = Counter(c for v in sbl.values() for c in v if c in SIGNS)
    signs = (sum(per_cp.values()), len(sign_v))
    ck("the device inventory's critical signs per code point equal the bytes %s" % (signs,),
       dev["totals"]["sbl_critical_signs"] == {"U+%04X" % ord(c): n for c, n in per_cp.items()})
    ck("the device inventory's and the stage report's signed-verse counts equal the bytes",
       dev["totals"]["sbl_sign_site_verses"] == len(sign_v)
       == st["sbl"]["apparatus_sigla_MEASURED"]["verses_carrying_any"])
    ck("the SBLGNT variant-site verses equal the signed verses", set(pm["sbl_variant_sites"]) == sign_v)
    nbrk = sum(s.count(c) for s in list(rp.values()) + list(sbl.values()) + web for c in BRACKETS)
    ck("no Hebrews witness carries a double bracket", nbrk == 0)
    ck("RP carries no critical sign, double bracket, U+037E or pilcrow",
       not any(c in SIGNS or c in BRACKETS or c in Q037E + PILCROW for v in rp.values() for c in v))
    q037e = (sum(v.count(Q037E) for v in sbl.values()), sum(1 for v in sbl.values() if Q037E in v))
    qm = {w: (sum(v.count(QMARK) for v in d_.values()), sum(1 for v in d_.values() if QMARK in v))
          for w, d_ in (("rp", rp), ("sbl", sbl))}
    el = {"rp": (sum(v.count(RSQ) for v in rp.values()), sum(1 for v in rp.values() if RSQ in v)),
          "sbl": (sum(v.count(MODAPOS) for v in sbl.values()), sum(1 for v in sbl.values() if MODAPOS in v))}
    ck("RP and SBLGNT are NFC throughout", all(ud.normalize("NFC", v) == v for v in list(rp.values()) + list(sbl.values())))
    ck("neither witness carries the other's elision mark",
       not any(MODAPOS in v for v in rp.values()) and not any(RSQ in v for v in sbl.values()))
    fn = sum(line.count("[fn]") for line in web)
    ck("the WEB footnote marks equal the per-verse footnote counts and the stage report",
       sum(pm["web_footnote_verses"].values()) == fn == st["web"]["fn_sites"])
    ck("the device inventory's verse-line count equals the WEB extract's",
       dev["web_format"]["line_counts"]["verse_lines"] == len(web_keys))
    nheb = sum(_hebrew(s) for s in list(rp.values()) + list(sbl.values()) + web)
    ck("the witnesses carry no Hebrew-block code point (U+0590-U+05FF, U+FB1D-U+FB4F)", nheb == 0)

    # 4. digests ----------------------------------------------------------------------------------------------------
    for name, rec in st["outputs"].items():
        if name in ABSENT_OK:
            continue
        try:
            ck("stage report digest of %s equals the bytes" % name, _sha(BK / name) == rec["sha256"])
        except OSError:
            ck("stage report output %s is readable" % name, False)
    used = set()
    for rel, want_sha in dev["inputs"].items():
        p = (BK / rel).resolve()
        if rel in AMENDED_AFTER_INVENTORY:
            used.add(rel)
            recorded, _why = AMENDED_AFTER_INVENTORY[rel]
            pre_name = rel + ".pre_" + recorded[:12]
            pre = p.with_name(p.name + ".pre_" + recorded[:12])
            if pre_name in ABSENT_OK:
                ck("device-inventory input %s was amended as declared (pre-image declared unread)" % rel,
                   want_sha == recorded and _sha(p) != recorded)
            else:
                ck("device-inventory input %s was amended as declared, pre-image kept" % rel,
                   want_sha == recorded and pre.is_file() and _sha(pre) == recorded and _sha(p) != recorded)
        else:
            ck("device-inventory input %s equals the bytes" % rel, _sha(p) == want_sha)
    ck("every declared amendment is still used", used == set(AMENDED_AFTER_INVENTORY))

    # 5. E-65 floor -------------------------------------------------------------------------------------------------
    want, read, pred_all, own_ints, floats, decimals = e65_sources(ck, pred_root)
    ck("the E-65 floor has predecessor facts to look for (%d, from %d named sources)" % (len(want), len(read)),
       len(want) >= 5)
    exempt_used = set()
    low = {x for x in pred_all - own_ints if 10 <= x < 100}
    low_hits = {}

    def floor_hits(name, strings):
        hits = set()
        for v in strings:
            for x in NUM.findall(v):
                n_ = int(x.replace(",", ""))
                if n_ in low:
                    low_hits.setdefault(name, set()).add(x)
                if n_ not in want:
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
        if rel in ABSENT_OK:
            continue
        try:
            hits = floor_hits(p.name, _consts(p))
        except OSError:
            ck("E-65 Hebrews source %s is readable" % rel, False)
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
                    ndiff=len(diff), signs=signs, q037e=q037e, qm=qm, el=el, fn=fn, nbrk=nbrk, nheb=nheb, G3=G3,
                    gains=gains, ident=ident, nch=nch, lastv=lastv,
                    past="%d:%d" % (nch, lastv + 1), next="%d:1" % (nch + 1))
        for claim, pred in TOOLKIT_PINS:
            ck(claim, pred(data))
        floor_hits("TOOLKIT.md", [text])          # feeds the probe only; the pin above is the toolkit's floor check
        refs = set(rp)
        non_verse = {data["past"], data["next"]}  # named in TOOLKIT.md as non-verses, by design
        bad = sorted({"%s:%s" % m.groups() for m in CV.finditer(text)
                      if "Heb.%d.%d" % tuple(map(int, m.groups())) not in refs
                      and "%d:%d" % tuple(map(int, m.groups())) not in non_verse})
        ck("every chapter:verse named in TOOLKIT.md exists or is a named non-verse%s" % (
            (" (not: %s)" % bad) if bad else ""), not bad)

    # 7. import shadow (2026-10-15: a book library once put greek_substrate/tools at sys.path[0], and its
    # citation_sweep.py replaced the book's for every importer) -----------------------------------------------------
    probe = ("import sys, pathlib\nb = list(sys.path)\nimport heb_lib\n"
             "assert sys.path == b, 'heb_lib changed sys.path'\n"
             "import citation_sweep\nprint(pathlib.Path(citation_sweep.__file__).resolve().parent)\n")
    r = subprocess.run([sys.executable, "-B", "-c", probe], cwd=HERE, capture_output=True, text=True,
                       encoding="utf-8", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1"))
    ck("importing heb_lib leaves sys.path unchanged and citation_sweep binds to this book's tools",
       r.returncode == 0 and r.stdout.strip() == str(HERE))
    sp_edits = []
    for rel in OWN_PY:
        if rel.startswith("tools/") and rel not in ABSENT_OK:
            try:
                if _greek_path_edits(BK / rel):
                    sp_edits.append(Path(rel).name)
            except OSError:
                pass          # an unreadable named file already failed in section 5
    sp_edits.sort()
    ck("no named tool here puts greek_substrate on sys.path%s" % ((" (%s)" % sp_edits) if sp_edits else ""),
       not sp_edits)

    failed = [n for n, ok in checks if not ok]
    probe_out = {  # E-65 blind spots, MEASURED on the sources this run read (a measurement, not a check)
        "sources_read": len(read),
        "below_100_not_hebrews": sorted(x for x in pred_all - own_ints if x < 100),
        "below_100_hits_if_threshold_were_10": {k: sorted(v, key=int)[:8] + (["..."] if len(v) > 8 else [])
                                                for k, v in sorted(low_hits.items())},
        "ge_100_removed_as_hebrews_integers": sorted(x for x in pred_all & own_ints if x >= 100),
        "non_integers_in_sources": {"json_floats": len(floats), "toolkit_decimals": len(decimals),
                                    "examples": [str(x) for x in floats[:3]] + decimals[:3]},
    }
    print(json.dumps({"checks": len(checks), "passed": len(checks) - len(failed), "failed": failed,
                      "scope": "artifacts_only" if artifacts_only else "full",
                      "toolkit": None if artifacts_only else str(tk),
                      "declared_unread": sorted(ABSENT_OK),
                      "e65_sources_read": read, "e65_pred_root": str(pred_root), "e65_probe": probe_out,
                      "declared": {"amended_after_inventory": len(AMENDED_AFTER_INVENTORY), "e65_exempt": len(E65_EXEMPT)},
                      "verdict": "GREEN" if not failed else "RED"}, ensure_ascii=False, indent=1))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
