#!/usr/bin/env python3
"""Build one John Phase 0 lane's brief and launch message from its template, with the pin table MEASURED from disk.

Ported 2026-11-04 from 1Cor/phase0_lanes/build_launch.py (itself ported 2026-10-14 from Daniel's). What changed, beyond
the book constants:
  - the witnesses are WEB plus the committed Greek substrate (RP primary, SBLGNT secondary; OW-31/OW-35) on a zero ref
    offset that is NOT identity: SBLGNT has no 5:4, and RP ships an alternate text of 7:53-8:11
    (web_greek_offset_map.json, 12 zones);
  - lanes D, T2 and S are defined here. The later lanes are added by a versioned regeneration that keeps this file
    as .pre_<sha12> (E-41, E-44). Regeneration 2 (2026-11-04) added S and derives every sentence about the offset
    map's zones from web_greek_offset_map.json and pmarks_John.json at build time ({{ZONES}}, {{PA_ZONES}},
    {{PA_N}}, {{PMARKS}}), so the wording cannot drift from the bytes (the corrective for the PA-wording disclosure in
    John/freeze/CYCLE_STATE.md);
  - SCR is this session's scratchpad (a hardcoded session path, as 1 Corinthians' was).
The launch message, the efficiency worker block, the EFFICIENCY-OUT line, the pin-row shape, the write-once rule, the
relaunch rule and both checkers are 1 Corinthians', unchanged; the message check runs as `--book John`.

The brief's pin rows are the two-column shape `_brief_pin_check.py` parses: | `SP\\<path>` | `<64 hex>` |. The use line
for each input sits in a separate list that carries no digest. The script is not the last command before a launch: the
scratch prelaunch_gate.py is (E-69).

usage: build_launch.py --lane D|T2|S [--execution N]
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
REC = SP / "John" / "john_phase0_attempt_receipts.jsonl"
STOPS = {"FAILED_BY_RUNTIME_WATCHDOG": "stopped by the runtime watchdog",
         "FAILED_BY_API_SESSION_LIMIT": "stopped by the account's API session limit",
         "FAILED_BY_API_WEEKLY_LIMIT": "stopped by the account's API weekly limit"}
SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View"
           r"\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_p0")
MIRROR = "READ; copy byte-exact to the same relative path under OUT\\mirror\\M8\\sp_durable"


def _runs(refs):
    """Compress John.C.V refs into C:V and C:V-V runs of consecutive verses within one chapter."""
    out = []
    for c, v in sorted(tuple(int(x) for x in r.split(".")[1:]) for r in refs):
        if out and c == out[-1][2] and v == out[-1][3] + 1:
            out[-1][2:] = [c, v]
        else:
            out.append([c, v, c, v])
    return [("%d:%d" % (a, b)) if (a, b) == (c, d) else ("%d:%d-%d" % (a, b, d)) if a == c else
            ("%d:%d-%d:%d" % (a, b, c, d)) for a, b, c, d in out]


def _zone_text():
    """Every zone sentence of the briefs and pins, MEASURED from web_greek_offset_map.json and pmarks_John.json."""
    om = json.loads((SP / "John" / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    pm = json.loads((SP / "John" / "pmarks_John.json").read_text(encoding="utf-8"))
    kinds = {}
    for z in om["zones"]:
        assert z["offset"] == 0, z
        kinds.setdefault(z["kind"], []).append(z["ref"])
    assert set(kinds) == {"absent_in_sbl", "rp_alternate_file_differs"}, sorted(kinds)
    absent, pa = kinds["absent_in_sbl"], kinds["rp_alternate_file_differs"]
    assert sorted(absent) == sorted(pm["sbl_absent_verses"]) and sorted(pa) == sorted(pm["rp_pa_alternate_verses"])
    in_range = [r for r in ["John.7.53"] + ["John.8.%d" % v for v in range(1, 12)]]
    missing = [r.split(".", 1)[1].replace(".", ":") for r in in_range if r not in pa]
    assert not [r for r in pa if r not in in_range], pa
    pa_words = ("pericope adulterae (PA) verses %s (the PA range 7:53-8:11 has %d verses; %s carries no zone)"
                % (", ".join(_runs(pa)[:-1]) + " and " + _runs(pa)[-1] if len(_runs(pa)) > 1 else _runs(pa)[0],
                   len(in_range), " and ".join(missing) or "none"))
    zones = ("Numbering is at offset zero in every verse, but it is NOT identity: `web_greek_offset_map.json` declares "
             "`identity_throughout: %s` and `ref_offset_zero_throughout: %s`, with %d zones. %d %s `absent_in_sbl` (%s: "
             "SBLGNT prints no such verse). %d are `rp_alternate_file_differs`: the %s, where RP also ships an alternate PA "
             "text, not staged, whose wording differs from its running text. A WEB ref is the RP ref, and the SBLGNT ref "
             "wherever SBLGNT prints the verse. No dual is written anywhere."
             % (str(om["identity_throughout"]).lower(), str(om["ref_offset_zero_throughout"]).lower(), len(om["zones"]),
                len(absent), "is" if len(absent) == 1 else "are", ", ".join(_runs(absent)), len(pa), pa_words))
    t = pm["tally"]
    pmarks = ("`pmarks_John.json` carries:\n"
              "  - %d RP pilcrow verses, plus %d mid-verse pilcrows;\n"
              "  - %d WEB paragraph starts, plus %d mid-verse starts;\n"
              "  - SBLGNT critical-sign sites at %d verses;\n"
              "  - %d verses where RP and SBLGNT differ after skeletonisation;\n"
              "  - %d WEB footnote verses."
              % (t["rp_paragraph_starts"], t["rp_paragraph_midverse"], t["web_paragraph_starts"],
                 t["web_paragraph_midverse"], t["sbl_variant_site_verses"], t["rp_sbl_difference_verses"],
                 t["web_footnote_verses"]))
    return {"{{ZONES}}": zones, "{{PA_ZONES}}": pa_words, "{{PA_N}}": str(len(pa)), "{{PMARKS}}": pmarks}


ZONE_TEXT = _zone_text()
JOHN_FACE = [
    ("John/John_rp.txt", MIRROR, "the primary Greek witness: Byzantine RP, one verse per line `John.C.V<TAB>text`, 879 "
     "verses, with the running text of 7:53-8:11 (RP's alternate PA text is not staged); pilcrows removed and recorded "
     "in pmarks_John.json"),
    ("John/John_sbl.txt", MIRROR, "the secondary Greek witness: SBLGNT, one verse per line, 878 verses (no 5:4); its "
     "inline critical signs U+2E00-U+2E05 and the double brackets around 7:53-8:11 are kept"),
    ("John/John_web_clean.txt", MIRROR, "the WEB text, cleaned from John_web.usfm by _stage_phase0_john.py: chapter "
     "banners, `[v] N` verse lines and `¶` paragraph lines"),
    ("John/pmarks_John.json", MIRROR, "the mark evidence: RP pilcrows, WEB paragraph starts, SBLGNT sign sites, RP/SBL "
     "skeleton differences, WEB footnote verses, the SBLGNT-absent verse and the RP alternate-PA verses"),
    ("John/web_greek_offset_map.json", MIRROR, "the WEB/Greek crosswalk: ref offset zero throughout but NOT identity; "
     "its zones are 5:4, absent in SBLGNT, and the " + ZONE_TEXT["{{PA_N}}"] + " " + ZONE_TEXT["{{PA_ZONES}}"] + ", where RP ships an alternate text"),
    ("John/verse_inventory.json", MIRROR, "the verse counts per chapter, declared on the WEB face (879 in 21 chapters)"),
    ("John/web_greek_verse_check.json", MIRROR, "per-chapter WEB, RP and SBL counts"),
]
LIBS = [
    ("John/tools/john_lib.py", MIRROR + "; your code imports the mirror copy, running python -B; never run its "
     "--selftest (the orchestrator ran it: 28/28 GREEN)",
     "the John library: verse order, faces, refs, the 5:4 and PA zones, witness loaders, collation and the Greek "
     "skeleton"),
    ("../greek_substrate/tools/greek_lib.py", MIRROR + " (that is, OUT\\mirror\\M8\\greek_substrate\\tools); READ in "
     "ranges; never call its load_* functions", "the Greek substrate library john_lib re-exports: nfc, strip_accents, "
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
    ("cap_sweep.py", "the whole-chapter cap sweep"), ("john_lib.py", "the shared library"),
    ("_toolkit_selfcheck.py", "the toolkit selfcheck"), ("_test_tools_john.py", "the T1 fixture test"),
    ("_test_marks_tools_john.py", "the T3 fixture test"), ("check_web_quotes.py", "a suite member"),
    ("check_refs_mirror.py", "a suite member"), ("check_universals.py", "a suite member"),
    ("check_register.py", "a suite member"), ("check_tiling.py", "a tool named in the toolkit"),
    ("sweep.py", "a tool named in the toolkit"), ("check_atomic_isolation.py", "a tool named in the toolkit"),
    ("_punct_boundary_sweep.py", "a tool named in the toolkit"),
    ("_audit_book_token_transform.py", "a tool named in the toolkit"),
    ("_adapt_tools_john.py", "the adapter that ported the tools"), ("_adapt_tools_john_spec.py", "its base spec"),
    ("_adapt_tools_john_spec_t1.py", "lane T1's extra spec"), ("_adapt_tools_john_spec_t3.py", "lane T3's extra spec"),
]
LANES = {
    "D": {
        "attempt": "john_p0_device_inventory_a1",
        "pins": [
            ("1Cor/_build_device_inventory_1cor.py", "READ ONLY - NEVER RUN; in ranges",
             "the 1 Corinthians builder: the model of form, not of content"),
            ("1Cor/1cor_device_inventory.json", "READ, through a script of yours",
             "the 1 Corinthians inventory it wrote: the model of the key set"),
            ("1Cor/tools/citation_sweep.py", "READ ONLY - NEVER RUN; lines 28-40, 283-315, 445-460 and 595-650 only",
             "the device arm that consumes the inventory's constants"),
        ] + JOHN_FACE + LIBS + COMMON,
    },
    "T2": {
        "attempt": "john_p0_toolport_t2_a1",
        "pins": [
            ("John/tools/_adapt_tools_john.py", MIRROR + "; PROTECTED: never modify it; RUN only the mirror copy, as "
             "`python -B OUT\\mirror\\M8\\sp_durable\\John\\tools\\_adapt_tools_john.py --stage OUT\\stage`, never "
             "with --install", "the orchestrator's John adapter: it imports your spec from beside itself and reads its "
             "sources from the mirror's 1Cor\\tools"),
            ("1Cor/tools/_adapt_tools_1cor.py", "READ ONLY - NEVER RUN", "1 Corinthians' adapter: the predecessor of "
             "the one you are given"),
            ("1Cor/tools/_adapt_tools_1cor_spec.py", "READ ONLY - NEVER RUN; in ranges", "1 Corinthians' base spec: the "
             "model of shape for yours"),
            ("1Cor/tools/cor_lib.py", "READ ONLY - NEVER RUN; in ranges", "the 1 Corinthians library the candidates "
             "import"),
            ("1Cor/tools/TOOLKIT.md", "READ lines 157-182 only", "1 Corinthians' toolkit's own account of its tools"),
            ("1Cor/tools/run_validator_suite.py", "READ ONLY - NEVER RUN", "1 Corinthians' suite: its member list, "
             "which a later lane ports; you only classify its members"),
            ("1Cor/1cor_device_inventory.json", "READ, through a script of yours", "the 1 Corinthians device inventory: "
             "the key set for ngram7's synthetic inventory"),
        ] + [("1Cor/tools/" + t, SOURCE, "a candidate to port") for t in PORT_CANDIDATES] + JOHN_FACE + LIBS + COMMON,
    },
    "S": {
        "attempt": "john_strategy_a1",
        "work": "writing the book strategy, the planning record every later John writer and checker reads",
        "pins": [
            ("1Cor/book_strategy_1Cor.md", "READ lines 1-112; lines 113-454 only as needed", "1 Corinthians' final "
             "strategy: the model of form only, never of content (E-65)"),
            ("../BIBLE_CHUNKING_METHOD.v8.md", "READ lines 160-335, 539-663 and 720-913 only", "the cross-generation "
             "method record (that is, M8\\BIBLE_CHUNKING_METHOD.v8.md)"),
            ("John/john_start_readiness.v1.json", "READ whole", "the John readiness record: track, authority, "
             "numbering, lens kinds and the prepared scrutiny targets"),
            ("campaign/hardness_batch_02.json", "READ lines 210-241 only", "the hardness scorer's John entry"),
            ("John/_validate_strategy_john.py", "READ; RUN only as `python -B SP\\John\\_validate_strategy_john.py "
             "--md OUT\\book_strategy_John.md --plan OUT\\strategy_plan_John.json` (it writes nothing)",
             "the strategy validator"),
            ("John/john_device_inventory.json", "READ, through scripts of yours", "the John device inventory, with "
             "its for_fable_end_review items"),
        ] + [(r, "READ, through scripts of yours that print counts and short slices", w) for r, _u, w in JOHN_FACE] + [
            ("John/tools/john_lib.py", "READ in ranges; your scripts may import it in place, running python -B; never "
             "run its --selftest", "the John library: verse order, faces, refs, the 5:4 and PA zones, witness loaders "
             "and the Greek skeleton"),
            ("../greek_substrate/tools/greek_lib.py", "READ in ranges; john_lib loads it at import time; never call "
             "its load_* functions", "the Greek substrate library: nfc, strip_accents, skeleton, bounded_find"),
        ] + COMMON,
    },
    "T1": {
        "attempt": "john_p0_toolport_t1_a1",
        "pins": [
            ("1Cor/tools/citation_sweep.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it in place",
             "the 1 Corinthians source of citation_sweep.py"),
            ("1Cor/tools/_test_tools_1cor.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it in "
             "place (RENAME)", "the 1 Corinthians source of _test_tools_john.py"),
            ("1Cor/tools/cor_lib.py", "READ ONLY - NEVER RUN; in ranges", "the 1 Corinthians library both sources "
             "import"),
            ("1Cor/tools/TOOLKIT.md", "READ lines 40-97 only", "1 Corinthians' fabrication classes, disclosure "
             "inventories and device spine"),
            ("1Cor/1cor_device_inventory.json", "READ, through a script of yours", "the 1 Corinthians inventory the "
             "device arm reads: the model of the key set"),
            ("John/tools/_adapt_tools_john.py", "READ whole; RUN only as `python -B SP\\John\\tools\\_adapt_tools_john.py "
             "--stage OUT\\stage --extra-spec OUT\\spec_t1.py` from cwd SP, never with --install", "the installed "
             "adapter, the orchestrator's"),
            ("John/tools/_adapt_tools_john_spec.py", "READ whole; the adapter imports it", "the base spec: the model "
             "of shape for yours"),
            ("John/tools/check_web_quotes.py", MIRROR + "; run only by the test", "an installed John tool the ported "
             "test runs"),
            ("John/tools/check_register.py", MIRROR + "; run only by the test", "an installed John tool the ported "
             "test runs"),
            ("John/john_device_inventory.json", MIRROR + "; the only source of the device constants",
             "the John device inventory (WEB face, equal to RP verse for verse; SBLGNT lacks 5:4)"),
            ("../greek_substrate/tools/citation_sweep.py", "READ ONLY - NEVER RUN", "the substrate's Greek citation "
             "sweep: the model for the quote binding and its tier-overclaim rule"),
            ("../greek_substrate/tools/collate.py", "READ ONLY - NEVER RUN", "the substrate's collation front end"),
        ] + JOHN_FACE + LIBS + COMMON,
    },
    "T3": {
        "attempt": "john_p0_toolport_t3_a1",
        "pins": [
            ("1Cor/tools/check_marks.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it in place",
             "the 1 Corinthians source of check_marks.py"),
            ("1Cor/tools/normalize_greek_in_json.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads "
             "it in place", "the 1 Corinthians source of the Greek normalizer"),
            ("1Cor/tools/run_validator_suite.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it in "
             "place", "the 1 Corinthians source of the suite runner"),
            ("1Cor/tools/_test_marks_tools_1cor.py", "READ ONLY - NEVER RUN; in ranges; the installed adapter reads it "
             "in place (RENAME)", "the 1 Corinthians source of _test_marks_tools_john.py"),
            ("1Cor/tools/cor_lib.py", "READ ONLY - NEVER RUN; in ranges", "the 1 Corinthians library the sources "
             "import"),
            ("1Cor/tools/TOOLKIT.md", "READ lines 23-75 and 183-200 only", "1 Corinthians' book facts, numbering, "
             "witnesses, fabrication classes, and encoding notes"),
            ("1Cor/pmarks_1Cor.json", "READ, through a script of yours", "the 1 Corinthians mark inventory: the model "
             "of the key set check_marks reads"),
            ("John/tools/_adapt_tools_john.py", "READ whole; RUN only as `python -B SP\\John\\tools\\_adapt_tools_john.py "
             "--stage OUT\\stage --extra-spec OUT\\spec_t3.py` from cwd SP, never with --install", "the installed "
             "adapter, the orchestrator's"),
            ("John/tools/_adapt_tools_john_spec.py", "READ whole; the adapter imports it", "the base spec: the model "
             "of shape for yours"),
            ("John/tools/check_web_quotes.py", MIRROR + "; run only by the suite or the test", "a suite member "
             "(installed by T2)"),
            ("John/tools/check_refs_mirror.py", MIRROR + "; run only by the suite or the test", "a suite member "
             "(installed by T2)"),
            ("John/tools/check_universals.py", MIRROR + "; run only by the suite or the test", "a suite member "
             "(installed by T2)"),
            ("John/tools/ngram7.py", MIRROR + "; run only by the suite or the test", "a suite member (installed by T2)"),
            ("John/tools/cap_sweep.py", MIRROR + "; run only by the suite or the test", "a suite member (installed by "
             "T2)"),
            ("John/tools/check_register.py", MIRROR + "; run only by the suite or the test", "a suite member "
             "(installed by T2)"),
            ("John/tools/check_role_tokens.py", MIRROR + "; run only by the suite or the test", "a suite member "
             "(installed by T2); with no role_tokens_phase.json it takes the post phase"),
            ("John/tools/check_placeholders.py", MIRROR + "; run only by the suite or the test", "a suite member "
             "(installed by T2)"),
            ("John/tools/check_brief_vs_suite.py", MIRROR + "; run only as --selftest against your staged suite",
             "the brief-versus-suite checker (installed by T2)"),
            ("John/john_device_inventory.json", MIRROR + "; ngram7 reads it", "the John device inventory"),
            ("../greek_substrate/tools/normalize_greek_in_json.py", "READ ONLY - NEVER RUN", "the substrate's Greek "
             "normalizer: the model for yours"),
        ] + JOHN_FACE + LIBS + COMMON,
    },
    # the two blind strategy checks (OW-19); built only after S lands and its candidate is copied, byte-exact, to
    # John/strategy_candidate/
    "C1": {
        "attempt": "john_strategy_check_c1_a1",
        "work": "checking, against the book's own bytes, a plan for how it divides into units for later annotation",
        "pins": [
            ("John/strategy_candidate/book_strategy_John.a1.md", "READ, through scripts of yours",
             "the candidate strategy"),
            ("John/strategy_candidate/strategy_plan_John.a1.json", "READ", "the candidate's plan"),
            ("John/_validate_strategy_john.py", "RUN only as `python -B SP\\John\\_validate_strategy_john.py --md "
             "SP\\John\\strategy_candidate\\book_strategy_John.a1.md --plan "
             "SP\\John\\strategy_candidate\\strategy_plan_John.a1.json` (it writes nothing); READ",
             "the strategy validator"),
            ("John/john_device_inventory.json", "READ, through scripts of yours", "the John device inventory, with "
             "its for_fable_end_review items"),
        ] + [(r, "READ, through scripts of yours", w) for r, _u, w in JOHN_FACE] + [
            ("John/tools/john_lib.py", "READ; you may import it in place, running python -B; never run its "
             "--selftest", "the John library: verse order, faces, refs, the 5:4 and PA zones, witness loaders and "
             "the Greek skeleton"),
            ("../greek_substrate/tools/greek_lib.py", "READ in ranges; john_lib loads it at import time; never call "
             "its load_* functions", "the Greek substrate library"),
            ("John/john_start_readiness.v1.json", "READ whole", "the prepared scrutiny targets and lens kinds"),
            ("campaign/hardness_batch_02.json", "READ lines 210-241 only", "the John hardness entry and its "
             "boundary risks"),
        ] + COMMON,
    },
    "C2": {
        "attempt": "john_strategy_check_c2_a1",
        "work": "checking, against a first-hand reading of the book's text, a plan for how it divides into units for "
                "later annotation",
        "pins": [(r, "READ, through scripts of yours, in Stage A", w) for r, _u, w in JOHN_FACE[:4]] + [
            (r, "READ", w) for r, _u, w in JOHN_FACE[4:6]] + [
            ("John/tools/john_lib.py", "READ; you may import it in place, running python -B; never run its "
             "--selftest", "the John library: verse order, faces, refs, the 5:4 and PA zones and witness loaders"),
            ("../greek_substrate/tools/greek_lib.py", "READ in ranges; john_lib loads it at import time; never call "
             "its load_* functions", "the Greek substrate library"),
            ("John/strategy_candidate/book_strategy_John.a1.md", "READ in Stage B only, through scripts of yours",
             "the candidate strategy"),
            ("John/strategy_candidate/strategy_plan_John.a1.json", "READ in Stage B only", "the candidate's plan"),
            ("campaign/hardness_batch_02.json", "READ lines 210-241 only, in Stage B only",
             "the John hardness entry, with its contested readings"),
            ("John/john_start_readiness.v1.json", "READ whole, in Stage B only", "the prepared scrutiny targets"),
        ] + COMMON,
    },
    # the two blind toolkit reviews (OW-19): K1 checks figures against the bytes, K2 contracts against the source
    "K1": {
        "attempt": "john_toolkit_review_k1_a1",
        "work": "checking, against the book's own bytes, the figures and rules of a verification toolkit",
        "pins": [
            ("John/tools/TOOLKIT.md", "READ, through scripts of yours that print counts and short slices",
             "the toolkit under review"),
        ] + [(r, "READ, through scripts of yours that print counts and short slices", w) for r, _u, w in JOHN_FACE] + [
            ("John/John_web.usfm", "READ, through scripts of yours", "the WEB source the clean extract was cut from"),
            ("John/john_stage_report.json", "READ", "the staging report the Data files table cites"),
            ("John/john_device_inventory.json", "READ, through scripts of yours", "the John device inventory "
             "(WEB face; ref offset zero, not identity)"),
            ("John/book_strategy_John.md", "READ, through scripts of yours", "the reconciled strategy"),
            ("John/strategy_plan_John.json", "READ", "the reconciled strategy's plan"),
            ("John/_validate_strategy_john.py", "READ; RUN only as `python -B SP\\John\\_validate_strategy_john.py "
             "--md SP\\John\\book_strategy_John.md --plan SP\\John\\strategy_plan_John.json` (it writes nothing)",
             "the strategy validator"),
            ("John/tools/john_lib.py", "READ; your scripts may import it in place, running python -B; never run its "
             "selftest", "the John library: verse order, faces, refs, the 5:4 and PA zones, witness loaders and the "
             "Greek skeleton"),
            ("../greek_substrate/tools/greek_lib.py", "READ in ranges; john_lib loads it by exact path; never call its "
             "load_* functions and never run it", "the Greek substrate library: nfc, strip_accents, skeleton"),
        ] + COMMON,
    },
    "K2": {
        "attempt": "john_toolkit_review_k2_a1",
        "work": "checking, against the tools' source code, the contracts a verification toolkit states for its tools",
        "pins": [
            ("John/tools/TOOLKIT.md", "READ in ranges", "the toolkit under review"),
        ] + [("John/tools/" + t, "READ ONLY - NEVER RUN; in ranges", w) for t, w in K2_TOOLS] + [
            ("../greek_substrate/tools/greek_lib.py", "READ ONLY - NEVER RUN; in ranges", "the Greek substrate library "
             "john_lib loads by exact path: nfc, strip_accents, skeleton, collate_greek"),
            ("John/john_device_inventory.json", "READ, through scripts of yours", "the device inventory ngram7.py "
             "reads its keys from"),
            ("campaign/_cure_verification.py", "READ ONLY - NEVER RUN; in ranges", "the tool a standing rule names"),
            ("campaign/_launch_message_check.py", "READ ONLY - NEVER RUN; in ranges", "the tool a standing rule names"),
        ] + COMMON,
    },
}
MESSAGE = """RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the \
Gospel according to John, in Greek with a public-domain English translation) for a study corpus: {work}. \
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
    lm = run("campaign/_launch_message_check.py", "--book", "John", "--message", str(mfile))
    print(json.dumps({"lane": L, "attempt": spec["attempt"], "execution": N, "brief": str(brief), "brief_sha256": bsha,
                      "pins": len(spec["pins"]), "message": str(mfile), "message_sha256": sha(mfile.read_bytes()),
                      "brief_pin_check": json.loads(pc.stdout)["verdict"],
                      "launch_message_check": json.loads(lm.stdout)["verdict"],
                      "launch_message_gaps": json.loads(lm.stdout)["gaps"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
