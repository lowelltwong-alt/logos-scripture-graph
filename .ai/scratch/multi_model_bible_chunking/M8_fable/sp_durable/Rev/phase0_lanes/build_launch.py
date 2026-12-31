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
MIRROR = "READ; copy byte-exact to the same relative path under OUT\\mirror\\M8_fable\\sp_durable"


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
    ("../greek_substrate/tools/greek_lib.py", MIRROR + " (that is, OUT\\mirror\\M8_fable\\greek_substrate\\tools); READ in "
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
             "`python -B OUT\\mirror\\M8_fable\\sp_durable\\Rev\\tools\\_adapt_tools_rev.py --stage OUT\\stage`, never "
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
             "OUT\\mirror\\M8_fable\\greek_substrate\\tools\\greek_lib.py; never call its load_* functions",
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
             "OUT\\mirror\\M8_fable\\greek_substrate\\tools\\greek_lib.py; never call its load_* functions",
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
     "OUT\\mirror\\M8_fable\\sp_durable\\Rev\\tools\\_adapt_tools_rev_spec.py", "lane T2's spec, as landed"),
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
                    ("Rev/phase0_landed/D/rev_device_inventory.json", "READ; copy byte-exact to OUT\\mirror\\M8_fable\\"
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
                   ("Rev/phase0_landed/D/rev_device_inventory.json", "READ; copy byte-exact to OUT\\mirror\\M8_fable\\"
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
_CAND_USE = ("READ; copy byte-exact to OUT\\mirror\\M8_fable\\sp_durable\\Rev\\tools\\ (the path it would be installed at) "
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
     "OUT\\mirror\\M8_fable\\sp_durable\\Rev\\tools\\ngram7_precure.py; run only that copy", "ngram7 before the cure"),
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
     "OUT\\mirror\\M8_fable\\sp_durable\\campaign\\_inflight_pin_guard.py; run only that copy (--selftest, or import its "
     "check() on trees you build under OUT\\tmp)", "the in-flight pin guard with the folder-target fix"),
    ("Rev/phase0_fix_inputs/_inflight_pin_guard.pre_fix.py", "READ; copy byte-exact to "
     "OUT\\mirror\\M8_fable\\sp_durable\\campaign\\_inflight_pin_guard_prefix.py; run only that copy, the same ways",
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
    ("campaign/m8_execution_efficiency.py", "READ in ranges; you may byte-copy it into your mirror", "the efficiency block every brief carries"),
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
R0A1_PINS = R0A_LANDED + R0A_ROWS + [(_R0A_VAL, "READ; RUN from cwd SP only on copies in OUT (it writes nothing; "
                                     "it prints its verdict); never on a file under SP", "the writer-part validator")] + _R0A_KEEP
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
# OW-44 boss on the owner's persistence order (2026-12-09): LPB (Fable) rules on LP1 (Fable) and LP2 (Opus).
LPB_PINS = [
    ("Rev/phase0_landed/LP1/check_lp1.json", "READ whole", "LP1's check (blind Fable checker), as landed"),
    ("Rev/phase0_landed/LP1/final_message.md", "READ whole", "LP1's final message, as landed"),
    ("Rev/phase0_landed/LP2/check_lp2.json", "READ whole", "LP2's check (blind Opus checker), as landed"),
    ("Rev/phase0_landed/LP2/final_message.md", "READ whole", "LP2's final message, as landed"),
    (_OI + "owner_decisions_2026-12-09.md", "READ whole", "the owner's decisions of 2026-12-09, verbatim; settled"),
] + LP_PINS
LANES["LPB"] = {"attempt": "rev_persistence_boss_lpb_a1",
                "work": "ruling, as the boss, on two blind checks of whether the campaign's records keep its method "
                        "and its lessons persistent and findable for later re-runs",
                "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": LPB_PINS}
# 2026-12-09 owner order (original-language layer): X1 (Opus build); X1A1 (Fable) and X1A2 (Opus) check; X1B rules.
X1_PINS = [
    (_OI + "owner_words_2026-12-09.md", "READ whole", "the owner's messages of 2026-12-09, verbatim"),
    (_OI + "owner_decisions_2026-12-09.md", "READ whole", "the owner's decisions of 2026-12-09, verbatim; settled"),
    (_OI + "lexical_candidates.v1.json", "READ whole", "the approved file sets A-E: sources, commits, licences"),
    ("../lexical_substrate/STAGING_RECEIPT.v1.json", "READ whole",
     "the staging receipt: every staged lexical file's path, size, git blob sha1 and raw sha256"),
    ("Rev/lexical_alignment/compare_rev_words.py", "READ whole",
     "the orchestrator's read-only alignment check of sets A and B against the staged witnesses"),
    ("Rev/lexical_alignment/rev_alignment_check.v1.json", "READ, through scripts of yours: counts and keys",
     "that check's MEASURED result, for comparison with your own re-measurement"),
    ("Rev/Rev_rp.txt", "READ, through scripts of yours", "the staged Byzantine (RP) witness of Revelation"),
    ("Rev/Rev_sbl.txt", "READ, through scripts of yours", "the staged SBLGNT witness of Revelation"),
    ("Rev/tools/TOOLKIT.md", "READ whole", "the conventions of Revelation's tools"),
    ("Rev/tools/rev_lib.py", "READ, through scripts of yours: the witness loaders",
     "Revelation's shared library (how the staged witnesses are loaded)"),
    ("../ERROR_PATTERN_LEDGER.v1.md", "READ the ranges named in your launch message, and OW-18 at lines 1417-1467 "
     "only", "the error-pattern ledger (OW-18: provenance tiers)"),
]
LANES["X1"] = {"attempt": "rev_lexical_build_x1_a1",
               "work": "building the original-language layer (parsing, lemmas, concordance and lexicon entries), with a book "
                       "parameter, for "
                       "Revelation from the owner-approved staged files",
               "model": "opus", "model_line": OPUS_LINE, "pins": X1_PINS}
# 2026-12-09 owner order (original-language layer): X1A1 (Fable) and X1A2 (Opus) check X1 blind; X1B (Fable) rules.
_X1L = "Rev/phase0_landed/X1/"
X1_LANDED = [
    (_X1L + "lexical_layer.py", "READ; byte-copy into your mirror and RUN only the mirror copy", "X1's tool, as landed"),
    (_X1L + "MANIFEST.v1.json", "READ whole", "X1's manifest"),
    (_X1L + "report_x1.json", "READ whole", "X1's report"),
    (_X1L + "final_message.md", "READ whole", "X1's final message"),
    (_X1L + "selftest_result_strict.json", "READ whole", "X1's strict selftest result"),
    (_X1L + "selftest_result_declared.json", "READ whole", "X1's selftest result with the two codes declared"),
    ("../lexical_substrate/derived/Rev/rev_words.v1.jsonl", "READ, through scripts of yours", "X1's words product"),
    ("../lexical_substrate/derived/Rev/rev_lemmas.v1.jsonl", "READ, through scripts of yours", "X1's lemmas product"),
    ("../lexical_substrate/F_code_keys/STAGING_RECEIPT_F.v1.json", "READ whole",
     "the receipt of the two code-key files staged with the owner's yes"),
    ("../lexical_substrate/F_code_keys/morphgnt_sblgnt_README.md", "READ whole",
     "the SBLGNT edition's README: its part-of-speech and parsing-code sections"),
    ("../lexical_substrate/F_code_keys/byztxt_README.md", "READ whole", "the Byzantine edition's README"),
]
X1A_PINS = X1_LANDED + X1_PINS
LANES["X1A1"] = {"attempt": "rev_lexical_check_x1a1_a1",
                 "work": "checking, blind, the original-language layer built for Revelation (parsing, lemmas, "
                         "concordance and lexicon entries) and its faithfulness",
                 "model": "fable", "model_line": FABLE_CHECK_LINE, "pins": X1A_PINS}
LANES["X1A2"] = {"attempt": "rev_lexical_check_x1a2_a1",
                 "work": "checking, blind, the original-language layer built for Revelation (parsing, lemmas, "
                         "concordance and lexicon entries) and its faithfulness",
                 "model": "opus", "model_line": OPUS_CHECK_LINE, "pins": X1A_PINS}
LANES["X1B"] = {"attempt": "rev_lexical_boss_x1b_a1",
                "work": "ruling, as the boss, on two blind checks of the original-language layer built for Revelation",
                "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": [
                    ("Rev/phase0_landed/X1A1/check_x1a1.json", "READ whole", "X1A1's check (Fable), as landed"),
                    ("Rev/phase0_landed/X1A1/final_message.md", "READ whole", "X1A1's final message"),
                    ("Rev/phase0_landed/X1A2/check_x1a2.json", "READ whole", "X1A2's check (Opus), as landed"),
                    ("Rev/phase0_landed/X1A2/final_message.md", "READ whole", "X1A2's final message"),
                ] + X1A_PINS}
# 2026-12-09 X1B ruled GO_AFTER_REVISION: X1R (Opus revision, fix-up round 1 of 2 for the layer, OW-40).
X1R_PINS = [
    ("Rev/phase0_landed/X1B/ruling_x1b.json", "READ whole; binding",
     "the Fable boss's ruling: revision_changes R1-R16, decisions D1-D4 and the rulings they cite"),
    ("Rev/phase0_landed/X1B/final_message.md", "READ whole", "X1B's final message"),
    ("Rev/phase0_landed/X1A1/check_x1a1.json", "READ, through scripts of yours: the findings X1B cites",
     "X1A1's check (Fable), as landed"),
    ("Rev/phase0_landed/X1A2/check_x1a2.json", "READ, through scripts of yours: the findings X1B cites",
     "X1A2's check (Opus), as landed"),
] + X1A_PINS
LANES["X1R"] = {"attempt": "rev_lexical_revise_x1r_a1",
                "work": "revising the original-language layer built for Revelation (parsing, lemmas, concordance and "
                        "lexicon entries) by the boss's sixteen exact changes, with a test for each",
                "model": "opus", "model_line": OPUS_LINE, "pins": X1R_PINS}
# 2026-12-09 X1R landed: blind delta checks X1RA1 (Fable, narrow inputs) and X1RA2 (Opus); X1RB (Fable boss) rules install.
_X1R = "Rev/phase0_landed/X1R/"
_X1RP = "../lexical_substrate/derived/Rev_X1R/"
X1RA_PINS = [
    ("Rev/phase0_landed/X1B/ruling_x1b.json", "READ whole; the binding specification of the change",
     "the Fable boss's ruling: revision_changes R1-R16 and decisions D1-D4"),
    (_X1R + "lexical_layer.py", "READ; byte-copy into your mirror and RUN only the mirror copy", "the revised tool"),
    (_X1R + "revision_record.json", "READ whole; a claim to test, not evidence", "X1R's record of each change"),
    (_X1R + "report_x1r.json", "READ whole", "X1R's report"),
    (_X1R + "final_message.md", "READ whole", "X1R's final message"),
    (_X1R + "selftest_result_strict.json", "READ whole", "X1R's strict selftest result"),
    (_X1R + "selftest_result_declared.json", "READ whole", "X1R's declared selftest result"),
    (_X1RP + "rev_words.v1.jsonl", "READ, through scripts of yours", "the revised words product"),
    (_X1RP + "rev_lemmas.v1.jsonl", "READ, through scripts of yours", "the revised lemmas product"),
    (_X1RP + "MANIFEST.v1.json", "READ, through scripts of yours", "the revised manifest"),
    ("Rev/phase0_landed/X1/lexical_layer.py", "READ, through scripts of yours: the function set, for the diff",
     "X1's tool, before the revision"),
    ("../lexical_substrate/derived/Rev/rev_words.v1.jsonl", "READ, through scripts of yours: untouched fields only",
     "X1's words product, before the revision"),
    ("../lexical_substrate/derived/Rev/rev_lemmas.v1.jsonl", "READ, through scripts of yours: untouched fields only",
     "X1's lemmas product, before the revision"),
    ("../lexical_substrate/STAGING_RECEIPT.v1.json", "READ whole",
     "the staging receipt of sets A-E: every staged file's path, size, git blob sha1 and raw sha256"),
    ("../lexical_substrate/F_code_keys/STAGING_RECEIPT_F.v1.json", "READ whole",
     "the receipt of the two code-key files staged with the owner's yes"),
    ("../lexical_substrate/F_code_keys/morphgnt_sblgnt_README.md", "READ whole",
     "the SBLGNT edition's README: its part-of-speech and parsing-code sections"),
    ("Rev/Rev_rp.txt", "READ, through scripts of yours", "the staged Byzantine (RP) witness of Revelation"),
    ("Rev/Rev_sbl.txt", "READ, through scripts of yours", "the staged SBLGNT witness of Revelation"),
    ("../ERROR_PATTERN_LEDGER.v1.md", "READ the ranges named in your launch message, and OW-18 at lines 1417-1467 "
     "only", "the error-pattern ledger (OW-18: provenance tiers)"),
]
LANES["X1RA1"] = {"attempt": "rev_lexical_check_x1ra1_a1",
                  "work": "checking, blind, the revision of the original-language layer built for Revelation against "
                          "the boss's sixteen exact changes",
                  "model": "fable", "model_line": FABLE_CHECK_LINE, "pins": X1RA_PINS}
LANES["X1RA2"] = {"attempt": "rev_lexical_check_x1ra2_a1",
                  "work": "checking, blind, the revision of the original-language layer built for Revelation against "
                          "the boss's sixteen exact changes",
                  "model": "opus", "model_line": OPUS_CHECK_LINE, "pins": X1RA_PINS}
LANES["X1RB"] = {"attempt": "rev_lexical_boss_x1rb_a1",
                 "work": "ruling, as the boss, on two blind delta checks of the revised original-language layer built "
                         "for Revelation, and on its install",
                 "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": [
                     ("Rev/phase0_landed/X1RA1/check_x1ra1.json", "READ whole", "X1RA1's delta check (Fable)"),
                     ("Rev/phase0_landed/X1RA1/final_message.md", "READ whole", "X1RA1's final message"),
                     ("Rev/phase0_landed/X1RA2/check_x1ra2.json", "READ whole", "X1RA2's delta check (Opus)"),
                     ("Rev/phase0_landed/X1RA2/final_message.md", "READ whole", "X1RA2's final message"),
                 ] + X1RA_PINS}
# 2026-12-09 owner cost choices (a)+(b) (pending OW-46): R1 (Opus build) changes the review tooling.
_RV = "Rev/review/"
R1_PINS = [
    ("Rev/freeze/pending_ledger/OW-46_entry.md", "READ whole", "the owner's two choices, verbatim, and the rule"),
    ("Rev/phase0_landed/R0B/ruling_r0b.json", "READ, through scripts of yours: the design and orchestrator procedures",
     "the Fable boss ruling that installed the review design"),
] + [(_RV + f, "READ; byte-copy into OUT before any change or run", "the installed review tool " + f) for f in (
    "build_review_launch.py", "apply_part_ruling.py", "install_review_output.py", "append_review_launch_row.py",
    "append_review_landing_row.py", "_test_review_tooling_rev.py", "harness_result.json",
    "BRIEF_L1.template.md", "BRIEF_L2.template.md", "BRIEF_PB.template.md", "BRIEF_FIXUP.template.md",
    "BRIEF_RC.template.md", "BRIEF_L3.template.md")] + [
    ("Rev/writer_landed/%s/%s_rows.jsonl" % (p, p), "READ; copy to OUT before any run",
     "writer part %s's rows, as landed" % p) for p in ("W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W10")] + [
    ("Rev/phase0_landed/X1R/report_x1r.json", "READ whole", "the revised layer's report: product schema and tiers"),
    ("../lexical_substrate/derived/Rev_X1R/rev_words.v1.jsonl", "READ, through scripts of yours; the extract's "
     "stand-in input via --layer", "the revised layer's words product (not yet installed)"),
    ("../lexical_substrate/derived/Rev_X1R/rev_lemmas.v1.jsonl", "READ, through scripts of yours; the extract's "
     "stand-in input via --layer", "the revised layer's lemmas product (not yet installed)"),
    ("../lexical_substrate/derived/Rev_X1R/MANIFEST.v1.json", "READ, through scripts of yours; the extract's "
     "stand-in input via --layer", "the revised layer's manifest (not yet installed)"),
]
LANES["R1"] = {"attempt": "rev_review_tooling_r1_a1",
               "work": "changing the review-round tooling so that Fable check lanes get narrow inputs with a per-part "
                       "word-study extract and the per-part boss rulings run in two batches",
               "model": "opus", "model_line": OPUS_LINE, "pins": R1_PINS}
# 2026-12-09 X1RB ruled REVISE_ROUND_2: X1R2 (Opus, round 2 of 2), X1R2A1 (Fable), X1R2A2 (Opus), X1R2B (Fable boss).
_X1RB = "Rev/phase0_landed/X1RB/"
_X1R2 = "Rev/phase0_landed/X1R2/"
_X1R2P = "../lexical_substrate/derived/Rev_X1R2/"
_TOOL_EXTRA = [
    (_OI + "lexical_candidates.v1.json", "READ, through scripts of yours", "the approved file sets: sources and licences "
     "(the tool opens it)"),
    ("Rev/lexical_alignment/rev_alignment_check.v1.json", "READ, through scripts of yours", "the alignment check the "
     "tool pins (the tool opens it)"),
]
X1R2_PINS = [
    (_X1RB + "ruling_x1rb.json", "READ whole; binding", "the Fable boss's ruling: revision_changes S1-S8"),
    (_X1RB + "final_message.md", "READ whole", "X1RB's final message"),
    (_X1RB + "unit_01_f1_f2_aug.json", "READ whole", "X1RB's measurement of the Hebrew bridge"),
    ("Rev/phase0_landed/X1RA1/check_x1ra1.json", "READ, through scripts of yours: the findings X1RB cites",
     "X1RA1's delta check (Fable)"),
    ("Rev/phase0_landed/X1RA2/check_x1ra2.json", "READ, through scripts of yours: the findings X1RB cites",
     "X1RA2's delta check (Opus)"),
] + X1RA_PINS + _TOOL_EXTRA
X1R2A_PINS = [
    (_X1RB + "ruling_x1rb.json", "READ whole; the binding specification of the change", "X1RB's ruling: S1-S8"),
    (_X1R2 + "lexical_layer.py", "READ; byte-copy into your mirror and RUN only the mirror copy", "the round-2 tool"),
    (_X1R2 + "revision_record.json", "READ whole; a claim to test, not evidence", "X1R2's record of each change"),
    (_X1R2 + "report_x1r2.json", "READ whole", "X1R2's report"),
    (_X1R2 + "final_message.md", "READ whole", "X1R2's final message"),
    (_X1R2P + "rev_words.v1.jsonl", "READ, through scripts of yours", "round 2's words product"),
    (_X1R2P + "rev_lemmas.v1.jsonl", "READ, through scripts of yours", "round 2's lemmas product"),
    (_X1R2P + "MANIFEST.v1.json", "READ, through scripts of yours", "round 2's manifest"),
    ("Rev/phase0_landed/X1R/lexical_layer.py", "READ, through scripts of yours: the function set, for the diff",
     "X1R's tool, before round 2"),
    ("../lexical_substrate/derived/Rev_X1R/rev_words.v1.jsonl", "READ, through scripts of yours: S8 byte comparison",
     "X1R's words product"),
    ("../lexical_substrate/derived/Rev_X1R/rev_lemmas.v1.jsonl", "READ, through scripts of yours: untouched fields",
     "X1R's lemmas product"),
    ("../lexical_substrate/STAGING_RECEIPT.v1.json", "READ whole",
     "the staging receipt of sets A-E: every staged file's path, size, git blob sha1 and raw sha256"),
    ("../lexical_substrate/F_code_keys/STAGING_RECEIPT_F.v1.json", "READ whole", "the receipt of the code-key files"),
    ("Rev/Rev_rp.txt", "READ, through scripts of yours", "the staged Byzantine (RP) witness of Revelation"),
    ("Rev/Rev_sbl.txt", "READ, through scripts of yours", "the staged SBLGNT witness of Revelation"),
    ("../ERROR_PATTERN_LEDGER.v1.md", "READ the ranges named in your launch message, and OW-18 at lines 1417-1467 "
     "only", "the error-pattern ledger (OW-18: provenance tiers)"),
] + _TOOL_EXTRA
LANES["X1R2"] = {"attempt": "rev_lexical_revise_x1r2_a1",
                 "work": "revising the original-language layer built for Revelation by the boss's eight exact round-2 "
                         "changes, with a test for each",
                 "model": "opus", "model_line": OPUS_LINE, "pins": X1R2_PINS}
LANES["X1R2A1"] = {"attempt": "rev_lexical_check_x1r2a1_a1",
                   "work": "checking, blind, the round-2 revision of the original-language layer built for Revelation "
                           "against the boss's eight exact changes",
                   "model": "fable", "model_line": FABLE_CHECK_LINE, "pins": X1R2A_PINS}
LANES["X1R2A2"] = {"attempt": "rev_lexical_check_x1r2a2_a1",
                   "work": "checking, blind, the round-2 revision of the original-language layer built for Revelation "
                           "against the boss's eight exact changes",
                   "model": "opus", "model_line": OPUS_CHECK_LINE, "pins": X1R2A_PINS}
LANES["X1R2B"] = {"attempt": "rev_lexical_boss_x1r2b_a1",
                  "work": "ruling, as the boss, on two blind delta checks of the round-2 original-language layer built "
                          "for Revelation, and on its install",
                  "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": [
                      ("Rev/phase0_landed/X1R2A1/check_x1r2a1.json", "READ whole", "X1R2A1's delta check (Fable)"),
                      ("Rev/phase0_landed/X1R2A1/final_message.md", "READ whole", "X1R2A1's final message"),
                      ("Rev/phase0_landed/X1R2A2/check_x1r2a2.json", "READ whole", "X1R2A2's delta check (Opus)"),
                      ("Rev/phase0_landed/X1R2A2/final_message.md", "READ whole", "X1R2A2's final message"),
                  ] + X1R2A_PINS}
# 2026-12-09 OW-47 (owner: one boss per part; full inputs plus the extract): R2 (Opus build), R2A1 (Fable) and
# R2A2 (Opus) blind checks, R2B (Fable boss install ruling).
_RV2 = "Rev/review/"
_R1L = "Rev/phase0_landed/R1/"
_R2L = "Rev/phase0_landed/R2/"
_STANDIN = [(f % "../lexical_substrate/derived/Rev_X1R/", "READ, through scripts of yours; copy into your mirror as "
             "the stand-in layer", "the revised layer's product (a stand-in; not installed)") for f in (
    "%srev_words.v1.jsonl", "%srev_lemmas.v1.jsonl", "%sMANIFEST.v1.json")]
_INSTALLED = [(_RV2 + f, "READ; byte-copy into OUT before any change or run", "the installed review tool " + f)
              for f in ("build_review_launch.py", "apply_part_ruling.py", "install_review_output.py",
                        "append_review_launch_row.py", "append_review_landing_row.py", "_test_review_tooling_rev.py",
                        "harness_result.json", "BRIEF_L1.template.md", "BRIEF_L2.template.md",
                        "BRIEF_PB.template.md", "BRIEF_FIXUP.template.md", "BRIEF_RC.template.md",
                        "BRIEF_L3.template.md")]
_ROWS = [("Rev/writer_landed/%s/%s_rows.jsonl" % (p, p), "READ; copy into your mirror before any run",
          "writer part %s's rows, as landed" % p) for p in ("W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W10")]
_WIT = [("Rev/Rev_rp.txt", "READ, through scripts of yours", "the staged Byzantine (RP) witness of Revelation"),
        ("Rev/Rev_sbl.txt", "READ, through scripts of yours", "the staged SBLGNT witness of Revelation")]
R2_PINS = [
    ("Rev/freeze/pending_ledger/OW-47_entry.md", "READ whole", "the owner's words and choices, verbatim, and the rule"),
    ("Rev/freeze/pending_ledger/OW-46_entry.md", "READ whole", "the earlier choices OW-47 supersedes for Revelation"),
    ("Rev/phase0_landed/R0B/ruling_r0b.json", "READ, through scripts of yours: the design and orchestrator procedures",
     "the Fable boss ruling that installed the review design"),
    (_R1L + "review/make_part_extract.py", "READ; byte-copy into OUT\\review\\ as your starting point",
     "R1's extract tool (landed, not installed)"),
    (_R1L + "review/BRIEF_L2.template.md", "READ only the step-7 wording on grammatical labels",
     "R1's narrowed L2 template (landed, not installed)"),
    (_R1L + "change_record.json", "READ, through scripts of yours: changes C2 and C3 and extract_size",
     "R1's change record"),
    (_R1L + "final_message.md", "READ whole", "R1's final message"),
    ("Rev/phase0_landed/X1R/report_x1r.json", "READ whole", "the revised layer's report: product schema and tiers"),
] + _INSTALLED + _ROWS + _STANDIN + _WIT
R2A_PINS = [
    ("Rev/phase0_lanes/BRIEF_R2.md", "READ whole; the binding specification of the change", "R2's brief"),
    ("Rev/freeze/pending_ledger/OW-47_entry.md", "READ whole", "the owner's words and choices, verbatim"),
] + [(_R2L + "review/" + f, "READ; byte-copy into your mirror; RUN only the mirror copy", "R2's " + f) for f in (
    "build_review_launch.py", "make_part_extract.py", "_test_review_tooling_rev.py", "harness_result.json",
    "BRIEF_L1.template.md", "BRIEF_L2.template.md", "BRIEF_PB.template.md")] + [
    (_R2L + "change_record.json", "READ whole; a claim to test, not evidence", "R2's change record"),
    (_R2L + "report_r2.json", "READ whole", "R2's report"),
    (_R2L + "final_message.md", "READ whole", "R2's final message"),
] + _INSTALLED + _ROWS + _STANDIN + _WIT
LANES["R2"] = {"attempt": "rev_review_tooling_r2_a1",
               "work": "adding the per-part word-study extract to the installed review-round tooling, with tests",
               "model": "opus", "model_line": OPUS_LINE, "pins": R2_PINS}
LANES["R2A1"] = {"attempt": "rev_review_tooling_check_r2a1_a1",
                 "work": "checking, blind, a change that adds a per-part word-study extract to the review-round tooling",
                 "model": "fable", "model_line": FABLE_CHECK_LINE, "pins": R2A_PINS}
LANES["R2A2"] = {"attempt": "rev_review_tooling_check_r2a2_a1",
                 "work": "checking, blind, a change that adds a per-part word-study extract to the review-round tooling",
                 "model": "opus", "model_line": OPUS_CHECK_LINE, "pins": R2A_PINS}
LANES["R2B"] = {"attempt": "rev_review_tooling_boss_r2b_a1",
                "work": "ruling, as the boss, on two blind checks of the word-study extract change to the review-round "
                        "tooling, and on its install",
                "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": [
                    ("Rev/phase0_landed/R2A1/check_r2a1.json", "READ whole", "R2A1's check (Fable)"),
                    ("Rev/phase0_landed/R2A1/final_message.md", "READ whole", "R2A1's final message"),
                    ("Rev/phase0_landed/R2A2/check_r2a2.json", "READ whole", "R2A2's check (Opus)"),
                    ("Rev/phase0_landed/R2A2/final_message.md", "READ whole", "R2A2's final message"),
                ] + R2A_PINS}
# 2026-12-09 the Fable audit (owner-ordered) raised two candidate findings on the layer: X1R2B rules on them.
LANES["X1R2B"]["pins"] = LANES["X1R2B"]["pins"] + [
    ("Rev/freeze/audit_inputs/audit_layer_findings.v1.jsonl", "READ whole; candidate findings to rule on, measured",
     "two candidate findings of the owner-ordered Fable audit on this layer (F-19, F-28), with the lane rows behind them"),
]
# 2026-12-09 X1R2B ruled INSTALL_WITH_BYTE_FIXES: X1R2C (Opus), the one blind confirmation lane (OW-40).
_X1R2F = "Rev/phase0_landed/X1R2F/"
_X1R2P2 = "../lexical_substrate/derived/Rev_X1R2/"
X1R2C_LINE = ("Under OW-42 (Revelation's Fable mesh, superseding OW-25 for this book; ledger lines 3974-4012, which "
                "you may also read) this lane runs on claude-opus-5-5 as the ONE blind confirmation lane OW-40 allows "
                "after a Fable BOSS lane's byte fixes; the orchestrator installs only on its CONFIRMED.")
X1R2C_PINS = [
    ("Rev/phase0_landed/X1R2B/byte_fixes.json", "READ whole", "the boss's two exact replacements, B1 and B2"),
    ("Rev/phase0_landed/X1R2/lexical_layer.py", "READ, through scripts of yours: the byte comparison",
     "the round-2 tool, before the fixes"),
    (_X1R2F + "lexical_layer.py", "READ; byte-copy into OUT and RUN only that copy", "the fixed tool"),
    (_X1R2F + "MANIFEST.v1.json", "READ, through scripts of yours", "the manifest of the orchestrator's rebuild"),
    (_X1R2P2 + "rev_words.v1.jsonl", "READ, through scripts of yours", "round 2's words product"),
    (_X1R2P2 + "rev_lemmas.v1.jsonl", "READ, through scripts of yours", "round 2's lemmas product"),
    (_X1R2P2 + "MANIFEST.v1.json", "READ, through scripts of yours", "round 2's manifest"),
    ("../lexical_substrate/STAGING_RECEIPT.v1.json", "READ whole",
     "the staging receipt of sets A-E: every staged file's path, size, git blob sha1 and raw sha256"),
    ("Rev/Rev_rp.txt", "READ, through scripts of yours (the tool opens it)", "the staged Byzantine (RP) witness"),
    ("Rev/Rev_sbl.txt", "READ, through scripts of yours (the tool opens it)", "the staged SBLGNT witness"),
] + _TOOL_EXTRA
LANES["X1R2C"] = {"attempt": "rev_lexical_confirm_x1r2c_a1",
                  "work": "confirming, blind, two exact wording fixes to the original-language layer built for "
                          "Revelation before its install",
                  "model": "opus", "model_line": X1R2C_LINE, "pins": X1R2C_PINS}
# 2026-12-09 R2 fix-up round 1 (OW-40): R2R (Opus), R2RA1 (Fable), R2RA2 (Opus), R2B2 (Fable boss).
_R2RL = "Rev/phase0_landed/R2R/"
_R2A2L = "Rev/phase0_landed/R2A2/"
_LEX = [("Rev/lexical/" + f, "READ, through scripts of yours; byte-copy into your mirror as its layer", d) for f, d in (
    ("MANIFEST.v1.json", "the installed layer's manifest (key definitions included)"),
    ("rev_words.v1.jsonl", "the installed layer's words product"),
    ("rev_lemmas.v1.jsonl", "the installed layer's lemmas product"),
    ("INSTALL_RECEIPT.v1.json", "the layer's install receipt"))]
_R2A2 = [(_R2A2L + f, "READ whole", d) for f, d in (
    ("check_r2a2.json", "R2A2's check of R2 (Opus): findings F1-F5"),
    ("final_message.md", "R2A2's final message"),
    ("contested_parts.json", "R2A2's per-part count of contested-only lemma rows (stand-in layer)"))]
_R2SET = [(_R2L + "review/" + f, "READ; byte-copy into OUT before any change or run", "R2's landed " + f) for f in (
    "build_review_launch.py", "make_part_extract.py", "_test_review_tooling_rev.py", "harness_result.json",
    "BRIEF_L1.template.md", "BRIEF_L2.template.md", "BRIEF_PB.template.md")]
_R2REC = [(_R2L + f, "READ whole", "R2's " + f) for f in ("change_record.json", "report_r2.json", "final_message.md")]
R2R_PINS = [("Rev/phase0_lanes/BRIEF_R2.md", "READ whole; the binding specification R2 built to", "R2's brief"),
            ("Rev/freeze/pending_ledger/OW-47_entry.md", "READ whole", "the owner's words and choices, verbatim")
            ] + _R2SET + _R2REC + _R2A2 + _LEX + _INSTALLED + _ROWS + _WIT
_R2RSET = [(_R2RL + "review/" + f, "READ; byte-copy into your mirror; RUN only the mirror copy", "R2R's " + f) for f in (
    "build_review_launch.py", "make_part_extract.py", "_test_review_tooling_rev.py", "harness_result.json",
    "BRIEF_L1.template.md", "BRIEF_L2.template.md", "BRIEF_PB.template.md")]
R2RA_PINS = [("Rev/phase0_lanes/BRIEF_R2R.md", "READ whole; the binding specification of the fix-up", "R2R's brief"),
             ("Rev/phase0_lanes/BRIEF_R2.md", "READ whole; the original specification", "R2's brief"),
             ("Rev/freeze/pending_ledger/OW-47_entry.md", "READ whole", "the owner's words and choices, verbatim"),
             (_R2RL + "change_record.json", "READ whole; a claim to test, not evidence", "R2R's change record"),
             (_R2RL + "report_r2r.json", "READ whole", "R2R's report"),
             (_R2RL + "final_message.md", "READ whole", "R2R's final message"),
             ] + _R2RSET + _R2SET + _R2A2 + _LEX + _ROWS + _WIT
LANES["R2R"] = {"attempt": "rev_review_tooling_r2r_a1",
                "work": "fixing, in the first fix-up round, a change that adds a per-part word-study extract to the "
                        "review-round tooling, with tests",
                "model": "opus", "model_line": OPUS_LINE, "pins": R2R_PINS}
LANES["R2RA1"] = {"attempt": "rev_review_tooling_check_r2ra1_a1",
                  "work": "checking, blind, the fix-up of a change that adds a per-part word-study extract to the "
                          "review-round tooling",
                  "model": "fable", "model_line": FABLE_CHECK_LINE, "pins": R2RA_PINS}
LANES["R2RA2"] = {"attempt": "rev_review_tooling_check_r2ra2_a1",
                  "work": "checking, blind, the fix-up of a change that adds a per-part word-study extract to the "
                          "review-round tooling",
                  "model": "opus", "model_line": OPUS_CHECK_LINE, "pins": R2RA_PINS}
LANES["R2B2"] = {"attempt": "rev_review_tooling_boss_r2b2_a1",
                 "work": "ruling, as the boss, on three blind checks of the word-study extract change to the "
                         "review-round tooling and its fix-up, and on its install",
                 "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": [
                     ("Rev/phase0_landed/R2RA1/check_r2ra1.json", "READ whole", "R2RA1's check (Fable)"),
                     ("Rev/phase0_landed/R2RA1/final_message.md", "READ whole", "R2RA1's final message"),
                     ("Rev/phase0_landed/R2RA2/check_r2ra2.json", "READ whole", "R2RA2's check (Opus)"),
                     ("Rev/phase0_landed/R2RA2/final_message.md", "READ whole", "R2RA2's final message"),
                 ] + R2RA_PINS}
# 2026-12-09 R3 (audit F-02, F-03; X1R2B lens rules; owner's parse answer): R3 (Opus), R3A1 (Fable), R3A2 (Opus),
# R3B (Fable boss).
_R3L = "Rev/phase0_landed/R3/"
_INST3 = [(_RV2 + f, "READ; byte-copy into OUT before any change or run (also your harness --baseline)",
           "the installed review tool " + f) for f in ("build_review_launch.py", "make_part_extract.py", "apply_part_ruling.py", "install_review_output.py", "append_review_launch_row.py", "append_review_landing_row.py", "_test_review_tooling_rev.py", "harness_result.json", "BRIEF_L1.template.md", "BRIEF_L2.template.md", "BRIEF_PB.template.md", "BRIEF_FIXUP.template.md", "BRIEF_RC.template.md", "BRIEF_L3.template.md")]
_EXT = [("Rev/review/extracts/%s_word_study.v1.jsonl" % p, "READ only through scripts of yours; byte-copy into your "
         "mirror", "the installed word-study extract of part " + p)
        for p in ("W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W10")]
_R3RULES = [("Rev/phase0_landed/X1R2B/ruling_x1r2b.json", "READ, through scripts of yours: lens_may_rely_on, "
             "lens_must_not, end_review_routes", "the layer's Fable boss ruling (the lens rules)"),
            ("Rev/phase0_landed/R2B2/ruling_r2b2.json", "READ whole", "the Fable boss ruling that installed R2R"),
            ("Rev/phase0_landed/R0B/ruling_r0b.json", "READ, through scripts of yours: the design",
             "the Fable boss ruling that installed the review design"),
            ("Rev/freeze/pending_ledger/OW-47_entry.md", "READ whole", "the owner's words and choices, verbatim")]
_HARN = [(f, "READ; the harness copies it into its mirror by exact path", d) for f, d in (
    ("Rev/strategy_plan_Rev.json", "the binding strategy plan (every extract header names its digest)"),
    ("Rev/book_strategy_Rev.md", "the binding book strategy"),
    ("Rev/writer_lanes/_validate_writer_part_rev.py", "the writer-part validator the harness copies"),
    ("Rev/tools/rev_lib.py", "the Revelation tool library the harness copies"),
    ("Rev/tools/run_validator_suite.py", "the validator suite the harness copies"),
    ("campaign/_brief_pin_check.py", "the shared brief pin check the harness pins"),
    ("campaign/_inflight_pin_guard.py", "the shared in-flight pin guard the harness pins"),
    ("campaign/m8_execution_efficiency.py", "the shared efficiency module the harness pins"))]
R3_PINS = _R3RULES + _INST3 + _EXT + _LEX + _ROWS + _WIT + _HARN
R3A_PINS = [("Rev/phase0_lanes/BRIEF_R3.md", "READ whole; the binding specification of the change", "R3's brief")] + [
    (_R3L + "review/" + f, "READ; byte-copy into your mirror; RUN only the mirror copy", "R3's " + f)
    for f in ("build_review_launch.py", "make_part_extract.py", "apply_part_ruling.py", "install_review_output.py", "append_review_launch_row.py", "append_review_landing_row.py", "_test_review_tooling_rev.py", "harness_result.json", "BRIEF_L1.template.md", "BRIEF_L2.template.md", "BRIEF_PB.template.md", "BRIEF_FIXUP.template.md", "BRIEF_RC.template.md", "BRIEF_L3.template.md")] + [
    (_R3L + "change_record.json", "READ whole; a claim to test, not evidence", "R3's change record"),
    (_R3L + "report_r3.json", "READ whole", "R3's report"),
    (_R3L + "final_message.md", "READ whole", "R3's final message")] + R3_PINS
LANES["R3"] = {"attempt": "rev_review_tooling_r3_a1",
               "work": "adding a second-family Greek lens, a layer re-check step and the layer's lens rules to the "
                       "review-round tooling, with tests",
               "model": "opus", "model_line": OPUS_LINE, "pins": R3_PINS}
LANES["R3A1"] = {"attempt": "rev_review_tooling_check_r3a1_a1",
                 "work": "checking, blind, a change that adds a second-family Greek lens and the layer's lens rules to "
                         "the review-round tooling",
                 "model": "fable", "model_line": FABLE_CHECK_LINE, "pins": R3A_PINS}
LANES["R3A2"] = {"attempt": "rev_review_tooling_check_r3a2_a1",
                 "work": "checking, blind, a change that adds a second-family Greek lens and the layer's lens rules to "
                         "the review-round tooling",
                 "model": "opus", "model_line": OPUS_CHECK_LINE, "pins": R3A_PINS}
LANES["R3B"] = {"attempt": "rev_review_tooling_boss_r3b_a1",
                "work": "ruling, as the boss, on two blind checks of the Greek-lens change to the review-round tooling, "
                        "and on its install",
                "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": [
                    ("Rev/phase0_landed/R3A1/check_r3a1.json", "READ whole", "R3A1's check (Fable)"),
                    ("Rev/phase0_landed/R3A1/final_message.md", "READ whole", "R3A1's final message"),
                    ("Rev/phase0_landed/R3A2/check_r3a2.json", "READ whole", "R3A2's check (Opus)"),
                    ("Rev/phase0_landed/R3A2/final_message.md", "READ whole", "R3A2's final message"),
                ] + R3A_PINS}
# 2026-12-21 PBRW4 (Fable boss): the make-up ruling on part W4 whole and three W2 rows; the first rulings were made on a partial read (R48).
def _pbr_pins():
    pk = json.loads((SP / "Rev/review/makeup_W4/packets.json").read_text(encoding="utf-8"))["packets"]
    pins = [("Rev/review/makeup_W4/" + p["file"], "READ whole, with your file-reading tool", "reading packet: " + p["covers"]) for p in pk]
    pins += [("Rev/writer_landed/%s/%s_rows.jsonl" % (p, p), "COPY to OUT\\work and run tools only on the copy", w) for p, w in (
        ("W4", "THE ROWS UNDER REVIEW: part W4's landed rows"), ("W2", "part W2's landed rows, of which W2-003, W2-006 and W2-007 are under review"))]
    pins += [("Rev/review/accepted/W5_rows.jsonl", "READ only its lines 1 and 2, carried below; give them no finding", "the accepted rows of part W5, for the 8:5/8:6 seam")]
    pins += [("Rev/review/landed/lens_%s_%s.json" % (l, p), "READ by script where you need its bytes; the packets hold its text (all of it for W4, the three rows' share for W2)",
              "lens %s's deliverable on part %s, installed by receipt" % (l, p)) for p in ("W4", "W2") for l in ("L1", "L1F", "L2", "L2O")]
    pins += [("Rev/review/apply_part_ruling.py", "RUN only as `--part W4 --ruling <your draft> --digest-only` (it writes nothing and prints the corrected rows' sha256)", "the ruling applier")]
    pins += [("Rev/review/extracts/%s_word_study.v1.jsonl" % p, "READ only through scripts of yours that print counts and the fields you need, never whole",
              "part %s's word-study extract" % p) for p in ("W4", "W2")]
    by = "READ by script only; every byte test runs against this file"
    return pins + [
        ("Rev/book_strategy_Rev.md", "READ \u00a78, \u00a710 and \u00a711 in full (copied below) and the rest where you check a fact. BINDING", "the reconciled book strategy"),
        ("Rev/strategy_plan_Rev.json", "READ, through scripts of yours", "the machine strategy plan: parts, parents and scrutiny targets"),
        ("Rev/tools/TOOLKIT.md", "READ the sections you need; where it and a tool's code differ, the code is the contract", "the book facts, the hazards and the tools' contracts"),
        ("Rev/Rev_rp.txt", by, "the primary Greek witness, Robinson-Pierpont, one verse per line"),
        ("Rev/Rev_sbl.txt", by, "the secondary Greek witness, SBLGNT, signs kept; it is quoted only to disclose"),
        ("Rev/Rev_web_clean.txt", by, "the WEB text"),
        ("Rev/pmarks_Rev.json", "READ by script", "the mark evidence: RP pilcrows, WEB paragraph starts, SBLGNT sign sites and the RP/SBLGNT difference verses"),
        ("Rev/web_greek_offset_map.json", "READ", "the WEB/Greek crosswalk and its two zones"), ("Rev/verse_inventory.json", "READ", "the per-chapter WEB verse counts"),
        ("Rev/rev_device_inventory.json", "READ by script", "the device spine, its formula keys and the two attribution lines"),
        ("Rev/rev_web_departures.v1.json", "READ by script", "the places where the WEB departs from the Greek in person, number or speaker"),
        ("Rev/tools/rev_lib.py", "IMPORT from your own scripts, running python -B; never run its selftest", "the Revelation library"),
        ("../greek_substrate/tools/greek_lib.py", "READ in ranges; rev_lib loads it at import time; never call its load_* functions", "the Greek substrate library"),
        ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block names"),
        ("Rev/tools/run_validator_suite.py", "RUN only on a private copy of rows in your OUT\\work", "the validator suite"),
        ("Rev/tools/check_tiling.py", "RUN on a private copy with `--range`", "the tiling check"), ("Rev/tools/citation_sweep.py", "RUN on a private copy", "the citation sweep"),
        ("Rev/tools/check_marks.py", "RUN on a private copy", "the mark checker"), ("Rev/tools/sweep.py", "RUN for byte, accent-stripped and skeleton searches", "the witness search tool"),
        ("Rev/writer_lanes/_validate_writer_part_rev.py", "RUN on a private copy holding only one part's rows, with `--part`", "the writer-part validator"),
        ("Rev/phase0_landed/T1B/t1_ruling_t1b.json", "READ, through scripts of yours, the key `writer_brief_rules` only", "the T1B ruling: rules binding on every row"),
        ("Rev/phase0_landed/T3B/t3_ruling_t3b.json", "READ, through scripts of yours, the key `writer_brief_bindings` only", "the T3B ruling: bindings on every row"),
        ("Rev/phase0_landed/FXB/fx_ruling_fxb.json", "READ, through scripts of yours, the key `writer_brief_bindings` only", "the FXB ruling: bindings on every row")]


if (SP / "Rev/review/makeup_W4/packets.json").is_file():
    LANES["PBRW4"] = {"attempt": "rev_review_pbr_w4_a1", "work": "ruling afresh on four blind checks of candidate reading units (chunk rows) of one part, and of three rows of another",
                      "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": _pbr_pins()}
# 2026-12-21: the make-up ruling split in three, because its packets are larger than one run's context.
def _pbr_split(folder, part):
    pk = json.loads((SP / ("Rev/review/%s/packets.json" % folder)).read_text(encoding="utf-8"))["packets"]
    drop = ("Rev/review/makeup_W4/", "Rev/review/accepted/", "Rev/writer_landed/", "Rev/review/landed/lens_", "Rev/review/extracts/", "Rev/review/apply_part_ruling.py")
    pins = [("Rev/review/%s/%s" % (folder, p["file"]), "READ whole, with your file-reading tool, in the order of work", "reading packet: " + p["covers"]) for p in pk]
    pins += [("Rev/writer_landed/%s/%s_rows.jsonl" % (part, part), "COPY to OUT\\work and run tools only on the copy", "part %s's landed rows" % part)]
    pins += [("Rev/review/landed/lens_%s_%s.json" % (l, part), "READ by script where you need its bytes, and only after the passage's first step; the packets hold its text on your rows",
              "lens %s's deliverable on part %s, installed by receipt" % (l, part)) for l in ("L1", "L1F", "L2", "L2O")]
    pins += [("Rev/review/extracts/%s_word_study.v1.jsonl" % part, "READ only through scripts of yours that print counts and the fields you need, never whole", "part %s's word-study extract" % part)]
    if part == "W4":
        pins += [("Rev/review/apply_part_ruling.py", "RUN only as `--part W4 --ruling <your draft> --digest-only` (it writes nothing and prints the corrected rows' sha256)", "the ruling applier")]
    return pins + [p for p in _pbr_pins() if not p[0].startswith(drop)]


for _n, _a, _f, _p in (("PBRW4B", "rev_review_pbr_w4b_a1", "coverage/makeup_W4B", "W4"), ("PBRW2", "rev_review_pbr_w2_a1", "coverage/makeup_W2", "W2")):
    if (SP / ("Rev/review/%s/packets.json" % _f)).is_file():
        LANES[_n] = {"attempt": _a, "work": "ruling afresh on four blind checks of some of the candidate reading units (chunk rows) of one part",
                     "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": _pbr_split(_f, _p)}
# 2026-12-21: the whole-book ruling's first job, the step notes the first judges were not shown, one run per part (parts 3 and 5 together).
def _wbn_pins(name, parts):
    pk = json.loads((SP / ("Rev/review/coverage/%s/packets.json" % name)).read_text(encoding="utf-8"))["packets"]
    drop = ("Rev/review/makeup_W4/", "Rev/review/accepted/", "Rev/writer_landed/", "Rev/review/landed/lens_", "Rev/review/extracts/", "Rev/review/apply_part_ruling.py")
    pins = [("Rev/review/coverage/%s/%s" % (name, p["file"]), "READ whole, with your file-reading tool, in the order of work", "reading packet: " + p["covers"]) for p in pk]
    for part in parts:
        pins += [("Rev/review/accepted/%s_rows.jsonl" % part, "COPY to OUT\\work and run tools only on the copy", "part %s's accepted rows" % part)]
        pins += [("Rev/review/landed/lens_%s_%s.json" % (l, part), "READ by script where you need its bytes; the packets hold the notes and findings you need", "reviewer %s's deliverable on part %s, installed by receipt" % (l, part)) for l in ("L1", "L1F", "L2", "L2O")]
        pins += [("Rev/review/extracts/%s_word_study.v1.jsonl" % part, "READ only through scripts of yours that print counts and the fields you need, never whole", "part %s's word-study extract" % part)]
    return pins + [p for p in _pbr_pins() if not p[0].startswith(drop)]


for _n, _p in (("WBN5", ("W3", "W5")), ("WBN6", ("W6",)), ("WBN8", ("W8",)), ("WBN9", ("W9",)), ("WBN10", ("W10",))):
    if (SP / ("Rev/review/coverage/%s/packets.json" % _n)).is_file():
        LANES[_n] = {"attempt": "rev_review_%s_a1" % _n.lower(), "work": "reading the reviewers' step notes on candidate reading units (chunk rows) that an earlier judge was not shown",
                     "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": _wbn_pins(_n, _p)}
# 2026-12-21: the whole-book ruling's second job, the open questions, in two runs so that each fits one run's context.
def _wbq_pins(name, parts):
    d = json.loads((SP / ("Rev/review/coverage/%s/packets.json" % name)).read_text(encoding="utf-8")); ch = d["changed_parts"]
    drop = ("Rev/review/makeup_W4/", "Rev/review/accepted/", "Rev/writer_landed/", "Rev/review/landed/lens_", "Rev/review/extracts/", "Rev/review/apply_part_ruling.py")
    pins = [("Rev/review/coverage/%s/%s" % (name, p["file"]), "READ whole, with your file-reading tool, in the order of work", "reading packet: " + p["covers"]) for p in d["packets"]]
    pins += [("Rev/review/coverage/%s/draft_W%d_rows.jsonl" % (name, k) if k in ch else "Rev/review/accepted/W%d_rows.jsonl" % k, "COPY to OUT\\work and run tools only on the copy", "part W%d of the draft book%s" % (k, ", with its late corrections" if k in ch else "")) for k in range(1, 11)]
    pins += [("Rev/review/extracts/%s_word_study.v1.jsonl" % p, "READ only through scripts of yours that print counts and the fields you need, never whole", "part %s's word-study extract" % p) for p in parts]
    return pins + [p for p in _pbr_pins() if not p[0].startswith(drop)]


for _n, _p in (("WBQ1", ("W3", "W6", "W7")), ("WBQ2", ("W4", "W6", "W8"))):
    if (SP / ("Rev/review/coverage/%s/packets.json" % _n)).is_file():
        LANES[_n] = {"attempt": "rev_review_%s_a1" % _n.lower(), "work": "ruling on open questions about proposed reading units (chunk rows) that one part of the book could not answer alone",
                     "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": _wbq_pins(_n, _p)}
# 2026-12-21: the whole-book ruling's third and last jobs: the wording classes, and what would change each hard decision.
def _wbct_pins(name, extra):
    d = json.loads((SP / ("Rev/review/coverage/%s/packets.json" % name)).read_text(encoding="utf-8"))
    drop = ("Rev/review/makeup_W4/", "Rev/review/accepted/", "Rev/writer_landed/", "Rev/review/landed/lens_", "Rev/review/extracts/", "Rev/review/apply_part_ruling.py")
    pins = [("Rev/review/coverage/%s/%s" % (name, p["file"]), "READ whole, with your file-reading tool, in the order of work", "reading packet: " + p["covers"]) for p in d["packets"]]
    pins += [("Rev/review/coverage/%s/%s" % (name, f), "COPY to OUT\\work and run tools only on the copy", w) for f, w in extra]
    return pins + [p for p in _pbr_pins() if not p[0].startswith(drop)]


for _n, _w, _x in (("WBC", "ruling on classes of wording in the reasons given for proposed reading units (chunk rows)", (("draft_book.jsonl", "the draft book, 95 rows"), ("class_ids.v1.json", "every statement of the classes by its id"))),
                   ("WBT", "saying what would change settled decisions about proposed reading units (chunk rows)", (("draft_book.jsonl", "the draft book, 95 rows"),))):
    if (SP / ("Rev/review/coverage/%s/packets.json" % _n)).is_file():
        LANES[_n] = {"attempt": "rev_review_%s_a1" % _n.lower(), "work": _w, "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": _wbct_pins(_n, _x)}
# 2026-12-21: the one blind confirmation of the late changes to the reviewed book (OW-40).
if (SP / "Rev/review/coverage/WBF/packets.json").is_file():
    LANES["WBF"] = {"attempt": "rev_review_wbf_a1", "work": "confirming, blind, late changes to the reasons given for proposed reading units (chunk rows)", "model": "fable", "model_line": FABLE_CHECK_LINE,
                    "pins": _wbct_pins("WBF", (("before.jsonl", "BEFORE, the 95 accepted rows"), ("after.jsonl", "AFTER, the 95 rows with the late changes"), ("label_only.v1.json", "the label-only changes, old and new")))}
# 2026-12-21: the fresh readers of the decision record (trail check T10), five shares of the hard passages.
RECORD_LINE = ("Under OW-42 (Revelation's Fable mesh, superseding OW-25 for this book; ledger lines 3974-4012, which you may also read) "
               "this lane runs on Fable as a fresh CHECKER of the record; it rules on nothing.")
if (SP / "Rev/decision_trail/record_packet/papers.json").is_file():
    for _r in json.loads((SP / "Rev/decision_trail/record_packet/papers.json").read_text(encoding="utf-8"))["readers"]:
        _d, _k = "Rev/decision_trail/record_packet/", "Rev/decision_trail/record_kit/"
        _whole = "READ whole, with your file-reading tool, "
        LANES["WBR" + _r["reader"][1:]] = {"attempt": "rev_record_check_%s_a1" % _r["reader"].lower(), "work": "grading the reasons given for proposed reading units (chunk rows), then checking the written record of how they were decided", "model": "fable", "model_line": RECORD_LINE,
            "pins": [(_d + x["file"], _whole + "in step 1", "reasons file") for x in _r["reasons"]]
                    + [(_d + f, _whole + "in step 2, after every grades file is saved", w) for f, w in (("P_who.md", "who did what"), ("P_plan_1.md", "the plan, sections 2 and 3"), ("P_plan_2.md", "the plan, sections 4 to 8"))]
                    + [(_d + x["file"], _whole + "in step 3", "records file") for x in _r["records"]]
                    + [(_k + "word_lookup_rev.py", "RUN in place, with the arguments the brief gives; it writes nothing", "the word lookup"), (_k + "assemble_record_check_rev.py", "RUN in place, once your answers are written; it writes only the --out file", "the assembling tool"), (_k + "todo_%s.json" % _r["reader"], "handed to the assembling tool; you need not read it", "the list of your passages")]}
# 2026-12-22: the find test (trail check T10): a fresh Fable newcomer finds the hardest decision from the index alone, as Luke's find test does.
if (SP / "Rev/decision_trail/index/decision_index_Rev.v1.jsonl").is_file():
    LANES["WBK"] = {"attempt": "rev_find_test_k1_a1", "work": "finding, from the index of the decision record alone, the hardest of the decisions on how the book was divided into reading units (chunk rows), and why it was made", "model": "fable", "model_line": RECORD_LINE,
                    "pins": [("campaign/decision_index/show_decision.py", "RUN in place, with `--index` as shown above; do not open it as text", "the viewer of the index"),
                             ("Rev/decision_trail/index/decision_index_Rev.v1.jsonl", "read through that script; do not print it whole. A script of your own may search it to check your quotes", "the index of the decision record"),
                             ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block names")]}
# 2026-12-22: the one retest of the find test after the viewer's fix (show_decision v3), as Luke's FT3 to FT4: the same brief
# apart from the tool pins (the viewer, the index rebuilt from the corrected record, and the glossary the viewer's header names).
if (SP / "Rev/phase0_lanes/BRIEF_WBK2.template.md").is_file():
    LANES["WBK2"] = {"attempt": "rev_find_test_k2_a1", "work": "finding, from the index of the decision record alone, the hardest of the decisions on how the book was divided into reading units (chunk rows), and why it was made", "model": "fable", "model_line": RECORD_LINE,
                    "pins": [("campaign/decision_index/show_decision.py", "RUN in place, with `--index` as shown above; do not open it as text", "the viewer of the index"),
                             ("Rev/decision_trail/index/decision_index_Rev.v1.jsonl", "read through that script; do not print it whole. A script of your own may search it to check your quotes", "the index of the decision record"),
                             ("campaign/decision_index/GLOSSARY.v1.md", "READ as you need it; the viewer's header points to it", "the glossary of the words the viewer prints"),
                             ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block names")]}
# 2026-12-22: the close-kit port, CK1, as Romans' CK1 (an Opus build lane, checked by one Fable and one Opus blind lane under OW-44);
# the coordinator's ruling: D1 and D2 Opus, D3 and D5 Fable, merged lane A Fable and lane B Opus.
if (SP / "Rev/phase0_lanes/BRIEF_CK1.template.md").is_file():
    LANES["CK1"] = {"attempt": "rev_close_kit_build_ck1_a1", "work": "porting, in a scratch mirror, the scripts and inputs that close a finished book of candidate reading units (chunk rows)",
                    "model": "opus", "model_line": OPUS_LINE,
                    "pins": [('campaign/close_kit/README.md', 'READ whole', 'the order of a close'), ('campaign/_close_book.py', 'READ whole; RUN only on mirror copies', 'the closer'), ('campaign/_make_close_params.py', 'READ in ranges; RUN only on mirror copies', 'the parameter maker'), ('campaign/_build_landed_manifest.py', 'READ in ranges; RUN only on mirror copies', 'the landed-outputs manifest builder'), ('campaign/gen_fable_end_packet.py', 'READ in ranges; RUN only on mirror copies', 'the end-review packet generator'), ('campaign/_test_close_book_gates.py', 'READ in ranges; RUN only on mirror copies', "the closer's gate tests"), ('campaign/_book_close_status_ow12.py', 'READ in ranges; RUN only on mirror copies', 'the close status report'), ('campaign/grader_models.v3.json', 'READ in ranges', 'the grader carrier the closer reads (do not change it)'), ('campaign/close_kit/close_kit_lanes.v1.json', 'READ in ranges', 'close kit: close_kit_lanes.v1.json'), ('campaign/close_kit/make_close_lanes.py', 'READ in ranges', 'close kit: make_close_lanes.py'), ('campaign/close_kit/make_merged_lanes.py', 'READ in ranges', 'close kit: make_merged_lanes.py'), ('campaign/close_kit/add_close_lane.py', 'READ in ranges', 'close kit: add_close_lane.py'), ('campaign/close_kit/install_close_outputs.py', 'READ in ranges', 'close kit: install_close_outputs.py'), ('campaign/close_kit/land_merged_lanes.py', 'READ in ranges', 'close kit: land_merged_lanes.py'), ('campaign/close_kit/ruling_duties.py', 'READ in ranges', 'close kit: ruling_duties.py'), ('campaign/close_kit/retain_scratch_outputs.py', 'READ in ranges', 'close kit: retain_scratch_outputs.py'), ('campaign/close_kit/build_lf_support_sample.py', 'READ in ranges', 'close kit: build_lf_support_sample.py'), ('campaign/close_kit/set_spec_text.py', 'READ in ranges', 'close kit: set_spec_text.py'), ('campaign/close_kit/task_D1.md', 'READ in ranges', 'close kit: task_D1.md'), ('campaign/close_kit/task_D2.md', 'READ in ranges', 'close kit: task_D2.md'), ('campaign/close_kit/task_D3.md', 'READ in ranges', 'close kit: task_D3.md'), ('campaign/close_kit/task_D5.md', 'READ in ranges', 'close kit: task_D5.md'), ('campaign/close_kit/task_MERGED.md', 'READ in ranges', 'close kit: task_MERGED.md'), ('Rom/close/close_kit_install_receipt.v1.json', 'READ whole', "what Romans' own port installed"), ('Rom/close/close_lanes.v1.json', 'READ in ranges; the Romans source to port', 'Romans: close_lanes.v1.json'), ('Rom/close/lane_params.v1.json', 'READ in ranges; the Romans source to port', 'Romans: lane_params.v1.json'), ('Rom/close/close_spec.v1.json', 'READ in ranges; the Romans source to port', 'Romans: close_spec.v1.json'), ('Rom/close/merged_params.v1.json', 'READ in ranges; the Romans source to port', 'Romans: merged_params.v1.json'), ('Rom/close/merged_texts.v1.json', 'READ in ranges; the Romans source to port', 'Romans: merged_texts.v1.json'), ('Rom/close/close_evidence_inputs.v1.json', 'READ in ranges; the Romans source to port', 'Romans: close_evidence_inputs.v1.json'), ('Rom/close/gen_close_evidence_rom.py', 'READ in ranges; the Romans source to port', 'Romans: gen_close_evidence_rom.py'), ('Rom/close/gen_merged_params_rom.py', 'READ in ranges; the Romans source to port', 'Romans: gen_merged_params_rom.py'), ('Rom/close/gen_support_sample_rom.py', 'READ in ranges; the Romans source to port', 'Romans: gen_support_sample_rom.py'), ('Rom/close/gen_reviewed_book_joined.py', 'READ in ranges; the Romans source to port', 'Romans: gen_reviewed_book_joined.py'), ('Rom/close/gen_row_id_crosswalk.py', 'READ in ranges; the Romans source to port', 'Romans: gen_row_id_crosswalk.py'), ('Rom/review/BRIEF_CLOSE.template.md', 'READ in ranges; the Romans source to port', 'Romans: BRIEF_CLOSE.template.md'), ('Rom/review/build_close_launch.py', 'READ in ranges; the Romans source to port', 'Romans: build_close_launch.py'), ('Rom/review/append_close_row.py', 'READ in ranges; the Romans source to port', 'Romans: append_close_row.py'), ('Rom/review/task_MERGED_rom_addendum.md', 'READ in ranges; the Romans source to port', 'Romans: task_MERGED_rom_addendum.md'), ('Rom/review/cwo_sweep_rom.py', 'READ in ranges; the Romans source to port', 'Romans: cwo_sweep_rom.py'), ('Rom/review/gen_rom_boss_audit.py', 'READ in ranges; the Romans source to port', 'Romans: gen_rom_boss_audit.py'), ('Rom/fable_end_review/gen_routed_items_rom.py', 'READ in ranges; the Romans source to port', 'Romans: gen_routed_items_rom.py'), ('Rev/rows_v1_final.manifest.json', 'READ in ranges', "Revelation's final-rows manifest"), ('Rev/review/rev_boss_audit.v1.json', 'READ in ranges', "Revelation's BOSS record"), ('Rev/fable_end_review/routed_items.v1.jsonl', 'READ in ranges', "Revelation's routed items"), ('Rev/close/close_spec.v1.json', 'READ in ranges', "Revelation's close spec"), ('Rev/close/close_params.v1.json', 'READ in ranges', "Revelation's close parameters"), ('Rev/close/gen_reviewed_book_joined_rev.py', 'READ in ranges', "Revelation's joined-book generator"), ('Rev/close/gen_row_id_crosswalk_rev.py', 'READ in ranges', "Revelation's row-id crosswalk generator"), ('Rev/book_strategy_Rev.md', 'READ in ranges', "Revelation's book strategy"), ('Rev/review/rev_review_attempt_receipts.jsonl', 'READ in ranges', "Revelation's review receipts, where the close lanes' rows will go"), ('Rev/rows_v1_final.jsonl', 'never print it whole; read it through scripts in OUT\\work', "Revelation's final rows (95)"), ('../ERROR_PATTERN_LEDGER.v1.md', 'READ OW-42 (lines 3974-4012), OW-43 (lines 4076-4105) and OW-44 (from line 4132 to the next entry) only', 'the M8 ledger: the rulings behind the lane models and the port rule'), ('campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md', 'READ whole', 'the continuation contract the efficiency block names')]}
# 2026-12-22: CK1's check, one Fable and one Opus blind lane on the same brief (OW-44; the coordinator's ruling on the kit port).
for _L, _m, _ln in (("CK1C1", "fable", FABLE_CHECK_LINE), ("CK1C2", "opus", OPUS_CHECK_LINE)):
    if (SP / ("Rev/phase0_lanes/BRIEF_%s.template.md" % _L)).is_file():
        LANES[_L] = {"attempt": "rev_close_kit_check_%s_a1" % _L.lower(), "work": 'checking, blind, a port of the scripts and inputs that close a finished book of candidate reading units (chunk rows), against the files it was ported from',
                     "model": _m, "model_line": _ln, "pins": [('Rev/phase0_lanes/BRIEF_CK1.md', 'READ whole, first', 'the brief CK1 worked under'), ('Rev/close/landed/CK1_e1/INSTALL_PLAN.md', 'READ whole', "CK1's output: INSTALL_PLAN.md"), ('Rev/close/landed/CK1_e1/close_spec_pairs.json', 'READ whole', "CK1's output: close_spec_pairs.json"), ('Rev/close/landed/CK1_e1/final_message.md', 'READ whole', "CK1's output: final_message.md"), ('Rev/close/landed/CK1_e1/install/Rev/close/close_lanes.v1.json', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/close/close_lanes.v1.json"), ('Rev/close/landed/CK1_e1/install/Rev/close/close_spec.v1.json', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/close/close_spec.v1.json"), ('Rev/close/landed/CK1_e1/install/Rev/close/gen_close_evidence_rev.py', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/close/gen_close_evidence_rev.py"), ('Rev/close/landed/CK1_e1/install/Rev/close/gen_merged_params_rev.py', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/close/gen_merged_params_rev.py"), ('Rev/close/landed/CK1_e1/install/Rev/close/gen_support_sample_rev.py', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/close/gen_support_sample_rev.py"), ('Rev/close/landed/CK1_e1/install/Rev/close/lane_params.v1.json', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/close/lane_params.v1.json"), ('Rev/close/landed/CK1_e1/install/Rev/review/BRIEF_CLOSE.template.md', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/review/BRIEF_CLOSE.template.md"), ('Rev/close/landed/CK1_e1/install/Rev/review/append_close_row_rev.py', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/review/append_close_row_rev.py"), ('Rev/close/landed/CK1_e1/install/Rev/review/build_close_launch_rev.py', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/review/build_close_launch_rev.py"), ('Rev/close/landed/CK1_e1/install/Rev/review/task_MERGED_rev_addendum.md', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/review/task_MERGED_rev_addendum.md"), ('Rev/close/landed/CK1_e1/report.json', 'READ whole', "CK1's output: report.json"), ('Rev/close/landed/CK1_e1/shared_tool_patches/campaign/close_kit/make_merged_lanes.py', 'READ in ranges', "CK1's output: shared_tool_patches/campaign/close_kit/make_merged_lanes.py"), ('Rev/close/landed/CK1_e1/shared_tool_patches/make_merged_lanes.py.diff', 'READ in ranges', "CK1's output: shared_tool_patches/make_merged_lanes.py.diff"), ('Rev/close/landed/CK1_e1/work/proof_results.json', "READ in ranges; its 'copied' list names the files CK1 copied into its mirror, by path and digest: you may copy the same files by those exact paths", "CK1's output: work/proof_results.json"), ('campaign/close_kit/README.md', 'READ whole', 'the order of a close'), ('campaign/_close_book.py', 'READ whole; RUN only on mirror copies', 'the closer'), ('campaign/_make_close_params.py', 'READ in ranges; RUN only on mirror copies', 'the parameter maker'), ('campaign/_build_landed_manifest.py', 'READ in ranges; RUN only on mirror copies', 'the landed-outputs manifest builder'), ('campaign/gen_fable_end_packet.py', 'READ in ranges; RUN only on mirror copies', 'the end-review packet generator'), ('campaign/_test_close_book_gates.py', 'READ in ranges; RUN only on mirror copies', "the closer's gate tests"), ('campaign/_book_close_status_ow12.py', 'READ in ranges; RUN only on mirror copies', 'the close status report'), ('campaign/grader_models.v3.json', 'READ in ranges', 'the grader carrier the closer reads (do not change it)'), ('campaign/close_kit/close_kit_lanes.v1.json', 'READ in ranges', 'close kit: close_kit_lanes.v1.json'), ('campaign/close_kit/make_close_lanes.py', 'READ in ranges', 'close kit: make_close_lanes.py'), ('campaign/close_kit/make_merged_lanes.py', 'READ in ranges', 'close kit: make_merged_lanes.py'), ('campaign/close_kit/add_close_lane.py', 'READ in ranges', 'close kit: add_close_lane.py'), ('campaign/close_kit/install_close_outputs.py', 'READ in ranges', 'close kit: install_close_outputs.py'), ('campaign/close_kit/land_merged_lanes.py', 'READ in ranges', 'close kit: land_merged_lanes.py'), ('campaign/close_kit/ruling_duties.py', 'READ in ranges', 'close kit: ruling_duties.py'), ('campaign/close_kit/retain_scratch_outputs.py', 'READ in ranges', 'close kit: retain_scratch_outputs.py'), ('campaign/close_kit/build_lf_support_sample.py', 'READ in ranges', 'close kit: build_lf_support_sample.py'), ('campaign/close_kit/set_spec_text.py', 'READ in ranges', 'close kit: set_spec_text.py'), ('campaign/close_kit/task_D1.md', 'READ in ranges', 'close kit: task_D1.md'), ('campaign/close_kit/task_D2.md', 'READ in ranges', 'close kit: task_D2.md'), ('campaign/close_kit/task_D3.md', 'READ in ranges', 'close kit: task_D3.md'), ('campaign/close_kit/task_D5.md', 'READ in ranges', 'close kit: task_D5.md'), ('campaign/close_kit/task_MERGED.md', 'READ in ranges', 'close kit: task_MERGED.md'), ('Rom/close/close_kit_install_receipt.v1.json', 'READ whole', "what Romans' own port installed"), ('Rom/close/close_lanes.v1.json', 'READ in ranges; the Romans source to port', 'Romans: close_lanes.v1.json'), ('Rom/close/lane_params.v1.json', 'READ in ranges; the Romans source to port', 'Romans: lane_params.v1.json'), ('Rom/close/close_spec.v1.json', 'READ in ranges; the Romans source to port', 'Romans: close_spec.v1.json'), ('Rom/close/merged_params.v1.json', 'READ in ranges; the Romans source to port', 'Romans: merged_params.v1.json'), ('Rom/close/merged_texts.v1.json', 'READ in ranges; the Romans source to port', 'Romans: merged_texts.v1.json'), ('Rom/close/close_evidence_inputs.v1.json', 'READ in ranges; the Romans source to port', 'Romans: close_evidence_inputs.v1.json'), ('Rom/close/gen_close_evidence_rom.py', 'READ in ranges; the Romans source to port', 'Romans: gen_close_evidence_rom.py'), ('Rom/close/gen_merged_params_rom.py', 'READ in ranges; the Romans source to port', 'Romans: gen_merged_params_rom.py'), ('Rom/close/gen_support_sample_rom.py', 'READ in ranges; the Romans source to port', 'Romans: gen_support_sample_rom.py'), ('Rom/close/gen_reviewed_book_joined.py', 'READ in ranges; the Romans source to port', 'Romans: gen_reviewed_book_joined.py'), ('Rom/close/gen_row_id_crosswalk.py', 'READ in ranges; the Romans source to port', 'Romans: gen_row_id_crosswalk.py'), ('Rom/review/BRIEF_CLOSE.template.md', 'READ in ranges; the Romans source to port', 'Romans: BRIEF_CLOSE.template.md'), ('Rom/review/build_close_launch.py', 'READ in ranges; the Romans source to port', 'Romans: build_close_launch.py'), ('Rom/review/append_close_row.py', 'READ in ranges; the Romans source to port', 'Romans: append_close_row.py'), ('Rom/review/task_MERGED_rom_addendum.md', 'READ in ranges; the Romans source to port', 'Romans: task_MERGED_rom_addendum.md'), ('Rom/review/cwo_sweep_rom.py', 'READ in ranges; the Romans source to port', 'Romans: cwo_sweep_rom.py'), ('Rom/review/gen_rom_boss_audit.py', 'READ in ranges; the Romans source to port', 'Romans: gen_rom_boss_audit.py'), ('Rom/fable_end_review/gen_routed_items_rom.py', 'READ in ranges; the Romans source to port', 'Romans: gen_routed_items_rom.py'), ('Rev/rows_v1_final.manifest.json', 'READ in ranges', "Revelation's final-rows manifest"), ('Rev/review/rev_boss_audit.v1.json', 'READ in ranges', "Revelation's BOSS record"), ('Rev/fable_end_review/routed_items.v1.jsonl', 'READ in ranges', "Revelation's routed items"), ('Rev/close/close_spec.v1.json', 'READ in ranges', "Revelation's close spec"), ('Rev/close/close_params.v1.json', 'READ in ranges', "Revelation's close parameters"), ('Rev/close/gen_reviewed_book_joined_rev.py', 'READ in ranges', "Revelation's joined-book generator"), ('Rev/close/gen_row_id_crosswalk_rev.py', 'READ in ranges', "Revelation's row-id crosswalk generator"), ('Rev/book_strategy_Rev.md', 'READ in ranges', "Revelation's book strategy"), ('Rev/review/rev_review_attempt_receipts.jsonl', 'READ in ranges', "Revelation's review receipts, where the close lanes' rows will go"), ('Rev/rows_v1_final.jsonl', 'never print it whole; read it through scripts in OUT\\work', "Revelation's final rows (95)"), ('../ERROR_PATTERN_LEDGER.v1.md', 'READ OW-42 (lines 3974-4012), OW-43 (lines 4076-4105) and OW-44 (from line 4132 to the next entry) only', 'the M8 ledger: the rulings behind the lane models and the port rule'), ('Rev/phase0_lanes/build_launch.py', 'READ in ranges; RUN only on mirror copies', 'a file CK1 read in context'), ('campaign/_launch_message_check.py', 'READ in ranges; RUN only on mirror copies', 'a file CK1 read in context'), ('campaign/m8_execution_efficiency.py', 'READ in ranges; RUN only on mirror copies', 'a file CK1 read in context'), ('Rev/review/landed/lens_L1_W1.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/landed/lens_L1F_W1.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/close/reviewed_book_changes.v1.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/landed/fixup_W3_changes.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/landed/fixup_W5_changes.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/landed/ruling_PB_W1.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/coverage/ruling_WBQ1.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/coverage/ruling_WBC.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/coverage/confirm_WBF.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/coverage/confirm_WBF_followup.json', 'READ in ranges', 'a file CK1 read in context'), ('campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md', 'READ whole', 'the continuation contract the efficiency block names')]}
# 2026-12-22: the batched Fable boss on CK1 and its two checks (OW-42; OW-44 rule 2).
if (SP / "Rev/phase0_lanes/BRIEF_CK1B.template.md").is_file():
    LANES["CK1B"] = {"attempt": "rev_close_kit_boss_ck1b_a1", "work": 'the boss ruling, by evidence, on a port of the scripts and inputs that close a finished book of candidate reading units (chunk rows), and on two blind checks of that port',
                     "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": [('Rev/phase0_lanes/BRIEF_CK1.md', 'READ whole, first', 'the brief CK1 worked under'), ('Rev/close/landed/CK1_e1/INSTALL_PLAN.md', 'READ whole', "CK1's output: INSTALL_PLAN.md"), ('Rev/close/landed/CK1_e1/close_spec_pairs.json', 'READ whole', "CK1's output: close_spec_pairs.json"), ('Rev/close/landed/CK1_e1/final_message.md', 'READ whole', "CK1's output: final_message.md"), ('Rev/close/landed/CK1_e1/install/Rev/close/close_lanes.v1.json', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/close/close_lanes.v1.json"), ('Rev/close/landed/CK1_e1/install/Rev/close/close_spec.v1.json', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/close/close_spec.v1.json"), ('Rev/close/landed/CK1_e1/install/Rev/close/gen_close_evidence_rev.py', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/close/gen_close_evidence_rev.py"), ('Rev/close/landed/CK1_e1/install/Rev/close/gen_merged_params_rev.py', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/close/gen_merged_params_rev.py"), ('Rev/close/landed/CK1_e1/install/Rev/close/gen_support_sample_rev.py', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/close/gen_support_sample_rev.py"), ('Rev/close/landed/CK1_e1/install/Rev/close/lane_params.v1.json', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/close/lane_params.v1.json"), ('Rev/close/landed/CK1_e1/install/Rev/review/BRIEF_CLOSE.template.md', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/review/BRIEF_CLOSE.template.md"), ('Rev/close/landed/CK1_e1/install/Rev/review/append_close_row_rev.py', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/review/append_close_row_rev.py"), ('Rev/close/landed/CK1_e1/install/Rev/review/build_close_launch_rev.py', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/review/build_close_launch_rev.py"), ('Rev/close/landed/CK1_e1/install/Rev/review/task_MERGED_rev_addendum.md', 'READ in ranges; copy into your mirror at its install path', "CK1's output: install/Rev/review/task_MERGED_rev_addendum.md"), ('Rev/close/landed/CK1_e1/report.json', 'READ whole', "CK1's output: report.json"), ('Rev/close/landed/CK1_e1/shared_tool_patches/campaign/close_kit/make_merged_lanes.py', 'READ in ranges', "CK1's output: shared_tool_patches/campaign/close_kit/make_merged_lanes.py"), ('Rev/close/landed/CK1_e1/shared_tool_patches/make_merged_lanes.py.diff', 'READ in ranges', "CK1's output: shared_tool_patches/make_merged_lanes.py.diff"), ('Rev/close/landed/CK1_e1/work/proof_results.json', "READ in ranges; its 'copied' list names the files CK1 copied into its mirror, by path and digest: you may copy the same files by those exact paths", "CK1's output: work/proof_results.json"), ('campaign/close_kit/README.md', 'READ whole', 'the order of a close'), ('campaign/_close_book.py', 'READ whole; RUN only on mirror copies', 'the closer'), ('campaign/_make_close_params.py', 'READ in ranges; RUN only on mirror copies', 'the parameter maker'), ('campaign/_build_landed_manifest.py', 'READ in ranges; RUN only on mirror copies', 'the landed-outputs manifest builder'), ('campaign/gen_fable_end_packet.py', 'READ in ranges; RUN only on mirror copies', 'the end-review packet generator'), ('campaign/_test_close_book_gates.py', 'READ in ranges; RUN only on mirror copies', "the closer's gate tests"), ('campaign/_book_close_status_ow12.py', 'READ in ranges; RUN only on mirror copies', 'the close status report'), ('campaign/grader_models.v3.json', 'READ in ranges', 'the grader carrier the closer reads (do not change it)'), ('campaign/close_kit/close_kit_lanes.v1.json', 'READ in ranges', 'close kit: close_kit_lanes.v1.json'), ('campaign/close_kit/make_close_lanes.py', 'READ in ranges', 'close kit: make_close_lanes.py'), ('campaign/close_kit/make_merged_lanes.py', 'READ in ranges', 'close kit: make_merged_lanes.py'), ('campaign/close_kit/add_close_lane.py', 'READ in ranges', 'close kit: add_close_lane.py'), ('campaign/close_kit/install_close_outputs.py', 'READ in ranges', 'close kit: install_close_outputs.py'), ('campaign/close_kit/land_merged_lanes.py', 'READ in ranges', 'close kit: land_merged_lanes.py'), ('campaign/close_kit/ruling_duties.py', 'READ in ranges', 'close kit: ruling_duties.py'), ('campaign/close_kit/retain_scratch_outputs.py', 'READ in ranges', 'close kit: retain_scratch_outputs.py'), ('campaign/close_kit/build_lf_support_sample.py', 'READ in ranges', 'close kit: build_lf_support_sample.py'), ('campaign/close_kit/set_spec_text.py', 'READ in ranges', 'close kit: set_spec_text.py'), ('campaign/close_kit/task_D1.md', 'READ in ranges', 'close kit: task_D1.md'), ('campaign/close_kit/task_D2.md', 'READ in ranges', 'close kit: task_D2.md'), ('campaign/close_kit/task_D3.md', 'READ in ranges', 'close kit: task_D3.md'), ('campaign/close_kit/task_D5.md', 'READ in ranges', 'close kit: task_D5.md'), ('campaign/close_kit/task_MERGED.md', 'READ in ranges', 'close kit: task_MERGED.md'), ('Rom/close/close_kit_install_receipt.v1.json', 'READ whole', "what Romans' own port installed"), ('Rom/close/close_lanes.v1.json', 'READ in ranges; the Romans source to port', 'Romans: close_lanes.v1.json'), ('Rom/close/lane_params.v1.json', 'READ in ranges; the Romans source to port', 'Romans: lane_params.v1.json'), ('Rom/close/close_spec.v1.json', 'READ in ranges; the Romans source to port', 'Romans: close_spec.v1.json'), ('Rom/close/merged_params.v1.json', 'READ in ranges; the Romans source to port', 'Romans: merged_params.v1.json'), ('Rom/close/merged_texts.v1.json', 'READ in ranges; the Romans source to port', 'Romans: merged_texts.v1.json'), ('Rom/close/close_evidence_inputs.v1.json', 'READ in ranges; the Romans source to port', 'Romans: close_evidence_inputs.v1.json'), ('Rom/close/gen_close_evidence_rom.py', 'READ in ranges; the Romans source to port', 'Romans: gen_close_evidence_rom.py'), ('Rom/close/gen_merged_params_rom.py', 'READ in ranges; the Romans source to port', 'Romans: gen_merged_params_rom.py'), ('Rom/close/gen_support_sample_rom.py', 'READ in ranges; the Romans source to port', 'Romans: gen_support_sample_rom.py'), ('Rom/close/gen_reviewed_book_joined.py', 'READ in ranges; the Romans source to port', 'Romans: gen_reviewed_book_joined.py'), ('Rom/close/gen_row_id_crosswalk.py', 'READ in ranges; the Romans source to port', 'Romans: gen_row_id_crosswalk.py'), ('Rom/review/BRIEF_CLOSE.template.md', 'READ in ranges; the Romans source to port', 'Romans: BRIEF_CLOSE.template.md'), ('Rom/review/build_close_launch.py', 'READ in ranges; the Romans source to port', 'Romans: build_close_launch.py'), ('Rom/review/append_close_row.py', 'READ in ranges; the Romans source to port', 'Romans: append_close_row.py'), ('Rom/review/task_MERGED_rom_addendum.md', 'READ in ranges; the Romans source to port', 'Romans: task_MERGED_rom_addendum.md'), ('Rom/review/cwo_sweep_rom.py', 'READ in ranges; the Romans source to port', 'Romans: cwo_sweep_rom.py'), ('Rom/review/gen_rom_boss_audit.py', 'READ in ranges; the Romans source to port', 'Romans: gen_rom_boss_audit.py'), ('Rom/fable_end_review/gen_routed_items_rom.py', 'READ in ranges; the Romans source to port', 'Romans: gen_routed_items_rom.py'), ('Rev/rows_v1_final.manifest.json', 'READ in ranges', "Revelation's final-rows manifest"), ('Rev/review/rev_boss_audit.v1.json', 'READ in ranges', "Revelation's BOSS record"), ('Rev/fable_end_review/routed_items.v1.jsonl', 'READ in ranges', "Revelation's routed items"), ('Rev/close/close_spec.v1.json', 'READ in ranges', "Revelation's close spec"), ('Rev/close/close_params.v1.json', 'READ in ranges', "Revelation's close parameters"), ('Rev/close/gen_reviewed_book_joined_rev.py', 'READ in ranges', "Revelation's joined-book generator"), ('Rev/close/gen_row_id_crosswalk_rev.py', 'READ in ranges', "Revelation's row-id crosswalk generator"), ('Rev/book_strategy_Rev.md', 'READ in ranges', "Revelation's book strategy"), ('Rev/review/rev_review_attempt_receipts.jsonl', 'READ in ranges', "Revelation's review receipts, where the close lanes' rows will go"), ('Rev/rows_v1_final.jsonl', 'never print it whole; read it through scripts in OUT\\work', "Revelation's final rows (95)"), ('../ERROR_PATTERN_LEDGER.v1.md', 'READ OW-42 (lines 3974-4012), OW-43 (lines 4076-4105) and OW-44 (from line 4132 to the next entry) only', 'the M8 ledger: the rulings behind the lane models and the port rule'), ('Rev/phase0_lanes/build_launch.py', 'READ in ranges; RUN only on mirror copies', 'a file CK1 read in context'), ('campaign/_launch_message_check.py', 'READ in ranges; RUN only on mirror copies', 'a file CK1 read in context'), ('campaign/m8_execution_efficiency.py', 'READ in ranges; RUN only on mirror copies', 'a file CK1 read in context'), ('Rev/review/landed/lens_L1_W1.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/landed/lens_L1F_W1.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/close/reviewed_book_changes.v1.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/landed/fixup_W3_changes.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/landed/fixup_W5_changes.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/landed/ruling_PB_W1.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/coverage/ruling_WBQ1.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/coverage/ruling_WBC.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/coverage/confirm_WBF.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/review/coverage/confirm_WBF_followup.json', 'READ in ranges', 'a file CK1 read in context'), ('Rev/close/landed/CK1C1_e1/check.json', 'READ whole', "CK1C1's verdict and findings"), ('Rev/close/landed/CK1C1_e1/delta_01_static_read.json', 'READ in ranges', "CK1C1's evidence: delta_01_static_read.json"), ('Rev/close/landed/CK1C1_e1/delta_02_mirror_and_verdict.json', 'READ in ranges', "CK1C1's evidence: delta_02_mirror_and_verdict.json"), ('Rev/close/landed/CK1C1_e1/final_message.md', 'READ whole', "CK1C1's verdict and findings"), ('Rev/close/landed/CK1C1_e1/work/facts.json', 'READ in ranges', "CK1C1's evidence: work/facts.json"), ('Rev/close/landed/CK1C1_e1/work/mirror_results.json', 'READ in ranges', "CK1C1's evidence: work/mirror_results.json"), ('Rev/close/landed/CK1C1_e1/work/Rev__close__close_lanes.v1.json.diff', 'READ in ranges', "CK1C1's evidence: work/Rev__close__close_lanes.v1.json.diff"), ('Rev/close/landed/CK1C1_e1/work/Rev__close__close_spec.v1.json.diff', 'READ in ranges', "CK1C1's evidence: work/Rev__close__close_spec.v1.json.diff"), ('Rev/close/landed/CK1C1_e1/work/Rev__close__gen_close_evidence_rev.py.diff', 'READ in ranges', "CK1C1's evidence: work/Rev__close__gen_close_evidence_rev.py.diff"), ('Rev/close/landed/CK1C1_e1/work/Rev__close__gen_merged_params_rev.py.diff', 'READ in ranges', "CK1C1's evidence: work/Rev__close__gen_merged_params_rev.py.diff"), ('Rev/close/landed/CK1C1_e1/work/Rev__close__gen_support_sample_rev.py.diff', 'READ in ranges', "CK1C1's evidence: work/Rev__close__gen_support_sample_rev.py.diff"), ('Rev/close/landed/CK1C1_e1/work/Rev__close__lane_params.v1.json.diff', 'READ in ranges', "CK1C1's evidence: work/Rev__close__lane_params.v1.json.diff"), ('Rev/close/landed/CK1C1_e1/work/Rev__review__append_close_row_rev.py.diff', 'READ in ranges', "CK1C1's evidence: work/Rev__review__append_close_row_rev.py.diff"), ('Rev/close/landed/CK1C1_e1/work/Rev__review__BRIEF_CLOSE.template.md.diff', 'READ in ranges', "CK1C1's evidence: work/Rev__review__BRIEF_CLOSE.template.md.diff"), ('Rev/close/landed/CK1C1_e1/work/Rev__review__build_close_launch_rev.py.diff', 'READ in ranges', "CK1C1's evidence: work/Rev__review__build_close_launch_rev.py.diff"), ('Rev/close/landed/CK1C1_e1/work/Rev__review__task_MERGED_rev_addendum.md.diff', 'READ in ranges', "CK1C1's evidence: work/Rev__review__task_MERGED_rev_addendum.md.diff"), ('Rev/close/landed/CK1C2_e1/check.json', 'READ whole', "CK1C2's verdict and findings"), ('Rev/close/landed/CK1C2_e1/final_message.md', 'READ whole', "CK1C2's verdict and findings"), ('Rev/close/landed/CK1C2_e1/work/diffs/append_close_row_rev.py.diff', 'READ in ranges', "CK1C2's evidence: work/diffs/append_close_row_rev.py.diff"), ('Rev/close/landed/CK1C2_e1/work/diffs/BRIEF_CLOSE.template.md.diff', 'READ in ranges', "CK1C2's evidence: work/diffs/BRIEF_CLOSE.template.md.diff"), ('Rev/close/landed/CK1C2_e1/work/diffs/build_close_launch_rev.py.diff', 'READ in ranges', "CK1C2's evidence: work/diffs/build_close_launch_rev.py.diff"), ('Rev/close/landed/CK1C2_e1/work/diffs/close_lanes.v1.json.diff', 'READ in ranges', "CK1C2's evidence: work/diffs/close_lanes.v1.json.diff"), ('Rev/close/landed/CK1C2_e1/work/diffs/close_spec.v1.json.diff', 'READ in ranges', "CK1C2's evidence: work/diffs/close_spec.v1.json.diff"), ('Rev/close/landed/CK1C2_e1/work/diffs/gen_close_evidence_rev.py.diff', 'READ in ranges', "CK1C2's evidence: work/diffs/gen_close_evidence_rev.py.diff"), ('Rev/close/landed/CK1C2_e1/work/diffs/gen_merged_params_rev.py.diff', 'READ in ranges', "CK1C2's evidence: work/diffs/gen_merged_params_rev.py.diff"), ('Rev/close/landed/CK1C2_e1/work/diffs/gen_support_sample_rev.py.diff', 'READ in ranges', "CK1C2's evidence: work/diffs/gen_support_sample_rev.py.diff"), ('Rev/close/landed/CK1C2_e1/work/diffs/lane_params.v1.json.diff', 'READ in ranges', "CK1C2's evidence: work/diffs/lane_params.v1.json.diff"), ('Rev/close/landed/CK1C2_e1/work/diffs/make_merged_lanes.py.diff', 'READ in ranges', "CK1C2's evidence: work/diffs/make_merged_lanes.py.diff"), ('Rev/close/landed/CK1C2_e1/work/diffs/task_MERGED_rev_addendum.md.diff', 'READ in ranges', "CK1C2's evidence: work/diffs/task_MERGED_rev_addendum.md.diff"), ('Rev/close/landed/CK1C2_e1/work/facts.json', 'READ in ranges', "CK1C2's evidence: work/facts.json"), ('Rev/close/landed/CK1C2_e1/work/refusals.json', 'READ in ranges', "CK1C2's evidence: work/refusals.json"), ('campaign/grader_models.v4.json', 'READ in ranges; copy into your mirror', 'the v4 carrier with the per-lane model map (installed)'), ('campaign/gen_grader_models_v4.py', 'READ in ranges; copy into your mirror', "the v4 carrier's generator (installed)"), ('Rom/review/build_review_launch.py', 'READ lines 270-300', "Romans' other-book pattern (CK1C2's F2 reference)"), ('campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md', 'READ whole', 'the continuation contract the efficiency block names')]}
# 2026-12-22: the ONE Fable blind confirm of the WEB-quote byte fix (R179; OW-40; OW-42).
if (SP / "Rev/phase0_lanes/BRIEF_WC1.template.md").is_file():
    LANES["WC1"] = {"attempt": "rev_close_webfix_confirm_wc1_a1", "work": 'one blind confirm of a byte fix in two candidate reading units (chunk rows) of a reviewed book, against the witnesses',
                    "model": "fable", "model_line": FABLE_CHECK_LINE, "pins": [('Rev/close/reviewed_book_joined.v1.jsonl.pre_b93d26f176a2', 'READ lines 83 and 85 only; copy into your mirror', 'the reviewed book BEFORE the byte fix'), ('Rev/close/reviewed_book_joined.v1.jsonl', 'READ lines 83 and 85 only; copy into your mirror; a script may compare all 95 lines', 'the reviewed book AFTER the byte fix'), ('Rev/Rev_web_clean.txt', 'READ lines 530-584 only (chapters 20 and 21); slice verses by code', 'the WEB witness'), ('Rev/Rev_rp.txt', 'READ lines 357-363 only; slice verses by code', 'the RP witness, Rev.21.1-Rev.21.7 (lines 357-363)'), ('Rev/tools/check_web_quotes.py', 'READ in ranges; copy into your mirror and RUN there only', 'the suite member that encodes the quotation conventions'), ('campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md', 'READ whole', 'the continuation contract the efficiency block names')]}
# 2026-12-22: the Fable boss on the two blind merged-close lanes (OW-42; OW-44 rule 2).
if (SP / "Rev/phase0_lanes/BRIEF_MB.template.md").is_file():
    LANES["MB"] = {"attempt": "rev_merged_close_boss_mb_a1", "work": 'the boss ruling, by evidence, on two blind gradings of the close of a finished book of candidate reading units (chunk rows)',
                   "model": "fable", "model_line": FABLE_BOSS_LINE.replace("runs on Fable as the BOSS", "runs on claude-fable-5-2 as the BOSS"), "pins": [('Rev/review/task_MERGED.md', 'READ whole, first', 'the shared task both lanes worked under'), ('Rev/review/BRIEF_MERGED_A.md', 'READ whole', 'the brief lane A (claude-fable-5-2) worked under'), ('Rev/review/BRIEF_MERGED_B.md', 'READ whole', 'the brief lane B (claude-opus-5-5) worked under'), ('Rev/merged_close/lane_a_e1/final_message.md', 'READ whole', "lane A's final message, as landed"), ('Rev/merged_close/lane_a_e1/postcheck.json', 'READ, through scripts of yours', "lane A's postcheck, as landed"), ('Rev/merged_close/lane_a_e1/final_check.json', 'READ, through scripts of yours', "lane A's final check, as landed"), ('Rev/merged_close/lane_a_e1/items_20_23.json', 'READ, through scripts of yours', "lane A's items 20-23, as landed"), ('Rev/merged_close/lane_a_e1/named_questions.json', 'READ, through scripts of yours', "lane A's named questions, as landed"), ('Rev/merged_close/lane_a_e1/lane_meta.json', 'READ by key', "lane A's lane record, as landed"), ('Rev/merged_close/lane_b_e1/final_message.md', 'READ whole', "lane B's final message, as landed"), ('Rev/merged_close/lane_b_e1/postcheck.json', 'READ, through scripts of yours', "lane B's postcheck, as landed"), ('Rev/merged_close/lane_b_e1/final_check.json', 'READ, through scripts of yours', "lane B's final check, as landed"), ('Rev/merged_close/lane_b_e1/items_20_23.json', 'READ, through scripts of yours', "lane B's items 20-23, as landed"), ('Rev/merged_close/lane_b_e1/named_questions.json', 'READ, through scripts of yours', "lane B's named questions, as landed"), ('Rev/merged_close/lane_b_e1/lane_meta.json', 'READ by key', "lane B's lane record, as landed"), ('Rev/review/MERGED_A_result.json', 'READ whole', "lane A's result file"), ('Rev/review/MERGED_B_result.json', 'READ whole', "lane B's result file"), ('Rev/merged_close/landing_manifest.v1.json', 'READ', 'the landing manifest of the pair'), ('Rev/close/merged_params.v1.json', 'READ by key', 'the parameters both lanes were built from'), ('Rev/close/dry_report_after_merged_lanes/gates.json', 'READ by script', 'the gates of a dry report run after both lanes landed'), ('Rev/close/dry_report_after_merged_lanes/dry_report.json', 'READ by key', 'that dry report'), ('Rev/close/dry_report_for_merged_lanes/gates.json', 'READ by script', 'the gates of the dry report the lanes were given'), ('campaign/_close_book.py', 'READ lines 398-402 and 444-524 only', "the close tool's rule on the merged lanes' files"), ('Rev/close/close_params.v1.json', 'READ by key: UNMET_TYPES and DUE_AT_CLOSE under constants', 'the constants that rule reads'), ('Rev/rows_v1_final.jsonl', 'READ by script; print short slices only', 'the 95 final rows'), ('Rev/fable_end_review/routed_items.v1.jsonl', 'READ by script', 'the 284 items routed to the end review'), ('Rev/disputes.json', 'READ by script', "the book's disputes record"), ('Rev/deliverables/README.md', 'READ whole', "lane D2's README, which both lanes found stale"), ('Rev/deliverables/Rev_atlas_dimensions.v1.jsonl', 'READ by script', 'the atlas dimensions file in force'), ('Rev/deliverables/Rev_atlas_dimensions.v1.jsonl.pre_372f2282bfcb', 'READ by script', 'the dimensions file as lane D2 landed it, before the repin'), ('Rev/deliverables/atlas_candidate_feed_rows.jsonl', 'READ by script', 'the item-22 feed (row M8-Rev-057)'), ('Rev/sidecar_src_rev.jsonl', 'READ by script', 'the sidecars'), ('Rev/close/close_lane_output_repin.v1.json', 'READ whole', 'the record of the repin of lanes D1 and D2'), ('Rev/Rev_rp.txt', 'READ by script; slice verses by code', 'primary Greek witness (Robinson-Pierpont)'), ('Rev/Rev_sbl.txt', 'READ by script; slice verses by code', 'secondary Greek witness (SBLGNT)'), ('Rev/Rev_web_clean.txt', 'READ by script; slice verses by code', 'English witness (WEB)'), ('campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md', 'READ whole', 'the continuation contract the efficiency block names')]}
# 2026-12-22: the second Fable boss ruling, on the a3 re-check pair (OW-42; OW-44 rule 2).
if (SP / "Rev/phase0_lanes/BRIEF_MB2.template.md").is_file():
    LANES["MB2"] = {"attempt": "rev_merged_close_boss_mb2_a1", "work": 'the second boss ruling, by evidence, on two blind re-check gradings of the close of a finished book of candidate reading units (chunk rows)',
                    "model": "fable", "model_line": FABLE_BOSS_LINE.replace("runs on Fable as the BOSS", "runs on claude-fable-5-2 as the BOSS"), "pins": [('Rev/merged_close/boss_mb_e1/ruling.json', 'READ by key', 'your first ruling (rev_merged_close_boss_mb_a1)'), ('Rev/review/task_MERGED3.md', 'READ whole, first', 'the shared task of the a3 pair, with your re-check text as amended for the blind README confirmation'), ('Rev/review/BRIEF_MERGED_A3.md', 'READ whole', 'the brief lane A3 (claude-fable-5-2) worked under'), ('Rev/review/BRIEF_MERGED_B3.md', 'READ whole', 'the brief lane B3 (claude-opus-5-5) worked under'), ('Rev/review/landed_a3/MERGED_A3/final_message.md', 'READ whole', "lane A3's final message"), ('Rev/review/landed_a3/MERGED_A3/postcheck.json', 'READ, through scripts of yours', "lane A3's postcheck"), ('Rev/review/landed_a3/MERGED_A3/final_check.json', 'READ, through scripts of yours', "lane A3's final check"), ('Rev/review/landed_a3/MERGED_A3/items_20_23.json', 'READ, through scripts of yours', "lane A3's items 20-23"), ('Rev/review/landed_a3/MERGED_A3/named_questions.json', 'READ, through scripts of yours', "lane A3's named questions"), ('Rev/review/landed_a3/MERGED_A3/lane_meta.json', 'READ by key', "lane A3's lane record"), ('Rev/review/landed_a3/MERGED_B3/final_message.md', 'READ whole', "lane B3's final message"), ('Rev/review/landed_a3/MERGED_B3/postcheck.json', 'READ, through scripts of yours', "lane B3's postcheck"), ('Rev/review/landed_a3/MERGED_B3/final_check.json', 'READ, through scripts of yours', "lane B3's final check"), ('Rev/review/landed_a3/MERGED_B3/items_20_23.json', 'READ, through scripts of yours', "lane B3's items 20-23"), ('Rev/review/landed_a3/MERGED_B3/named_questions.json', 'READ, through scripts of yours', "lane B3's named questions"), ('Rev/review/landed_a3/MERGED_B3/lane_meta.json', 'READ by key', "lane B3's lane record"), ('Rev/review/MERGED_A3_result.json', 'READ whole', "lane A3's result file"), ('Rev/review/MERGED_B3_result.json', 'READ whole', "lane B3's result file"), ('Rev/close/mb2_evidence/scholar_record_claim_measure.v1.json', 'READ whole', "the orchestrator's measure of lane B3's scholar-record claim"), ('Rev/close/mb2_evidence/correct_counts.py', 'READ whole; you may run a copy in OUT', 'the script that computed the correct counts'), ('Rev/close/mb2_evidence/measure_sr_changes.py', 'READ whole; you may run a copy in OUT', 'the script that compared placements'), ('Rev/scholar_record/REV_SCHOLAR_RECORD.v1.md', 'READ by line ranges and by script; never whole', 'the scholar record'), ('Rev/scholar_record/gen_scholar_record.py', 'READ lines 170-246, 370-440 and 700-760; import read-only', "the scholar record's generator"), ('Rev/scholar_record/book_params.v1.json', 'READ by key', "the generator's parameters"), ('Rev/review/landed/fixup_W3_changes.json', 'READ by script', 'revision log of part 3'), ('Rev/review/landed/fixup_W5_changes.json', 'READ by script', 'revision log of part 5'), ('campaign/_close_book.py', 'READ lines 355-390, 444-524 and 840-915 only', "the close tool: carrier, lane gates and the receipt's fallback and weakness texts"), ('campaign/grader_models.v4.json', 'READ by key: book_close_shapes.Rev, book_close_lane_models.Rev, declared_fallback_model, ow13_grader_model, downgrade_statement', 'the shared grader carrier'), ('Rev/close/close_params.v1.json', 'READ by key', "Revelation's close parameters (CARRIER_REL, CARRIER_FACTS, LANES, UNMET_TYPES, DUE_AT_CLOSE)"), ('Rev/close/dry_report_after_readme_fix/gates.json', 'READ by script', 'the gates of the dry report both a3 lanes graded on'), ('Rev/close/dry_report_after_readme_fix/Rev_completion.preview.json', 'READ by key', "that dry report's preview of the completion receipt"), ('Rev/close/merged_params.v3.json', 'READ by key', 'the parameters the a3 pair was built from'), ('Rev/close/row_id_crosswalk.v1.json', 'READ by key', 'the row-id crosswalk lane A3 questioned'), ('Rev/decision_trail/index/decision_index_Rev.v1.jsonl', 'READ by script; print short slices only', 'the decision index lane A3 questioned (W5-004)'), ('Rev/rows_v1_final.jsonl', 'READ by script; print short slices only', 'the 95 final rows'), ('Rev/fable_end_review/routed_items.v1.jsonl', 'READ by script', 'the 284 items routed to the end review'), ('Rev/deliverables/README.md', 'READ whole', 'the corrected README'), ('Rev/deliverables/Rev_atlas_dimensions.v1.jsonl', 'READ by script', 'the atlas dimensions file in force'), ('Rev/Rev_rp.txt', 'READ by script; slice verses by code', 'primary Greek witness (Robinson-Pierpont)'), ('Rev/Rev_sbl.txt', 'READ by script; slice verses by code', 'secondary Greek witness (SBLGNT)'), ('Rev/Rev_web_clean.txt', 'READ by script; slice verses by code', 'English witness (WEB)'), ('campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md', 'READ whole', 'the continuation contract the efficiency block names')]}
# 2026-12-23: the third Fable boss ruling, on the a5 pair (OW-42; OW-44 rule 2; coordinator's rulings R211 and R225).
if (SP / "Rev/phase0_lanes/BRIEF_MB3.template.md").is_file():
    LANES["MB3"] = {"attempt": "rev_merged_close_boss_mb3_a1", "work": 'the third boss ruling, by evidence, on two blind re-check gradings of the close of a finished book of candidate reading units (chunk rows)',
                    "model": "fable", "model_line": FABLE_BOSS_LINE.replace("runs on Fable as the BOSS", "runs on claude-fable-5-2 as the BOSS"), "pins": [('campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md', 'READ whole', 'the continuation contract the efficiency block names'), ('Rev/close/mb3_evidence/side_by_side.v1.json', 'READ whole, first', "the two lanes' own words on the three points, copied by script"), ('Rev/close/mb3_evidence/context.v2.json', 'READ whole, first', "the task text, the gate item, the second boss ruling's answers, the end-review items, rows, verses and counts for the three points, copied by script"), ('Rev/review/task_MERGED5.md', 'LOOK UP only where the two main inputs do not settle a point', 'the shared task both lanes worked under'), ('Rev/review/landed_a5/MERGED_A5/final_check.json', 'LOOK UP only where the two main inputs do not settle a point', 'lane A5 (claude-fable-5-2): its landed final_check.json'), ('Rev/review/landed_a5/MERGED_A5/final_message.md', 'LOOK UP only where the two main inputs do not settle a point', 'lane A5 (claude-fable-5-2): its landed final_message.md'), ('Rev/review/landed_a5/MERGED_A5/items_20_23.json', 'LOOK UP only where the two main inputs do not settle a point', 'lane A5 (claude-fable-5-2): its landed items_20_23.json'), ('Rev/review/landed_a5/MERGED_A5/lane_meta.json', 'LOOK UP only where the two main inputs do not settle a point', 'lane A5 (claude-fable-5-2): its landed lane_meta.json'), ('Rev/review/landed_a5/MERGED_A5/named_questions.json', 'LOOK UP only where the two main inputs do not settle a point', 'lane A5 (claude-fable-5-2): its landed named_questions.json'), ('Rev/review/landed_a5/MERGED_A5/postcheck.json', 'LOOK UP only where the two main inputs do not settle a point', 'lane A5 (claude-fable-5-2): its landed postcheck.json'), ('Rev/review/landed_a5/MERGED_B5/final_check.json', 'LOOK UP only where the two main inputs do not settle a point', 'lane B5 (claude-opus-5-6, second run): its landed final_check.json'), ('Rev/review/landed_a5/MERGED_B5/final_message.md', 'LOOK UP only where the two main inputs do not settle a point', 'lane B5 (claude-opus-5-6, second run): its landed final_message.md'), ('Rev/review/landed_a5/MERGED_B5/items_20_23.json', 'LOOK UP only where the two main inputs do not settle a point', 'lane B5 (claude-opus-5-6, second run): its landed items_20_23.json'), ('Rev/review/landed_a5/MERGED_B5/lane_meta.json', 'LOOK UP only where the two main inputs do not settle a point', 'lane B5 (claude-opus-5-6, second run): its landed lane_meta.json'), ('Rev/review/landed_a5/MERGED_B5/named_questions.json', 'LOOK UP only where the two main inputs do not settle a point', 'lane B5 (claude-opus-5-6, second run): its landed named_questions.json'), ('Rev/review/landed_a5/MERGED_B5/postcheck.json', 'LOOK UP only where the two main inputs do not settle a point', 'lane B5 (claude-opus-5-6, second run): its landed postcheck.json'), ('Rev/review/MERGED_A5_result.json', 'LOOK UP only where the two main inputs do not settle a point', "lane A5's gradings of the gate items"), ('Rev/review/MERGED_B5_result.json', 'LOOK UP only where the two main inputs do not settle a point', "lane B5's gradings of the gate items"), ('Rev/merged_close/boss_mb2_e1/ruling.json', 'LOOK UP only where the two main inputs do not settle a point; READ by key, never whole', 'the second boss ruling (rev_merged_close_boss_mb2_a1), on the a3 pair'), ('Rev/fable_end_review/routed_items.v1.jsonl', 'LOOK UP only where the two main inputs do not settle a point; through a script, single items', 'the end-review list as it stands, 298 items'), ('Rev/fable_end_review/routed_items.v1.jsonl.pre_ee226dca6da1', 'LOOK UP only where the two main inputs do not settle a point; through a script, single items', 'the end-review list before the 14 items were added, 284 items'), ('Rev/scholar_record/REV_SCHOLAR_RECORD.v1.md', 'LOOK UP only where the two main inputs do not settle a point; line ranges or counts through a script, never whole', 'the scholar record two residuals speak of'), ('../BIBLE_CHUNKING_METHOD.v11.md', 'LOOK UP only where the two main inputs do not settle a point; line ranges, never whole', 'the method record two residuals speak of'), ('../CAMPAIGN_CLOSE_GATE.v1.md', 'LOOK UP only where the two main inputs do not settle a point; line ranges, never whole', "the campaign's close gate"), ('Rev/close/lane_views_a4/gates.lane_view.json', 'LOOK UP only where the two main inputs do not settle a point', "the close tool's gates as both lanes saw them"), ('Rev/close/support_sample.v1.json', 'LOOK UP only where the two main inputs do not settle a point', 'the ten sampled rows of gate item 1'), ('Rev/rows_v1_final.jsonl', 'LOOK UP only where the two main inputs do not settle a point; through a script, single rows', 'the final rows of the book'), ('Rev/Rev_rp.txt', 'LOOK UP only where the two main inputs do not settle a point; through a script, single verses', 'the primary Greek witness, one verse a line'), ('Rev/book_strategy_Rev.md', 'LOOK UP only where the two main inputs do not settle a point; line ranges, never whole', "the book's strategy file")]}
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
