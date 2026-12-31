#!/usr/bin/env python3
"""Build one Acts Phase 0 lane's brief and launch message from its template, with the pin table MEASURED from disk.

Written 2026-12-09 from Rom/phase0_lanes/build_launch.py (557ee142cdcb, MEASURED; itself from John's, 1Cor's and
Daniel's). What changed, beyond the book constants:
  - the exception set: web_greek_offset_map.json's nine zones of five kinds. Every zone sentence ({{ZONES}},
    {{PMARKS}}) and every count in a face row is derived at build time from the map, pmarks_Acts.json and the witness
    files, and asserted against them; none is typed here;
  - the authority paragraph is not typed here either. It comes from the installed launch check's
    authority_paragraph("Acts"), which measures the grant's ledger line range; the ledger pin row's range comes from
    the same check's ledger_range(). Until the Acts grant is installed, this builder refuses;
  - only the lanes whose templates exist are buildable (D and T2 first); the Romans review-tooling lanes are not
    carried (OW-25: every Acts role is Opus; Revelation's Fable mesh is Revelation's alone);
  - the sources are Romans' (rom_lib-bound), not John's; SCR is this session's scratchpad.
The launch message's shape, the efficiency worker block, the EFFICIENCY-OUT line, the pin-row shape, the write-once
rule, the relaunch rule and both checkers are Romans', unchanged; the message check runs as `--book Acts`.

The brief's pin rows are the two-column shape `_brief_pin_check.py` parses: | `SP\\<path>` | `<64 hex>` |. The use line
for each input sits in a separate list that carries no digest. The script is not the last command before a launch: the
prelaunch gate is (E-69).

usage: build_launch.py --lane D|T2 [--execution N]
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SP = HERE.parents[1]
M8 = SP.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(SP / "campaign"))
from _inflight_pin_guard import lands  # noqa: E402  one landing rule, shared with the pin guard
from m8_execution_efficiency import worker_block  # noqa: E402  the efficiency launch contract
LEDGER = M8 / "ERROR_PATTERN_LEDGER.v1.md"
REC = SP / "Acts" / "acts_phase0_attempt_receipts.jsonl"
STOPS = {"FAILED_BY_RUNTIME_WATCHDOG": "stopped by the runtime watchdog",
         "FAILED_BY_API_SESSION_LIMIT": "stopped by the account's API session limit",
         "FAILED_BY_API_WEEKLY_LIMIT": "stopped by the account's API weekly limit"}
SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0")
MIRROR = "READ; copy byte-exact to the same relative path under OUT\\mirror\\M8\\sp_durable"
KINDS = ("web_empty_marker", "absent_in_sbl", "rp_separate_file_only", "rp_alternate_file_differs", "sbl_renumbered")


def _runs(refs):
    """Compress Acts.C.V refs into C:V and C:V-V runs of consecutive verses within one chapter."""
    out = []
    for c, v in sorted(tuple(int(x) for x in r.split(".")[1:]) for r in refs):
        if out and c == out[-1][2] and v == out[-1][3] + 1:
            out[-1][2:] = [c, v]
        else:
            out.append([c, v, c, v])
    return [("%d:%d" % (a, b)) if (a, b) == (c, d) else ("%d:%d-%d" % (a, b, d)) if a == c else
            ("%d:%d-%d:%d" % (a, b, c, d)) for a, b, c, d in out]


def _lines(name):
    return [x for x in (SP / "Acts" / name).read_text(encoding="utf-8").split("\n") if x.strip()]


def _measure():
    """Every zone sentence and face count, MEASURED from the staged Acts files and asserted across them."""
    om = json.loads((SP / "Acts" / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    pm = json.loads((SP / "Acts" / "pmarks_Acts.json").read_text(encoding="utf-8"))
    vi = json.loads((SP / "Acts" / "verse_inventory.json").read_text(encoding="utf-8"))
    kinds = {}
    for z in om["zones"]:
        assert z["offset"] == 0, z
        kinds.setdefault(z["kind"], []).append(z)
    assert tuple(sorted(kinds)) == tuple(sorted(KINDS)), sorted(kinds)
    refs = {k: [z["ref"] for z in v] for k, v in kinds.items()}
    assert sorted(refs["web_empty_marker"]) == sorted(pm["web_empty_verse_markers"])
    assert sorted(refs["absent_in_sbl"]) == sorted(pm["sbl_absent_verses"])
    assert refs["rp_separate_file_only"] == pm["rp_separate_file"]["merged_verses"]
    assert sorted(refs["rp_alternate_file_differs"]) == sorted(pm["rp_separate_file"]["differing_verses"])
    files = {z["file"] for k in ("rp_separate_file_only", "rp_alternate_file_differs") for z in kinds[k]}
    assert files == {pm["rp_separate_file"]["file"]}, files
    ren = {z["ref"]: z["sbl_ref"] for z in kinds["sbl_renumbered"]}
    assert ren == {k: v["sbl_ref"] for k, v in pm["sbl_renumbered"].items()}, ren
    none = pm["none_prints_verses"]
    assert sorted(none) == sorted(set(refs["web_empty_marker"]) - set(refs["rp_separate_file_only"]))
    rp, sbl, web = _lines("Acts_rp.txt"), _lines("Acts_sbl.txt"), _lines("Acts_web_clean.txt")
    rp_refs = {x.split("\t")[0] for x in rp}
    sbl_refs = {x.split("\t")[0] for x in sbl}
    assert len(rp_refs) == len(rp) and len(sbl_refs) == len(sbl)
    web_n = vi["total_verses"]
    assert sum(vi["chapters"].values()) == web_n and len(vi["chapters"]) == 28, (web_n, len(vi["chapters"]))
    assert len(rp) == web_n + len(refs["rp_separate_file_only"]), (len(rp), web_n)
    assert len(sbl) == web_n - len(set(refs["absent_in_sbl"]) - set(refs["web_empty_marker"])) - len(ren), len(sbl)
    assert not (set(none) & (rp_refs | sbl_refs)) and not (set(refs["absent_in_sbl"]) & sbl_refs)
    assert set(refs["rp_separate_file_only"]) <= rp_refs and not (set(ren) & sbl_refs)
    assert set(ren.values()) <= sbl_refs and set(ren) <= rp_refs
    empty_lines = [x for x in web if x.startswith("[v] ") and x.endswith(" [fn]") and len(x.split()) == 3]
    assert len(empty_lines) == len(refs["web_empty_marker"]), empty_lines
    web_marks, chap = [], 0
    for x in web:
        if x.startswith("===== ACTS "):
            chap = int(x.split()[2])
        elif x.startswith("[v] "):
            web_marks.append("Acts.%d.%s" % (chap, x.split()[1]))
    assert len(web_marks) == len(set(web_marks)) == web_n + len(refs["web_empty_marker"]), len(web_marks)
    web_refs = set(web_marks) - set(refs["web_empty_marker"])
    assert len(web_refs) == web_n and web_refs | set(refs["rp_separate_file_only"]) == rp_refs
    assert set(refs["web_empty_marker"]) <= set(pm["web_footnote_verses"])
    run = lambda k: ", ".join(_runs(refs[k]))  # noqa: E731
    (ren_ref, ren_to), = ren.items()
    fmt = lambda r: "%s:%s" % tuple(r.split(".")[1:])  # noqa: E731
    sep_file = pm["rp_separate_file"]["file"]
    zones = (
        "Numbering is at offset zero in every verse, but it is NOT identity: `web_greek_offset_map.json` declares "
        "`identity_throughout: %s` and `ref_offset_zero_throughout: %s`, with %d zones of five kinds:\n"
        "  - %d `web_empty_marker` (%s): WEB prints a verse marker carrying only a footnote, kept in "
        "`Acts_web_clean.txt` as the line `[v] N [fn]`;\n"
        "  - %d `absent_in_sbl` (%s): SBLGNT prints no such verse;\n"
        "  - %d `rp_separate_file_only` (%s): RP prints it only in its separate file %s, which greek_lib merges into "
        "the RP text;\n"
        "  - %d `rp_alternate_file_differs` (%s): %s prints its own text of these verses, which differs from the main "
        "file's; greek_lib keeps the main file's;\n"
        "  - %d `sbl_renumbered` (%s): SBLGNT prints these words at the end of its %s and has no %s.\n"
        "No witness prints %s, so they are not verses of the book on any face here. WEB and RP print %d verses in "
        "common (%d chapters); RP prints %d (adding %s); SBLGNT prints %d. A WEB ref is the RP ref; it is the SBLGNT ref "
        "wherever SBLGNT prints the verse under that number. No dual is written anywhere."
        % (str(om["identity_throughout"]).lower(), str(om["ref_offset_zero_throughout"]).lower(), len(om["zones"]),
           len(refs["web_empty_marker"]), run("web_empty_marker"), len(refs["absent_in_sbl"]), run("absent_in_sbl"),
           len(refs["rp_separate_file_only"]), run("rp_separate_file_only"), sep_file,
           len(refs["rp_alternate_file_differs"]), run("rp_alternate_file_differs"), sep_file,
           len(ren), fmt(ren_ref), fmt(ren_to), fmt(ren_ref), " and ".join(_runs(none)), web_n,
           len(vi["chapters"]), len(rp), run("rp_separate_file_only"), len(sbl)))
    t = pm["tally"]
    mid = _runs(pm["rp_paragraph_midverse"])
    assert len(mid) == t["rp_paragraph_midverse"] and len(pm["web_paragraph_midverse"]) == t["web_paragraph_midverse"]
    pmarks = ("`pmarks_Acts.json` carries:\n"
              "  - %d RP pilcrows at a verse start, plus %d mid-verse pilcrows (%s);\n"
              "  - %d WEB paragraph starts, plus %d mid-verse starts;\n"
              "  - SBLGNT critical-sign sites at %d verses;\n"
              "  - %d verses where RP and SBLGNT differ after skeletonisation (%s compared as RP %s + %s);\n"
              "  - %d WEB footnote verses (the %d empty markers among them).\n"
              "RP and WEB agree on %d paragraph starts."
              % (t["rp_paragraph_starts"], t["rp_paragraph_midverse"], ", ".join(mid), t["web_paragraph_starts"],
                 t["web_paragraph_midverse"], t["sbl_variant_site_verses"], t["rp_sbl_difference_verses"],
                 fmt(ren_to), fmt(ren_to), fmt(ren_ref), t["web_footnote_verses"], len(refs["web_empty_marker"]),
                 t["rp_and_web_agree_on_start"]))
    face = {"rp_n": len(rp), "sbl_n": len(sbl), "web_n": web_n, "chapters": len(vi["chapters"]),
            "sep": run("rp_separate_file_only"), "sep_file": sep_file, "empty": run("web_empty_marker"),
            "absent": run("absent_in_sbl"), "ren": fmt(ren_ref), "ren_to": fmt(ren_to), "zones": len(om["zones"])}
    counts = {"{{WEB_N}}": str(web_n), "{{RP_N}}": str(len(rp)), "{{SBL_N}}": str(len(sbl)),
              "{{CHAPTERS}}": str(len(vi["chapters"]))}
    return dict({"{{ZONES}}": zones, "{{PMARKS}}": pmarks}, **counts), face


ZONE_TEXT, FACE = _measure()
ACTS_FACE = [
    ("Acts/Acts_rp.txt", MIRROR, "the primary Greek witness: Byzantine RP, one verse per line `Acts.C.V<TAB>text`, "
     "%(rp_n)d verses, %(sep)s merged from %(sep_file)s; pilcrows removed and recorded in pmarks_Acts.json" % FACE),
    ("Acts/Acts_sbl.txt", MIRROR, "the secondary Greek witness: SBLGNT, one verse per line, %(sbl_n)d verses (no "
     "%(absent)s; no %(ren)s, whose words close its %(ren_to)s); its inline critical signs U+2E00-U+2E03 are kept" % FACE),
    ("Acts/Acts_web_clean.txt", MIRROR, "the WEB text, cleaned from Acts_web.usfm by _stage_phase0_acts.py: chapter "
     "banners, `[v] N` verse lines, `¶` paragraph lines and poetry continuation lines; the empty markers %(empty)s are "
     "kept as lines `[v] N [fn]`" % FACE),
    ("Acts/pmarks_Acts.json", MIRROR, "the mark evidence: RP pilcrows (verse-start and mid-verse), WEB paragraph "
     "starts, SBLGNT sign sites, RP/SBL skeleton differences, WEB footnote verses and every numbering exception"),
    ("Acts/web_greek_offset_map.json", MIRROR, "the WEB/Greek crosswalk: ref offset zero throughout but NOT identity; "
     "its %(zones)d zones are named in the brief" % FACE),
    ("Acts/verse_inventory.json", MIRROR, "the verse counts per chapter, declared on the WEB face (%(web_n)d in "
     "%(chapters)d chapters); a count is not a last verse number" % FACE),
    ("Acts/web_greek_verse_check.json", MIRROR, "per-chapter WEB, RP and SBL counts"),
]
LIBS = [
    ("Acts/tools/acts_lib.py", MIRROR + "; your code imports the mirror copy, running python -B; never run its "
     "selftest (the orchestrator ran it: 33/33 GREEN)",
     "the Acts library: verse order, the explicit verse sets per witness (WEB_VERSES, RP_VERSES, SBL_VERSES), "
     "VERSE_COUNT versus LAST_VERSE, every numbering exception, witness loaders, collation and the Greek skeleton"),
    ("../greek_substrate/tools/greek_lib.py", MIRROR + " (that is, OUT\\mirror\\M8\\greek_substrate\\tools); READ in "
     "ranges; never call its load_* functions yourself", "the Greek substrate library acts_lib re-exports: nfc, "
     "strip_accents, skeleton, bounded_find, collate_greek"),
]
SOURCE = "READ ONLY - NEVER RUN; " + MIRROR[len("READ; "):] + " (your adapter reads the copy)"
PORT_CANDIDATES = ["check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py",
                   "check_register.py", "check_role_tokens.py", "check_tiling.py", "check_placeholders.py",
                   "check_brief_vs_suite.py", "ngram7.py", "_punct_boundary_sweep.py", "check_atomic_isolation.py",
                   "sweep.py", "_audit_book_token_transform.py"]


def _grant(role="phase0"):
    """The Acts grant, its ledger range and its authority paragraph for one lane role (OW-49), from the installed launch
    check (never typed)."""
    import _launch_message_check as lmc
    if "Acts" not in lmc.AUTHORITY or not hasattr(lmc, "authority_paragraph"):
        raise SystemExit("REFUSED: the installed launch check grants no authority for Acts")
    grant = lmc.AUTHORITY["Acts"][0]
    rng = lmc.ledger_range(M8, grant)
    if rng is None:
        raise SystemExit("REFUSED: %s is absent from the ledger, or present more than once" % grant)
    return grant, rng, lmc.authority_paragraph("Acts", M8, role=role, model=lmc.OPUS)


def common(grant, rng):
    return [
        ("campaign/grader_models.v1.json", "READ", "the grader carrier: the OW-25 fallback model and its statement"),
        ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency "
         "block names"),
        ("../ERROR_PATTERN_LEDGER.v1.md", "READ lines %d-%d only" % rng, "the M8 ledger: %s, the owner's grant for this "
         "book" % grant),
    ]


LANES = {
    "D": {
        "attempt": "acts_p0_device_inventory_a1",
        "pins": lambda c: [
            ("Rom/_build_device_inventory_rom.py", "READ ONLY - NEVER RUN; in ranges",
             "Romans' builder: the model of form, not of content"),
            ("Rom/rom_device_inventory.json", "READ, through a script of yours",
             "the Romans inventory it wrote: the model of the key set"),
            ("Rom/tools/citation_sweep.py", "READ ONLY - NEVER RUN; lines 40-60, 320-420, 565-580, 735-760 and "
             "795-830 only", "the device arm that consumes the inventory's constants"),
        ] + ACTS_FACE + LIBS + c,
    },
    "T2": {
        "attempt": "acts_p0_toolport_t2_a1",
        "pins": lambda c: [
            ("Acts/tools/_adapt_tools_acts.py", MIRROR + "; PROTECTED: never modify it; RUN only the mirror copy, as "
             "`python -B OUT\\mirror\\M8\\sp_durable\\Acts\\tools\\_adapt_tools_acts.py --stage OUT\\stage`, never "
             "with --install", "the orchestrator's Acts adapter: it imports your spec from beside itself and reads its "
             "sources from the mirror's Rom\\tools"),
            ("Rom/tools/_adapt_tools_rom.py", "READ ONLY - NEVER RUN", "Romans' adapter: the predecessor of the one you "
             "are given"),
            ("Rom/tools/_adapt_tools_rom_spec.py", "READ ONLY - NEVER RUN; in ranges", "Romans' base spec: the model of "
             "shape for yours"),
            ("Rom/tools/rom_lib.py", "READ ONLY - NEVER RUN; in ranges", "the Romans library the candidates import"),
            ("Rom/tools/TOOLKIT.md", "READ lines 210-242 only", "Romans' toolkit's own account of its tools"),
            ("Rom/tools/run_validator_suite.py", "READ ONLY - NEVER RUN", "Romans' suite: its member list, which a "
             "later lane ports; you only classify its members"),
            ("Rom/rom_device_inventory.json", "READ, through a script of yours", "the Romans device inventory: the key "
             "set for ngram7's synthetic inventory"),
        ] + [("Rom/tools/" + t, SOURCE, "a candidate to port") for t in PORT_CANDIDATES] + ACTS_FACE + LIBS + c,
    },
}
MESSAGE = """RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the \
Acts of the Apostles, in Greek with a public-domain English translation) for a study corpus: {work}. \
Quotations are short, sliced from public witnesses (Robinson-Pierpont Byzantine text, Unlicense; SBLGNT, CC BY 4.0; \
World English Bible, public domain), and carry their attribution.

{authority}

BRIEF: {brief} sha256 {sha}
First verify that the brief's sha256 equals the digest above. A mismatch is a hard stop: report it and stop. Then read \
the brief whole and execute it. The brief is binding on scope, inputs, budget and outputs.

{efficiency}EFFICIENCY-OUT: {out}

E-19: Never run any existence check, listing, glob or recursive search, whether on SP, on OUT or anywhere else. Every \
path you need is written in the brief; open each by that exact path. State in your final message that you ran no \
listing and no glob.
"""
WORK = "counting the book's structural signals and porting deterministic checking tools"
LANES["S"] = {
    "attempt": "acts_strategy_a1",
    "work": "writing the book strategy, the planning record every later Acts writer and checker reads",
    "pins": lambda c: [
        ("John/book_strategy_John.md", "READ lines 1-87; lines 88-227 only as needed", "John's final strategy: the "
         "model of form only, never of content (E-65)"),
        ("../BIBLE_CHUNKING_METHOD.v9.md", "READ lines 157-352, 562-689 and 690-997 only", "the cross-generation "
         "method record (that is, M8\\BIBLE_CHUNKING_METHOD.v9.md)"),
        ("Acts/acts_start_readiness.v1.json", "READ whole", "the Acts readiness record: track, authority, numbering, "
         "lens kinds and the prepared scrutiny targets"),
        ("campaign/hardness_batch_02.json", "READ lines 242-278 only", "the hardness scorer's Acts entry"),
        ("Acts/_validate_strategy_acts.py", "READ; RUN only as `python -B SP\\Acts\\_validate_strategy_acts.py --md "
         "OUT\\book_strategy_Acts.md --plan OUT\\strategy_plan_Acts.json` (it writes nothing)", "the strategy validator"),
        ("Acts/acts_device_inventory.json", "READ, through scripts of yours", "the Acts device inventory (lane D), "
         "with its for_fable_end_review items"),
    ] + [(r, "READ, through scripts of yours that print counts and short slices", w) for r, _u, w in ACTS_FACE] + [
        ("Acts/tools/acts_lib.py", "READ in ranges; your scripts may import it in place, running python -B; never run "
         "its selftest", LIBS[0][2]),
        ("../greek_substrate/tools/greek_lib.py", "READ in ranges; acts_lib loads it at import time; never call its "
         "load_* functions yourself", "the Greek substrate library: nfc, strip_accents, skeleton, bounded_find"),
    ] + c,
}
LANES["T1"] = {
    "attempt": "acts_p0_toolport_t1_a1",
    "pins": lambda c: [
        ("Acts/tools/_adapt_tools_acts.py", MIRROR + "; PROTECTED: never modify it; RUN only the mirror copy, as "
         "`python -B OUT\\mirror\\M8\\sp_durable\\Acts\\tools\\_adapt_tools_acts.py --stage OUT\\stage --extra-spec "
         "OUT\\spec_t1.py`, never with --install", "the orchestrator's installed Acts adapter: it reads its sources "
         "from the mirror's Rom\\tools"),
        ("Acts/tools/_adapt_tools_acts_spec.py", MIRROR + "; PROTECTED; the adapter imports it", "the installed base "
         "spec (lane T2's): the model of shape for yours"),
        ("Rom/tools/citation_sweep.py", SOURCE, "the Romans source of citation_sweep.py"),
        ("Rom/tools/_test_tools_rom.py", SOURCE + " (RENAME)", "the Romans source of _test_tools_acts.py"),
        ("Rom/tools/rom_lib.py", "READ ONLY - NEVER RUN; in ranges", "the Romans library both sources import"),
        ("Rom/tools/TOOLKIT.md", "READ in ranges, searching inside it by its exact path", "Romans' toolkit's own "
         "account: fabrication classes, disclosure inventories and the device spine"),
        ("Rom/rom_device_inventory.json", "READ, through a script of yours", "the Romans inventory: the model of the "
         "key set the Romans sweep reads"),
        ("Acts/tools/check_web_quotes.py", MIRROR + "; run only by the test", "an installed Acts tool the ported test "
         "runs"),
        ("Acts/tools/check_register.py", MIRROR + "; run only by the test", "an installed Acts tool the ported test "
         "runs"),
        ("Acts/acts_device_inventory.json", MIRROR + "; the only source of the device constants", "the Acts device "
         "inventory (lane D; WEB face, equal to RP verse for verse)"),
        ("../greek_substrate/tools/citation_sweep.py", "READ ONLY - NEVER RUN", "the substrate's Greek citation sweep: "
         "the model for the quote binding and its tier-overclaim rule"),
        ("../greek_substrate/tools/collate.py", "READ ONLY - NEVER RUN", "the substrate's collation front end"),
    ] + ACTS_FACE + LIBS + c,
}
LANES["T3"] = {
    "attempt": "acts_p0_toolport_t3_a1",
    "pins": lambda c: [
        ("Acts/tools/_adapt_tools_acts.py", MIRROR + "; PROTECTED: never modify it; RUN only the mirror copy, as "
         "`python -B OUT\\mirror\\M8\\sp_durable\\Acts\\tools\\_adapt_tools_acts.py --stage OUT\\stage --extra-spec "
         "OUT\\spec_t3.py`, never with --install", "the orchestrator's installed Acts adapter: it reads its sources "
         "from the mirror's Rom\\tools"),
        ("Acts/tools/_adapt_tools_acts_spec.py", MIRROR + "; PROTECTED; the adapter imports it", "the installed base "
         "spec (lane T2's): the model of shape for yours"),
        ("Rom/tools/check_marks.py", SOURCE, "the Romans source of check_marks.py"),
        ("Rom/tools/normalize_greek_in_json.py", SOURCE, "the Romans source of the Greek normalizer"),
        ("Rom/tools/run_validator_suite.py", SOURCE, "the Romans source of the suite runner"),
        ("Rom/tools/_test_marks_tools_rom.py", SOURCE + " (RENAME)", "the Romans source of _test_marks_tools_acts.py"),
        ("Rom/tools/rom_lib.py", "READ ONLY - NEVER RUN; in ranges", "the Romans library the sources import"),
        ("Rom/tools/TOOLKIT.md", "READ in ranges, searching inside it by its exact path", "Romans' toolkit's own "
         "account: book facts, numbering, witnesses, fabrication classes and encoding notes"),
        ("Rom/pmarks_Rom.json", "READ, through a script of yours", "the Romans mark inventory: the model of the key "
         "set check_marks reads"),
    ] + [("Acts/tools/" + t, MIRROR + "; run only by the suite or the test", w) for t, w in (
        ("check_web_quotes.py", "a suite member (installed by T2)"),
        ("check_refs_mirror.py", "a suite member (installed by T2)"),
        ("check_universals.py", "a suite member (installed by T2)"),
        ("ngram7.py", "a suite member (installed by T2)"),
        ("cap_sweep.py", "a suite member (installed by T2)"),
        ("check_register.py", "a suite member (installed by T2)"),
        ("check_role_tokens.py", "a suite member (installed by T2)"),
        ("check_placeholders.py", "a suite member (installed by T2)"))] + [
        ("Acts/tools/check_brief_vs_suite.py", MIRROR + "; run only as --selftest against your staged suite",
         "the brief-versus-suite checker (installed by T2)"),
        ("Acts/acts_device_inventory.json", MIRROR + "; ngram7 reads it", "the Acts device inventory (lane D)"),
        ("../greek_substrate/tools/normalize_greek_in_json.py", "READ ONLY - NEVER RUN", "the substrate's Greek "
         "normalizer: the model for the byte tiers"),
    ] + ACTS_FACE + LIBS + c,
}
# fix-up round 1 of T3 (OW-40): T3's pins, with the adapter's use line naming both stage dirs, plus T3's spec as
# installed create-only at Acts/tool_candidates/spec_t3.a1.py (guarded_install_acts.py, guard CLEAR x7)
T3F_AD_USE = (MIRROR + "; PROTECTED: never modify it; RUN only the mirror copy, as `python -B "
              "OUT\\mirror\\M8\\sp_durable\\Acts\\tools\\_adapt_tools_acts.py --stage OUT\\stage0 --extra-spec "
              "OUT\\spec_t3.py` (the baseline, once) or `... --stage OUT\\stage --extra-spec OUT\\spec_t3.py`, never "
              "with --install")
LANES["T3F"] = {
    "attempt": "acts_p0_toolport_t3f_a1",
    "work": "closing three test gaps in a port of deterministic checking tools",
    "pins": lambda c: [("Acts/tool_candidates/spec_t3.a1.py", "READ; copy byte-exact to OUT\\spec_t3.py as your "
                        "starting spec", "the earlier lane's extra spec (stage residual 0; test 1898/1898; not "
                        "installed)")]
    + [(p[0], T3F_AD_USE, p[2]) if p[0] == "Acts/tools/_adapt_tools_acts.py" else p for p in LANES["T3"]["pins"](c)],
}
# the toolkit port; built only after the strategy is accepted and installed at Acts/book_strategy_Acts.md and T1/T3
# are installed (Romans' T4 pins both)
ACTS_INSTALLED_TOOLS = PORT_CANDIDATES + [
    "run_validator_suite.py", "citation_sweep.py", "normalize_greek_in_json.py", "check_marks.py",
    "_test_tools_acts.py", "_test_marks_tools_acts.py", "_adapt_tools_acts.py", "_adapt_tools_acts_spec.py",
    "_adapt_tools_acts_spec_t1.py", "_adapt_tools_acts_spec_t3.py"]
LANES["T4"] = {
    "attempt": "acts_p0_toolkit_t4_a1",
    "work": "porting a verification toolkit's generator and selfcheck onto the book's own bytes",
    "pins": lambda c: [
        ("Rom/tools/gen_toolkit_rom.py", "READ ONLY - NEVER RUN; read whole once", "the Romans toolkit generator"),
        ("Rom/tools/_toolkit_selfcheck.py", "READ ONLY - NEVER RUN; read whole once", "the Romans toolkit selfcheck"),
        ("Rom/tools/TOOLKIT.md", "READ, in ranges", "the Romans toolkit its generator wrote: the model of output"),
    ] + [(r, MIRROR + "; read through scripts of yours that print counts and short slices", w)
         for r, _u, w in ACTS_FACE] + [
        ("Acts/acts_stage_report.json", MIRROR, "the staging report"),
        ("Acts/acts_device_inventory.json", MIRROR, "the Acts device inventory (WEB face; offset zero, not identity)"),
        ("Acts/book_strategy_Acts.md", MIRROR, "the accepted strategy"),
        ("Acts/strategy_plan_Acts.json", MIRROR, "the accepted strategy's plan"),
        ("Acts/_validate_strategy_acts.py", MIRROR + "; never run", "the strategy validator"),
    ] + [("Acts/tools/" + t, MIRROR + "; read in ranges; run only by your selfcheck if its Romans model runs it",
          "an installed Acts tool the toolkit describes") for t in ACTS_INSTALLED_TOOLS] + [
        ("Acts/tools/acts_lib.py", MIRROR + "; your scripts may import it in place, running python -B; never run its "
         "selftest", LIBS[0][2]),
        ("../greek_substrate/tools/greek_lib.py", "READ in ranges; copy byte-exact to "
         "OUT\\mirror\\M8\\greek_substrate\\tools\\greek_lib.py; never call its load_* functions",
         "the Greek substrate library: nfc, strip_accents, skeleton"),
    ] + c,
}
# T4 fix-up round 1: V1 ngram7 described, the nine-tool gap closed, the five SP-only E-65 hits exempted
LANES["T4F"] = {
    "attempt": "acts_p0_toolkit_t4f_a1",
    "work": "finishing a verification toolkit's generator and selfcheck for the book's own bytes",
    "pins": lambda c: [
        ("Acts/tools/gen_toolkit_acts.py", MIRROR + "; also copy byte-exact to OUT\\gen_toolkit_acts.py as your "
         "starting generator", "T4's generator, as installed"),
        ("Acts/tools/_toolkit_selfcheck.py", MIRROR + "; also copy byte-exact to OUT\\_toolkit_selfcheck.py as your "
         "starting selfcheck", "T4's selfcheck, as installed"),
        ("Acts/tools/_test_ngram7_mask.py", MIRROR + "; read in ranges; never run", "the V1 mask test, as installed"),
        ("Acts/tools/_adapt_tools_acts_spec_ngm.py", MIRROR + "; read in ranges", "the extra spec that ported the "
         "mask test"),
        ("Rom/tools/ngram7.py", "READ in ranges; never run", "Romans' V1 source, for comparison only"),
    ] + [p for p in LANES["T4"]["pins"](c)],
}
def _selfcheck_sources():
    """The predecessor files the installed toolkit selfcheck's E-65 floor reads, copied from its source by ast."""
    import ast
    tree = ast.parse((SP / "Acts" / "tools" / "_toolkit_selfcheck.py").read_text(encoding="utf-8"))
    got = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id in ("PREDECESSOR_JSON", "PREDECESSOR_TOOLKITS"):
            got[node.targets[0].id] = tuple(ast.literal_eval(node.value))
    if set(got) != {"PREDECESSOR_JSON", "PREDECESSOR_TOOLKITS"} or not all(got.values()):
        raise SystemExit("build_launch: the selfcheck's predecessor lists could not be read")
    return list(got["PREDECESSOR_JSON"]) + list(got["PREDECESSOR_TOOLKITS"])


def _t4f2_pins(c):
    """T4F's pins with the selfcheck's own use line changed, plus every file the selfcheck reads (mirror == SP)."""
    over = {
        "Acts/tools/_toolkit_selfcheck.py": (MIRROR + "; also copy byte-exact to OUT\\_toolkit_selfcheck.py as your "
                                             "starting selfcheck", "T4F's selfcheck, as installed"),
        "Acts/tools/gen_toolkit_acts.py": (MIRROR + "; copy to OUT\\gen_toolkit_acts.py only if you must change it",
                                           "T4F's generator, as installed (it rewrote TOOLKIT.md byte for byte in SP)"),
        "Rom/tools/TOOLKIT.md": (MIRROR, "Romans' toolkit: a source the selfcheck's E-65 floor reads"),
    }
    pins, seen = [], set()
    for rel, use, why in LANES["T4F"]["pins"](c):
        if rel in over:
            use, why = over[rel]
        pins.append((rel, use, why))
        seen.add(rel)
    extra = [("Acts/tools/TOOLKIT.md", MIRROR + "; your broken copies are made from it, in OUT only",
              "the toolkit as installed (written in SP by the installed generator)"),
             ("Acts/Acts_web.usfm", MIRROR + "; never read beyond what the selfcheck reads", "the WEB member verbatim")]
    extra += [(r, MIRROR + "; never read it yourself", "a predecessor file the selfcheck's E-65 floor reads")
              for r in _selfcheck_sources()]
    return pins + [p for p in extra if p[0] not in seen]


# T4 fix-up round 2 of 2: the TOOLKIT.md floor excuses only spans the selfcheck asserts against its own re-derivation
LANES["T4F2"] = {
    "attempt": "acts_p0_toolkit_t4f2_a1",
    "work": "finishing a verification toolkit's selfcheck for the book's own bytes",
    "pins": _t4f2_pins,
}
# the two blind toolkit reviews (OW-19): K1 by the bytes, K2 by the code; templates ported from Romans' by
# gen_k_templates.py (counted, exact substitutions)
K_READ = "READ, through scripts of yours that print counts and short slices"
K2_EXTRA = ["acts_lib.py", "_toolkit_selfcheck.py", "gen_toolkit_acts.py", "_test_ngram7_mask.py",
            "_adapt_tools_acts_spec_ngm.py"]
LANES["K1"] = {
    "attempt": "acts_toolkit_review_k1_a1",
    "work": "checking, against the book's own bytes, the figures and rules of a verification toolkit",
    "pins": lambda c: [
        ("Acts/tools/TOOLKIT.md", K_READ, "the toolkit under review"),
    ] + [(r, K_READ, w) for r, _u, w in ACTS_FACE] + [
        ("Acts/Acts_web.usfm", "READ, through scripts of yours", "the WEB source the clean extract was cut from"),
        ("Acts/acts_stage_report.json", "READ", "the staging report the Data files table cites"),
        ("Acts/acts_device_inventory.json", "READ, through scripts of yours", "the Acts device inventory (WEB face; "
         "ref offset zero, not identity)"),
        ("Acts/book_strategy_Acts.md", "READ, through scripts of yours", "the reconciled strategy"),
        ("Acts/strategy_plan_Acts.json", "READ", "the reconciled strategy's plan"),
        ("Acts/_validate_strategy_acts.py", "READ; RUN only as `python -B SP\\Acts\\_validate_strategy_acts.py --md "
         "SP\\Acts\\book_strategy_Acts.md --plan SP\\Acts\\strategy_plan_Acts.json` (it writes nothing)",
         "the strategy validator"),
        ("Acts/tools/acts_lib.py", "READ; your scripts may import it in place, running python -B; never run its "
         "selftest", LIBS[0][2]),
        ("../greek_substrate/tools/greek_lib.py", "READ in ranges; acts_lib loads it by exact path; never call its "
         "load_* functions and never run it", "the Greek substrate library: nfc, strip_accents, skeleton"),
    ] + c,
}
LANES["K2"] = {
    "attempt": "acts_toolkit_review_k2_a1",
    "work": "checking, against the tools' source code, the contracts a verification toolkit states for its tools",
    "pins": lambda c: [
        ("Acts/tools/TOOLKIT.md", "READ in ranges", "the toolkit under review"),
    ] + [("Acts/tools/" + t, "READ ONLY - NEVER RUN; in ranges", "an installed Acts tool the toolkit describes")
         for t in ACTS_INSTALLED_TOOLS + K2_EXTRA] + [
        ("../greek_substrate/tools/greek_lib.py", "READ ONLY - NEVER RUN; in ranges", "the Greek substrate library "
         "acts_lib loads by exact path: nfc, strip_accents, skeleton, collate_greek"),
        ("Acts/acts_device_inventory.json", "READ, through scripts of yours", "the device inventory ngram7.py reads "
         "its keys and attribution lines from"),
        ("campaign/_cure_verification.py", "READ ONLY - NEVER RUN; in ranges", "a tool a standing rule names"),
        ("campaign/_launch_message_check.py", "READ ONLY - NEVER RUN; in ranges", "a tool a standing rule names"),
    ] + c,
}
# K1C: K1 stopped at its own hard stop after section 3 (an empty inline-Python run); this finishes sections 4-6
K1_REC = ("toolkit_review_k1.json", "final_message.md", "k1_measured.json", "k1_strategy.json", "k1_numbers.json",
          "k1_findings.json", "k1_util.py", "k1_probe.py", "k1_probe2.py", "k1_measure.py", "k1_strategy.py",
          "k1_numbers.py", "k1_write.py")
LANES["K1C"] = {
    "attempt": "acts_toolkit_review_k1c_a1",
    "work": "checking, against the book's own bytes, the figures and rules of a verification toolkit",
    "pins": lambda c: [
        ("Acts/phase0_lanes/BRIEF_K1.md", "READ whole", "K1's brief: sections 4-6, the verdict rule and the hard "
         "stops bind you"),
    ] + [("Acts/toolkit_review/k1_e1/" + f, "READ, through scripts of yours; never run it in place; a script may be "
          "copied into OUT and fixed there" if f.endswith(".py") else "READ, through scripts of yours",
          "K1's record (sections 1-3 done; K1-D1 and K1-D2 stand)") for f in K1_REC] + [
        ("Acts/acts_start_readiness.v1.json", "READ, through scripts of yours", "the readiness record the toolkit's "
         "Lenses line cites"),
    ] + [p for p in LANES["K1"]["pins"](c) if p[0] not in ("Acts/phase0_lanes/BRIEF_K1.md",)],
}
# KC: the one blind confirm lane OW-40 requires after the orchestrator's TOOLKIT.md fix (eleven corrections, one note)
KC_TOOLS = ("run_validator_suite.py", "check_refs_mirror.py", "check_marks.py", "check_tiling.py",
            "_test_marks_tools_acts.py", "normalize_greek_in_json.py", "citation_sweep.py", "_toolkit_selfcheck.py")
LANES["KC"] = {
    "attempt": "acts_toolkit_confirm_kc_a1",
    "work": "confirming, against the book's own bytes and the tools' source, corrections made to a verification "
            "toolkit",
    "pins": lambda c: [
        ("Acts/toolkit_review/toolkit_corrections.v1.json", "READ whole", "the corrections file (eleven exact "
         "corrections and one tier note)"),
        ("Acts/tools/TOOLKIT.md", "READ, through scripts of yours that print counts and short slices",
         "the toolkit after the fix"),
        ("Acts/tools/TOOLKIT.md.pre_725ff6ac99b8", "READ, through scripts of yours", "the toolkit before the fix"),
        ("Acts/tools/gen_toolkit_acts.py", "READ ONLY - NEVER RUN; in ranges", "the generator that applies the "
         "corrections"),
    ] + [("Acts/tools/" + t, "READ ONLY - NEVER RUN; in ranges", "a tool a correction describes") for t in KC_TOOLS] + [
        ("Acts/Acts_rp.txt", K_READ, "the primary Greek witness (RP)"),
        ("Acts/Acts_sbl.txt", K_READ, "the secondary Greek witness (SBLGNT)"),
        ("Acts/Acts_web_clean.txt", K_READ, "the WEB extract"),
        ("Acts/strategy_plan_Acts.json", "READ, through scripts of yours", "the plan whose two dispositions the "
         "tier note qualifies"),
        ("Acts/strategy_candidate/a2_scripts/measure_a2_acts.py", "READ ONLY - NEVER RUN; in ranges", "the "
         "measurement script the plan's dispositions cite"),
        ("Acts/tools/acts_lib.py", "READ; your scripts may import it in place, running python -B; never run its "
         "selftest", LIBS[0][2]),
        ("../greek_substrate/tools/greek_lib.py", "READ in ranges; acts_lib loads it by exact path; never call its "
         "load_* functions and never run it", "the Greek substrate library: nfc, strip_accents, skeleton"),
    ] + c,
}
# W0: Romans' writer tooling (eight files) ported onto Acts' strategy and bytes; proven in an OUT mirror
W0_ROM = (("_validate_writer_part_rom.py", "the Romans part validator"),
          ("_test_validate_writer_part_rom.py", "its must-fail harness"),
          ("BRIEF_W.template.md", "the Romans writer brief template"),
          ("build_writer_launch.py", "the Romans writer brief builder"),
          ("append_launch_row.py", "the Romans writer launch-receipt script"),
          ("append_landing_row.py", "the Romans writer landing-receipt script"),
          ("gen_receipt_scripts.py", "the counted-replacement generator Romans used to port its receipt scripts"),
          ("combine_rom_writer.py", "the Romans part-row combiner"))
W0_SUITE = ("run_validator_suite.py", "check_tiling.py", "citation_sweep.py", "normalize_greek_in_json.py",
            "check_web_quotes.py", "check_refs_mirror.py", "check_marks.py", "check_universals.py", "ngram7.py",
            "cap_sweep.py", "check_register.py", "check_role_tokens.py", "check_placeholders.py")
LANES["W0"] = {
    "attempt": "acts_writer_tooling_w0_a1",
    "work": "porting a part validator, its must-fail harness, a writer brief builder, receipt scripts and a row "
            "combiner onto the book's own strategy and bytes",
    "pins": lambda c: [
        ("Rom/writer_lanes/" + f, "READ ONLY - NEVER RUN; read whole once, in consecutive ranges of at most 120 lines",
         w) for f, w in W0_ROM
    ] + [
        ("Rom/book_strategy_Rom.md", "READ the §6, §9 and §10 ranges only", "Romans' strategy: the model the Romans "
         "validator implements"),
    ] + [(r, MIRROR + "; read through scripts of yours that print counts and short slices", w)
         for r, _u, w in ACTS_FACE] + [
        ("Acts/acts_device_inventory.json", MIRROR, "the Acts device inventory (WEB face; offset zero, not identity)"),
        ("Acts/tools/TOOLKIT.md", MIRROR + "; read in ranges", "the Acts verification toolkit (selfcheck GREEN)"),
        ("Acts/book_strategy_Acts.md", MIRROR + "; read whole once", "the BINDING Acts strategy: §6 unit types, §9 "
         "parts, §10 self-checks C1-C15"),
        ("Acts/strategy_plan_Acts.json", MIRROR, "the Acts strategy plan: parts, cal_no_onset, parents, zones"),
        ("Acts/phase0_lanes/build_launch.py", MIRROR + "; never run; your builder imports the mirror copy",
         "the Acts Phase 0 builder: MESSAGE, write_once, sha, LEDGER, common, _grant, STOPS, M8 and the imports"),
    ] + [("campaign/" + f, MIRROR + "; run only on mirror paths", w) for f, w in (
        ("_inflight_pin_guard.py", "the in-flight pin guard (the builder imports lands from it)"),
        ("m8_execution_efficiency.py", "the efficiency launch contract (worker_block)"),
        ("_brief_pin_check.py", "the brief pin check"),
        ("_launch_message_check.py", "the E-62 launch-message check"))
    ] + [("Acts/tools/" + t, MIRROR + "; read in ranges; run only on fixtures in the mirror",
          "an installed Acts tool the writer tooling calls or pins") for t in W0_SUITE] + [
        ("Acts/tools/acts_lib.py", MIRROR + "; your code imports the mirror copy, running python -B; never run its "
         "selftest", LIBS[0][2]),
        ("../greek_substrate/tools/greek_lib.py", "READ in ranges; copy byte-exact to "
         "OUT\\mirror\\M8\\greek_substrate\\tools\\greek_lib.py; never call its load_* functions",
         "the Greek substrate library acts_lib loads"),
    ] + c,
}
# the strategy a2 reconcile draft; the checks were installed create-only at Acts/strategy_candidate/checks/
LANES["A2"] = {
    "attempt": "acts_strategy_a2_a1",
    "work": "reconciling a plan for how the book divides into units with two independent checks of it",
    "pins": lambda c: [
        ("Acts/strategy_candidate/book_strategy_Acts.a1.md", "READ in ranges, through scripts of yours",
         "the candidate strategy (a1)"),
        ("Acts/strategy_candidate/strategy_plan_Acts.a1.json", "READ", "the candidate's plan (a1)"),
        ("Acts/strategy_candidate/checks/strategy_check_c1.json", "READ whole", "the blind check by the bytes (C1)"),
        ("Acts/strategy_candidate/checks/strategy_check_c2.json", "READ whole", "the blind check by the text (C2)"),
        ("Acts/strategy_candidate/checks/c2_independent_reading.json", "READ, through scripts of yours",
         "C2's own reading, written before it opened the candidate"),
        ("Acts/_validate_strategy_acts.py", "READ; RUN only as `python -B SP\\Acts\\_validate_strategy_acts.py --md "
         "OUT\\book_strategy_Acts.a2.md --plan OUT\\strategy_plan_Acts.a2.json` (it writes nothing)",
         "the strategy validator"),
        ("Acts/acts_device_inventory.json", "READ, through scripts of yours", "the Acts device inventory"),
        ("Rom/strategy_candidate/a2_scripts/make_a2_rom.py", "READ ONLY - NEVER RUN", "the Romans a2 script: the "
         "model of method only"),
    ] + [(r, "READ, through scripts of yours that print counts and short slices", w) for r, _u, w in ACTS_FACE]
      + LIBS_INPLACE + [
        ("Acts/acts_start_readiness.v1.json", "READ whole", "the prepared scrutiny targets"),
        ("campaign/hardness_batch_02.json", "READ lines 242-278 only", "the Acts hardness entry"),
    ] + c,
}
# the two blind strategy checks (OW-19); built only after S landed and its candidate was installed, byte-exact and
# create-only, at Acts/strategy_candidate/ (guarded_install_acts.py, guard CLEAR x14)
CAND_MD = "Acts/strategy_candidate/book_strategy_Acts.a1.md"
CAND_PLAN = "Acts/strategy_candidate/strategy_plan_Acts.a1.json"
LIBS_INPLACE = [
    ("Acts/tools/acts_lib.py", "READ in ranges; your scripts may import it in place, running python -B; never run its "
     "selftest", LIBS[0][2]),
    ("../greek_substrate/tools/greek_lib.py", "READ in ranges; acts_lib loads it at import time; never call its load_* "
     "functions yourself", "the Greek substrate library: nfc, strip_accents, skeleton, bounded_find"),
]
LANES["C1"] = {
    "attempt": "acts_strategy_check_c1_a1",
    "work": "checking, against the book's own bytes, a plan for how it divides into units for later annotation",
    "pins": lambda c: [
        (CAND_MD, "READ, through scripts of yours", "the candidate strategy"),
        (CAND_PLAN, "READ", "the candidate's plan"),
        ("Acts/_validate_strategy_acts.py", "RUN only as `python -B SP\\Acts\\_validate_strategy_acts.py --md "
         "SP\\Acts\\strategy_candidate\\book_strategy_Acts.a1.md --plan "
         "SP\\Acts\\strategy_candidate\\strategy_plan_Acts.a1.json` (it writes nothing); READ", "the strategy validator"),
        ("Acts/acts_device_inventory.json", "READ, through scripts of yours", "the Acts device inventory (lane D), "
         "with its for_fable_end_review items"),
    ] + [(r, "READ, through scripts of yours that print counts and short slices", w) for r, _u, w in ACTS_FACE]
      + LIBS_INPLACE + [
        ("Acts/acts_start_readiness.v1.json", "READ whole", "the prepared scrutiny targets and lens kinds"),
        ("campaign/hardness_batch_02.json", "READ lines 242-278 only", "the Acts hardness entry and its boundary "
         "risks"),
    ] + c,
}
LANES["C2"] = {
    "attempt": "acts_strategy_check_c2_a1",
    "work": "checking, against a first-hand reading of the book's text, a plan for how it divides into units for "
            "later annotation",
    "pins": lambda c: [(r, "READ, through scripts of yours, in Stage A", w) for r, _u, w in ACTS_FACE[:4]]
      + [(r, "READ", w) for r, _u, w in ACTS_FACE[4:]] + LIBS_INPLACE + [
        (CAND_MD, "READ in Stage B only, through scripts of yours", "the candidate strategy"),
        (CAND_PLAN, "READ in Stage B only", "the candidate's plan"),
        ("campaign/hardness_batch_02.json", "READ lines 242-278 only, in Stage B only", "the Acts hardness entry, "
         "with its contested readings"),
        ("Acts/acts_start_readiness.v1.json", "READ whole, in Stage B only", "the prepared scrutiny targets"),
    ] + c,
}


# Lanes LX1-LX3 (Acts/p0_scripts/add_lanes_lx_acts.py): the blind checks of Acts' lexical_layer.py copy (OW-45), the
# selftest-only 24:7 option included, on the model of Matt/phase0_lanes. "workdir": a scratch build folder beside OUT,
# {{WORK}} in the template; products there derive from lexical_substrate and are never committed.
_RO = "READ ONLY - NEVER RUN"
LX_COMMON = [
    ("Acts/lexical_port/PORT_RECORD.v2.json", "READ", "the generator's record of the candidate: what it claims"),
    ("Acts/decision_trail/acts_24_7_word_data.v1.md", "READ", "why 24:7 has no word data, and the ruling on the option"),
    ("Acts/Acts_rp.txt", _RO + "; hash its raw bytes", "Acts' primary staged witness"),
    ("Acts/Acts_sbl.txt", _RO + "; hash its raw bytes", "Acts' secondary staged witness"),
    ("Acts/owner_inputs/lexical_candidates.v1.json", _RO + "; hash its raw bytes", "the licences file the tool opens "
     "for Acts"),
    ("../lexical_substrate/STAGING_RECEIPT.v1.json", "READ, through a script of yours", "the staging receipt of the "
     "lexical substrate"),
]
LX1_PINS = [
    ("Acts/lexical_port/lexical_layer.py", _RO + "; read in ranges and diff by script", "the CANDIDATE copy"),
    ("Rev/lexical/lexical_layer.py", _RO + "; read in ranges and diff by script", "Revelation's installed tool, the "
     "source of the copy"),
    ("Rev/lexical/INSTALL_RECEIPT.v1.json", "READ", "Revelation's install receipt, which pins the source"),
    ("Rev/Rev_rp.txt", _RO + "; hash its raw bytes", "Revelation's primary staged witness"),
    ("Rev/Rev_sbl.txt", _RO + "; hash its raw bytes", "Revelation's secondary staged witness"),
    ("Rom/Rom_rp.txt", _RO + "; hash its raw bytes", "Romans' primary staged witness"),
    ("Rom/Rom_sbl.txt", _RO + "; hash its raw bytes", "Romans' secondary staged witness"),
    ("Rev/owner_inputs/lexical_candidates.v1.json", _RO + "; hash its raw bytes", "Revelation's licences file"),
    ("Acts/acts_stage_report.json", "READ", "Acts' staging report, which records its witnesses' digests"),
    ("../lexical_substrate/A_rp_parsed_nt/ACT.csv", _RO + "; hash its raw bytes", "the set A file the Acts row names"),
    ("../lexical_substrate/B_sblgnt_morphgnt_nt/65-Ac-morphgnt.txt", _RO + "; hash its raw bytes", "the set B file "
     "the Acts row names"),
]
LX2_PINS = [
    ("Acts/lexical_port/lexical_layer.py", "RUN only by the commands the brief names, from its pinned path or a "
     "byte-identical copy in OUT; never modify it", "the CANDIDATE copy"),
    ("Rev/phase0_landed/X1B/ruling_x1b.json", "READ, through a script of yours", "Revelation's pinned ruling; its "
     "decision D1 names the undecoded codes accepted by declaration and bans a guessed decode"),
]
LANES["LX1"] = {
    "attempt": "acts_lexical_install_lx1_a1",
    "work": "checking a per-book copy of a deterministic lexical tool, by its bytes and code",
    "pins": lambda c: LX1_PINS + LX_COMMON + c,
}
LANES["LX2"] = {
    "attempt": "acts_lexical_install_lx2_a1", "workdir": True,
    "work": "checking a per-book copy of a deterministic lexical tool, by running it",
    "pins": lambda c: LX2_PINS + LX_COMMON + c,
}
LANES["LX3"] = {
    "attempt": "acts_lexical_codes_lx3_a1", "workdir": True,
    "work": "confirming, by running a deterministic lexical tool, that its undecoded parse codes are honestly undecoded",
    "pins": lambda c: LX2_PINS + LX_COMMON + c,
}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def write_once(p, data):
    if p.exists() and p.read_bytes() != data:
        raise SystemExit("REFUSED: %s exists and differs" % p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lane", required=True, choices=sorted(LANES))
    ap.add_argument("--execution", type=int, default=1,
                    help="N > 1 writes BRIEF_<L>_e<N>.md and launch_message_<L>_e<N>.txt naming execution #e<N>")
    args = ap.parse_args()
    L, N = args.lane, args.execution
    if N < 1:
        raise SystemExit("REFUSED: --execution must be >= 1")
    # 2026-12-09: T3F launched before append_launch_row.py knew it, so its row lagged its launch by 39 s. Refuse a lane
    # the appender cannot record, before any brief or message is written.
    appender = (HERE / "append_launch_row.py").read_text(encoding="utf-8")
    if ('    "%s": (' % L) not in appender and ('LANES["%s"] = (' % L) not in appender:
        raise SystemExit("REFUSED: append_launch_row.py has no LANES entry for %s; add it (with PRODUCER and CATCHER) "
                         "before building" % L)
    tpl_path = HERE / ("BRIEF_%s.template.md" % L)
    if not tpl_path.is_file():
        raise SystemExit("REFUSED: lane %s has no template yet" % L)
    grant, rng, authority = _grant()
    spec = LANES[L]
    pins = spec["pins"](common(grant, rng))
    tag = "" if N == 1 else "_e%d" % N
    out = SCR / ("lane_" + L + tag)
    work = SCR / ("work_" + L + tag)
    rows = ["| input | sha256 |", "|---|---|"]
    uses = ["", "How you may use each input:", ""]
    for rel, use, what in pins:
        p = (SP / rel).resolve()
        win = "SP\\" + rel.replace("/", "\\")
        rows.append("| `%s` | `%s` |" % (win, sha(p.read_bytes())))
        uses.append("- `%s`: %s. %s." % (win, use, what[0].upper() + what[1:]))
    eff = worker_block(M8)
    tpl = tpl_path.read_text(encoding="utf-8")
    for k, v in ZONE_TEXT.items():
        tpl = tpl.replace(k, v)
    body = (tpl.replace("{{SP}}", str(SP)).replace("{{M8}}", str(M8)).replace("{{OUT}}", str(out))
            .replace("{{WORK}}", str(work))
            .replace("{{GRANT}}", grant).replace("{{PINS}}", "\n".join(rows + uses))
            .replace("{{EFFICIENCY}}", eff + "EFFICIENCY-OUT: %s\n" % out))
    if "{{" in body:
        raise SystemExit("REFUSED: an unfilled placeholder remains")
    if N > 1:
        e1 = "execution `%s#e1`." % spec["attempt"]
        if body.count(e1) != 1 or body.count("#e1") != 1:
            raise SystemExit("REFUSED: the template must name %s#e1 exactly once" % spec["attempt"])
        prev = "%s#e%d" % (spec["attempt"], N - 1)
        recs = [json.loads(x) for x in REC.read_text(encoding="utf-8").splitlines() if x.strip()]
        land = [r for r in recs if lands(r) and prev in (r.get("execution_id"), r.get("amends_execution_id"))]
        why = [v for k, v in STOPS.items() if len(land) == 1 and str(land[0].get("outcome") or "").startswith(k + " ")]
        if len(why) != 1:
            raise SystemExit("REFUSED: %s needs exactly one landing row whose outcome opens with one of: %s"
                             % (prev, ", ".join(STOPS)))
        body = body.replace(e1, "execution `%s#e%d`. This is a relaunch: execution #e%d was %s and landed no "
                                "deliverable, so OUT starts empty and nothing of #e%d's is yours to use."
                            % (spec["attempt"], N, N - 1, why[0], N - 1))
    brief = HERE / ("BRIEF_%s%s.md" % (L, tag))
    write_once(brief, body.encode("utf-8"))
    bsha = sha(brief.read_bytes())
    msg = MESSAGE.format(authority=authority, brief=str(brief), sha=bsha, work=spec.get("work", WORK),
                         efficiency=eff, out=str(out))
    mfile = SCR / ("launch_message_%s%s.txt" % (L, tag))
    write_once(mfile, msg.encode("utf-8"))
    out.mkdir(parents=True, exist_ok=True)
    if spec.get("workdir"):
        work.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONUTF8="1")
    run = lambda *a: subprocess.run([sys.executable, "-B", *a], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                    encoding="utf-8", env=env)
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "Acts", "--message", str(mfile))
    print(json.dumps({"lane": L, "attempt": spec["attempt"], "execution": N, "brief": str(brief), "brief_sha256": bsha,
                      "pins": len(pins), "message": str(mfile), "message_sha256": sha(mfile.read_bytes()),
                      "brief_pin_check": json.loads(pc.stdout)["verdict"],
                      "launch_message_check": json.loads(lm.stdout)["verdict"],
                      "launch_message_gaps": json.loads(lm.stdout)["gaps"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
