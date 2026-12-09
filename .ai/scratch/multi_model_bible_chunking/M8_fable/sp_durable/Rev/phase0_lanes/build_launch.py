#!/usr/bin/env python3
"""Build one Revelation Phase 0 lane's brief and launch message from its template, with the pin table MEASURED from disk.

Ported 2026-12-09 from Rom/phase0_lanes/build_launch.py (its current state, digest recorded in the Revelation log; itself
from John's, 1Cor's and Daniel's) by Rev/p0_scripts/port_build_launch.py. What changed, beyond the book constants:
  - the exception set: SBLGNT alone prints 12:18 (the standing clause, third person), which WEB and RP print at the
    head of 13:1 in the first person, so SBLGNT's 13:1 lacks that clause (web_greek_offset_map.json, 2 zones:
    sbl_only_verse and sbl_split_remainder). Romans' doxology zone and empty WEB marker do not exist in Revelation;
  - every lane (D, T2, S, T1, T3, C1, C2, T4, W0, K1, K2) is defined at once; a lane is built only when its template
    exists;
  - the zone sentences ({{ZONES}}, {{SPLIT}}, {{PMARKS}}) are derived at build time from web_greek_offset_map.json
    and pmarks_Rev.json (John's corrective for describing a measured set by its range, kept);
  - the sources and models are Romans' (Greek-bound, carrying John's and Romans' review-round amendments);
  - SCR is this session's scratchpad.
The launch message, the efficiency worker block, the EFFICIENCY-OUT line, the pin-row shape, the write-once rule, the
relaunch rule and both checkers are Romans', unchanged; the message check runs as `--book Rev`.

The brief's pin rows are the two-column shape `_brief_pin_check.py` parses: | `SP\\<path>` | `<64 hex>` |. The use line
for each input sits in a separate list that carries no digest. The script is not the last command before a launch: the
prelaunch gate is (E-69).

usage: build_launch.py --lane D|T2|S|T1|T3|C1|C2|T4|W0|K1|K2 [--execution N]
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
REC = SP / "Rev" / "rev_phase0_attempt_receipts.jsonl"
STOPS = {"FAILED_BY_RUNTIME_WATCHDOG": "stopped by the runtime watchdog",
         "FAILED_BY_API_SESSION_LIMIT": "stopped by the account's API session limit",
         "FAILED_BY_API_WEEKLY_LIMIT": "stopped by the account's API weekly limit",
         # 2026-12-09: the orchestrator typed a brief digest into the TA2 prompt instead of copying the gate's
         # PROMPT block; the lane hard-stopped before reading its brief, as every brief requires.
         "STOPPED_ON_BRIEF_DIGEST_MISMATCH": "hard-stopped before reading its brief, because the launch prompt "
                                             "the orchestrator sent carried a wrong brief digest (E-62 breach)"}
SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0")
MIRROR = "READ; copy byte-exact to the same relative path under OUT\\mirror\\M8\\sp_durable"


def _runs(refs):
    """Compress Rev.C.V refs into C:V and C:V-V runs of consecutive verses within one chapter."""
    out = []
    for c, v in sorted(tuple(int(x) for x in r.split(".")[1:]) for r in refs):
        if out and c == out[-1][2] and v == out[-1][3] + 1:
            out[-1][2:] = [c, v]
        else:
            out.append([c, v, c, v])
    return [("%d:%d" % (a, b)) if (a, b) == (c, d) else ("%d:%d-%d" % (a, b, d)) if a == c else
            ("%d:%d-%d:%d" % (a, b, c, d)) for a, b, c, d in out]


def _zone_text():
    """Every zone sentence of the briefs and pins, MEASURED from web_greek_offset_map.json and pmarks_Rev.json."""
    om = json.loads((SP / "Rev" / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    pm = json.loads((SP / "Rev" / "pmarks_Rev.json").read_text(encoding="utf-8"))
    kinds = {}
    for z in om["zones"]:
        assert z["offset"] == 0, z
        kinds.setdefault(z["kind"], []).append(z["ref"])
    assert set(kinds) == {"sbl_only_verse", "sbl_split_remainder"}, sorted(kinds)
    only, rem = kinds["sbl_only_verse"], kinds["sbl_split_remainder"]
    assert sorted(only) == sorted(pm["sbl_only_verses"]) and sorted(rem) == sorted(pm["sbl_split_remainder"])
    o_runs, r_runs = _runs(only), _runs(rem)
    assert o_runs == ["12:18"] and r_runs == ["13:1"], (o_runs, r_runs)
    zones = ("Numbering is at offset zero in every WEB verse, but it is NOT identity: `web_greek_offset_map.json` "
             "declares `identity_throughout: %s` and `ref_offset_zero_throughout: %s`, with %d zones. %d is "
             "`sbl_only_verse` (%s: SBLGNT prints a verse there that WEB and RP do not number). %d is "
             "`sbl_split_remainder` (%s: SBLGNT's verse lacks the clause that WEB and RP print at its head). A WEB ref is "
             "the RP ref, and the SBLGNT ref for every WEB verse. A bare, web: or rp: citation of %s names no verse; an "
             "sbl: citation of %s is real. No dual is written anywhere."
             % (str(om["identity_throughout"]).lower(), str(om["ref_offset_zero_throughout"]).lower(), len(om["zones"]),
                len(only), o_runs[0], len(rem), r_runs[0], o_runs[0], o_runs[0]))
    split = ("The 12:18 / 13:1 split: SBLGNT's %s reads the standing clause in the third person (kai estathe, 'and he "
             "stood on the sand of the sea'). WEB and RP print that clause at the head of %s in the first person (RP "
             "estathen; WEB 'Then I stood', whose footnote reads 'NU reads he stood'). SBLGNT's %s therefore opens at "
             "kai eidon. Whether the clause closes the dragon narrative or opens the beast vision is a strategy "
             "question, not a staging fact." % (o_runs[0], r_runs[0], r_runs[0]))
    t = pm["tally"]
    pmarks = ("`pmarks_Rev.json` carries:\n"
              "  - %d RP verse-start pilcrows, plus %d mid-verse pilcrows in %d verses (one before 'Tade legei' in each "
              "of the seven letters, two in each of 7:5-8; 2:1 and 3:1 carry no verse-start pilcrow);\n"
              "  - %d WEB paragraph starts, plus %d mid-verse starts;\n"
              "  - SBLGNT critical-sign sites at %d verses;\n"
              "  - %d verses where RP and SBLGNT differ after skeletonisation;\n"
              "  - %d WEB footnote verses."
              % (t["rp_paragraph_starts"], t["rp_paragraph_midverse_sites"], t["rp_paragraph_midverse"],
                 t["web_paragraph_starts"], t["web_paragraph_midverse"], t["sbl_variant_site_verses"],
                 t["rp_sbl_difference_verses"], t["web_footnote_verses"]))
    return {"{{ZONES}}": zones, "{{SPLIT}}": split, "{{PMARKS}}": pmarks}


ZONE_TEXT = _zone_text()
REV_FACE = [
    ("Rev/Rev_rp.txt", MIRROR, "the primary Greek witness: Byzantine RP, one verse per line `Rev.C.V<TAB>text`, 404 "
     "verses (no 12:18; its 13:1 opens with the standing clause); pilcrows removed and recorded in pmarks_Rev.json"),
    ("Rev/Rev_sbl.txt", MIRROR, "the secondary Greek witness: SBLGNT, one verse per line, 405 verses (it alone prints "
     "12:18); its inline critical signs U+2E00-U+2E03 are kept"),
    ("Rev/Rev_web_clean.txt", MIRROR, "the WEB text, cleaned from Rev_web.usfm by _stage_phase0_rev.py: chapter "
     "banners, `[v] N` verse lines, `¶` paragraph lines and poetry continuation lines (no empty verse marker)"),
    ("Rev/pmarks_Rev.json", MIRROR, "the mark evidence: RP pilcrows (verse-start and mid-verse), WEB paragraph starts, "
     "SBLGNT sign sites, RP/SBL skeleton differences, WEB footnote verses, the SBLGNT-only 12:18 and its split "
     "remainder 13:1"),
    ("Rev/web_greek_offset_map.json", MIRROR, "the WEB/Greek crosswalk: ref offset zero throughout but NOT identity; "
     "its zones are 12:18, printed by SBLGNT alone, and 13:1, SBLGNT's split remainder"),
    ("Rev/verse_inventory.json", MIRROR, "the verse counts per chapter, declared on the WEB face (404 in 22 chapters)"),
    ("Rev/web_greek_verse_check.json", MIRROR, "per-chapter WEB, RP and SBL counts"),
]
LIBS = [
    ("Rev/tools/rev_lib.py", MIRROR + "; your code imports the mirror copy, running python -B; never run its "
     "selftest (the orchestrator ran it: 30/30 GREEN)",
     "the Revelation library: verse order, faces, refs, the 12:18 and 13:1 zones, witness loaders, collation and the "
     "Greek skeleton"),
    ("../greek_substrate/tools/greek_lib.py", MIRROR + " (that is, OUT\\mirror\\M8\\greek_substrate\\tools); READ in "
     "ranges; never call its load_* functions", "the Greek substrate library rev_lib re-exports: nfc, strip_accents, "
     "skeleton, bounded_find, collate_greek"),
]
SOURCE = "READ ONLY - NEVER RUN; " + MIRROR[len("READ; "):] + " (your adapter reads the copy)"
PORT_CANDIDATES = ["check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py",
                   "check_register.py", "check_role_tokens.py", "check_tiling.py", "check_placeholders.py",
                   "check_brief_vs_suite.py", "ngram7.py", "_punct_boundary_sweep.py", "check_atomic_isolation.py",
                   "sweep.py", "_audit_book_token_transform.py"]
COMMON = [
    ("campaign/grader_models.v1.json", "READ", "the grader carrier: the OW-25 fallback model and its statement"),
    ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block "
     "names"),
    ("../ERROR_PATTERN_LEDGER.v1.md", "READ lines 3412-3434 and 3974-4012 only", "the M8 ledger: OW-36, the owner's "
     "grant for this book (lines 3412-3434), and OW-42, Revelation's Fable mesh (lines 3974-4012)"),
]
K2_TOOLS = [  # every tool TOOLKIT.md's "Staged tools" section names, with the adapter and its specs
    ("run_validator_suite.py", "the suite runner"), ("citation_sweep.py", "the citation sweep"),
    ("normalize_greek_in_json.py", "the Greek normalizer"), ("check_marks.py", "the mark checker"),
    ("check_role_tokens.py", "the role-token member"), ("check_brief_vs_suite.py", "the brief-versus-suite checker"),
    ("check_placeholders.py", "the placeholder member"), ("ngram7.py", "the 7-gram member"),
    ("cap_sweep.py", "the whole-chapter cap sweep"), ("rev_lib.py", "the shared library"),
    ("_toolkit_selfcheck.py", "the toolkit selfcheck"), ("_test_tools_rev.py", "the T1 fixture test"),
    ("_test_marks_tools_rev.py", "the T3 fixture test"), ("check_web_quotes.py", "a suite member"),
    ("check_refs_mirror.py", "a suite member"), ("check_universals.py", "a suite member"),
    ("check_register.py", "a suite member"), ("check_tiling.py", "a tool named in the toolkit"),
    ("sweep.py", "a tool named in the toolkit"), ("check_atomic_isolation.py", "a tool named in the toolkit"),
    ("_punct_boundary_sweep.py", "a tool named in the toolkit"),
    ("_audit_book_token_transform.py", "a tool named in the toolkit"),
    ("_adapt_tools_rev.py", "the adapter that ported the tools"), ("_adapt_tools_rev_spec.py", "its base spec"),
    ("_adapt_tools_rev_spec_t1.py", "lane T1's extra spec"), ("_adapt_tools_rev_spec_t3.py", "lane T3's extra spec"),
]
REVLIB_USE = ("READ; you may import it in place, running python -B; never run its selftest", "the Revelation library: verse "
              "order, faces, refs, the 12:18 and 13:1 zones, witness loaders and the Greek skeleton")
GREEK_READ = ("../greek_substrate/tools/greek_lib.py", "READ in ranges; rev_lib loads it at import time; never call its "
              "load_* functions", "the Greek substrate library")
LANES = {
    "D": {
        "attempt": "rev_p0_device_inventory_a1",
        "pins": [
            ("Rom/_build_device_inventory_rom.py", "READ ONLY - NEVER RUN; in ranges",
             "Romans' builder: the model of form, not of content"),
            ("Rom/rom_device_inventory.json", "READ, through a script of yours",
             "the Romans inventory it wrote: the model of the key set"),
            ("Rom/tools/citation_sweep.py", "READ ONLY - NEVER RUN; lines 44-55, 320-420, 565-580, 735-760 and 795-820 only",
             "the device arm that consumes the inventory's constants"),
        ] + REV_FACE + LIBS + COMMON,
    },
    "T2": {
        "attempt": "rev_p0_toolport_t2_a1",
        "pins": [
            ("Rev/tools/_adapt_tools_rev.py", MIRROR + "; PROTECTED: never modify it; RUN only the mirror copy, as "
             "`python -B OUT\\mirror\\M8\\sp_durable\\Rev\\tools\\_adapt_tools_rev.py --stage OUT\\stage`, never "
             "with --install", "the orchestrator's Revelation adapter: it imports your spec from beside itself and reads its "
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
        ] + [("Rom/tools/" + t, SOURCE, "a candidate to port") for t in PORT_CANDIDATES] + REV_FACE + LIBS + COMMON,
    },
    "S": {
        "attempt": "rev_strategy_a1",
        "work": "writing the book strategy, the planning record every later Revelation writer and checker reads",
        "pins": [
            ("Rom/book_strategy_Rom.md", "READ lines 1-108; lines 109-253 only as needed", "Romans' final strategy: the "
             "model of form only, never of content (E-65)"),
            ("../BIBLE_CHUNKING_METHOD.v9.md", "READ lines 157-352, 562-689 and 690-997 only", "the cross-generation "
             "method record (that is, M8\\BIBLE_CHUNKING_METHOD.v9.md)"),
            ("Rev/rev_start_readiness.v1.json", "READ whole", "the Revelation readiness record: track, authority, "
             "numbering, lens kinds and the prepared scrutiny targets"),
            ("campaign/hardness_batch_04.json", "READ lines 258-290 only", "the hardness scorer's Revelation entry"),
            ("Rev/_validate_strategy_rev.py", "READ; RUN only as `python -B SP\\Rev\\_validate_strategy_rev.py "
             "--md OUT\\book_strategy_Rev.md --plan OUT\\strategy_plan_Rev.json` (it writes nothing)",
             "the strategy validator"),
            ("Rev/rev_device_inventory.json", "READ, through scripts of yours", "the Revelation device inventory, with "
             "its for_fable_end_review items"),
        ] + [(r, "READ, through scripts of yours that print counts and short slices", w) for r, _u, w in REV_FACE] + [
            ("Rev/tools/rev_lib.py", "READ in ranges; your scripts may import it in place, running python -B; never "
             "run its selftest", REVLIB_USE[1]),
            ("../greek_substrate/tools/greek_lib.py", "READ in ranges; rev_lib loads it at import time; never call "
             "its load_* functions", "the Greek substrate library: nfc, strip_accents, skeleton, bounded_find"),
        ] + COMMON,
    },
    "T1": {
        "attempt": "rev_p0_toolport_t1_a1",
        "pins": [
            ("Rom/tools/citation_sweep.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it in place",
             "the Romans source of citation_sweep.py"),
            ("Rom/tools/_test_tools_rom.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it in "
             "place (RENAME)", "the Romans source of _test_tools_rev.py"),
            ("Rom/tools/rom_lib.py", "READ ONLY - NEVER RUN; in ranges", "the Romans library both sources import"),
            ("Rom/tools/TOOLKIT.md", "READ lines 45-109 only", "Romans' fabrication classes, disclosure inventories and "
             "device spine"),
            ("Rom/rom_device_inventory.json", "READ, through a script of yours", "the Romans inventory the device arm "
             "reads: the model of the key set"),
            ("Rev/tools/_adapt_tools_rev.py", "READ whole; RUN only as `python -B SP\\Rev\\tools\\_adapt_tools_rev.py "
             "--stage OUT\\stage --extra-spec OUT\\spec_t1.py` from cwd SP, never with --install", "the installed "
             "adapter, the orchestrator's"),
            ("Rev/tools/_adapt_tools_rev_spec.py", "READ whole; the adapter imports it", "the base spec: the model of "
             "shape for yours"),
            ("Rev/tools/check_web_quotes.py", MIRROR + "; run only by the test", "an installed Revelation tool the ported "
             "test runs"),
            ("Rev/tools/check_register.py", MIRROR + "; run only by the test", "an installed Revelation tool the ported "
             "test runs"),
            ("Rev/tools/check_role_tokens.py", MIRROR + "; edit only your mirror copy, for the DEVICE_WORD amendment "
             "(I13)", "an installed Revelation tool (lane T2, accepted with corrections) whose base-spec amendment is yours"),
            ("Rev/rev_device_inventory.json", MIRROR + "; the only source of the device constants",
             "the Revelation device inventory (WEB face, equal to RP verse for verse; SBLGNT also prints 12:18)"),
            ("../greek_substrate/tools/citation_sweep.py", "READ ONLY - NEVER RUN", "the substrate's Greek citation "
             "sweep: the model for the quote binding and its tier-overclaim rule"),
            ("../greek_substrate/tools/collate.py", "READ ONLY - NEVER RUN", "the substrate's collation front end"),
        ] + REV_FACE + LIBS + COMMON,
    },
    "T3": {
        "attempt": "rev_p0_toolport_t3_a1",
        "pins": [
            ("Rom/tools/check_marks.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it in place",
             "the Romans source of check_marks.py"),
            ("Rom/tools/normalize_greek_in_json.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads "
             "it in place", "the Romans source of the Greek normalizer"),
            ("Rom/tools/run_validator_suite.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it in "
             "place", "the Romans source of the suite runner"),
            ("Rom/tools/_test_marks_tools_rom.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it "
             "in place (RENAME)", "the Romans source of _test_marks_tools_rev.py"),
            ("Rom/tools/rom_lib.py", "READ ONLY - NEVER RUN; in ranges", "the Romans library the sources import"),
            ("Rom/tools/TOOLKIT.md", "READ lines 25-109 and 243-257 only", "Romans' book facts, numbering, witnesses, "
             "fabrication classes, and encoding notes"),
            ("Rom/pmarks_Rom.json", "READ, through a script of yours", "the Romans mark inventory: the model of the key "
             "set check_marks reads"),
            ("Rev/tools/_adapt_tools_rev.py", "READ whole; RUN only as `python -B SP\\Rev\\tools\\_adapt_tools_rev.py "
             "--stage OUT\\stage --extra-spec OUT\\spec_t3.py` from cwd SP, never with --install", "the installed "
             "adapter, the orchestrator's"),
            ("Rev/tools/_adapt_tools_rev_spec.py", "READ whole; the adapter imports it", "the base spec: the model of "
             "shape for yours"),
        ] + [("Rev/tools/" + t, MIRROR + "; run only by the suite or the test", w) for t, w in (
            ("check_web_quotes.py", "a suite member (installed by T2)"),
            ("check_refs_mirror.py", "a suite member (installed by T2)"),
            ("check_universals.py", "a suite member (installed by T2)"),
            ("ngram7.py", "a suite member (installed by T2)"),
            ("cap_sweep.py", "a suite member (installed by T2)"),
            ("check_register.py", "a suite member (installed by T2)"),
            ("check_role_tokens.py", "a suite member (installed by T2); with no role_tokens_phase.json it takes the "
             "post phase"),
            ("check_placeholders.py", "a suite member (installed by T2)"))] + [
            ("Rev/tools/check_brief_vs_suite.py", MIRROR + "; run only as --selftest against your staged suite",
             "the brief-versus-suite checker (installed by T2)"),
            ("Rev/rev_device_inventory.json", MIRROR + "; ngram7 reads it", "the Revelation device inventory"),
            ("../greek_substrate/tools/normalize_greek_in_json.py", "READ ONLY - NEVER RUN", "the substrate's Greek "
             "normalizer: the model for yours"),
        ] + REV_FACE + LIBS + COMMON,
    },
    # the two blind strategy checks (OW-19); built only after S lands and its candidate is copied, byte-exact, to
    # Rev/strategy_candidate/
    "C1": {
        "attempt": "rev_strategy_check_c1_a1",
        "work": "checking, against the book's own bytes, a plan for how it divides into units for later annotation",
        "pins": [
            ("Rev/strategy_candidate/book_strategy_Rev.a1.md", "READ, through scripts of yours", "the candidate strategy"),
            ("Rev/strategy_candidate/strategy_plan_Rev.a1.json", "READ", "the candidate's plan"),
            ("Rev/_validate_strategy_rev.py", "RUN only as `python -B SP\\Rev\\_validate_strategy_rev.py --md "
             "SP\\Rev\\strategy_candidate\\book_strategy_Rev.a1.md --plan "
             "SP\\Rev\\strategy_candidate\\strategy_plan_Rev.a1.json` (it writes nothing); READ",
             "the strategy validator"),
            ("Rev/rev_device_inventory.json", "READ, through scripts of yours", "the Revelation device inventory, with "
             "its for_fable_end_review items"),
        ] + [(r, "READ, through scripts of yours", w) for r, _u, w in REV_FACE] + [
            ("Rev/tools/rev_lib.py",) + REVLIB_USE, GREEK_READ,
            ("Rev/rev_start_readiness.v1.json", "READ whole", "the prepared scrutiny targets and lens kinds"),
            ("campaign/hardness_batch_04.json", "READ lines 258-290 only", "the Revelation hardness entry and its "
             "boundary risks"),
        ] + COMMON,
    },
    "C2": {
        "attempt": "rev_strategy_check_c2_a1",
        "work": "checking, against a first-hand reading of the book's text, a plan for how it divides into units for "
                "later annotation",
        "pins": [(r, "READ, through scripts of yours, in Stage A", w) for r, _u, w in REV_FACE[:4]] + [
            (r, "READ", w) for r, _u, w in REV_FACE[4:6]] + [
            ("Rev/tools/rev_lib.py",) + REVLIB_USE, GREEK_READ,
            ("Rev/strategy_candidate/book_strategy_Rev.a1.md", "READ in Stage B only, through scripts of yours",
             "the candidate strategy"),
            ("Rev/strategy_candidate/strategy_plan_Rev.a1.json", "READ in Stage B only", "the candidate's plan"),
            ("campaign/hardness_batch_04.json", "READ lines 258-290 only, in Stage B only",
             "the Revelation hardness entry, with its contested readings"),
            ("Rev/rev_start_readiness.v1.json", "READ whole, in Stage B only", "the prepared scrutiny targets"),
        ] + COMMON,
    },
    # the two blind toolkit reviews (OW-19): K1 checks figures against the bytes, K2 contracts against the source
    "T4": {
        "attempt": "rev_p0_toolkit_t4_a1",
        "work": "porting a verification toolkit's generator and selfcheck onto the book's own bytes",
        "pins": [
            ("Rom/tools/gen_toolkit_rom.py", "READ ONLY - NEVER RUN; read whole once", "the Romans toolkit generator"),
            ("Rom/tools/_toolkit_selfcheck.py", "READ ONLY - NEVER RUN; read whole once", "the Romans toolkit selfcheck"),
            ("Rom/tools/TOOLKIT.md", "READ, in ranges", "the Romans toolkit the generator wrote: the model of output"),
        ] + [(r, MIRROR + "; read through scripts of yours that print counts and short slices", w)
             for r, _u, w in REV_FACE] + [
            ("Rev/rev_stage_report.json", MIRROR, "the staging report"),
            ("Rev/rev_device_inventory.json", MIRROR, "the Revelation device inventory (WEB face; offset zero, not "
             "identity)"),
            ("Rev/book_strategy_Rev.md", MIRROR, "the reconciled, accepted strategy"),
            ("Rev/strategy_plan_Rev.json", MIRROR, "the reconciled, accepted strategy's plan"),
            ("Rev/_validate_strategy_rev.py", MIRROR + "; never run", "the strategy validator"),
        ] + [("Rev/tools/" + t, MIRROR + "; read in ranges; run only by your selfcheck if its Rom model runs it",
              "an installed Revelation tool the toolkit describes") for t in (
            "run_validator_suite.py", "citation_sweep.py", "normalize_greek_in_json.py", "check_marks.py",
            "check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py", "check_register.py",
            "check_role_tokens.py", "check_tiling.py", "check_placeholders.py", "check_brief_vs_suite.py", "ngram7.py",
            "_punct_boundary_sweep.py", "check_atomic_isolation.py", "sweep.py", "_audit_book_token_transform.py",
            "_test_tools_rev.py", "_test_marks_tools_rev.py", "_adapt_tools_rev.py", "_adapt_tools_rev_spec.py",
            "_adapt_tools_rev_spec_t1.py", "_adapt_tools_rev_spec_t3.py")] + [
            ("Rev/tools/rev_lib.py", MIRROR + "; your scripts may import it in place, running python -B; never run "
             "its selftest", REVLIB_USE[1]),
            ("../greek_substrate/tools/greek_lib.py", "READ in ranges; copy byte-exact to "
             "OUT\\mirror\\M8\\greek_substrate\\tools\\greek_lib.py; never call its load_* functions",
             "the Greek substrate library: nfc, strip_accents, skeleton"),
        ] + COMMON,
    },
    "W0": {
        "attempt": "rev_writer_tooling_w0_a1",
        "work": "porting a part validator, its must-fail harness, a writer brief builder and receipt scripts onto the "
                "book's own strategy and bytes",
        "pins": [
            ("Rom/writer_lanes/" + f, "READ ONLY - NEVER RUN; read whole once", w) for f, w in (
                ("_validate_writer_part_rom.py", "the Romans part validator"),
                ("_test_validate_writer_part_rom.py", "its must-fail harness"),
                ("BRIEF_W.template.md", "the Romans writer brief template"),
                ("build_writer_launch.py", "the Romans writer brief builder"),
                ("append_launch_row.py", "the Romans writer launch-receipt script"),
                ("append_landing_row.py", "the Romans writer landing-receipt script"))
        ] + [
            ("Rom/book_strategy_Rom.md", "READ the §6, §9 and §10 ranges only", "Romans' strategy: the model the "
             "Rom validator implements"),
        ] + [(r, MIRROR + "; read through scripts of yours that print counts and short slices", w)
             for r, _u, w in REV_FACE] + [
            ("Rev/rev_device_inventory.json", MIRROR, "the Revelation device inventory (WEB face; offset zero, not "
             "identity)"),
            ("Rev/tools/TOOLKIT.md", MIRROR + "; read in ranges", "the Revelation verification toolkit (selfcheck GREEN)"),
            ("Rev/book_strategy_Rev.md", MIRROR + "; read whole once", "the BINDING Revelation strategy (accepted): §6 unit "
             "types, §9 parts, §10 self-checks C1-C10"),
            ("Rev/strategy_plan_Rev.json", MIRROR, "the Revelation strategy plan (accepted): parts, cal_no_onset, zones"),
            ("Rev/phase0_lanes/build_launch.py", MIRROR + "; never run; your builder imports the mirror copy",
             "the Revelation Phase 0 builder: MESSAGE, write_once, sha, LEDGER, COMMON, STOPS, M8 and the imports"),
        ] + [("campaign/" + f, MIRROR + "; run only on mirror paths", w) for f, w in (
            ("_inflight_pin_guard.py", "the in-flight pin guard (the builder imports lands from it)"),
            ("m8_execution_efficiency.py", "the efficiency launch contract (worker_block)"),
            ("_brief_pin_check.py", "the brief pin check"),
            ("_launch_message_check.py", "the E-62 launch-message check"))
        ] + [("Rev/tools/" + t, MIRROR + "; read in ranges; run only on fixtures in the mirror",
              "an installed Revelation tool the writer tooling calls or pins") for t in (
            "run_validator_suite.py", "check_tiling.py", "citation_sweep.py", "normalize_greek_in_json.py",
            "check_web_quotes.py", "check_refs_mirror.py", "check_marks.py", "check_universals.py", "ngram7.py",
            "cap_sweep.py", "check_register.py", "check_role_tokens.py", "check_placeholders.py")] + [
            ("Rev/tools/rev_lib.py", MIRROR + "; your code imports the mirror copy, running python -B; never run its "
             "selftest", "the Revelation library"),
            ("../greek_substrate/tools/greek_lib.py", "READ in ranges; copy byte-exact to "
             "OUT\\mirror\\M8\\greek_substrate\\tools\\greek_lib.py; never call its load_* functions",
             "the Greek substrate library rev_lib loads"),
        ] + COMMON,
    },
    "K1": {
        "attempt": "rev_toolkit_review_k1_a1",
        "work": "checking, against the book's own bytes, the figures and rules of a verification toolkit",
        "pins": [
            ("Rev/tools/TOOLKIT.md", "READ, through scripts of yours that print counts and short slices",
             "the toolkit under review"),
        ] + [(r, "READ, through scripts of yours that print counts and short slices", w) for r, _u, w in REV_FACE] + [
            ("Rev/Rev_web.usfm", "READ, through scripts of yours", "the WEB source the clean extract was cut from"),
            ("Rev/rev_stage_report.json", "READ", "the staging report the Data files table cites"),
            ("Rev/rev_device_inventory.json", "READ, through scripts of yours", "the Revelation device inventory "
             "(WEB face; ref offset zero, not identity)"),
            ("Rev/book_strategy_Rev.md", "READ, through scripts of yours", "the reconciled strategy"),
            ("Rev/strategy_plan_Rev.json", "READ", "the reconciled strategy's plan"),
            ("Rev/_validate_strategy_rev.py", "READ; RUN only as `python -B SP\\Rev\\_validate_strategy_rev.py "
             "--md SP\\Rev\\book_strategy_Rev.md --plan SP\\Rev\\strategy_plan_Rev.json` (it writes nothing)",
             "the strategy validator"),
            ("Rev/tools/rev_lib.py", "READ; your scripts may import it in place, running python -B; never run its "
             "selftest", REVLIB_USE[1]),
            ("../greek_substrate/tools/greek_lib.py", "READ in ranges; rev_lib loads it by exact path; never call its "
             "load_* functions and never run it", "the Greek substrate library: nfc, strip_accents, skeleton"),
        ] + COMMON,
    },
    "K2": {
        "attempt": "rev_toolkit_review_k2_a1",
        "work": "checking, against the tools' source code, the contracts a verification toolkit states for its tools",
        "pins": [
            ("Rev/tools/TOOLKIT.md", "READ in ranges", "the toolkit under review"),
        ] + [("Rev/tools/" + t, "READ ONLY - NEVER RUN; in ranges", w) for t, w in K2_TOOLS] + [
            ("../greek_substrate/tools/greek_lib.py", "READ ONLY - NEVER RUN; in ranges", "the Greek substrate library "
             "rev_lib loads by exact path: nfc, strip_accents, skeleton, collate_greek"),
            ("Rev/rev_device_inventory.json", "READ, through scripts of yours", "the device inventory ngram7.py "
             "reads its keys from"),
            ("campaign/_cure_verification.py", "READ ONLY - NEVER RUN; in ranges", "the tool a standing rule names"),
            ("campaign/_launch_message_check.py", "READ ONLY - NEVER RUN; in ranges", "the tool a standing rule names"),
        ] + COMMON,
    },
}
# OW-42 (2026-12-09): Revelation runs on a Fable mesh. Fable lanes architect, check and rule; Opus lanes build and are
# checked by Fable. The MESSAGE's model sentence is per lane: model_line, defaulting to OPUS_LINE.
OPUS_LINE = ("This lane runs on claude-opus-5-5 as bounded build work; under OW-42 (Revelation's Fable mesh, ledger "
             "lines 3974-4012) a Fable lane checks it.")
FABLE_CHECK_LINE = ("Under OW-42 (Revelation's Fable mesh, superseding OW-25 for this book; ledger lines 3974-4012, which you may also read) "
                    "this lane runs on Fable as a blind CHECKER; a Fable BOSS lane rules on its findings.")
D_LANDED = [
    ("Rev/phase0_landed/D/_build_device_inventory_rev.py", "READ whole; RUN only as `python -B` on it with `--root "
     "SP\\Rev --out OUT\\rerun\\rev_device_inventory.json`, or `--root SP\\Rev --selftest`; it reads SP\\Rev and writes "
     "only the --out file", "lane D's builder, as landed (byte copy of its OUT file)"),
    ("Rev/phase0_landed/D/rev_device_inventory.json", "READ, through scripts of yours that print counts and short "
     "slices", "lane D's inventory, as landed"),
    ("Rev/phase0_landed/D/report.json", "READ, through scripts of yours", "lane D's own report: the claims to test"),
    ("Rev/phase0_lanes/BRIEF_D.md", "READ whole", "the contract lane D worked to"),
]
DA_WORK = "checking a landed device inventory and its builder against their contract and the bytes"
LANES["DA1"] = {"attempt": "rev_p0_d_accept_da1_a1", "work": DA_WORK, "model": "fable", "model_line": FABLE_CHECK_LINE,
                "pins": D_LANDED + REV_FACE + LIBS + COMMON}
LANES["DA2"] = {"attempt": "rev_p0_d_accept_da2_a1", "work": DA_WORK, "model": "fable", "model_line": FABLE_CHECK_LINE,
                "pins": D_LANDED + REV_FACE + LIBS + COMMON}
# OW-42 BOSS lanes: a Fable lane rules on a pair of blind check lanes. Their outputs are installed as landed copies
# under Rev/phase0_landed/<lane>/ before the boss brief is built.
FABLE_BOSS_LINE = ("Under OW-42 (Revelation's Fable mesh, superseding OW-25 for this book; ledger lines 3974-4012, which you may also read) "
                   "this lane runs on Fable as the BOSS: it rules, and the orchestrator applies and byte-verifies.")
DB_WORK = "ruling on two blind checks of a landed device inventory and its builder"
LANES["DB"] = {"attempt": "rev_p0_d_ruling_db_a1", "work": DB_WORK, "model": "fable", "model_line": FABLE_BOSS_LINE,
               "pins": D_LANDED + [
                   ("Rev/phase0_landed/DA1/d_check_da1.json", "READ, through scripts of yours",
                    "check lane DA1's findings (by the bytes), as landed"),
                   ("Rev/phase0_landed/DA1/final_message.md", "READ whole", "check lane DA1's final message"),
                   ("Rev/phase0_landed/DA2/d_check_da2.json", "READ, through scripts of yours",
                    "check lane DA2's findings (by the code), as landed"),
                   ("Rev/phase0_landed/DA2/final_message.md", "READ whole", "check lane DA2's final message"),
                   ("Rev/phase0_lanes/BRIEF_DA1.md", "READ whole", "the brief DA1 worked to"),
                   ("Rev/phase0_lanes/BRIEF_DA2.md", "READ whole", "the brief DA2 worked to"),
               ] + REV_FACE + LIBS + COMMON}
# OW-42: the two blind Fable check lanes on lane T2. Their pins are T2's landed outputs plus every input T2 was given.
T2_TOOLS = ("_audit_book_token_transform.py", "_punct_boundary_sweep.py", "cap_sweep.py", "check_atomic_isolation.py",
            "check_brief_vs_suite.py", "check_placeholders.py", "check_refs_mirror.py", "check_register.py",
            "check_role_tokens.py", "check_tiling.py", "check_universals.py", "check_web_quotes.py", "ngram7.py",
            "sweep.py")
T2_LANDED = [
    ("Rev/phase0_landed/T2/_adapt_tools_rev_spec.py", "READ whole; where your brief builds a mirror, copy byte-exact to "
     "OUT\\mirror\\M8\\sp_durable\\Rev\\tools\\_adapt_tools_rev_spec.py", "lane T2's spec, as landed"),
] + [("Rev/phase0_landed/T2/stage/" + t, "READ; never run this copy", "lane T2's staged " + t + ", as landed")
     for t in T2_TOOLS] + [
    ("Rev/phase0_landed/T2/adapter_report.json", "READ, through scripts of yours", "the adapter's report on T2's final "
     "stage, as landed (stored LF-normalized: the raw stdout capture carried CRLF)"),
    ("Rev/phase0_landed/T2/report.json", "READ, through scripts of yours", "lane T2's own report: the claims to test"),
    ("Rev/phase0_landed/T2/final_message.md", "READ whole", "lane T2's final message"),
    ("Rev/phase0_lanes/BRIEF_T2.md", "READ whole", "the contract lane T2 worked to"),
]
TA_WORK = "checking a landed tool-adapter spec and fourteen ported checking tools against their contract and sources"
LANES["TA1"] = {"attempt": "rev_p0_t2_accept_ta1_a1", "work": TA_WORK, "model": "fable", "model_line": FABLE_CHECK_LINE,
                "pins": T2_LANDED + [
                    ("Rev/phase0_landed/D/rev_device_inventory.json", "READ; copy byte-exact to OUT\\mirror\\M8\\"
                     "sp_durable\\Rev\\rev_device_inventory.json for ngram7 (lane D's inventory is not yet accepted)",
                     "lane D's device inventory, as landed"),
                ] + LANES["T2"]["pins"]}
LANES["TA2"] = {"attempt": "rev_p0_t2_accept_ta2_a1", "work": TA_WORK, "model": "fable", "model_line": FABLE_CHECK_LINE,
                "pins": T2_LANDED + LANES["T2"]["pins"]}
# OW-42 role retrofit: S is the Fable ARCHITECT; C1, C2, K1 and K2 are blind Fable checkers.
FABLE_ARCH_LINE = ("Under OW-42 (Revelation's Fable mesh, superseding OW-25 for this book; ledger lines 3974-4012, "
                   "which you may also read) this lane runs on Fable as the ARCHITECT: it writes the book strategy, which two "
                   "blind Fable check lanes check and a Fable BOSS lane rules on.")
LANES["S"].update(model="fable", model_line=FABLE_ARCH_LINE)
for _L in ("C1", "C2", "K1", "K2"):
    LANES[_L].update(model="fable", model_line=FABLE_CHECK_LINE)
# OW-42: the Fable BOSS ruling on lane T2, from TA1 (running) and TA2 (code; its #e2 brief, since #e1 stopped unread).
TB_WORK = "ruling on two blind checks of a landed tool-adapter spec and fourteen ported checking tools"
LANES["TB"] = {"attempt": "rev_p0_t2_ruling_tb_a1", "work": TB_WORK, "model": "fable", "model_line": FABLE_BOSS_LINE,
               "pins": T2_LANDED + [
                   ("Rev/phase0_landed/TA1/t2_check_ta1.json", "READ, through scripts of yours",
                    "check lane TA1's findings (by running the tools), as landed"),
                   ("Rev/phase0_landed/TA1/final_message.md", "READ whole", "check lane TA1's final message"),
                   ("Rev/phase0_landed/TA2/t2_check_ta2.json", "READ, through scripts of yours",
                    "check lane TA2's findings (by the code), as landed"),
                   ("Rev/phase0_landed/TA2/final_message.md", "READ whole", "check lane TA2's final message"),
                   ("Rev/phase0_lanes/BRIEF_TA1.md", "READ whole", "the brief TA1 worked to"),
                   ("Rev/phase0_lanes/BRIEF_TA2_e2.md", "READ whole", "the brief TA2 worked to (its execution #e2)"),
                   ("Rev/phase0_landed/D/rev_device_inventory.json", "READ; copy byte-exact to OUT\\mirror\\M8\\"
                    "sp_durable\\Rev\\rev_device_inventory.json only if you build a mirror (lane D's inventory is not "
                    "yet accepted)", "lane D's device inventory, as landed"),
               ] + LANES["T2"]["pins"]}
# OW-42: the Fable BOSS ruling on the book strategy, from the blind Fable checks C1 and C2.
SB_WORK = "ruling on two blind checks of a plan for how the book divides into units for later annotation"
LANES["SB"] = {"attempt": "rev_strategy_ruling_sb_a1", "work": SB_WORK, "model": "fable", "model_line": FABLE_BOSS_LINE,
               "pins": [
                   ("Rev/phase0_landed/C1/strategy_check_c1.json", "READ, through scripts of yours",
                    "check lane C1's findings (bytes and architecture), as landed"),
                   ("Rev/phase0_landed/C1/final_message.md", "READ whole", "check lane C1's final message"),
                   ("Rev/phase0_landed/C2/strategy_check_c2.json", "READ, through scripts of yours",
                    "check lane C2's findings (text first), as landed"),
                   ("Rev/phase0_landed/C2/final_message.md", "READ whole", "check lane C2's final message"),
                   ("Rev/phase0_lanes/BRIEF_S.md", "READ whole", "the contract the strategy lane worked to"),
                   ("Rev/phase0_lanes/BRIEF_C1.md", "READ whole", "the brief C1 worked to"),
                   ("Rev/phase0_lanes/BRIEF_C2.md", "READ whole", "the brief C2 worked to"),
               ] + LANES["C1"]["pins"]}
# The Fable SB ruling's open item (2026-12-09): a WEB-against-RP person and number sweep before writers run. Opus build.
LANES["WR"] = {"attempt": "rev_p0_web_rp_person_wr_a1",
               "work": "measuring, verse by verse, where a public-domain English translation departs from the Greek "
                       "witnesses in grammatical person or number",
               "pins": [
                   ("Rev/book_strategy_Rev.md", "READ, through scripts of yours: section 8 rule 10 only",
                    "the accepted strategy (installed under the Fable SB ruling); rule 10 is the disclosure rule this "
                    "sweep feeds"),
                   ("Rev/phase0_landed/SB/strategy_ruling_sb.json", "READ, through scripts of yours: the item for "
                    "C2-D9 only", "the Fable boss ruling that measured 5:10 and asked for this sweep"),
               ] + REV_FACE + LIBS + COMMON}
# OW-42: the two blind Fable check lanes on lane T1, and the Fable BOSS ruling on it. Pins: T1's landed outputs plus
# every input T1 was given.
T1_LANDED = [
    ("Rev/phase0_landed/T1/spec_t1.py", "READ whole; where your brief stages, pass this path to the adapter as "
     "--extra-spec", "lane T1's extra spec, as landed"),
    ("Rev/phase0_landed/T1/stage/citation_sweep.py", "READ; never run this copy", "lane T1's staged citation_sweep.py, "
     "as landed"),
    ("Rev/phase0_landed/T1/stage/_test_tools_rev.py", "READ; never run this copy", "lane T1's staged _test_tools_rev.py, "
     "as landed"),
    ("Rev/phase0_landed/T1/check_role_tokens.mirror_edited.py", "READ; where your brief says, copy it into your mirror "
     "under another name and run that copy", "lane T1's check_role_tokens.py with its I13 base-spec amendment applied "
     "(the orchestrator re-staged the amended base spec and MEASURED this exact digest)"),
    ("Rev/phase0_landed/T1/adapter_report.json", "READ, through scripts of yours", "the adapter's report on T1's final "
     "stage, as landed"),
    ("Rev/phase0_landed/T1/report.json", "READ, through scripts of yours", "lane T1's own report: the claims to test, "
     "and base_spec_amendments"),
    ("Rev/phase0_landed/T1/final_message.md", "READ whole", "lane T1's final message"),
    ("Rev/phase0_lanes/BRIEF_T1.md", "READ whole", "the contract lane T1 worked to"),
]
T1_TILING = [("Rev/tools/check_tiling.py", MIRROR + "; run it on the same spans as the sweep",
              "the installed tiling checker (lane T2, accepted under the Fable TB ruling)")]
T1A_WORK = "checking a landed tool-adapter extra spec, a ported citation checker and its test against their contract"
LANES["T1A1"] = {"attempt": "rev_p0_t1_accept_t1a1_a1", "work": T1A_WORK, "model": "fable",
                 "model_line": FABLE_CHECK_LINE, "pins": T1_LANDED + T1_TILING + LANES["T1"]["pins"]}
LANES["T1A2"] = {"attempt": "rev_p0_t1_accept_t1a2_a1", "work": T1A_WORK, "model": "fable",
                 "model_line": FABLE_CHECK_LINE, "pins": T1_LANDED + T1_TILING + LANES["T1"]["pins"]}
T1B_WORK = "ruling on two blind checks of a landed tool-adapter extra spec, a ported citation checker and its test"
LANES["T1B"] = {"attempt": "rev_p0_t1_ruling_t1b_a1", "work": T1B_WORK, "model": "fable",
                "model_line": FABLE_BOSS_LINE, "pins": T1_LANDED + [
                    ("Rev/phase0_landed/T1A1/t1_check_t1a1.json", "READ, through scripts of yours",
                     "check lane T1A1's findings (by running the tools), as landed"),
                    ("Rev/phase0_landed/T1A1/final_message.md", "READ whole", "check lane T1A1's final message"),
                    ("Rev/phase0_landed/T1A2/t1_check_t1a2.json", "READ, through scripts of yours",
                     "check lane T1A2's findings (by the code), as landed"),
                    ("Rev/phase0_landed/T1A2/final_message.md", "READ whole", "check lane T1A2's final message"),
                    ("Rev/phase0_lanes/BRIEF_T1A1.md", "READ whole", "the brief T1A1 worked to"),
                    ("Rev/phase0_lanes/BRIEF_T1A2.md", "READ whole", "the brief T1A2 worked to"),
                ] + T1_TILING + LANES["T1"]["pins"]}
# OW-42: the two blind Fable check lanes on lane T3, and the Fable BOSS ruling on it. Pins: T3's landed outputs plus
# every input T3 was given.
T3_LANDED = [
    ("Rev/phase0_landed/T3/spec_t3.py", "READ whole; where your brief stages, pass this path to the adapter as "
     "--extra-spec", "lane T3's extra spec, as landed"),
] + [("Rev/phase0_landed/T3/stage/" + t, "READ; never run this copy", "lane T3's staged " + t + ", as landed")
     for t in ("check_marks.py", "normalize_greek_in_json.py", "run_validator_suite.py", "_test_marks_tools_rev.py")] + [
    ("Rev/phase0_landed/T3/adapter_report.json", "READ, through scripts of yours", "the adapter's report on T3's final "
     "stage, as landed"),
    ("Rev/phase0_landed/T3/report.json", "READ, through scripts of yours", "lane T3's own report: the claims to test"),
    ("Rev/phase0_landed/T3/final_message.md", "READ whole", "lane T3's final message"),
    ("Rev/phase0_lanes/BRIEF_T3.md", "READ whole", "the contract lane T3 worked to"),
]
T3A_WORK = "checking a landed tool-adapter extra spec, three ported mark and byte checkers and their test against their contract"
LANES["T3A1"] = {"attempt": "rev_p0_t3_accept_t3a1_a1", "work": T3A_WORK, "model": "fable",
                 "model_line": FABLE_CHECK_LINE, "pins": T3_LANDED + LANES["T3"]["pins"]}
LANES["T3A2"] = {"attempt": "rev_p0_t3_accept_t3a2_a1", "work": T3A_WORK, "model": "fable",
                 "model_line": FABLE_CHECK_LINE, "pins": T3_LANDED + LANES["T3"]["pins"]}
T3B_WORK = "ruling on two blind checks of a landed tool-adapter extra spec, three ported mark and byte checkers and their test"
LANES["T3B"] = {"attempt": "rev_p0_t3_ruling_t3b_a1", "work": T3B_WORK, "model": "fable",
                "model_line": FABLE_BOSS_LINE, "pins": T3_LANDED + [
                    ("Rev/phase0_landed/T3A1/t3_check_t3a1.json", "READ, through scripts of yours",
                     "check lane T3A1's findings (by running the tools), as landed"),
                    ("Rev/phase0_landed/T3A1/final_message.md", "READ whole", "check lane T3A1's final message"),
                    ("Rev/phase0_landed/T3A2/t3_check_t3a2.json", "READ, through scripts of yours",
                     "check lane T3A2's findings (by the code), as landed"),
                    ("Rev/phase0_landed/T3A2/final_message.md", "READ whole", "check lane T3A2's final message"),
                    ("Rev/phase0_lanes/BRIEF_T3A1.md", "READ whole", "the brief T3A1 worked to"),
                    ("Rev/phase0_lanes/BRIEF_T3A2.md", "READ whole", "the brief T3A2 worked to"),
                ] + LANES["T3"]["pins"]}
# OW-42: the two blind check lanes on lane WR (WRA1 Fable, by running; WRA2 Opus, by reading; OW-19 allows one Fable
# plus one Opus lane) and the Fable BOSS ruling on it. Pins: WR's landed outputs plus every input WR was given.
OPUS_CHECK_LINE = ("Under OW-42 (Revelation's Fable mesh, superseding OW-25 for this book; ledger lines 3974-4012, which "
                   "you may also read) this lane runs on claude-opus-5-5 as a blind CHECKER beside a Fable checker "
                   "(OW-19); a Fable BOSS lane rules on its findings.")
WR_LANDED = [
    ("Rev/phase0_landed/WR/_build_web_rp_person_rev.py", "READ whole; RUN only as `python -B` on it with `--root "
     "SP\\Rev --out OUT\\rerun\\rev_web_rp_person.json`, or `--root SP\\Rev --selftest --selftest-out "
     "OUT\\rerun\\selftest.json`; it reads SP\\Rev and writes only those files; its defaults write elsewhere",
     "lane WR's builder, as landed (byte copy of its OUT file)"),
    ("Rev/phase0_landed/WR/rev_web_rp_person.json", "READ, through scripts of yours that print counts and short slices",
     "lane WR's sweep output, as landed"),
    ("Rev/phase0_landed/WR/_selftest_result.json", "READ, through scripts of yours", "lane WR's self-test result, as "
     "landed"),
    ("Rev/phase0_landed/WR/report.json", "READ, through scripts of yours", "lane WR's own report: the claims to test"),
    ("Rev/phase0_landed/WR/final_message.md", "READ whole", "lane WR's final message"),
    ("Rev/phase0_lanes/BRIEF_WR.md", "READ whole", "the contract lane WR worked to"),
]
WRA_WORK = "checking a landed sweep of where an English translation departs from the Greek in person or number"
LANES["WRA1"] = {"attempt": "rev_p0_web_rp_person_wra1_a1", "work": WRA_WORK, "model": "fable",
                 "model_line": FABLE_CHECK_LINE, "pins": WR_LANDED + LANES["WR"]["pins"]}
LANES["WRA2"] = {"attempt": "rev_p0_web_rp_person_wra2_a1", "work": WRA_WORK,
                 "model_line": OPUS_CHECK_LINE, "pins": WR_LANDED + LANES["WR"]["pins"]}
LANES["WRB"] = {"attempt": "rev_p0_web_rp_person_wrb_a1",
                "work": "ruling on two blind checks of a landed sweep of where an English translation departs from the "
                        "Greek in person or number", "model": "fable", "model_line": FABLE_BOSS_LINE,
                "pins": WR_LANDED + [
                    ("Rev/phase0_landed/WRA1/wr_check_wra1.json", "READ, through scripts of yours",
                     "check lane WRA1's findings (by running), as landed"),
                    ("Rev/phase0_landed/WRA1/final_message.md", "READ whole", "check lane WRA1's final message"),
                    ("Rev/phase0_landed/WRA2/wr_check_wra2.json", "READ, through scripts of yours",
                     "check lane WRA2's findings (by reading), as landed"),
                    ("Rev/phase0_landed/WRA2/final_message.md", "READ whole", "check lane WRA2's final message"),
                    ("Rev/phase0_lanes/BRIEF_WRA1.md", "READ whole", "the brief WRA1 worked to"),
                    ("Rev/phase0_lanes/BRIEF_WRA2.md", "READ whole", "the brief WRA2 worked to"),
                ] + LANES["WR"]["pins"]}
# OW-40 fix-up round 1 of 2 for Revelation (T3B item I11, triggered by the orchestrator's measured receipt) with TB's
# carry-forward item I06, in one Opus build lane; two blind Fable checks and a Fable BOSS follow (OW-42).
FX_PINS = [
    ("Rev/tool_specs/spec_t3.py", "READ whole; copy it to OUT\\spec_t3.py and append your substitutions there",
     "the accepted extra spec for the mark tools (T3, corrected under the Fable T3B ruling and installed)"),
    ("Rev/tools/check_marks.py", MIRROR, "the installed check_marks (T3B-corrected)"),
    ("Rev/tools/_test_marks_tools_rev.py", MIRROR, "the installed marks test (T3B-corrected)"),
    ("Rev/tools/normalize_greek_in_json.py", MIRROR, "the installed normalizer"),
    ("Rev/tools/run_validator_suite.py", MIRROR, "the installed suite runner"),
    ("Rev/tools/citation_sweep.py", MIRROR, "the installed citation sweep (T1B-corrected)"),
    ("Rev/tool_specs/spec_t1.py", "READ ONLY - NEVER RUN; in ranges", "the accepted extra spec for the citation sweep "
     "(context only: not yours to change)"),
    ("Rev/phase0_landed/T3B/t3_ruling_t3b.json", "READ, through scripts of yours: item I11 and its rework only",
     "the Fable ruling on T3"),
    ("Rev/phase0_landed/T3B/suite/j1_deferred_rows.jsonl", "READ; copy into your mirror and run check_marks on it",
     "T3B's four rows; the receipt that triggered this lane was the installed suite on these rows"),
    ("Rev/phase0_landed/TB/t2_ruling_tb.json", "READ, through scripts of yours: item I06 and its rework only",
     "the Fable ruling on T2"),
    ("Rev/book_strategy_Rev.md", "READ lines 102-118 only", "the accepted strategy: the standing-clause seam and the "
     "zone dispositions"),
]
_fx_seen = {p[0] for p in FX_PINS}
LANES["FX"] = {"attempt": "rev_p0_seam_fixup_fx_a1",
               "work": "fixing two checker defects at one verse boundary of a ported toolkit",
               "pins": FX_PINS + [p for p in LANES["T3"]["pins"] if p[0] not in _fx_seen]}
# 2026-12-09: T4's pins re-cut for Revelation. The accepted extra specs live in Rev/tool_specs (never under Rev/tools as
# _adapt_tools_rev_spec_t1/_t3.py, which do not exist), and the grader carrier's OW-25 fallback does not govern
# Revelation (OW-42). Romans' own verse total is read by the lane from its verse inventory, never typed.
_T4_DROP = ("Rev/tools/_adapt_tools_rev_spec_t1.py", "Rev/tools/_adapt_tools_rev_spec_t3.py", "campaign/grader_models.v1.json")
LANES["T4"]["pins"] = [p for p in LANES["T4"]["pins"] if p[0] not in _T4_DROP] + [
    ("Rev/tool_specs/spec_t1.py", MIRROR, "the accepted extra spec for citation_sweep.py and _test_tools_rev.py (T1, "
     "corrected under the Fable T1B ruling)"),
    ("Rev/tool_specs/spec_t3.py", MIRROR, "the accepted extra spec for the mark tools, the normalizer and the suite "
     "runner (T3, corrected under the Fable T3B ruling)"),
    ("Rom/verse_inventory.json", "READ, through a script of yours: the WEB verse total only", "Romans' verse inventory: "
     "the source of the foreign figure for the broken-copy test"),
]
# OW-42: the two blind Fable check lanes on lane FX (T3B's I11 rework names two Fable lanes) and the Fable BOSS on it.
FX_LANDED = [
    ("Rev/phase0_landed/FX/spec_t3.py", "READ whole; where your brief stages, pass this path to the adapter as "
     "--extra-spec, running `python -B SP\\Rev\\tools\\_adapt_tools_rev.py --stage OUT\\stage --extra-spec <this "
     "path>` from cwd SP", "lane FX's corrected extra spec, as landed"),
] + [("Rev/phase0_landed/FX/stage/" + t, "READ; never run this copy", "lane FX's staged " + t + ", as landed")
     for t in ("check_marks.py", "normalize_greek_in_json.py", "run_validator_suite.py", "_test_marks_tools_rev.py")] + [
    ("Rev/phase0_landed/FX/check_role_tokens.mirror_edited.py", "READ; where your brief says, copy it into your mirror "
     "under another name and run that copy", "lane FX's mirror copy of check_role_tokens.py with its base-spec "
     "amendments applied"),
    ("Rev/phase0_landed/FX/adapter_report.json", "READ, through scripts of yours", "the adapter's report on FX's final "
     "stage, as landed"),
    ("Rev/phase0_landed/FX/report.json", "READ, through scripts of yours", "lane FX's own report: the claims to test, "
     "and base_spec_amendments"),
    ("Rev/phase0_landed/FX/final_message.md", "READ whole", "lane FX's final message"),
    ("Rev/phase0_lanes/BRIEF_FX.md", "READ whole", "the contract lane FX worked to"),
]
FXA_WORK = "checking a fix to two checkers at one verse boundary of a ported toolkit against the rulings that ordered it"
LANES["FXA1"] = {"attempt": "rev_p0_seam_fixup_fxa1_a1", "work": FXA_WORK, "model": "fable",
                 "model_line": FABLE_CHECK_LINE, "pins": FX_LANDED + LANES["FX"]["pins"]}
LANES["FXA2"] = {"attempt": "rev_p0_seam_fixup_fxa2_a1", "work": FXA_WORK, "model": "fable",
                 "model_line": FABLE_CHECK_LINE, "pins": FX_LANDED + LANES["FX"]["pins"]}
LANES["FXB"] = {"attempt": "rev_p0_seam_fixup_fxb_a1",
                "work": "ruling on two blind checks of a fix to two checkers at one verse boundary of a ported toolkit",
                "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": FX_LANDED + [
                    ("Rev/phase0_landed/FXA1/fx_check_fxa1.json", "READ, through scripts of yours",
                     "check lane FXA1's findings (by running), as landed"),
                    ("Rev/phase0_landed/FXA1/final_message.md", "READ whole", "check lane FXA1's final message"),
                    ("Rev/phase0_landed/FXA2/fx_check_fxa2.json", "READ, through scripts of yours",
                     "check lane FXA2's findings (by the code), as landed"),
                    ("Rev/phase0_landed/FXA2/final_message.md", "READ whole", "check lane FXA2's final message"),
                    ("Rev/phase0_lanes/BRIEF_FXA1.md", "READ whole", "the brief FXA1 worked to"),
                    ("Rev/phase0_lanes/BRIEF_FXA2.md", "READ whole", "the brief FXA2 worked to"),
                ] + LANES["FX"]["pins"]}
# OW-42 (2026-12-09): the toolkit review re-cut for Revelation. The toolkit is generated (T4); the orchestrator ran
# T4's generator on the real inputs after FX's install and put the candidate in Rev/toolkit_candidate. K1/K2 are blind
# Fable checkers, KB the Fable BOSS. The selfcheck's read set is parsed from the candidate's own source at build time.
import ast as _ast
_TC = "Rev/toolkit_candidate/"
_SCV = {}
for _n in _ast.parse((SP / (_TC + "_toolkit_selfcheck.py")).read_text(encoding="utf-8")).body:
    if isinstance(_n, _ast.Assign) and isinstance(_n.targets[0], _ast.Name) and _n.targets[0].id in (
            "PREDECESSOR_JSON", "PREDECESSOR_TOOLKITS", "TOP_JSON", "OWN_PY"):
        _SCV[_n.targets[0].id] = _ast.literal_eval(_n.value)
assert set(_SCV) == {"PREDECESSOR_JSON", "PREDECESSOR_TOOLKITS", "TOP_JSON", "OWN_PY"}, sorted(_SCV)
_CAND_USE = ("READ; copy byte-exact to OUT\\mirror\\M8\\sp_durable\\Rev\\tools\\ (the path it would be installed at) "
             "and run only that copy, as your brief allows")
K_CAND = [
    (_TC + "TOOLKIT.md", _CAND_USE, "the candidate toolkit, written by T4's generator on the real inputs after FX"),
    (_TC + "gen_toolkit_rev.py", _CAND_USE, "the candidate generator (lane T4, as landed)"),
    (_TC + "_toolkit_selfcheck.py", _CAND_USE, "the candidate selfcheck (lane T4, as landed)"),
    (_TC + "gen_on_sp.json", "READ", "the orchestrator's record of the generator run on the real inputs"),
    (_TC + "selfcheck_on_sp.json", "READ", "the orchestrator's record of the selfcheck run on the real inputs: the "
     "failures to rule on"),
    ("Rev/phase0_landed/T4/report.json", "READ, through scripts of yours", "lane T4's report: its findings, deviations "
     "and E-65 measurements"),
    ("Rev/phase0_landed/T4/final_message.md", "READ whole", "lane T4's final message"),
    ("Rev/phase0_lanes/BRIEF_T4.md", "READ whole", "the contract lane T4 worked to"),
]
_SKIP = {"tools/gen_toolkit_rev.py", "tools/_toolkit_selfcheck.py"}
K_SCREAD = ([("Rev/" + p, MIRROR, "a Revelation artifact the selfcheck reads") for p in _SCV["TOP_JSON"]]
            + [("Rev/" + p, MIRROR, "Revelation code the selfcheck scans (E-65 floor) and the toolkit describes")
               for p in _SCV["OWN_PY"] if p not in _SKIP]
            + [(p, MIRROR + "; READ through scripts of yours", "a predecessor artifact: the selfcheck's E-65 source")
               for p in _SCV["PREDECESSOR_JSON"] + _SCV["PREDECESSOR_TOOLKITS"]])
K_RULINGS = [
    ("Rev/phase0_landed/T3B/t3_ruling_t3b.json", "READ, through scripts of yours", "the Fable ruling on T3: correction "
     "C5 to check_marks.py and the items routed to later lanes"),
    ("Rev/phase0_landed/T1B/t1_ruling_t1b.json", "READ, through scripts of yours", "the Fable ruling on T1: the two new "
     "arms of citation_sweep.py"),
    ("Rev/phase0_landed/TB/t2_ruling_tb.json", "READ, through scripts of yours", "the Fable ruling on T2: the base-spec "
     "amendments I13 and I09"),
    ("Rev/phase0_landed/FXB/fx_ruling_fxb.json", "READ, through scripts of yours", "the Fable ruling on the 12:18 seam "
     "fix-up FX: what was installed and what stays open"),
]
_K_COMMON = [p for p in COMMON if p[0] != "campaign/grader_models.v1.json"]
_K_EXTRA = [
    ("Rev/Rev_web.usfm", MIRROR, "the WEB source the clean extract was cut from"),
    ("Rev/book_strategy_Rev.md", MIRROR, "the reconciled strategy"),
    ("Rev/_validate_strategy_rev.py", MIRROR + "; RUN only as `python -B` on the mirror copy with `--md` and `--plan` "
     "pointing at the mirror copies (it writes nothing)", "the strategy validator"),
]


def _dedupe(pins):
    seen, out = set(), []
    for p in pins:
        if p[0] not in seen:
            seen.add(p[0])
            out.append(p)
    return out


_K_ALL = _dedupe(K_CAND + REV_FACE + LIBS + _K_EXTRA + K_SCREAD + _K_COMMON)
LANES["K1"] = {"attempt": "rev_toolkit_review_k1_a1", "model": "fable", "model_line": FABLE_CHECK_LINE,
               "work": "checking, against the book's own bytes, the figures and rules of a generated verification toolkit",
               "pins": _K_ALL}
LANES["K2"] = {"attempt": "rev_toolkit_review_k2_a1", "model": "fable", "model_line": FABLE_CHECK_LINE,
               "work": "checking, against the tools' source code, the contracts a generated verification toolkit states",
               "pins": _dedupe(K_CAND + K_RULINGS + _K_ALL + [
                   ("campaign/_cure_verification.py", "READ ONLY - NEVER RUN; in ranges", "a tool a standing rule names"),
                   ("campaign/_launch_message_check.py", "READ ONLY - NEVER RUN; in ranges", "a tool a standing rule names"),
               ])}
LANES["KB"] = {"attempt": "rev_toolkit_ruling_kb_a1", "model": "fable", "model_line": FABLE_BOSS_LINE,
               "work": "ruling on two blind reviews of a generated verification toolkit",
               "pins": _dedupe([
                   ("Rev/phase0_landed/K1/toolkit_review_k1.json", "READ, through scripts of yours",
                    "review lane K1's findings (by the bytes), as landed"),
                   ("Rev/phase0_landed/K1/final_message.md", "READ whole", "review lane K1's final message"),
                   ("Rev/phase0_landed/K2/toolkit_review_k2.json", "READ, through scripts of yours",
                    "review lane K2's findings (by the code), as landed"),
                   ("Rev/phase0_landed/K2/final_message.md", "READ whole", "review lane K2's final message"),
                   ("Rev/phase0_lanes/BRIEF_K1.md", "READ whole", "the brief K1 worked to"),
                   ("Rev/phase0_lanes/BRIEF_K2.md", "READ whole", "the brief K2 worked to"),
               ] + LANES["K2"]["pins"])}
# 2026-12-09: W0 re-cut for Revelation under OW-42 (Opus build, checked by two blind Fable lanes and a Fable BOSS). The
# grader carrier's OW-25 fallback does not govern Revelation; the toolkit it reads is the candidate under Fable review;
# the binding sources are the Fable rulings and the WRB departure list.
_W0_DROP = ("campaign/grader_models.v1.json", "Rev/tools/TOOLKIT.md")
LANES["W0"]["pins"] = [p for p in LANES["W0"]["pins"] if p[0] not in _W0_DROP] + [
    ("Rev/toolkit_candidate/TOOLKIT.md", MIRROR + " (put it at Rev\\tools\\TOOLKIT.md in the mirror, the path it will "
     "be installed at); read in ranges", "the Revelation verification toolkit as generated on the real inputs after "
     "FX: the candidate under Fable review (K1, K2, KB)"),
    ("Rev/rev_web_departures.v1.json", MIRROR, "the verses where the WEB departs from RP in person or number, each with "
     "its class and disclosure line (the Fable WRB ruling's list, extracted byte for byte)"),
    ("Rev/phase0_landed/SB/strategy_ruling_sb.json", "READ, through scripts of yours: "
     "orchestrator_obligations_not_gating_acceptance and the C1 items", "the Fable ruling on the strategy: the port's "
     "obligations"),
    ("Rev/phase0_landed/T1B/t1_ruling_t1b.json", MIRROR + "; your builder reads writer_brief_rules from the mirror copy",
     "the Fable ruling on T1: writer_brief_rules"),
    ("Rev/phase0_landed/T3B/t3_ruling_t3b.json", MIRROR + "; your builder reads writer_brief_bindings from the mirror "
     "copy", "the Fable ruling on T3: writer_brief_bindings"),
    ("Rev/phase0_landed/FXB/fx_ruling_fxb.json", MIRROR + "; your builder reads writer_brief_bindings from the mirror "
     "copy", "the Fable ruling on the 12:18 seam fix-up: writer_brief_bindings"),
]
# OW-42: the two blind Fable check lanes on lane W0 and the Fable BOSS on it.
W0_LANDED = [("Rev/phase0_landed/W0/" + f, MIRROR + " (put it in Rev\\writer_lanes\\ in the mirror, as W0's brief "
              "did); run only that copy, as your brief allows", "lane W0's " + f + ", as landed")
             for f in ("_validate_writer_part_rev.py", "_test_validate_writer_part_rev.py", "BRIEF_W.template.md",
                       "build_writer_launch.py", "append_launch_row.py", "append_landing_row.py",
                       "gen_receipt_scripts.py")] + [
    ("Rev/phase0_landed/W0/report.json", "READ, through scripts of yours", "lane W0's own report: the claims to test"),
    ("Rev/phase0_landed/W0/final_message.md", "READ whole", "lane W0's final message"),
    ("Rev/phase0_lanes/BRIEF_W0.md", "READ whole", "the contract lane W0 worked to"),
]
# The toolkit is now installed (KB accepted it with corrections): the checks run against the installed bytes,
# which the writer builder pins, not the pre-KB candidate W0 was given.
W0_CHECK_BASE = [p for p in LANES["W0"]["pins"] if p[0] != "Rev/toolkit_candidate/TOOLKIT.md"] + [
    ("Rev/tools/TOOLKIT.md", MIRROR + "; read in ranges", "the Revelation verification toolkit as installed after the "
     "Fable KB ruling (the writer builder pins this file; W0 worked from the pre-KB candidate)")]
W0A_WORK = "checking a port of a part validator, its harness, a writer brief builder and receipt scripts"
LANES["W0A1"] = {"attempt": "rev_writer_tooling_w0a1_a1", "work": W0A_WORK, "model": "fable",
                 "model_line": FABLE_CHECK_LINE, "pins": W0_LANDED + W0_CHECK_BASE}
LANES["W0A2"] = {"attempt": "rev_writer_tooling_w0a2_a1", "work": W0A_WORK, "model": "fable",
                 "model_line": FABLE_CHECK_LINE, "pins": W0_LANDED + W0_CHECK_BASE}
LANES["W0B"] = {"attempt": "rev_writer_tooling_w0b_a1",
                "work": "ruling on two blind checks of a port of writer tooling for a chunking study",
                "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": W0_LANDED + [
                    ("Rev/phase0_landed/W0A1/w0_check_w0a1.json", "READ, through scripts of yours",
                     "check lane W0A1's findings (by running), as landed"),
                    ("Rev/phase0_landed/W0A1/final_message.md", "READ whole", "check lane W0A1's final message"),
                    ("Rev/phase0_landed/W0A2/w0_check_w0a2.json", "READ, through scripts of yours",
                     "check lane W0A2's findings (by the strategy text), as landed"),
                    ("Rev/phase0_landed/W0A2/final_message.md", "READ whole", "check lane W0A2's final message"),
                    ("Rev/phase0_lanes/BRIEF_W0A1.md", "READ whole", "the brief W0A1 worked to"),
                    ("Rev/phase0_lanes/BRIEF_W0A2.md", "READ whole", "the brief W0A2 worked to"),
                    ("Rev/phase0_landed/KB/toolkit_ruling_kb.json", "READ, through scripts of yours: "
                     "routed_tool_faults R3 and R5 only (routed to the writer brief); rule how BRIEF_W.template.md "
                     "carries each, as exact corrections", "the Fable KB ruling on the toolkit: two tool faults it "
                     "routed to the writer brief after W0 launched"),
                ] + W0_CHECK_BASE}
# OW-40 + OW-42: the one blind Fable CONFIRM lane on two orchestrator fixes made after the W0B ruling: the ngram7
# cure (W0B item W0A1-D8) and the in-flight guard's folder-target fix.
NC_LINE = FABLE_CHECK_LINE.replace(
    "as a blind CHECKER; a Fable BOSS lane rules on its findings.",
    "as the one blind CONFIRM lane on two orchestrator fixes (OW-40): its verdict decides, and the orchestrator "
    "byte-verifies any correction.")
assert NC_LINE != FABLE_CHECK_LINE
_NC_DROP = ("campaign/grader_models.v1.json", "Rev/tools/_adapt_tools_rev.py")
_NC_BASE = ("check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py", "check_register.py",
            "check_role_tokens.py", "check_tiling.py", "check_placeholders.py", "check_brief_vs_suite.py",
            "_punct_boundary_sweep.py", "check_atomic_isolation.py", "sweep.py", "_audit_book_token_transform.py")
NC_PINS = [p for p in LANES["T2"]["pins"] if p[0] not in _NC_DROP] + [
    ("Rev/tools/_adapt_tools_rev.py", "READ; RUN only as `python -B SP\\Rev\\tools\\_adapt_tools_rev.py --stage "
     "OUT\\stage` from cwd SP, never with --install; it reads SP and writes only OUT\\stage",
     "the Revelation adapter: it stages the base tools from the predecessor's candidates with the base spec"),
    ("Rev/tools/_adapt_tools_rev_spec.py", "READ in ranges; the adapter reads it from SP",
     "the installed base spec, with the cure appended to SUBS['ngram7.py'] (three entries)"),
    ("Rev/phase0_fix_inputs/_adapt_tools_rev_spec.pre_cure.py", "READ in ranges", "the base spec before the cure"),
    ("Rev/tools/ngram7.py", MIRROR + "; run only the mirror copy, on row files you write in OUT",
     "the cured ngram7, as installed"),
    ("Rev/phase0_fix_inputs/ngram7.pre_cure.py", "READ; copy byte-exact to "
     "OUT\\mirror\\M8\\sp_durable\\Rev\\tools\\ngram7_precure.py; run only that copy", "ngram7 before the cure"),
    ("Rev/rev_device_inventory.json", MIRROR, "the device inventory: ngram7's key set and the attribution lines it "
     "now reads"),
    ("Rev/book_strategy_Rev.md", "READ, through scripts of yours: section 3 and section 8 rule 2 only",
     "the strategy: the attribution lines and the rule that puts them on every row"),
    ("Rev/phase0_landed/W0B/w0_ruling_w0b.json", "READ, through scripts of yours: item W0A1-D8 and launch_gates only",
     "the Fable BOSS ruling that specifies the cure"),
    ("Rev/tools/gen_toolkit_rev.py", "READ in ranges", "the toolkit generator, amended so its ngram7 row states the "
     "break"),
    ("Rev/phase0_fix_inputs/gen_toolkit_rev.pre_cure.py", "READ in ranges", "the generator before that amendment"),
    ("Rev/tools/TOOLKIT.md", "READ in ranges", "the toolkit, regenerated after the cure"),
    ("Rev/phase0_fix_inputs/TOOLKIT.pre_cure.md", "READ in ranges", "the toolkit before the cure"),
    ("campaign/_inflight_pin_guard.py", "READ; copy byte-exact to "
     "OUT\\mirror\\M8\\sp_durable\\campaign\\_inflight_pin_guard.py; run only that copy (--selftest, or import its "
     "check() on trees you build under OUT\\tmp)", "the in-flight pin guard with the folder-target fix"),
    ("Rev/phase0_fix_inputs/_inflight_pin_guard.pre_fix.py", "READ; copy byte-exact to "
     "OUT\\mirror\\M8\\sp_durable\\campaign\\_inflight_pin_guard_prefix.py; run only that copy, the same ways",
     "the guard before the fix"),
] + [("Rev/tools/" + t, "READ: compare its digest with the staged copy only", "an installed base tool")
     for t in _NC_BASE]
LANES["NC"] = {"attempt": "rev_p0_fix_confirm_nc_a1",
               "work": "confirming two orchestrator fixes to verification tools (a 7-gram scanner and a pin guard)",
               "model": "fable", "model_line": NC_LINE, "pins": NC_PINS}
# 2026-12-09: lane R0 (Opus build, OW-42): the per-part review-round tooling for Revelation, built to strategy
# §10/§11 with John's review machinery as the model of form; checked later by two blind Fable lanes and a Fable BOSS.
_J = "John's review machinery, the model of FORM only (never its book facts)"
R0_PINS = [
    ("John/review/PRIMARY_BRIEF.template.md", "READ whole once", _J + ": the primary lens brief"),
    ("John/review/CONTROLLING_BRIEF_E1.md", "READ whole once", _J + ": the controlling agent's ruling brief"),
    ("John/review/build_primary_launch.py", "READ whole once", _J + ": the lens-lane builder"),
    ("John/review/build_ctl_launch.py", "READ whole once", _J + ": the controlling-lane builder"),
    ("John/review/append_review_launch_row.py", "READ whole once", _J + ": the review launch recorder"),
    ("John/review/append_review_landing_row.py", "READ whole once", _J + ": the review landing recorder"),
    ("John/review/install_review_output.py", "READ whole once", _J + ": the install step"),
    ("John/fixup/FIXUP1_BRIEF_W2.md", "READ whole once", _J + ": a writer fix-up brief"),
    ("Rev/book_strategy_Rev.md", "READ, through scripts of yours: §8, §10 and §11 only",
     "Revelation's strategy: the review unit, the 8:5/8:6 exception and the lens design"),
    ("Rev/strategy_plan_Rev.json", "READ, through scripts that print keys and short slices", "the strategy plan"),
    ("Rev/writer_lanes/BRIEF_W.template.md", "READ: YOUR PART, OUTPUT, GREEK and SELF-CHECK sections only",
     "the writer brief: the 23-field row schema and the deliverable name"),
    ("Rev/writer_lanes/build_writer_launch.py", "READ in ranges", "Revelation's writer builder: the pattern for a "
     "Revelation builder that uses the Phase 0 MESSAGE, the pin guard and the two checks"),
    ("Rev/writer_lanes/append_launch_row.py", "READ in ranges", "Revelation's writer launch recorder (the pattern)"),
    ("Rev/writer_lanes/append_landing_row.py", "READ in ranges", "Revelation's writer landing recorder (the pattern)"),
    ("Rev/writer_lanes/_validate_writer_part_rev.py", MIRROR + "; run only the mirror copy, on rows files you write",
     "the writer-part validator the applier runs"),
    ("Rev/phase0_lanes/build_launch.py", "READ in ranges: MESSAGE, OPUS_LINE, OPUS_CHECK_LINE, FABLE_CHECK_LINE, FABLE_BOSS_LINE and "
     "the render step; " + MIRROR + " for import by your builder in the mirror", "the Phase 0 builder"),
    ("Rev/tools/TOOLKIT.md", "READ in ranges", "Revelation's toolkit: which checks a lens lane may run"),
    ("Rev/tools/rev_lib.py", MIRROR, "Revelation's library (verse limits, the WEB/RP/SBL slicing)"),
    ("Rev/tools/run_validator_suite.py", MIRROR, "the validator suite a lens lane runs"),
    ("campaign/_launch_message_check.py", MIRROR + "; run only the mirror copy",
     "the shared launch-message check (OW-43: it requires the exact OW-36 list)"),
    ("campaign/_brief_pin_check.py", MIRROR, "the shared brief pin check"),
    ("campaign/_inflight_pin_guard.py", MIRROR + "; run only the mirror copy", "the in-flight pin guard"),
    ("campaign/m8_execution_efficiency.py", "READ in ranges", "the efficiency block every brief carries"),
    ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole once", "the efficiency contract"),
    ("../ERROR_PATTERN_LEDGER.v1.md", "READ the ranges named in your launch message, and OW-43 at lines 4076-4105 "
     "and E-93 at lines 4106-4130, and OW-44 at lines 4132-4163 only", "the error-pattern ledger"),
]
LANES["R0"] = {"attempt": "rev_review_tooling_r0_a1",
               "work": "building the review-round tooling (lens and boss briefs, builder, recorders, applier) for "
                       "checking candidate reading units",
               "model": "opus", "model_line": OPUS_LINE, "pins": R0_PINS}
# OW-42 as amended by OW-44: lane R0's check pair, ONE Fable lane (R0A1, by running) and ONE Opus lane (R0A2, by
# the text), blind to each other; a Fable BOSS (R0B) rules later.
_R0L = "Rev/phase0_landed/R0/"
_R0_FILES = ["final_message.md", "report.json"] + ["review/" + f for f in (
    "BRIEF_FIXUP.template.md", "BRIEF_L1.template.md", "BRIEF_L2.template.md", "BRIEF_L3.template.md",
    "BRIEF_PB.template.md", "BRIEF_RC.template.md", "_test_review_tooling_rev.py", "append_review_landing_row.py",
    "append_review_launch_row.py", "apply_part_ruling.py", "build_review_launch.py", "harness_result.json",
    "install_review_output.py")]
R0A_LANDED = [(_R0L + f, "READ; copy byte-exact into your mirror where you need it; run only copies", "lane R0's " + f +
               ", as landed") for f in _R0_FILES]
R0A_ROWS = [("Rev/writer_landed/%s/%s_rows.jsonl" % (p, p), "READ; copy to OUT before any run", "writer part %s's rows, "
             "as landed (the orchestrator's create-only copy)" % p) for p in ("W1", "W2", "W3", "W4")]
_R0A_VAL = "Rev/writer_lanes/_validate_writer_part_rev.py"
_R0A_KEEP = [p for p in R0_PINS if not p[0].startswith("John/") and p[0] != _R0A_VAL]
R0A1_PINS = R0A_LANDED + R0A_ROWS + [(_R0A_VAL, "READ; RUN from cwd SP only on copies in OUT (it writes its report "
                                     "beside its input); never on a file under SP", "the writer-part validator")] + _R0A_KEEP
R0A2_PINS = R0A_LANDED + [(_R0A_VAL, "READ in ranges", "the writer-part validator")] + _R0A_KEEP
LANES["R0A1"] = {"attempt": "rev_review_tooling_check_r0a1_a1",
                 "work": "checking, by running it, the tooling built for reviewing candidate reading units",
                 "model": "fable", "model_line": FABLE_CHECK_LINE, "pins": R0A1_PINS}
LANES["R0A2"] = {"attempt": "rev_review_tooling_check_r0a2_a1",
                 "work": "checking, by reading it against its binding texts, the tooling built for reviewing candidate "
                         "reading units",
                 "model": "opus", "model_line": OPUS_CHECK_LINE, "pins": R0A2_PINS}
# OW-42 as amended by OW-44: the Fable BOSS ruling on lane R0, from R0A1 (Fable, by running) and R0A2 (Opus, by
# the text).
_R0A1_FILES = ["final_message.md", "check_r0a1.json", "delta_01_harness.json", "delta_02_validator.json",
               "delta_03_fixtures.json", "delta_03_fixtures.landed.json", "delta_03_fixtures.patched.json",
               "delta_04_renders.json", "delta_04_renders.landed.json", "delta_04_renders.patched.json",
               "delta_05_applier.json", "delta_05_applier.landed.json", "delta_05_applier.patched.json",
               "delta_06_patches.json"]
_R0A2_FILES = ["final_message.md", "check_r0a2.json", "work/delta_01.json", "work/delta_02.json", "work/patches.json"]
R0B_CHECKS = [("Rev/phase0_landed/R0A1/" + f, "READ, through scripts of yours where long", "check lane R0A1's " + f +
               " (Fable, by running), as landed") for f in _R0A1_FILES] + [
              ("Rev/phase0_landed/R0A2/" + f, "READ, through scripts of yours where long", "check lane R0A2's " + f +
               " (Opus, by the text), as landed") for f in _R0A2_FILES] + [
              ("Rev/phase0_lanes/BRIEF_" + n + ".md", "READ whole", "the brief lane " + n + " worked to")
              for n in ("R0", "R0A1", "R0A2")]
_R0B_LEDGER = ("../ERROR_PATTERN_LEDGER.v1.md", "READ the ranges named in your launch message, and OW-40 at lines "
               "3772-3799, OW-43 at lines 4076-4105, E-93 at lines 4106-4130 and OW-44 at lines 4132-4163 only",
               "the error-pattern ledger")
_R0B_KEEP = [p for p in R0A1_PINS if p[0] != "../ERROR_PATTERN_LEDGER.v1.md"] + [_R0B_LEDGER] + [
    ("Rev/writer_landed/W5/W5_rows.jsonl", "READ; copy to OUT before any run", "writer part W5's rows, as landed "
     "(the orchestrator's create-only copy); the 8:5/8:6 seam neighbour of W4")]
LANES["R0B"] = {"attempt": "rev_review_tooling_ruling_r0b_a1",
                "work": "ruling on two blind checks of the tooling built for reviewing candidate reading units",
                "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": R0B_CHECKS + _R0B_KEEP}
# OW-44 pair on the owner's persistence order (2026-12-09): LP1 (Fable) and LP2 (Opus), blind; a Fable BOSS later.
_OI = "Rev/owner_inputs/"
LP_PINS = [
    (_OI + "owner_words_2026-12-09.md", "READ whole", "the owner's messages of 2026-12-09, verbatim"),
    (_OI + "orchestrator_plan_draft_2026-12-09.md", "READ whole", "the orchestrator's draft plan, to be judged"),
    (_OI + "CYCLE_STATE_snapshot_2026-12-09.md", "READ, through scripts of yours: headings, counts and short slices",
     "a snapshot of Revelation's chronological cycle log, taken for this check"),
] + [(_OI + "memory_snapshot/" + n, "READ whole", "a snapshot of the orchestrator's private memory file " + n)
     for n in ("MEMORY.md", "bible-chunking-method-record-ow17.md", "m8-orchestration-playbook-ow14.md",
               "dad-lesson-routing-rule.md", "chunking-campaign-governance-lessons.md")] + [
    ("../ORCHESTRATION_PLAYBOOK.v6.md", "READ whole", "the orchestration playbook, latest version"),
    ("../ORCHESTRATION_PLAYBOOK.v1.md", "READ, through scripts of yours", "the orchestration playbook, first version"),
    ("../orchestration_learning_log.v1.jsonl", "READ, through scripts of yours", "the orchestration learning log"),
    ("../orchestration_metrics.v1.json", "READ, through scripts of yours: keys and counts only",
     "the orchestration metrics"),
    ("../BIBLE_CHUNKING_METHOD.v9.md", "READ, through scripts of yours: headings and the sections you need",
     "the cross-generation method record, latest version"),
    ("../BIBLE_CHUNKING_METHOD.v1.md", "READ, through scripts of yours: headings and the sections you need",
     "the cross-generation method record, first version"),
    ("../method_change_proposals.v1.jsonl", "READ, through scripts of yours", "the method-change proposal loop's rows"),
    ("../METHOD_PROPOSER_BRIEF.md", "READ whole", "the brief for each book's method-change proposer"),
    ("../M8_PUBLIC_TRANSPARENCY_README.md", "READ whole", "the public transparency readme"),
    ("../RESUME_PROMPT_CURRENT.md", "READ, through scripts of yours: headings and the sections you need",
     "the campaign's resume carrier"),
    ("campaign/_append_learning_log.py", "READ whole", "the learning-log appender"),
    ("../ERROR_PATTERN_LEDGER.v1.md", "READ the ranges named in your launch message, and OW-14 at lines 1217-1242, "
     "OW-17 with its amendments at lines 1281-1416, OW-18 at lines 1417-1467, and lines 3974-4163 (OW-42 to OW-44) "
     "only; you may also run a script of yours that prints only the ledger's heading lines",
     "the error-pattern ledger"),
]
LANES["LP1"] = {"attempt": "rev_persistence_check_lp1_a1",
                "work": "checking whether the campaign's records keep its method and its lessons persistent and "
                        "findable for later re-runs",
                "model": "fable", "model_line": FABLE_CHECK_LINE, "pins": LP_PINS}
LANES["LP2"] = {"attempt": "rev_persistence_check_lp2_a1",
                "work": "checking whether the campaign's records keep its method and its lessons persistent and "
                        "findable for later re-runs",
                "model": "opus", "model_line": OPUS_CHECK_LINE, "pins": LP_PINS}
MESSAGE = """RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the Apocalypse, \
the book of Revelation, in Greek with a public-domain English translation) for a study corpus: {work}. \
Quotations are short, sliced from public witnesses (Robinson-Pierpont Byzantine text, Unlicense; SBLGNT, CC BY 4.0; \
World English Bible, public domain), and carry their attribution.

AUTHORITY (OW-36; it travels in this message, per OW-11-h). The owner authorized this Opus orchestration and its \
subagents for six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew. The owner's answer, verbatim: \
"Your six-book queue (Recommended)". authorization_ref: lowell_chat_2026-10-14_m8_opus_orchestration_six_book_queue. \
You may verify this in the ledger {ledger} (OW-36, lines 3412-3434; read that range only). {model_line} Within that grant this subagent writes only in its own OUT \
directory. It never runs git, never writes a receipt and never touches the registry.

BRIEF: {brief} sha256 {sha}
First verify that the brief's sha256 equals the digest above. A mismatch is a hard stop: report it and stop. Then read \
the brief whole and execute it. The brief is binding on scope, inputs, budget and outputs.

{efficiency}EFFICIENCY-OUT: {out}

E-19: Never run any existence check, listing, glob or recursive search, whether on SP, on OUT or anywhere else. Every \
path you need is written in the brief; open each by that exact path. State in your final message that you ran no \
listing and no glob. A Grep, Glob or Read call whose path is a directory is a recursive search even when its \
filter names only pinned files: give every call one exact file path.
"""
# The six names are the owner's option text (ledger OW-36), never book-swapped: a port swap once turned them into
# "1 Corinthians, Rom, Revelation, Revelation" and the launch message check did not catch it (2026-12-09, unlaunched).
if "six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew." not in MESSAGE:
    raise SystemExit("REFUSED: the OW-36 book list in MESSAGE is damaged")
WORK = "counting the book's structural signals and porting deterministic checking tools"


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
    spec = LANES[L]
    tag = "" if N == 1 else "_e%d" % N
    out = SCR / ("lane_" + L + tag)
    rows = ["| input | sha256 |", "|---|---|"]
    uses = ["", "How you may use each input:", ""]
    for rel, use, what in spec["pins"]:
        p = (SP / rel).resolve()
        win = "SP\\" + rel.replace("/", "\\")
        rows.append("| `%s` | `%s` |" % (win, sha(p.read_bytes())))
        uses.append("- `%s`: %s. %s." % (win, use, what[0].upper() + what[1:]))
    eff = worker_block(M8)
    tpl = (HERE / ("BRIEF_%s.template.md" % L)).read_text(encoding="utf-8")
    for k, v in ZONE_TEXT.items():
        tpl = tpl.replace(k, v)
    body = (tpl.replace("{{SP}}", str(SP)).replace("{{M8}}", str(M8)).replace("{{OUT}}", str(out))
            .replace("{{PINS}}", "\n".join(rows + uses))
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
    msg = MESSAGE.format(ledger=str(LEDGER), brief=str(brief), sha=bsha, work=spec.get("work", WORK),
                         efficiency=eff, out=str(out), model_line=spec.get("model_line", OPUS_LINE))
    mfile = SCR / ("launch_message_%s%s.txt" % (L, tag))
    write_once(mfile, msg.encode("utf-8"))
    out.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONUTF8="1")
    run = lambda *a: subprocess.run([sys.executable, "-B", *a], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                    encoding="utf-8", env=env)
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "Rev", "--message", str(mfile))
    print(json.dumps({"lane": L, "attempt": spec["attempt"], "execution": N, "brief": str(brief), "brief_sha256": bsha,
                      "pins": len(spec["pins"]), "message": str(mfile), "message_sha256": sha(mfile.read_bytes()),
                      "brief_pin_check": json.loads(pc.stdout)["verdict"],
                      "launch_message_check": json.loads(lm.stdout)["verdict"],
                      "launch_message_gaps": json.loads(lm.stdout)["gaps"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
