#!/usr/bin/env python3
"""Build one Romans Phase 0 lane's brief and launch message from its template, with the pin table MEASURED from disk.

Ported 2026-12-09 from John/phase0_lanes/build_launch.py (its last regeneration, 75a517d0b136, MEASURED; itself from 1Cor's
and Daniel's). What changed, beyond the book constants:
  - the exception set: SBLGNT prints no 14:24-26 (the doxology, which WEB and RP print after 14:23) and WEB's 16:25 is
    an empty, footnote-only marker (web_greek_offset_map.json, 4 zones). John's PA zones and double brackets do not
    exist in Romans;
  - every lane (D, T2, S, T1, T3, C1, C2, K1, K2) is defined at once; a lane is built only when its template exists;
  - the zone sentences ({{ZONES}}, {{DOXOLOGY}}, {{PMARKS}}) are derived at build time from web_greek_offset_map.json
    and pmarks_Rom.json (John's corrective for describing a measured set by its range, kept);
  - the sources are John's (Greek-bound, carrying John's review-round amendments), not 1 Corinthians';
  - SCR is this session's scratchpad.
The launch message, the efficiency worker block, the EFFICIENCY-OUT line, the pin-row shape, the write-once rule, the
relaunch rule and both checkers are John's, unchanged; the message check runs as `--book Rom`.

The brief's pin rows are the two-column shape `_brief_pin_check.py` parses: | `SP\\<path>` | `<64 hex>` |. The use line
for each input sits in a separate list that carries no digest. The script is not the last command before a launch: the
prelaunch gate is (E-69).

usage: build_launch.py --lane D|T2|S|T1|T3|C1|C2|K1|K2 [--execution N]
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
REC = SP / "Rom" / "rom_phase0_attempt_receipts.jsonl"
STOPS = {"FAILED_BY_RUNTIME_WATCHDOG": "stopped by the runtime watchdog",
         "FAILED_BY_API_SESSION_LIMIT": "stopped by the account's API session limit",
         "FAILED_BY_API_WEEKLY_LIMIT": "stopped by the account's API weekly limit"}
SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_p0")
MIRROR = "READ; copy byte-exact to the same relative path under OUT\\mirror\\M8\\sp_durable"


def _runs(refs):
    """Compress Rom.C.V refs into C:V and C:V-V runs of consecutive verses within one chapter."""
    out = []
    for c, v in sorted(tuple(int(x) for x in r.split(".")[1:]) for r in refs):
        if out and c == out[-1][2] and v == out[-1][3] + 1:
            out[-1][2:] = [c, v]
        else:
            out.append([c, v, c, v])
    return [("%d:%d" % (a, b)) if (a, b) == (c, d) else ("%d:%d-%d" % (a, b, d)) if a == c else
            ("%d:%d-%d:%d" % (a, b, c, d)) for a, b, c, d in out]


def _zone_text():
    """Every zone sentence of the briefs and pins, MEASURED from web_greek_offset_map.json and pmarks_Rom.json."""
    om = json.loads((SP / "Rom" / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    pm = json.loads((SP / "Rom" / "pmarks_Rom.json").read_text(encoding="utf-8"))
    kinds = {}
    for z in om["zones"]:
        assert z["offset"] == 0, z
        kinds.setdefault(z["kind"], []).append(z["ref"])
    assert set(kinds) == {"absent_in_sbl", "web_empty_marker"}, sorted(kinds)
    absent, empty = kinds["absent_in_sbl"], kinds["web_empty_marker"]
    assert sorted(absent) == sorted(pm["sbl_absent_verses"]) and sorted(empty) == sorted(pm["web_empty_verse_markers"])
    a_runs, e_runs = _runs(absent), _runs(empty)
    assert a_runs == ["14:24-26"] and e_runs == ["16:25"], (a_runs, e_runs)
    zones = ("Numbering is at offset zero in every verse, but it is NOT identity: `web_greek_offset_map.json` declares "
             "`identity_throughout: %s` and `ref_offset_zero_throughout: %s`, with %d zones. %d are `absent_in_sbl` "
             "(%s: SBLGNT prints no such verse). %d is `web_empty_marker` (%s: WEB prints a verse marker carrying only "
             "a footnote; no witness prints that verse, and it is not a verse of the book). A WEB ref is the RP ref, and "
             "the SBLGNT ref wherever SBLGNT prints the verse. No dual is written anywhere."
             % (str(om["identity_throughout"]).lower(), str(om["ref_offset_zero_throughout"]).lower(), len(om["zones"]),
                len(absent), ", ".join(a_runs), len(empty), ", ".join(e_runs)))
    doxology = ("The closing doxology: WEB and RP print it at %s, after 14:23. The staged SBLGNT text prints it nowhere "
                "(its chapter 14 ends at 14:23 and its chapter 16 at 16:24). WEB's empty %s marker carries a footnote "
                "saying the TR places these verses at the end of the letter as 16:25-27. Nothing prints a 16:26 or 16:27."
                % (a_runs[0], e_runs[0]))
    t = pm["tally"]
    pmarks = ("`pmarks_Rom.json` carries:\n"
              "  - %d RP pilcrow verses, plus %d mid-verse pilcrow (16:20);\n"
              "  - %d WEB paragraph starts, plus %d mid-verse start (16:20);\n"
              "  - SBLGNT critical-sign sites at %d verses;\n"
              "  - %d verses where RP and SBLGNT differ after skeletonisation;\n"
              "  - %d WEB footnote verses (one is the empty 16:25 marker)."
              % (t["rp_paragraph_starts"], t["rp_paragraph_midverse"], t["web_paragraph_starts"],
                 t["web_paragraph_midverse"], t["sbl_variant_site_verses"], t["rp_sbl_difference_verses"],
                 t["web_footnote_verses"]))
    return {"{{ZONES}}": zones, "{{DOXOLOGY}}": doxology, "{{PMARKS}}": pmarks}


ZONE_TEXT = _zone_text()
ROM_FACE = [
    ("Rom/Rom_rp.txt", MIRROR, "the primary Greek witness: Byzantine RP, one verse per line `Rom.C.V<TAB>text`, 433 "
     "verses, with the doxology at 14:24-26; pilcrows removed and recorded in pmarks_Rom.json"),
    ("Rom/Rom_sbl.txt", MIRROR, "the secondary Greek witness: SBLGNT, one verse per line, 430 verses (no 14:24-26); its "
     "inline critical signs U+2E00-U+2E03 are kept"),
    ("Rom/Rom_web_clean.txt", MIRROR, "the WEB text, cleaned from Rom_web.usfm by _stage_phase0_rom.py: chapter "
     "banners, `[v] N` verse lines, `¶` paragraph lines and poetry continuation lines; the empty 16:25 marker is kept "
     "as the line `[v] 25 [fn]`"),
    ("Rom/pmarks_Rom.json", MIRROR, "the mark evidence: RP pilcrows, WEB paragraph starts, SBLGNT sign sites, RP/SBL "
     "skeleton differences, WEB footnote verses, the SBLGNT-absent doxology verses and the WEB empty marker"),
    ("Rom/web_greek_offset_map.json", MIRROR, "the WEB/Greek crosswalk: ref offset zero throughout but NOT identity; "
     "its zones are 14:24-26, absent in SBLGNT, and 16:25, an empty WEB marker"),
    ("Rom/verse_inventory.json", MIRROR, "the verse counts per chapter, declared on the WEB face (433 in 16 chapters)"),
    ("Rom/web_greek_verse_check.json", MIRROR, "per-chapter WEB, RP and SBL counts"),
]
LIBS = [
    ("Rom/tools/rom_lib.py", MIRROR + "; your code imports the mirror copy, running python -B; never run its "
     "selftest (the orchestrator ran it: 30/30 GREEN)",
     "the Romans library: verse order, faces, refs, the 14:24-26 and 16:25 zones, witness loaders, collation and the "
     "Greek skeleton"),
    ("../greek_substrate/tools/greek_lib.py", MIRROR + " (that is, OUT\\mirror\\M8\\greek_substrate\\tools); READ in "
     "ranges; never call its load_* functions", "the Greek substrate library rom_lib re-exports: nfc, strip_accents, "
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
    ("../ERROR_PATTERN_LEDGER.v1.md", "READ lines 3412-3434 only", "the M8 ledger: OW-36, the owner's grant for this book"),
]
K2_TOOLS = [  # every tool TOOLKIT.md's "Staged tools" section names, with the adapter and its specs
    ("run_validator_suite.py", "the suite runner"), ("citation_sweep.py", "the citation sweep"),
    ("normalize_greek_in_json.py", "the Greek normalizer"), ("check_marks.py", "the mark checker"),
    ("check_role_tokens.py", "the role-token member"), ("check_brief_vs_suite.py", "the brief-versus-suite checker"),
    ("check_placeholders.py", "the placeholder member"), ("ngram7.py", "the 7-gram member"),
    ("cap_sweep.py", "the whole-chapter cap sweep"), ("rom_lib.py", "the shared library"),
    ("_toolkit_selfcheck.py", "the toolkit selfcheck"), ("_test_tools_rom.py", "the T1 fixture test"),
    ("_test_marks_tools_rom.py", "the T3 fixture test"), ("check_web_quotes.py", "a suite member"),
    ("check_refs_mirror.py", "a suite member"), ("check_universals.py", "a suite member"),
    ("check_register.py", "a suite member"), ("check_tiling.py", "a tool named in the toolkit"),
    ("sweep.py", "a tool named in the toolkit"), ("check_atomic_isolation.py", "a tool named in the toolkit"),
    ("_punct_boundary_sweep.py", "a tool named in the toolkit"),
    ("_audit_book_token_transform.py", "a tool named in the toolkit"),
    ("_adapt_tools_rom.py", "the adapter that ported the tools"), ("_adapt_tools_rom_spec.py", "its base spec"),
    ("_adapt_tools_rom_spec_t1.py", "lane T1's extra spec"), ("_adapt_tools_rom_spec_t3.py", "lane T3's extra spec"),
]
ROMLIB_USE = ("READ; you may import it in place, running python -B; never run its selftest", "the Romans library: verse "
              "order, faces, refs, the 14:24-26 and 16:25 zones, witness loaders and the Greek skeleton")
GREEK_READ = ("../greek_substrate/tools/greek_lib.py", "READ in ranges; rom_lib loads it at import time; never call its "
              "load_* functions", "the Greek substrate library")
def _ra_pins(run):
    """Pins for the two blind checks of R0 (RA1 by running, RA2 by the text). run=True: mirror use lines."""
    use = (MIRROR + "; read through scripts of yours") if run else "READ through scripts of yours that print counts and short slices"
    landed = ("READ; copy byte-exact into your own tooling folder in OUT and run only that copy" if run
              else "READ whole once; never run")
    return [("Rom/phase0_landed/R0/" + f, landed, "R0's landed output (under check)") for f in ['build_review_launch.py', 'append_review_launch_row.py', 'append_review_landing_row.py', 'apply_part_ruling.py', 'install_review_output.py', '_test_review_tooling_rom.py', 'BRIEF_L1.template.md', 'BRIEF_L2.template.md', 'BRIEF_PB.template.md', 'BRIEF_FIXUP.template.md', 'BRIEF_RC.template.md', 'BRIEF_BB.template.md', 'report.json', 'final_message.md']] + [
        ("Rom/phase0_lanes/BRIEF_R0.md", "READ the 'Romans review design' section whole", "the design R0 had to build"),
        ("Rom/owner_inputs/owner_answers_2026-12-09.md", "READ whole", "the owner's answer: Fable boss only for Romans"),
        ("Rom/book_strategy_Rom.md", "READ §8, §10 and §11 whole; the rest in ranges", "the BINDING Romans strategy"),
        ("Rom/strategy_plan_Rom.json", use, "the Romans strategy plan: parts and parents"),
        ("../lexical_substrate/STAGING_RECEIPT.v1.json", "READ whole; never open any other file under "
         "lexical_substrate", "the staging receipt of the owner-approved lexical files"),
        ("Rom/rom_writer_attempt_receipts.jsonl", use, "the Romans writer receipts: landing digests of W1-W9"),
    ] + [("Rom/writer/" + f, use, "a landed Romans writer file") for f in (
        ["W%d_rows.jsonl" % i for i in range(1, 10)]
        + ["draft_rows_combined.jsonl", "draft_rows_combined.report.json", "combined_checks.v1.json"])] + [
        ("Rom/writer_lanes/" + f, use, w) for f, w in (
            ("_validate_writer_part_rom.py", "the installed Romans part validator (C1-C10)"),
            ("build_writer_launch.py", "the Romans writer builder: how MESSAGE is imported and formatted"),
            ("BRIEF_W.template.md", "the Romans writer template: the row contract the review checks"),
            ("append_landing_row.py", "the Romans writer landing-receipt script (receipt form)"))] + [
        ("Rom/phase0_lanes/build_launch.py", use + "; never run", "the Romans Phase 0 builder: MESSAGE and COMMON"),
    ] + ([(r, MIRROR, w) for r, _u, w in ROM_FACE] + [
        ("Rom/rom_device_inventory.json", MIRROR, "the Romans device inventory"),
        ("Rom/tools/TOOLKIT.md", MIRROR + "; read in ranges", "the Romans verification toolkit"),
    ] + [("campaign/" + f, MIRROR + "; run only on mirror paths", w) for f, w in (
        ("_inflight_pin_guard.py", "the in-flight pin guard"),
        ("m8_execution_efficiency.py", "the efficiency launch contract"),
        ("_brief_pin_check.py", "the brief pin check"),
        ("_launch_message_check.py", "the E-62 launch-message check"))] + [
        ("Rom/tools/" + t, MIRROR + "; run only on fixtures in the mirror", "an installed Romans tool") for t in (
            "run_validator_suite.py", "check_tiling.py", "citation_sweep.py", "normalize_greek_in_json.py",
            "ngram7.py", "rom_lib.py")] + [
        ("../greek_substrate/tools/greek_lib.py", "READ in ranges; copy byte-exact to "
         "OUT\\mirror\\M8\\greek_substrate\\tools\\greek_lib.py; never call its load_* functions",
         "the Greek substrate library rom_lib loads")] if run else [
        ("campaign/_launch_message_check.py", "READ in ranges; never run", "the E-62 launch-message check")]) + COMMON


def _r2_pins(kind):
    """Pins for lane R2 (kind "build") and its two blind checks (kind "run" = R2C1, "text" = R2C2)."""
    run = kind in ("build", "run")
    use = (MIRROR + "; read through scripts of yours") if run else "READ through scripts of yours that print counts and short slices"
    harn = [(p, MIRROR + "; read through scripts of yours", "a file the review harness pins (its mirror source set)")
            for p in ['Rom/Rom_rp.txt', 'Rom/Rom_sbl.txt', 'Rom/Rom_web_clean.txt', 'Rom/pmarks_Rom.json', 'Rom/web_greek_offset_map.json', 'Rom/verse_inventory.json', 'Rom/web_greek_verse_check.json', 'Rom/rom_device_inventory.json', 'Rom/tools/TOOLKIT.md', 'Rom/book_strategy_Rom.md', 'Rom/strategy_plan_Rom.json', 'Rom/owner_inputs/owner_answers_2026-12-09.md', 'Rom/owner_inputs/owner_words_2026-12-09.md', 'Rom/rom_writer_attempt_receipts.jsonl', 'Rom/writer/W1_rows.jsonl', 'Rom/writer/W2_rows.jsonl', 'Rom/writer/W3_rows.jsonl', 'Rom/writer/W4_rows.jsonl', 'Rom/writer/W5_rows.jsonl', 'Rom/writer/W6_rows.jsonl', 'Rom/writer/W7_rows.jsonl', 'Rom/writer/W8_rows.jsonl', 'Rom/writer/W9_rows.jsonl', 'Rom/writer/draft_rows_combined.jsonl', 'Rom/writer/draft_rows_combined.report.json', 'Rom/writer/combined_checks.v1.json', 'Rom/writer_lanes/_validate_writer_part_rom.py', 'Rom/writer_lanes/build_writer_launch.py', 'Rom/writer_lanes/BRIEF_W.template.md', 'Rom/writer_lanes/append_launch_row.py', 'Rom/writer_lanes/append_landing_row.py', 'Rom/phase0_lanes/build_launch.py', 'campaign/_inflight_pin_guard.py', 'campaign/m8_execution_efficiency.py', 'campaign/_brief_pin_check.py', 'campaign/_launch_message_check.py', 'Rom/tools/run_validator_suite.py', 'Rom/tools/check_tiling.py', 'Rom/tools/citation_sweep.py', 'Rom/tools/normalize_greek_in_json.py', 'Rom/tools/ngram7.py', 'Rom/tools/rom_lib.py', '../greek_substrate/tools/greek_lib.py']]
    review = [("Rom/review/" + f, (MIRROR + "; read whole once") if run else "READ whole once; never run",
               "an installed Romans review tooling file") for f in ['build_review_launch.py', 'append_review_launch_row.py', 'append_review_landing_row.py', 'apply_part_ruling.py', 'install_review_output.py', '_test_review_tooling_rom.py', 'BRIEF_L1.template.md', 'BRIEF_L2.template.md', 'BRIEF_PB.template.md', 'BRIEF_FIXUP.template.md', 'BRIEF_RC.template.md', 'BRIEF_BB.template.md', 'BRIEF_TB.template.md', 'BRIEF_PBB.template.md', 'make_lexical_extract.py', 'review_tooling_install_receipt.v1.json', 'review_tooling_install_r1_receipt.v1.json']]
    lenses = [("Rom/review/landed/lens_L1_W%d.json" % i, use, "an installed L1 lens output (TB's input; fixture form)")
              for i in range(1, 10)]
    owner = [("Rom/owner_inputs/owner_answers_2026-12-09.md", "READ whole", "the owner's first answer: Fable boss only"),
             ("Rom/owner_inputs/owner_answers_2026-12-09b.md", "READ whole",
              "the owner's second answer: batched part bosses with narrow inputs"),
             ("Rom/owner_inputs/owner_answers_2026-12-09c.md", "READ whole", "the owner's third answer: L2 on Fable")]
    extra = [("Rom/rom_review_attempt_receipts.jsonl", use, "the Romans review receipts (install-gate form)"),
             ("../lexical_substrate/STAGING_RECEIPT.v1.json", "READ whole; never open any other file under "
              "lexical_substrate", "the staging receipt of the owner-approved lexical files")]
    if kind == "build":
        return review + harn + lenses + owner + extra + COMMON
    landed = [("Rom/phase0_landed/R2/" + f, ("READ; copy byte-exact into your own tooling folder in OUT and run only "
               "that copy") if run else "READ whole once; never run", "R2's landed output (under check)") for f in ['build_review_launch.py', 'append_review_launch_row.py', 'append_review_landing_row.py', '_test_review_tooling_rom.py', 'BRIEF_L1.template.md', 'BRIEF_L2.template.md', 'BRIEF_PB.template.md', 'BRIEF_PBB.template.md', 'diff_summary.json', 'report.json', 'final_message.md']]
    brief = [("Rom/phase0_lanes/BRIEF_R2.md", "READ the section 'The change (binding)' whole", "the design R2 had to build")]
    if kind == "run":
        return landed + brief + review + harn + lenses + owner + extra + COMMON
    return landed + brief + review + owner + [
        ("Rom/book_strategy_Rom.md", "READ the sections the templates cite; the rest in ranges", "the BINDING Romans strategy"),
        ("Rom/strategy_plan_Rom.json", use, "the Romans strategy plan: parts and parents"),
        ("campaign/_launch_message_check.py", "READ in ranges; never run", "the E-62 launch-message check"),
        ("Rom/phase0_lanes/build_launch.py", "READ in ranges; never run", "the Romans Phase 0 builder (the harness pins it)"),
    ] + COMMON


def _v1_pins(kind):
    """Pins for lane V1 (kind "build") and its two blind checks (kind "run" = V1C1, "text" = V1C2)."""
    run = kind in ("build", "run")
    use = (MIRROR + "; read through scripts of yours") if run else "READ through scripts of yours that print counts and short slices"
    ruling = [("Rom/review/landed/ruling_TB_BOOK.json", "READ whole",
               "the class boss TB's ruling (claude-fable-5-2): the design")]
    tools = [("Rom/writer_lanes/_test_validate_writer_part_rom.py",
              (MIRROR + "; read in ranges") if run else "READ in ranges; never run", "the part validator's own test")]
    whole = ("Rom/writer_lanes/_validate_writer_part_rom.py", "Rom/tools/ngram7.py")
    harn = [(p, MIRROR + ("; read whole once" if p in whole else "; read through scripts of yours"),
             "a tool V1 changes (the review harness pins it)" if p in whole else
             "a file the review harness pins (its mirror source set)") for p in ['Rom/Rom_rp.txt', 'Rom/Rom_sbl.txt', 'Rom/Rom_web_clean.txt', 'Rom/pmarks_Rom.json', 'Rom/web_greek_offset_map.json', 'Rom/verse_inventory.json', 'Rom/web_greek_verse_check.json', 'Rom/rom_device_inventory.json', 'Rom/tools/TOOLKIT.md', 'Rom/book_strategy_Rom.md', 'Rom/strategy_plan_Rom.json', 'Rom/owner_inputs/owner_answers_2026-12-09.md', 'Rom/owner_inputs/owner_answers_2026-12-09b.md', 'Rom/owner_inputs/owner_answers_2026-12-09c.md', 'Rom/owner_inputs/owner_words_2026-12-09.md', 'Rom/rom_writer_attempt_receipts.jsonl', 'Rom/writer/W1_rows.jsonl', 'Rom/writer/W2_rows.jsonl', 'Rom/writer/W3_rows.jsonl', 'Rom/writer/W4_rows.jsonl', 'Rom/writer/W5_rows.jsonl', 'Rom/writer/W6_rows.jsonl', 'Rom/writer/W7_rows.jsonl', 'Rom/writer/W8_rows.jsonl', 'Rom/writer/W9_rows.jsonl', 'Rom/writer/draft_rows_combined.jsonl', 'Rom/writer/draft_rows_combined.report.json', 'Rom/writer/combined_checks.v1.json', 'Rom/writer_lanes/_validate_writer_part_rom.py', 'Rom/writer_lanes/build_writer_launch.py', 'Rom/writer_lanes/BRIEF_W.template.md', 'Rom/writer_lanes/append_launch_row.py', 'Rom/writer_lanes/append_landing_row.py', 'campaign/_inflight_pin_guard.py', 'campaign/m8_execution_efficiency.py', 'campaign/_brief_pin_check.py', 'campaign/_launch_message_check.py', 'Rom/tools/run_validator_suite.py', 'Rom/tools/check_tiling.py', 'Rom/tools/citation_sweep.py', 'Rom/tools/normalize_greek_in_json.py', 'Rom/tools/ngram7.py', 'Rom/tools/rom_lib.py', '../greek_substrate/tools/greek_lib.py']] + [("Rom/phase0_lanes/build_launch.py", MIRROR + "; never run",
                             "the Romans Phase 0 builder (the review harness pins it)")]
    review = [("Rom/review/" + f, MIRROR + "; read only what the harness needs", "an installed Romans review tooling file")
              for f in ['build_review_launch.py', 'append_review_launch_row.py', 'append_review_landing_row.py', 'apply_part_ruling.py', 'install_review_output.py', '_test_review_tooling_rom.py', 'BRIEF_L1.template.md', 'BRIEF_L2.template.md', 'BRIEF_PB.template.md', 'BRIEF_FIXUP.template.md', 'BRIEF_RC.template.md', 'BRIEF_BB.template.md', 'BRIEF_TB.template.md', 'BRIEF_PBB.template.md', 'make_lexical_extract.py', 'review_tooling_install_r2_receipt.v1.json']]
    if kind == "build":
        return ruling + tools + harn + review + COMMON
    landed = [("Rom/phase0_landed/V1/" + f, "READ; copy byte-exact into your mirror and run only that copy" if run
               else "READ whole once; never run", "V1's landed output (under check)") for f in ['_validate_writer_part_rom.py', 'ngram7.py', '_test_validate_writer_part_rom.py', '_test_review_tooling_rom.py', 'diff_summary.json', 'measure.json', 'report.json', 'final_message.md']]
    brief = [("Rom/phase0_lanes/BRIEF_V1.md", "READ the section 'The change (binding)' whole",
              "the design brief V1 had to follow")]
    if kind == "run":
        return landed + brief + ruling + tools + harn + review + COMMON
    return landed + brief + ruling + tools + [
        ("Rom/writer_lanes/_validate_writer_part_rom.py", "READ whole once; never run", "the installed part validator (before V1)"),
        ("Rom/tools/ngram7.py", "READ whole once; never run", "the installed ngram7 (before V1)"),
        ("Rom/review/_test_review_tooling_rom.py", "READ in ranges; never run", "the installed review harness (before V1)"),
        ("Rom/rom_device_inventory.json", use, "the device inventory: the exact attribution lines"),
        ("Rom/book_strategy_Rom.md", "READ the sections TB cites; the rest in ranges", "the BINDING Romans strategy"),
        ("Rom/strategy_plan_Rom.json", use, "the Romans strategy plan: parts and parents"),
    ] + COMMON


def _lx_pins(kind):
    """Pins for the two blind checks of the Romans lexical layer: kind "run" = LX1, "text" = LX2."""
    run = kind == "run"
    tool = [(p, ("run only as the layer tool's own input; never open it yourself" if p.startswith("Rom/Rom_") or p.startswith("../lexical_substrate/")
                 else "READ in ranges; run the tool from SP as pinned (it writes only where you point it)") if run else "READ in ranges; never run",
             "the installed layer tool, its receipts or its inputs") for p in ['Rev/lexical/lexical_layer.py', 'Rev/lexical/INSTALL_RECEIPT.v1.json', 'Rev/lexical/MANIFEST.v1.json', 'Rev/phase0_landed/X1R2B/ruling_x1r2b.json', 'Rev/owner_inputs/lexical_candidates.v1.json', '../lexical_substrate/STAGING_RECEIPT.v1.json', '../lexical_substrate/F_code_keys/STAGING_RECEIPT_F.v1.json', 'Rom/Rom_rp.txt', 'Rom/Rom_sbl.txt']]
    derived = [(p, "READ by script; never print it whole", "a derived product (never committed)") for p in ['../lexical_substrate/derived/Rom/MANIFEST.v1.json', '../lexical_substrate/derived/Rom/rom_words.v1.jsonl', '../lexical_substrate/derived/Rom/rom_lemmas.v1.jsonl', '../lexical_substrate/derived/Rom/review_products/REVIEW_PRODUCTS_MANIFEST.v1.json', '../lexical_substrate/derived/Rom/review_products/rom_lemma.v1.jsonl', '../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl', '../lexical_substrate/derived/Rom/review_products/rom_concordance_by_lemma.v1.jsonl']]
    made = [(p, "READ whole once" + ("; run it with its outputs in OUT" if run and p.endswith(".py") else ""),
             "made by the Romans orchestrator for the review round (under check)") for p in ['Rom/lexical/make_review_products.py', 'Rom/lexical/proposed_review_changes.v1.json']]
    review = [(p, ("copy into OUT and run only the copy" if run and p.endswith(".py") else "READ in ranges; never run"),
               "Romans review tooling the proposal changes or feeds") for p in ['Rom/review/build_review_launch.py', 'Rom/review/make_lexical_extract.py', 'Rom/strategy_plan_Rom.json', 'Rom/review/BRIEF_L2.template.md', 'Rom/review/BRIEF_PB.template.md', 'Rom/review/BRIEF_PBB.template.md']]
    return made + derived + tool + review + COMMON


def _s1_pins(kind):
    """Pins for lane S1 (kind "build": supplements between a ruling and the validator) and its two blind checks
    (kind "run" = S1C1, "text" = S1C2). The harness's mirror source set is READ from the installed harness, never
    typed."""
    import re as _re
    run = kind in ("build", "run")
    use = (MIRROR + "; read through scripts of yours") if run else "READ through scripts of yours that print counts and short slices"
    hs = (SP / "Rom" / "review" / "_test_review_tooling_rom.py").read_text(encoding="utf-8")
    harn = [(p, use, "a file the review harness pins (its mirror source set)")
            for p, _ in _re.findall(r"\('((?:\.\./|Rom/|campaign/)[^']+)', '([0-9a-f]{64})'\)", hs)]
    extra = [("Rom/phase0_landed/GAP/validator_after_pb.json", "READ whole",
              "the orchestrator's measurement of the gap (MEASURED)")]
    extra += [("Rom/review/landed/ruling_PB_W%d.json" % i, use, "an installed round-1 part ruling (the applier's input)")
              for i in range(1, 10)]
    extra += [("Rom/writer/W%d_rows.jsonl" % i, use, "the landed rows of part W%d (the applier's base)" % i)
              for i in range(1, 10)]
    extra += [("Rom/review/" + f, use, "an installed Romans review tooling file")
              for f in ("apply_part_ruling.py", "install_review_output.py", "build_review_launch.py",
                        "BRIEF_FIXUP.template.md", "BRIEF_PB.template.md", "BRIEF_RC.template.md")]
    extra += [("Rom/rom_review_attempt_receipts.jsonl", "READ through scripts of yours; never write",
               "the review receipts (install rows and landing rows the applier reads)")]
    if kind != "build":
        names = ["apply_part_ruling.py", "install_supplement.py", "make_class_sweeps.py", "BRIEF_FIXUP.template.md",
                 "_test_review_tooling_rom.py", "diff_summary.json", "report.json", "final_message.md"]
        if (SP / "Rom" / "phase0_landed" / "S1" / "build_review_launch.py").is_file():
            names.append("build_review_launch.py")
        extra = [("Rom/phase0_landed/S1/" + f,
                  (("READ; lay it over its installed path in your mirror and run only that copy" if run
                    else "READ through scripts of yours; never run") if f.endswith(".py") or f.endswith(".md") and f != "final_message.md"
                   else "READ whole"), "S1's landed output (under check)") for f in names] + \
                [("Rom/phase0_lanes/BRIEF_S1.md", "READ whole", "the design brief S1 had to follow")] + extra
    out, seen = [], set()
    for x in extra + harn + _v1_pins("run" if run else "text"):
        if x[0] not in seen:
            seen.add(x[0])
            out.append(x)
    return out


def _tf2_pins():
    """Pins for TF2, the one blind confirm (OW-40) of the S1 install's orchestrator edits and the ngram7 test fix."""
    m = MIRROR + "; read through scripts of yours; run only your mirror copy"
    rd = "READ through scripts of yours; copy to OUT to run"
    out = [("Rom/review/review_tooling_install_s1_receipt.v1.json", "READ whole", "the install receipt of change 1"),
           ("Rom/review/install_supplement.py", m, "installed (S1 + S1C2-D1), under confirm"),
           ("Rom/review/make_class_sweeps.py", m, "installed (S1), under confirm"),
           ("Rom/review/apply_part_ruling.py.pre_dda3bdffa74e", rd, "the applier before change 1"),
           ("Rom/review/BRIEF_FIXUP.template.md.pre_867839f7dab0", rd, "the FIXUP template before change 1"),
           ("Rom/phase0_landed/S1C2/check_s1c2.json", "READ its defects", "the four exact corrections"),
           ("Rom/tools/_test_ngram7_mask.py", "READ whole; run it as check 5 says", "the fixed test (change 2, under confirm)"),
           ("Rom/tools/_test_ngram7_mask.py.pre_81525cf0f58c", rd, "the test before change 2"),
           ("Rom/tools/ngram7_test_out_fix_receipt.v1.json", "READ whole", "the receipt of change 2"),
           ("Rom/tools/ngram7.py", m, "the module the ngram7 test runs"),
           ("Rom/review/landed/ruling_TB_BOOK_N3_amendment.json", "READ whole", "the class BOSS's replacement of rule N-3"),
           ("Rom/review/n3_amendment_install_receipt.v1.json", "READ whole", "the receipt of change 3(a)"),
           ("Rom/review/make_class_sweeps.py.pre_26f8f16159eb", rd, "the sweep tool before change 3"),
           ("Rom/review/_test_review_tooling_rom.py.pre_251f9dd2bc38", rd, "the harness before change 3"),
           ("Rom/tools/check_role_tokens.py", "READ whole", "the tool that defines the near/far tags"),
           ("Rom/tools/run_validator_suite.py", "RUN by this exact path on a COPY in OUT (its report lands beside the copy)", "the validator suite"),
           ("Rom/review/landed/supplement_PB_W2_1.json", "READ through scripts of yours", "an installed supplement of W2"),
           ("Rom/review/landed/supplement_PB_W2_2.json", "READ through scripts of yours", "an installed supplement of W2"),
           ("Rom/review/landed/supplement_PB_W4_1.json", "READ through scripts of yours", "an installed supplement of W4"),
           ("Rom/review/landed/supplement_PB_W4_2.json", "READ through scripts of yours", "an installed supplement of W4"),
           ("Rom/review/accepted/W2_rows.jsonl", "READ through scripts of yours; copy to OUT to run the suite", "the accepted rows of W2 (under confirm)"),
           ("Rom/review/accepted/W4_rows.jsonl", "READ through scripts of yours; copy to OUT to run the suite", "the accepted rows of W4 (under confirm)"),
           ("Rom/phase0_lanes/build_launch.py", m, "the file whose digest the harness pins")]
    seen = set(x[0] for x in out)
    return out + [x for x in _s1_pins("run") if x[0] not in seen
                  and x[0] != "Rom/rom_review_attempt_receipts.jsonl"]   # live file: other Romans lanes append to it


def _tf3_pins():
    """Pins for TF3, the one blind confirm (OW-40) of the NG2 ruling carried out and the S2 tool changes."""
    m = MIRROR + "; read through scripts of yours; run only your mirror copy"
    rd = "READ through scripts of yours; copy to OUT to run"
    run = "RUN by this exact path on a COPY in OUT"
    out = [
           ("Rom/review/landed/ruling_TB_BOOK_NG2_amendment.json", "READ whole", "the class BOSS's ruling that changes 1 and 2 carry out"),
           ("Rom/phase0_landed/TF2/confirm_tf2.json", "READ its defects", "the corrections D1 to D5 and the points D6 and D7"),
           ("Rom/review/review_tooling_install_s2_receipt.v1.json", "READ whole", "the receipt of changes 1 and 3"),
           ("Rom/review/review_tooling_install_s2b_receipt.v1.json", "READ whole", "the receipt of the NG2 class edit"),
           ("Rom/review/review_tooling_install_s2c_receipt.v1.json", "READ whole", "the receipt of the arm (e) edit and the BB_QUESTIONS fill"),
           ("Rom/review/whole_book_checks.v1.json", "READ whole", "the whole-book record (under confirm)"),
           ("Rom/tools/ngram7.py.pre_20d65fa373ff", rd, "the pre-image"),
           ("Rom/tools/ngram7.py", run + " or as check 2 says", "installed (under confirm)"),
           ("Rom/tools/_test_ngram7_mask.py.pre_cc0977714e28", rd, "the pre-image"),
           ("Rom/tools/_test_ngram7_mask.py", run + " or as check 2 says", "installed (under confirm)"),
           ("Rom/review/install_supplement.py.pre_2408acf24881", rd, "the pre-image"),
           ("Rom/review/install_supplement.py", m, "installed (under confirm)"),
           ("Rom/review/make_class_sweeps.py.pre_0633bf734eac", rd, "the pre-image"),
           ("Rom/review/make_class_sweeps.py", m, "installed (under confirm)"),
           ("Rom/review/BRIEF_BB.template.md.pre_2f4a2f5749ba", rd, "the pre-image"),
           ("Rom/review/BRIEF_BB.template.md", m, "installed (under confirm)"),
           ("Rom/review/build_review_launch.py.pre_0cf1fa7924e7", rd, "the pre-image"),
           ("Rom/review/build_review_launch.py", m, "installed (under confirm)"),
           ("Rom/review/_test_review_tooling_rom.py.pre_d276cbe07fc6", rd, "the pre-image"),
           ("Rom/review/_test_review_tooling_rom.py", m, "installed (under confirm)"),
           ("Rom/review/apply_part_ruling.py.pre_3610190e1267", rd, "the pre-image"),
           ("Rom/review/apply_part_ruling.py", m, "installed (under confirm)"),
           ("Rom/review/landed/supplement_PB2_W3_1.json", rd, "an installed supplement of W3"),
           ("Rom/review/landed/supplement_PB2_W3_2.json", rd, "an installed supplement of W3"),
           ("Rom/review/landed/supplement_PB2_W3_3.json", rd, "an installed supplement of W3"),
           ("Rom/review/landed/supplement_PB_W4_1.json", rd, "an installed supplement of W4"),
           ("Rom/review/landed/supplement_PB_W4_2.json", rd, "an installed supplement of W4"),
           ("Rom/review/landed/supplement_PB_W4_3.json", rd, "an installed supplement of W4"),
           ("Rom/review/landed/supplement_PB2_W9_1.json", rd, "an installed supplement of W9"),
           ("Rom/review/landed/supplement_PB2_W9_2.json", rd, "an installed supplement of W9"),
           ("Rom/review/accepted/W1_rows.jsonl", rd, "the accepted rows of W1"),
           ("Rom/review/accepted/W2_rows.jsonl", rd, "the accepted rows of W2"),
           ("Rom/review/accepted/W3_rows.jsonl", rd, "the accepted rows of W3"),
           ("Rom/review/accepted/W4_rows.jsonl", rd, "the accepted rows of W4"),
           ("Rom/review/accepted/W5_rows.jsonl", rd, "the accepted rows of W5"),
           ("Rom/review/accepted/W6_rows.jsonl", rd, "the accepted rows of W6"),
           ("Rom/review/accepted/W7_rows.jsonl", rd, "the accepted rows of W7"),
           ("Rom/review/accepted/W8_rows.jsonl", rd, "the accepted rows of W8"),
           ("Rom/review/accepted/W9_rows.jsonl", rd, "the accepted rows of W9"),
           ("Rom/review/landed/W3_rows_fx1.jsonl", rd, "the base rows of W3"), ("Rom/review/landed/W9_rows_fx1.jsonl", rd, "the base rows of W9"),
           ("Rom/review/landed/ruling_PB2_W3.json", rd, "the installed ruling"), ("Rom/review/landed/ruling_PB2_W9.json", rd, "the installed ruling"),
           ("Rom/tools/check_tiling.py", run, "the tiling check"), ("Rom/tools/run_validator_suite.py", run, "the validator suite"),
           ("Rom/phase0_lanes/build_launch.py", m, "the file whose digest the harness pins")]
    seen = set(x[0] for x in out)
    return out + [x for x in _tf2_pins() if x[0] not in seen and ".pre_" not in x[0] and "ngram7_test_out" not in x[0]]


def _tf4_pins():
    """Pins for TF4, the one blind confirm (OW-40) of the whole-book BOSS's ten-change byte fix."""
    return [
        ("Rom/review/landed/ruling_BB_BOOK.json", "READ through scripts of yours; read its answers BQ6 and BQ7 and its row_changes_requested",
         "the whole-book BOSS's ruling that orders the fix"),
        ("../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl", "READ through scripts of yours; print counts, not lines",
         "the parsing product the record names"),
        ("../lexical_substrate/STAGING_RECEIPT.v1.json", "READ through scripts of yours",
         "when the lexical substrate was staged"),
        ("Rom/rom_device_inventory.json", "READ through scripts of yours",
         "the device families and their verse lists"),
        ("Rom/Rom_rp.txt", "READ through scripts of yours",
         "the RP witness"),
        ("Rom/writer_lanes/_validate_writer_part_rom.py", "RUN by this exact path on a COPY in OUT",
         "the part validator"),
        ("Rom/tools/check_tiling.py", "RUN by this exact path on a COPY in OUT",
         "the tiling check"),
        ("Rom/tools/run_validator_suite.py", "RUN by this exact path on a COPY in OUT",
         "the validator suite"),
        ("Rom/writer_lanes/BRIEF_W1.md", "READ through scripts of yours; its input table",
         "what the writer of W1 was given"),
        ("Rom/review/accepted/W1_rows.jsonl", "READ through scripts of yours",
         "the accepted rows of W1"),
        ("Rom/writer_lanes/BRIEF_W2.md", "READ through scripts of yours; its input table",
         "what the writer of W2 was given"),
        ("Rom/review/accepted/W2_rows.jsonl", "READ through scripts of yours",
         "the accepted rows of W2"),
        ("Rom/writer_lanes/BRIEF_W3.md", "READ through scripts of yours; its input table",
         "what the writer of W3 was given"),
        ("Rom/review/accepted/W3_rows.jsonl", "READ through scripts of yours",
         "the accepted rows of W3"),
        ("Rom/writer_lanes/BRIEF_W4.md", "READ through scripts of yours; its input table",
         "what the writer of W4 was given"),
        ("Rom/review/accepted/W4_rows.jsonl", "READ through scripts of yours",
         "the accepted rows of W4"),
        ("Rom/writer_lanes/BRIEF_W5.md", "READ through scripts of yours; its input table",
         "what the writer of W5 was given"),
        ("Rom/review/accepted/W5_rows.jsonl", "READ through scripts of yours",
         "the accepted rows of W5"),
        ("Rom/writer_lanes/BRIEF_W6.md", "READ through scripts of yours; its input table",
         "what the writer of W6 was given"),
        ("Rom/review/accepted/W6_rows.jsonl", "READ through scripts of yours",
         "the accepted rows of W6"),
        ("Rom/writer_lanes/BRIEF_W7.md", "READ through scripts of yours; its input table",
         "what the writer of W7 was given"),
        ("Rom/review/accepted/W7_rows.jsonl", "READ through scripts of yours",
         "the accepted rows of W7"),
        ("Rom/writer_lanes/BRIEF_W8.md", "READ through scripts of yours; its input table",
         "what the writer of W8 was given"),
        ("Rom/review/accepted/W8_rows.jsonl", "READ through scripts of yours",
         "the accepted rows of W8"),
        ("Rom/writer_lanes/BRIEF_W9.md", "READ through scripts of yours; its input table",
         "what the writer of W9 was given"),
        ("Rom/review/accepted/W9_rows.jsonl", "READ through scripts of yours",
         "the accepted rows of W9"),
        ("Rom/review/byte_fix/W1_rows_fixed.jsonl", "READ through scripts of yours",
         "AFTER: the fixed rows of W1 (under confirm)"),
        ("Rom/review/byte_fix/W1_fix.json", "READ whole",
         "the orchestrator's record of the fix of W1"),
        ("Rom/review/byte_fix/W2_rows_fixed.jsonl", "READ through scripts of yours",
         "AFTER: the fixed rows of W2 (under confirm)"),
        ("Rom/review/byte_fix/W2_fix.json", "READ whole",
         "the orchestrator's record of the fix of W2"),
        ("Rom/review/byte_fix/W3_rows_fixed.jsonl", "READ through scripts of yours",
         "AFTER: the fixed rows of W3 (under confirm)"),
        ("Rom/review/byte_fix/W3_fix.json", "READ whole",
         "the orchestrator's record of the fix of W3"),
        ("Rom/review/byte_fix/W4_rows_fixed.jsonl", "READ through scripts of yours",
         "AFTER: the fixed rows of W4 (under confirm)"),
        ("Rom/review/byte_fix/W4_fix.json", "READ whole",
         "the orchestrator's record of the fix of W4"),
        ("Rom/review/byte_fix/W7_rows_fixed.jsonl", "READ through scripts of yours",
         "AFTER: the fixed rows of W7 (under confirm)"),
        ("Rom/review/byte_fix/W7_fix.json", "READ whole",
         "the orchestrator's record of the fix of W7"),
        ("Rom/review/byte_fix/W8_rows_fixed.jsonl", "READ through scripts of yours",
         "AFTER: the fixed rows of W8 (under confirm)"),
        ("Rom/review/byte_fix/W8_fix.json", "READ whole",
         "the orchestrator's record of the fix of W8"),
    ]


def _ck1_pins():
    """Pins for CK1, the Opus build lane that ports the close kit to Romans in a mirror."""
    return [
        ("campaign/close_kit/README.md", "READ whole",
         "the order of a close"),
        ("campaign/_close_book.py", "READ whole; RUN only on mirror copies",
         "the closer"),
        ("campaign/_make_close_params.py", "READ in ranges; RUN only on mirror copies",
         "the parameter maker"),
        ("campaign/_build_final_rows.py", "READ in ranges; RUN only on mirror copies",
         "the final-rows builder"),
        ("campaign/_build_landed_manifest.py", "READ in ranges; RUN only on mirror copies",
         "the landed-outputs manifest builder"),
        ("campaign/_cwo_parity.py", "READ in ranges; RUN only on mirror copies",
         "the parity tool"),
        ("campaign/gen_fable_end_packet.py", "READ in ranges; RUN only on mirror copies",
         "the end-review packet generator"),
        ("campaign/_test_close_book_gates.py", "READ in ranges; RUN only on mirror copies",
         "the closer's gate tests"),
        ("campaign/_book_close_status_ow12.py", "READ in ranges; RUN only on mirror copies",
         "the close status report"),
        ("campaign/close_kit/close_kit_lanes.v1.json", "READ in ranges",
         "close kit: close_kit_lanes.v1.json"),
        ("campaign/close_kit/make_close_lanes.py", "READ in ranges",
         "close kit: make_close_lanes.py"),
        ("campaign/close_kit/make_merged_lanes.py", "READ in ranges",
         "close kit: make_merged_lanes.py"),
        ("campaign/close_kit/add_close_lane.py", "READ in ranges",
         "close kit: add_close_lane.py"),
        ("campaign/close_kit/install_close_outputs.py", "READ in ranges",
         "close kit: install_close_outputs.py"),
        ("campaign/close_kit/land_merged_lanes.py", "READ in ranges",
         "close kit: land_merged_lanes.py"),
        ("campaign/close_kit/gen_routed_items.py", "READ in ranges",
         "close kit: gen_routed_items.py"),
        ("campaign/close_kit/ruling_duties.py", "READ in ranges",
         "close kit: ruling_duties.py"),
        ("campaign/close_kit/retain_scratch_outputs.py", "READ in ranges",
         "close kit: retain_scratch_outputs.py"),
        ("campaign/close_kit/build_lf_support_sample.py", "READ in ranges",
         "close kit: build_lf_support_sample.py"),
        ("campaign/close_kit/set_spec_text.py", "READ in ranges",
         "close kit: set_spec_text.py"),
        ("campaign/close_kit/task_D1.md", "READ in ranges",
         "close kit: task_D1.md"),
        ("campaign/close_kit/task_D2.md", "READ in ranges",
         "close kit: task_D2.md"),
        ("campaign/close_kit/task_D3.md", "READ in ranges",
         "close kit: task_D3.md"),
        ("campaign/close_kit/task_D5.md", "READ in ranges",
         "close kit: task_D5.md"),
        ("campaign/close_kit/task_MERGED.md", "READ in ranges",
         "close kit: task_MERGED.md"),
        ("John/close/close_spec.v1.json", "READ whole",
         "the last closed book's close input (a model of the form)"),
        ("John/close/close_lanes.v1.json", "READ in ranges",
         "the last closed book's close input (a model of the form)"),
        ("John/close/lane_params.v1.json", "READ in ranges",
         "the last closed book's close input (a model of the form)"),
        ("John/close/merged_params.v1.json", "READ in ranges",
         "the last closed book's close input (a model of the form)"),
        ("John/close/gen_close_evidence.py", "READ in ranges",
         "the last closed book's close input (a model of the form)"),
        ("John/close/method_proposals_shared_append.v1.json", "READ in ranges",
         "the last closed book's close input (a model of the form)"),
        ("John/review/john_boss_audit.v1.json", "READ in ranges",
         "the last closed book's close lane file (a model of the form)"),
        ("John/review/BRIEF_CLOSE.template.md", "READ in ranges",
         "the last closed book's close lane file (a model of the form)"),
        ("John/review/build_close_launch.py", "READ in ranges",
         "the last closed book's close lane file (a model of the form)"),
        ("John/review/append_review_launch_row.py", "READ in ranges",
         "the last closed book's close lane file (a model of the form)"),
        ("John/review/task_MERGED_john_addendum.md", "READ in ranges",
         "the last closed book's close lane file (a model of the form)"),
        ("John/fable_end_review/gen_routed_items_john_v2.py", "READ in ranges",
         "a model of the routed-items generator"),
        ("John/rows_v1_final.manifest.json", "READ in ranges",
         "a model of the final-rows manifest"),
        ("Rom/review/reviewed_book_composition.v1.json", "READ whole",
         "which file holds each part's reviewed rows"),
        ("Rom/review/byte_fix/W1_rows_fixed.jsonl", "READ through scripts of yours",
         "the reviewed rows of W1"),
        ("Rom/review/byte_fix/W2_rows_fixed.jsonl", "READ through scripts of yours",
         "the reviewed rows of W2"),
        ("Rom/review/byte_fix/W3_rows_fixed.jsonl", "READ through scripts of yours",
         "the reviewed rows of W3"),
        ("Rom/review/byte_fix/W4_rows_fixed.v2.jsonl", "READ through scripts of yours",
         "the reviewed rows of W4"),
        ("Rom/review/accepted/W5_rows.jsonl", "READ through scripts of yours",
         "the reviewed rows of W5"),
        ("Rom/review/accepted/W6_rows.jsonl", "READ through scripts of yours",
         "the reviewed rows of W6"),
        ("Rom/review/byte_fix/W7_rows_fixed.jsonl", "READ through scripts of yours",
         "the reviewed rows of W7"),
        ("Rom/review/byte_fix/W8_rows_fixed.jsonl", "READ through scripts of yours",
         "the reviewed rows of W8"),
        ("Rom/review/accepted/W9_rows.jsonl", "READ through scripts of yours",
         "the reviewed rows of W9"),
        ("Rom/review/byte_fix/W1_fix.json", "READ in ranges",
         "the byte-fix record of W1"),
        ("Rom/review/byte_fix/W2_fix.json", "READ in ranges",
         "the byte-fix record of W2"),
        ("Rom/review/byte_fix/W3_fix.json", "READ in ranges",
         "the byte-fix record of W3"),
        ("Rom/review/byte_fix/W4_fix.v2.json", "READ in ranges",
         "the byte-fix record of W4"),
        ("Rom/review/byte_fix/W7_fix.json", "READ in ranges",
         "the byte-fix record of W7"),
        ("Rom/review/byte_fix/W8_fix.json", "READ in ranges",
         "the byte-fix record of W8"),
        ("Rom/review/landed/ruling_PB_W1.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_PB_W2.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_PB_W3.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_PB_W4.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_PB_W5.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_PB_W6.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_PB_W7.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_PB_W8.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_PB_W9.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_PB2_W1.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_PB2_W3.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_PB2_W9.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_TB_BOOK.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_TB_BOOK_N3_amendment.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_TB_BOOK_NG2_amendment.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_BB_BOOK.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/review/landed/ruling_BB_BOOK_BQ6_amendment.json", "READ through scripts of yours",
         "a Fable BOSS ruling"),
        ("Rom/phase0_landed/TF4/confirm_tf4.json", "READ in ranges",
         "the blind confirm of the byte fix"),
        ("Rom/review/whole_book_checks.v1.json", "READ in ranges",
         "the whole-book checks before the byte fix"),
        ("Rom/review/build_review_launch.py", "READ in ranges",
         "the installed Romans review tooling"),
        ("Rom/review/append_review_launch_row.py", "READ in ranges",
         "the installed Romans review tooling"),
        ("Rom/review/append_review_landing_row.py", "READ in ranges",
         "the installed Romans review tooling"),
        ("Rom/review/apply_part_ruling.py", "READ in ranges",
         "the installed Romans review tooling"),
        ("Rom/tools/TOOLKIT.md", "READ in ranges",
         "the Romans toolkit"),
        ("Rom/tools/run_validator_suite.py", "READ in ranges; RUN only on mirror copies",
         "the suite"),
        ("Rom/tools/check_tiling.py", "READ in ranges; RUN only on mirror copies",
         "the tiling check"),
        ("Rom/strategy_plan_Rom.json", "READ in ranges",
         "the Romans strategy plan"),
        ("Rom/verse_inventory.json", "READ in ranges",
         "the verse inventory"),
    ]


def _tf1_pins():
    """Pins for TF1, the one blind confirm (OW-40) of the orchestrator's sweep and report line-ending fixes."""
    run = "RUN by this exact path (it only prints); read through scripts of yours"
    run_out = "RUN by this exact path on a COPY of the rows in OUT (its report lands beside the copy); read through scripts of yours"
    fixed = "the orchestrator's fix (under confirm)"
    pre = "the pre-image kept at install (the bytes before the fix)"
    return [
        ("Rom/tools/sweep.py", run, fixed),
        ("Rom/tools/sweep.py.pre_38ad224e0064", run, pre),
        ("Rom/tools/_test_sweep_web.py", "RUN by this exact path with the tool's path as its one argument; READ whole", "the orchestrator's new test (under confirm)"),
        ("Rom/tools/sweep_web_fix_receipt.v1.json", "READ whole", "the install receipt of fix 1"),
        ("Rom/tools/check_atomic_isolation.py", run_out, fixed),
        ("Rom/tools/check_atomic_isolation.py.pre_ebbfd4148371", run_out, pre),
        ("Rom/tools/run_validator_suite.py", run_out, fixed),
        ("Rom/tools/run_validator_suite.py.pre_57a32b1933ee", run_out, pre),
        ("Rom/tools/_test_marks_tools_rom.py", "RUN by this exact path with --manifest pointing into OUT, after check 4's write-site list; read through scripts of yours", fixed),
        ("Rom/tools/_test_marks_tools_rom.py.pre_12ee713187ff", "RUN by this exact path with --manifest pointing into OUT, after check 4's write-site list; read through scripts of yours", pre),
        ("Rom/tools/crlf_report_fix_receipt.v1.json", "READ whole", "the install receipt of fix 2"),
        ("Rom/tools/rom_lib.py", "READ through scripts of yours; the tools import it", "the Romans tool library (norm_english, load_verse_maps)"),
        ("Rom/Rom_web_clean.txt", "READ through scripts of yours, for your own counts", "the staged WEB text"),
        ("Rom/writer/W9_rows.jsonl", "COPY to OUT\\work and run tools only on the copies", "the landed rows of part W9 (a real input for the report tools)"),
    ]


def _h1c_pins(kind):
    """Pins for H1's two blind checks (kind "run" = H1C1, "text" = H1C2)."""
    run = kind == "run"
    landed = [("Rom/phase0_landed/H1/" + f,
               ("READ; copy byte-exact into your mirror and run only that copy" if run else "READ through scripts of yours; never run")
               if f.endswith(".py") else "READ whole", "H1's landed output (under check)")
              for f in ['_test_review_tooling_rom.py', '_validate_writer_part_rom.py', '_validate_writer_part_rom.D2_exact.py', 'diff_summary.json', 'report.json', 'final_message.md', 'inputs_verified.json']]
    brief = [("Rom/phase0_lanes/BRIEF_H1.md", "READ whole", "the design brief H1 had to follow")]
    checks = [("Rom/phase0_landed/%s/%s" % (c, f), "READ whole", "the blind check %s of V1 (its D1 and D2 bind H1)" % c)
              for c, f in (("V1C1", "check_v1c1.json"), ("V1C1", "final_message.md"),
                           ("V1C2", "check_v1c2.json"), ("V1C2", "final_message.md"))]
    return landed + brief + checks + _v1_pins(kind)


def _h1_pins(kind):
    """Pins for lane H1 (the review harness under V1's validator): V1's running-check pins plus both checks' outputs."""
    checks = [("Rom/phase0_landed/%s/%s" % (c, f), "READ whole", "the blind check %s of V1 (its D1 and D2 bind H1)" % c)
              for c, f in (("V1C1", "check_v1c1.json"), ("V1C1", "final_message.md"),
                           ("V1C2", "check_v1c2.json"), ("V1C2", "final_message.md"))]
    return checks + _v1_pins("run")


def _lxc_pins(kind):
    """Pins for LXC, the one blind confirm lane of the merged lexical proposal v2."""
    rp = "../lexical_substrate/derived/Rom/review_products/"
    landed = [("Rom/phase0_landed/%s/%s" % (c, f), "READ whole", "blind check %s of proposal v1" % c)
              for c, f in (("LX1", "check_lx1.json"), ("LX1", "final_message.md"), ("LX2", "check_lx2.json"),
                           ("LX2", "final_message.md"), ("LX2", "measured_lx2.json"))]
    made = [("Rom/lexical/proposed_review_changes.v2.json", "READ whole", "proposal v2 (under confirm)"),
            ("Rom/lexical/proposed_review_changes.v1.json", "READ whole", "proposal v1 (both checks' input)"),
            ("Rom/review/extracts/.gitignore", "READ whole", "the extracts ignore file (LX2-D6)")]
    prods = [(rp + f, "READ by script that prints counts only; never print it", "a derived review product (never committed)")
             for f in ("REVIEW_PRODUCTS_MANIFEST.v1.json", "rom_lemma.v1.jsonl", "rom_parsing.v1.jsonl",
                       "rom_concordance_by_lemma.v1.jsonl")]
    other = [("Rev/phase0_landed/X1R2B/ruling_x1r2b.json",
              "READ the lens_may_rely_on, lens_must_not and hebrew_bridge sections", "the layer BOSS ruling the rules restate"),
             ("Rom/review/build_review_launch.py", "READ in ranges; never run", "the Romans review builder (its lexical tables)"),
             ("Rom/review/BRIEF_PBB.template.md", "READ in ranges", "the PBB template (no tier column)")]
    return made + landed + prods + other + COMMON


def _r1_pins(kind):
    """Pins for lane R1 (kind "build") and its two blind checks (kind "run" = R1C1, "text" = R1C2)."""
    run = kind in ("build", "run")
    use = (MIRROR + "; read through scripts of yours") if run else "READ through scripts of yours that print counts and short slices"
    harn = [(p, MIRROR + "; read through scripts of yours", "a file the review harness pins (its mirror source set)")
            for p in ['Rom/Rom_rp.txt', 'Rom/Rom_sbl.txt', 'Rom/Rom_web_clean.txt', 'Rom/pmarks_Rom.json', 'Rom/web_greek_offset_map.json', 'Rom/verse_inventory.json', 'Rom/web_greek_verse_check.json', 'Rom/rom_device_inventory.json', 'Rom/tools/TOOLKIT.md', 'Rom/book_strategy_Rom.md', 'Rom/strategy_plan_Rom.json', 'Rom/owner_inputs/owner_answers_2026-12-09.md', 'Rom/owner_inputs/owner_words_2026-12-09.md', 'Rom/rom_writer_attempt_receipts.jsonl', 'Rom/writer/W1_rows.jsonl', 'Rom/writer/W2_rows.jsonl', 'Rom/writer/W3_rows.jsonl', 'Rom/writer/W4_rows.jsonl', 'Rom/writer/W5_rows.jsonl', 'Rom/writer/W6_rows.jsonl', 'Rom/writer/W7_rows.jsonl', 'Rom/writer/W8_rows.jsonl', 'Rom/writer/W9_rows.jsonl', 'Rom/writer/draft_rows_combined.jsonl', 'Rom/writer/draft_rows_combined.report.json', 'Rom/writer/combined_checks.v1.json', 'Rom/writer_lanes/_validate_writer_part_rom.py', 'Rom/writer_lanes/build_writer_launch.py', 'Rom/writer_lanes/BRIEF_W.template.md', 'Rom/writer_lanes/append_launch_row.py', 'Rom/writer_lanes/append_landing_row.py', 'Rom/phase0_lanes/build_launch.py', 'campaign/_inflight_pin_guard.py', 'campaign/m8_execution_efficiency.py', 'campaign/_brief_pin_check.py', 'campaign/_launch_message_check.py', 'Rom/tools/run_validator_suite.py', 'Rom/tools/check_tiling.py', 'Rom/tools/citation_sweep.py', 'Rom/tools/normalize_greek_in_json.py', 'Rom/tools/ngram7.py', 'Rom/tools/rom_lib.py', '../greek_substrate/tools/greek_lib.py']]
    review = [("Rom/review/" + f, (MIRROR + "; read whole once") if run else "READ whole once; never run",
               "an installed Romans review tooling file") for f in ['build_review_launch.py', 'append_review_launch_row.py', 'append_review_landing_row.py', 'apply_part_ruling.py', 'install_review_output.py', '_test_review_tooling_rom.py', 'BRIEF_L1.template.md', 'BRIEF_L2.template.md', 'BRIEF_PB.template.md', 'BRIEF_FIXUP.template.md', 'BRIEF_RC.template.md', 'BRIEF_BB.template.md', 'review_tooling_install_receipt.v1.json']]
    lenses = [("Rom/review/landed/lens_L1_W%d.json" % i, use, "an installed L1 lens output (TB's input; fixture form)")
              for i in range(1, 10)]
    owner = [("Rom/owner_inputs/owner_answers_2026-12-09.md", "READ whole", "the owner's first answer: Fable boss only"),
             ("Rom/owner_inputs/owner_answers_2026-12-09b.md", "READ whole",
              "the owner's second answer: batched part bosses with narrow inputs")]
    extra = [("Rom/rom_review_attempt_receipts.jsonl", use, "the Romans review receipts (install-gate form)"),
             ("../lexical_substrate/STAGING_RECEIPT.v1.json", "READ whole; never open any other file under "
              "lexical_substrate", "the staging receipt of the owner-approved lexical files")]
    if kind == "build":
        return review + harn + lenses + owner + extra + COMMON
    landed = [("Rom/phase0_landed/R1/" + f, ("READ; copy byte-exact into your own tooling folder in OUT and run only "
               "that copy") if run else "READ whole once; never run", "R1's landed output (under check)") for f in ['build_review_launch.py', 'append_review_launch_row.py', 'append_review_landing_row.py', 'apply_part_ruling.py', 'install_review_output.py', '_test_review_tooling_rom.py', 'BRIEF_TB.template.md', 'BRIEF_PBB.template.md', 'make_lexical_extract.py', 'diff_summary.json', 'report.json', 'final_message.md']]
    brief = [("Rom/phase0_lanes/BRIEF_R1.md", "READ the section 'The change (binding)' whole", "the design R1 had to build")]
    if kind == "run":
        return landed + brief + review + harn + lenses + owner + extra + COMMON
    return landed + brief + review + owner + [
        ("Rom/book_strategy_Rom.md", "READ the sections the templates cite; the rest in ranges", "the BINDING Romans strategy"),
        ("Rom/strategy_plan_Rom.json", use, "the Romans strategy plan: parts and parents"),
        ("campaign/_launch_message_check.py", "READ in ranges; never run", "the E-62 launch-message check"),
        ("Rom/phase0_lanes/build_launch.py", "READ in ranges; never run", "the Romans Phase 0 builder (the harness pins it)"),
    ] + COMMON


LANES = {
    "D": {
        "attempt": "rom_p0_device_inventory_a1",
        "pins": [
            ("John/_build_device_inventory_john.py", "READ ONLY - NEVER RUN; in ranges",
             "John's builder: the model of form, not of content"),
            ("John/john_device_inventory.json", "READ, through a script of yours",
             "the John inventory it wrote: the model of the key set"),
            ("John/tools/citation_sweep.py", "READ ONLY - NEVER RUN; lines 40-60, 300-345, 395-420 and 495-510 only",
             "the device arm that consumes the inventory's constants"),
        ] + ROM_FACE + LIBS + COMMON,
    },
    "T2": {
        "attempt": "rom_p0_toolport_t2_a1",
        "pins": [
            ("Rom/tools/_adapt_tools_rom.py", MIRROR + "; PROTECTED: never modify it; RUN only the mirror copy, as "
             "`python -B OUT\\mirror\\M8\\sp_durable\\Rom\\tools\\_adapt_tools_rom.py --stage OUT\\stage`, never "
             "with --install", "the orchestrator's Romans adapter: it imports your spec from beside itself and reads its "
             "sources from the mirror's John\\tools"),
            ("John/tools/_adapt_tools_john.py", "READ ONLY - NEVER RUN", "John's adapter: the predecessor of the one you "
             "are given"),
            ("John/tools/_adapt_tools_john_spec.py", "READ ONLY - NEVER RUN; in ranges", "John's base spec: the model of "
             "shape for yours"),
            ("John/tools/john_lib.py", "READ ONLY - NEVER RUN; in ranges", "the John library the candidates import"),
            ("John/tools/TOOLKIT.md", "READ lines 202-227 only", "John's toolkit's own account of its tools"),
            ("John/tools/run_validator_suite.py", "READ ONLY - NEVER RUN", "John's suite: its member list, which a "
             "later lane ports; you only classify its members"),
            ("John/john_device_inventory.json", "READ, through a script of yours", "the John device inventory: the key "
             "set for ngram7's synthetic inventory"),
        ] + [("John/tools/" + t, SOURCE, "a candidate to port") for t in PORT_CANDIDATES] + ROM_FACE + LIBS + COMMON,
    },
    "S": {
        "attempt": "rom_strategy_a1",
        "work": "writing the book strategy, the planning record every later Romans writer and checker reads",
        "pins": [
            ("John/book_strategy_John.md", "READ lines 1-87; lines 88-227 only as needed", "John's final strategy: the "
             "model of form only, never of content (E-65)"),
            ("../BIBLE_CHUNKING_METHOD.v9.md", "READ lines 157-352, 562-689 and 690-997 only", "the cross-generation "
             "method record (that is, M8\\BIBLE_CHUNKING_METHOD.v9.md)"),
            ("Rom/rom_start_readiness.v1.json", "READ whole", "the Romans readiness record: track, authority, "
             "numbering, lens kinds and the prepared scrutiny targets"),
            ("campaign/hardness_batch_02.json", "READ lines 279-311 only", "the hardness scorer's Romans entry"),
            ("Rom/_validate_strategy_rom.py", "READ; RUN only as `python -B SP\\Rom\\_validate_strategy_rom.py "
             "--md OUT\\book_strategy_Rom.md --plan OUT\\strategy_plan_Rom.json` (it writes nothing)",
             "the strategy validator"),
            ("Rom/rom_device_inventory.json", "READ, through scripts of yours", "the Romans device inventory, with "
             "its for_fable_end_review items"),
        ] + [(r, "READ, through scripts of yours that print counts and short slices", w) for r, _u, w in ROM_FACE] + [
            ("Rom/tools/rom_lib.py", "READ in ranges; your scripts may import it in place, running python -B; never "
             "run its selftest", ROMLIB_USE[1]),
            ("../greek_substrate/tools/greek_lib.py", "READ in ranges; rom_lib loads it at import time; never call "
             "its load_* functions", "the Greek substrate library: nfc, strip_accents, skeleton, bounded_find"),
        ] + COMMON,
    },
    "T1": {
        "attempt": "rom_p0_toolport_t1_a1",
        "pins": [
            ("John/tools/citation_sweep.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it in place",
             "the John source of citation_sweep.py"),
            ("John/tools/_test_tools_john.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it in "
             "place (RENAME)", "the John source of _test_tools_rom.py"),
            ("John/tools/john_lib.py", "READ ONLY - NEVER RUN; in ranges", "the John library both sources import"),
            ("John/tools/TOOLKIT.md", "READ lines 43-104 only", "John's fabrication classes, disclosure inventories and "
             "device spine"),
            ("John/john_device_inventory.json", "READ, through a script of yours", "the John inventory the device arm "
             "reads: the model of the key set"),
            ("Rom/tools/_adapt_tools_rom.py", "READ whole; RUN only as `python -B SP\\Rom\\tools\\_adapt_tools_rom.py "
             "--stage OUT\\stage --extra-spec OUT\\spec_t1.py` from cwd SP, never with --install", "the installed "
             "adapter, the orchestrator's"),
            ("Rom/tools/_adapt_tools_rom_spec.py", "READ whole; the adapter imports it", "the base spec: the model of "
             "shape for yours"),
            ("Rom/tools/check_web_quotes.py", MIRROR + "; run only by the test", "an installed Romans tool the ported "
             "test runs"),
            ("Rom/tools/check_register.py", MIRROR + "; run only by the test", "an installed Romans tool the ported "
             "test runs"),
            ("Rom/rom_device_inventory.json", MIRROR + "; the only source of the device constants",
             "the Romans device inventory (WEB face, equal to RP verse for verse; SBLGNT lacks 14:24-26)"),
            ("../greek_substrate/tools/citation_sweep.py", "READ ONLY - NEVER RUN", "the substrate's Greek citation "
             "sweep: the model for the quote binding and its tier-overclaim rule"),
            ("../greek_substrate/tools/collate.py", "READ ONLY - NEVER RUN", "the substrate's collation front end"),
        ] + ROM_FACE + LIBS + COMMON,
    },
    "T3": {
        "attempt": "rom_p0_toolport_t3_a1",
        "pins": [
            ("John/tools/check_marks.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it in place",
             "the John source of check_marks.py"),
            ("John/tools/normalize_greek_in_json.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads "
             "it in place", "the John source of the Greek normalizer"),
            ("John/tools/run_validator_suite.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it in "
             "place", "the John source of the suite runner"),
            ("John/tools/_test_marks_tools_john.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it "
             "in place (RENAME)", "the John source of _test_marks_tools_rom.py"),
            ("John/tools/john_lib.py", "READ ONLY - NEVER RUN; in ranges", "the John library the sources import"),
            ("John/tools/TOOLKIT.md", "READ lines 24-104 and 228-242 only", "John's book facts, numbering, witnesses, "
             "fabrication classes, and encoding notes"),
            ("John/pmarks_John.json", "READ, through a script of yours", "the John mark inventory: the model of the key "
             "set check_marks reads"),
            ("Rom/tools/_adapt_tools_rom.py", "READ whole; RUN only as `python -B SP\\Rom\\tools\\_adapt_tools_rom.py "
             "--stage OUT\\stage --extra-spec OUT\\spec_t3.py` from cwd SP, never with --install", "the installed "
             "adapter, the orchestrator's"),
            ("Rom/tools/_adapt_tools_rom_spec.py", "READ whole; the adapter imports it", "the base spec: the model of "
             "shape for yours"),
        ] + [("Rom/tools/" + t, MIRROR + "; run only by the suite or the test", w) for t, w in (
            ("check_web_quotes.py", "a suite member (installed by T2)"),
            ("check_refs_mirror.py", "a suite member (installed by T2)"),
            ("check_universals.py", "a suite member (installed by T2)"),
            ("ngram7.py", "a suite member (installed by T2)"),
            ("cap_sweep.py", "a suite member (installed by T2)"),
            ("check_register.py", "a suite member (installed by T2)"),
            ("check_role_tokens.py", "a suite member (installed by T2); with no role_tokens_phase.json it takes the "
             "post phase"),
            ("check_placeholders.py", "a suite member (installed by T2)"))] + [
            ("Rom/tools/check_brief_vs_suite.py", MIRROR + "; run only as --selftest against your staged suite",
             "the brief-versus-suite checker (installed by T2)"),
            ("Rom/rom_device_inventory.json", MIRROR + "; ngram7 reads it", "the Romans device inventory"),
            ("../greek_substrate/tools/normalize_greek_in_json.py", "READ ONLY - NEVER RUN", "the substrate's Greek "
             "normalizer: the model for yours"),
        ] + ROM_FACE + LIBS + COMMON,
    },
    # the two blind strategy checks (OW-19); built only after S lands and its candidate is copied, byte-exact, to
    # Rom/strategy_candidate/
    "C1": {
        "attempt": "rom_strategy_check_c1_a1",
        "work": "checking, against the book's own bytes, a plan for how it divides into units for later annotation",
        "pins": [
            ("Rom/strategy_candidate/book_strategy_Rom.a1.md", "READ, through scripts of yours", "the candidate strategy"),
            ("Rom/strategy_candidate/strategy_plan_Rom.a1.json", "READ", "the candidate's plan"),
            ("Rom/_validate_strategy_rom.py", "RUN only as `python -B SP\\Rom\\_validate_strategy_rom.py --md "
             "SP\\Rom\\strategy_candidate\\book_strategy_Rom.a1.md --plan "
             "SP\\Rom\\strategy_candidate\\strategy_plan_Rom.a1.json` (it writes nothing); READ",
             "the strategy validator"),
            ("Rom/rom_device_inventory.json", "READ, through scripts of yours", "the Romans device inventory, with "
             "its for_fable_end_review items"),
        ] + [(r, "READ, through scripts of yours", w) for r, _u, w in ROM_FACE] + [
            ("Rom/tools/rom_lib.py",) + ROMLIB_USE, GREEK_READ,
            ("Rom/rom_start_readiness.v1.json", "READ whole", "the prepared scrutiny targets and lens kinds"),
            ("campaign/hardness_batch_02.json", "READ lines 279-311 only", "the Romans hardness entry and its "
             "boundary risks"),
        ] + COMMON,
    },
    "C2": {
        "attempt": "rom_strategy_check_c2_a1",
        "work": "checking, against a first-hand reading of the book's text, a plan for how it divides into units for "
                "later annotation",
        "pins": [(r, "READ, through scripts of yours, in Stage A", w) for r, _u, w in ROM_FACE[:4]] + [
            (r, "READ", w) for r, _u, w in ROM_FACE[4:6]] + [
            ("Rom/tools/rom_lib.py",) + ROMLIB_USE, GREEK_READ,
            ("Rom/strategy_candidate/book_strategy_Rom.a1.md", "READ in Stage B only, through scripts of yours",
             "the candidate strategy"),
            ("Rom/strategy_candidate/strategy_plan_Rom.a1.json", "READ in Stage B only", "the candidate's plan"),
            ("campaign/hardness_batch_02.json", "READ lines 279-311 only, in Stage B only",
             "the Romans hardness entry, with its contested readings"),
            ("Rom/rom_start_readiness.v1.json", "READ whole, in Stage B only", "the prepared scrutiny targets"),
        ] + COMMON,
    },
    # the two blind toolkit reviews (OW-19): K1 checks figures against the bytes, K2 contracts against the source
    "T4": {
        "attempt": "rom_p0_toolkit_t4_a1",
        "work": "porting a verification toolkit's generator and selfcheck onto the book's own bytes",
        "pins": [
            ("John/tools/gen_toolkit_john.py", "READ ONLY - NEVER RUN; read whole once", "the John toolkit generator"),
            ("John/tools/_toolkit_selfcheck.py", "READ ONLY - NEVER RUN; read whole once", "the John toolkit selfcheck"),
            ("John/tools/TOOLKIT.md", "READ, in ranges", "the John toolkit the generator wrote: the model of output"),
        ] + [(r, MIRROR + "; read through scripts of yours that print counts and short slices", w)
             for r, _u, w in ROM_FACE] + [
            ("Rom/rom_stage_report.json", MIRROR, "the staging report"),
            ("Rom/rom_device_inventory.json", MIRROR, "the Romans device inventory (WEB face; offset zero, not "
             "identity)"),
            ("Rom/book_strategy_Rom.md", MIRROR, "the reconciled strategy (a2)"),
            ("Rom/strategy_plan_Rom.json", MIRROR, "the reconciled strategy's plan (a2)"),
            ("Rom/_validate_strategy_rom.py", MIRROR + "; never run", "the strategy validator"),
        ] + [("Rom/tools/" + t, MIRROR + "; read in ranges; run only by your selfcheck if its John model runs it",
              "an installed Romans tool the toolkit describes") for t in (
            "run_validator_suite.py", "citation_sweep.py", "normalize_greek_in_json.py", "check_marks.py",
            "check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py", "check_register.py",
            "check_role_tokens.py", "check_tiling.py", "check_placeholders.py", "check_brief_vs_suite.py", "ngram7.py",
            "_punct_boundary_sweep.py", "check_atomic_isolation.py", "sweep.py", "_audit_book_token_transform.py",
            "_test_tools_rom.py", "_test_marks_tools_rom.py", "_adapt_tools_rom.py", "_adapt_tools_rom_spec.py",
            "_adapt_tools_rom_spec_t1.py", "_adapt_tools_rom_spec_t3.py")] + [
            ("Rom/tools/rom_lib.py", MIRROR + "; your scripts may import it in place, running python -B; never run "
             "its selftest", ROMLIB_USE[1]),
            ("../greek_substrate/tools/greek_lib.py", "READ in ranges; copy byte-exact to "
             "OUT\\mirror\\M8\\greek_substrate\\tools\\greek_lib.py; never call its load_* functions",
             "the Greek substrate library: nfc, strip_accents, skeleton"),
        ] + COMMON,
    },
    "RA1": {
        "attempt": "rom_review_tooling_check_ra1_a1",
        "work": "checking a ported review-round toolset by running it in a mirror and trying to break each refusal",
        "pins": _ra_pins(True),
    },
    "RA2": {
        "attempt": "rom_review_tooling_check_ra2_a1",
        "work": "checking a ported review-round toolset by reading it against the design, strategy and owner decisions "
                "that bind it",
        "pins": _ra_pins(False),
    },
    "R1": {
        "attempt": "rom_review_tooling_r1_a1",
        "work": "changing a review round's brief builder, receipt and install scripts and their must-fail harness to add "
                "a class-level ruling lane and batched part rulings with narrow inputs",
        "pins": _r1_pins("build"),
    },
    "R1C1": {
        "attempt": "rom_review_tooling_check_r1c1_a1",
        "work": "checking a changed review-round toolset by running it in a mirror and trying to break each refusal",
        "pins": _r1_pins("run"),
    },
    "R1C2": {
        "attempt": "rom_review_tooling_check_r1c2_a1",
        "work": "checking a changed review-round toolset by reading it against the design and owner decisions that "
                "bind it",
        "pins": _r1_pins("text"),
    },
    "R2": {
        "attempt": "rom_review_tooling_r2_a1",
        "work": "changing a review round's brief builder, receipt scripts, templates and their must-fail harness to move "
                "one blind lens to another model",
        "pins": _r2_pins("build"),
    },
    "R2C1": {
        "attempt": "rom_review_tooling_check_r2c1_a1",
        "work": "checking a changed review-round toolset by running it in a mirror and trying to break each refusal",
        "pins": _r2_pins("run"),
    },
    "R2C2": {
        "attempt": "rom_review_tooling_check_r2c2_a1",
        "work": "checking a changed review-round toolset by reading it against the design and owner decisions that "
                "bind it",
        "pins": _r2_pins("text"),
    },
    "V1": {
        "attempt": "rom_review_tooling_v1_a1",
        "work": "changing a part validator and a repeated-phrase counter to enforce a reviewer's class rulings, with "
                "must-fail tests",
        "pins": _v1_pins("build"),
    },
    "V1C1": {
        "attempt": "rom_review_tooling_check_v1c1_a1",
        "work": "checking a changed part validator by running it in a mirror and trying to slip bad rows past it",
        "pins": _v1_pins("run"),
    },
    "V1C2": {
        "attempt": "rom_review_tooling_check_v1c2_a1",
        "work": "checking a changed part validator by reading it against the class rulings that bind it",
        "pins": _v1_pins("text"),
    },
    "LX1": {
        "attempt": "rom_lexical_check_lx1_a1",
        "work": "checking a book's word-study layer and its review adapter by rebuilding and running them",
        "pins": _lx_pins("run"),
    },
    "LX2": {
        "attempt": "rom_lexical_check_lx2_a1",
        "work": "checking a book's word-study layer, its review adapter and its reviewer rules by reading them against "
                "the ruling that binds them",
        "pins": _lx_pins("text"),
    },
    "S1": {
        "attempt": "rom_review_tooling_s1_a1",
        "work": "building the step between a part ruling and the part validator: digest-chained supplements, a deterministic class sweep and their must-fail arms",
        "pins": _s1_pins("build"),
    },
    "S1C1": {
        "attempt": "rom_review_tooling_check_s1c1_a1",
        "work": "checking a changed ruling applier and its sweep tools by running them in a mirror and breaking what each new arm guards",
        "pins": _s1_pins("run"),
    },
    "S1C2": {
        "attempt": "rom_review_tooling_check_s1c2_a1",
        "work": "checking a changed ruling applier and its sweep tools by reading them against the brief that binds them",
        "pins": _s1_pins("text"),
    },
    "TF2": {
        "attempt": "rom_tool_fix_confirm_tf2_a1",
        "work": "confirming an installed ruling-supplement tool, its two added must-fail arms and a test's output-folder guard",
        "pins": _tf2_pins(),
    },
    "TF3": {
        "attempt": "rom_tool_fix_confirm_tf3_a1",
        "work": "confirming five exact masks in a repeated-phrase check, 21 sentence removals and the tools that build the whole-book review",
        "pins": _tf3_pins(),
    },
    "TF4": {
        "attempt": "rom_byte_fix_confirm_tf4_a1",
        "work": "confirming, blind, ten byte-level wording changes to candidate reading units (chunk rows)",
        "pins": _tf4_pins(),
    },
    "CK1": {
        "attempt": "rom_close_kit_build_ck1_a1",
        "work": "porting, in a scratch mirror, the scripts and inputs that close a finished book of candidate reading units (chunk rows)",
        "pins": _ck1_pins(),
    },
    "TF1": {
        "attempt": "rom_tool_fix_confirm_tf1_a1",
        "work": "confirming two small tool fixes by diffing each against its pre-image and by running both versions",
        "pins": _tf1_pins(),
    },
    "H1C1": {
        "attempt": "rom_review_tooling_check_h1c1_a1",
        "work": "checking a changed must-fail harness by running it in a mirror and breaking what each new arm guards",
        "pins": _h1c_pins("run"),
    },
    "H1C2": {
        "attempt": "rom_review_tooling_check_h1c2_a1",
        "work": "checking a changed must-fail harness by reading it against the brief that binds it",
        "pins": _h1c_pins("text"),
    },
    "H1": {
        "attempt": "rom_review_tooling_h1_a1",
        "work": "changing a review round's must-fail harness so its applier arms run on synthetic parts that pass a "
                "stricter validator",
        "pins": _h1_pins("build"),
    },
    "LXC": {
        "attempt": "rom_lexical_confirm_lxc_a1",
        "work": "confirming that a word-study proposal applies two checkers' corrections exactly and states only what "
                "its products show",
        "pins": _lxc_pins("text"),
    },
    "R0": {
        "attempt": "rom_review_tooling_r0_a1",
        "work": "porting a review round's brief builder, brief templates, receipt and install scripts and their "
                "must-fail harness onto the book's own strategy, rows and owner decisions",
        "pins": [
            ("Rev/review/" + f, "READ ONLY - NEVER RUN; read whole once", w) for f, w in (
                ("build_review_launch.py", "the Revelation review brief builder"),
                ("append_review_launch_row.py", "the Revelation review launch-receipt script"),
                ("append_review_landing_row.py", "the Revelation review landing-receipt script"),
                ("apply_part_ruling.py", "the Revelation part-ruling applier"),
                ("install_review_output.py", "the Revelation review install-by-receipt script"),
                ("_test_review_tooling_rev.py", "the Revelation review must-fail harness"),
                ("BRIEF_L1.template.md", "the Revelation L1 (literary-form lens) template"),
                ("BRIEF_L2.template.md", "the Revelation L2 (original-language lens) template"),
                ("BRIEF_L3.template.md", "the Revelation L3 (cross-book lens) template: read to drop, with reasons"),
                ("BRIEF_PB.template.md", "the Revelation part BOSS template (PB and PB2)"),
                ("BRIEF_FIXUP.template.md", "the Revelation fix-up writer template"),
                ("BRIEF_RC.template.md", "the Revelation blind confirm template"))
        ] + [
            ("Rev/book_strategy_Rev.md", "READ the §10 and §11 ranges only", "Revelation's strategy: the model "
             "the Revelation review tooling implements"),
            ("Rev/phase0_lanes/build_launch.py", "READ ONLY - NEVER RUN; read the MESSAGE and model-line constants "
             "in ranges", "the Revelation Phase 0 builder: how its model lines are chosen per role"),
        ] + [(r, MIRROR + "; read through scripts of yours that print counts and short slices", w)
             for r, _u, w in ROM_FACE] + [
            ("Rom/rom_device_inventory.json", MIRROR, "the Romans device inventory (WEB face; offset zero, not "
             "identity)"),
            ("Rom/tools/TOOLKIT.md", MIRROR + "; read in ranges", "the Romans verification toolkit (selfcheck GREEN)"),
            ("Rom/book_strategy_Rom.md", MIRROR + "; read whole once", "the BINDING Romans strategy: §10 self-checks "
             "C1-C10, §11 lens record"),
            ("Rom/strategy_plan_Rom.json", MIRROR, "the Romans strategy plan: parts, parents, cal_no_onset, zones"),
            ("Rom/owner_inputs/owner_answers_2026-12-09.md", MIRROR + "; read whole", "the owner's answers: Fable boss "
             "only for Romans; orchestrator on Opus"),
            ("Rom/owner_inputs/owner_words_2026-12-09.md", MIRROR + "; read whole", "the owner's un-park order and "
             "his approval of the lexical downloads"),
            ("../lexical_substrate/STAGING_RECEIPT.v1.json", "READ whole; never open any other file under "
             "lexical_substrate", "the staging receipt of the owner-approved lexical files (raw upstream bytes)"),
            ("Rom/rom_writer_attempt_receipts.jsonl", MIRROR, "the Romans writer receipts: landing digests of W1-W9"),
        ] + [("Rom/writer/" + f, MIRROR + "; read through scripts", w) for f, w in (
            [("W%d_rows.jsonl" % i, "the landed Romans writer part W%d (under review)" % i) for i in range(1, 10)]
            + [("draft_rows_combined.jsonl", "the combined Romans draft (89 rows)"),
               ("draft_rows_combined.report.json", "the combine report: joins and confidence spread"),
               ("combined_checks.v1.json", "the whole-book tiling and suite record (ngram7 RED)")])
        ] + [("Rom/writer_lanes/" + f, MIRROR + "; read in ranges; run only on mirror paths", w) for f, w in (
            ("_validate_writer_part_rom.py", "the installed Romans part validator (C1-C10)"),
            ("build_writer_launch.py", "the Romans writer builder: how MESSAGE is imported and formatted"),
            ("BRIEF_W.template.md", "the Romans writer template: the row contract the review checks"),
            ("append_launch_row.py", "the Romans writer launch-receipt script (receipt form)"),
            ("append_landing_row.py", "the Romans writer landing-receipt script (receipt form)"))
        ] + [
            ("Rom/phase0_lanes/build_launch.py", MIRROR + "; never run; your builder imports the mirror copy",
             "the Romans Phase 0 builder: MESSAGE, write_once, sha, LEDGER, COMMON, STOPS, M8 and the imports"),
            ("1Cor/review/tools/prelaunch_gate.py", MIRROR + "; read in ranges; run only on mirror paths",
             "the shared prelaunch gate the orchestrator runs last before every launch"),
        ] + [("campaign/" + f, MIRROR + "; run only on mirror paths", w) for f, w in (
            ("_inflight_pin_guard.py", "the in-flight pin guard (the builder imports lands from it)"),
            ("m8_execution_efficiency.py", "the efficiency launch contract (worker_block)"),
            ("_brief_pin_check.py", "the brief pin check"),
            ("_launch_message_check.py", "the E-62 launch-message check"))
        ] + [("Rom/tools/" + t, MIRROR + "; read in ranges; run only on fixtures in the mirror",
              "an installed Romans tool the review tooling calls or pins") for t in (
            "run_validator_suite.py", "check_tiling.py", "citation_sweep.py", "normalize_greek_in_json.py",
            "ngram7.py")] + [
            ("Rom/tools/rom_lib.py", MIRROR + "; your code imports the mirror copy, running python -B; never run its "
             "selftest", "the Romans library"),
            ("../greek_substrate/tools/greek_lib.py", "READ in ranges; copy byte-exact to "
             "OUT\\mirror\\M8\\greek_substrate\\tools\\greek_lib.py; never call its load_* functions",
             "the Greek substrate library rom_lib loads"),
        ] + COMMON,
    },
    "W0": {
        "attempt": "rom_writer_tooling_w0_a1",
        "work": "porting a part validator, its must-fail harness, a writer brief builder and receipt scripts onto the "
                "book's own strategy and bytes",
        "pins": [
            ("John/writer_lanes/" + f, "READ ONLY - NEVER RUN; read whole once", w) for f, w in (
                ("_validate_writer_part_john.py", "the John part validator"),
                ("_test_validate_writer_part_john.py", "its must-fail harness"),
                ("BRIEF_W.template.md", "the John writer brief template"),
                ("build_writer_launch.py", "the John writer brief builder"),
                ("append_launch_row.py", "the John writer launch-receipt script"),
                ("append_landing_row.py", "the John writer landing-receipt script"))
        ] + [
            ("John/book_strategy_John.md", "READ the §6, §9 and §10 ranges only", "John's strategy: the model the "
             "John validator implements"),
        ] + [(r, MIRROR + "; read through scripts of yours that print counts and short slices", w)
             for r, _u, w in ROM_FACE] + [
            ("Rom/rom_device_inventory.json", MIRROR, "the Romans device inventory (WEB face; offset zero, not "
             "identity)"),
            ("Rom/tools/TOOLKIT.md", MIRROR + "; read in ranges", "the Romans verification toolkit (selfcheck GREEN)"),
            ("Rom/book_strategy_Rom.md", MIRROR + "; read whole once", "the BINDING Romans strategy (a3): §6 unit "
             "types, §9 parts, §10 self-checks C1-C10"),
            ("Rom/strategy_plan_Rom.json", MIRROR, "the Romans strategy plan (a3): parts, cal_no_onset, zones"),
            ("Rom/phase0_lanes/build_launch.py", MIRROR + "; never run; your builder imports the mirror copy",
             "the Romans Phase 0 builder: MESSAGE, write_once, sha, LEDGER, COMMON, STOPS, M8 and the imports"),
        ] + [("campaign/" + f, MIRROR + "; run only on mirror paths", w) for f, w in (
            ("_inflight_pin_guard.py", "the in-flight pin guard (the builder imports lands from it)"),
            ("m8_execution_efficiency.py", "the efficiency launch contract (worker_block)"),
            ("_brief_pin_check.py", "the brief pin check"),
            ("_launch_message_check.py", "the E-62 launch-message check"))
        ] + [("Rom/tools/" + t, MIRROR + "; read in ranges; run only on fixtures in the mirror",
              "an installed Romans tool the writer tooling calls or pins") for t in (
            "run_validator_suite.py", "check_tiling.py", "citation_sweep.py", "normalize_greek_in_json.py",
            "check_web_quotes.py", "check_refs_mirror.py", "check_marks.py", "check_universals.py", "ngram7.py",
            "cap_sweep.py", "check_register.py", "check_role_tokens.py", "check_placeholders.py")] + [
            ("Rom/tools/rom_lib.py", MIRROR + "; your code imports the mirror copy, running python -B; never run its "
             "selftest", "the Romans library"),
            ("../greek_substrate/tools/greek_lib.py", "READ in ranges; copy byte-exact to "
             "OUT\\mirror\\M8\\greek_substrate\\tools\\greek_lib.py; never call its load_* functions",
             "the Greek substrate library rom_lib loads"),
        ] + COMMON,
    },
    "K1": {
        "attempt": "rom_toolkit_review_k1_a1",
        "work": "checking, against the book's own bytes, the figures and rules of a verification toolkit",
        "pins": [
            ("Rom/tools/TOOLKIT.md", "READ, through scripts of yours that print counts and short slices",
             "the toolkit under review"),
        ] + [(r, "READ, through scripts of yours that print counts and short slices", w) for r, _u, w in ROM_FACE] + [
            ("Rom/Rom_web.usfm", "READ, through scripts of yours", "the WEB source the clean extract was cut from"),
            ("Rom/rom_stage_report.json", "READ", "the staging report the Data files table cites"),
            ("Rom/rom_device_inventory.json", "READ, through scripts of yours", "the Romans device inventory "
             "(WEB face; ref offset zero, not identity)"),
            ("Rom/book_strategy_Rom.md", "READ, through scripts of yours", "the reconciled strategy"),
            ("Rom/strategy_plan_Rom.json", "READ", "the reconciled strategy's plan"),
            ("Rom/_validate_strategy_rom.py", "READ; RUN only as `python -B SP\\Rom\\_validate_strategy_rom.py "
             "--md SP\\Rom\\book_strategy_Rom.md --plan SP\\Rom\\strategy_plan_Rom.json` (it writes nothing)",
             "the strategy validator"),
            ("Rom/tools/rom_lib.py", "READ; your scripts may import it in place, running python -B; never run its "
             "selftest", ROMLIB_USE[1]),
            ("../greek_substrate/tools/greek_lib.py", "READ in ranges; rom_lib loads it by exact path; never call its "
             "load_* functions and never run it", "the Greek substrate library: nfc, strip_accents, skeleton"),
        ] + COMMON,
    },
    "K2": {
        "attempt": "rom_toolkit_review_k2_a1",
        "work": "checking, against the tools' source code, the contracts a verification toolkit states for its tools",
        "pins": [
            ("Rom/tools/TOOLKIT.md", "READ in ranges", "the toolkit under review"),
        ] + [("Rom/tools/" + t, "READ ONLY - NEVER RUN; in ranges", w) for t, w in K2_TOOLS] + [
            ("../greek_substrate/tools/greek_lib.py", "READ ONLY - NEVER RUN; in ranges", "the Greek substrate library "
             "rom_lib loads by exact path: nfc, strip_accents, skeleton, collate_greek"),
            ("Rom/rom_device_inventory.json", "READ, through scripts of yours", "the device inventory ngram7.py "
             "reads its keys from"),
            ("campaign/_cure_verification.py", "READ ONLY - NEVER RUN; in ranges", "the tool a standing rule names"),
            ("campaign/_launch_message_check.py", "READ ONLY - NEVER RUN; in ranges", "the tool a standing rule names"),
        ] + COMMON,
    },
}
MESSAGE = """RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (Paul's \
letter to the Romans, in Greek with a public-domain English translation) for a study corpus: {work}. \
Quotations are short, sliced from public witnesses (Robinson-Pierpont Byzantine text, Unlicense; SBLGNT, CC BY 4.0; \
World English Bible, public domain), and carry their attribution.

AUTHORITY (OW-36; it travels in this message, per OW-11-h). The owner authorized this Opus orchestration and its \
subagents for six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew. The owner's answer, verbatim: \
"Your six-book queue (Recommended)". authorization_ref: lowell_chat_2026-10-14_m8_opus_orchestration_six_book_queue. \
You may verify this in the ledger {ledger} (OW-36, lines 3412-3434; read that range only). Every role runs on \
claude-opus-5-5, as a recorded grader_fallback (OW-25). Within that grant this subagent writes only in its own OUT \
directory. It never runs git, never writes a receipt and never touches the registry.

BRIEF: {brief} sha256 {sha}
First verify that the brief's sha256 equals the digest above. A mismatch is a hard stop: report it and stop. Then read \
the brief whole and execute it. The brief is binding on scope, inputs, budget and outputs.

{efficiency}EFFICIENCY-OUT: {out}

E-19: Never run any existence check, listing, glob or recursive search, whether on SP, on OUT or anywhere else. Every \
path you need is written in the brief; open each by that exact path. State in your final message that you ran no \
listing and no glob.
"""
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
                         efficiency=eff, out=str(out))
    mfile = SCR / ("launch_message_%s%s.txt" % (L, tag))
    write_once(mfile, msg.encode("utf-8"))
    out.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONUTF8="1")
    run = lambda *a: subprocess.run([sys.executable, "-B", *a], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                    encoding="utf-8", env=env)
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "Rom", "--message", str(mfile))
    print(json.dumps({"lane": L, "attempt": spec["attempt"], "execution": N, "brief": str(brief), "brief_sha256": bsha,
                      "pins": len(spec["pins"]), "message": str(mfile), "message_sha256": sha(mfile.read_bytes()),
                      "brief_pin_check": json.loads(pc.stdout)["verdict"],
                      "launch_message_check": json.loads(lm.stdout)["verdict"],
                      "launch_message_gaps": json.loads(lm.stdout)["gaps"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
