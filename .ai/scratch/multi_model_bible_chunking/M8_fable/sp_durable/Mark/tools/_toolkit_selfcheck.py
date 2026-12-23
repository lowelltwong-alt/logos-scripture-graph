#!/usr/bin/env python3
"""Verify the Mark Phase 0 artifacts against their bytes and one another, and the pinned factual claims in
TOOLKIT.md against those artifacts.

WHY. The toolkit is the one document every lane reads and none of them re-derives, so a wrong number in it reaches
every brief and every row as though it were established. Lineage: Romans' _toolkit_selfcheck.py (itself from John's,
which came from 1 Corinthians'), ported by lane T4 (mark_p0_toolkit_t4_a1#e1, claude-opus-5-5, grader_fallback
(OW-25)); the double-bracket checks follow the lineage of John's selfcheck, where SBLGNT brackets the pericope. Mark
differs from Romans in its zones and its ending: SBLGNT prints no 7:16, 9:44, 9:46, 11:26 or 15:28 (WEB and RP print
them), the WEB prints no empty marker, and all three witnesses print 16:9-20 under the same numbers while SBLGNT
double-brackets it and a shorter ending inside its 16:8; Romans' doxology and empty-marker checks have no Mark
meaning and are replaced by these. This file:

1. asserts the faces: verse_inventory.json and the device inventory are on the WEB face, and the offset map declares
   `identity_throughout` false and `ref_offset_zero_throughout` true, with exactly one zone per SBLGNT-absent verse
   (absent_in_sbl), each at offset 0, and no other kind; the device inventory's zones equal the map's (compared in
   verse order: the map lists its refs string-sorted);
2. re-derives the three-witness alignment from the bytes (RP and the WEB extract carry the same verse keys; SBLGNT
   carries them less the SBLGNT-absent verses; the per-chapter counts of verse_inventory.json and
   web_greek_verse_check.json; its divergent chapters, verses not in all three and crosswalk flags; the count against
   the last verse number of every chapter on each face), that nothing prints after the book's last verse, and the
   ending: the SBLGNT double-bracket sites from the bytes against pmarks, the device inventory, the stage report and
   mark_lib, their shape (one pair inside one line, closing at its end; one pair opening at the head of the next verse
   and closing at the end of the book's last verse), that RP and the WEB extract carry none, that RP prints no
   shorter ending (its skeleton occurs in no RP verse), and that the strategy records the two owner questions as open;
3. re-derives the pmarks tallies from their lists, the RP/SBLGNT difference list through mark_lib.skeleton, the SBLGNT
   critical-sign count from the bytes, and the RP pilcrow verses of the stage report;
4. holds the stage report's output digests and the device inventory's input digests to the current bytes; an input
   amended after the inventory was built must be declared below, and its pre-image must exist with the recorded digest
   (E-44);
5. runs E-65's floor: no integer of three or more digits that belongs to a named predecessor source and to no named
   Mark JSON file may stand in a Mark JSON string, a Python string constant of a named Mark Python file, or
   TOOLKIT.md. It is a FLOOR, not a proof: it cannot see a number of one or two digits, a number that is also an
   integer of a named Mark JSON file, or a non-integer (each MEASURED on this port by lane T4). The review lanes still
   owe E-65's item;
6. checks TOOLKIT.md's pinned figures and the existence of every chapter:verse it names (the number past the book's
   last verse is named as a non-verse and is allowed). --artifacts-only skips this section, and the output then says
   the verdict covers only the artifacts. --toolkit PATH checks that file instead of the TOOLKIT.md beside this one;
7. proves, in a fresh interpreter started in this directory, that importing mark_lib leaves sys.path unchanged and that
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
BK = HERE.parent                                  # SP/Mark
SP = BK.parent
TK = HERE / "TOOLKIT.md"
from mark_lib import SBL_BRACKET_VERSES, skeleton  # noqa: E402  (greek_lib's, loaded by exact path; sys.path unchanged)

# E-65 sources, by exact path relative to SP (E-19: no directory is read). Romans' seven book-fact artifacts are the
# names in Romans' own selfcheck TOP_JSON; the John, Dan, Ezek and 1Cor names are Romans' PREDECESSOR_JSON as the
# orchestrator installed it. Books concurrent with Mark (Revelation, Hebrews, Matthew, Acts, Luke) are not named:
# their artifact names are not derivable without a listing, which this lane may not run; the orchestrator extends this
# list by exact path before install if it wants them.
PREDECESSOR_JSON = (
    "Rom/verse_inventory.json", "Rom/web_greek_verse_check.json", "Rom/web_greek_offset_map.json",
    "Rom/pmarks_Rom.json", "Rom/rom_device_inventory.json", "Rom/rom_stage_report.json", "Rom/strategy_plan_Rom.json",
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
)
# predecessor toolkits: only their GENERATED sections (from "## Book facts" up to "## Staged tools") are read, because
# those sections hold the book's computed figures and nothing else
PREDECESSOR_TOOLKITS = ("Rom/tools/TOOLKIT.md", "John/tools/TOOLKIT.md")
TOP_JSON = ("verse_inventory.json", "web_greek_verse_check.json", "web_greek_offset_map.json", "pmarks_Mark.json",
            "mark_device_inventory.json", "mark_stage_report.json", "strategy_plan_Mark.json")
OWN_PY = (  # relative to SP/Mark
    "_validate_strategy_mark.py",
    "tools/run_validator_suite.py", "tools/citation_sweep.py", "tools/normalize_greek_in_json.py",
    "tools/check_marks.py", "tools/check_web_quotes.py", "tools/check_refs_mirror.py", "tools/check_universals.py",
    "tools/cap_sweep.py", "tools/check_register.py", "tools/check_role_tokens.py", "tools/check_tiling.py",
    "tools/check_placeholders.py", "tools/check_brief_vs_suite.py", "tools/ngram7.py",
    "tools/_punct_boundary_sweep.py", "tools/check_atomic_isolation.py", "tools/sweep.py",
    "tools/_audit_book_token_transform.py", "tools/_test_tools_mark.py", "tools/_test_marks_tools_mark.py",
    "tools/_test_ngram7_mask.py", "tools/_adapt_tools_mark.py", "tools/_adapt_tools_mark_spec.py",
    "tools/_spec_t1.py", "tools/_spec_t3.py", "tools/_spec_ngram7_mask.py", "tools/mark_lib.py",
    "tools/gen_toolkit_mark.py", "tools/_toolkit_selfcheck.py",
)
# adapter specs: the OLD element of each SUBS (old, new, count) is predecessor text the adapter removes
SPEC_PY = ("_adapt_tools_mark_spec.py", "_spec_t1.py", "_spec_t3.py", "_spec_ngram7_mask.py")
AMENDED_AFTER_INVENTORY = {  # input -> (digest the device inventory recorded, where the change is recorded)
}
E65_EXEMPT = [  # (file, number, text that must surround it, reason): a floor hit that is not a book fact
    # each entry was MEASURED as a floor hit by lane T4 in its mirror, where the only readable predecessor source was
    # Rom/tools/TOOLKIT.md; an install run that reads more sources may need more entries (the orchestrator's, as for
    # Romans), and an entry no run uses fails "every E-65 exemption is still used"
    ("_adapt_tools_mark.py", "433", "(433 or 430 verses",
     "Romans' verse totals named as facts the adapter must not leave behind: lineage"),
    ("_adapt_tools_mark.py", "430", "(433 or 430 verses",
     "Romans' verse totals named as facts the adapter must not leave behind: lineage"),
    ("_spec_t3.py", "433", "PRED_TOTALS = {357, 437, 879, 878, 433, 430}",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    ("_spec_t3.py", "430", "PRED_TOTALS = {357, 437, 879, 878, 433, 430}",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    ("_spec_t3.py", "433", "(Romans 433/430 among them)",
     "the same predecessor totals, named in the emitted test's comment on its static scan: lineage"),
    ("_spec_t3.py", "430", "(Romans 433/430 among them)",
     "the same predecessor totals, named in the emitted test's comment on its static scan: lineage"),
    ("_spec_t3.py", "134", "PC(134)", "a line citation of the ported test file inside a SUBS string, not a count"),
    ("_spec_t3.py", "166", "PC(166)", "a line citation of the ported test file inside a SUBS string, not a count"),
    ("_spec_t3.py", "282", "RC(282)", "a line citation of the ported test file inside a SUBS string, not a count"),
    ("_spec_t3.py", "606", "RC(606)", "a line citation of the ported test file inside a SUBS string, not a count"),
    ("check_register.py", "134", r"\btier-[134]\b", "a regex character class (tiers 1, 3 and 4), not a number"),
    # added by the orchestrator at install (2026-12-10): MEASURED as floor hits once every predecessor source in
    # PREDECESSOR_JSON and PREDECESSOR_TOOLKITS was readable; each verified used by patch_t4_e65.py
    ('citation_sweep.py', '0112', 'majuscules 099 and 0112',
     'the Gregory-Aland number of majuscule 0112, a manuscript siglum, not a count'),
    ('citation_sweep.py', '107', '|106|107|108|',
     'papyrus P107 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('citation_sweep.py', '113', '|109|113|118|',
     'papyrus P113 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('citation_sweep.py', '121', '|120|121|122)',
     'papyrus P121 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('citation_sweep.py', '122', '|120|121|122)',
     'papyrus P122 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('citation_sweep.py', '209', '|172|209|210|',
     'majuscule 0209 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('citation_sweep.py', '220', '|219|220|221',
     'majuscule 0220 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('citation_sweep.py', '233', '|233|250|',
     'majuscule 0233 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('citation_sweep.py', '112', '|99|112)',
     'majuscule 0112 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('_spec_t1.py', '107', '|106|107|108|',
     'papyrus P107 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('_spec_t1.py', '113', '|109|113|118|',
     'papyrus P113 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('_spec_t1.py', '121', '|120|121|122)',
     'papyrus P121 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('_spec_t1.py', '122', '|120|121|122)',
     'papyrus P122 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('_spec_t1.py', '209', '|172|209|210|',
     'majuscule 0209 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('_spec_t1.py', '220', '|219|220|221',
     'majuscule 0220 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('_spec_t1.py', '233', '|233|250|',
     'majuscule 0233 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('_spec_t1.py', '112', '|99|112)',
     'majuscule 0112 in a Gregory-Aland manuscript number inside the cross-tradition siglum pattern, not a count'),
    ('_spec_t1.py', '0112', 'majuscules 099 and 0112',
     'the Gregory-Aland number of majuscule 0112, a manuscript siglum, not a count'),
    ('_spec_t1.py', '0112', 'as 099 and 0112 carry it',
     "the Gregory-Aland number of majuscule 0112, a manuscript siglum, not a count (a test vector's wording)"),
    ('_spec_t1.py', '0112', 'as 0112 prints it',
     "the Gregory-Aland number of majuscule 0112, a manuscript siglum, not a count (a test vector's wording)"),
    ('_test_tools_mark.py', '0112', 'as 099 and 0112 carry it',
     "the Gregory-Aland number of majuscule 0112, a manuscript siglum, not a count (a test vector's wording)"),
    ('_test_tools_mark.py', '0112', 'as 0112 prints it',
     "the Gregory-Aland number of majuscule 0112, a manuscript siglum, not a count (a test vector's wording)"),
    ('_test_marks_tools_mark.py', '318', 'lines 318-330',
     "a line citation of John's test (lines 318-330), not a count"),
    ('_adapt_tools_mark.py', '879', '(John, 879/878,',
     "John's verse totals named as facts the adapter must not leave behind: lineage"),
    ('_adapt_tools_mark.py', '437', '(1Cor, 437)',
     "1 Corinthians' verse total named as a fact the adapter must not leave behind: lineage"),
    ('_spec_t3.py', '136', 'PC(136)',
     'a line citation of the ported test file inside a SUBS string, not a count'),
    ('_spec_t3.py', '157', 'PC(157)',
     'a line citation of the ported test file inside a SUBS string, not a count'),
    ('_spec_t3.py', '174', 'PD(174)',
     'a line citation of the ported test file inside a SUBS string, not a count'),
    ('_spec_t3.py', '310', 'PD(310)',
     'a line citation of the ported test file inside a SUBS string, not a count'),
    ('_spec_t3.py', '318', 'lines 318-330',
     "a line citation of John's test (lines 318-330), not a count"),
    ('_spec_t3.py', '879', 'John 879/878, Romans 433/430',
     "the predecessor verse totals named in the emitted test's lineage comment: lineage"),
]
CODEPOINT = re.compile(r"U\+[0-9A-Fa-f]{4,6}")
SIGNS = set("⸀⸁⸂⸃⸄⸅")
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


def _cvs(refs):
    return ", ".join(_cv(r) for r in refs)


def _rows(name):
    out = {}
    for line in (BK / name).read_text(encoding="utf-8").split("\n"):
        if line:
            ref, text = line.split("\t", 1)
            out[ref] = text
    return out


def _web_lines():
    L = (BK / "Mark_web_clean.txt").read_text(encoding="utf-8").split("\n")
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
    """Every string constant of p. In an adapter spec (SPEC_PY) the OLD element of each SUBS (old, new, count) is the
    predecessor text the adapter removes, so it is skipped: what the spec emits is its NEW text, and the tool it writes
    is scanned on its own. The E65_EXEMPT table and the E-65 source lists (this file's) are the floor's own data, so
    their constants are skipped too; nothing else in this file is."""
    tree = ast.parse(p.read_text(encoding="utf-8"))
    skip = set()
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(t, "id", None) in ("E65_EXEMPT", "PREDECESSOR_JSON",
                                                                         "PREDECESSOR_TOOLKITS") for t in a.targets):
            skip.update(id(n) for n in ast.walk(a.value))
    if p.name in SPEC_PY:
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


def _brk_sites(w):
    out = {}
    for k, v in w.items():
        o = [i for i, c in enumerate(v) if c == BRACKETS[0]]
        c_ = [i for i, c in enumerate(v) if c == BRACKETS[1]]
        if o or c_:
            out[k] = {"open": o, "close": c_}
    return out


def e65_sources(ck):
    """The floor's number set: predecessor integers >= 100 that are no integer of a named Mark JSON file."""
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


def _ending(d):
    """The bracket shape from the bytes: (inner verse, its open, its close, opening verse, closing verse)."""
    db = d["db"]
    inner = [r for r in sorted(db, key=_key) if db[r]["open"] and db[r]["close"]]
    opens = [r for r in sorted(db, key=_key) if db[r]["open"] and not db[r]["close"]]
    closes = [r for r in sorted(db, key=_key) if db[r]["close"] and not db[r]["open"]]
    if not (len(inner) == len(opens) == len(closes) == 1):
        return None
    return inner[0], db[inner[0]]["open"][0], db[inner[0]]["close"][0], opens[0], closes[0]


def _pin_ending(d):
    e = _ending(d)
    if e is None:
        return False
    se, so, sc, lo, hi = e
    n = _key(hi)[1] - _key(lo)[1] + 1
    return (("All three witnesses print %s-%s (%d verses) under the same numbers" % (_cv(lo), _cv(hi), n)) in d["text"]
            and ("inside its %s line a pair opens at character %d and closes at character %d, the line's last"
                 " character" % (_cv(se), so, sc)) in d["text"]
            and ("a bracket opens at character %d of %s and closes at character %d of %s, that line's last character,"
                 " around %s-%d" % (d["db"][lo]["open"][0], _cv(lo), d["db"][hi]["close"][0], _cv(hi), _cv(lo),
                                    _key(hi)[1])) in d["text"]
            and sc == len(d["sbl"][se]) - 1 and d["db"][hi]["close"][0] == len(d["sbl"][hi]) - 1)


def _pin_owner_questions(d):
    e = _ending(d)
    if e is None:
        return False
    rng = "%s-%d" % (_cv(e[3]), _key(e[4])[1])
    oq = [ln for ln in d["strat"].split("\n") if ln.startswith("- Open owner questions")]
    return (len(oq) == 1 and ("how rows holding %s are graded" % rng) in oq[0]
            and ("whether %s is one parent" % rng) in oq[0]
            and ("**Two owner questions on the ending are open**: how rows holding %s are graded, and whether %s is"
                 " one parent." % (rng, rng)) in d["text"])


TOOLKIT_PINS = [  # (claim, predicate over the loaded data); every figure is formatted from the data, never typed
    ("TOOLKIT.md states the verse and chapter totals, the SBLGNT total and the SBLGNT-absent verses",
     lambda d: "**%d verses / %d chapters on the WEB and RP faces; SBLGNT prints %d** (it has no %s;" % (
         d["inv"]["total_verses"], len(d["inv"]["chapters"]), len(d["sbl"]), _cvs(d["absent"])) in d["text"]),
    ("TOOLKIT.md states the offset map's flags and zones",
     lambda d: ("`identity_throughout` %s, `ref_offset_zero_throughout` %s). Its %d zones, each at offset 0: %d "
                "`absent_in_sbl` (%s) and no other kind." % (
                    str(d["om"]["identity_throughout"]).lower(), str(d["om"]["ref_offset_zero_throughout"]).lower(),
                    len(d["om"]["zones"]),
                    sum(1 for z in d["om"]["zones"] if z["kind"] == "absent_in_sbl"),
                    _cvs(sorted((z["ref"] for z in d["om"]["zones"] if z["kind"] == "absent_in_sbl"), key=_key))))
     in d["text"] and all(z["kind"] == "absent_in_sbl" for z in d["om"]["zones"])),
    ("TOOLKIT.md states the SBLGNT-absent verses and the verses not in all three",
     lambda d: ("**%s are absent in SBLGNT, never a disagreement.**" % _cvs(d["absent"]) in d["text"])
     and ("verses not in all three witnesses: %d, every one an SBLGNT-absent verse; crosswalk flags: %d" % (
         len(d["vc"]["verses_not_in_all_three"]), len(d["vc"]["crosswalk_flags"]))) in d["text"]
     and sorted((x["ref"] for x in d["vc"]["verses_not_in_all_three"]), key=_key) == d["absent"]),
    ("TOOLKIT.md states that Mark has no empty WEB marker and no verse after its last verse",
     lambda d: not d["pm"]["web_empty_verse_markers"] and len({d["book_last"][w] for w in ("rp", "sbl", "web")}) == 1
     and ("**Mark has no empty WEB marker and no verse after %d:%d.**" % d["book_last"]["rp"]) in d["text"]
     and ("Chapter %d ends at %d:%d in all three witnesses and nothing prints %d:%d or later" % (
         d["book_last"]["rp"][0], d["book_last"]["rp"][0], d["book_last"]["rp"][1], d["book_last"]["rp"][0],
         d["book_last"]["rp"][1] + 1)) in d["text"]),
    ("TOOLKIT.md states the ending's double-bracket sites and shape (re-derived from the bytes)", _pin_ending),
    ("TOOLKIT.md states the double-bracket counts of the three witness files (re-counted from the bytes)",
     lambda d: "**SBLGNT carries %d double-bracket characters (U+27E6 %d, U+27E7 %d) at %s; RP and the WEB extract"
               " carry %d.**" % (sum(len(x["open"]) + len(x["close"]) for x in d["db"].values()),
                                 sum(len(x["open"]) for x in d["db"].values()),
                                 sum(len(x["close"]) for x in d["db"].values()), _cvs(sorted(d["db"], key=_key)),
                                 d["nbrk_rpweb"]) in d["text"]),
    ("TOOLKIT.md states the two owner questions on the ending as open, as the strategy records them",
     _pin_owner_questions),
    ("TOOLKIT.md states the RP line and token counts",
     lambda d: "`../Mark_rp.txt`, %d lines, %d whitespace tokens" % (
         len(d["rp"]), sum(len(t.split()) for t in d["rp"].values())) in d["text"]),
    ("TOOLKIT.md states the SBLGNT line and token counts",
     lambda d: "`../Mark_sbl.txt`, %d lines, %d whitespace tokens" % (
         len(d["sbl"]), sum(len(t.split()) for t in d["sbl"].values())) in d["text"]),
    ("TOOLKIT.md states the RP/SBLGNT difference count (re-derived through the skeleton)",
     lambda d: "wording differ in %d verses" % d["ndiff"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT critical-sign count and the verses of its once-only signs (re-counted from the bytes)",
     lambda d: "%d inline critical signs over %d verses" % d["signs"] in d["text"]
     and "%s only at %s" % (" and ".join("U+%04X" % ord(c) for c in sorted(d["rare"])),
                            _cvs(sorted({k for k, v in d["sbl"].items() if set(d["rare"]) & set(v)}, key=_key)))
     in d["text"]),
    ("TOOLKIT.md states the SBLGNT U+037E exception to NFC",
     lambda d: ("NFC except %d U+037E GREEK QUESTION MARK in %d verses (%s)" % (d["q037e"][0], d["q037e"][1],
                                                                              _cvs(d["q037e"][2])) in d["text"])
     if d["q037e"][0] else ("NFC throughout" in d["text"])),
    ("TOOLKIT.md states the paragraph-start tallies and the RP mid-verse pilcrows",
     lambda d: "**RP paragraph starts: %d**, plus %d mid-verse (%s; neither is itself a start;" % (
         len(d["pm"]["rp_paragraph_starts"]), len(d["pm"]["rp_paragraph_midverse"]),
         _cvs(sorted(d["pm"]["rp_paragraph_midverse"], key=_key))) in d["text"]
     and "the pilcrow at character %s of the RP body" % " and ".join(
         str(d["pm"]["rp_paragraph_midverse"][r]) for r in sorted(d["pm"]["rp_paragraph_midverse"], key=_key))
     in d["text"]
     and "**WEB paragraph starts: %d**, plus %d mid-verse entries in %d distinct verses; the two agree on %d starts" % (
         len(d["pm"]["web_paragraph_starts"]), len(d["pm"]["web_paragraph_midverse"]),
         len(set(d["pm"]["web_paragraph_midverse"])),
         len(set(d["pm"]["rp_paragraph_starts"]) & set(d["pm"]["web_paragraph_starts"]))) in d["text"]),
    ("TOOLKIT.md states the SBLGNT-absent, empty-marker and double-bracket verse tallies",
     lambda d: "**SBLGNT-absent verses: %d** (%s); **WEB empty verse markers: %d** (`web_empty_verse_markers`);"
               " **SBLGNT double-bracket verses: %d** (%s, `sbl_double_brackets`)." % (
                   len(d["absent"]), _cvs(d["absent"]), len(d["pm"]["web_empty_verse_markers"]),
                   len(d["pm"]["sbl_double_brackets"]), _cvs(sorted(d["pm"]["sbl_double_brackets"], key=_key)))
     in d["text"]),
    ("TOOLKIT.md states the WEB footnote verses and marks, with the footnotes at the ending",
     lambda d: _ending(d) is not None
     and all(r in d["pm"]["web_footnote_verses"] for r in (_ending(d)[0], _ending(d)[3]))
     and "**WEB footnote verses: %d**, carrying %d `[fn]` marks; %s and %s among them." % (
         len(d["pm"]["web_footnote_verses"]), d["fn"], _cv(_ending(d)[0]), _cv(_ending(d)[3])) in d["text"]),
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
    ("TOOLKIT.md states the inventory's continuation-line figure beside the bytes' count",
     lambda d: "`web_format.continuation_lines` records %d; the bytes carry %d continuation lines" % (
         d["dev"]["web_format"]["continuation_lines"], d["cont"]) in d["text"]),
    ("TOOLKIT.md states the marker-only poetry lines and that the rest equal the inventory's figure",
     lambda d: "%d of the poetry lines hold only their marker, so the inventory's %d counts the continuation" % (
         d["cont_marker_only"], d["dev"]["web_format"]["continuation_lines"]) in " ".join(d["text"].split())
     and d["cont"] - d["cont_marker_only"] == d["dev"]["web_format"]["continuation_lines"]),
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
    strat = (BK / "book_strategy_Mark.md").read_text(encoding="utf-8")
    rp, sbl, web = _rows("Mark_rp.txt"), _rows("Mark_sbl.txt"), _web_lines()
    absent = sorted(pm["sbl_absent_verses"], key=_key)
    empty = pm["web_empty_verse_markers"]

    # 1. faces and zones ---------------------------------------------------------------------------------------------
    zt = lambda zs: sorted(((z["ref"], z["kind"], z["offset"]) for z in zs), key=lambda x: _key(x[0]))
    ck("verse_inventory.json is on the WEB face", inv["numbering_face"] == "WEB")
    ck("the device inventory is on the WEB face", dev["numbering_face"] == "WEB")
    ck("the offset map declares not-identity with every offset zero",
       om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True)
    ck("every offset-map zone is at offset 0", all(z["offset"] == 0 for z in om["zones"]))
    ck("the absent_in_sbl zones equal pmarks sbl_absent_verses (verse order)",
       sorted((z["ref"] for z in om["zones"] if z["kind"] == "absent_in_sbl"), key=_key) == absent and bool(absent))
    ck("the offset map has no web_empty_marker zone and pmarks lists no empty WEB marker",
       not [z for z in om["zones"] if z["kind"] == "web_empty_marker"] and empty == [])
    ck("the offset map has no other zone kind", len(om["zones"]) == len(absent))
    ck("the stage report declares not-identity", st["numbering"]["identity_throughout"] is False)
    ck("the device inventory's zones equal the offset map's (ref, kind, offset; verse order)",
       zt(dev["numbering"]["zones"]) == zt(om["zones"]))

    # 2. alignment, the last verse and the ending ---------------------------------------------------------------------
    web_keys, marker_lines, ch = [], [], 0
    for line in web:
        m = re.match(r"===== MARK (\d+) =====$", line)
        if m:
            ch = int(m.group(1))
        m = re.match(r"\[v\] (\d+)\b", line)
        if m:
            if re.match(r"\[v\] \d+ \[fn\]$", line):
                marker_lines.append(line)
            else:
                web_keys.append("Mark.%d.%s" % (ch, m.group(1)))
    ck("the WEB extract carries no footnote-only marker line", marker_lines == [])
    ck("the device inventory records no empty marker line and counts every verse line",
       dev["web_format"]["empty_marker_lines"] == 0 and dev["web_format"]["verse_lines"] == len(web_keys)
       and dev["web_format"]["verses"] == len(web_keys))
    ck("the stage report records no empty marker", st["web"]["empty_verse_markers"] == [])
    ck("the WEB extract carries the RP verse keys in the same order", web_keys == list(rp))
    ck("SBLGNT carries the RP verse keys less the SBLGNT-absent verses, in order",
       list(sbl) == [k for k in rp if k not in set(absent)])
    ck("every SBLGNT-absent verse is printed by RP and the WEB",
       all(k in rp and k in web_keys for k in absent) and bool(absent))
    per = Counter(_key(k)[0] for k in rp)
    per_sbl = Counter(_key(k)[0] for k in sbl)
    last = {"rp": {}, "sbl": {}, "web": {}}
    for w, name in ((rp, "rp"), (sbl, "sbl"), (web_keys, "web")):
        for k in w:
            c, v = _key(k)
            last[name][c] = max(last[name].get(c, 0), v)
    book_last = {w: max(_key(k) for k in keys) for w, keys in (("rp", rp), ("sbl", sbl), ("web", web_keys))}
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
    ck("the verse check's verses_not_in_all_three are the absent verses, each printed by WEB and RP only",
       sorted((x["ref"] for x in nia), key=_key) == absent and all(x["web"] and x["rp"] and not x["sbl"] for x in nia))
    ck("the verse check and the stage report carry no crosswalk flag",
       vc["crosswalk_flags"] == [] and st["numbering"]["crosswalk_flags"] == [])
    ck("in every chapter the count equals the last verse number on the WEB and RP faces, and SBLGNT ends it there too",
       all(last["rp"][c] == per[c] == last["web"][c] == last["sbl"][c] for c in per))
    ck("the device inventory's count-versus-last-verse record equals the bytes",
       dev["totals"]["count_differs_from_last_verse_number"] == {
           "web": {}, "rp": {},
           "sbl": {str(c): {"count": per_sbl[c], "last_verse": last["rp"][c],
                            "missing_numbers": sorted(_key(r)[1] for r in absent if _key(r)[0] == c)}
                   for c in sorted({_key(r)[0] for r in absent})}})
    ck("nothing is printed after the book's last verse, and the three witnesses end at the same verse",
       book_last["rp"] == book_last["sbl"] == book_last["web"] == (max(per), per[max(per)]))
    db = _brk_sites(sbl)
    ck("pmarks sbl_double_brackets equals the bytes", pm["sbl_double_brackets"] == db and bool(db))
    ck("the device inventory's double-bracket sites equal the bytes", dev["totals"]["double_bracket_sites"]["sites"] == db)
    dbm = st["sbl"]["apparatus_sigla_MEASURED"]["double_brackets_MEASURED"]
    ck("the stage report's double-bracket counts and verses equal the bytes",
       (dbm["U+27E6"], dbm["U+27E7"]) == (sum(len(x["open"]) for x in db.values()),
                                          sum(len(x["close"]) for x in db.values()))
       and sorted(dbm["verses"], key=_key) == sorted(db, key=_key) and dbm["in_rp"] == 0)
    ck("mark_lib.SBL_BRACKET_VERSES equals the bracket verses", SBL_BRACKET_VERSES == frozenset(_key(r) for r in db))
    nbrk_rpweb = sum(s.count(c) for s in list(rp.values()) + web for c in BRACKETS)
    ck("RP and the WEB extract carry no double bracket", nbrk_rpweb == 0 and _brk_sites(rp) == {})
    dd = dict(db=db, sbl=sbl)
    e = _ending(dd)
    ok_shape = False
    if e is not None:
        se, so, sc, lo, hi = e
        ok_shape = (len(db) == 3 and sc == len(sbl[se]) - 1 and so < sc and db[lo]["open"] == [0]
                    and db[hi]["close"] == [len(sbl[hi]) - 1] and _key(lo) == (_key(se)[0], _key(se)[1] + 1)
                    and _key(hi) == book_last["rp"])
    ck("the brackets have the ending's shape: one pair inside one line closing at its end, one pair from the head of"
       " the next verse to the end of the book's last verse", ok_shape)
    if ok_shape:
        ending = ["Mark.%d.%d" % (_key(hi)[0], v) for v in range(_key(lo)[1], _key(hi)[1] + 1)]
        ck("all three witnesses print every verse of the bracketed ending",
           all(r in rp and r in sbl and r in web_keys for r in ending))
        sk_se = skeleton(sbl[se][so + 1:sc]).split()
        ck("RP prints no shorter ending (the skeleton of the bracketed text inside SBLGNT's line is in no RP verse)",
           len(sk_se) >= 5 and not any(" ".join(sk_se) in skeleton(v) for v in rp.values()))
        ck("the WEB carries footnotes at the shorter-ending verse and at the head of the bracketed ending",
           se in pm["web_footnote_verses"] and lo in pm["web_footnote_verses"])
    ck("the strategy records the two owner questions on the ending as open", _pin_owner_questions(
        dict(db=db, strat=strat, text="**Two owner questions on the ending are open**: how rows holding %s are graded,"
             " and whether %s is one parent." % (("%s-%d" % (_cv(e[3]), _key(e[4])[1]),) * 2) if e else "")))

    # 3. layers -----------------------------------------------------------------------------------------------------
    t = pm["tally"]
    for key, lst in (("rp_paragraph_starts", "rp_paragraph_starts"), ("rp_paragraph_midverse", "rp_paragraph_midverse"),
                     ("web_paragraph_starts", "web_paragraph_starts"),
                     ("web_paragraph_midverse", "web_paragraph_midverse"),
                     ("sbl_variant_site_verses", "sbl_variant_sites"),
                     ("rp_sbl_difference_verses", "rp_sbl_differences"), ("web_footnote_verses", "web_footnote_verses"),
                     ("sbl_absent_verses", "sbl_absent_verses"), ("web_empty_verse_markers", "web_empty_verse_markers"),
                     ("sbl_double_bracket_verses", "sbl_double_brackets")):
        ck("pmarks tally %s equals its list" % key, t[key] == len(pm[lst]))
    ck("pmarks carries no PA-alternate key (John's; no Mark meaning)",
       not any(k in pm for k in ("rp_pa_alternate_verses", "rp_pa_alternate_note")) and "rp_pa_alternate_verses" not in t)
    ck("pmarks rp_and_web_agree_on_start equals the overlap",
       t["rp_and_web_agree_on_start"] == len(set(pm["rp_paragraph_starts"]) & set(pm["web_paragraph_starts"])))
    ck("the stage report's RP pilcrow verses equal the pmarks starts and mid-verse marks",
       set(st["rp"]["pilcrow_verses"]) == set(pm["rp_paragraph_starts"]) | set(pm["rp_paragraph_midverse"]))
    ck("no RP mid-verse pilcrow verse is itself a paragraph start, and each is a verse RP prints",
       bool(pm["rp_paragraph_midverse"]) and not (set(pm["rp_paragraph_midverse"]) & set(pm["rp_paragraph_starts"]))
       and all(r in rp for r in pm["rp_paragraph_midverse"]))
    diff = sorted((k for k in sbl if skeleton(rp[k]) != skeleton(sbl[k])), key=_key)
    ck("rp_sbl_differences equals the skeleton re-derivation (%d)" % len(diff),
       sorted(pm["rp_sbl_differences"], key=_key) == diff)
    ck("the device inventory's differing-verse count equals it", dev["totals"]["rp_sbl_differing_verses"] == len(diff))
    sign_v = {k for k, v in sbl.items() if SIGNS & set(v)}
    signs = (sum(1 for v in sbl.values() for c in v if c in SIGNS), len(sign_v))
    sign_chars = Counter(c for v in sbl.values() for c in v if c in SIGNS)
    rare = {c for c, n in sign_chars.items() if n == 1}
    ck("the device inventory's critical-sign count equals the bytes %s" % (signs,),
       (dev["totals"]["sbl_critical_signs"]["signs"], dev["totals"]["sbl_critical_signs"]["verses"]) == signs)
    ck("the SBLGNT variant-site verses equal the signed verses", set(pm["sbl_variant_sites"]) == sign_v)
    ck("the stage report's signed-verse count and per-sign counts equal the bytes",
       st["sbl"]["apparatus_sigla_MEASURED"]["verses_carrying_any"] == len(sign_v)
       and st["sbl"]["apparatus_sigla_MEASURED"]["chars"] == {"U+%04X" % ord(c): n for c, n in sign_chars.items()})
    ck("every double-bracket verse is also a critical-sign site", bool(db) and all(r in sign_v for r in db))
    ck("RP carries no critical sign, double bracket, U+037E or pilcrow",
       not any(c in SIGNS or c in BRACKETS or c == Q037E or c == "¶" for v in rp.values() for c in v))
    ck("the device inventory's SBLGNT-absent list equals pmarks",
       sorted(dev["totals"]["zones"]["absent_in_sbl"]["verses"], key=_key) == absent
       and dev["totals"]["zones"]["absent_in_sbl"]["count"] == len(absent) and len(dev["totals"]["zones"]) == 1)
    fn = sum(line.count("[fn]") for line in web)
    q_v = sorted((k for k, v in sbl.items() if Q037E in v), key=_key)
    q037e = (sum(v.count(Q037E) for v in sbl.values()), len(q_v), q_v)
    ck("the WEB footnote marks equal the per-verse footnote counts and the stage report",
       sum(pm["web_footnote_verses"].values()) == fn == st["web"]["fn_sites"])
    ck("the device inventory's verse totals equal the bytes",
       dev["totals"]["verses"] == {"rp": len(rp), "sbl": len(sbl), "web": len(web_keys)}
       and dev["totals"]["chapters"] == len(per))
    heb = sum(1 for s in list(rp.values()) + list(sbl.values()) + web for c in s
              if "֐" <= c <= "׿" or "יִ" <= c <= "ﭏ")
    ck("the witnesses carry no Hebrew-block character", heb == 0)
    cont = sum(1 for line in web if line.startswith(" |") or (line.startswith("¶") and line != "¶"))
    cont_marker_only = sum(1 for line in web if line.startswith(" |")
                           and not line.strip().replace("|q1", "", 1).replace("|q2", "", 1).strip())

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
                ex = [i for i, e_ in enumerate(E65_EXEMPT) if e_[0] == name and e_[1] == x and e_[2] in v]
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
            ck("E-65 Mark source %s is readable" % rel, rel in ABSENT_OK)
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
                    ndiff=len(diff), signs=signs, rare=rare, q037e=q037e, fn=fn, absent=absent, db=db,
                    nbrk_rpweb=nbrk_rpweb, last=last, book_last=book_last, strat=strat, cont=cont, cont_marker_only=cont_marker_only)
        for claim, pred in TOOLKIT_PINS:
            try:
                ok = pred(data)
            except (KeyError, IndexError, TypeError, ValueError):
                ok = False
            ck(claim, ok)
        refs = set(rp)
        lc, lv = book_last["rp"]
        non_verse = {"%d:%d" % (lc, lv + 1)}       # named in TOOLKIT.md as a non-verse, by design
        bad = sorted({"%s:%s" % m.groups() for m in CV.finditer(text)
                      if "Mark.%d.%d" % tuple(map(int, m.groups())) not in refs
                      and "%d:%d" % tuple(map(int, m.groups())) not in non_verse})
        ck("every chapter:verse named in TOOLKIT.md exists or is a named non-verse%s" % (
            (" (not: %s)" % bad) if bad else ""), not bad)

    # 7. import shadow (2026-10-15: a book library once put greek_substrate/tools at sys.path[0], and its
    # citation_sweep.py replaced the book's for every importer) -----------------------------------------------------
    probe = ("import sys, pathlib\nb = list(sys.path)\nimport mark_lib\n"
             "assert sys.path == b, 'mark_lib changed sys.path'\n"
             "import citation_sweep\nprint(pathlib.Path(citation_sweep.__file__).resolve().parent)\n")
    r = subprocess.run([sys.executable, "-B", "-c", probe], cwd=HERE, capture_output=True, text=True,
                       encoding="utf-8", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1"))
    ck("importing mark_lib leaves sys.path unchanged and citation_sweep binds to this book's tools",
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
