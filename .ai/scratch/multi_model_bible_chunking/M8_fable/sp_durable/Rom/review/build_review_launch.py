#!/usr/bin/env python3
"""Build one Romans review-round lane's brief and launch message: L1, L2, PB, PB2, FIXUP, RC, BB, TB or PBB.

R2 (2026-12-09, attempt rom_review_tooling_r2_a1, claude-opus-5-5, grader_fallback (OW-25)), under the owner's third
answer of 2026-12-09 ("Fable as 2nd lens (Recommended)", SP/Rom/owner_inputs/owner_answers_2026-12-09c.md: each part's
original-language lens L2 runs on Fable instead of Opus, a decorrelated second voice on all nine parts). What R2
changed, function by function:
  - module tables: LENS_MODEL["L2"] = "fable" (ROLE["L2"] stays "check"); MODEL_LINE gains (fable, check) ->
    FABLE_CHECK; FABLE_CHECK_LANES (L2 only), the check lanes the third answer moves, with two load checks: a lane on
    the FABLE_CHECK line outside FABLE_CHECK_LANES is refused (so L1 or RC cannot reach Fable by LENS_MODEL alone), and
    every lane FABLE_CHECK_LANES names must be a check lane on Fable; ANSWERS_C and ANSWER_TEXT_C. The rules "a BOSS
    lane is never on Opus" and "a (model, role) pair with no line is refused" are unchanged. Every other mapping stays.
  - check_role_text() (new): the check role text per lens. L1 is told that the other lens runs on claude-fable-5-2 and
    L2 that it runs on claude-opus-5-5, blind to it, so the two are decorrelated by model and by method; a lens whose
    other lens shares its model keeps the R0 wording. RC's text is unchanged.
  - main(): a FABLE_CHECK build (L2) is refused unless owner_answers_2026-12-09c.md carries ANSWER_TEXT_C (dry runs
    too); its brief pins that file (READ whole); no other lane's pins change. Its launch message replaces the one OW-25
    sentence, count-asserted exactly as for the BOSS lanes, with the FABLE_CHECK sentence, which opens "This lane runs
    on claude-fable-5-2 as a blind CHECKER (lens L2), by the owner's answer of 2026-12-09", quotes the third answer and
    cites its file with its measured digest, and states that the BOSS lanes run on claude-fable-5-2 by the first two
    answers (both cited with their digests) and every other role on claude-opus-5-5 as a recorded grader_fallback
    (OW-25). Every other byte of the OW-36 paragraph is unchanged; a model-line kind with no message line is refused.
    Budgets are unchanged.

R1 (2026-12-09, attempt rom_review_tooling_r1_a1, claude-opus-5-5, grader_fallback (OW-25)), under the owner's answer
of 2026-12-09 (second question, "Same savings", SP/Rom/owner_inputs/owner_answers_2026-12-09b.md: the per-part BOSS jobs
run in two batches on narrow inputs). What R1 changed, function by function:
  - TB, the class BOSS (Fable, boss, scope BOOK): rules once, at class level, on questions that recur across parts, never
    row by row and never on a part. Its questions file is pinned in TB_QUESTIONS (EMPTY: TB is REFUSED until it is
    filled; exactly one {"path", "sha256", "role": "questions"}). tb_questions_block() refuses an empty slot, a drift,
    and a questions file that is 0 bytes or whitespace only; main() refuses TB unless all nine lens_L1_<P>.json are
    installed by receipt, and pins only: the nine L1 files, the questions file, the strategy (sections the questions
    name), the plan and the device inventory (by script), the part validator, the writer template and this builder (in
    ranges), the grader carrier, both owner answer files, the two Greek witnesses (by script) and COMMON. No rows file.
  - PBB, the batched part BOSS (Fable, boss, --part A|B; BATCHES A = W1-W5, B = W6-W9, literals the recorders read by
    ast): main() refuses PBB unless, for every part of the batch, lens_L1_<P>.json and lens_L2_<P>.json are installed
    by receipt and ruling_TB_BOOK.json is installed by receipt. Its pins, per part: the landed rows at their landing
    digest, the two lens files, the edge rows of the neighbouring parts outside the batch (seam_context_span), the TB
    ruling, the strategy sections the batch's parents need (strategy_copies), the word-study extract, the two witnesses
    by script, plus the process files every boss brief carries (COMMON, both owner answer files) and the applier, RUN
    only with --digest-only, because the PB ruling schema's expected_rows_sha256_after needs it. No other part's rows
    and no suite member. PBB writes ONE ruling per part, ruling_PB_<P>.json, in exactly the PB ruling schema, installed
    to Rom/review/landed/ruling_PB_<P>.json, so apply_part_ruling.py, FIXUP and PB2 work unchanged.
  - Order (pb_order_check): a part already ruled by PB (an install row of a PB attempt at its ruling path) or a part
    with a PB execution in flight is refused by PBB; a part ruled by PBB, or covered by a PBB execution in flight, is
    refused by PB. PB per part is kept for a single-part re-rule only (a part no PBB execution ruled).
  - The word-study extract: make_lexical_extract.extract() runs for L2 (its part) and PBB (its batch); the result is
    written write_once to Rom/review/extracts/lex_<scope>.jsonl and pinned. --dry-run measures it in memory only.
  - LEXICAL_PINS entries carry "witness": "rp" | "sbl" | "both"; a missing or other value is refused (lexical_block).
  - PB, PB2 and PBB pin the same LEXICAL_PINS digests that each part's L2 was launched with, read from that L2's brief
    (its install row, launch row and brief digest), and refuse if LEXICAL_PINS has changed since (l2_lexical_match).
  - BB's questions file that is 0 bytes or whitespace only is refused, as TB's (questions_block, nonblank).
  - The other-book name check (E-65) is case-insensitive (OTHER_BOOK carries re.I; other_book_hit() ignores only the
    all-lowercase English word "mark"), and it names the further books Romans quotes (Samuel, Ecclesiastes and the
    abbreviations Gen, Exod, Lev, Deut, Isa, Jer, Hos, Mal, Prov, Ps, Pss, Kgs, Sam, Eccl).
  - The Fable boss line (TB, PBB, PB, PB2, BB) replaces the one OW-25 sentence, count-asserted as before, and now cites
    both owner answer files with their measured digests; every other byte of the OW-36 paragraph is unchanged.
  - forbidden() subtracts the names of the allowed (lane, scope) pairs from the forbidden set, because PBB's deliverable
    names are PB's (ruling_PB_<P>.json); every name forbidden before R1 for L1, L2, PB, PB2, FIXUP, RC and BB is still
    forbidden (the harness's forbidden-superset arm).
  - Budgets: TB 40, PBB 45.

The R0 description follows, unchanged.

Ported 2026-12-09 by lane rom_review_tooling_r0_a1 (claude-opus-5-5, grader_fallback (OW-25)) from
SP/Rev/review/build_review_launch.py (sha256 97b5bfdd29e5...). The FORM is Revelation's: blindness, Greek copied by
script and never typed, save-as-you-go, deliverable discipline, ruling discipline, install by receipt, write_once, the
refusals below and the must-fail harness. The design is Romans' own (R0 brief; strategy sections 10 and 11; the owner's
answer of 2026-12-09, "Fable boss only (Recommended)", SP/Rom/owner_inputs/owner_answers_2026-12-09.md):
  - the review unit is the writer part W1-W9 at the digest its landing row in rom_writer_attempt_receipts.jsonl records
    (refused otherwise). All eight part joins fall on plan parent seams, so every part brief of L1, L2, PB, PB2 and
    FIXUP carries, as read-only context copied by script, the neighbouring part's one row touching each outer edge
    (none before W1, none after W9);
  - L1 is the literary-form lens and L2 the original-language lens; both run blind on all nine parts on
    claude-opus-5-5. LENS_MODEL holds the model of every lane in one constant so a later owner order can move one lens;
    a lane moved to a model without a model line here is refused until its line is written. There is no Fable check
    lane and no cross-book lens: strategy section 11 names no cross-book lens, and its conditional third lane (an
    ORIGINAL_LANGUAGE_OR_VERSIONAL lane that counts only if staffed decorrelated) is not staffed, because a third
    claude-opus-5-5 lane is one correlated voice; by section 11's own words the count falls to the floor of two, and
    the original-language order is L2's;
  - L2's lexical layer reads LEXICAL_PINS, which is EMPTY here; the orchestrator fills it later by a counted,
    digest-pinned edit. While it is empty every L2 build is REFUSED ("lexical layer not pinned");
  - PB is the per-part BOSS on claude-fable-5-2 (ACCEPT, ACCEPT_WITH_CORRECTIONS or FIXUP); FIXUP is the part's one
    writer re-execution (OW-40); PB2 is the BOSS on the FIXUP rows, with no FIXUP verdict; RC is the ONE blind confirm
    lane for an orchestrator byte fix made after the fix-up round, a check, so on Opus;
  - BB (no Revelation equal) is the whole-book BOSS on claude-fable-5-2, run once before the close, on the part rows as
    they stand after every PB/PB2 ruling (and a confirmed RC byte fix), every installed ruling, combined_checks.v1.json
    and the orchestrator's questions file, pinned in BB_QUESTIONS (EMPTY here: BB is REFUSED until it is filled).
The launch message is build_launch.MESSAGE, imported and formatted exactly as ../writer_lanes/build_writer_launch.py
formats it. Its sentence MODEL_SENTENCE_OPUS is true for L1, L2, FIXUP and RC and false for PB, PB2 and BB; for those
three the builder replaces exactly that sentence (count-asserted: one occurrence in MESSAGE and one in the formatted
message) with a sentence naming claude-fable-5-2 as the BOSS by the owner's answer of 2026-12-09 and citing the
answers file with its measured digest. build_launch.py is never edited; the OW-36 block stays byte-identical.

Changed from Revelation: no L1F and no L3 (and no L3_EVIDENCE, BRIEF_L3); BB added; OW-42/OW-44 model lines and the
80%-hold report dropped (Revelation's only); nine parts and the every-edge seam context replace the one 8:5/8:6 seam;
rows are read from SP/Rom/writer/ and their digests are checked against the writer landing rows; receipts live at
SP/Rom/rom_review_attempt_receipts.jsonl; the Phase 0 bindings (T1B, T3B, FXB) are dropped (Romans has no such pinned
rulings; its strategy a2 already carries its check lanes' corrections); the suite members are read by ast from
build_writer_launch.SUITE; the E-65 pattern names the campaign's other books and the Old Testament books Romans cites.

It refuses: a missing pin; a pin guard that is not CLEAR on the brief it would write; an unfilled placeholder; another
book's name outside a verbatim block (E-65); a blindness breach (another lane's deliverable, attempt id or OUT named
where this lane may not see it); a brief or message that exists and differs (E-41, E-44, through write_once); a second
FIXUP execution on any part (OW-40: --execution > 1, or any receipt row of that part's FIXUP attempt); a relaunch
without exactly one landing row for the previous execution whose outcome opens with a stop reason; a rows file not at
its writer landing digest; a neighbour row that does not touch the part's edge; an L2 build while LEXICAL_PINS is empty
or incomplete or drifted ("lexical layer not pinned"); a BB build while BB_QUESTIONS is empty or drifted; a MESSAGE whose
OW-25 model sentence does not occur exactly once, or whose OW-36 six-name list is damaged; and the lane preconditions
(PB: the L1 and L2 deliverables installed by receipt; FIXUP: the PB ruling installed with verdict FIXUP on the landed
rows' digest; PB2: that ruling and the FIXUP rows and changes installed; RC: the accepted rows, the byte-fix rows and
the fix record present; BB: every part's final ruling installed and its accepted rows at that ruling's digest).

WRITE SITES (E-67): without --dry-run, exactly two files, both create-only through build_launch.write_once:
SP/Rom/review/BRIEF_<LANE>_<SCOPE>[_e<N>].md and SP/Rom/review/launch_message_<LANE>_<SCOPE>[_e<N>].txt, where SCOPE
is the part (W1..W9), the batch (A or B, for PBB) or, for BB and TB, BOOK; and, for L2 and PBB only (R1), a third:
SP/Rom/review/extracts/lex_<SCOPE>.jsonl (its folder created if absent), create-only through write_once (an existing
file with other bytes is REFUSED; with the same bytes it is rewritten unchanged, so no pinned digest can move, which is
why it takes no pin guard of its own). It does NOT create the lane's OUT: the orchestrator creates OUT and OUT\\work
before launch, because the brief tells the lane they exist. Its child processes (_inflight_pin_guard.py,
_brief_pin_check.py, _launch_message_check.py) are read-only and run with -B. --dry-run writes nothing; --template
(dry-run only) renders another template, for the refusal tests.

usage: build_review_launch.py --lane L1|L2|PB|PB2|FIXUP|RC --part W1..W9 [--execution N] [--dry-run [--template F]]
       build_review_launch.py --lane PBB --part A|B [--execution N] [--dry-run [--template F]]
       build_review_launch.py --lane BB|TB [--execution N] [--dry-run [--template F]]
"""
import argparse
import ast
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent          # SP/Rom/review once installed
BK = HERE.parent                                # SP/Rom
SP = BK.parent
sys.path.insert(0, str(BK / "phase0_lanes"))
from build_launch import MESSAGE, write_once, sha, LEDGER, COMMON, STOPS, lands, M8, worker_block  # noqa: E402
sys.path.insert(0, str(HERE))
import apply_part_ruling as APR  # noqa: E402  (S2) the installed supplement chain
import make_lexical_extract  # noqa: E402  (R1) the word-study extract; the module beside this file

# OW-43 rule c: the six names are the owner's option text; this builder never edits MESSAGE and refuses a damaged one.
if "six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew." not in MESSAGE:
    raise SystemExit("REFUSED: the OW-36 six-name list in build_launch.MESSAGE is damaged (OW-43)")
MODEL_SENTENCE_OPUS = "Every role runs on claude-opus-5-5, as a recorded grader_fallback (OW-25)."
if MESSAGE.count(MODEL_SENTENCE_OPUS) != 1:
    raise SystemExit("REFUSED: build_launch.MESSAGE carries the OW-25 model sentence %d times, not once"
                     % MESSAGE.count(MODEL_SENTENCE_OPUS))
ANSWERS = "Rom/owner_inputs/owner_answers_2026-12-09.md"
ANSWER_TEXT = "Fable boss only (Recommended)"
# R1: the owner's second answer of the same day; its verbatim label is checked in the file, never quoted in a brief.
ANSWERS_B = "Rom/owner_inputs/owner_answers_2026-12-09b.md"
ANSWER_TEXT_B = "Same savings as Revelation (Recommended)"
# R2: the owner's third answer of the same day (lens L2 on Fable); its verbatim label is checked in the file and quoted in
# the L2 launch line (the FABLE_CHECK sentence).
ANSWERS_C = "Rom/owner_inputs/owner_answers_2026-12-09c.md"
ANSWER_TEXT_C = "Fable as 2nd lens (Recommended)"
FABLE_MODEL = "claude-fable-5-2"

REC = BK / "rom_review_attempt_receipts.jsonl"
WREC = BK / "rom_writer_attempt_receipts.jsonl"
SCR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_r"
PARTS = ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9"]   # literals: the recorders read them by ast
BOOK_SCOPES = ["BOOK"]
# R1: the batched part BOSS's two batches (owner's answer 2026-12-09b); literals: the recorders read them by ast.
BATCHES = {"A": ["W1", "W2", "W3", "W4", "W5"], "B": ["W6", "W7", "W8", "W9"]}
LANE_TOKENS = ["L1", "L2", "PB", "PB2", "FIXUP", "RC", "BB", "TB", "PBB"]
ATTEMPT_FMT = "rom_review_%s_%s_a1"             # (lane lower-case, part, batch or BOOK lower-case)
# The owner's answer of 2026-12-09: two blind Opus lanes per check, one Fable BOSS per part and on the close; amended
# the same day (answer b): the per-part BOSS jobs run as PBB in two batches, with one class BOSS (TB).
# R2: amended a second time the same day (answer c, ANSWERS_C): lens L2 runs on Fable, a decorrelated second voice.
# A later owner order moves a lens here, and only here; a (model, role) pair with no line below is refused.
LENS_MODEL = {"L1": "opus", "L2": "fable", "PB": "fable", "PB2": "fable", "FIXUP": "opus", "RC": "opus", "BB": "fable",
              "TB": "fable", "PBB": "fable"}
ROLE = {"L1": "check", "L2": "check", "PB": "boss", "PB2": "boss", "FIXUP": "build", "RC": "check", "BB": "boss",
        "TB": "boss", "PBB": "boss"}
MODEL_LINE = {("opus", "check"): "OPUS", ("opus", "build"): "OPUS", ("fable", "boss"): "FABLE_BOSS",
              ("fable", "check"): "FABLE_CHECK"}
# R2: the check lanes the owner's third answer of 2026-12-09 moves to Fable. The FABLE_CHECK line names that answer, so a
# check lane on Fable outside this list is refused at load (a literal: the launch recorder reads it by ast, E-92).
FABLE_CHECK_LANES = ["L2"]
if sorted(LENS_MODEL) != sorted(LANE_TOKENS) or sorted(ROLE) != sorted(LANE_TOKENS):
    raise SystemExit("REFUSED: LENS_MODEL and ROLE must name every lane")
for _l in LANE_TOKENS:
    if ROLE[_l] == "boss" and LENS_MODEL[_l] != "fable":
        raise SystemExit("REFUSED: %s is a BOSS lane; the owner's answer of 2026-12-09 puts it on Fable, and Opus never "
                         "stands in for it" % _l)
    if (LENS_MODEL[_l], ROLE[_l]) not in MODEL_LINE:
        raise SystemExit("REFUSED: no model line for %s on %s as %s" % (_l, LENS_MODEL[_l], ROLE[_l]))
    if MODEL_LINE[(LENS_MODEL[_l], ROLE[_l])] == "FABLE_CHECK" and _l not in FABLE_CHECK_LANES:   # R2
        raise SystemExit("REFUSED: %s is a check lane on Fable, but the owner's answer of 2026-12-09 (third) moves only "
                         "%s to Fable (FABLE_CHECK_LANES)" % (_l, ", ".join(FABLE_CHECK_LANES)))
for _l in FABLE_CHECK_LANES:   # R2: every lane the third answer moves is a check lane on Fable
    if _l not in LENS_MODEL or (LENS_MODEL[_l], ROLE[_l]) != ("fable", "check"):
        raise SystemExit("REFUSED: FABLE_CHECK_LANES names %s, which is not a check lane on Fable" % _l)
TEMPLATE = {"L1": "BRIEF_L1.template.md", "L2": "BRIEF_L2.template.md", "PB": "BRIEF_PB.template.md",
            "PB2": "BRIEF_PB.template.md", "FIXUP": "BRIEF_FIXUP.template.md", "RC": "BRIEF_RC.template.md",
            "BB": "BRIEF_BB.template.md", "TB": "BRIEF_TB.template.md", "PBB": "BRIEF_PBB.template.md"}
# PBB's "%s" is each PART of its batch, not the batch: it writes one PB-schema ruling per part, at PB's install path.
DELIVERABLE = {"L1": "lens_L1_%s.json", "L2": "lens_L2_%s.json", "PB": "ruling_PB_%s.json", "PB2": "ruling_PB2_%s.json",
               "FIXUP": "fixup_%s_rows.jsonl", "FIXUP_CHANGES": "fixup_%s_changes.json", "RC": "confirm_RC_%s.json",
               "BB": "ruling_BB_%s.json", "TB": "ruling_TB_%s.json", "PBB": "ruling_PB_%s.json"}
INSTALL_TO = {"L1": "Rom/review/landed/lens_L1_%s.json", "L2": "Rom/review/landed/lens_L2_%s.json",
              "PB": "Rom/review/landed/ruling_PB_%s.json", "PB2": "Rom/review/landed/ruling_PB2_%s.json",
              "FIXUP": "Rom/review/landed/%s_rows_fx1.jsonl",
              "FIXUP_CHANGES": "Rom/review/landed/fixup_%s_changes.json",
              "RC": "Rom/review/landed/confirm_RC_%s.json", "BB": "Rom/review/landed/ruling_BB_%s.json",
              "TB": "Rom/review/landed/ruling_TB_%s.json", "PBB": "Rom/review/landed/ruling_PB_%s.json"}
EXTRACT = "Rom/review/extracts/lex_%s.jsonl"     # R1: the word-study extract of one scope (a part or a batch)
ROWS_LANDED = "Rom/writer/%s_rows.jsonl"        # the writer's landed part rows (digest = its landing row)
ACCEPTED = "Rom/review/accepted/%s_rows.jsonl"
BYTE_FIX_ROWS = "Rom/review/byte_fix/%s_rows_fixed.jsonl"
BYTE_FIX_RECORD = "Rom/review/byte_fix/%s_fix.json"
WRITER_BRIEF = "Rom/writer_lanes/BRIEF_%s.md"
WRITER_ATTEMPT = "rom_writer_%s_a1"
APPLIER = "Rom/review/apply_part_ruling.py"
SEAM_LANES = ["L1", "L2", "PB", "PB2", "FIXUP"]
# The lexical layer for L2 (owner's words of 2026-12-09; files staged under M8/lexical_substrate/). EMPTY in this port.
# The orchestrator fills it by a counted, digest-pinned edit, one dict per producer output:
#   {"path": "<SP-relative, e.g. ../lexical_substrate/...>", "sha256": "<64 hex>",
#    "kind": "lemma" | "parsing" | "concordance_by_lemma", "producer": "<tool and its run>", "tier": "<OW-18 word>",
#    "witness": "rp" | "sbl" | "both"}                 (R1: the witness the output was produced from; required)
# Every kind in LEXICAL_KINDS must be present; each digest is re-measured at build time and a drift is refused. Each
# output is JSON lines whose rows carry make_lexical_extract.LEX_VERSE_KEY and LEX_WITNESS_KEY (R1).
LEXICAL_PINS = [
    {
        "path": "../lexical_substrate/derived/Rom/review_products/rom_lemma.v1.jsonl",
        "sha256": "b676300538b090ae5da8efd6d3f69d8bbcc9af8dacf78ac62e4e80f36c7c5cb8",
        "kind": "lemma",
        "witness": "both",
        "producer": "the installed original-language layer tool lexical_layer.py (152665497ee2), run with --book Rom, re-keyed by verse by SP/Rom/lexical/make_review_products.py (dd4350d64ab7)",
        "tier": "REPORTED"
    },
    {
        "path": "../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl",
        "sha256": "f2319b23dd72fadc15af492c38021f7ed9ec169532072cb2a91e0980af5464a6",
        "kind": "parsing",
        "witness": "both",
        "producer": "the installed original-language layer tool lexical_layer.py (152665497ee2), run with --book Rom, re-keyed by verse by SP/Rom/lexical/make_review_products.py (dd4350d64ab7)",
        "tier": "REPORTED"
    },
    {
        "path": "../lexical_substrate/derived/Rom/review_products/rom_concordance_by_lemma.v1.jsonl",
        "sha256": "7156546104cf16e0ca492278a87356bc29852aabc9e864594b2ae61734dad28b",
        "kind": "concordance_by_lemma",
        "witness": "both",
        "producer": "the installed original-language layer tool lexical_layer.py (152665497ee2), run with --book Rom, re-keyed by verse by SP/Rom/lexical/make_review_products.py (dd4350d64ab7)",
        "tier": "INFERRED"
    }
]
LEXICAL_KINDS = ["lemma", "parsing", "concordance_by_lemma"]
TIERS = ["MEASURED", "EXTRACTED", "TRANSCRIBED", "REPORTED", "INFERRED", "ASSUMED", "UNAVAILABLE"]
# BB's pin slot. EMPTY in this port. The orchestrator writes its questions file when BB is due and fills this by a
# counted, digest-pinned edit: exactly one {"path", "sha256", "role": "questions"} and any number of
# {"path", "sha256", "role": "cycle_state", "use": "<the sections BB may read>"}.
BB_QUESTIONS = [{"path": "Rom/review/questions/bb_questions.v1.md", "sha256": "baf0733802479c508cfb6870ad9a0fbf6925e61f32d6667ac420cf8be9db6fbd", "role": "questions"}]
# R1: TB's pin slot, on the form of BB_QUESTIONS. EMPTY: TB is REFUSED until the orchestrator fills it by a counted,
# digest-pinned edit with exactly one {"path", "sha256", "role": "questions"} (no cycle_state entry).
TB_QUESTIONS = [{"path": "Rom/review/questions/tb_questions.v1.md", "sha256": "d8f8b18d2bb16375d641199c7c485001b9f2c051a9fdc4cc5160e73e86d9cba6", "role": "questions"}]
BUDGET = {"L1": "45", "L2": "50", "PB": "40", "PB2": "30", "FIXUP": "40", "RC": "25", "BB": "50", "TB": "40",
          "PBB": "45"}
WORK = {"L1": "checking candidate reading units (chunk rows) of one part under one lens, blind to the other lanes",
        "L2": "checking candidate reading units (chunk rows) of one part under one lens, blind to the other lanes",
        "PB": "ruling on two blind checks of candidate reading units (chunk rows) of one part",
        "PB2": "ruling on a revision of candidate reading units (chunk rows) of one part made under earlier orders",
        "FIXUP": "revising candidate reading units (chunk rows) of one part under ruled orders",
        "RC": "confirming, blind, one byte-level fix to candidate reading units (chunk rows)",
        "BB": "ruling on book-level questions about candidate reading units (chunk rows) after the part rulings",
        "TB": "ruling once, at class level, on questions that recur across the blind checks of candidate reading "
              "units (chunk rows)",
        "PBB": "ruling, as one batch, on two blind checks of candidate reading units (chunk rows) of several parts"}
# E-65. R1: case-insensitive (re.I), and it names the further books Romans quotes (2 Samuel, Ecclesiastes) and the
# usual abbreviations of the books it quotes. other_book_hit() ignores exactly one hit: the all-lowercase English word
# "mark", which every template uses for a witness mark; "Mark", "MARK" and every other name in any case are hits.
OTHER_BOOK = re.compile(r"\b(Rev|Revelation|Apocalypse|Dan|Daniel|Ezek|Ezekiel|1Cor|1 Cor|Corinthians|John|Johannine"
                        r"|Heb|Hebrews|Matt|Matthew|Gospel|Galatians|Genesis|Exodus|Leviticus|Deuteronomy|Isaiah"
                        r"|Jeremiah|Hosea|Joel|Habakkuk|Hab|Psalms?|Kings|Lamentations|Lam|Job|Proverbs|Malachi"
                        r"|Ephesians|Philippians|Colossians|Thessalonians|Luke|Acts|Mark|2Cor|2 Cor"
                        r"|Samuel|Ecclesiastes|Gen|Exod|Lev|Deut|Isa|Jer|Hos|Mal|Prov|Ps|Pss|Kgs|Sam|Eccl)\b", re.I)
OTHER_BOOK_ENGLISH = {"mark"}


def other_book_hit(text):
    """The first E-65 hit in text, or None; the all-lowercase English word 'mark' is not a hit."""
    for m in OTHER_BOOK.finditer(text):
        if m.group(0) not in OTHER_BOOK_ENGLISH:
            return m
    return None


VERBATIM = {"L1": ["PART_FACTS", "SEAM_CONTEXT", "TARGETS", "STRAT3", "STRAT5", "STRAT6", "STRAT8", "STRAT10", "STRAT11"],
            "L2": ["PART_FACTS", "SEAM_CONTEXT", "TARGETS", "STRAT3", "STRAT5", "STRAT6", "STRAT8", "STRAT10", "STRAT11"],
            "PB": ["PART_FACTS", "SEAM_CONTEXT", "TARGETS", "ORDERS", "STRAT5", "STRAT8", "STRAT10", "STRAT11"],
            "FIXUP": ["PART_FACTS", "SEAM_CONTEXT", "ORDERS", "STRAT3", "STRAT5", "STRAT6", "STRAT8"],
            "RC": ["STRAT8"],
            "BB": ["STRAT8", "STRAT10", "STRAT11"],
            "TB": [],
            "PBB": ["BATCH_FACTS", "SEAM_CONTEXT", "TARGETS", "STRAT5", "STRAT8", "STRAT10", "STRAT11"]}
VERBATIM["PB2"] = VERBATIM["PB"]
WIT = "READ by script only; every byte test runs against this file"
CORE = [
    ("Rom/book_strategy_Rom.md", "READ the sections copied below in full and the rest where you check a fact. BINDING",
     "the reconciled book strategy (version a2)"),
    ("Rom/strategy_plan_Rom.json", "READ, through scripts of yours", "the machine strategy plan: parents, parts, "
     "scrutiny targets, zone dispositions and the device-onset (cal_no_onset) list"),
    ("Rom/tools/TOOLKIT.md", "READ the sections you need; where it and a tool's code differ, the code is the contract",
     "the book facts, the hazards and the tools' contracts"),
    ("Rom/Rom_rp.txt", WIT, "the primary Greek witness, Robinson-Pierpont, one verse per line `Rom.C.V<TAB>text`; it "
     "prints the doxology at 14:24-26"),
    ("Rom/Rom_sbl.txt", WIT, "the secondary Greek witness, SBLGNT, signs kept, no 14:24-26; it is quoted only to "
     "disclose"),
    ("Rom/Rom_web_clean.txt", WIT, "the WEB text; its line `[v] 25 [fn]` after 16:24 is an empty marker, not a verse"),
    ("Rom/pmarks_Rom.json", "READ by script", "the mark evidence: RP pilcrows (one mid-verse, at 16:20), WEB paragraph "
     "starts, SBLGNT sign sites, the RP/SBLGNT difference verses, the doxology note and the empty-marker note"),
    ("Rom/web_greek_offset_map.json", "READ", "the WEB/Greek crosswalk: offset zero, not identity; zones 14:24-26 "
     "(absent in SBLGNT) and 16:25 (an empty WEB marker)"),
    ("Rom/verse_inventory.json", "READ", "the per-chapter WEB verse counts"),
    ("Rom/web_greek_verse_check.json", "READ", "the per-chapter WEB, RP and SBLGNT verse counts"),
    ("Rom/rom_device_inventory.json", "READ by script", "the device families, their roles and verse lists, and the two "
     "attribution lines"),
    ("Rom/tools/rom_lib.py", "IMPORT from your own scripts, running python -B; never run its selftest", "the Romans "
     "library: verse order, faces, refs, witness loaders, marks, norm_english and the Greek-run pattern"),
    ("../greek_substrate/tools/greek_lib.py", "READ in ranges; rom_lib loads it at import time; never call its load_* "
     "functions", "the Greek substrate library: nfc, skeleton, strip_accents"),
    (ANSWERS, "READ whole", "the owner's answers of 2026-12-09: two blind Opus reviewers per check and one Fable BOSS "
     "on each part and on the close"),
] + COMMON
RUN_TOOLS = [
    ("Rom/tools/run_validator_suite.py", "RUN only on a private copy of rows in your OUT\\work (it writes "
     "`<copy>.validator_report.json` beside its input)", "the validator suite"),
    ("Rom/tools/check_tiling.py", "RUN on a private copy with `--range` (it writes nothing)", "the tiling check"),
    ("Rom/writer_lanes/_validate_writer_part_rom.py", "RUN on a private copy holding only one part's rows, with "
     "`--part` and `--attempt rom_writer_<part>_a1` (it writes nothing)", "the writer-part validator (strategy §10 "
     "C1-C10, schema, tiling, seams, spliced Greek)"),
]
SUITE_RO = "READ ONLY - NEVER RUN (the suite runs it)"
COPY = "COPY to OUT\\work and run tools only on the copy; read single rows by script"
REF_RANGE = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,3})(?:-(?:(\d{1,2}):)?(\d{1,3}))?(?![\d:])")

OTHER_LENS = {"L1": "L2", "L2": "L1"}   # R2: the two blind lenses of one part


def check_role_text(lane):
    """R2: the check role text of one lens. Each lens is told the other lens's model; when the two differ they are
    decorrelated by model and by method, and when they share a model the R0 wording stands (method and read order)."""
    ids = {"opus": "claude-opus-5-5", "fable": FABLE_MODEL}
    mine = LENS_MODEL[lane]
    other = LENS_MODEL[OTHER_LENS[lane]] if lane in OTHER_LENS else mine
    me = ("a blind CHECKER, a recorded grader_fallback (OW-25)" if mine == "opus" else
          "a blind CHECKER, by the owner's answer of 2026-12-09 (\"%s\")" % ANSWER_TEXT_C)
    if other == mine:
        return ("%s; the other lane on this part is also a %s lane, blind to you, so the two are decorrelated by method "
                "and read order, not by model, and a BOSS on %s (the owner's answer of 2026-12-09) rules on your "
                "findings" % (me, ids[mine], FABLE_MODEL))
    return ("%s; the other lens on this part runs on %s, blind to you, so the two are decorrelated by model and by "
            "method, and a BOSS on %s (the owner's answer of 2026-12-09) rules on your findings"
            % (me, ids[other], FABLE_MODEL))


def suite_members():
    """build_writer_launch.SUITE, read by ast and never run: one list of suite members for both waves."""
    for n in ast.parse((BK / "writer_lanes" / "build_writer_launch.py").read_text(encoding="utf-8")).body:
        if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id == "SUITE":
            return ast.literal_eval(n.value)
    raise SystemExit("REFUSED: build_writer_launch.py no longer defines SUITE as a literal")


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


def strategy_copies(strat, attr, parents_in_scope, plan):
    """§3's two attribution lines; §5's grade paragraph, the table header and rule, the rows of the parents in scope
    and of the parent after them (its row carries the far edge's seam evidence), and the a2 seam paragraph; §6, §8,
    §10 and §11 whole."""
    sec3 = section_lines(strat, "§3")
    s3 = [one(sec3, lambda x, t=t: x == "- " + t, "§3 attribution line") for t in (attr["greek"], attr["english"])]
    sec5 = section_lines(strat, "§5")
    grade = one(sec5, lambda x: x.startswith("WEB opening words and the RP words"), "§5 grade paragraph")
    head = [one(sec5, lambda x: x.startswith("| id | span |"), "§5 table header"),
            one(sec5, lambda x: x.startswith("|---"), "§5 table rule")]
    order = [x["id"] for x in plan["parents"]]
    want = list(parents_in_scope)
    if want and order.index(want[-1]) + 1 < len(order):
        want.append(order[order.index(want[-1]) + 1])
    rows = [one(sec5, lambda x, p=p: x.startswith("| %s |" % p), "§5 row " + p) for p in want]
    a2 = one(sec5, lambda x: x.startswith("Seam evidence added in a2"), "§5 a2 paragraph")
    s5 = "\n".join([grade, ""] + head + rows + ["", a2]) if want else ""
    s6 = "\n".join(section_lines(strat, "§6")[1:]).strip("\n")
    a8 = strat.index("\n## §8 Register and hygiene\n") + 1
    b8 = strat.index("\n## §9 ", a8) + 1
    s10 = "\n".join(section_lines(strat, "§10")).rstrip("\n")
    s11 = "\n".join(section_lines(strat, "§11")).rstrip("\n")
    return {"STRAT3": "\n".join(s3), "STRAT5": s5, "STRAT6": s6, "STRAT8": strat[a8:b8].rstrip("\n"),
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


def read_jsonl(p):
    try:
        b = p.read_bytes()       # opened by its exact path; no existence check (E-19)
    except FileNotFoundError:
        return []
    if b"\r" in b:
        raise SystemExit("REFUSED: CR bytes in %s" % p.name)
    return [json.loads(x) for x in b.decode("utf-8").splitlines() if x.strip()]


def receipts():
    return read_jsonl(REC)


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


def is_installed(rel, recs):
    try:
        installed(rel, recs)
        return True
    except SystemExit:
        return False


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


def landed_rows(part):
    """The part's writer rows, refused unless exactly one landing row of its writer attempt records this digest."""
    rel = sub(ROWS_LANDED, part)
    b, lines, rows, ids = rows_of(rel)
    att = WRITER_ATTEMPT % part
    hits = [r for r in read_jsonl(WREC) if lands(r) and r.get("attempt_id") == att
            and (r.get("outputs") or {}).get("%s_rows.jsonl" % part) == sha(b)]
    if len(hits) != 1:
        raise SystemExit("REFUSED: %s is at %s, which %d landing rows of %s record (need exactly 1)"
                         % (rel, sha(b)[:12], len(hits), att))
    return b, lines, rows, ids


def span_ends(row):
    m = re.fullmatch(r"Rom\.(\d+)\.(\d+)-Rom\.(\d+)\.(\d+)", str(row.get("span")))
    if not m:
        raise SystemExit("REFUSED: row %s has no Rom.C.V-Rom.C.V span" % row.get("decision_id"))
    return (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))


def seam_context(part, plan, last):
    """The neighbouring part's one row on each outer edge of the part, copied by script, as read-only context."""
    return seam_context_span(part, part, plan, last)


def seam_context_span(first, lastp, plan, last, unit="part"):
    """The neighbouring part's one row on each outer edge of the parts first..lastp, copied by script, as read-only
    context. R1: one part (first == lastp, the R0 text byte for byte) or a PBB batch (unit "batch"), whose inner joins
    need no carried row because both sides are the batch's own rows."""
    i0, i1 = PARTS.index(first), PARTS.index(lastp)
    parts = {x["id"]: x for x in plan["parts"]}
    s, e = cvt(parts[first]["start"]), cvt(parts[lastp]["end"])
    blocks, carried = [], []
    for other, which in ((PARTS[i0 - 1] if i0 > 0 else None, "last"),
                         (PARTS[i1 + 1] if i1 + 1 < len(PARTS) else None, "first")):
        if other is None:
            continue
        part = first if which == "last" else lastp
        _, lines, rows, _ = landed_rows(other)
        i = 0 if which == "first" else len(rows) - 1
        a, b = span_ends(rows[i])
        if which == "last":
            want = (s[0], s[1] - 1) if s[1] > 1 else (s[0] - 1, last[s[0] - 1])
            ok = b == want and cvt(parts[other]["end"]) == want
            edge = "%d:%d/%d:%d" % (want + s)
        else:
            want = (e[0], e[1] + 1) if e[1] < last[e[0]] else (e[0] + 1, 1)
            ok = a == want and cvt(parts[other]["start"]) == want
            edge = "%d:%d/%d:%d" % (e + want)
        if not ok:
            raise SystemExit("REFUSED: %s's %s row spans %s and does not touch %s's edge %s"
                             % (other, which, rows[i].get("span"), part, edge))
        line = lines[i]
        rel = sub(ROWS_LANDED, other)
        blocks.append("The %s edge divides part %s from part %s, so this brief carries the %s row of %s that touches it "
                      "as READ-ONLY context: line %d of `%s` (line sha256 `%s`), copied by script. Weigh it for the "
                      "both-sides test of this %s's edge at %s. Give it no finding of its own: it is reviewed in its "
                      "own part.\n\n```json\n%s\n```" % (edge, part, other, which, other, i + 1, win(rel),
                                                         sha(line.encode("utf-8")), unit, edge, line))
        carried.append({"part": other, "edge": edge, "row_id": rows[i].get("decision_id"), "line": i + 1,
                        "line_sha256": sha(line.encode("utf-8")), "file": rel})
    if not blocks:
        return "No neighbour rows.", []
    return "\n\n".join(blocks), carried


def finding_ids(b, rel):
    try:
        d = json.loads(b.decode("utf-8"))
        ids = [f["id"] for f in d["findings"]]
    except (ValueError, KeyError, TypeError):
        raise SystemExit("REFUSED: %s is not a lens deliverable with a findings list" % rel)
    if len(set(ids)) != len(ids):
        raise SystemExit("REFUSED: %s repeats a finding id" % rel)
    return ids


def lane_names(ln, q):
    """The names one (lane, scope) pair owns: its deliverables and their installed copies, its attempt id and its OUT.
    PBB's scope is a batch and its deliverables are one PB-schema ruling per part of the batch (R1)."""
    if ln == "PBB":
        if q not in BATCHES:
            return []
        names = [sub(DELIVERABLE[ln], p) for p in BATCHES[q]]
    else:
        if q not in PARTS + BOOK_SCOPES:
            return []
        names = [sub(DELIVERABLE[ln], q), INSTALL_TO[ln].replace("%s", q).rsplit("/", 1)[1]]
    if ln != "FIXUP_CHANGES":
        names += [ATTEMPT_FMT % (ln.lower(), q.lower()), "lane_%s_%s" % (ln, q)]
    return names


def forbidden(lane, scope, cycle_ok=False):
    """Names this lane's brief must not carry: other lanes' attempt ids, deliverables, installed copies and OUTs.
    R1: a name an allowed pair owns is never forbidden (PBB's deliverables are PB's names), so the forbidden set is the
    names of the disallowed pairs less the names of the allowed ones."""
    allow = {(lane, scope)}
    if lane in ("PB", "PB2"):
        allow |= {("L1", scope), ("L2", scope)}
    if lane == "PB2":
        allow |= {("PB", scope), ("FIXUP", scope), ("FIXUP_CHANGES", scope)}
    if lane == "FIXUP":
        allow |= {("PB", scope), ("FIXUP_CHANGES", scope)}
    if lane == "BB":
        allow |= {(ln, p) for ln in ("PB", "PB2", "RC") for p in PARTS} | {("TB", "BOOK")}
    if lane == "TB":
        allow |= {("L1", p) for p in PARTS}
    if lane == "PBB":
        allow |= {(ln, p) for ln in ("L1", "L2") for p in BATCHES[scope]} | {("TB", "BOOK")}
    names, ok = [], set()
    for ln in LANE_TOKENS + ["FIXUP_CHANGES"]:
        for q in PARTS + BOOK_SCOPES + list(BATCHES):
            if (ln, q) in allow:
                ok.update(lane_names(ln, q))
            else:
                names += lane_names(ln, q)
    names = [x for x in names if x not in ok]
    names += ["launch_message_", REC.name, WREC.name]
    if not cycle_ok:
        names += ["CYCLE_STATE"]
    if lane not in ("RC", "BB"):
        names += ["byte_fix", "review\\accepted", "review/accepted"]
    return sorted(set(names))


def lexical_block():
    if not LEXICAL_PINS:
        raise SystemExit("REFUSED: lexical layer not pinned: LEXICAL_PINS is empty, so no L2 brief is built")
    kinds = set()
    for x in LEXICAL_PINS:
        if not isinstance(x, dict) or not {"path", "sha256", "kind", "producer", "tier"} <= set(x):
            raise SystemExit("REFUSED: lexical layer not pinned: an entry lacks path, sha256, kind, producer or tier")
        if x["kind"] not in LEXICAL_KINDS or x["tier"] not in TIERS:
            raise SystemExit("REFUSED: lexical layer not pinned: kind %r or tier %r is not allowed" % (x["kind"], x["tier"]))
        if x.get("witness") not in make_lexical_extract.LEX_WITNESSES:   # R1 (a)
            raise SystemExit("REFUSED: lexical layer not pinned: %s has witness %r, not one of %s"
                             % (x["path"], x.get("witness"), make_lexical_extract.LEX_WITNESSES))
        try:
            d = sha((SP / x["path"]).resolve().read_bytes())
        except FileNotFoundError:
            raise SystemExit("REFUSED: lexical layer not pinned: %s is missing" % x["path"])
        if d != x["sha256"]:
            raise SystemExit("REFUSED: lexical layer not pinned: %s is at %s, not its pin" % (x["path"], d[:12]))
        kinds.add(x["kind"])
    if sorted(kinds) != sorted(LEXICAL_KINDS):
        raise SystemExit("REFUSED: lexical layer not pinned: kinds %s lack %s"
                         % (sorted(kinds), sorted(set(LEXICAL_KINDS) - kinds)))
    t = ["| output | kind | witness | producer | producer's tier |", "|---|---|---|---|---|"]
    for x in LEXICAL_PINS:
        t.append("| `%s` | %s | %s | %s | %s |" % (win(x["path"]), x["kind"], x["witness"], x["producer"], x["tier"]))
    pins = [(x["path"], "READ by script; quote its lines with their line numbers", "the lexical layer's %s output "
             "(witness %s; tier as its producer states: %s)" % (x["kind"], x["witness"], x["tier"]))
            for x in LEXICAL_PINS]
    return "\n".join(t), pins


def nonblank(b, what):
    """R1 (c): a questions file of 0 bytes or of whitespace only asks nothing; it is refused."""
    if not b.decode("utf-8", "replace").replace("\ufeff", "").strip():
        raise SystemExit("REFUSED: %s questions not pinned: the questions file is empty or whitespace only" % what)


def extract_for(scope, plan):
    """R1: the word-study extract of a part or a batch, in memory, from the pinned products."""
    lexical_block()
    data, counts = make_lexical_extract.extract(SP, LEXICAL_PINS, plan, scope, PARTS, BATCHES)
    return sub(EXTRACT, scope), data, counts


def l2_lexical_match(part, recs):
    """R1 (b): the LEXICAL_PINS digests the part's installed L2 was launched with, read from that L2's brief, must equal
    LEXICAL_PINS now. Refused if the install row, the launch row or the brief is not found at its digest, or if any
    lexical pin was added, dropped or changed since."""
    rel = sub(INSTALL_TO["L2"], part)
    b = installed(rel, recs)
    inst = [r for r in recs if r.get("record_kind") == "install" and r.get("installed_path") == "sp_durable/" + rel
            and r.get("output_sha256") == sha(b)]
    eids = {r.get("installs_execution_id") for r in inst}
    launch = [r for r in recs if r.get("record_kind") == "launch" and r.get("execution_id") in eids]
    if len(launch) != 1 or not str(launch[0].get("brief") or "").startswith("sp_durable/"):
        raise SystemExit("REFUSED: %s's L2 has %d launch rows for its installed execution, not 1" % (part, len(launch)))
    brel = launch[0]["brief"][len("sp_durable/"):]
    try:
        bb = (SP / brel).read_bytes()
    except FileNotFoundError:
        raise SystemExit("REFUSED: %s's L2 brief %s is missing" % (part, brel))
    if sha(bb) != launch[0].get("brief_sha256"):
        raise SystemExit("REFUSED: %s's L2 brief %s is not at its launch digest" % (part, brel))
    text = bb.decode("utf-8")
    table = dict(re.findall(r"^\| `SP\\(.+?)` \| `([0-9a-f]{64})` \|$", text, re.M))
    lex_paths = re.findall(r"^\| `SP\\(.+?)` \| (?:%s) \|" % "|".join(LEXICAL_KINDS), text, re.M)
    then = sorted((p, table.get(p)) for p in lex_paths)
    now = sorted((win(x["path"])[3:], x["sha256"]) for x in LEXICAL_PINS)
    if then != now:
        raise SystemExit("REFUSED: LEXICAL_PINS has changed since the L2 of %s was launched (%s): then %s, now %s"
                         % (part, brel, [(p, (d or "")[:12]) for p, d in then], [(p, d[:12]) for p, d in now]))
    return {"part": part, "l2_brief": brel, "lexical_pins": len(now)}


def ruled_by(part, recs):
    """The attempt ids whose install rows put a ruling at the part's round-1 ruling path (PB's and PBB's)."""
    path = "sp_durable/" + sub(INSTALL_TO["PB"], part)
    return sorted({str(r.get("attempt_id")) for r in recs if r.get("record_kind") == "install"
                   and r.get("installed_path") == path})


def in_flight(attempt, recs):
    """Executions of the attempt with a launch row and no landing row."""
    launched = {r.get("execution_id") for r in recs if r.get("record_kind") == "launch" and r.get("attempt_id") == attempt}
    landed = {x for r in recs if lands(r) for x in (r.get("execution_id"), r.get("amends_execution_id")) if x}
    return sorted(launched - landed)


def batch_of(part):
    return [k for k, v in BATCHES.items() if part in v][0]


def pb_order_check(lane, parts_, recs):
    """R1: PB and PBB never both rule one part. PBB is refused on a part ruled by PB (or by an earlier PBB) or with a
    PB execution in flight; PB is refused on a part ruled by PBB or covered by a PBB execution in flight."""
    pbb_att = lambda p: ATTEMPT_FMT % ("pbb", batch_of(p).lower())  # noqa: E731
    pb_att = lambda p: ATTEMPT_FMT % ("pb", p.lower())  # noqa: E731
    for p in parts_:
        by = ruled_by(p, recs)
        if lane == "PBB":
            if by:
                raise SystemExit("REFUSED: part %s was already ruled by %s; PBB does not rule it again" % (p, by))
            if in_flight(pb_att(p), recs):
                raise SystemExit("REFUSED: part %s has a PB execution in flight (%s)" % (p, in_flight(pb_att(p), recs)))
        elif lane == "PB":
            if pbb_att(p) in by:
                raise SystemExit("REFUSED: part %s was ruled by %s (PBB); PB re-rules only a part no PBB ruled"
                                 % (p, pbb_att(p)))
            if in_flight(pbb_att(p), recs):
                raise SystemExit("REFUSED: part %s is covered by a PBB execution in flight (%s)"
                                 % (p, in_flight(pbb_att(p), recs)))


def tb_questions_block():
    """R1: TB's questions file, exactly one {"path", "sha256", "role": "questions"}, at its digest and not blank."""
    if not TB_QUESTIONS:
        raise SystemExit("REFUSED: TB questions not pinned: TB_QUESTIONS is empty, so no TB brief is built")
    if len(TB_QUESTIONS) != 1 or TB_QUESTIONS[0].get("role") != "questions":
        raise SystemExit("REFUSED: TB questions not pinned: need exactly one entry, with role questions")
    x = TB_QUESTIONS[0]
    try:
        b = (SP / x["path"]).resolve().read_bytes()
    except (FileNotFoundError, KeyError):
        raise SystemExit("REFUSED: TB questions not pinned: %s is missing" % x.get("path"))
    if sha(b) != x.get("sha256"):
        raise SystemExit("REFUSED: TB questions not pinned: %s is at %s, not its pin" % (x["path"], sha(b)[:12]))
    nonblank(b, "TB")
    return x["path"]


def questions_block():
    if not BB_QUESTIONS:
        raise SystemExit("REFUSED: BB questions not pinned: BB_QUESTIONS is empty, so no BB brief is built")
    qs = [x for x in BB_QUESTIONS if x.get("role") == "questions"]
    if len(qs) != 1 or any(x.get("role") not in ("questions", "cycle_state") for x in BB_QUESTIONS):
        raise SystemExit("REFUSED: BB questions not pinned: need exactly one questions entry, and only cycle_state else")
    pins = []
    for x in BB_QUESTIONS:
        try:
            qb = (SP / x["path"]).resolve().read_bytes()
            d = sha(qb)
        except (FileNotFoundError, KeyError):
            raise SystemExit("REFUSED: BB questions not pinned: %s is missing" % x.get("path"))
        if d != x.get("sha256"):
            raise SystemExit("REFUSED: BB questions not pinned: %s is at %s, not its pin" % (x["path"], d[:12]))
        if x["role"] == "questions":
            nonblank(qb, "BB")   # R1 (c)
            pins.append((x["path"], "READ whole", "the orchestrator's questions file: the only questions you rule on"))
        else:
            if not x.get("use"):
                raise SystemExit("REFUSED: BB questions not pinned: a cycle_state entry must name its sections")
            pins.append((x["path"], "READ %s only" % x["use"], "the cycle state sections the questions file names"))
    return pins, any(x["role"] == "cycle_state" for x in BB_QUESTIONS)


TB_AMENDMENTS = [("Rom/review/landed/ruling_TB_BOOK_N3_amendment.json", "2622a16f75b135355c61f9b48d216fabf638bcf0206bebbab43f9626f0396fe4"),
                 ("Rom/review/landed/ruling_TB_BOOK_NG2_amendment.json", "f9819acbdedfcadfd730bdaade2ea0d3ca7841a2c3a2a9595d689e4c48588351")]
WHOLE_BOOK = "Rom/review/whole_book_checks.v1.json"


def tb_amendments():
    """S2 (TF2-D7): the class BOSS's installed amendments, each at its pin; they bind wherever the class ruling does."""
    for rel, want in TB_AMENDMENTS:
        try:
            got = sha((SP / rel).read_bytes())
        except FileNotFoundError:
            got = "missing"
        if got != want:
            raise SystemExit("REFUSED: the class BOSS's amendment %s is %s, not its pin" % (rel, got[:12]))
    return [(rel, "READ whole", "the class BOSS's amendment; it replaces what it names in the class ruling")
            for rel, _ in TB_AMENDMENTS]


def whole_book_record(joined):
    """S2: BB is built only on a GREEN whole-book record (tiling and the full suite) of exactly the accepted rows."""
    try:
        w = json.loads((SP / WHOLE_BOOK).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise SystemExit("REFUSED: no whole-book check record (%s)" % WHOLE_BOOK)
    if w.get("combined_sha256") != sha(joined):
        raise SystemExit("REFUSED: the whole-book check record is not of the accepted rows as they stand")
    if (w.get("tiling"), w.get("suite_hard_status")) != ("GREEN", "GREEN"):
        raise SystemExit("REFUSED: the whole-book checks are not GREEN (tiling %s, suite %s)"
                         % (w.get("tiling"), w.get("suite_hard_status")))
    return (WHOLE_BOOK, "READ whole", "the whole-book tiling and suite record of the accepted rows")


def final_rows(part, recs):
    """BB: the part's rows as they stand after its final ruling, refused unless every link is installed by receipt."""
    pb = json.loads(installed(sub(INSTALL_TO["PB"], part), recs).decode("utf-8"))
    rulings = [sub(INSTALL_TO["PB"], part)]
    final = pb
    if pb.get("verdict") == "FIXUP":
        final = json.loads(installed(sub(INSTALL_TO["PB2"], part), recs).decode("utf-8"))
        rulings.append(sub(INSTALL_TO["PB2"], part))
    try:
        acc = (SP / sub(ACCEPTED, part)).read_bytes()
    except FileNotFoundError:
        raise SystemExit("REFUSED: %s is not accepted (no %s)" % (part, sub(ACCEPTED, part)))
    want = final.get("expected_rows_sha256_after")
    for k, p, _, s in APR.installed_supplements("PB2" if final is not pb else "PB", part, APR.read_recs()[1]):  # S2
        if s.get("base_rows_sha256") != want:
            raise SystemExit("REFUSED: %s's supplement %d does not start from the result before it" % (part, k))
        want = s.get("expected_rows_sha256_after")
        rulings.append("Rom/review/landed/" + p.name)
    if want != sha(acc):
        raise SystemExit("REFUSED: %s's accepted rows are not at its final ruling's expected digest" % part)
    rel, extra = sub(ACCEPTED, part), []
    if is_installed(sub(INSTALL_TO["RC"], part), recs):
        rc = json.loads((SP / sub(INSTALL_TO["RC"], part)).read_text(encoding="utf-8"))
        extra.append(sub(INSTALL_TO["RC"], part))
        fixed = (SP / sub(BYTE_FIX_ROWS, part)).read_bytes()
        if rc.get("verdict") == "CONFIRMED" and (rc.get("after") or {}).get("sha256") == sha(fixed):
            rel = sub(BYTE_FIX_ROWS, part)
    return rel, rulings + extra


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lane", required=True, choices=LANE_TOKENS)
    ap.add_argument("--part", choices=PARTS + list(BATCHES))
    ap.add_argument("--execution", type=int, default=1)
    ap.add_argument("--dry-run", action="store_true", help="render in memory and report; writes nothing")
    ap.add_argument("--template", help="(dry-run only) render from this template file")
    a = ap.parse_args()
    lane, N = a.lane, a.execution
    if a.template and not a.dry_run:
        raise SystemExit("REFUSED: --template is for --dry-run only")
    if lane == "BB":
        if a.part:
            raise SystemExit("REFUSED: BB is the whole-book BOSS and takes no --part")
        scope = "BOOK"
    elif lane == "TB":
        if a.part:
            raise SystemExit("REFUSED: TB is the class BOSS on the whole book and takes no --part")
        scope = "BOOK"
    elif lane == "PBB":
        if a.part not in BATCHES:
            raise SystemExit("REFUSED: PBB takes --part %s (a batch), not %r" % ("|".join(BATCHES), a.part))
        scope = a.part
    else:
        if not a.part or a.part not in PARTS:
            raise SystemExit("REFUSED: %s takes --part W1..W9" % lane)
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
    plan = json.loads((BK / "strategy_plan_Rom.json").read_text(encoding="utf-8"))
    strat = (BK / "book_strategy_Rom.md").read_text(encoding="utf-8")
    dinv = json.loads((BK / "rom_device_inventory.json").read_text(encoding="utf-8"))
    inv = json.loads((BK / "verse_inventory.json").read_text(encoding="utf-8"))
    last = {int(c): n for c, n in inv["chapters"].items()}
    parts = {x["id"]: x for x in plan["parts"]}
    parents = {x["id"]: x for x in plan["parents"]}
    members = BATCHES[scope] if lane == "PBB" else ([scope] if scope in parts else [])
    copies = strategy_copies(strat, dinv["attribution"], [q for p in members for q in parts[p]["parents"]], plan)
    fills, pins, extra = {}, [], {}
    virtual = {}      # R1: files this build writes (the extract), measured in memory for the pin table
    src = win("Rom/book_strategy_Rom.md")
    for k, v in copies.items():
        fills[k] = verb(k, src, v)
    cycle_ok = False
    seam_rows = []
    if lane == "TB":
        qpath = tb_questions_block()
        table = ["| part | lens L1 deliverable (installed by receipt) | sha256 | findings | DEFECT |", "|---|---|---|---|---|"]
        for p in PARTS:   # the install gate: all nine L1 deliverables installed by receipt
            rel = sub(INSTALL_TO["L1"], p)
            lbb = installed(rel, recs)
            fids = finding_ids(lbb, rel)
            nd = sum(1 for f in json.loads(lbb.decode("utf-8"))["findings"] if f.get("kind") == "DEFECT")
            table.append("| %s | `%s` | `%s` | %d | %d |" % (p, win(rel), sha(lbb), len(fids), nd))
            pins.append((rel, "READ by script: keys, counts, and whole only the findings a question names",
                         "lens L1's deliverable on part %s, installed by receipt" % p))
        fills["L1_TABLE"] = "\n".join(table)
        fills["QUESTIONS_PATH"] = win(qpath)
        pins += [(qpath, "READ whole", "the orchestrator's questions file: the only questions you rule on"),
                 ("Rom/book_strategy_Rom.md", "READ only the sections the questions file names",
                  "the reconciled book strategy (version a2)"),
                 ("Rom/strategy_plan_Rom.json", "READ, through scripts of yours", "the machine strategy plan: parents, "
                  "parts, scrutiny targets, zone dispositions and the device-onset (cal_no_onset) list"),
                 ("Rom/rom_device_inventory.json", "READ by script", "the device families, their roles and verse "
                  "lists"),
                 ("Rom/writer_lanes/_validate_writer_part_rom.py", "READ in ranges; never run", "the writer-part "
                  "validator (strategy §10 C1-C10, schema, tiling, seams, spliced Greek)"),
                 ("Rom/writer_lanes/BRIEF_W.template.md", "READ in ranges", "the writer template: the row contract"),
                 ("Rom/review/build_review_launch.py", "READ in ranges; never run", "this review round's brief builder "
                  "(its lane tables, pin lists and model lines)"),
                 (ANSWERS, "READ whole", "the owner's answer of 2026-12-09: two blind Opus reviewers per check and a "
                  "Fable BOSS"),
                 (ANSWERS_B, "READ whole", "the owner's amending answer of the same day: the per-part BOSS jobs in "
                  "two batches on narrow inputs"),
                 ("Rom/Rom_rp.txt", WIT, "the primary Greek witness, Robinson-Pierpont, one verse per line"),
                 ("Rom/Rom_sbl.txt", WIT, "the secondary Greek witness, SBLGNT, signs kept; quoted only to disclose"),
                 ] + COMMON
    elif lane == "PBB":
        tb_rel = sub(INSTALL_TO["TB"], "BOOK")
        lens_t = ["| part | lane | model | deliverable | sha256 | findings |", "|---|---|---|---|---|---|"]
        ids_txt = []
        for p in members:   # the install gate: both blind lenses of every part (OW-19), then the TB ruling
            for ln in ("L1", "L2"):
                rel = sub(INSTALL_TO[ln], p)
                lbb = installed(rel, recs)
                fids = finding_ids(lbb, rel)
                lens_t.append("| %s | %s | %s | `%s` | `%s` | %d |" % (p, ln, LENS_MODEL[ln], win(rel), sha(lbb),
                                                                      len(fids)))
                ids_txt.append("- %s %s: %s" % (p, ln, ", ".join(fids) if fids else "no findings"))
                pins.append((rel, "READ whole", "lens %s's deliverable on part %s, installed by receipt" % (ln, p)))
        tbb = installed(tb_rel, recs)
        pb_order_check("PBB", members, recs)
        extra["lexical_match"] = [l2_lexical_match(p, recs) for p in members]
        fills["LENS_INPUTS"] = "\n".join(lens_t + [""] + ids_txt)
        pins += tb_amendments()      # S2 (TF2-D7)
        fills["TB_RULING"] = "`%s` at `%s`, as amended by %s (where an amendment replaces a rule, the amendment binds)" % (
            win(tb_rel), sha(tbb), " and ".join("`%s`" % win(r) for r, _ in TB_AMENDMENTS))
        rows_t = ["| part | rows file (landed) | sha256 | rows | row ids |", "|---|---|---|---|---|"]
        facts, tgt, seen_t = [], [], {}
        extra["targets_carried"] = {}
        for p in members:
            q = parts[p]
            s, e = cvt(q["start"]), cvt(q["end"])
            b, _, rows, ids = landed_rows(p)
            rel = sub(ROWS_LANDED, p)
            pins.append((rel, COPY, "THE ROWS UNDER RULING: part %s's landed rows" % p))
            rows_t.append("| %s | `%s` | `%s` | %d | `%s` |" % (p, win(rel), sha(b), len(rows), "`, `".join(ids)))
            facts.append("Part %s: WEB %s-%s, %d verses. Parents (id, span on the WEB face, title):"
                         % (p, q["start"], q["end"], q["verses"]))
            for pid in q["parents"]:
                r = parents[pid]
                facts.append("- %s: %s-%s, %d verses. Title: %s" % (pid, r["start"], r["end"], r["verses"], r["title"]))
            facts.append("Internal parent seams of %s (no row straddles one): %s."
                         % (p, "; ".join(q["internal_parent_seams"]) or "none"))
            sel = [t for t in plan["scrutiny_targets"] if names_part(t["target"] + " " + t["disposition"], p, s, e)]
            extra["targets_carried"][p] = [t["target"] for t in sel]
            body = []
            for t in sel:   # a target that names two parts of the batch is copied once, under the first
                if t["target"] in seen_t:
                    body.append("**%s** (also names this part: its disposition is copied whole above, under Part %s)"
                                % (t["target"], seen_t[t["target"]]))
                else:
                    seen_t[t["target"]] = p
                    body.append("**%s** (%s; disposition copied whole from strategy_plan_Rom.json): %s"
                                % (t["target"], t.get("section", "§7"), t["disposition"]))
            tgt.append("**Part %s**\n\n" % p + ("\n\n".join(body)
                or "No scrutiny target of strategy_plan_Rom.json names this part: its `target_answers` is `[]`."))
        fills["ROWS_TABLE"] = "\n".join(rows_t)
        fills["BATCH_FACTS"] = verb("BATCH_FACTS", win("Rom/strategy_plan_Rom.json"), "\n".join(facts))
        fills["TARGETS"] = verb("TARGETS", win("Rom/strategy_plan_Rom.json"), "\n\n".join(tgt))
        seam_text, seam_rows = seam_context_span(members[0], members[-1], plan, last, unit="batch")
        for x in seam_rows:
            pins.append((x["file"], "READ only the one row carried below; give it no finding",
                         "the landed rows of part %s, for the %s edge" % (x["part"], x["edge"])))
        fills["SEAM_CONTEXT"] = verb("SEAM_CONTEXT", " and ".join(win(x["file"]) for x in seam_rows)
                                     or "the R1 design", seam_text)
        ext_rel, ext_b, ext_n = extract_for(scope, plan)
        virtual[ext_rel] = ext_b
        extra["extract"] = dict(ext_n, path=ext_rel, sha256=sha(ext_b))
        prov = ["| product | kind | witness | sha256 (as each part's L2 was launched with) |", "|---|---|---|---|"]
        for x in LEXICAL_PINS:
            prov.append("| %s | %s | %s | %s |" % (x["path"].replace("/", "\\"), x["kind"], x["witness"], x["sha256"]))
        fills["LEXICAL"] = ("The word-study extract of this batch is `%s` (sha256 `%s`): %d rows of the lexical products "
                            "whose verse falls in %s, each kept whole inside one line "
                            "`{\"kind\", \"line\", \"product\", \"row\", \"verse\", \"witness_pin\"}`, made by "
                            "`make_lexical_extract.py` from the products below. You read the extract only; the products "
                            "are its provenance and are not yours to open. A lexical claim names its extract line "
                            "number and, from that line, the product path and line.\n\n%s"
                            % (win(ext_rel), sha(ext_b), ext_n["rows_kept"], ext_n["verses"], "\n".join(prov)))
        pins.append((ext_rel, "READ by script; cite its lines by line number", "the word-study extract of batch %s"
                     % scope))
        pins.append((tb_rel, "READ whole", "the class BOSS's ruling, installed by receipt: its class rulings bind "
                     "this batch"))
        pins.append((APPLIER, "RUN only as `--part <P> --ruling <your draft ruling on P> --digest-only`, once per part P "
                     "of this batch (it writes nothing and prints the corrected rows' sha256)", "the ruling applier"))
        pins += [("Rom/Rom_rp.txt", WIT, "the primary Greek witness, Robinson-Pierpont, one verse per line "
                  "`Rom.C.V<TAB>text`; it prints the doxology at 14:24-26"),
                 ("Rom/Rom_sbl.txt", WIT, "the secondary Greek witness, SBLGNT, signs kept, no 14:24-26; it is quoted "
                  "only to disclose"),
                 (ANSWERS, "READ whole", "the owner's answer of 2026-12-09: two blind Opus reviewers per check and a "
                  "Fable BOSS"),
                 (ANSWERS_B, "READ whole", "the owner's amending answer of the same day: the per-part BOSS jobs in "
                  "two batches on narrow inputs"),
                 ] + COMMON
        fills["BATCH"] = scope
        fills["BATCH_PARTS"] = ", ".join(members)
        fills["DELIVERABLES"] = ", ".join("`%s`" % sub(DELIVERABLE["PBB"], p) for p in members)
        fills["ROUND"] = ("Round 1, for every part of the batch. The rows are the writers' landed rows. FIXUP is available "
                          "for each part: no fix-up has run on any of them. It is that part's only fix-up execution "
                          "(OW-40), so after it the part returns, alone, to a round-2 BOSS (lane PB2), where FIXUP is not "
                          "available.")
        fills["VERDICTS"] = "ACCEPT | ACCEPT_WITH_CORRECTIONS | FIXUP"
    elif lane == "BB":
        qpins, cycle_ok = questions_block()
        table = ["| part | rows file (as they stand) | sha256 | rows |", "|---|---|---|---|"]
        joined = b""
        for p in PARTS:
            rel, rul = final_rows(p, recs)
            b, _, rows, _ = rows_of(rel)
            joined += b
            pins.append((rel, COPY, "the rows of part %s as they stand after its final ruling" % p))
            table.append("| %s | `%s` | `%s` | %d |" % (p, win(rel), sha(b), len(rows)))
            for r in rul:
                pins.append((r, "READ through scripts of yours", "an installed supplement to part %s's ruling" % p)
                            if "/supplement_" in r else (r, "READ whole", "an installed ruling or confirm on part %s" % p))
        pins.append(whole_book_record(joined))
        tb_rel = sub(INSTALL_TO["TB"], "BOOK")
        installed(tb_rel, recs)
        pins.append((tb_rel, "READ whole", "the class BOSS's ruling, as its amendments leave it"))
        pins += tb_amendments()
        pins += qpins
        fills["ROWS_TABLE"] = "\n".join(table)
    else:
        p = parts[scope]
        s, e = cvt(p["start"]), cvt(p["end"])
        facts = ["Part %s: WEB %s-%s, %d verses." % (scope, p["start"], p["end"], p["verses"]), "Parents (id, span on "
                 "the WEB face, title):"]
        for pid in p["parents"]:
            q = parents[pid]
            facts.append("- %s: %s-%s, %d verses. Title: %s" % (pid, q["start"], q["end"], q["verses"], q["title"]))
        facts.append("Internal parent seams (no row straddles one): %s." % ("; ".join(p["internal_parent_seams"]) or
                                                                           "none"))
        fills["PART_FACTS"] = verb("PART_FACTS", win("Rom/strategy_plan_Rom.json"), "\n".join(facts))
        fills["RANGE"] = "Rom.%d.%d-Rom.%d.%d" % (s + e)
        sel = [t for t in plan["scrutiny_targets"] if names_part(t["target"] + " " + t["disposition"], scope, s, e)]
        lb, _, _, _ = landed_rows(scope)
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
        if lane in SEAM_LANES:
            seam_text, seam_rows = seam_context(scope, plan, last)
            for x in seam_rows:
                pins.append((x["file"], "READ only the one row carried below; give it no finding",
                             "the landed rows of part %s, for the %s edge" % (x["part"], x["edge"])))
            fills["SEAM_CONTEXT"] = verb("SEAM_CONTEXT", " and ".join(win(x["file"]) for x in seam_rows)
                                         or "the R0 design", seam_text)
        b, _, rows, ids = rows_of(rows_rel)
        fills.update({"ROWS_PATH": win(rows_rel), "ROWS_SHA": sha(b), "ROWS_N": str(len(rows)),
                      "ROW_IDS": "`, `".join(ids)})
        if lane in ("L1", "L2", "PB", "PB2"):
            pins.append(("Rom/writer_lanes/BRIEF_W.template.md", "READ the OUTPUT section: the row contract",
                         "the writer template: the 23 row fields the writers filled"))
        if lane == "L2" or (lane in ("PB", "PB2") and LEXICAL_PINS):
            fills["LEXICAL"], lpins = lexical_block()
            pins += lpins
            if lane == "L2":   # R1: the part's word-study extract, written write_once and pinned
                ext_rel, ext_b, ext_n = extract_for(scope, plan)
                virtual[ext_rel] = ext_b
                extra["extract"] = dict(ext_n, path=ext_rel, sha256=sha(ext_b))
                fills["LEXICAL"] += ("\n\nThe word-study extract of this part is `%s` (sha256 `%s`): %d rows of the "
                                     "outputs above whose verse falls in %s, each kept whole inside one line "
                                     "`{\"kind\", \"line\", \"product\", \"row\", \"verse\", \"witness_pin\"}`, made by "
                                     "`make_lexical_extract.py`. It is a convenience: cite the output's own path and "
                                     "line, which each extract line carries."
                                     % (win(ext_rel), sha(ext_b), ext_n["rows_kept"], ext_n["verses"]))
                pins.append((ext_rel, "READ by script", "the word-study extract of part %s" % scope))
        elif lane in ("PB", "PB2"):
            fills["LEXICAL"] = ("No lexical output is pinned for this build. A lens claim that rests on a lexical output "
                                "you cannot re-read goes to `for_fable_end_review`.")
        if lane in ("PB", "PB2", "FIXUP"):
            rul = sub(INSTALL_TO["PB"], scope)
            if lane in ("PB2", "FIXUP"):
                rb = installed(rul, recs)
                r = json.loads(rb.decode("utf-8"))
                if r.get("verdict") != "FIXUP" or not r.get("fixup_orders"):
                    raise SystemExit("REFUSED: %s's verdict is %r, not FIXUP with orders" % (rul, r.get("verdict")))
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
                lines = ["| lane | model | deliverable | sha256 | findings |", "|---|---|---|---|---|"]
                ids_txt = []
                for ln in ("L1", "L2"):
                    rel = sub(INSTALL_TO[ln], scope)
                    lbb = installed(rel, recs)
                    fids = finding_ids(lbb, rel)
                    lines.append("| %s | %s | `%s` | `%s` | %d |" % (ln, LENS_MODEL[ln], win(rel), sha(lbb), len(fids)))
                    ids_txt.append("- %s: %s" % (ln, ", ".join(fids) if fids else "no findings"))
                    pins.append((rel, "READ whole", "lens %s's deliverable on this part, installed by receipt" % ln))
                fills["LENS_INPUTS"] = "\n".join(lines + [""] + ids_txt)
                if lane == "PB":   # R1: never both PB and PBB on one part
                    pb_order_check("PB", [scope], recs)
                extra["lexical_match"] = [l2_lexical_match(scope, recs)]   # R1 (b)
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
                                      "confirmed by ONE blind lane (RC).")
                    fills["VERDICTS"] = "ACCEPT | ACCEPT_WITH_CORRECTIONS"
        tgt = ("\n\n".join("**%s** (%s; disposition copied whole from strategy_plan_Rom.json): %s"
                           % (t["target"], t.get("section", "§7"), t["disposition"]) for t in sel)
               or "No scrutiny target of strategy_plan_Rom.json names this part: `target_answers` is `[]`.")
        fills["TARGETS"] = verb("TARGETS", win("Rom/strategy_plan_Rom.json"), tgt)
        extra["targets_carried"] = [t["target"] for t in sel]
    if lane not in ("TB", "PBB"):   # R1: TB and PBB carry their own narrow pin sets, built above
        suite = [("Rom/tools/%s.py" % m, SUITE_RO, "a validator suite member") for m in suite_members()]
        pins += CORE + RUN_TOOLS + suite
        if ROLE[lane] == "boss":   # R1: the Fable boss line cites both answer files, so every boss brief pins both
            pins.append((ANSWERS_B, "READ whole", "the owner's amending answer of the same day: the per-part BOSS jobs "
                         "in two batches on narrow inputs"))
        if MODEL_LINE[(LENS_MODEL[lane], ROLE[lane])] == "FABLE_CHECK":   # R2: the FABLE_CHECK line cites answer c
            pins.append((ANSWERS_C, "READ whole", "the owner's third answer of the same day: lens L2 runs on "
                         "claude-fable-5-2, a decorrelated second voice on every part"))
    if len({r for r, _, _ in pins}) != len(pins):
        raise SystemExit("REFUSED: a pin is listed twice")
    rows_t, uses, missing = ["| input | sha256 |", "|---|---|"], ["", "How you may use each input:", ""], []
    for rel, use, what in pins:
        try:   # opened by its exact path; no existence check (E-19)
            d = sha(virtual[rel]) if rel in virtual else sha((SP / rel).resolve().read_bytes())
        except FileNotFoundError:
            missing.append(rel)
            d = "MISSING"
        rows_t.append("| `%s` | `%s` |" % (win(rel), d))
        uses.append("- `%s`: %s. %s." % (win(rel), use, what[0].upper() + what[1:]))
    if missing and not a.dry_run:
        raise SystemExit("REFUSED: pinned inputs missing: %s" % ", ".join(missing))
    model = LENS_MODEL[lane]
    line_kind = MODEL_LINE[(model, ROLE[lane])]
    ans = (BK / "owner_inputs" / "owner_answers_2026-12-09.md")
    ans_b = ans.read_bytes()
    if ANSWER_TEXT.encode("utf-8") not in ans_b:
        raise SystemExit("REFUSED: %s does not carry the owner's answer %r" % (ANSWERS, ANSWER_TEXT))
    ans2 = SP / ANSWERS_B
    ans2_b = ans2.read_bytes()
    if ANSWER_TEXT_B.encode("utf-8") not in ans2_b:
        raise SystemExit("REFUSED: %s does not carry the owner's answer %r" % (ANSWERS_B, ANSWER_TEXT_B))
    ans3, ans3_b = SP / ANSWERS_C, b""
    if line_kind == "FABLE_CHECK":   # R2: the L2 line quotes the third answer; refused unless the file carries it
        try:
            ans3_b = ans3.read_bytes()   # opened by its exact path; no existence check (E-19)
        except FileNotFoundError:
            raise SystemExit("REFUSED: %s is missing; the FABLE_CHECK line cites it" % ANSWERS_C)
        if ANSWER_TEXT_C.encode("utf-8") not in ans3_b:
            raise SystemExit("REFUSED: %s does not carry the owner's answer %r" % (ANSWERS_C, ANSWER_TEXT_C))
    # R1: the Fable boss line cites both answer files; it still opens with the words the launch recorder looks for.
    fable_sentence = ("This lane runs on %s as the BOSS, by the owner's answer of 2026-12-09 (\"%s\"; %s sha256 %s) "
                      "and its amendment of the same day (%s sha256 %s); lens L2 runs on claude-fable-5-2 by the owner's third answer of the same day "
                      "(owner_answers_2026-12-09c.md), and every other role of this review round runs on "
                      "claude-opus-5-5, as a recorded grader_fallback (OW-25)."
                      % (FABLE_MODEL, ANSWER_TEXT, ans, sha(ans_b), ans2, sha(ans2_b)))
    # R2: the FABLE_CHECK line (lens L2 on Fable); it opens with the words the launch recorder looks for.
    fable_check_sentence = None
    if line_kind == "FABLE_CHECK":
        fable_check_sentence = ("This lane runs on %s as a blind CHECKER (lens %s), by the owner's answer of 2026-12-09 "
                                "(\"%s\"; %s sha256 %s); the BOSS lanes of this review round run on %s by the owner's "
                                "first two answers of that day (%s sha256 %s; %s sha256 %s), and every other role runs "
                                "on claude-opus-5-5, as a recorded grader_fallback (OW-25)."
                                % (FABLE_MODEL, lane, ANSWER_TEXT_C, ans3, sha(ans3_b), FABLE_MODEL, ans, sha(ans_b),
                                   ans2, sha(ans2_b)))
    eff = worker_block(M8)
    role_txt = {"check": check_role_text(lane),   # R2: per lens
                "boss": "the BOSS, by the owner's answer of 2026-12-09 (\"%s\"): you rule, and the orchestrator applies "
                        "and byte-verifies" % ANSWER_TEXT,
                "build": "bounded build work (a writer re-execution), a recorded grader_fallback (OW-25); a BOSS on "
                         "%s rules on your rows in round 2" % FABLE_MODEL}[ROLE[lane]]
    if lane == "RC":
        role_txt = ("the ONE blind confirm lane, a recorded grader_fallback (OW-25); the orchestrator's landing check "
                    "reads your verdict")
    if lane == "TB":
        role_txt = ("the class BOSS, by the owner's answer of 2026-12-09 (\"%s\") and its amendment of the same day "
                    "(both pinned below): you rule once, at class level, and the batched part BOSSes apply your "
                    "rulings" % ANSWER_TEXT)
    if lane == "PBB":
        role_txt = ("the batched part BOSS, by the owner's answer of 2026-12-09 (\"%s\") and its amendment of the same "
                    "day (both pinned below): you rule each part of your batch, and the orchestrator applies and "
                    "byte-verifies" % ANSWER_TEXT)
    fills.update({"SP": str(SP), "M8": str(M8), "OUT": str(out), "PINS": "\n".join(rows_t + uses),
                  "ATTEMPT": attempt, "EXECUTION": attempt + "#e1", "LANE": lane, "PART": scope,
                  "DELIVERABLE": sub(DELIVERABLE[lane], scope), "BUDGET": BUDGET[lane],
                  "MODEL_SENTENCE": "You run on %s as %s. The model line of your launch message governs." % (
                      {"opus": "claude-opus-5-5", "fable": FABLE_MODEL}[model], role_txt),
                  "EFFICIENCY": eff + "EFFICIENCY-OUT: %s\n" % out})
    if lane == "FIXUP":
        fills["CHANGES"] = sub(DELIVERABLE["FIXUP_CHANGES"], scope)
    tpl = Path(a.template or (HERE / TEMPLATE[lane])).read_text(encoding="utf-8")
    if tpl.startswith("<!-- TEMPLATE-HEADER"):   # the template's provenance line names its source; it is not brief text
        tpl = tpl.split("\n", 1)[1]
    verbatim = ["{{%s}}" % k for k in VERBATIM[lane]]
    body = tpl
    for k, v in fills.items():
        if "{{%s}}" % k not in verbatim:
            body = body.replace("{{%s}}" % k, v)
    scan = body
    for k in verbatim:
        if scan.count(k) != 1:
            raise SystemExit("REFUSED: the template must carry %s exactly once" % k)
        scan = scan.replace(k, " ")
    hit = other_book_hit(scan)
    if hit:
        raise SystemExit("REFUSED: the brief names another book outside a verbatim block, %r (E-65)" % hit.group(0))
    e1 = "execution `%s#e1`." % attempt
    if scan.count(e1) != 1 or scan.count("#e1") != 1:
        raise SystemExit("REFUSED: the brief must name %s#e1 exactly once" % attempt)
    for k in verbatim:
        body = body.replace(k, fills[k[2:-2]])
    if "{{" in body:
        raise SystemExit("REFUSED: an unfilled placeholder remains: %s" % sorted(set(re.findall(r"\{\{\w+\}\}", body))))
    bad = [x for x in forbidden(lane, scope, cycle_ok)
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
    in_verb = sorted({m.group(0) for m in OTHER_BOOK.finditer(body) if m.group(0) not in OTHER_BOOK_ENGLISH})
    report = {"lane": lane, "scope": scope, "attempt": attempt, "execution": "%s#e%d" % (attempt, N),
              "model": {"opus": "claude-opus-5-5", "fable": FABLE_MODEL}[model], "model_line": line_kind,
              "pins": len(pins), "missing_pins": missing, "seam_rows_carried": seam_rows,
              "other_book_names_inside_verbatim_blocks": in_verb}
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
    g = run("campaign/_inflight_pin_guard.py", "--book", "Rom", "--target", "Rom/review/" + brief.name)
    try:
        gv = json.loads(g.stdout).get("verdict")
    except ValueError:
        gv = "ERROR: " + (g.stderr or g.stdout)[-200:]
    if gv != "CLEAR":
        raise SystemExit("REFUSED: the pin guard is not CLEAR on %s (%s)" % (brief.name, gv))
    for rel, data in sorted(virtual.items()):   # R1: the extract, create-only, before the brief that pins it
        write_once(SP / rel, data)
    write_once(brief, bb)
    bsha = sha(brief.read_bytes())
    msg = MESSAGE.format(ledger=str(LEDGER), brief=str(brief), sha=bsha, work=WORK[lane], efficiency=eff, out=str(out))
    if line_kind in ("FABLE_BOSS", "FABLE_CHECK"):   # R2: the FABLE_CHECK line is swapped in exactly as the boss line
        if msg.count(MODEL_SENTENCE_OPUS) != 1:
            raise SystemExit("REFUSED: the formatted message carries the OW-25 model sentence %d times, not once"
                             % msg.count(MODEL_SENTENCE_OPUS))
        msg = msg.replace(MODEL_SENTENCE_OPUS, fable_sentence if line_kind == "FABLE_BOSS" else fable_check_sentence, 1)
    elif line_kind != "OPUS":
        raise SystemExit("REFUSED: no launch-message model line for kind %s" % line_kind)
    mfile = HERE / ("launch_message_%s_%s%s.txt" % (lane, scope, tag))
    write_once(mfile, msg.encode("utf-8"))
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "Rom", "--message", str(mfile))
    report.update({"brief": brief.name, "brief_sha256": bsha, "message": mfile.name,
                   "message_sha256": sha(mfile.read_bytes()), "lane_out_to_create": str(out),
                   "brief_pin_check": json.loads(pc.stdout)["verdict"],
                   "launch_message_check": json.loads(lm.stdout)["verdict"],
                   "launch_message_gaps": json.loads(lm.stdout)["gaps"]})
    print(json.dumps(report, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
