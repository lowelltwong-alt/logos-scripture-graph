#!/usr/bin/env python3
"""Build one Revelation review-round lane's brief and launch message: L1, L1F, L2, L3, PB, PB2, FIXUP or RC.

Built 2026-12-09 by lane rev_review_tooling_r0_a1 (claude-opus-5-5, bounded build work checked by Fable under OW-42 as
amended by OW-44). The design is the one the R0 brief states from Revelation's strategy (sections 10 and 11):
  - the review unit is the writer part; the 8:5/8:6 seam divides W4 from W5, so the W4 and W5 briefs of L1, L1F, L2,
    PB, PB2 and FIXUP carry the other part's row that touches that seam as read-only context (copied by script);
  - L1 is the literary-form lens and L2 the original-language lens; both run blind on every part; LENS_MODEL holds
    the working model assignment in one constant so the BOSS can move it; L1F is the literary-form lens on Fable for
    the parts the orchestrator names hardest (OW-44 rule 6), blind to L1 and L2;
  - L3 is the conditional CROSS_BOOK lens on Opus: all ten parts (or half A, W1-W5, or half B, W6-W10) after they
    land, never told which rows L1 and L2 disputed; its findings move no seam (strategy section 8 rule 8);
  - PB is the per-part Fable BOSS (ACCEPT, ACCEPT_WITH_CORRECTIONS or FIXUP); FIXUP is the part's one writer
    re-execution (OW-40); PB2 is the BOSS's ruling on the FIXUP rows, with no FIXUP verdict; RC is the ONE blind
    Fable confirm lane for an orchestrator byte fix made after the fix-up round.
The FORM follows John's review machinery (blindness, copied-never-assembled Greek, save-as-you-go, deliverable
discipline, ruling discipline, install by receipt); no John text or fact is carried and no book-name swap ran over any
text (OW-43 rule c). The launch message is build_launch.MESSAGE, imported and formatted exactly as
build_writer_launch.py formats it; its model line is one of build_launch's FABLE_CHECK_LINE, OPUS_CHECK_LINE,
FABLE_BOSS_LINE and OPUS_LINE, chosen through LENS_MODEL and ROLE.

It refuses: a missing pin; a pin guard that is not CLEAR on the brief it would write; an unfilled placeholder; another
book's name outside a verbatim block (E-65; the cross-book evidence block is exempt for L3 only); a blindness breach
(another lane's deliverable, attempt id or OUT named where this lane may not see it); a brief or message that exists
and differs (E-41, E-44, through write_once); a second FIXUP execution on any part (OW-40: --execution > 1, or any
receipt row of that part's FIXUP attempt); a relaunch without exactly one landing row for the previous execution whose
outcome opens with a stop reason; and the lane preconditions (PB: the L1 and L2 deliverables installed by receipt, and
L1F's when L1F was launched on the part; FIXUP: the PB ruling installed with verdict FIXUP on the landed rows' digest;
PB2: the FIXUP rows and changes installed; W4/W5: the other part landed with its row on the 8:5/8:6 seam).

WRITE SITES (E-67): without --dry-run, exactly two files, both create-only through build_launch.write_once:
SP/Rev/review/BRIEF_<LANE>_<SCOPE>[_e<N>].md and SP/Rev/review/launch_message_<LANE>_<SCOPE>[_e<N>].txt, where SCOPE
is the part (W1..W10) or, for L3, ALL, A or B. It does NOT create the lane's OUT: the orchestrator creates OUT and
OUT\\work before launch, because the brief tells the lane they exist. Its child processes (_inflight_pin_guard.py,
_brief_pin_check.py, _launch_message_check.py) are read-only and run with -B. --dry-run writes nothing; --template
(dry-run only) renders another template, for the refusal tests.

Amended 2026-12-09 by lane rev_review_tooling_r1_a1 (claude-opus-5-5, bounded build work checked by Fable) for the
owner's two choices of OW-46 (pending ledger entry SP/Rev/freeze/pending_ledger/OW-46_entry.md):
  (a) the Fable check lanes L2 and L1F get only FABLE_CHECK_PINS: the part's rows, its word-study extract (made by
      make_part_extract.py from the installed original-language layer, re-made here in memory and refused unless equal),
      the seam row where the part touches 8:5/8:6, and only the files their templates' numbered steps open; the
      strategy sections, part facts and targets travel as script copies. L1 (Opus) keeps CORE + RUN_TOOLS + BINDINGS.
      L2 and L1F are refused while the layer is not installed;
  (b) the round-1 BOSS PB runs per half (PB_HALVES: A = W1-W5, B = W6-W10), never per part; one lane rules every part
      of its half (BRIEF_PBH.template.md) and is refused while any part of it lacks a required landed lens; its
      deliverable ruling_PB_<H>.json holds one section per part in the per-part schema, which split_half_ruling.py
      writes out as the per-part ruling files apply_part_ruling.py reads. PB2 stays per part.

usage: build_review_launch.py --lane L1|L1F|L2|PB2|FIXUP|RC --part W1..W10 [--execution N] [--dry-run [--template F]]
       build_review_launch.py --lane PB --half A|B [--execution N] [--dry-run [--template F]]
       build_review_launch.py --lane L3 [--half A|B] [--execution N] [--dry-run [--template F]]
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent          # SP/Rev/review once installed
BK = HERE.parent                                # SP/Rev
SP = BK.parent
sys.path.insert(0, str(BK / "phase0_lanes"))
from build_launch import (MESSAGE, write_once, sha, LEDGER, STOPS, lands, M8, worker_block,  # noqa: E402
                          OPUS_LINE, OPUS_CHECK_LINE, FABLE_CHECK_LINE, FABLE_BOSS_LINE)

# OW-43 rule c: the six names are the owner's option text; this builder never edits MESSAGE and refuses a damaged one.
if "six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew." not in MESSAGE:
    raise SystemExit("REFUSED: the OW-36 six-name list in build_launch.MESSAGE is damaged (OW-43)")

REC = HERE / "rev_review_attempt_receipts.jsonl"
SCR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r"
PARTS = ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W10"]   # literals: the recorders read them by ast
L3_SCOPES = {"ALL": ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W10"],
             "A": ["W1", "W2", "W3", "W4", "W5"], "B": ["W6", "W7", "W8", "W9", "W10"]}
PB_HALVES = {"A": ["W1", "W2", "W3", "W4", "W5"], "B": ["W6", "W7", "W8", "W9", "W10"]}   # OW-46 rule 2
LANE_TOKENS =["L1", "L1F", "L2", "L3", "PB", "PB2", "FIXUP", "RC"]
ATTEMPT_FMT = "rev_review_%s_%s_a1"             # (lane lower-case, part or L3 scope lower-case)
# OW-44 working assignment: one Opus lens (L1) and one Fable lens (L2); the BOSS may swap L1 and L2 here, nowhere else.
LENS_MODEL = {"L1": "opus", "L2": "fable", "L1F": "fable", "L3": "opus", "PB": "fable", "PB2": "fable",
              "FIXUP": "opus", "RC": "fable"}
ROLE = {"L1": "check", "L1F": "check", "L2": "check", "L3": "check", "PB": "boss", "PB2": "boss", "FIXUP": "build",
        "RC": "check"}
MODEL_LINE = {("opus", "check"): OPUS_CHECK_LINE, ("fable", "check"): FABLE_CHECK_LINE,
              ("fable", "boss"): FABLE_BOSS_LINE, ("opus", "build"): OPUS_LINE}
LINE_NAME = {OPUS_CHECK_LINE: "OPUS_CHECK_LINE", FABLE_CHECK_LINE: "FABLE_CHECK_LINE",
             FABLE_BOSS_LINE: "FABLE_BOSS_LINE", OPUS_LINE: "OPUS_LINE"}
if sorted(LENS_MODEL) != sorted(LANE_TOKENS) or sorted(ROLE) != sorted(LANE_TOKENS):
    raise SystemExit("REFUSED: LENS_MODEL and ROLE must name every lane")
if sorted([LENS_MODEL["L1"], LENS_MODEL["L2"]]) != ["fable", "opus"]:
    raise SystemExit("REFUSED: OW-44 rule 1 needs one Fable and one Opus lens among L1 and L2")
for _l in ("L1F", "PB", "PB2", "RC"):
    if LENS_MODEL[_l] != "fable":
        raise SystemExit("REFUSED: %s is a Fable lane (OW-42, OW-44); Opus never stands in for it" % _l)
for _l in LANE_TOKENS:
    if (LENS_MODEL[_l], ROLE[_l]) not in MODEL_LINE:
        raise SystemExit("REFUSED: no model line for %s on %s as %s" % (_l, LENS_MODEL[_l], ROLE[_l]))
TEMPLATE = {"L1": "BRIEF_L1.template.md", "L1F": "BRIEF_L1F.template.md", "L2": "BRIEF_L2.template.md",
            "L3": "BRIEF_L3.template.md", "PB": "BRIEF_PBH.template.md", "PB2": "BRIEF_PB.template.md",
            "FIXUP": "BRIEF_FIXUP.template.md", "RC": "BRIEF_RC.template.md"}
DELIVERABLE = {"L1": "lens_L1_%s.json", "L1F": "lens_L1F_%s.json", "L2": "lens_L2_%s.json", "L3": "lens_L3_%s.json",
               "PB": "ruling_PB_%s.json", "PB2": "ruling_PB2_%s.json", "FIXUP": "fixup_%s_rows.jsonl",
               "FIXUP_CHANGES": "fixup_%s_changes.json", "RC": "confirm_RC_%s.json"}
INSTALL_TO = {"L1": "Rev/review/landed/lens_L1_%s.json", "L1F": "Rev/review/landed/lens_L1F_%s.json",
              "L2": "Rev/review/landed/lens_L2_%s.json", "L3": "Rev/review/landed/lens_L3_%s.json",
              "PB": "Rev/review/landed/ruling_PB_%s.json", "PB2": "Rev/review/landed/ruling_PB2_%s.json",
              "FIXUP": "Rev/writer_landed/%s/%s_rows_fx1.jsonl",
              "FIXUP_CHANGES": "Rev/review/landed/fixup_%s_changes.json",
              "RC": "Rev/review/landed/confirm_RC_%s.json"}
ROWS_LANDED = "Rev/writer_landed/%s/%s_rows.jsonl"   # the orchestrator's create-only landed copy (R0 brief)
ACCEPTED = "Rev/review/accepted/%s_rows.jsonl"
BYTE_FIX_ROWS = "Rev/review/byte_fix/%s_rows_fixed.jsonl"
BYTE_FIX_RECORD = "Rev/review/byte_fix/%s_fix.json"
WRITER_BRIEF = "Rev/writer_lanes/BRIEF_%s.md"
APPLIER = "Rev/review/apply_part_ruling.py"
SEAM = {"W4": ("W5", "8:6", "first"), "W5": ("W4", "8:5", "last")}    # the one cross-part C seam the R0 brief names
SEAM_LANES = ["L1", "L1F", "L2", "PB", "PB2", "FIXUP"]
# Closed Old Testament corpora for L3's second rung, each (SP-relative exact path, use, what). EMPTY: lane R0 could not
# name them by exact path from its pinned inputs (E-19 bars a listing). The orchestrator fills this only with paths it
# has opened by exact name; every one is digest-pinned at build time and a missing one is refused.
L3_EVIDENCE = []
# PB's 150 is ASSUMED for five parts in one lane (OW-46 rule 4 re-measures the Fable cost after the first narrow lane).
BUDGET = {"L1": "45", "L1F": "45", "L2": "45", "L3": "60", "PB": "150", "PB2": "30", "FIXUP": "40", "RC": "25"}
WORK = {"L1": "checking candidate reading units (chunk rows) of one part under one lens, blind to the other lanes",
        "L1F": "checking candidate reading units (chunk rows) of one part under one lens, blind to the other lanes",
        "L2": "checking candidate reading units (chunk rows) of one part under one lens, blind to the other lanes",
        "L3": "checking candidate reading units (chunk rows) for the extent of allusions, blind to the other lanes",
        "PB": "ruling on two blind checks of candidate reading units (chunk rows) of each part of one half (five parts)",
        "PB2": "ruling on a revision of candidate reading units (chunk rows) of one part made under earlier orders",
        "FIXUP": "revising candidate reading units (chunk rows) of one part under ruled orders",
        "RC": "confirming, blind, one byte-level fix to candidate reading units (chunk rows)"}
OTHER_BOOK = re.compile(r"\b(Rom|Romans|Dan|Daniel|Ezek|Ezekiel|1Cor|1 Cor|Corinthians|Heb|Hebrews|Matt|Matthew)\b"
                        r"|\bGospel of John\b|\bJohn's Gospel\b|\bJn\b|\bFourth Gospel\b|\bJohannine\b"
                        r"|\b(Genesis|Exodus|Leviticus|Deuteronomy|Isaiah|Jeremiah|Lamentations|Zechariah|Psalms?|Galatians)\b")
VERBATIM = {"L1": ["PART_FACTS", "SEAM_CONTEXT", "TARGETS", "STRAT3", "STRAT5", "STRAT6", "STRAT8", "STRAT10", "STRAT11"],
            "L2": ["PART_FACTS", "SEAM_CONTEXT", "TARGETS", "STRAT3", "STRAT5", "STRAT6", "STRAT8", "STRAT10", "STRAT11"],
            "L3": ["TARGETS", "STRAT8", "STRAT10", "STRAT11"],
            "PB2": ["PART_FACTS", "SEAM_CONTEXT", "TARGETS", "ORDERS", "STRAT8", "STRAT10", "STRAT11"],
            "FIXUP": ["PART_FACTS", "SEAM_CONTEXT", "ORDERS", "STRAT3", "STRAT5", "STRAT6", "STRAT8"],
            "RC": ["STRAT8"]}
VERBATIM["L1F"] = VERBATIM["L1"]
# PB (per half): each part's PART_FACTS, SEAM_CONTEXT and TARGETS are verbatim blocks INSIDE {{PART_BLOCKS}}; the E-65
# scan blanks exactly those blocks and still reads every other line of PART_BLOCKS.
VERBATIM["PB"] = ["ORDERS", "STRAT8", "STRAT10", "STRAT11"]
WIT = "READ by script only; every byte test runs against this file"
CORE = [
    ("Rev/book_strategy_Rev.md", "READ §8, §10 and §11 in full (copied below) and the rest where you check a fact. "
     "BINDING", "the reconciled book strategy"),
    ("Rev/strategy_plan_Rev.json", "READ, through scripts of yours", "the machine strategy plan: parts, parents and "
     "scrutiny targets"),
    ("Rev/tools/TOOLKIT.md", "READ the sections you need; where it and a tool's code differ, the code is the contract",
     "the book facts, the hazards and the tools' contracts"),
    ("Rev/Rev_rp.txt", WIT, "the primary Greek witness, Robinson-Pierpont, one verse per line `Rev.C.V<TAB>text`"),
    ("Rev/Rev_sbl.txt", WIT, "the secondary Greek witness, SBLGNT, signs kept; it is quoted only to disclose"),
    ("Rev/Rev_web_clean.txt", WIT, "the WEB text"),
    ("Rev/pmarks_Rev.json", "READ by script", "the mark evidence: RP pilcrows with mid-verse offsets, WEB paragraph "
     "starts, SBLGNT sign sites and the RP/SBLGNT difference verses"),
    ("Rev/web_greek_offset_map.json", "READ", "the WEB/Greek crosswalk and its two zones"),
    ("Rev/verse_inventory.json", "READ", "the per-chapter WEB verse counts"),
    ("Rev/rev_device_inventory.json", "READ by script", "the device spine, its formula keys and the two attribution "
     "lines"),
    ("Rev/rev_web_departures.v1.json", "READ by script", "the places where the WEB departs from the Greek in person, "
     "number or speaker"),
    ("Rev/tools/rev_lib.py", "IMPORT from your own scripts, running python -B; never run its selftest", "the "
     "Revelation library: verse order, faces, refs, witness loaders, collation and the Greek skeleton"),
    ("../greek_substrate/tools/greek_lib.py", "READ in ranges; rev_lib loads it at import time; never call its load_* "
     "functions", "the Greek substrate library"),
    ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block "
     "names"),
    ("../ERROR_PATTERN_LEDGER.v1.md", "READ lines 3412-3434, 3974-4012 and 4132-4163 only", "the M8 ledger: OW-36 (the "
     "owner's grant), OW-42 (the Fable mesh) and OW-44 (one Fable and one Opus blind lane per check)"),
]
RUN_TOOLS = [
    ("Rev/tools/run_validator_suite.py", "RUN only on a private copy of rows in your OUT\\work (it writes "
     "`<copy>.validator_report.json` beside its input)", "the validator suite"),
    ("Rev/tools/check_tiling.py", "RUN on a private copy with `--range` (it writes nothing)", "the tiling check"),
    ("Rev/tools/citation_sweep.py", "RUN on a private copy (it prints JSON and writes nothing)", "the citation sweep"),
    ("Rev/tools/check_marks.py", "RUN on a private copy (it writes nothing)", "the mark checker"),
    ("Rev/tools/sweep.py", "RUN for byte, accent-stripped and skeleton searches (it writes nothing)", "the witness "
     "search tool"),
    ("Rev/writer_lanes/_validate_writer_part_rev.py", "RUN on a private copy holding only one part's rows, with "
     "`--part` (it writes nothing)", "the writer-part validator"),
]
BINDINGS = [
    ("Rev/phase0_landed/T1B/t1_ruling_t1b.json", "READ, through scripts of yours, the key `writer_brief_rules` only",
     "the T1B ruling: rules binding on every row"),
    ("Rev/phase0_landed/T3B/t3_ruling_t3b.json", "READ, through scripts of yours, the key `writer_brief_bindings` only",
     "the T3B ruling: bindings on every row"),
    ("Rev/phase0_landed/FXB/fx_ruling_fxb.json", "READ, through scripts of yours, the key `writer_brief_bindings` only",
     "the FXB ruling: bindings on every row"),
]
COPY = "COPY to OUT\\work and run tools only on the copy; read single rows by script"
LAYER = "Rev/lexical"                                     # the installed original-language layer (OW-46 rule 1)
EXTRACT = "Rev/review/extracts/%s_word_study.v1.jsonl"   # made create-only by make_part_extract.py, before the build
_C = {r: (r, u, w) for r, u, w in CORE}
_RP, _WEB = _C["Rev/Rev_rp.txt"], _C["Rev/Rev_web_clean.txt"]
_LIB = _C["Rev/tools/rev_lib.py"]
_GLIB = ("../greek_substrate/tools/greek_lib.py", "Do not open it: rev_lib loads it at import time; never call its "
         "load_* functions", "the Greek substrate library")
_CONTRACT, _LEDGER = _C["campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md"], _C["../ERROR_PATTERN_LEDGER.v1.md"]
# OW-46 (a), 2026-12-09: THE EXACT PIN SET OF A FABLE CHECK LANE. Nothing else is pinned to L2 or L1F (the Opus lane L1
# keeps CORE + RUN_TOOLS + BINDINGS). Each entry: (SP-relative path, or {ROWS}, {EXTRACT} or {SEAM}, filled per part;
# use; what; the template step that opens it). {SEAM} is pinned only on W4 and W5. Every dropped pin's reason is in
# lane R1's change_record.json; the builder refuses a narrow brief that names an SP file outside this set.
FABLE_CHECK_PINS = {
    "L2": [("{ROWS}", COPY, "THE ROWS UNDER REVIEW: the part's landed rows", "every step"),
           ("{EXTRACT}", "READ, through scripts of yours: line 1 is the header (sources with sha256, verse range, "
            "counts), then the word rows of both witnesses, then the lemma rows they reach, each byte-copied from the "
            "installed layer; quote every value with the tier and source its row gives it", "your part's word-study "
            "extract, made by make_part_extract.py and re-made by the builder at this digest (OW-46)",
            "the reading order and step 7 (tiers on Greek claims)"),
           ("{SEAM}", "READ only the one row carried below; give it no finding", "the landed rows of part %s, for the "
            "8:5/8:6 seam", "step 4 (the seam in Greek, from both sides), W4 and W5 only"),
           _RP + ("steps 1, 2 and 4 (splices, witness differences, the Greek seam signal)",),
           _C["Rev/Rev_sbl.txt"] + ("steps 1 and 2 (disclosed readings, the SBLGNT difference test)",),
           _WEB + ("step 6 (the WEB wording disclosed at a departure)",),
           _C["Rev/pmarks_Rev.json"] + ("steps 2 and 5 (sign verses, marks in both directions)",),
           _C["Rev/web_greek_offset_map.json"] + ("step 3 (the WEB face at offset zero, 12:18 and 13:1)",),
           _C["Rev/rev_web_departures.v1.json"] + ("step 6 (the versional face)",),
           _LIB + ("step 2 (both skeletons computed with rev_lib); GOVERNANCE names it the one import",),
           _GLIB + ("step 2: rev_lib loads it at import time",),
           _CONTRACT + ("the {{EFFICIENCY}} block names it",),
           _LEDGER + ("the attempt line names the grant at lines 3412-3434; the launch message's model line",)],
    "L1F": [("{ROWS}", COPY, "THE ROWS UNDER REVIEW: the part's landed rows", "every step"),
            ("{EXTRACT}", "READ, through scripts of yours: line 1 is the header (sources with sha256, verse range, "
             "counts), then the word rows of both witnesses, then the lemma rows they reach, each byte-copied from the "
             "installed layer; quote every value with the tier and source its row gives it", "your part's word-study "
             "extract, made by make_part_extract.py and re-made by the builder at this digest (OW-46)",
             "the reading order; steps 1, 2 and 7 where a form claim rests on a Greek word"),
            ("{SEAM}", "READ only the one row carried below; give it no finding", "the landed rows of part %s, for the "
             "8:5/8:6 seam", "step 1 (the seam from both sides), W4 and W5 only"),
            _RP + ("steps 1 and 2 (onset formulas and devices against the RP bytes)",),
            _WEB + ("steps 3 and 7 (speech extent; every WEB quotation sliced verbatim)",),
            _C["Rev/rev_device_inventory.json"] + ("the reading order (the device spine) and steps 1 and 2 (C1 onset "
                                                    "list, named devices)",),
            _LIB + ("steps 1, 2 and 7 work by script on the witness bytes; GOVERNANCE names it the one import",),
            _GLIB + ("rev_lib loads it at import time",),
            _CONTRACT + ("the {{EFFICIENCY}} block names it",),
            _LEDGER + ("the attempt line names the grant at lines 3412-3434; the launch message's model line",)]}
NARROW_NAMED = re.compile(r"SP\\[^\s`'\"|()<>]+\.(?:py|md|jsonl|json|txt)")
REF_RANGE = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,3})(?:-(?:(\d{1,2}):)?(\d{1,3}))?(?![\d:])")


def sub(fmt, p):
    return fmt.replace("%s", p)


def win(rel):
    return "SP\\" + rel.replace("/", "\\")


def one(seq, pred, what):
    hits = [x for x in seq if pred(x)]
    if len(hits) != 1:
        raise SystemExit("REFUSED: strategy %s matched %d lines, not 1" % (what, len(hits)))
    return hits[0]


def section_lines(strat, num):
    lines = strat.splitlines()
    a = one(range(len(lines)), lambda i: lines[i].startswith("## %s " % num), "%s heading" % num)
    b = next((i for i in range(a + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return lines[a:b]


def strategy_copies(strat, attr):
    """§3's two attribution lines, §5's series register and §6's unit_type table, sliced by the anchors
    build_writer_launch.py uses on the same file; §8, §10 and §11 whole."""
    sec3 = section_lines(strat, "§3")
    s3 = [one(sec3, lambda x, t=t: x == "- " + t, "§3 attribution line") for t in (attr["greek"], attr["english"])]
    sec5 = section_lines(strat, "§5")
    a = sec5.index(one(sec5, lambda x: x.startswith("Series register"), "§5 series register line"))
    reg = [sec5[a]]
    for x in sec5[a + 1:]:
        if x.strip() and not x.startswith("- "):
            break
        reg.append(x)
    s5 = "\n".join(reg).strip("\n")
    sec6 = section_lines(strat, "§6")
    t0 = sec6.index(one(sec6, lambda x: x.startswith("| unit_type |"), "§6 unit_type table header"))
    tab = []
    for x in sec6[t0:]:
        if not x.startswith("|"):
            break
        tab.append(x)
    if len(tab) != 16:
        raise SystemExit("REFUSED: §6's unit_type table has %d lines, not a header, a rule and 14 rows" % len(tab))
    a8 = strat.index("\n## §8 Register and hygiene\n") + 1
    b8 = strat.index("\n## §9 ", a8) + 1
    s10 = "\n".join(section_lines(strat, "§10")).rstrip("\n")
    s11 = "\n".join(section_lines(strat, "§11")).rstrip("\n")
    return {"STRAT3": "\n".join(s3), "STRAT5": s5, "STRAT6": "\n".join(tab), "STRAT8": strat[a8:b8].rstrip("\n"),
            "STRAT10": s10, "STRAT11": s11}


def verb(name, src, text):
    return ("<!-- VERBATIM BEGIN %s: copied by script from %s -->\n%s\n<!-- VERBATIM END %s -->"
            % (name, src, text, name))


def cvt(s):
    return tuple(int(n) for n in s.split(":"))


def names_part(text, part, s, e):
    if re.search(r"\b%s\b" % part, text):
        return True
    for m in REF_RANGE.finditer(text):
        a = (int(m.group(1)), int(m.group(2)))
        b = (int(m.group(3)) if m.group(3) else a[0], int(m.group(4))) if m.group(4) else a
        if a <= e and b >= s:
            return True
    return False


def receipts():
    try:
        b = REC.read_bytes()       # opened by its exact path; no existence check (E-19)
    except FileNotFoundError:
        return []
    if b"\r" in b:
        raise SystemExit("REFUSED: CR bytes in %s" % REC.name)
    return [json.loads(x) for x in b.decode("utf-8").splitlines() if x.strip()]


def installed(rel, recs):
    """The file's bytes, refused unless an install row names this exact path at this exact digest."""
    try:
        b = (SP / rel).read_bytes()
    except FileNotFoundError:
        raise SystemExit("REFUSED: %s is not installed (no file)" % rel)
    d = sha(b)
    if not any(r.get("record_kind") == "install" and r.get("installed_path") == "sp_durable/" + rel
               and r.get("output_sha256") == d for r in recs):
        raise SystemExit("REFUSED: %s has no install row at its digest %s" % (rel, d[:12]))
    return b


def rows_of(rel):
    try:
        b = (SP / rel).read_bytes()
    except FileNotFoundError:
        raise SystemExit("REFUSED: pinned input missing: %s" % rel)
    if b"\r" in b:
        raise SystemExit("REFUSED: CR bytes in %s" % rel)
    lines = [x for x in b.decode("utf-8").split("\n") if x.strip()]
    rows = [json.loads(x) for x in lines]
    ids = [r.get("decision_id") for r in rows]
    if len(set(ids)) != len(ids) or not all(ids):
        raise SystemExit("REFUSED: %s holds a missing or repeated decision_id" % rel)
    return b, lines, rows, ids


def seam_context(part, plan):
    parts = {x["id"]: x for x in plan["parts"]}
    if parts["W4"]["end"] != "8:5" or parts["W5"]["start"] != "8:6":
        raise SystemExit("REFUSED: the plan no longer divides W4 from W5 at 8:5/8:6")
    if part not in SEAM:
        return ("No neighbour rows: the only part boundary this review design hands to two parts is 8:5/8:6, between "
                "W4 and W5, and this part is neither."), []
    other, edge, which = SEAM[part]
    rel = sub(ROWS_LANDED, other)
    _, lines, rows, _ = rows_of(rel)
    i = 0 if which == "first" else len(rows) - 1
    m = re.fullmatch(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)", str(rows[i].get("span")))
    ch, v = edge.split(":")
    got = (m.group(1), m.group(2)) if (m and which == "first") else (m.group(3), m.group(4)) if m else None
    if got != (ch, v):
        raise SystemExit("REFUSED: no %s row %s at %s: its %s row spans %s" % (other, "opens" if which == "first" else
                         "closes", edge, which, rows[i].get("span")))
    line = lines[i]
    text = ("The 8:5/8:6 parent seam divides part W4 from part W5, so this brief carries the %s row that touches it as "
            "READ-ONLY context: line %d of `%s` (line sha256 `%s`), copied by script. Weigh it for the both-sides "
            "test of this part's edge at 8:5/8:6. Give it no finding of its own: it is reviewed in its own part.\n\n"
            "```json\n%s\n```" % (other, i + 1, win(rel), sha(line.encode("utf-8")), line))
    return text, [{"part": other, "row_id": rows[i].get("decision_id"), "line": i + 1,
                   "line_sha256": sha(line.encode("utf-8")), "file": rel}]


def part_facts(pid, parts, parents):
    p = parts[pid]
    facts = ["Part %s: WEB %s-%s, %d verses." % (pid, p["start"], p["end"], p["verses"]), "Parents (id, span on "
             "the WEB face, title):"]
    for qid in p["parents"]:
        q = parents[qid]
        facts.append("- %s: %s-%s, %d verses. Title: %s" % (qid, q["start"], q["end"], q["verses"], q["title"]))
    facts.append("Internal parent seams (no row straddles one): %s." % ("; ".join(p["internal_parent_seams"]) or
                                                                       "none"))
    return "\n".join(facts)


def targets_text(sel):
    return ("\n\n".join("**%s** (%s; disposition copied whole from strategy_plan_Rev.json): %s"
                        % (t["target"], t.get("section", "§7"), t["disposition"]) for t in sel)
            or "No scrutiny target of strategy_plan_Rev.json names this part: `target_answers` is `[]`.")


def word_study_extract(lane, part):
    """OW-46 (a): the part's extract, refused unless the installed layer re-makes exactly its bytes."""
    sys.path.insert(0, str(HERE))
    import make_part_extract as mpe
    try:
        want = mpe.extract_bytes(part, BK / "lexical", BK / "strategy_plan_Rev.json")
    except mpe.Refused as x:
        raise SystemExit("REFUSED: %s needs the installed original-language layer %s (OW-46): %s" % (lane, win(LAYER), x))
    rel = sub(EXTRACT, part)
    try:   # opened by its exact path; no existence check (E-19)
        have = (SP / rel).read_bytes()
    except FileNotFoundError:
        raise SystemExit("REFUSED: %s has no word-study extract %s: run make_part_extract.py --part %s on it first"
                         % (lane, win(rel), part))
    if have != want:
        raise SystemExit("REFUSED: %s is at %s, not the extract the installed layer gives now (%s)"
                         % (win(rel), sha(have)[:12], sha(want)[:12]))
    return rel, have


def narrow_pins(lane, rows_rel, seam_rows, xrel):
    out = []
    for rel, use, what, _step in FABLE_CHECK_PINS[lane]:
        if rel == "{ROWS}":
            out.append((rows_rel, use, what))
        elif rel == "{EXTRACT}":
            out.append((xrel, use, what))
        elif rel == "{SEAM}":
            if seam_rows:
                out.append((seam_rows[0]["file"], use, what % seam_rows[0]["part"]))
        else:
            out.append((rel, use, what))
    return out


def finding_ids(b, rel):
    try:
        d = json.loads(b.decode("utf-8"))
        ids = [f["id"] for f in d["findings"]]
    except (ValueError, KeyError, TypeError):
        raise SystemExit("REFUSED: %s is not a lens deliverable with a findings list" % rel)
    if len(set(ids)) != len(ids):
        raise SystemExit("REFUSED: %s repeats a finding id" % rel)
    return ids


def forbidden(lane, scope):
    """Names this lane's brief must not carry: other lanes' attempt ids, deliverables, installed copies and OUTs."""
    allow = {(lane, scope)}
    if lane == "PB":           # per half (OW-46): the lens outputs of exactly the half's parts
        allow |= {(ln, p) for p in PB_HALVES[scope] for ln in ("L1", "L1F", "L2")}
    if lane == "PB2":
        allow |= {("L1", scope), ("L1F", scope), ("L2", scope)}
    if lane == "PB2":
        allow |= {("PB", scope), ("FIXUP", scope), ("FIXUP_CHANGES", scope)}
    if lane == "FIXUP":
        allow |= {("PB", scope), ("FIXUP_CHANGES", scope)}
    names = []
    for ln in LANE_TOKENS + ["FIXUP_CHANGES"]:
        for q in PARTS + list(L3_SCOPES):
            if (ln, q) in allow:
                continue
            names += [sub(DELIVERABLE[ln], q), INSTALL_TO[ln].replace("%s", q).rsplit("/", 1)[1]]
            if ln != "FIXUP_CHANGES":
                names += [ATTEMPT_FMT % (ln.lower(), q.lower()), "lane_%s_%s" % (ln, q)]
    names += ["CYCLE_STATE", "launch_message_", REC.name]
    if lane != "RC":
        names += ["byte_fix", "review\\accepted", "review/accepted"]
    return sorted(set(names))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lane", required=True, choices=LANE_TOKENS)
    ap.add_argument("--part", choices=PARTS)
    ap.add_argument("--half", choices=["A", "B"])
    ap.add_argument("--execution", type=int, default=1)
    ap.add_argument("--dry-run", action="store_true", help="render in memory and report; writes nothing")
    ap.add_argument("--template", help="(dry-run only) render from this template file")
    a = ap.parse_args()
    lane, N = a.lane, a.execution
    if a.template and not a.dry_run:
        raise SystemExit("REFUSED: --template is for --dry-run only")
    if lane == "L3":
        if a.part:
            raise SystemExit("REFUSED: L3 takes --half A|B or no scope flag (all ten parts), never --part")
        scope = a.half or "ALL"
    elif lane == "PB":
        if a.part:
            raise SystemExit("REFUSED: PB takes --half A|B, never --part: the round-1 BOSS rules W1-W5 and W6-W10 in "
                             "two batches (OW-46); PB2 stays per part")
        if not a.half:
            raise SystemExit("REFUSED: PB takes --half A|B (OW-46: half A is W1-W5, half B is W6-W10)")
        scope = a.half
    else:
        if a.half or not a.part:
            raise SystemExit("REFUSED: %s takes --part W1..W10 and no --half" % lane)
        scope = a.part
    if N < 1:
        raise SystemExit("REFUSED: --execution must be >= 1")
    if lane == "FIXUP" and N > 1:
        raise SystemExit("REFUSED: OW-40 allows one FIXUP execution per part; --execution %d is a second" % N)
    attempt = ATTEMPT_FMT % (lane.lower(), scope.lower())
    tag = "" if N == 1 else "_e%d" % N
    out = Path(SCR) / ("lane_%s_%s%s" % (lane, scope, tag))
    recs = receipts()
    if lane == "FIXUP" and any(attempt in (r.get("attempt_id"), r.get("execution_of"),
                                           str(r.get("execution_id") or "").split("#")[0],
                                           str(r.get("amends_execution_id") or "").split("#")[0]) for r in recs):
        raise SystemExit("REFUSED: %s already has a receipt row; OW-40 allows one FIXUP execution per part" % attempt)
    plan = json.loads((BK / "strategy_plan_Rev.json").read_text(encoding="utf-8"))
    strat = (BK / "book_strategy_Rev.md").read_text(encoding="utf-8")
    dinv = json.loads((BK / "rev_device_inventory.json").read_text(encoding="utf-8"))
    copies = strategy_copies(strat, dinv["attribution"])
    parts = {x["id"]: x for x in plan["parts"]}
    parents = {x["id"]: x for x in plan["parents"]}
    fills, pins, extra = {}, [], {}
    src = win("Rev/book_strategy_Rev.md")
    for k, v in copies.items():
        fills[k] = verb(k, src, v)
    seam_text, seam_rows = seam_context(scope if lane not in ("L3", "PB") else "ALL", plan)
    inner = []         # verbatim blocks inside a non-verbatim fill (PB's PART_BLOCKS), blanked for the E-65 scan only
    # ---- the rows and the lane's own inputs ----
    if lane == "L3":
        scope_parts = L3_SCOPES[scope]
        table, total = ["| part | rows file | sha256 | rows |", "|---|---|---|---|"], 0
        for p in scope_parts:
            rel = sub(ROWS_LANDED, p)
            b, _, rows, _ = rows_of(rel)
            total += len(b)
            pins.append((rel, COPY, "the landed rows of part %s" % p))
            table.append("| %s | `%s` | `%s` | %d |" % (p, win(rel), sha(b), len(rows)))
        fills["ROWS_TABLE"] = "\n".join(table)
        fills["SCOPE_LINE"] = ("all ten parts, W1-W10" if scope == "ALL" else "half %s, parts %s-%s"
                               % (scope, scope_parts[0], scope_parts[-1]))
        extra["l3_rows_total_bytes"] = total
        if L3_EVIDENCE:
            xt = ["| input | sha256 |", "|---|---|"]
            xu = ["", "How you may use each cross-book input:", ""]
            for rel, use, what in L3_EVIDENCE:
                try:
                    d = sha((SP / rel).resolve().read_bytes())
                except FileNotFoundError:
                    raise SystemExit("REFUSED: L3 evidence pin missing: %s" % rel)
                xt.append("| `%s` | `%s` |" % (win(rel), d))
                xu.append("- `%s`: %s. %s." % (win(rel), use, what[0].upper() + what[1:]))
            xbook = ("These closed Old Testament corpora of the campaign are pinned to you by exact path, so you reach "
                     "the second rung (strategy §11): division points in the source passages.\n\n" + "\n".join(xt + xu))
            fills["RUNG"] = "second"
        else:
            xbook = ("No closed Old Testament corpus is pinned to this lane: the build lane could not name those files "
                     "by exact path, and E-19 bars a listing. Under strategy §11 you therefore read the same two "
                     "witnesses as the other lenses, reach only the first rung, are recorded as throughput, and never "
                     "break a tie. Name no Old Testament file and open none.")
            fills["RUNG"] = "first"
        fills["XBOOK"] = "<!-- XBOOK-EVIDENCE BEGIN -->\n%s\n<!-- XBOOK-EVIDENCE END -->" % xbook
        sel = plan["scrutiny_targets"]
        rows_rel = None
    elif lane == "PB":
        hparts, lens_of = PB_HALVES[scope], {}
        for hp in hparts:     # OW-46 rule 2: no half is ruled while any of its parts lacks a required landed lens
            lens = ["L1", "L2"]
            if any(r.get("record_kind") == "launch" and r.get("attempt_id") == ATTEMPT_FMT % ("l1f", hp.lower())
                   for r in recs):
                lens.insert(1, "L1F")
            for ln in lens:
                try:
                    installed(sub(INSTALL_TO[ln], hp), recs)
                except SystemExit as x:
                    raise SystemExit("REFUSED: half %s cannot be ruled: part %s lacks its landed lens %s (%s)"
                                     % (scope, hp, ln, x))
            lens_of[hp] = lens
        blocks, sel, half_seams = [], [], []
        for hp in hparts:
            rel = sub(ROWS_LANDED, hp)
            b, _, rows, ids = rows_of(rel)
            pins.append((rel, COPY, "THE ROWS UNDER RULING, part %s: the part's landed rows" % hp))
            st, sr = seam_context(hp, plan)
            half_seams += sr
            s, e = cvt(parts[hp]["start"]), cvt(parts[hp]["end"])
            psel = [t for t in plan["scrutiny_targets"] if names_part(t["target"] + " " + t["disposition"], hp, s, e)]
            sel += [t for t in psel if t not in sel]
            lines, ids_txt = ["| lane | model | deliverable | sha256 | findings |", "|---|---|---|---|---|"], []
            for ln in lens_of[hp]:
                lrel = sub(INSTALL_TO[ln], hp)
                lb = installed(lrel, recs)
                fids = finding_ids(lb, lrel)
                lines.append("| %s | %s | `%s` | `%s` | %d |" % (ln, LENS_MODEL[ln], win(lrel), sha(lb), len(fids)))
                ids_txt.append("- %s: %s" % (ln, ", ".join(fids) if fids else "no findings"))
                pins.append((lrel, "READ whole", "lens %s's deliverable on part %s, installed by receipt" % (ln, hp)))
            vb = [verb("PART_FACTS_%s" % hp, win("Rev/strategy_plan_Rev.json"), part_facts(hp, parts, parents)),
                  verb("SEAM_CONTEXT_%s" % hp, win(sr[0]["file"]) if sr else "the R0 design", st),
                  verb("TARGETS_%s" % hp, win("Rev/strategy_plan_Rev.json"), targets_text(psel))]
            inner += vb
            blocks.append("### Part %s\n\nThe rows are `%s` at `%s`: %d rows of part %s, `%s`.\n\n%s\n\n%s\n\n"
                          "#### Questions you are given on part %s, and must answer\n\n%s\n\n"
                          "#### The lens deliverables you rule on, part %s\n\n%s"
                          % (hp, win(rel), sha(b), len(rows), hp, "`, `".join(ids), vb[0], vb[1], hp, vb[2], hp,
                             "\n".join(lines + [""] + ids_txt)))
        fills.update({"PART_BLOCKS": "\n\n".join(blocks), "HALF_PARTS": "-".join([hparts[0], hparts[-1]]),
                      "HALF_PARTS_JSON": json.dumps(hparts),
                      "ORDERS": verb("ORDERS", "the R0 design", "None: this is round 1."),
                      "ROUND": ("Round 1, batched (OW-46): the rows of each part are the writer's landed rows. FIXUP "
                                "is available on each part: no fix-up has run on any of them. It is the part's only "
                                "fix-up execution (OW-40), so after it that part returns to a BOSS in round 2 (lane "
                                "PB2, per part), where FIXUP is not available."),
                      "VERDICTS": "ACCEPT | ACCEPT_WITH_CORRECTIONS | FIXUP"})
        pins.append((APPLIER, "RUN only as `--part <a part of this half> --ruling <that part's section saved alone as "
                     "a draft> --digest-only` (it writes nothing and prints the corrected rows' sha256)",
                     "the ruling applier"))
        extra.update({"half_parts": hparts, "lens_inputs": lens_of, "seam_rows_carried": half_seams})
        rows_rel = None
    else:
        p = parts[scope]
        s, e = cvt(p["start"]), cvt(p["end"])
        fills["PART_FACTS"] = verb("PART_FACTS", win("Rev/strategy_plan_Rev.json"), part_facts(scope, parts, parents))
        fills["RANGE"] = "Rev.%d.%d-Rev.%d.%d" % (s + e)
        sel = [t for t in plan["scrutiny_targets"] if names_part(t["target"] + " " + t["disposition"], scope, s, e)]
        rows_rel = sub(ROWS_LANDED, scope)
        if lane == "RC":
            rows_rel = sub(ACCEPTED, scope)
            for rel, what in ((rows_rel, "BEFORE: the accepted rows the orchestrator's byte fix started from"),
                              (sub(BYTE_FIX_ROWS, scope), "AFTER: the rows the orchestrator's byte fix produced"),
                              (sub(BYTE_FIX_RECORD, scope), "the orchestrator's record of the fix: each changed row, "
                               "field, old and new value, and the byte fact it claims")):
                pins.append((rel, COPY if rel.endswith(".jsonl") else "READ whole", what))
            fills["AFTER_PATH"] = win(sub(BYTE_FIX_ROWS, scope))
            fills["FIXREC_PATH"] = win(sub(BYTE_FIX_RECORD, scope))
        elif lane == "PB2":
            rows_rel = sub(INSTALL_TO["FIXUP"], scope)
            installed(rows_rel, recs)
            installed(sub(INSTALL_TO["FIXUP_CHANGES"], scope), recs)
            pins.append((rows_rel, COPY, "THE ROWS UNDER RULING: the part's FIXUP rows, installed by receipt"))
            pins.append((sub(ROWS_LANDED, scope), COPY, "the round-1 rows the FIXUP revised"))
            pins.append((sub(INSTALL_TO["FIXUP_CHANGES"], scope), "READ whole", "the FIXUP author's changes record"))
        else:
            pins.append((rows_rel, COPY, "THE ROWS YOU REVISE: the part's landed rows" if lane == "FIXUP" else
                         "THE ROWS UNDER REVIEW: the part's landed rows"))
        if lane in SEAM_LANES and seam_rows:
            pins.append((seam_rows[0]["file"], "READ only the one row carried below; give it no finding",
                         "the landed rows of part %s, for the 8:5/8:6 seam" % seam_rows[0]["part"]))
        b, _, rows, ids = rows_of(rows_rel)
        fills.update({"ROWS_PATH": win(rows_rel), "ROWS_SHA": sha(b), "ROWS_N": str(len(rows)),
                      "ROW_IDS": "`, `".join(ids)})
        fills["SEAM_CONTEXT"] = verb("SEAM_CONTEXT", win(seam_rows[0]["file"]) if seam_rows else "the R0 design",
                                     seam_text)
        if lane in FABLE_CHECK_PINS:      # OW-46 (a): the table is the whole pin set of a Fable check lane
            xrel, xb = word_study_extract(lane, scope)
            pins = narrow_pins(lane, rows_rel, seam_rows, xrel)
            fills.update({"EXTRACT_PATH": win(xrel), "EXTRACT_SHA": sha(xb)})
            extra["extract"] = {"path": xrel, "sha256": sha(xb), "bytes": len(xb)}
        if lane in ("PB", "PB2", "FIXUP"):
            rul = sub(INSTALL_TO["PB"], scope)
            if lane in ("PB2", "FIXUP"):
                rb = installed(rul, recs)
                r = json.loads(rb.decode("utf-8"))
                if r.get("verdict") != "FIXUP" or not r.get("fixup_orders"):
                    raise SystemExit("REFUSED: %s's verdict is %r, not FIXUP with orders" % (rul, r.get("verdict")))
                lb = (SP / sub(ROWS_LANDED, scope)).read_bytes()
                if (r.get("rows_file") or {}).get("sha256") != sha(lb):
                    raise SystemExit("REFUSED: %s ruled on other rows than the landed %s rows" % (rul, scope))
                orders = json.dumps(r["fixup_orders"], ensure_ascii=False, indent=1)
                fills["ORDERS"] = verb("ORDERS", win(rul), "The `fixup_orders` of `%s` (sha256 `%s`), copied whole "
                                       "by script:\n\n```json\n%s\n```" % (win(rul), sha(rb), orders))
                pins.append((rul, "READ whole", "the round-1 BOSS ruling whose FIXUP orders bind this lane"))
            else:
                fills["ORDERS"] = verb("ORDERS", "the R0 design", "None: this is round 1.")
            if lane == "FIXUP":
                pins.append((sub(WRITER_BRIEF, scope), "READ whole: your part's writer contract, binding on every "
                             "row you touch, except that its OUT, deliverable and attempt lines are replaced by this "
                             "brief's", "the part's writer brief"))
            else:
                lens = ["L1", "L2"]
                if any(r.get("record_kind") == "launch" and r.get("attempt_id") == ATTEMPT_FMT % ("l1f", scope.lower())
                       for r in recs):
                    lens.insert(1, "L1F")
                lines = ["| lane | model | deliverable | sha256 | findings |", "|---|---|---|---|---|"]
                ids_txt = []
                for ln in lens:
                    rel = sub(INSTALL_TO[ln], scope)
                    lb = installed(rel, recs)
                    fids = finding_ids(lb, rel)
                    lines.append("| %s | %s | `%s` | `%s` | %d |" % (ln, LENS_MODEL[ln], win(rel), sha(lb), len(fids)))
                    ids_txt.append("- %s: %s" % (ln, ", ".join(fids) if fids else "no findings"))
                    pins.append((rel, "READ whole", "lens %s's deliverable on this part, installed by receipt" % ln))
                fills["LENS_INPUTS"] = "\n".join(lines + [""] + ids_txt)
                extra["lens_inputs"] = lens
                pins.append((APPLIER, "RUN only as `--part %s --ruling <your draft> --digest-only` (it writes "
                             "nothing and prints the corrected rows' sha256)" % scope, "the ruling applier"))
                if lane == "PB":
                    fills["ROUND"] = ("Round 1. The rows are the writer's landed rows. FIXUP is available: no fix-up has "
                                      "run on this part. It is the part's only fix-up execution (OW-40), so after it "
                                      "the part returns to you in round 2 (lane PB2), where FIXUP is not available.")
                    fills["VERDICTS"] = "ACCEPT | ACCEPT_WITH_CORRECTIONS | FIXUP"
                else:
                    fills["ROUND"] = ("Round 2. The rows are the part's FIXUP rows: the writer re-execution's output "
                                      "under your round-1 orders, quoted below. FIXUP is not available (OW-40: one "
                                      "fix-up round, and this part has used it). A byte error you cannot correct "
                                      "exactly goes to `for_fable_end_review`, for an orchestrator byte fix "
                                      "confirmed by ONE blind Fable lane (RC).")
                    fills["VERDICTS"] = "ACCEPT | ACCEPT_WITH_CORRECTIONS"
    if lane in FABLE_CHECK_PINS:
        pass              # OW-46 (a): FABLE_CHECK_PINS is the whole set; nothing of CORE, RUN_TOOLS or BINDINGS is added
    elif lane != "RC":
        pins += CORE + RUN_TOOLS + (BINDINGS if lane != "L3" else [])
    else:
        pins += CORE + RUN_TOOLS
    if len({r for r, _, _ in pins}) != len(pins):
        raise SystemExit("REFUSED: a pin is listed twice")
    fills["TARGETS"] = verb("TARGETS", win("Rev/strategy_plan_Rev.json"), targets_text(sel))
    rows_t, uses, missing = ["| input | sha256 |", "|---|---|"], ["", "How you may use each input:", ""], []
    for rel, use, what in pins:
        try:   # opened by its exact path; no existence check (E-19)
            d = sha((SP / rel).resolve().read_bytes())
        except FileNotFoundError:
            missing.append(rel)
            d = "MISSING"
        rows_t.append("| `%s` | `%s` |" % (win(rel), d))
        uses.append("- `%s`: %s. %s." % (win(rel), use, what[0].upper() + what[1:]))
    if missing and not a.dry_run:
        raise SystemExit("REFUSED: pinned inputs missing: %s" % ", ".join(missing))
    model = LENS_MODEL[lane]
    line = MODEL_LINE[(model, ROLE[lane])]
    eff = worker_block(M8)
    role_txt = {"check": "a blind CHECKER; a Fable BOSS rules on your findings" + (
                    "; OW-44 (ledger lines 4132-4163) amends the sentence of strategy §11 that the check lanes are "
                    "Fable lanes to one Fable and one Opus lane per check, so a check lane on claude-opus-5-5 is "
                    "not by itself a finding against this brief" if model == "opus" else ""),
                "boss": "the BOSS: you rule, and the orchestrator applies and byte-verifies",
                "build": "bounded build work (a writer re-execution), checked by Fable"}[ROLE[lane]]
    fills.update({"SP": str(SP), "M8": str(M8), "OUT": str(out), "PINS": "\n".join(rows_t + uses),
                  "ATTEMPT": attempt, "EXECUTION": attempt + "#e1", "LANE": lane, "PART": scope,
                  "DELIVERABLE": sub(DELIVERABLE[lane], scope), "BUDGET": BUDGET[lane],
                  "MODEL_SENTENCE": "You run on %s as %s; the model line of your launch message governs." % (
                      {"opus": "claude-opus-5-5", "fable": "Fable"}[model], role_txt),
                  "EFFICIENCY": eff + "EFFICIENCY-OUT: %s\n" % out})
    if lane == "FIXUP":
        fills["CHANGES"] = sub(DELIVERABLE["FIXUP_CHANGES"], scope)
    tpl = Path(a.template or (HERE / TEMPLATE[lane])).read_text(encoding="utf-8")
    verbatim = ["{{%s}}" % k for k in VERBATIM[lane]]
    body = tpl
    for k, v in fills.items():
        if "{{%s}}" % k not in verbatim and k != "XBOOK":
            body = body.replace("{{%s}}" % k, v)
    scan = body
    for k in verbatim:
        if scan.count(k) != 1:
            raise SystemExit("REFUSED: the template must carry %s exactly once" % k)
        scan = scan.replace(k, " ")
    if lane == "L3":
        if scan.count("{{XBOOK}}") != 1:
            raise SystemExit("REFUSED: the L3 template must carry {{XBOOK}} exactly once")
        scan = scan.replace("{{XBOOK}}", " ")
    for v in inner:
        if scan.count(v) != 1:
            raise SystemExit("REFUSED: a part block's verbatim copy is not in the brief exactly once")
        scan = scan.replace(v, " ")
    if lane in FABLE_CHECK_PINS:      # OW-46 (a): a narrow brief names no SP file outside its own pins
        loose = sorted(set(NARROW_NAMED.findall(scan)) - {win(r) for r, _, _ in pins})
        if loose:
            raise SystemExit("REFUSED: the %s brief names %s outside its PINNED INPUTS (OW-46: a Fable check lane gets "
                             "only its pins)" % (lane, loose))
    hit = OTHER_BOOK.search(scan)
    if hit:
        raise SystemExit("REFUSED: the brief names another book outside a verbatim block, %r (E-65)" % hit.group(0))
    if "XBOOK-EVIDENCE" in scan:
        raise SystemExit("REFUSED: a cross-book evidence block is L3's alone")
    e1 = "execution `%s#e1`." % attempt
    if scan.count(e1) != 1 or scan.count("#e1") != 1:
        raise SystemExit("REFUSED: the brief must name %s#e1 exactly once" % attempt)
    for k in verbatim + (["{{XBOOK}}"] if lane == "L3" else []):
        body = body.replace(k, fills[k[2:-2]])
    if "{{" in body:
        raise SystemExit("REFUSED: an unfilled placeholder remains: %s" % sorted(set(re.findall(r"\{\{\w+\}\}", body))))
    bad = [x for x in forbidden(lane, scope)
           if re.search(re.escape(x) + ("" if x.endswith("_") else r"(?![A-Za-z0-9])"), body, re.I)]
    if bad:
        raise SystemExit("REFUSED: the brief carries %s (blindness)" % bad)
    if N > 1:
        prev = "%s#e%d" % (attempt, N - 1)
        land = [r for r in recs if lands(r) and prev in (r.get("execution_id"), r.get("amends_execution_id"))]
        why = [v for k, v in STOPS.items() if len(land) == 1 and str(land[0].get("outcome") or "").startswith(k + " ")]
        if len(why) != 1:
            raise SystemExit("REFUSED: %s needs exactly one landing row whose outcome opens with one of: %s"
                             % (prev, ", ".join(STOPS)))
        body = body.replace(e1, "execution `%s#e%d`. This is a relaunch: execution #e%d was %s and landed no "
                                "deliverable, so OUT starts empty and nothing of #e%d's is yours to use."
                            % (attempt, N, N - 1, why[0], N - 1))
    in_verb = sorted({m.group(0) for m in OTHER_BOOK.finditer(body)})
    report = {"lane": lane, "scope": scope, "attempt": attempt, "execution": "%s#e%d" % (attempt, N),
              "model": model, "model_line": LINE_NAME[line], "fable_launch": model == "fable",
              "ow44_hold": ("a Fable launch is held when its projected cost would take Fable weekly usage past 80% "
                            "(OW-44 rule 3)") if model == "fable" else None,
              "pins": len(pins), "pin_paths": [r for r, _, _ in pins], "missing_pins": missing,
              "seam_rows_carried": seam_rows if lane in SEAM_LANES else [],
              "targets_carried": [t["target"] for t in sel], "other_book_names_inside_verbatim_blocks": in_verb}
    report.update(extra)
    bb = body.encode("utf-8")
    brief = HERE / ("BRIEF_%s_%s%s.md" % (lane, scope, tag))
    if a.dry_run:
        report.update({"dry_run": True, "writes": "nothing", "rendered_sha256": sha(bb), "rendered_bytes": len(bb),
                       "unfilled_placeholders": body.count("{{"), "brief_would_be": brief.name})
        print(json.dumps(report, ensure_ascii=False, indent=1))
        return 0
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    run = lambda *x: subprocess.run([sys.executable, "-B", *x], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                    encoding="utf-8", env=env)
    g = run("campaign/_inflight_pin_guard.py", "--book", "Rev", "--target", "Rev/review/" + brief.name)
    try:
        gv = json.loads(g.stdout).get("verdict")
    except ValueError:
        gv = "ERROR: " + (g.stderr or g.stdout)[-200:]
    if gv != "CLEAR":
        raise SystemExit("REFUSED: the pin guard is not CLEAR on %s (%s)" % (brief.name, gv))
    write_once(brief, bb)
    bsha = sha(brief.read_bytes())
    msg = MESSAGE.format(ledger=str(LEDGER), brief=str(brief), sha=bsha, work=WORK[lane], efficiency=eff, out=str(out),
                         model_line=line)
    mfile = HERE / ("launch_message_%s_%s%s.txt" % (lane, scope, tag))
    write_once(mfile, msg.encode("utf-8"))
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "Rev", "--message", str(mfile))
    report.update({"brief": brief.name, "brief_sha256": bsha, "message": mfile.name,
                   "message_sha256": sha(mfile.read_bytes()), "lane_out_to_create": str(out),
                   "brief_pin_check": json.loads(pc.stdout)["verdict"],
                   "launch_message_check": json.loads(lm.stdout)["verdict"],
                   "launch_message_gaps": json.loads(lm.stdout)["gaps"]})
    print(json.dumps(report, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
