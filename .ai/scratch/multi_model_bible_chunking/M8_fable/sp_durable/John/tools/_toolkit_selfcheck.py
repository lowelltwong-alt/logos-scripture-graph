#!/usr/bin/env python3
"""Verify the John Phase 0 artifacts against their bytes and one another, and the pinned factual claims in TOOLKIT.md
against those artifacts.

WHY. The toolkit is the one document every lane reads and none of them re-derives, so a wrong number in it reaches
every brief and every row as though it were established. Lineage: 1 Corinthians' _toolkit_selfcheck.py, ported by
hand. John differs from 1 Corinthians in its numbering: SBLGNT prints no 5:4 and RP ships an alternate Pericope
Adulterae (PA) text in PA.csv, so the offset map is not identity and carries zones, all at offset 0. This file:

1. asserts the faces: verse_inventory.json and the device inventory are on the WEB face, and the offset map declares
   `identity_throughout` false and `ref_offset_zero_throughout` true, with exactly one zone per SBLGNT-absent verse
   and per flagged PA verse, each at offset 0;
2. re-derives the three-witness alignment from the bytes (RP and the WEB extract carry the same verse keys; SBLGNT
   carries them less the SBLGNT-absent verses; the per-chapter counts of verse_inventory.json and
   web_greek_verse_check.json; its divergent chapters, absent verses and crosswalk flags);
3. re-derives the pmarks tallies from their lists, the RP/SBLGNT difference list through john_lib.skeleton, the
   SBLGNT critical-sign and double-bracket counts from the bytes, and the RP pilcrow verses of the stage report;
4. holds the stage report's output digests and the device inventory's input digests to the current bytes; an input
   amended after the inventory was built must be declared below, and its pre-image must exist with the recorded digest
   (E-44);
5. runs E-65's floor: no Daniel-only, Ezekiel-only or 1 Corinthians-only integer of three or more digits in a John
   JSON string, a Python string constant in SP/John or SP/John/tools, or TOOLKIT.md. It is a FLOOR, not a proof: it
   cannot see a number of one or two digits, a number that is also a true John figure, or a non-integer. The review
   lanes still owe E-65's item;
6. checks TOOLKIT.md's pinned figures and the existence of every chapter:verse it names. --artifacts-only skips this
   section, and the output then says the verdict covers only the artifacts. --toolkit PATH checks that file instead of
   the TOOLKIT.md beside this one (for a staged copy before install);
7. proves, in a fresh interpreter started in this directory, that importing john_lib leaves sys.path unchanged and
   that citation_sweep then binds to this book's file (2026-10-15: a book library once inserted greek_substrate/tools
   at sys.path[0], whose citation_sweep.py shadowed the book's), and that no tool here puts greek_substrate on
   sys.path.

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
BK = HERE.parent                                  # SP/John
SP = BK.parent
PREDECESSORS = (SP / "Dan", SP / "Ezek", SP / "1Cor")  # E-65: the books whose figures must not leak in
TK = HERE / "TOOLKIT.md"
from john_lib import skeleton  # noqa: E402  (greek_lib's, loaded by exact path; sys.path is never changed)

AMENDED_AFTER_INVENTORY = {  # input -> (digest the device inventory recorded, where the change is recorded)
    "tools/john_lib.py": ("ea3796db61a89de785d8e074be283f8c34fee735e6872cc75f82172ef0fe1743",
                          "CYCLE_STATE.md 2026-11-09: E-44 amendment of the PA_ALTERNATE comment"),
}
E65_EXEMPT = [  # (file, number, text that must surround it, reason): a floor hit that is not a book fact
    ("john_device_inventory.json", "607", "TOPIC_MARKER_PAIRS (lines 607-616)",
     "a line range of 1 Corinthians' citation_sweep.py, labelled as 1Cor's: lineage"),
    ("john_device_inventory.json", "616", "TOPIC_MARKER_PAIRS (lines 607-616)",
     "a line range of 1 Corinthians' citation_sweep.py, labelled as 1Cor's: lineage"),
    ("_build_device_inventory_john.py", "607", "TOPIC_MARKER_PAIRS (lines 607-616)",
     "the same lineage label, in the script that writes it"),
    ("_build_device_inventory_john.py", "616", "TOPIC_MARKER_PAIRS (lines 607-616)",
     "the same lineage label, in the script that writes it"),
    ("_adapt_tools_john.py", "437", "(437 verses, 16 chapters)",
     "1 Corinthians' verse total named as a fact the adapter must not leave behind: lineage"),
    ("_adapt_tools_john_spec.py", "100", "a 100 % count", "a placeholder-check fixture that must pass"),
    ("_adapt_tools_john_spec.py", "200", "within 200 chars", "the quote-attribution window, not a count"),
    ("_adapt_tools_john_spec_t3.py", "437", "PRED_TOTALS = {357, 437}",
     "the predecessor verse totals the emitted test asserts no string carries: lineage"),
    ("_adapt_tools_john_spec_t3.py", "124", "lines 124-140", "a line range of the ported Daniel test file: lineage"),
    ("_adapt_tools_john_spec_t3.py", "140", "lines 124-140", "a line range of the ported Daniel test file: lineage"),
    ("_adapt_tools_john_spec_t3.py", "226", "lines 217-226", "a line range of the ported Daniel test file: lineage"),
    ("_adapt_tools_john_spec_t3.py", "275", "lines 244-275", "a line range of the ported Daniel test file: lineage"),
    ("_test_marks_tools_john.py", "124", "lines 124-140", "a line range of the ported Daniel test file: lineage"),
    ("_test_marks_tools_john.py", "140", "lines 124-140", "a line range of the ported Daniel test file: lineage"),
    ("_test_marks_tools_john.py", "226", "lines 217-226", "a line range of the ported Daniel test file: lineage"),
    ("_test_marks_tools_john.py", "275", "lines 244-275", "a line range of the ported Daniel test file: lineage"),
    ("check_placeholders.py", "100", "a 100 % count", "a placeholder-check fixture that must pass"),
    ("check_register.py", "134", "tier-[134]", "a regex character class of tier numbers, not a count"),
    ("check_register.py", "351", "a rule the plan states at line 351",
     "a selftest fixture the artifact-referent check must flag"),
    ("check_universals.py", "150", "150 chars away", "a history note on a removed context window, not a count"),
    ("check_universals.py", "160", "+-160", "the +-160-char sweep-citation window, not a count"),
    ("check_web_quotes.py", "200", "within 200 chars", "the quote-attribution window, not a count"),
] + [  # the emitted T3 test's lineage pointers, written by the spec as source text: PC(n) renders "ported: <1Cor test
    # file> line n" and PD(n) "ported: <1Cor test file> line n, from <Daniel test file>"; the emitted file builds the
    # string at run time, so only the spec's text carries the number
    ("_adapt_tools_john_spec_t3.py", str(n), "%s(%d)" % (w, n), "a ported-test line pointer %s(n): lineage" % w)
    for w, ns in (("PC", (133, 134, 135, 136, 137, 138, 139, 140, 141, 143, 144, 147, 150, 157, 159, 160, 164, 194,
                          292)), ("PD", (173, 174, 184)))
    for n in ns
] + [  # John's own cross-tradition sigla in citation_sweep's CROSS regex (papyri P106-P122; majuscules 0109, 0141,
    # 0250, 0290; UBS editions 3-5), and the same text in the spec that writes it: metadata patterns, not counts
    (f, n, ctx, "a manuscript or edition siglum in the cross-tradition regex, not a count")
    for f in ("citation_sweep.py", "_adapt_tools_john_spec_t1.py")
    for n, ctx in (("106", "|95|106"), ("108", "|108|"), ("109", "|109|"), ("119", "|119|"), ("120", "|120|"),
                   ("121", "|121|"), ("122", "|122)"), ("141", "|141|"), ("250", "|250|"), ("290", "|290)"),
                   ("345", "UBS[345]"))
]
SIGNS = set("⸀⸁⸂⸃⸄⸅")
BRACKETS = "⟦⟧"
NUM = re.compile(r"(?<![\w.:])\d{1,3}(?:,\d{3})+(?!\w)|(?<![\w.:,])\d+(?![\w:,]|\.\d)")
CV = re.compile(r"(?<![\w.:+])(\d{1,2}):(\d{1,2})(?![\w:])")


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
    L = (BK / "John_web_clean.txt").read_text(encoding="utf-8").split("\n")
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


def _consts(p):
    """Every string constant of p. In an adapter spec (_adapt_tools_john_spec*.py) the OLD element of each SUBS
    (old, new, count) is the predecessor text the adapter removes, so it is skipped: what the spec emits is its NEW
    text, and the tool it writes is scanned on its own. The E65_EXEMPT table (this file's) is the floor's own data,
    each entry pinned to its surrounding text, so its constants are skipped too; nothing else in this file is."""
    tree = ast.parse(p.read_text(encoding="utf-8"))
    skip = set()
    for a in tree.body:
        if isinstance(a, ast.Assign) and any(getattr(t, "id", None) == "E65_EXEMPT" for t in a.targets):
            skip.update(id(n) for n in ast.walk(a.value))
    if p.name.startswith("_adapt_tools_john_spec"):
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


TOP_JSON = ("verse_inventory.json", "web_greek_verse_check.json", "web_greek_offset_map.json", "pmarks_John.json",
            "john_device_inventory.json", "john_stage_report.json", "strategy_plan_John.json")


def _families(dev):
    return Counter(f["family"] for f in dev["formulae"].values())


TOOLKIT_PINS = [  # (claim, predicate over the loaded data); every figure is formatted from the data, never typed
    ("TOOLKIT.md states the verse and chapter totals and the SBLGNT total",
     lambda d: "**%d verses / %d chapters on the WEB and RP faces; SBLGNT prints %d** (it has no %s;" % (
         d["inv"]["total_verses"], len(d["inv"]["chapters"]), len(d["sbl"]), _cv(d["absent"][0])) in d["text"]),
    ("TOOLKIT.md states the offset map's flags and zone counts",
     lambda d: ("`identity_throughout` %s, `ref_offset_zero_throughout` %s). Its %d zones, each at offset 0: %d "
                "`absent_in_sbl`" % (str(d["om"]["identity_throughout"]).lower(),
                                     str(d["om"]["ref_offset_zero_throughout"]).lower(), len(d["om"]["zones"]),
                                     len(d["absent"]))) in d["text"]),
    ("TOOLKIT.md states the PA span, size and flagged count",
     lambda d: "**The PA is %s-%s, %d verses, printed by all three witnesses.** %d of them carry a crosswalk flag" % (
         _cv(d["pa_all"][0]), _cv(d["pa_all"][-1]), len(d["pa_all"]), len(d["pm"]["rp_pa_alternate_verses"]))
     in d["text"]),
    ("TOOLKIT.md states the RP line and token counts",
     lambda d: "`../John_rp.txt`, %d lines, %d whitespace tokens" % (
         len(d["rp"]), sum(len(t.split()) for t in d["rp"].values())) in d["text"]),
    ("TOOLKIT.md states the SBLGNT line and token counts",
     lambda d: "`../John_sbl.txt`, %d lines, %d whitespace tokens" % (
         len(d["sbl"]), sum(len(t.split()) for t in d["sbl"].values())) in d["text"]),
    ("TOOLKIT.md states the RP/SBLGNT difference count (re-derived through the skeleton)",
     lambda d: "wording differ in %d verses" % d["ndiff"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT critical-sign count (re-counted from the bytes)",
     lambda d: "%d inline critical signs over %d verses" % d["signs"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT double-bracket count (re-counted from the bytes)",
     lambda d: "brackets the PA with %d double-bracket characters" % d["nbrk"] in d["text"]),
    ("TOOLKIT.md states the SBLGNT U+037E exception to NFC",
     lambda d: "NFC except %d U+037E GREEK QUESTION MARK in %d verses" % d["q037e"] in d["text"]),
    ("TOOLKIT.md states the paragraph-start tallies",
     lambda d: "**RP paragraph starts: %d**, plus %d mid-verse" % (
         len(d["pm"]["rp_paragraph_starts"]), len(d["pm"]["rp_paragraph_midverse"])) in d["text"]
     and "**WEB paragraph starts: %d**, plus %d mid-verse entries" % (
         len(d["pm"]["web_paragraph_starts"]), len(d["pm"]["web_paragraph_midverse"])) in d["text"]),
    ("TOOLKIT.md states the WEB footnote verses and marks",
     lambda d: "**WEB footnote verses: %d**, carrying %d `[fn]` marks" % (
         len(d["pm"]["web_footnote_verses"]), d["fn"]) in d["text"]),
    ("TOOLKIT.md states the formula keys and families",
     lambda d: "**%d formula keys in %d families**" % (len(d["dev"]["formulae"]), len(_families(d["dev"])))
     in d["text"]),
    ("TOOLKIT.md states the device inventory's self-assertions",
     lambda d: "%d self-assertions are all recorded as holding" % len(d["dev"]["self_assertions"]) in d["text"]
     and all(x["holds"] for x in d["dev"]["self_assertions"])),
    ("TOOLKIT.md carries every how-to-use line of the device inventory verbatim",
     lambda d: all("- " + h in d["text"] for h in d["dev"]["how_these_are_used"])),
    ("TOOLKIT.md states the WEB extract line count",
     lambda d: "WEB extract, %d lines" % len(d["web"]) in d["text"]),
    ("TOOLKIT.md carries every plan parent row",
     lambda d: all("| %s | %s-%s | %d |" % (p["id"], p["start"], p["end"],
                                             p["verses"]) in d["text"] for p in d["plan"]["parents"])),
    ("TOOLKIT.md carries every plan part row",
     lambda d: all("| %s | %s-%s | %d |" % (p["id"], p["start"], p["end"],
                                             p["verses"]) in d["text"] for p in d["plan"]["parts"])),
    ("TOOLKIT.md carries every plan scrutiny-target disposition",
     lambda d: all(s["disposition"] in d["text"] for s in d["plan"]["scrutiny_targets"])),
    ("TOOLKIT.md carries no Daniel-only, Ezekiel-only or 1 Corinthians-only number of three or more digits (E-65 floor)",
     lambda d: not [t for t in NUM.findall(d["text"]) if int(t.replace(",", "")) in d["want"]]),
]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    artifacts_only = "--artifacts-only" in sys.argv
    tk = Path(sys.argv[sys.argv.index("--toolkit") + 1]).resolve() if "--toolkit" in sys.argv else TK
    checks = []

    def ck(name, ok):
        checks.append((name, bool(ok)))

    inv, vc, om, pm, dev, st, plan = (_j(BK / n) for n in TOP_JSON)
    rp, sbl, web = _rows("John_rp.txt"), _rows("John_sbl.txt"), _web_lines()
    absent = pm["sbl_absent_verses"]
    pa_alt = pm["rp_pa_alternate_verses"]
    pa_all = dev["totals"]["pa"]["verses"]

    # 1. faces and zones ---------------------------------------------------------------------------------------------
    ck("verse_inventory.json is on the WEB face", inv["numbering_face"] == "WEB")
    ck("the device inventory is on the WEB face", dev["numbering_face"] == "WEB")
    ck("the offset map declares not-identity with every offset zero",
       om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True)
    ck("every offset-map zone is at offset 0", all(z["offset"] == 0 for z in om["zones"]))
    ck("the absent_in_sbl zones equal pmarks sbl_absent_verses",
       [z["ref"] for z in om["zones"] if z["kind"] == "absent_in_sbl"] == absent)
    ck("the rp_alternate_file_differs zones equal pmarks rp_pa_alternate_verses",
       [z["ref"] for z in om["zones"] if z["kind"] == "rp_alternate_file_differs"] == pa_alt)
    ck("the offset map has no other zone kind", len(om["zones"]) == len(absent) + len(pa_alt))
    ck("the stage report declares not-identity", st["numbering"]["identity_throughout"] is False)

    # 2. alignment --------------------------------------------------------------------------------------------------
    web_keys, ch = [], 0
    for line in web:
        m = re.match(r"===== JOHN (\d+) =====$", line)
        if m:
            ch = int(m.group(1))
        m = re.match(r"\[v\] (\d+) ", line)
        if m:
            web_keys.append("John.%d.%s" % (ch, m.group(1)))
    ck("the WEB extract carries the RP verse keys in the same order", web_keys == list(rp))
    ck("SBLGNT carries the RP verse keys less the SBLGNT-absent verses, in order",
       list(sbl) == [k for k in rp if k not in set(absent)])
    ck("every SBLGNT-absent verse is printed by RP and the WEB", all(k in rp for k in absent) and bool(absent))
    per = Counter(_key(k)[0] for k in rp)
    per_sbl = Counter(_key(k)[0] for k in sbl)
    ck("verse_inventory.json per-chapter counts equal the bytes",
       {int(c): n for c, n in inv["chapters"].items()} == dict(per) and inv["total_verses"] == len(rp))
    ck("web_greek_verse_check.json per-chapter counts equal the bytes",
       all(v["web"] == per[int(c)] and v["rp"] == per[int(c)] and v["sbl"] == per_sbl[int(c)]
           for c, v in vc["per_chapter"].items()) and len(vc["per_chapter"]) == len(per))
    ck("the verse check's divergent chapters are those of the absent verses",
       vc["divergent_chapters"] == sorted({c for c in per if per[c] != per_sbl[c]})
       == sorted({_key(r)[0] for r in absent}))
    ck("the verse check's verses_not_in_all_three are the absent verses",
       [x["ref"] if isinstance(x, dict) else x for x in vc["verses_not_in_all_three"]] == absent)
    ck("the verse check's crosswalk flags are the PA-alternate verses, each naming PA.csv",
       [x["ref"] for x in vc["crosswalk_flags"]] == pa_alt
       and all(x.get("rp_separate_file_differs") == "PA.csv" for x in vc["crosswalk_flags"]))
    ck("the PA-alternate verses lie inside the PA, and the PA is printed by all three witnesses",
       set(pa_alt) <= set(pa_all) and all(k in rp and k in sbl for k in pa_all)
       and set(pa_all) - set(pa_alt) == set(dev["totals"]["pa"]["not_flagged"]))

    # 3. layers -----------------------------------------------------------------------------------------------------
    t = pm["tally"]
    for key, lst in (("rp_paragraph_starts", "rp_paragraph_starts"), ("rp_paragraph_midverse", "rp_paragraph_midverse"),
                     ("web_paragraph_starts", "web_paragraph_starts"),
                     ("web_paragraph_midverse", "web_paragraph_midverse"),
                     ("sbl_variant_site_verses", "sbl_variant_sites"),
                     ("rp_sbl_difference_verses", "rp_sbl_differences"), ("web_footnote_verses", "web_footnote_verses"),
                     ("sbl_absent_verses", "sbl_absent_verses"), ("rp_pa_alternate_verses", "rp_pa_alternate_verses")):
        ck("pmarks tally %s equals its list" % key, t[key] == len(pm[lst]))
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
    nbrk = sum(v.count(c) for v in sbl.values() for c in BRACKETS)
    brk_v = sorted((k for k, v in sbl.items() if set(BRACKETS) & set(v)), key=_key)
    ck("the device inventory's double-bracket count and verses equal the bytes",
       dev["totals"]["sbl_double_brackets"]["chars"] == nbrk
       and sorted(dev["totals"]["sbl_double_brackets"]["verses"], key=_key) == brk_v)
    ck("RP carries no critical sign, double bracket, U+037E or pilcrow",
       not any(c in SIGNS or c in BRACKETS or c in ";¶" for v in rp.values() for c in v))
    ck("the device inventory's SBLGNT-absent list equals pmarks", dev["totals"]["sbl_absent"]["verses"] == absent)
    ck("the device inventory's PA-alternate list equals pmarks",
       dev["totals"]["pa"]["rp_alternate_file_verses"] == pa_alt)
    fn = sum(line.count("[fn]") for line in web)
    q037e = (sum(v.count(";") for v in sbl.values()), sum(1 for v in sbl.values() if ";" in v))
    ck("the WEB footnote marks equal the per-verse footnote counts", sum(pm["web_footnote_verses"].values()) == fn)
    ck("the device inventory's verse totals equal the bytes",
       dev["totals"]["verses"] == {"rp": len(rp), "sbl": len(sbl), "web": len(web_keys)})
    heb = sum(1 for s in list(rp.values()) + list(sbl.values()) + web for c in s if "֐" <= c <= "׿")
    ck("the witnesses carry no Hebrew-block character, as the device inventory says",
       heb == 0 == dev["totals"]["hebrew_block_characters_in_greek_witnesses"])

    # 4. digests ----------------------------------------------------------------------------------------------------
    for name, rec in st["outputs"].items():
        ck("stage report digest of %s equals the bytes" % name, _sha(BK / name) == rec["sha256"])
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
    pred_ints, own_ints = set(), set()
    for d in PREDECESSORS:
        for p in sorted(d.glob("*.json")):
            _ints(_j(p), pred_ints)
    for p in sorted(BK.glob("*.json")):
        _ints(_j(p), own_ints)
    want = {x for x in pred_ints - own_ints if x >= 100}
    ck("the E-65 floor has predecessor facts to look for (%d)" % len(want), len(want) >= 5)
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

    for p in sorted(BK.glob("*.json")):
        ss = []
        _strings(_j(p), ss)
        hits = floor_hits(p.name, ss)
        ck("%s carries no predecessor-only number%s" % (p.name, (" (has %s)" % hits) if hits else ""), not hits)
    for p in sorted(list(BK.glob("*.py")) + list(HERE.glob("*.py"))):
        hits = floor_hits(p.name, _consts(p))
        ck("%s emits no predecessor-only number%s" % (p.name, (" (has %s)" % hits) if hits else ""), not hits)
    ck("every E-65 exemption is still used", exempt_used == set(range(len(E65_EXEMPT))))

    # 6. TOOLKIT.md claims ------------------------------------------------------------------------------------------
    if not artifacts_only:
        ck("TOOLKIT.md exists", tk.is_file())
        text = tk.read_text(encoding="utf-8") if tk.is_file() else ""
        ck("TOOLKIT.md has no CR byte (E-73)", "\r" not in text)
        ck("TOOLKIT.md pins at least one claim", bool(TOOLKIT_PINS))
        data = dict(inv=inv, om=om, pm=pm, dev=dev, plan=plan, rp=rp, sbl=sbl, web=web, text=text, want=want,
                    ndiff=len(diff), signs=signs, q037e=q037e, fn=fn, absent=absent, pa_all=pa_all, nbrk=nbrk)
        for claim, pred in TOOLKIT_PINS:
            ck(claim, pred(data))
        refs = set(rp)
        bad = sorted({"%s:%s" % m.groups() for m in CV.finditer(text)
                      if "John.%d.%d" % tuple(map(int, m.groups())) not in refs})
        ck("every chapter:verse named in TOOLKIT.md exists%s" % ((" (not: %s)" % bad) if bad else ""), not bad)

    # 7. import shadow (2026-10-15: a book library once put greek_substrate/tools at sys.path[0], and its
    # citation_sweep.py replaced the book's for every importer) -----------------------------------------------------
    probe = ("import sys, pathlib\nb = list(sys.path)\nimport john_lib\n"
             "assert sys.path == b, 'john_lib changed sys.path'\n"
             "import citation_sweep\nprint(pathlib.Path(citation_sweep.__file__).resolve().parent)\n")
    r = subprocess.run([sys.executable, "-B", "-c", probe], cwd=HERE, capture_output=True, text=True,
                       encoding="utf-8", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1"))
    ck("importing john_lib leaves sys.path unchanged and citation_sweep binds to this book's tools",
       r.returncode == 0 and r.stdout.strip() == str(HERE))
    sp_edits = sorted(p.name for p in HERE.glob("*.py") if _greek_path_edits(p))
    ck("no tool here puts greek_substrate on sys.path%s" % ((" (%s)" % sp_edits) if sp_edits else ""), not sp_edits)

    failed = [n for n, ok in checks if not ok]
    print(json.dumps({"checks": len(checks), "passed": len(checks) - len(failed), "failed": failed,
                      "scope": "artifacts_only" if artifacts_only else "full",
                      "toolkit": None if artifacts_only else str(tk),
                      "declared": {"amended_after_inventory": len(AMENDED_AFTER_INVENTORY), "e65_exempt": len(E65_EXEMPT)},
                      "verdict": "GREEN" if not failed else "RED"}, ensure_ascii=False, indent=1))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
