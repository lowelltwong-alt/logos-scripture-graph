#!/usr/bin/env python3
"""Must-fail and must-pass harness for the Romans review-round tooling, run in a mirror only.

S1 (2026-12-09, attempt rom_review_tooling_s1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)) changed: TOOLING adds
install_supplement.py and make_class_sweeps.py; S1_PINS pins every file S1 adds or changes (the two new files,
apply_part_ruling.py and BRIEF_FIXUP.template.md) and s1_pin_check() stops the run on a drifted copy; every existing
arm runs unchanged on the S1 applier (its no-supplement path); s1_supplement_arms() runs in a third mirror on a
synthetic W2 part ruled ACCEPT: no-supplement digest-only keys; a draft supplement through --digest-only --supplement;
install_supplement refusals (wrong base digest, wrong expected digest, a gap in k, a span correction, an amendment
whose author has no landing row, a pin guard not CLEAR for another book, a sweep authority off the installed TB
ruling); applier refusals (a file with no install row, an install row with no file, a gap in k, a span correction in
a draft); make_class_sweeps refusals (not idempotent, by a flip-flop tamper copy; an attribution form outside the
eight); and the must-pass chain: amendment k=1 installed, sweep k=2 emitted and installed, a second sweep run emits
nothing, the applier accepts ruling + two supplements on validator GREEN, and its re-run is a no-op.

H1 (2026-12-09, attempt rom_review_tooling_h1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)), under V1C1's
finding D1 (V1's validator makes all nine real parts RED until their FIXUP round), changed:
  - COPYSET takes V1's three tool digests: Rom/writer_lanes/_validate_writer_part_rom.py at V1's file with V1C1's
    correction D2 (and H1's docstring paragraph), Rom/tools/ngram7.py at V1's file, and the validator's test
    Rom/writer_lanes/_test_validate_writer_part_rom.py at V1's file (new entry). Every other pin is unchanged.
  - synth_part() builds a SYNTHETIC part at run time, in the mirror only (<mirror>/_synthetic/), from the real part's
    verse span and the strategy plan: one row per plan parent (9:6-29 split at 9:14, 9:30-10:21 at 10:1, P38 at
    16:20, 16:20 its own benediction row: V1's test baseline), each row in the declared C1 form at a cal_no_onset
    parent start, carrying the inventory's attribution.greek line once (read from rom_device_inventory.json, never
    typed). An arm asserts the writer validator says GREEN on it before any applier arm uses it (else HARNESS STOP).
  - apply_on_synth(): the UNCHANGED applier runs with the synthetic part standing at the mirror's
    Rom/writer/<P>_rows.jsonl; the real rows are put back at once and checked against their COPYSET pin.
  - arms moved to synthetic parts (renamed with "(synthetic part)"): PBB's ruling applied on W6..W9; on W1 the FIXUP
    fixture returns the synthetic W1 part (first row confidence high), so PB2's ACCEPT_WITH_CORRECTIONS and its no-op
    re-run run on it; chain_rest's PB rulings on W2..W5 (must steps) are applied to synthetic parts. Every ruling
    on a synthetic part carries that part's digest. The PB W1 FIXUP ruling still rules the real rows (the builder
    checks it against the landed rows).
  - real_rows_arms(): in a second mirror inside the first (<mirror>/_real_rows/mirror/M8_fable, so each part's one
    installed ruling in the main mirror stays free), one arm per applier path runs on the REAL landed rows and
    asserts the honest result now: REFUSED at the validator stage, RED, with V1's tags (PB path: ACCEPT on W2; PB2
    path: ACCEPT_WITH_CORRECTIONS on W1's FIXUP rows, which are the real rows returned unchanged).
  - the filled LEXICAL_PINS slot (proposal v3): installed_lex_builder() writes a fixture product at each installed
    pin's own path in the mirror and re-digests the pins in a builder COPY only (path, kind, producer, tier and
    witness kept); "PB precondition refused on W2 with nothing installed" and "PB refused with L1 installed and L2
    not" run on that copy and test their intended refusal again; a new arm shows the installed builder itself is
    still refused by the lexical check (its real products are not in the mirror).
  No arm is deleted and none runs on the old validator. H1 never copies the real lexical products.

R2 (2026-12-09, attempt rom_review_tooling_r2_a1, claude-opus-5-5, grader_fallback (OW-25)), under the owner's third
answer of 2026-12-09 (owner_answers_2026-12-09c.md: lens L2 on Fable) and the orchestrator's amendment (point 9), changed:
  - COPYSET adds Rom/owner_inputs/owner_answers_2026-12-09c.md. Its Rom/phase0_lanes/build_launch.py entry is
    751b44f9..., the digest of the R2 brief's pinned copy; the installed harness already carried that value, so the
    entry is byte-unchanged (the R1 note below says b3a03246..., which is not the installed constant).
  - set_slots(), slot_values(), fixture_builder() (point 9): each pin slot (LEXICAL_PINS, BB_QUESTIONS, TB_QUESTIONS) is
    replaced as its whole module-level assignment WHATEVER its current value, count-asserted (exactly one assignment by
    ast and exactly one line opening `NAME = `); _fixture_empty_build_review_launch.py, the builder with all three slots
    set to [], carries the emptiness refusals, because the installed builder's TB_QUESTIONS is filled. The installed
    builder's slot states are recorded in checks, never assumed.
  - changed arms, each with its reason: "L2 refused while LEXICAL_PINS is empty", "BB refused while BB_QUESTIONS is
    empty", "TB refused while TB_QUESTIONS is empty" and "(b) PB refused on a builder whose LEXICAL_PINS were emptied
    after the L2 launched" run on the emptied copy (the installed slots are no longer assumed empty; TB's needle is now
    "TB_QUESTIONS is empty", so a missing questions file cannot pass it); "a lens moved to Fable is refused at load"
    keeps its tamper (L1 to fable) with the needle "FABLE_CHECK_LANES", because R2 gives (fable, check) a model line,
    so R0's needle "no model line for L1 on fable as check" can no longer occur; final_checks reads L2's FABLE_CHECK line
    as it reads a BOSS line (it must cite all three answer files and quote the third answer).
  - new arms (r2_arms_early, chain_w1_lenses, r2_l2_message_arms, chain_w1_rulings): FIXUP moved to Fable refused (no
    model line); RC moved to Fable, a FABLE_CHECK_LANES naming L1, and L2 moved back to Opus refused at load; L2 refused
    when owner_answers_2026-12-09c.md lacks its answer text or is missing, while an L1 build does not depend on it;
    three point-9 arms (a builder copy whose TB_QUESTIONS is already filled is replaced and passes TB's questions block;
    the same copy emptied is refused; two assignment lines stop the replacement); E-92 drift of the launch recorder's
    LENS_MODEL and FABLE_CHECK_LANES and of the landing recorder's LENS_MODEL; the launch recorder refuses an L1 message
    with a Fable BOSS line or a FABLE_CHECK sentence (naming L2 or L1), an L2 message carrying the OW-25 sentence or a
    BOSS line, an L2 line that does not cite the third answer file, and a Fable line on FIXUP and on RC; the L2 dry build
    (fixture lexical pins) shows claude-fable-5-2 and FABLE_CHECK and its real build's message check MATCHes; the L1 and
    L2 briefs carry the per-lens role text, and only the L2 brief pins the third answer file.
  The R2 brief named two arms ("an L2 message with a Fable line is refused", "an L1 message with a Fable line is
  refused") that the installed harness does not carry by those names; R2 adds them as launch-recorder arms.

R1 (2026-12-09, attempt rom_review_tooling_r1_a1, claude-opus-5-5, grader_fallback (OW-25)) changed: the tooling set is
fifteen files (TOOLING: the twelve of R0 plus BRIEF_TB.template.md, BRIEF_PBB.template.md and make_lexical_extract.py);
COPYSET adds the owner's second answer file (Rom/owner_inputs/owner_answers_2026-12-09b.md); the build_launch.py pin is
unchanged at b3a03246..., the digest of the R1 brief's pinned copy. The fixture lexical outputs are JSON lines with the
`ref` and `witness` keys, and each fixture LEXICAL_PINS entry carries a witness; the fixture-pinned builder also fills
TB_QUESTIONS. PB and PB2 are built on the fixture-pinned builder, because R1 makes them pin the LEXICAL_PINS each part's
L2 was launched with. New arms (r1_early_arms, chain_w1, tb_chain, pbb_chain, chain_rest, final_checks):
  - (a) a LEXICAL_PINS entry with no witness, or a witness other than rp, sbl or both, is refused;
  - (b) PB (and PBB) refused when LEXICAL_PINS has changed since the part's L2 was launched;
  - (c) a BB questions file of whitespace only and a TB questions file of 0 bytes are refused;
  - (d) the E-65 check is case-insensitive ("hebrews", "REVELATION", "Mark" refused; the lowercase word "mark" in every
    template passes, which every build proves);
  - (e) install_review_output.py --dry-run with landed/ absent guards the nearest existing folder and passes, creating
    nothing; with a fixture in-flight lane pinning a file under that folder it is refused (fail closed);
  - (f) the E-65 check names Samuel and Ecclesiastes;
  - TB: refused with TB_QUESTIONS empty, with --part, before all nine L1 are installed; dry and real builds;
  - PBB: refused with a part for --part, before its lenses and the TB ruling are installed, on a part ruled by PB, and
    PB refused on a part PBB ruled or covers in flight; PB's install refused on a part PBB ruled; dry and real builds of
    A and B; PBB B launched, landed with four rulings, installed by ONE receipt append, and applied by the unchanged
    apply_part_ruling.py;
  - make_lexical_extract.py run twice on the same inputs gives the same bytes; it refuses a product row without the
    witness key and an --out file that exists with other bytes;
  - forbidden-superset: every name R0's forbidden() forbade for L1, L2, PB, PB2, FIXUP, RC and BB is still forbidden;
  - the launch recorder refuses PBB with a part, and a Fable message that does not cite the second answer file;
  - the E-62 message check and the brief pin check on TB, PBB A and PBB B, as on every other lane.
Every R0 arm is kept with its name and its needle.

Ported 2026-12-09 by lane rom_review_tooling_r0_a1 (claude-opus-5-5, grader_fallback (OW-25)) from
SP/Rev/review/_test_review_tooling_rev.py (sha256 2e1c3a8d...; read, never run). Revelation's harness proved its builder,
recorders, applier and install script in a mirror with synthetic stand-ins; this one does the same for Romans, with the
Romans lanes (L1, L2, PB, PB2, FIXUP, RC, BB), nine parts, the every-edge seam context, the lexical and BB pin slots and
the Fable model sentence. Changed from Revelation: no L1F/L3 arms; new arms for the L2 lexical refusal, the BB questions
refusal, the model-sentence count assertion, a damaged OW-36 list, a BOSS lane moved to Opus, a neighbour row that misses
its edge, a rows file off its writer landing digest, and a whole chain W1-W9 (L1, L2, PB, applier) that ends in a BB build.

How the mirror is built (no listing and no glob: every file is named in COPYSET):
  - --src is a byte-exact copy set laid out as M8/sp_durable/<rel> (and M8/greek_substrate/tools/greek_lib.py); every
    file of COPYSET is copied from it to --mirror with its sha256 checked against COPYSET before and after the copy;
  - --mirror must be a folder named M8_fable, because the launch message check requires the literal
    "M8_fable\\ERROR_PATTERN_LEDGER.v1.md" and build_launch derives the ledger path from the folder name;
  - SYNTHETIC stand-ins, disclosed in the result: the M8 ledger, grader_models.v1.json and
    REVIEWER_CONTINUATION_CONTRACT.v1.md (READ-only inputs, not authorized to copy), the eight suite members COPYSET
    does not carry (pinned by the builder, never run by these tools), the part writer brief BRIEF_W1.md (FIXUP's pin),
    the lexical outputs and the BB and TB questions files (fixture pins), and every lane deliverable (fixtures shaped to
    the deliverable contracts);
  - the tooling files are copied from --tooling into <mirror>/sp_durable/Rom/review/;
  - L2, PB, PB2, BB, TB and PBB are built by <mirror>/sp_durable/Rom/review/_fixture_pinned_build_review_launch.py, a
    copy of the builder whose LEXICAL_PINS, BB_QUESTIONS and TB_QUESTIONS lines are replaced (count-asserted, once
    each) by fixture pins. R2: the emptiness refusals of L2, BB and TB run on _fixture_empty_build_review_launch.py,
    the same copy with all three slots [], because the installed builder's TB_QUESTIONS is filled.
WRITE SITES (E-67): everything under --mirror (refused unless it is a folder named M8_fable whose parent is named mirror,
and, when it exists, unless it holds the marker file .r0_harness_mirror this harness writes), and the --result file.
The tools it runs write only inside the mirror (their own write sites).

usage: _test_review_tooling_rom.py --src DIR --mirror DIR --tooling DIR --result FILE
"""
import argparse
import ast
import hashlib
import json
import os
import shutil
import string
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
COPYSET = [
    ('Rom/Rom_rp.txt', '4013bb8f1b08fe296c60d8d7ef19bc2d7404231bb78e72c505f321dd5f48e203'),
    ('Rom/Rom_sbl.txt', '9c179cfd84670f12f1067da89a22404816e9651997039f9bfa4f34425bc316e6'),
    ('Rom/Rom_web_clean.txt', 'addf345a043ff73612494f85924ab8f74c572295f76f62aa84c923f9e20b2b50'),
    ('Rom/pmarks_Rom.json', '434cac73952f3cb572fb694626173652c7bed397080357478b5d92695345e29f'),
    ('Rom/web_greek_offset_map.json', '8fd4273cc4607d919d1257b885f705dbc39296a289d0b9292e373f8cbcab89ff'),
    ('Rom/verse_inventory.json', 'd26ebe0c78bf98cccc20da0b7569e5e9d7ddb0a180e4ea7dde4ff66918bf1881'),
    ('Rom/web_greek_verse_check.json', '7d125dc25a035ab967d7781f5d755840f8ad89682e3faf8766eaf4d68653cf77'),
    ('Rom/rom_device_inventory.json', 'ef8e4df71166858fa7c27a32c0f9df62a99557932bc6adeaf6706a9cc5c4efea'),
    ('Rom/tools/TOOLKIT.md', '644367e721c1d0392f359df803d17e091101d747a0673ef28408b989ec181deb'),
    ('Rom/book_strategy_Rom.md', 'abd1e8f4d10ae0c2a83b20f390ced7e290a97316e869dc959cd91d5b423baba4'),
    ('Rom/strategy_plan_Rom.json', '0b0a9b6c25a4b0d8f0e4861e9af90e564c29167ce30dba7737a14a1bd39f372f'),
    ('Rom/owner_inputs/owner_answers_2026-12-09.md', '14379174593cb7798395d00dcc4bc03d6219c733adda27b881df852f2db7be1d'),
    ('Rom/owner_inputs/owner_answers_2026-12-09b.md', 'b64827b4ee56fcb8adf7131cc00efab89afbe7ac9c84f57ce2530ca44f1584c2'),
    ('Rom/owner_inputs/owner_answers_2026-12-09c.md', '647976a8b06fc81328af2af9cf6a68d193b686882042b6da9f3664a3a25603d9'),
    ('Rom/owner_inputs/owner_words_2026-12-09.md', '7fbbe54b0dcebbc9fe90f5393730160ae9120964641c10209861312abe018360'),
    ('Rom/rom_writer_attempt_receipts.jsonl', 'ba27645c3253b7257f3e6621fab649e0a0ffaee138ece168c01b1756ae92dd5b'),
    ('Rom/writer/W1_rows.jsonl', '35dd84fd1238c6f9c71e7cd9d0c5c414a3d204be8e0215e144b4dab25f023f5f'),
    ('Rom/writer/W2_rows.jsonl', '4ef3c55caf79a707981ec7540e4917773c7cdbfa69dfc4da9e83fbbe7b200d5c'),
    ('Rom/writer/W3_rows.jsonl', '9d05290fcd6032eeb0add8978e37e1172965ea83549c2103f66d7e23d988d92f'),
    ('Rom/writer/W4_rows.jsonl', '3f8a602b2238d64a9726d0c7d1aa4ecad827644a343e97d97c73b567b009a2fb'),
    ('Rom/writer/W5_rows.jsonl', 'feb7693ba8f293c40557ec23d5ccf800b8d2a9fdbc14229541ed09ba208bbb0a'),
    ('Rom/writer/W6_rows.jsonl', '401912f5f78ecd9e4710dfa5e3fe7885a41a7acb200f13cdad488f26e74536d9'),
    ('Rom/writer/W7_rows.jsonl', 'cce5ce5150bb7699e98664b3a299e11e7f797dd1bba0107324b34f77c6c5ef22'),
    ('Rom/writer/W8_rows.jsonl', 'adaf6773babdccc1c4b82bb4fd5df4c470adb4ce73549317e97642b5a539dfb3'),
    ('Rom/writer/W9_rows.jsonl', 'cdd2d496c32e1530bfeafb5a8d02b7be31ca83685020060c7022cd8686c9b4ef'),
    ('Rom/writer/draft_rows_combined.jsonl', '0e741d1752e226e25ff2b08cb692711dca4aeb3db6903d1bb5df4380cf327b08'),
    ('Rom/writer/draft_rows_combined.report.json', '8762fcf5930e8b344384712f6966596041d3864f561f605962d4f7fbe7a3a106'),
    ('Rom/writer/combined_checks.v1.json', '962000e5420c06094a258ee7c647aa638dce2bd5c98e5da026bae95aeb2fa4c0'),
    ('Rom/review/landed/ruling_TB_BOOK_N3_amendment.json', '2622a16f75b135355c61f9b48d216fabf638bcf0206bebbab43f9626f0396fe4'),   # S2
    ('Rom/review/landed/ruling_TB_BOOK_NG2_amendment.json', 'f9819acbdedfcadfd730bdaade2ea0d3ca7841a2c3a2a9595d689e4c48588351'),   # S2
    ('Rom/writer_lanes/_validate_writer_part_rom.py', '7a2c3e8c316b5e6baa7a9640b16e7c92d81619cd795a286592418e159404af4e'),   # H1: V1 + D2
    ('Rom/writer_lanes/_test_validate_writer_part_rom.py', 'ebd031034e0074a8a2f3a901d4018ec149d3edc3c167937e3b7b1fe159c49b7f'),   # H1: V1's test
    ('Rom/writer_lanes/build_writer_launch.py', '2a6c1f1fbe17e9c858f69685eca4506ea31685bb3c94eb3672ea8507911a90ee'),
    ('Rom/writer_lanes/BRIEF_W.template.md', '2a88cecd4b608c521bc72d44f034013e75067c8c58ea50fb77a3e0c4da70a2fc'),
    ('Rom/writer_lanes/append_launch_row.py', '3f380fdfa86a70c29e25e069c6db70d4a7ea4f6069d394aafe5c8a7f625bd6e4'),
    ('Rom/writer_lanes/append_landing_row.py', '731ea029e7d7f462d9f7ab61fa691df82be005ab51030df294676889ec350578'),
    ('Rom/phase0_lanes/build_launch.py', 'a27973cbc7c97b3c4d5b081c4c298ae2749a117bfe97373d0b6657a37c306642'),
    ('campaign/_inflight_pin_guard.py', 'c6a13ade78c0f4a73a0c4bee47926b6a1fcb3fc6dc2d3254a70a2a29d151d3e1'),
    ('campaign/m8_execution_efficiency.py', 'c9262474f94bdb0eefa274e4e606856e94feeb45e5caaab71a549f737ede27a2'),
    ('campaign/_brief_pin_check.py', '364ba8154fe77db02a244ef7799eb72a516a2db2181beea7ed4665ebd798f740'),
    ('campaign/_launch_message_check.py', '726bd7ae57d33d6e17b55c4510192b0bbbeea6e05c80e7e48c5121e091cdbc5e'),
    ('Rom/tools/run_validator_suite.py', '9c3f207fdda486a937953bbc3a5494ed3169b3327d6c01e0f6367d049ad6ad9e'),
    ('Rom/tools/check_tiling.py', '074e56dedc12711410124f1e07ba71826ff97ceebbc8c3aa361d19048ff52acd'),
    ('Rom/tools/citation_sweep.py', '4d8efe39850b9c6579c5a7b6526de64965f006bcb7f16391c6cc26a9a1c550e9'),
    ('Rom/tools/normalize_greek_in_json.py', '01ca0bbd3e07a799539e0402301a0fddb6565830b5d7b8fbe3eb55ee9dcbfb44'),
    ('Rom/tools/ngram7.py', 'c015727b673ecc2e212694f89addce68f771a7aec1032e339d5819f201b1353b'),   # H1: V1
    ('Rom/tools/rom_lib.py', 'f7c1db160697efb370878af11c849277b7387d8fb03ac9016c1b11451f0d55d1'),
    ('../greek_substrate/tools/greek_lib.py', 'a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd'),
]
TOOLING = ["build_review_launch.py", "append_review_launch_row.py", "append_review_landing_row.py", "apply_part_ruling.py",
           "install_review_output.py", "_test_review_tooling_rom.py", "BRIEF_L1.template.md", "BRIEF_L2.template.md",
           "BRIEF_PB.template.md", "BRIEF_FIXUP.template.md", "BRIEF_RC.template.md", "BRIEF_BB.template.md",
           "BRIEF_TB.template.md", "BRIEF_PBB.template.md", "make_lexical_extract.py",
           "install_supplement.py", "make_class_sweeps.py"]                                  # S1: two new files
TWELVE = TOOLING          # R0's name, kept for any reader of this file
S1_PINS = {'apply_part_ruling.py': '6745b43b512f8870633e95847704696d3c40f284a4cb29b35281f2376b06f2cd', 'install_supplement.py': 'b69b8552492421fe3523ffeaee413e9fd68c560fb5bd0875f5a442740fe5dd37', 'make_class_sweeps.py': '235b18087d06abfc331a1d4ee85cfe55b05b9fe4927776d51164827a09d60fb3', 'BRIEF_FIXUP.template.md': '9324dd7959f5b37e4d99acbc49ffb7d23edbbf8b801a510f355b0e022bf60f95'}   # S1: every file S1 adds or changes, by sha256
SUITE_SYNTH = ["check_web_quotes", "check_refs_mirror", "check_marks", "check_universals", "cap_sweep", "check_register",
               "check_role_tokens", "check_placeholders"]
PARTS = ["W%d" % i for i in range(1, 10)]
BATCHES = {"A": ["W1", "W2", "W3", "W4", "W5"], "B": ["W6", "W7", "W8", "W9"]}
OPUS_SENTENCE = "Every role runs on claude-opus-5-5, as a recorded grader_fallback (OW-25)."
FABLE_BOSS_OPEN = "This lane runs on claude-fable-5-2 as the BOSS"                    # R2
FABLE_CHECK_OPEN = "This lane runs on claude-fable-5-2 as a blind CHECKER (lens %s)"   # R2
SLOTS = ("LEXICAL_PINS", "BB_QUESTIONS", "TB_QUESTIONS")                              # R2 (point 9)
Z64 = "0" * 64
BOSS_LINE_FIXTURE = ("This lane runs on claude-fable-5-2 as the BOSS, by the owner's answer of 2026-12-09 (\"Fable boss "
                     "only (Recommended)\"; owner_answers_2026-12-09.md sha256 " + Z64 + ") and its amendment of the "
                     "same day (owner_answers_2026-12-09b.md sha256 " + Z64 + "); every other role of this review round "
                     "runs on claude-opus-5-5, as a recorded grader_fallback (OW-25).")


def check_line_fixture(lane):
    """R2: a FABLE_CHECK-shaped line naming the given lens, digests zeroed (a fixture for the recorder's refusals)."""
    return ("This lane runs on claude-fable-5-2 as a blind CHECKER (lens " + lane + "), by the owner's answer of "
            "2026-12-09 (\"Fable as 2nd lens (Recommended)\"; owner_answers_2026-12-09c.md sha256 " + Z64 + "); the "
            "BOSS lanes of this review round run on claude-fable-5-2 by the owner's first two answers of that day "
            "(owner_answers_2026-12-09.md sha256 " + Z64 + "; owner_answers_2026-12-09b.md sha256 " + Z64 + "), and "
            "every other role runs on claude-opus-5-5, as a recorded grader_fallback (OW-25).")
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
ARMS, BUILDS, CHECKS = [], [], []
ROOTS = []


def safe(p):
    p = Path(p).resolve()
    if not any(p == r or r in p.parents for r in ROOTS):
        raise SystemExit("HARNESS STOP: write outside the mirror and result: %s" % p)
    return p


def wb(p, b):
    p = safe(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b)


def wj(p, obj):
    wb(p, (json.dumps(obj, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))


class M:
    pass


def lex_product(m, name, kind, witness, plan, tag, drop_witness=False, other_book=False):
    """A fixture lexical output (R1): JSON lines with `ref` and `witness`, one row at each part's first verse."""
    rows = []
    for p in plan["parts"]:
        c, v = p["start"].split(":")
        r = {"ref": "Rom.%s.%s" % (c, v), "witness": witness, "kind": kind, "value": "fixture-%s" % tag}
        if drop_witness:
            del r["witness"]
        rows.append(r)
    if other_book:
        rows.append({"ref": "1Co.1.1", "witness": witness, "kind": kind, "value": "fixture-outside-the-book"})
    b = "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows).encode("utf-8")
    wb(m.root / "lexical_substrate/_fixture" / name, b)
    return b


def setup(a):
    m = M()
    m.root = Path(a.mirror).resolve()
    if m.root.name != "M8_fable" or m.root.parent.name != "mirror":
        raise SystemExit("HARNESS STOP: --mirror must be <...>/mirror/M8_fable")
    ROOTS.extend([m.root, Path(a.result).resolve()])
    try:
        (m.root / ".r0_harness_mirror").read_bytes()
        shutil.rmtree(safe(m.root))
    except FileNotFoundError:
        try:
            m.root.rmdir()      # only an EMPTY folder; anything else stops the run
        except FileNotFoundError:
            pass
    m.root.mkdir(parents=True)
    wb(m.root / ".r0_harness_mirror", b"made by _test_review_tooling_rom.py\n")
    src = Path(a.src).resolve()
    m.sp = m.root / "sp_durable"
    for rel, d in COPYSET:
        s = src / "sp_durable" / rel if not rel.startswith("../") else src / rel[3:]
        b = s.read_bytes()
        if sha(b) != d:
            raise SystemExit("HARNESS STOP: copy-set file %s is not at its pin" % rel)
        dst = (m.sp / rel).resolve()
        wb(dst, b)
        if sha(dst.read_bytes()) != d:
            raise SystemExit("HARNESS STOP: copy of %s drifted" % rel)
    syn = "SYNTHETIC stand-in written by the R0 harness; not the real file.\n"
    wb(m.root / "ERROR_PATTERN_LEDGER.v1.md", ("# " + syn).encode())
    wb(m.sp / "campaign/grader_models.v1.json", json.dumps({"synthetic": syn.strip()}).encode() + b"\n")
    wb(m.sp / "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", ("# " + syn).encode())
    for s in SUITE_SYNTH:
        wb(m.sp / ("Rom/tools/%s.py" % s), ("# " + syn).encode())
    wb(m.sp / "Rom/writer_lanes/BRIEF_W1.md", ("# " + syn).encode())
    m.plan = json.loads((m.sp / "Rom/strategy_plan_Rom.json").read_text(encoding="utf-8"))
    lex = []
    for kind, name, wit in (("lemma", "lemma.jsonl", "rp"), ("parsing", "parsing.jsonl", "both"),
                            ("concordance_by_lemma", "concordance.jsonl", "sbl")):
        b = lex_product(m, name, kind, wit, m.plan, "a", other_book=(kind == "concordance_by_lemma"))
        lex.append({"path": "../lexical_substrate/_fixture/" + name, "sha256": sha(b), "kind": kind,
                    "producer": "R1 harness fixture", "tier": "EXTRACTED", "witness": wit})
    b2 = lex_product(m, "lemma_changed.jsonl", "lemma", "rp", m.plan, "changed")
    m.lex_changed = [dict(lex[0], path="../lexical_substrate/_fixture/lemma_changed.jsonl", sha256=sha(b2))] + lex[1:]
    b3 = lex_product(m, "lemma_nowitness.jsonl", "lemma", "rp", m.plan, "bad", drop_witness=True)
    m.lex_bad = [dict(lex[0], path="../lexical_substrate/_fixture/lemma_nowitness.jsonl", sha256=sha(b3))] + lex[1:]
    qb = ("# BB questions (fixture)\n\nQ1. Is the device-onset rule applied alike across all nine parts? (%s)\n"
          % syn.strip()).encode()
    wb(m.sp / "Rom/review/_fixture_bb_questions.md", qb)
    tq = ("# TB questions (fixture)\n\nC1. A class question that recurs across parts (fixture).\n"
          "T1. Tooling item 1: does the Fable boss line placement stand? (%s)\n" % syn.strip()).encode()
    wb(m.sp / "Rom/review/_fixture_tb_questions.md", tq)
    wb(m.sp / "Rom/review/_fixture_blank_questions.md", b" \n\t\n")
    wb(m.sp / "Rom/review/_fixture_empty_questions.md", b"")
    m.lex, m.bbq = lex, [{"path": "Rom/review/_fixture_bb_questions.md", "sha256": sha(qb), "role": "questions"}]
    m.tbq = [{"path": "Rom/review/_fixture_tb_questions.md", "sha256": sha(tq), "role": "questions"}]
    m.hr = m.sp / "Rom/review"
    tool = Path(a.tooling).resolve()
    for n in TOOLING:
        wb(m.hr / n, (tool / n).read_bytes())
    m.bsrc = (m.hr / "build_review_launch.py").read_text(encoding="utf-8")
    m.installed_slots = slot_values(m.bsrc)     # R2 (point 9): recorded, never assumed
    fixture_builder(m, "_fixture_pinned_build_review_launch.py", lex, m.bbq, m.tbq)
    m.empty = fixture_builder(m, "_fixture_empty_build_review_launch.py", [], [], [])   # R2 (point 9)
    m.rec = m.sp / "Rom/rom_review_attempt_receipts.jsonl"
    m.lo = m.root / "lane_out"
    m.synth = {}                                  # H1
    m.inst_lex = installed_lex_builder(m)         # H1 (point 6)
    return m


def set_slots(src, values):
    """R2 (point 9): replace each named slot's module-level assignment, WHATEVER its current value, by `NAME = <repr>`.
    Count-asserted: exactly one module-level assignment to the name (by ast) and exactly one line that opens with
    `NAME = ` (by text), and they must be the same line; the assignment's whole line range is replaced, so a filled or a
    multi-line value is handled alike."""
    lines = src.split("\n")
    for name, val in values.items():
        nodes = [n for n in ast.parse("\n".join(lines)).body if isinstance(n, ast.Assign)
                 and any(isinstance(t, ast.Name) and t.id == name for t in n.targets)]
        heads = [i for i, x in enumerate(lines) if x.startswith(name + " = ")]
        if len(nodes) != 1 or len(heads) != 1 or nodes[0].lineno - 1 != heads[0]:
            raise SystemExit("HARNESS STOP: the builder carries %d assignments and %d '%s = ' lines, not 1"
                             % (len(nodes), len(heads), name))
        lines[nodes[0].lineno - 1:nodes[0].end_lineno] = ["%s = %r" % (name, val)]
    return "\n".join(lines)


def slot_values(src):
    """R2 (point 9): each pin slot's state in a builder source, by ast: 'empty' or 'filled (N entries: paths)'."""
    out = {}
    for n in ast.parse(src).body:
        if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id in SLOTS:
            v = ast.literal_eval(n.value)
            out[n.targets[0].id] = "empty" if not v else "filled (%d entries: %s)" % (
                len(v), ", ".join(str(x.get("path")) for x in v))
    return out


def fixture_builder(m, name, lex, bbq, tbq, src=None):
    """A copy of the builder (or of src) whose three pin slots are replaced, count-asserted, by the given values,
    WHATEVER each slot holds before (R2, point 9: the installed builder's TB_QUESTIONS is filled)."""
    bsrc = set_slots(m.bsrc if src is None else src, {"LEXICAL_PINS": lex, "BB_QUESTIONS": bbq, "TB_QUESTIONS": tbq})
    wb(m.hr / name, bsrc.encode("utf-8"))
    return m.hr / name


def message_swap_arm(m, lane, part, r, edit, name, needle):
    """R2: write the lane's built launch message with its model line edited (edit: text -> text), run the launch
    recorder on it at its new digest, then restore the built bytes. A refusal leaves the receipts unchanged."""
    mp = m.hr / r["message"]
    keep = mp.read_bytes()
    new = edit(keep.decode("utf-8")).encode("utf-8")
    if new == keep:
        raise SystemExit("HARNESS STOP: the edit for %r changed nothing" % name)
    before = rec_sha(m)
    wb(mp, new)
    rc, out = launch(m, lane, part, dict(r, message_sha256=sha(new)))
    wb(mp, keep)
    if rec_sha(m) != before:
        rc = 0
    return arm(name, "REFUSED", rc, out, needle)


def fable_line_swap(text, opener, new):
    """R2: replace the Fable line that opens with `opener` (through its closing "(OW-25).") by `new`."""
    i = text.index(opener)
    j = text.index("(OW-25).", i) + len("(OW-25).")
    return text[:i] + new + text[j:]


def run(m, script, *args):
    p = subprocess.run([sys.executable, "-B", str(script), *[str(x) for x in args]], cwd=str(m.sp), capture_output=True,
                       text=True, encoding="utf-8", env=ENV)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def arm(name, want, rc, out, needle=""):
    ok = (rc == 0) if want == "PASS" else (rc != 0 and needle in out)
    ARMS.append({"arm": name, "want": want, "rc": rc, "result": "OK" if ok else "FAIL",
                 "evidence": out.strip().splitlines()[-1][:300] if out.strip() else ""})
    return ok


def jout(out):
    try:
        return json.loads(out[out.index("{"):])
    except ValueError:
        return {}


def build(m, lane, part=None, fixture=False, extra=(), name=None, tool=None):
    tool = tool or m.hr / ("_fixture_pinned_build_review_launch.py" if fixture else "build_review_launch.py")
    args = ["--lane", lane] + (["--part", part] if part else []) + list(extra)
    rc, out = run(m, tool, *args)
    if name:
        return rc, out
    if rc != 0:
        raise SystemExit("HARNESS STOP: build %s %s failed: %s" % (lane, part, out[-600:]))
    r = jout(out)
    r["fixture_builder"] = fixture
    BUILDS.append(r)
    return r


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def rec_sha(m):
    try:
        return sha(m.rec.read_bytes())
    except FileNotFoundError:
        return "ABSENT"


def launch(m, lane, part, r, expect=None, tool=None, launched=None):
    args = ["--lane", lane] + (["--part", part] if part else []) + [
        "--agent-id", "fixture-agent-%s-%s" % (lane, part or "BOOK"), "--brief-sha", r["brief_sha256"],
        "--message-sha", r["message_sha256"], "--expect-before", expect or rec_sha(m), "--launched-at", launched or now()]
    return run(m, tool or m.hr / "append_review_launch_row.py", *args)


def land(m, att, outputs, outcome="COMPLETED: fixture deliverable", extra=None):
    d = m.lo / att
    outs = []
    for n, b in outputs.items():
        wb(d / n, b)
        outs.append({"path": str(d / n), "sha256": sha(b)})
    row = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Rom", "attempt_id": att,
           "amends_execution_id": att + "#e1", "outcome": outcome, "outputs": outs}
    row.update(extra or {})
    wj(d / "_landing_row.json", row)
    return run(m, m.hr / "append_review_landing_row.py", "--row-file", d / "_landing_row.json",
               "--expect-before", rec_sha(m))


def install(m, att, dry=False):
    return run(m, m.hr / "install_review_output.py", "--execution", att + "#e1", "--expect-before", rec_sha(m),
               *(["--dry-run"] if dry else []))


def must(rc_out, what):
    rc, out = rc_out
    if rc != 0:
        raise SystemExit("HARNESS STOP: %s failed: %s" % (what, out[-600:]))
    return jout(out)


def lens_doc(att, lane, part, ids):
    return (json.dumps({"attempt_id": att, "book": "Rom", "lane": lane, "part": part, "fixture": True,
                        "findings": [{"id": i, "row_id": "%s-001" % part, "kind": "CONCERN", "tier": "wording"}
                                     for i in ids]}, ensure_ascii=False) + "\n").encode("utf-8")


def ruling(lane, part, verdict, base_sha, corr=(), orders=(), expected=None, att=None):
    r = {"book": "Rom", "lane": lane, "part": part, "verdict": verdict, "fixture": True,
         "rows_file": {"path": "fixture", "sha256": base_sha}, "corrections_in_order": list(corr),
         "fixup_orders": list(orders), "expected_rows_sha256_after": expected}
    if att:
        r["attempt_id"] = att
    return r


def jb(obj):
    return (json.dumps(obj, ensure_ascii=False) + "\n").encode("utf-8")


def tamper_copy(m, src_name, dst_name, old, new):
    s = (m.hr / src_name).read_text(encoding="utf-8")
    if s.count(old) != 1:
        raise SystemExit("HARNESS STOP: %s carries %r %d times" % (src_name, old, s.count(old)))
    wb(m.hr / dst_name, s.replace(old, new).encode("utf-8"))
    return m.hr / dst_name


def message_wrapper(m, mode):
    w = m.root / "_harness" / ("msg_%s.py" % mode)
    patch = {"zero": "MSG.replace(S, '')", "two": "MSG.replace(S, S + ' ' + S)",
             "ow36": "MSG.replace('Hebrews and Matthew', 'Hebrews, Hebrews and Matthew')"}[mode]
    wb(w, ("import runpy, sys\nsys.path.insert(0, r'%s')\nimport build_launch\nS = %r\nMSG = build_launch.MESSAGE\n"
           "build_launch.MESSAGE = %s\nsys.argv = [r'%s', '--lane', 'L1', '--part', 'W1', '--dry-run']\n"
           "runpy.run_path(r'%s', run_name='__main__')\n"
           % (m.sp / "Rom/phase0_lanes", OPUS_SENTENCE, patch, m.hr / "build_review_launch.py",
              m.hr / "build_review_launch.py")).encode("utf-8"))
    return w


def dir_absent(p):
    """True when the exact path p is not there (os.stat on the one path; no listing)."""
    try:
        os.stat(p)
        return False
    except FileNotFoundError:
        return True


# ---- H1: synthetic parts, the applier swap, the real-rows arms and the filled lexical slot ----
# V1's test baseline (Rom/writer_lanes/_test_validate_writer_part_rom.py sha256 ebd03103...): unit types by parent,
# the three splits and 16:20's benediction row. A fixture shape only: the validator judges every synthetic part.
UT_SYN = {"P01": "prescript", "P02": "thanksgiving", "P19": "personal_statement", "P25": "doxology",
          "P27": "maxim_series", "P32": "doxology", "P34": "apostolic_statement", "P35": "travel_notice",
          "P36": "commendation", "P37": "greeting_list", "P38": "closing_appeal", "P39": "greeting_list"}
SPLIT_SYN = {"P20": (9, 14), "P21": (10, 1), "P38": (16, 20)}
BASE_UT_SYN = {(16, 20): "benediction"}
DECL_SYN = ("Onset at the plan's parent seam of %s, a hard row boundary by section 8 rule 1 (EXTRACTED); no listed "
            "closure stands in the verse before (INFERRED).")
CLOSE_SYN = ("Onset at the head of the verse; the row before closes on a doxology, amen, benediction, citation end, "
             "me genoito answer or addressee change (INFERRED).")
PLAIN_SYN = "Onset at the parent's opening signal (EXTRACTED)."
V1_TAGS = ("(A-1)", "(C1)", "(C1-R5)", "(R-5)", "(S6-C)", "(S6-E)")


def cvt(x):
    c, v = x.split(":")
    return int(c), int(v)


def synth_part(m, part, high_first=False):
    """H1: a synthetic part for `part`, built at run time in the mirror only, from the real part's verse span and the
    strategy plan; GREEN under the mirror's writer validator is asserted (an arm) before any arm uses it."""
    key = (part, high_first)
    if key in m.synth:
        return m.synth[key]
    sys.path.insert(0, str(m.sp / "Rom/tools"))
    import rom_lib as RL  # noqa: E402  (the mirror's copy, at its COPYSET pin)
    pm = RL.load_pmarks()
    diff = {tuple(int(n) for n in r.split(".")[1:]) for r in pm["rp_sbl_differences"]}
    signs = {tuple(int(n) for n in r.split(".")[1:]) for r in pm["sbl_variant_sites"]}
    cal = {cvt(x) for x in m.plan["cal_no_onset"]["verses_web"]}
    pstart = {cvt(x["start"]): x["id"] for x in m.plan["parents"]}
    order = [(c, v) for c in sorted(RL.LAST_VERSE) for v in range(1, RL.LAST_VERSE[c] + 1)]
    ag = json.loads((m.sp / "Rom/rom_device_inventory.json").read_text(encoding="utf-8"))["attribution"]["greek"]
    p = next(x for x in m.plan["parts"] if x["id"] == part)
    spans = []
    for x in [y for y in m.plan["parents"] if y["id"] in p["parents"]]:
        s, e = cvt(x["start"]), cvt(x["end"])
        if x["id"] in SPLIT_SYN:
            at = SPLIT_SYN[x["id"]]
            spans += [(s, order[order.index(at) - 1], x["id"]), (at, e, x["id"])]
        else:
            spans.append((s, e, x["id"]))
    if not spans or spans[0][0] != cvt(p["start"]) or spans[-1][1] != cvt(p["end"]):
        raise SystemExit("HARNESS STOP: the plan's parents of %s do not run from its start to its end" % part)
    rows = []
    for n, (s, e, pid) in enumerate(spans, 1):
        rat = (DECL_SYN % pstart[s]) if (s in cal and s in pstart) else (CLOSE_SYN if s in cal else PLAIN_SYN)
        refs = ["rp:Rom.%d.%d (onset signal) (EXTRACTED)" % s]
        if s in diff:
            refs.append("sbl:Rom.%d.%d (SBLGNT reading disclosed) (EXTRACTED)" % s)
        sv = [x for x in order[order.index(s):order.index(e) + 1] if x in signs]
        notes = ("SBLGNT sign verses in this span: %s (EXTRACTED)." % ", ".join("%d:%d" % x for x in sv)) if sv else ""
        if (14, 24) <= s and e <= (14, 26):
            notes = (notes + " SBLGNT prints no such verse at this place (EXTRACTED).").strip()
        notes = (notes + " " + ag).strip()          # the inventory's line, once
        rows.append({"decision_id": "%s-%03d" % (part, n), "book": "Rom", "model_id": "M8_fable",
                     "chunk_index_in_book": n, "span": "Rom.%d.%d-Rom.%d.%d" % (*s, *e), "boundary_rationale": rat,
                     "boundary_evidence_refs": refs, "strongest_rejected_alternative": "none recorded (INFERRED)",
                     "literature_type_guess": "Pauline letter",
                     "confidence": "high" if (high_first and n == 1) else "medium",
                     "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": False,
                     "frontier_flag_considered": False, "non_authorizing": True, "review_status": "pending",
                     "parent_collection": pid + " synthetic (H1 harness fixture)",
                     "unit_type": BASE_UT_SYN.get(s, UT_SYN.get(pid, "argument")), "writer_part": part,
                     "writer_decision_id": "%s-%03d" % (part, n), "writer_attempt_id": "rom_writer_%s_a1" % part,
                     "observed_substrate_signals": [], "device_notes": notes, "language": "G"})
    b = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode("utf-8")
    f = m.root / "_synthetic" / ("%s_rows%s.jsonl" % (part, "_high_first" if high_first else ""))
    wb(f, b)
    rc, out = run(m, m.sp / "Rom/writer_lanes/_validate_writer_part_rom.py", f, "--part", part, "--attempt",
                  "rom_writer_%s_a1" % part)
    v = jout(out)
    ok = rc == 0 and v.get("verdict") == "GREEN"
    CHECKS.append({"synthetic_part": part, "high_first": high_first, "path": str(f), "sha256": sha(b),
                   "rows": len(rows), "verdict": v.get("verdict"), "problems": (v.get("problems") or [])[:3],
                   "warnings": len(v.get("warnings") or []), "attribution_line_count": sum(
                       json.dumps(r, ensure_ascii=False).count(json.dumps(ag, ensure_ascii=False)[1:-1]) for r in rows)})
    arm("synthetic part %s%s: the writer validator (V1 with D2) says GREEN before its applier arm runs"
        % (part, " (first row high)" if high_first else ""), "PASS", 0 if ok else 1,
        json.dumps({"verdict": v.get("verdict"), "sha256": sha(b), "problems": (v.get("problems") or [])[:2]}))
    if not ok:
        raise SystemExit("HARNESS STOP: synthetic part %s is not GREEN: %s" % (part, (v.get("problems") or [])[:3]))
    m.synth[key] = b
    return b


def apply_on_synth(m, part, ruling_path):
    """H1: the unchanged applier, with the synthetic part standing at the mirror's Rom/writer/<P>_rows.jsonl; the
    real rows go back at once and are checked against their COPYSET pin."""
    rel = "Rom/writer/%s_rows.jsonl" % part
    w, pin = m.sp / rel, dict(COPYSET)[rel]
    real = w.read_bytes()
    if sha(real) != pin:
        raise SystemExit("HARNESS STOP: %s is not at its pin before the swap" % rel)
    wb(w, m.synth[(part, False)])
    try:
        rc, out = run(m, m.hr / "apply_part_ruling.py", "--part", part, "--ruling", ruling_path)
    finally:
        wb(w, real)
    if sha(w.read_bytes()) != pin:
        raise SystemExit("HARNESS STOP: %s did not return to its pin after the swap" % rel)
    return rc, out


def real_row_arm(name, rc, out):
    """H1: REFUSED at the applier's validator stage, RED, with at least one of V1's tags; nothing accepted."""
    j = jout(out)
    probs = j.get("validator_problems") or []
    tags = sorted({t for t in V1_TAGS for p_ in probs if t in p_})
    ok = rc != 0 and j.get("stage") == "validator" and "says RED" in (j.get("reason") or "") and bool(tags)
    CHECKS.append({"real_rows_arm": name, "stage": j.get("stage"), "reason": j.get("reason"), "v1_tags": tags,
                   "validator_problems": [x[:200] for x in probs]})
    return arm(name, "REFUSED", rc if ok else 0, out, "says RED")


def real_rows_arms(a, m):
    """H1: one arm per applier path on the REAL landed rows, in a second mirror inside the first."""
    n0 = len(BUILDS)
    r = setup(argparse.Namespace(src=a.src, tooling=a.tooling, result=a.result,
                                 mirror=str(m.root / "_real_rows" / "mirror" / "M8_fable")))
    # PB path: ACCEPT on the real W2 rows
    lane_chain(r, "L1", "W2", lens_doc("rom_review_l1_w2_a1", "L1", "W2", []))
    lane_chain(r, "L2", "W2", lens_doc("rom_review_l2_w2_a1", "L2", "W2", []), fixture=True)
    lb2 = (r.sp / "Rom/writer/W2_rows.jsonl").read_bytes()
    lane_chain(r, "PB", "W2", jb(ruling("PB", "W2", "ACCEPT", sha(lb2), expected=sha(lb2))), fixture=True)
    rc, out = run(r, r.hr / "apply_part_ruling.py", "--part", "W2", "--ruling", r.hr / "landed/ruling_PB_W2.json")
    real_row_arm("applier (PB path): ACCEPT on the real W2 rows is REFUSED, the V1 validator says RED with V1's tags "
                 "(real rows)", rc, out)
    # PB2 path: PB W1 FIXUP, FIXUP returns the real W1 rows unchanged, PB2 ACCEPT_WITH_CORRECTIONS on them
    lane_chain(r, "L1", "W1", lens_doc("rom_review_l1_w1_a1", "L1", "W1", ["L1-W1-001"]))
    lane_chain(r, "L2", "W1", lens_doc("rom_review_l2_w1_a1", "L2", "W1", []), fixture=True)
    lb1 = (r.sp / "Rom/writer/W1_rows.jsonl").read_bytes()
    order = {"id": "FX-W1-01", "row_id": "W1-001", "fields": ["boundary_rationale"], "order": "fixture order",
             "exact_spans": [], "fact": "fixture", "verse": "1:1", "from_findings": ["L1-W1-001"]}
    lane_chain(r, "PB", "W1", jb(ruling("PB", "W1", "FIXUP", sha(lb1), orders=[order])), fixture=True)
    rfx = build(r, "FIXUP", "W1")
    must(launch(r, "FIXUP", "W1", rfx), "launch FIXUP W1 (real rows)")
    ch = {"attempt_id": "rom_review_fixup_w1_a1", "book": "Rom", "part": "W1", "fixture": True, "changes": [],
          "blocked": [{"order": "FX-W1-01", "why": "fixture: the real W1 rows returned unchanged"}]}
    must(land(r, "rom_review_fixup_w1_a1", {"fixup_W1_rows.jsonl": lb1, "fixup_W1_changes.json": jb(ch)}),
         "land FIXUP W1 (real rows)")
    must(install(r, "rom_review_fixup_w1_a1"), "install FIXUP W1 (real rows)")
    rpb2 = build(r, "PB2", "W1", fixture=True)
    must(launch(r, "PB2", "W1", rpb2), "launch PB2 W1 (real rows)")
    c0 = json.loads(lb1.decode("utf-8").splitlines()[0])["confidence"]
    good = {"row_id": "W1-001", "field": "confidence", "old": c0, "new": "low" if c0 != "low" else "medium"}
    draft = r.lo / "pb2_draft.json"
    wj(draft, ruling("PB2", "W1", "ACCEPT_WITH_CORRECTIONS", sha(lb1), corr=[good]))
    d = must(run(r, r.hr / "apply_part_ruling.py", "--part", "W1", "--ruling", draft, "--digest-only"),
             "digest-only (real rows)")
    must(land(r, "rom_review_pb2_w1_a1", {"ruling_PB2_W1.json": jb(ruling(
        "PB2", "W1", "ACCEPT_WITH_CORRECTIONS", sha(lb1), corr=[good], expected=d["result_sha256"]))}),
        "land PB2 W1 (real rows)")
    must(install(r, "rom_review_pb2_w1_a1"), "install PB2 W1 (real rows)")
    rc, out = run(r, r.hr / "apply_part_ruling.py", "--part", "W1", "--ruling", r.hr / "landed/ruling_PB2_W1.json")
    real_row_arm("applier (PB2 path): ACCEPT_WITH_CORRECTIONS on the real W1 rows (FIXUP returned them unchanged) is "
                 "REFUSED, the V1 validator says RED with V1's tags (real rows)", rc, out)
    acc = [dir_absent(r.sp / ("Rom/review/accepted/%s_rows.jsonl" % p)) for p in ("W1", "W2")]
    CHECKS.append({"real_rows_mirror": str(r.root), "accepted_absent_W1_W2": acc,
                   "builds": [[b.get("lane"), b.get("scope")] for b in BUILDS[n0:]]})
    arm("real rows: nothing is written under accepted/ for W1 or W2", "PASS", 0 if all(acc) else 1, json.dumps(acc))
    del BUILDS[n0:]          # the second mirror's builds are recorded in CHECKS, not judged twice by final_checks


def installed_lex_builder(m):
    """H1 (point 6): a builder COPY whose LEXICAL_PINS are the installed entries, each with a fixture product written at
    its own pinned path in the mirror and its sha256 re-digested (path, kind, producer, tier and witness kept)."""
    node = [n for n in ast.parse(m.bsrc).body if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
            and n.targets[0].id == "LEXICAL_PINS"]
    pins = ast.literal_eval(node[0].value) if len(node) == 1 else None
    if not pins:
        return None
    new = []
    for x in pins:
        if not str(x.get("path", "")).startswith("../lexical_substrate/"):
            raise SystemExit("HARNESS STOP: an installed LEXICAL_PINS path is outside ../lexical_substrate/: %r"
                             % x.get("path"))
        rows = [{"ref": "Rom.%s.%s" % tuple(p["start"].split(":")), "witness": x.get("witness"), "kind": x.get("kind"),
                 "value": "fixture-installed-slot (H1)"} for p in m.plan["parts"]]
        b = "".join(json.dumps(q, ensure_ascii=False, sort_keys=True) + "\n" for q in rows).encode("utf-8")
        wb(m.sp / x["path"], b)
        new.append(dict(x, sha256=sha(b)))
    p = m.hr / "_fixture_installedlex_build_review_launch.py"
    wb(p, set_slots(m.bsrc, {"LEXICAL_PINS": new}).encode("utf-8"))
    CHECKS.append({"h1_installed_lexical_slot": [{"path": x["path"], "installed_sha256": y["sha256"],
                                                  "fixture_sha256": x["sha256"]} for x, y in zip(new, pins)]})
    return p


def refusal_arms_early(m):
    """Arms that need no landed review output."""
    hr = m.hr
    rc, out = build(m, "L2", "W1", extra=["--dry-run"], name=1, tool=m.empty)   # R2 (point 9): the emptied copy
    arm("L2 refused while LEXICAL_PINS is empty", "REFUSED", rc, out, "lexical layer not pinned")
    rc, out = build(m, "BB", extra=["--dry-run"], name=1, tool=m.empty)         # R2 (point 9): the emptied copy
    arm("BB refused while BB_QUESTIONS is empty", "REFUSED", rc, out, "BB questions not pinned")
    drift = tamper_copy(m, "_fixture_pinned_build_review_launch.py", "_fixture_drift_build.py", m.lex[0]["sha256"],
                        "0" * 64)
    rc, out = run(m, drift, "--lane", "L2", "--part", "W1", "--dry-run")
    arm("L2 refused when a lexical pin drifts", "REFUSED", rc, out, "lexical layer not pinned")
    drift.unlink()
    for mode, needle in (("zero", "0 times, not once"), ("two", "2 times, not once"), ("ow36", "OW-36 six-name list")):
        rc, out = run(m, message_wrapper(m, mode))
        arm("MESSAGE model-sentence/OW-36 guard: %s" % mode, "REFUSED", rc, out, needle)
    t = tamper_copy(m, "build_review_launch.py", "_fixture_lensmodel_build.py", '"PB": "fable", "PB2"', '"PB": "opus", "PB2"')
    rc, out = run(m, t, "--lane", "L1", "--part", "W1", "--dry-run")
    arm("a BOSS lane moved to Opus is refused at load", "REFUSED", rc, out, "Opus never stands in")
    t.unlink()
    t = tamper_copy(m, "build_review_launch.py", "_fixture_lensfable_build.py", 'LENS_MODEL = {"L1": "opus"', 'LENS_MODEL = {"L1": "fable"')
    rc, out = run(m, t, "--lane", "L1", "--part", "W1", "--dry-run")
    # R2: (fable, check) now has a line (FABLE_CHECK), so L1 on Fable is refused by FABLE_CHECK_LANES instead
    arm("a lens moved to Fable is refused at load", "REFUSED", rc, out, "FABLE_CHECK_LANES")
    t.unlink()
    tpl = (hr / "BRIEF_L1.template.md").read_text(encoding="utf-8")
    for nm, txt, needle in (("unfilled placeholder", tpl + "\n{{NOPE}}\n", "unfilled placeholder"),
                            ("E-65 other book outside verbatim", tpl + "\nSee Hebrews.\n", "(E-65)"),
                            ("blindness: another lane's deliverable", tpl + "\nlens_L2_W1.json\n", "(blindness)"),
                            ("#e1 twice", tpl + "\nx#e1\n", "exactly once")):
        p = m.root / "_harness" / ("tpl_%s.md" % nm.split()[0].replace(":", ""))
        wb(p, txt.encode("utf-8"))
        rc, out = build(m, "L1", "W1", extra=["--dry-run", "--template", p], name=1)
        arm("builder refuses: " + nm, "REFUSED", rc, out, needle)
    rc, out = build(m, "L1", "W1", extra=["--template", m.root / "_harness/tpl_unfilled.md"], name=1)
    arm("--template without --dry-run refused", "REFUSED", rc, out, "--template is for --dry-run only")
    # a rows file off its writer landing digest
    w7 = m.sp / "Rom/writer/W7_rows.jsonl"
    keep = w7.read_bytes()
    wb(w7, keep + b"\n")
    rc, out = build(m, "L1", "W7", extra=["--dry-run"], name=1)
    arm("rows not at the writer landing digest refused", "REFUSED", rc, out, "landing rows of rom_writer_W7_a1")
    rc, out = build(m, "L1", "W6", extra=["--dry-run"], name=1)
    arm("a neighbour (W7) off its landing digest refused for W6", "REFUSED", rc, out, "landing rows of rom_writer_W7_a1")
    wb(w7, keep)
    # a neighbour row that misses the part's edge: the plan moves W3's end off its last row
    pl = m.sp / "Rom/strategy_plan_Rom.json"
    keep = pl.read_bytes()
    plan = json.loads(keep.decode("utf-8"))
    w3 = [x for x in plan["parts"] if x["id"] == "W3"][0]
    w3["end"] = "6:13"
    wb(pl, json.dumps(plan, ensure_ascii=False).encode("utf-8"))
    rc, out = build(m, "L1", "W4", extra=["--dry-run"], name=1)
    arm("a neighbour row that does not touch the edge refused", "REFUSED", rc, out, "does not touch W4's edge")
    wb(pl, keep)
    # a missing pin (real build)
    cr = m.sp / "Rom/tools/check_register.py"
    keep = cr.read_bytes()
    cr.unlink()
    rc, out = build(m, "L1", "W5", name=1)
    arm("a missing pin refused on a real build", "REFUSED", rc, out, "pinned inputs missing")
    wb(cr, keep)
    # the pin guard: a fixture in-flight execution whose brief pins the brief this build would write
    fb = m.sp / "Rom/_fixture_inflight_brief.md"
    fr = m.sp / "Rom/_fixture_inflight_attempt_receipts.jsonl"
    wb(fb, b"| input | sha256 |\n|---|---|\n| `SP\\Rom\\review\\BRIEF_L1_W6.md` | `" + b"0" * 64 + b"` |\n")
    wb(fr, jb({"schema": "m8_attempt_receipt.v1", "record_kind": "launch", "attempt_id": "fixture_inflight_a1",
               "execution_id": "fixture_inflight_a1#e1", "brief": "sp_durable/Rom/_fixture_inflight_brief.md",
               "outcome": "RUNNING"}))
    rc, out = build(m, "L1", "W6", name=1)
    arm("pin guard PINNED refuses the build", "REFUSED", rc, out, "pin guard is not CLEAR")
    fr.unlink()
    fb.unlink()
    # lane preconditions before anything is installed
    rc, out = build(m, "PB", "W2", extra=["--dry-run"], name=1)                   # H1 (point 6): the installed builder
    arm("PB on the installed builder is refused by the lexical check's digest test (fixture products stand at its pinned paths, off their pins) "
        "(H1: the check is kept)", "REFUSED", rc, out, "lexical layer not pinned")
    for lane, needle in (("PB", "is not installed"), ("FIXUP", "is not installed"), ("PB2", "is not installed"),
                         ("RC", "pinned input missing")):
        rc, out = build(m, lane, "W2", extra=["--dry-run"], name=1,
                        tool=m.inst_lex if lane == "PB" else None)              # H1 (point 6)
        arm("%s precondition refused on W2 with nothing installed" % lane, "REFUSED", rc, out, needle)
    rc, out = build(m, "FIXUP", "W1", extra=["--dry-run", "--execution", "2"], name=1)
    arm("second FIXUP refused (--execution 2)", "REFUSED", rc, out, "OW-40 allows one FIXUP")
    rc, out = build(m, "BB", fixture=True, extra=["--dry-run"], name=1)
    arm("BB refused before every part is ruled", "REFUSED", rc, out, "is not installed")


def forbidden_superset(m):
    """R1: every name R0's forbidden() forbade for an R0 lane is still forbidden by the R1 builder. R0's function is
    restated below from the R0 builder (sha256 1253e7eb...), over R0's seven lanes, so the oracle does not depend on
    which builder --src carries."""
    w = m.root / "_harness" / "forbidden_superset.py"
    wb(w, ("import sys, json\nsys.path.insert(0, r'%s')\nimport build_review_launch as B\n"
           "R0 = ['L1', 'L2', 'PB', 'PB2', 'FIXUP', 'RC', 'BB']\n"
           "def r0(lane, scope, cyc):\n"
           "    allow = {(lane, scope)}\n"
           "    if lane in ('PB', 'PB2'): allow |= {('L1', scope), ('L2', scope)}\n"
           "    if lane == 'PB2': allow |= {('PB', scope), ('FIXUP', scope), ('FIXUP_CHANGES', scope)}\n"
           "    if lane == 'FIXUP': allow |= {('PB', scope), ('FIXUP_CHANGES', scope)}\n"
           "    if lane == 'BB': allow |= {(ln, p) for ln in ('PB', 'PB2', 'RC') for p in B.PARTS}\n"
           "    names = []\n"
           "    for ln in R0 + ['FIXUP_CHANGES']:\n"
           "        for q in B.PARTS + B.BOOK_SCOPES:\n"
           "            if (ln, q) in allow: continue\n"
           "            names += [B.sub(B.DELIVERABLE[ln], q), B.INSTALL_TO[ln].replace('%%s', q).rsplit('/', 1)[1]]\n"
           "            if ln != 'FIXUP_CHANGES': names += [B.ATTEMPT_FMT %% (ln.lower(), q.lower()), 'lane_%%s_%%s' %% (ln, q)]\n"
           "    names += ['launch_message_', B.REC.name, B.WREC.name]\n"
           "    if not cyc: names += ['CYCLE_STATE']\n"
           "    if lane not in ('RC', 'BB'): names += ['byte_fix', 'review\\\\accepted', 'review/accepted']\n"
           "    return set(names)\n"
           "miss, n = {}, 0\n"
           "for lane in R0:\n"
           "    for scope in (B.BOOK_SCOPES if lane == 'BB' else B.PARTS):\n"
           "        for cyc in (False, True):\n"
           "            n += 1\n"
           "            d = r0(lane, scope, cyc) - set(B.forbidden(lane, scope, cyc))\n"
           "            if d: miss['%%s %%s %%s' %% (lane, scope, cyc)] = sorted(d)\n"
           "extra = {k: len(set(B.forbidden(*k.split())) ) for k in ['TB BOOK', 'PBB A', 'PBB B']}\n"
           "print(json.dumps({'checked': n, 'missing': miss, 'new_lane_forbidden_counts': extra}))\n"
           "sys.exit(1 if miss else 0)\n" % m.hr).encode("utf-8"))
    rc, out = run(m, w)
    CHECKS.append({"forbidden_superset": jout(out)})
    arm("forbidden-superset: every R0 forbidden name of L1, L2, PB, PB2, FIXUP, RC and BB is still forbidden", "PASS",
        rc, out)


def r1_early_arms(m):
    """R1 arms that need no landed review output."""
    hr = m.hr
    # (a) the witness of every LEXICAL_PINS entry
    for nm, old, new in (("missing", ", 'witness': 'rp'", ""), ("other", "'witness': 'rp'", "'witness': 'xx'")):
        t = tamper_copy(m, "_fixture_pinned_build_review_launch.py", "_fixture_witness_build.py", old, new)
        rc, out = run(m, t, "--lane", "L2", "--part", "W1", "--dry-run")
        arm("(a) a LEXICAL_PINS entry with a %s witness refused" % nm, "REFUSED", rc, out, "has witness")
        t.unlink()
    # (c) blank questions files
    t = fixture_builder(m, "_fixture_blank_build.py", m.lex,
                        [{"path": "Rom/review/_fixture_blank_questions.md", "sha256": sha(b" \n\t\n"), "role": "questions"}],
                        [{"path": "Rom/review/_fixture_empty_questions.md", "sha256": sha(b""), "role": "questions"}])
    rc, out = run(m, t, "--lane", "BB", "--dry-run")
    arm("(c) a BB questions file of whitespace only refused", "REFUSED", rc, out, "empty or whitespace only")
    rc, out = run(m, t, "--lane", "TB", "--dry-run")
    arm("(c) a TB questions file of 0 bytes refused", "REFUSED", rc, out, "empty or whitespace only")
    t.unlink()
    # (d) case-insensitive E-65, and (f) the books Romans quotes
    tpl = (hr / "BRIEF_L1.template.md").read_text(encoding="utf-8")
    for nm, txt in (("(d) lower-case other book", "\nsee hebrews.\n"), ("(d) upper-case other book", "\nSEE REVELATION.\n"),
                    ("(d) capitalised Mark", "\nMark 1:1\n"), ("(f) Samuel", "\nas 2 Samuel 22:50 has it\n"),
                    ("(f) Ecclesiastes", "\nEcclesiastes 7:20\n"), ("(f) an abbreviation", "\nDeut 32:43\n")):
        p = m.root / "_harness" / ("tpl_r1_%d.md" % len(ARMS))
        wb(p, (tpl + txt).encode("utf-8"))
        rc, out = build(m, "L1", "W1", extra=["--dry-run", "--template", p], name=1)
        arm("builder refuses: %s outside verbatim (E-65)" % nm, "REFUSED", rc, out, "(E-65)")
    # TB
    rc, out = build(m, "TB", extra=["--dry-run"], name=1, tool=m.empty)   # R2 (point 9): the emptied copy
    arm("TB refused while TB_QUESTIONS is empty", "REFUSED", rc, out, "TB_QUESTIONS is empty")
    rc, out = build(m, "TB", "W1", fixture=True, extra=["--dry-run"], name=1)
    arm("TB refused with --part", "REFUSED", rc, out, "takes no --part")
    rc, out = build(m, "TB", fixture=True, extra=["--dry-run"], name=1)
    arm("TB refused before all nine L1 are installed", "REFUSED", rc, out, "lens_L1_W1.json is not installed")
    # PBB
    rc, out = build(m, "PBB", "W1", fixture=True, extra=["--dry-run"], name=1)
    arm("PBB refused with a part for --part", "REFUSED", rc, out, "PBB takes --part")
    rc, out = build(m, "PBB", "A", fixture=True, extra=["--dry-run"], name=1)
    arm("PBB refused before its lenses are installed", "REFUSED", rc, out, "lens_L1_W1.json is not installed")
    # make_lexical_extract.py: two runs, the same bytes; and its refusals
    mk = hr / "make_lexical_extract.py"
    fx = hr / "_fixture_pinned_build_review_launch.py"
    outs = {}
    for scope in ("A", "W1"):
        for k in (1, 2):
            o = m.root / "_harness" / ("lex_%s_run%d.jsonl" % (scope, k))
            rc, out = run(m, mk, "--part", scope, "--out", o, "--builder", fx)
            outs[(scope, k)] = (rc, o.read_bytes() if rc == 0 else b"", out)
        same = outs[(scope, 1)][0] == 0 and outs[(scope, 2)][0] == 0 and outs[(scope, 1)][1] == outs[(scope, 2)][1]
        CHECKS.append({"extract_twice": scope, "sha256": [sha(outs[(scope, k)][1]) for k in (1, 2)],
                       "rows": jout(outs[(scope, 1)][2]).get("rows_kept"),
                       "other_book_rows_skipped": jout(outs[(scope, 1)][2]).get("rows_other_book")})
        arm("make_lexical_extract.py on %s twice gives the same bytes" % scope, "PASS", 0 if same else 1,
            json.dumps(CHECKS[-1]))
    wb(m.root / "_harness" / "lex_A_run1.jsonl", outs[("A", 1)][1] + b"x")
    rc, out = run(m, mk, "--part", "A", "--out", m.root / "_harness" / "lex_A_run1.jsonl", "--builder", fx)
    arm("make_lexical_extract.py refuses an --out that exists with other bytes", "REFUSED", rc, out, "create-only")
    bad = fixture_builder(m, "_fixture_badlex_build.py", m.lex_bad, m.bbq, m.tbq)
    rc, out = run(m, mk, "--part", "A", "--out", m.root / "_harness" / "lex_bad.jsonl", "--builder", bad)
    arm("make_lexical_extract.py refuses a product row without the witness key", "REFUSED", rc, out, "lacks the key")
    rc, out = run(m, bad, "--lane", "L2", "--part", "W1", "--dry-run")
    arm("the builder refuses L2 when a product row lacks the witness key", "REFUSED", rc, out, "lacks the key")
    bad.unlink()
    forbidden_superset(m)

def r2_arms_early(m):
    """R2 arms that need no landed review output: the model-line load rules, the third answer file, the point-9 slot
    replacement, and the recorders' E-92 comparison of LENS_MODEL and FABLE_CHECK_LANES."""
    hr = m.hr
    CHECKS.append({"installed_builder_slots": m.installed_slots})
    for nm, old, new, needle in (
            ("FIXUP moved to Fable (no model line for fable as build)", '"FIXUP": "opus", "RC"', '"FIXUP": "fable", "RC"',
             "no model line for FIXUP on fable as build"),
            ("RC moved to Fable (a check lane outside FABLE_CHECK_LANES)", '"RC": "opus", "BB"', '"RC": "fable", "BB"',
             "FABLE_CHECK_LANES"),
            ("FABLE_CHECK_LANES naming L1, which is on Opus", 'FABLE_CHECK_LANES = ["L2"]',
             'FABLE_CHECK_LANES = ["L2", "L1"]', "FABLE_CHECK_LANES names L1"),
            ("L2 moved back to Opus while FABLE_CHECK_LANES names it", '"L1": "opus", "L2": "fable"',
             '"L1": "opus", "L2": "opus"', "FABLE_CHECK_LANES names L2")):
        t = tamper_copy(m, "build_review_launch.py", "_fixture_r2_load_build.py", old, new)
        rc, out = run(m, t, "--lane", "L1", "--part", "W1", "--dry-run")
        arm("(R2) %s refused at load" % nm, "REFUSED", rc, out, needle)
        t.unlink()
    # the third answer file: missing its text, then missing; an L1 build does not depend on it
    fx = hr / "_fixture_pinned_build_review_launch.py"
    ac = m.sp / "Rom/owner_inputs/owner_answers_2026-12-09c.md"
    keep = ac.read_bytes()
    wb(ac, keep.replace(b"Fable as 2nd lens (Recommended)", b"Fable as a second lens"))
    rc, out = run(m, fx, "--lane", "L2", "--part", "W1", "--dry-run")
    arm("(R2) L2 refused when owner_answers_2026-12-09c.md lacks the answer text", "REFUSED", rc, out,
        "does not carry the owner's answer 'Fable as 2nd lens (Recommended)'")
    ac.unlink()
    rc, out = run(m, fx, "--lane", "L2", "--part", "W1", "--dry-run")
    arm("(R2) L2 refused when owner_answers_2026-12-09c.md is missing", "REFUSED", rc, out,
        "is missing; the FABLE_CHECK line cites it")
    rc, out = run(m, fx, "--lane", "L1", "--part", "W1", "--dry-run")
    arm("(R2) an L1 dry build does not depend on the third answer file", "PASS", rc, out)
    wb(ac, keep)
    if sha(ac.read_bytes()) != dict(COPYSET)["Rom/owner_inputs/owner_answers_2026-12-09c.md"]:
        raise SystemExit("HARNESS STOP: the third answer file was not restored at its pin")
    # point 9: a builder copy whose TB_QUESTIONS is already filled
    pre = set_slots(m.bsrc, {"TB_QUESTIONS": [{"path": "Rom/review/questions/_fixture_prefilled.md", "sha256": "f" * 64,
                                               "role": "questions"}]})
    t = fixture_builder(m, "_fixture_from_prefilled_build.py", m.lex, m.bbq, m.tbq, src=pre)
    s = t.read_text(encoding="utf-8")
    heads = [x for x in s.split("\n") if x.startswith("TB_QUESTIONS = ")]
    rc, out = run(m, t, "--lane", "TB", "--dry-run")
    ok = (heads == ["TB_QUESTIONS = %r" % (m.tbq,)] and "_fixture_prefilled.md" not in s and rc != 0
          and "lens_L1_W1.json is not installed" in out)
    CHECKS.append({"prefilled_tb_slot_replaced": {"lines": len(heads), "fixture_value": heads == ["TB_QUESTIONS = %r"
                                                                                                  % (m.tbq,)]}})
    arm("(9) a builder copy whose TB_QUESTIONS is already filled: the slot is replaced by the fixture pin (one line) and "
        "TB passes its questions block", "PASS", 0 if ok else 1, out)
    t.unlink()
    t = fixture_builder(m, "_fixture_from_prefilled_build.py", m.lex, m.bbq, [], src=pre)
    rc, out = run(m, t, "--lane", "TB", "--dry-run")
    arm("(9) the same filled copy emptied by the slot replacement: TB refused while TB_QUESTIONS is empty", "REFUSED",
        rc, out, "TB_QUESTIONS is empty")
    t.unlink()
    two = set_slots(pre, {"BB_QUESTIONS": []}).replace("BB_QUESTIONS = []\n", "BB_QUESTIONS = []\nBB_QUESTIONS = []\n", 1)
    try:
        set_slots(two, {"BB_QUESTIONS": []})
        rc, out = 0, "set_slots accepted two assignment lines"
    except SystemExit as e:
        rc, out = 1, str(e)
    arm("(9) a builder carrying two BB_QUESTIONS assignment lines stops the slot replacement", "REFUSED", rc, out,
        "not 1")
    # E-92: the recorders compare LENS_MODEL (and the launch recorder FABLE_CHECK_LANES) with the builder's at load
    for tool, nm, old, new in (
            ("append_review_launch_row.py", "launch recorder: LENS_MODEL drift (L2 on Opus)",
             '"L1": "opus", "L2": "fable"', '"L1": "opus", "L2": "opus"'),
            ("append_review_launch_row.py", "launch recorder: FABLE_CHECK_LANES drift",
             'FABLE_CHECK_LANES = ["L2"]', 'FABLE_CHECK_LANES = ["L1"]'),
            ("append_review_landing_row.py", "landing recorder: LENS_MODEL drift (L2 on Opus)",
             '"L1": "opus", "L2": "fable"', '"L1": "opus", "L2": "opus"')):
        t = tamper_copy(m, tool, "_fixture_r2_e92_row.py", old, new)
        rc, out = run(m, t)
        arm("(R2) %s refused at load (E-92)" % nm, "REFUSED", rc, out, "(E-92)")
        t.unlink()


def install_dry_run_arms(m, att):
    """(e) R1: a dry run on a destination whose folder does not exist guards the nearest existing ancestor."""
    landed = m.hr / "landed"
    aside = m.hr / "_landed_seeded_aside"
    if not dir_absent(landed):          # S2c: two class amendments are seeded there; this arm needs the folder absent
        os.rename(landed, aside)
    rc, out = install(m, att, dry=True)
    ok = rc == 0 and jout(out).get("guarded") == ["Rom/review"] and dir_absent(landed)
    CHECKS.append({"install_dry_run_absent_folder": jout(out), "landed_absent_after": dir_absent(landed)})
    arm("(e) install --dry-run with landed/ absent guards Rom/review, passes and creates nothing", "PASS",
        0 if ok else 1, out)
    fb = m.sp / "Rom/_fixture_inflight_brief.md"
    fr = m.sp / "Rom/_fixture_inflight_attempt_receipts.jsonl"
    wb(fb, b"| input | sha256 |\n|---|---|\n| `SP\\Rom\\review\\landed\\lens_L1_W1.json` | `" + b"0" * 64 + b"` |\n")
    wb(fr, jb({"schema": "m8_attempt_receipt.v1", "record_kind": "launch", "attempt_id": "fixture_inflight_a1",
               "execution_id": "fixture_inflight_a1#e1", "brief": "sp_durable/Rom/_fixture_inflight_brief.md",
               "outcome": "RUNNING"}))
    rc, out = install(m, att, dry=True)
    arm("(e) install --dry-run fails closed when an in-flight lane pins a file under the guarded ancestor", "REFUSED",
        rc, out, "REFUSED by pin guard on Rom/review")
    fr.unlink()
    fb.unlink()
    if not dir_absent(aside):
        os.rename(aside, landed)


def chain_w1_lenses(m):
    hr = m.hr
    # L1 W1: real build, then write_once, relaunch and recorder arms
    r = build(m, "L1", "W1")
    br = hr / r["brief"]
    keep = br.read_bytes()
    wb(br, keep + b"x")
    rc, out = build(m, "L1", "W1", name=1)
    arm("write_once: an existing brief that differs refused", "REFUSED", rc, out, "exists and differs")
    wb(br, keep)
    rc, out = launch(m, "L1", "W1", r, expect="0" * 64)
    arm("launch recorder: stale --expect-before refused", "REFUSED", rc, out, "not --expect-before")
    rc, out = launch(m, "L1", "W1", r, launched="2020-01-01T00:00:00Z")
    arm("launch recorder: unmeasured --launched-at refused", "REFUSED", rc, out, "is not a measured time")
    t = tamper_copy(m, "append_review_launch_row.py", "_fixture_tamper_launch_row.py",
                    'ATTEMPT_FMT = "rom_review_%s_%s_a1"', 'ATTEMPT_FMT = "rom_review_%s_%s_a2"')
    rc, out = launch(m, "L1", "W1", r, tool=t)
    arm("launch recorder: E-92 table drift refused at load", "REFUSED", rc, out, "(E-92)")
    t.unlink()
    t = tamper_copy(m, "append_review_launch_row.py", "_fixture_tamper_batches_row.py",
                    'BATCHES = {"A": ["W1", "W2", "W3", "W4", "W5"]', 'BATCHES = {"A": ["W1", "W2", "W3", "W4"]')
    rc, out = launch(m, "L1", "W1", r, tool=t)
    arm("launch recorder: E-92 BATCHES drift refused at load (R1)", "REFUSED", rc, out, "BATCHES")
    t.unlink()
    rc, out = launch(m, "PBB", "W1", r)
    arm("launch recorder: PBB with a part refused (R1)", "REFUSED", rc, out, "PBB takes --part")
    # R2: an L1 message carrying a Fable line of either kind is refused (the OW-25 sentence replaced by it)
    for nm, line in (("a Fable line (a BOSS line)", BOSS_LINE_FIXTURE),
                     ("a FABLE_CHECK sentence (lens L2)", check_line_fixture("L2")),
                     ("a FABLE_CHECK sentence naming L1", check_line_fixture("L1"))):
        message_swap_arm(m, "L1", "W1", r, lambda t, x=line: t.replace(OPUS_SENTENCE, x, 1),
                         "launch recorder: an L1 message with %s is refused" % nm, "does not name claude-opus-5-5")
    arm("launch recorder: first row creates the receipts (ABSENT)", "PASS", *launch(m, "L1", "W1", r, expect="ABSENT"))
    rc, out = launch(m, "L1", "W1", r)
    arm("launch recorder: a second launch row for one execution refused", "REFUSED", rc, out, "already has a launch row")
    rc, out = build(m, "L1", "W1", extra=["--dry-run", "--execution", "2"], name=1)
    arm("relaunch without a landing row refused", "REFUSED", rc, out, "needs exactly one landing row")
    att = "rom_review_l1_w1_a1"
    rc, out = land(m, "rom_review_l3_w1_a1", {"lens_L1_W1.json": b"{}\n"})
    arm("landing recorder: an attempt id the builder never builds refused", "REFUSED", rc, out, "not one build_review")
    rc, out = land(m, att, {"lens_L1_W1.json": b"{}\n"}, extra={"outputs": {"lens_L1_W1.json": "0" * 64}})
    arm("landing recorder: dict outputs refused", "REFUSED", rc, out, "outputs must be a list")
    doc = lens_doc(att, "L1", "W1", ["L1-W1-001"])
    arm("landing recorder: pass", "PASS", *land(m, att, {"lens_L1_W1.json": doc}))
    rc, out = land(m, att, {"lens_L1_W1.json": doc})
    arm("landing recorder: a second landing row refused", "REFUSED", rc, out, "already has a landing row")
    rc, out = build(m, "L1", "W1", extra=["--dry-run", "--execution", "2"], name=1)
    arm("relaunch after a non-stop landing refused", "REFUSED", rc, out, "needs exactly one landing row")
    lo = m.lo / att / "lens_L1_W1.json"
    wb(lo, doc + b" ")
    rc, out = install(m, att)
    arm("install: a scratch output off its digest refused", "REFUSED", rc, out, "not at the completion row's digest")
    wb(lo, doc)
    install_dry_run_arms(m, att)
    arm("install: pass", "PASS", *install(m, att))
    rc, out = build(m, "PB", "W1", extra=["--dry-run"], name=1, tool=m.inst_lex)   # H1 (point 6)
    arm("PB refused with L1 installed and L2 not", "REFUSED", rc, out, "lens_L2_W1.json is not installed")
    # L2 W1 on the fixture-pinned builder (it writes and pins extracts/lex_W1.jsonl). R2: a dry build first, then the
    # real build, the launch recorder's model-line arms on its message, then launch, land and install as lane_chain does.
    d2 = build(m, "L2", "W1", fixture=True, extra=["--dry-run"])
    r2 = build(m, "L2", "W1", fixture=True)
    r2_l2_message_arms(m, d2, r2)
    must(launch(m, "L2", "W1", r2), "launch L2 W1")
    must(land(m, "rom_review_l2_w1_a1", {"lens_L2_W1.json": lens_doc("rom_review_l2_w1_a1", "L2", "W1", [])}),
         "land L2 W1")
    must(install(m, "rom_review_l2_w1_a1"), "install L2 W1")
    CHECKS.append({"l2_w1_extract": r2.get("extract")})
    # (b) PB pins the LEXICAL_PINS its part's L2 was launched with
    t = fixture_builder(m, "_fixture_lexchanged_build.py", m.lex_changed, m.bbq, m.tbq)
    rc, out = run(m, t, "--lane", "PB", "--part", "W1", "--dry-run")
    arm("(b) PB refused when LEXICAL_PINS changed since the part's L2 launched", "REFUSED", rc, out,
        "LEXICAL_PINS has changed since the L2 of W1")
    rc, out = build(m, "PB", "W1", extra=["--dry-run"], name=1, tool=m.empty)   # R2 (point 9): the emptied copy
    arm("(b) PB refused on a builder whose LEXICAL_PINS were emptied after the L2 launched", "REFUSED", rc, out,
        "LEXICAL_PINS has changed since the L2 of W1")

def r2_l2_message_arms(m, d2, r2):
    """R2: the L2 dry and real builds on the fixture-pinned builder; the per-lens check role text in the L1 and L2 W1
    briefs and the L2 pin of the third answer file; the launch recorder's refusals of a wrong model line on L2."""
    ok = (d2.get("dry_run") and d2.get("model") == "claude-fable-5-2" and d2.get("model_line") == "FABLE_CHECK"
          and not d2.get("missing_pins") and r2.get("model") == "claude-fable-5-2"
          and r2.get("model_line") == "FABLE_CHECK" and r2.get("launch_message_check") == "MATCH"
          and r2.get("brief_pin_check") == "MATCH")
    arm("(R2) L2 dry build with fixture lexical pins: model claude-fable-5-2, line FABLE_CHECK; its real build's launch "
        "message check MATCH", "PASS", 0 if ok else 1,
        json.dumps({k: [d2.get(k), r2.get(k)] for k in ("model", "model_line", "launch_message_check",
                                                        "brief_pin_check")}))
    b1 = (m.hr / "BRIEF_L1_W1.md").read_text(encoding="utf-8")
    b2 = (m.hr / r2["brief"]).read_text(encoding="utf-8")
    t1 = ("the other lens on this part runs on claude-fable-5-2, blind to you, so the two are decorrelated by model "
          "and by method")
    t2 = ("the other lens on this part runs on claude-opus-5-5, blind to you, so the two are decorrelated by model "
          "and by method")
    r0 = "decorrelated by method and read order, not by model"
    pin_c = "`SP\\Rom\\owner_inputs\\owner_answers_2026-12-09c.md`"
    facts = {"L1_told_fable": b1.count(t1), "L2_told_opus": b2.count(t2), "r0_wording": [r0 in b1, r0 in b2],
             "L2_pins_c_read_whole": ("- %s: READ whole." % pin_c) in b2, "L1_names_c": "owner_answers_2026-12-09c.md" in b1,
             "L1_runs_on_opus": "You run on claude-opus-5-5 as a blind CHECKER" in b1,
             "L2_runs_on_fable": "You run on claude-fable-5-2 as a blind CHECKER" in b2}
    CHECKS.append({"r2_role_text_and_pins": facts})
    ok = (facts["L1_told_fable"] == 1 and facts["L2_told_opus"] == 1 and facts["r0_wording"] == [False, False]
          and facts["L2_pins_c_read_whole"] and not facts["L1_names_c"] and facts["L1_runs_on_opus"]
          and facts["L2_runs_on_fable"])
    arm("(R2) per-lens check role text (L1 told of Fable, L2 of Opus) and only the L2 brief pins the third answer file",
        "PASS", 0 if ok else 1, json.dumps(facts))
    opener = FABLE_CHECK_OPEN % "L2"
    message_swap_arm(m, "L2", "W1", r2, lambda t: fable_line_swap(t, opener, OPUS_SENTENCE),
                     "launch recorder: an L2 message carrying the OW-25 sentence is refused",
                     "does not name claude-fable-5-2")
    message_swap_arm(m, "L2", "W1", r2, lambda t: fable_line_swap(t, opener, BOSS_LINE_FIXTURE),
                     "(R2) launch recorder: an L2 message carrying a Fable BOSS line instead of its FABLE_CHECK line is "
                     "refused", "does not name claude-fable-5-2")
    message_swap_arm(m, "L2", "W1", r2,
                     lambda t: t.replace("owner_answers_2026-12-09c.md sha256 ", "owner_answers_2026-12-09x.md sha256 ", 1),
                     "(R2) launch recorder: an L2 FABLE_CHECK line that does not cite owner_answers_2026-12-09c.md is "
                     "refused", "does not cite owner_answers_2026-12-09c.md")


def lenses_rest(m):
    for p in PARTS[1:]:
        lane_chain(m, "L1", p, lens_doc("rom_review_l1_%s_a1" % p.lower(), "L1", p, []))
        lane_chain(m, "L2", p, lens_doc("rom_review_l2_%s_a1" % p.lower(), "L2", p, []), fixture=True)


def tb_chain(m):
    rc, out = build(m, "PBB", "A", fixture=True, extra=["--dry-run"], name=1)
    arm("PBB refused before the TB ruling is installed", "REFUSED", rc, out, "ruling_TB_BOOK.json is not installed")
    d = build(m, "TB", fixture=True, extra=["--dry-run"])
    arm("TB dry build (fixture questions) passes", "PASS", 0 if d.get("dry_run") and not d.get("missing_pins") else 1,
        json.dumps({k: d.get(k) for k in ("lane", "pins", "missing_pins", "rendered_sha256")}))
    r = build(m, "TB", fixture=True)
    must(launch(m, "TB", None, r), "launch TB")
    doc = jb({"attempt_id": "rom_review_tb_book_a1", "book": "Rom", "lane": "TB", "scope": "BOOK", "fixture": True,
              "class_rulings": [], "tooling_rulings": [], "notes_for_part_bosses": []})
    must(land(m, "rom_review_tb_book_a1", {"ruling_TB_BOOK.json": doc}), "land TB")
    must(install(m, "rom_review_tb_book_a1"), "install TB")


def pbb_chain(m):
    hr = m.hr
    for q in ("A", "B"):
        d = build(m, "PBB", q, fixture=True, extra=["--dry-run"])
        arm("PBB %s dry build (fixture L2, TB and lexical products) passes" % q, "PASS",
            0 if d.get("dry_run") and not d.get("missing_pins") else 1,
            json.dumps({k: d.get(k) for k in ("lane", "scope", "pins", "missing_pins", "seam_rows_carried")})[:280])
    t = hr / "_fixture_lexchanged_build.py"
    rc, out = run(m, t, "--lane", "PBB", "--part", "A", "--dry-run")
    arm("(b) PBB refused when LEXICAL_PINS changed since a part's L2 launched", "REFUSED", rc, out,
        "LEXICAL_PINS has changed since the L2 of W1")
    t.unlink()
    am = hr / "landed/ruling_TB_BOOK_NG2_amendment.json"
    keep = am.read_bytes()
    wb(am, keep + b"\n")
    rc, out = build(m, "PBB", "A", fixture=True, extra=["--dry-run"], name=1)
    arm("(S2) PBB refused when a class BOSS amendment is off its pin", "REFUSED", rc, out, "not its pin")
    wb(am, keep)
    build(m, "PBB", "A", fixture=True)          # built for the message and pin checks; never launched
    rb = build(m, "PBB", "B", fixture=True)
    must(launch(m, "PBB", "B", rb), "launch PBB B")
    rc, out = build(m, "PB", "W6", fixture=True, extra=["--dry-run"], name=1)
    arm("PB refused on a part a PBB execution in flight covers", "REFUSED", rc, out, "PBB execution in flight")
    att = "rom_review_pbb_b_a1"
    outs = {}
    for p in BATCHES["B"]:
        sb = synth_part(m, p)                    # H1: PBB's rulings rule the synthetic parts
        outs["ruling_PB_%s.json" % p] = jb(ruling("PB", p, "ACCEPT", sha(sb), expected=sha(sb), att=att))
    must(land(m, att, outs), "land PBB B")
    n0 = len(m.rec.read_bytes().splitlines())
    r = must(install(m, att), "install PBB B")
    n1 = len(m.rec.read_bytes().splitlines())
    ok = n1 - n0 == 4 and r.get("installed") == ["sp_durable/Rom/review/landed/ruling_PB_%s.json" % p
                                                 for p in BATCHES["B"]]
    arm("PBB B: four rulings installed by one receipt append, each at PB's path", "PASS", 0 if ok else 1, json.dumps(r))
    for p in BATCHES["B"]:
        rc, out = apply_on_synth(m, p, hr / ("landed/ruling_PB_%s.json" % p))   # H1
        arm("apply_part_ruling.py (unchanged) accepts PBB's ruling on %s (synthetic part)" % p, "PASS", rc, out)
    rc, out = build(m, "PB", "W6", fixture=True, extra=["--dry-run"], name=1)
    arm("PB refused on a part PBB ruled", "REFUSED", rc, out, "(PBB); PB re-rules only a part no PBB ruled")
    # the installer's twin of the order rule: a PB completion on W6, written into the mirror's receipts by hand
    pa = "rom_review_pb_w6_a1"
    lb = (m.sp / "Rom/writer/W6_rows.jsonl").read_bytes()
    body = jb(ruling("PB", "W6", "ACCEPT", sha(lb), expected=sha(lb), att=pa))
    wb(m.lo / pa / "ruling_PB_W6.json", body)
    forged = [{"schema": "m8_attempt_receipt.v1", "record_kind": "launch", "attempt_id": pa, "execution_id": pa + "#e1",
               "book": "Rom", "outcome": "RUNNING", "fixture": "written by the harness, not by a recorder"},
              {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Rom", "attempt_id": pa,
               "amends_execution_id": pa + "#e1", "outcome": "COMPLETED: fixture",
               "outputs": [{"path": str(m.lo / pa / "ruling_PB_W6.json"), "sha256": sha(body)}]}]
    wb(m.rec, m.rec.read_bytes() + b"".join(jb(x) for x in forged))
    rc, out = install(m, pa)
    arm("install: a PB ruling on a part PBB ruled refused", "REFUSED", rc, out, "PB may not rule that part")


def lane_chain(m, lane, part, doc, fixture=False):
    r = build(m, lane, part, fixture=fixture)
    must(launch(m, lane, part, r), "launch %s %s" % (lane, part))
    att = "rom_review_%s_%s_a1" % (lane.lower(), part.lower())
    must(land(m, att, {"%s_%s_%s.json" % ("lens" if lane in ("L1", "L2") else "ruling", lane, part): doc}),
         "land %s %s" % (lane, part))
    must(install(m, att), "install %s %s" % (lane, part))
    return r


def chain_w1_rulings(m):
    hr = m.hr
    lb = (m.sp / "Rom/writer/W1_rows.jsonl").read_bytes()
    # PB W1: FIXUP (built on the fixture-pinned builder: R1 (b))
    rpb = build(m, "PB", "W1", fixture=True)
    t = tamper_copy(m, "append_review_launch_row.py", "_fixture_tamper_fable_mark.py",
                    'FABLE_MARK_B = "owner_answers_2026-12-09b.md sha256 "', 'FABLE_MARK_B = "not in the message"')
    rc, out = launch(m, "PB", "W1", rpb, tool=t)
    arm("launch recorder: a Fable message that does not cite the second answer file refused (R1)", "REFUSED", rc, out,
        "does not cite owner_answers_2026-12-09b.md")
    t.unlink()
    must(launch(m, "PB", "W1", rpb), "launch PB W1")
    order = {"id": "FX-W1-01", "row_id": "W1-001", "fields": ["boundary_rationale"], "order": "fixture order",
             "exact_spans": [], "fact": "fixture", "verse": "1:1", "from_findings": ["L1-W1-001"]}
    pbr = ruling("PB", "W1", "FIXUP", sha(lb), orders=[order])
    must(land(m, "rom_review_pb_w1_a1", {"ruling_PB_W1.json": jb(pbr)}), "land PB W1")
    must(install(m, "rom_review_pb_w1_a1"), "install PB W1")
    rc, out = build(m, "PBB", "A", fixture=True, extra=["--dry-run"], name=1)
    arm("PBB refused on a batch with a part PB ruled", "REFUSED", rc, out, "was already ruled by")
    rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", hr / "landed/ruling_PB_W1.json")
    arm("applier: a FIXUP verdict refused", "REFUSED", rc, out, "never here (OW-40)")
    # FIXUP W1
    rfx = build(m, "FIXUP", "W1")
    message_swap_arm(m, "FIXUP", "W1", rfx, lambda t: t.replace(OPUS_SENTENCE, check_line_fixture("L2"), 1),
                     "(R2) launch recorder: a Fable line on FIXUP is refused", "does not name claude-opus-5-5")
    must(launch(m, "FIXUP", "W1", rfx), "launch FIXUP W1")
    rc, out = build(m, "FIXUP", "W1", extra=["--dry-run"], name=1)
    arm("second FIXUP refused (a receipt row exists)", "REFUSED", rc, out, "already has a receipt row")
    rc, out = build(m, "PB2", "W1", fixture=True, extra=["--dry-run"], name=1)
    arm("PB2 refused before the FIXUP rows are installed", "REFUSED", rc, out, "is not installed")
    sw1 = synth_part(m, "W1", high_first=True)   # H1: the FIXUP fixture returns the synthetic W1 part
    ch = {"attempt_id": "rom_review_fixup_w1_a1", "book": "Rom", "part": "W1", "fixture": True, "changes": [],
          "blocked": [{"order": "FX-W1-01", "why": "fixture: the rows returned are the H1 harness's synthetic W1 part"}]}
    must(land(m, "rom_review_fixup_w1_a1", {"fixup_W1_rows.jsonl": sw1, "fixup_W1_changes.json": jb(ch)}), "land FIXUP")
    must(install(m, "rom_review_fixup_w1_a1"), "install FIXUP W1")
    # PB2 W1: ACCEPT_WITH_CORRECTIONS, digest from the applier's --digest-only, then applied for real
    rpb2 = build(m, "PB2", "W1", fixture=True)
    must(launch(m, "PB2", "W1", rpb2), "launch PB2 W1")
    fx = (m.sp / "Rom/review/landed/W1_rows_fx1.jsonl").read_bytes()
    draft = m.lo / "pb2_draft.json"
    for nm, corr, needle in (("0 matches", {"row_id": "W1-001", "field": "confidence", "old": "nope", "new": "medium"},
                              "matches 0 times"),
                             ("2+ matches", {"row_id": "W1-001", "field": "boundary_rationale", "old": " ", "new": "  "},
                              "not 1"),
                             ("a span correction", {"row_id": "W1-001", "field": "span", "old": "x", "new": "y"},
                              "never moves a seam"),
                             ("an unknown row", {"row_id": "W1-999", "field": "confidence", "old": "high",
                                                 "new": "medium"}, "matches 0 rows")):
        wj(draft, ruling("PB2", "W1", "ACCEPT_WITH_CORRECTIONS", sha(fx), corr=[corr]))
        rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", draft, "--digest-only")
        arm("applier: %s refused" % nm, "REFUSED", rc, out, needle)
    good = {"row_id": "W1-001", "field": "confidence", "old": "high", "new": "medium"}
    wj(draft, ruling("PB2", "W1", "ACCEPT_WITH_CORRECTIONS", "0" * 64, corr=[good]))
    rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", draft, "--digest-only")
    arm("applier: a ruling on other rows refused", "REFUSED", rc, out, "rows_file.sha256 is not the digest")
    wj(draft, ruling("PB2", "W1", "ACCEPT_WITH_CORRECTIONS", sha(fx), corr=[good]))
    d = must(run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", draft, "--digest-only"), "digest-only")
    wj(draft, ruling("PB2", "W1", "ACCEPT_WITH_CORRECTIONS", sha(fx), corr=[good], expected="0" * 64))
    rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", draft)
    arm("applier: a result off expected_rows_sha256_after refused", "REFUSED", rc, out, "not expected_rows_sha256_after")
    final = ruling("PB2", "W1", "ACCEPT_WITH_CORRECTIONS", sha(fx), corr=[good], expected=d["result_sha256"])
    wj(draft, final)
    rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", draft)
    arm("applier: a ruling that is not the installed copy refused", "REFUSED", rc, out, "must be the installed")
    must(land(m, "rom_review_pb2_w1_a1", {"ruling_PB2_W1.json": jb(final)}), "land PB2 W1")
    must(install(m, "rom_review_pb2_w1_a1"), "install PB2 W1")
    rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", hr / "landed/ruling_PB2_W1.json")
    arm("applier: ACCEPT_WITH_CORRECTIONS on the W1 rows, validator GREEN, accepted written (synthetic part)", "PASS",
        rc, out)
    CHECKS.append({"applier_W1": jout(out)})
    rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", hr / "landed/ruling_PB2_W1.json")
    arm("applier: a re-run with the same bytes is a no-op (synthetic part)", "PASS", rc, out)
    # RC W1: an orchestrator byte fix on the accepted rows (fixture), built and checked; not launched
    acc = (m.sp / "Rom/review/accepted/W1_rows.jsonl").read_bytes()
    fixed = acc.replace(b'"confidence": "medium"', b'"confidence": "low"', 1)
    wb(m.sp / "Rom/review/byte_fix/W1_rows_fixed.jsonl", fixed)
    wj(m.sp / "Rom/review/byte_fix/W1_fix.json", {"part": "W1", "fixture": True, "changes": [
        {"row_id": "W1-001", "field": "confidence", "old": "medium", "new": "low", "fact": "fixture"}]})
    rrc = build(m, "RC", "W1")
    message_swap_arm(m, "RC", "W1", rrc, lambda t: t.replace(OPUS_SENTENCE, check_line_fixture("L2"), 1),
                     "(R2) launch recorder: a Fable line on RC is refused", "does not name claude-opus-5-5")


def chain_rest(m):
    for p in BATCHES["A"][1:]:   # W6-W9 were ruled by PBB B
        sb = synth_part(m, p)                    # H1: PB rules the synthetic part
        lane_chain(m, "PB", p, jb(ruling("PB", p, "ACCEPT", sha(sb), expected=sha(sb))), fixture=True)
        must(apply_on_synth(m, p, m.hr / ("landed/ruling_PB_%s.json" % p)), "apply PB %s (synthetic part)" % p)
    # S2: BB needs a GREEN whole-book record of exactly the accepted rows, and follows supplements
    wbk = m.sp / "Rom/review/whole_book_checks.v1.json"
    joined = b"".join((m.sp / ("Rom/review/accepted/%s_rows.jsonl" % p)).read_bytes() for p in ["W%d" % i for i in range(1, 10)])
    rc, out = build(m, "BB", fixture=True, extra=["--dry-run"], name=1)
    arm("(S2) BB refused with no whole-book record", "REFUSED", rc, out, "no whole-book check record")
    for nm, rec, needle in (
            ("of other rows", {"combined_sha256": Z64, "tiling": "GREEN", "suite_hard_status": "GREEN"}, "not of the accepted rows"),
            ("with the suite RED", {"combined_sha256": sha(joined), "tiling": "GREEN", "suite_hard_status": "RED"}, "are not GREEN"),
            ("with the tiling RED", {"combined_sha256": sha(joined), "tiling": "RED", "suite_hard_status": "GREEN"}, "are not GREEN")):
        wj(wbk, rec)
        rc, out = build(m, "BB", fixture=True, extra=["--dry-run"], name=1)
        arm("(S2) BB refused on a whole-book record %s" % nm, "REFUSED", rc, out, needle)
    wj(wbk, {"combined_sha256": sha(joined), "tiling": "GREEN", "suite_hard_status": "GREEN"})
    am = m.sp / "Rom/review/landed/ruling_TB_BOOK_NG2_amendment.json"
    keep = am.read_bytes()
    wb(am, keep + b"\n")
    rc, out = build(m, "BB", fixture=True, extra=["--dry-run"], name=1)
    arm("(S2) BB refused when a class BOSS amendment is off its pin", "REFUSED", rc, out, "not its pin")
    wb(am, keep)
    tbf = m.sp / "Rom/review/landed/ruling_TB_BOOK.json"
    keep = tbf.read_bytes()
    wb(tbf, keep + b"\n")
    rc, out = build(m, "BB", fixture=True, extra=["--dry-run"], name=1)
    arm("(S2) BB refused when the class BOSS's ruling has no install row at its digest", "REFUSED", rc, out,
        "ruling_TB_BOOK.json has no install row")
    wb(tbf, keep)
    rb = build(m, "BB", fixture=True)
    must(launch(m, "BB", None, rb), "launch BB")


def message_static_chunks(m):
    code = ("import sys, json; sys.path.insert(0, r'%s'); import build_launch; print(json.dumps(build_launch.MESSAGE))"
            % (m.sp / "Rom/phase0_lanes"))
    p = subprocess.run([sys.executable, "-B", "-c", code], cwd=str(m.sp), capture_output=True, text=True,
                       encoding="utf-8", env=ENV)
    msg = json.loads(p.stdout.strip().splitlines()[-1])
    return [lit for lit, _, _, _ in string.Formatter().parse(msg) if lit]


def final_checks(m):
    chunks = message_static_chunks(m)
    seen = set()
    for b in BUILDS:
        key = (b.get("lane"), b.get("scope")) if b.get("lane") == "PBB" else b.get("lane")
        if not b.get("brief") or b["scope"] not in ("W1", "BOOK", "A", "B") or key in seen:
            continue
        seen.add(key)
        br, ms = m.hr / b["brief"], m.hr / b["message"]
        rc1, o1 = run(m, m.sp / "campaign/_launch_message_check.py", "--book", "Rom", "--message", ms)
        rc2, o2 = run(m, m.sp / "campaign/_brief_pin_check.py", "--brief", br)
        text = ms.read_text(encoding="utf-8")
        fable = b["model"] == "claude-fable-5-2"
        n_opus = text.count(OPUS_SENTENCE)
        back = text
        both = True
        if fable:   # R2: a BOSS line, or for a FABLE_CHECK lane its check line, which also cites the third answer
            check = b.get("model_line") == "FABLE_CHECK"
            i = text.find(FABLE_CHECK_OPEN % b["lane"] if check else FABLE_BOSS_OPEN)
            if i < 0:
                both = False
            else:
                j = text.index("(OW-25).", i) + len("(OW-25).")
                line = text[i:j]
                both = ("owner_answers_2026-12-09.md sha256 " in line and "owner_answers_2026-12-09b.md sha256 " in line
                        and (not check or ("owner_answers_2026-12-09c.md sha256 " in line
                                           and '"Fable as 2nd lens (Recommended)"' in line)))
                back = text[:i] + OPUS_SENTENCE + text[j:]
        pos, order_ok = 0, True
        for c in chunks:
            k = back.find(c, pos)
            if k < 0:
                order_ok = False
                break
            pos = k + len(c)
        row = {"lane": b["lane"], "scope": b["scope"], "brief": b["brief"], "message": b["message"],
               "model": b["model"], "model_line": b.get("model_line"),
               "launch_message_check": jout(o1).get("verdict"), "gaps": jout(o1).get("gaps"),
               "brief_pin_check": jout(o2).get("verdict"), "pins": jout(o2).get("pins"),
               "opus_sentence_count": n_opus, "message_equals_MESSAGE_but_the_model_sentence": order_ok,
               "fable_line_cites_both_answer_files": both if fable else None,
               "seam_rows_carried": [x["edge"] for x in b.get("seam_rows_carried") or []]}
        CHECKS.append(row)
        ok = (row["launch_message_check"] == "MATCH" and row["brief_pin_check"] == "MATCH" and order_ok
              and n_opus == (0 if fable else 1) and both)
        arm("lane %s on %s: message MATCH, pin check MATCH, MESSAGE intact but the model sentence" % (b["lane"],
            b["scope"]), "PASS", 0 if ok else 1, json.dumps(row)[:280])


def s1_supplement_arms(a, m):
    """S1: supplements (apply_part_ruling.py), install_supplement.py and make_class_sweeps.py, in a third mirror inside
    the first (<mirror>/_s1_supplements/mirror/M8_fable), on a synthetic W2 part ruled ACCEPT by PB."""
    n0 = len(BUILDS)
    r = setup(argparse.Namespace(src=a.src, tooling=a.tooling, result=a.result,
                                 mirror=str(m.root / "_s1_supplements" / "mirror" / "M8_fable")))
    P, hr = "W2", r.hr
    lane_chain(r, "L1", P, lens_doc("rom_review_l1_w2_a1", "L1", P, []))
    lane_chain(r, "L2", P, lens_doc("rom_review_l2_w2_a1", "L2", P, []), fixture=True)
    sb = synth_part(r, P)
    lane_chain(r, "PB", P, jb(ruling("PB", P, "ACCEPT", sha(sb), expected=sha(sb))), fixture=True)
    wb(r.sp / "Rom/writer/W2_rows.jsonl", sb)     # the builder is not used again in this mirror
    tb = jb({"book": "Rom", "lane": "TB", "scope": "BOOK", "fixture": True,
             "class_rulings": [{"class_id": "A"}, {"class_id": "N"}]})
    wb(hr / "landed/ruling_TB_BOOK.json", tb)
    wb(r.rec, r.rec.read_bytes() + jb({"schema": "m8_attempt_receipt.v1", "record_kind": "install", "book": "Rom",
                                        "attempt_id": "rom_review_tb_book_a1",
                                        "installed_path": "sp_durable/Rom/review/landed/ruling_TB_BOOK.json",
                                        "output_sha256": sha(tb), "fixture": "written by hand (S1 harness)"}))
    rl = hr / ("landed/ruling_PB_%s.json" % P)
    ag = json.loads((r.sp / "Rom/rom_device_inventory.json").read_text(encoding="utf-8"))["attribution"]["greek"]
    short = ag.rsplit("; ", 1)[0]
    rows = [json.loads(x) for x in sb.decode("utf-8").splitlines()]
    r0 = rows[0]
    c, v = r0["span"].split("-")[0].split(".")[1:]
    damage = [{"row_id": r0["decision_id"], "field": "device_notes", "old": ag, "new": short + " (EXTRACTED)."},
              {"row_id": r0["decision_id"], "field": "boundary_evidence_refs", "old": r0["boundary_evidence_refs"],
               "new": ["rp:Rom.%s.%s [WARRANT-onset:near] (onset signal) (EXTRACTED)" % (c, v)]
               + r0["boundary_evidence_refs"][1:]}]

    def supp(k, base, corr, expected=Z64, kind="boss_amendment", author="rom_review_pb_w2_a1#e1", authority=None):
        return {"schema": "rom_ruling_supplement.v1", "book": "Rom", "part": P, "follows_lane": "PB", "k": k,
                "kind": kind, "author": author, "authority": authority or {"cures": [
                    "fixture: a BOSS amendment (S1 harness) that sets up the class A and N damage the sweep cures"]},
                "base_rows_sha256": base, "corrections_in_order": corr, "expected_rows_sha256_after": expected}
    d1 = r.lo / "s1_draft_k1.json"
    wj(d1, supp(1, sha(sb), damage))
    rc, out = run(r, hr / "apply_part_ruling.py", "--part", P, "--ruling", rl, "--digest-only")
    j = jout(out)
    arm("(S1) applier with no supplement: --digest-only prints exactly R0's keys", "PASS",
        0 if rc == 0 and set(j) == {"verdict", "writes", "part", "lane", "corrections_applied", "result_sha256",
                                   "equals_expected"} else 1, out)
    d = must(run(r, hr / "apply_part_ruling.py", "--part", P, "--ruling", rl, "--digest-only", "--supplement", d1),
             "S1 digest-only with a draft supplement")
    arm("(S1) --digest-only --supplement prints each stage's digest and writes nothing", "PASS",
        0 if len(d.get("supplements") or []) == 1 and d.get("final_sha256") and dir_absent(hr / "accepted") else 1,
        json.dumps(d)[:280])
    good1 = supp(1, sha(sb), damage, expected=d["final_sha256"])
    wj(d1, good1)

    def inst(path, dry=False):
        return run(r, hr / "install_supplement.py", "--supplement", path, "--expect-before", rec_sha(r),
                   *(["--dry-run"] if dry else []))
    bad = r.lo / "s1_bad.json"
    for nm, obj, needle in (
            ("a wrong base digest", supp(1, Z64, damage, d["final_sha256"]), "base_rows_sha256 is not the chain digest"),
            ("a wrong expected digest", supp(1, sha(sb), damage, Z64), "not expected_rows_sha256_after"),
            ("a gap in k (k=2 with no k=1)", supp(2, sha(sb), damage, d["final_sha256"]), "not the next free number"),
            ("a span correction in a supplement", supp(1, sha(sb), [{"row_id": r0["decision_id"], "field": "span",
                                                                    "old": r0["span"], "new": r0["span"]}],
                                                       d["final_sha256"]), "never moves a seam"),
            ("an amendment whose author has no landing row", supp(1, sha(sb), damage, d["final_sha256"],
                                                                  author="rom_review_pb_w9_a1#e1"), "no landing row")):
        wj(bad, obj)
        rc, out = inst(bad)
        arm("(S1) install_supplement: %s refused" % nm, "REFUSED", rc, out, needle)
    wj(bad, supp(1, sha(sb), [{"row_id": r0["decision_id"], "field": "span", "old": r0["span"], "new": "x"}]))
    rc, out = run(r, hr / "apply_part_ruling.py", "--part", P, "--ruling", rl, "--digest-only", "--supplement", bad)
    arm("(S1) applier --digest-only: a span correction in a draft supplement refused", "REFUSED", rc, out,
        "never moves a seam")
    # orchestrator insert (parent condition 4): a sweep may not correct a field outside its declared kind
    swp = supp(1, sha(sb), [{"row_id": r0["decision_id"], "field": "boundary_rationale",
                             "old": r0["boundary_rationale"], "new": r0["boundary_rationale"] + " x"}],
               sha((json.dumps(dict(r0, boundary_rationale=r0["boundary_rationale"] + " x"), ensure_ascii=False) + "\n"
                    + sb.decode("utf-8").split("\n", 1)[1]).encode("utf-8")), kind="orchestrator_sweep", author="orchestrator",
               authority={"tb_class_ids": ["A"], "tb_ruling_sha256": sha(tb)})
    wj(bad, swp)
    rc, out = inst(bad)
    arm("(S1) install_supplement: a sweep correcting a field outside its kind refused", "REFUSED", rc, out,
        "device_notes and boundary_evidence_refs only")
    rc, out = run(r, hr / "apply_part_ruling.py", "--part", P, "--ruling", rl, "--digest-only", "--supplement", bad)
    arm("(S1) applier --digest-only: a sweep correcting a field outside its kind refused", "REFUSED", rc, out,
        "device_notes and boundary_evidence_refs only")
    # the pin guard for another book: a fixture book with an in-flight lane whose brief pins the destination
    fbd = r.sp / "Fixturebook"
    wb(fbd / "_fixture_brief.md", b"| input | sha256 |\n|---|---|\n| `SP\\Rom\\review\\landed\\supplement_PB_W2_1.json` | `"
       + b"0" * 64 + b"` |\n")
    wb(fbd / "fixturebook_attempt_receipts.jsonl", jb({
        "schema": "m8_attempt_receipt.v1", "record_kind": "launch", "attempt_id": "fixturebook_inflight_a1",
        "execution_id": "fixturebook_inflight_a1#e1", "brief": "sp_durable/Fixturebook/_fixture_brief.md",
        "outcome": "RUNNING"}))
    rc, out = inst(d1)
    arm("(S1) install_supplement: a pin guard not CLEAR for another book refused", "REFUSED", rc, out,
        "not CLEAR for book Fixturebook")
    for f in ("_fixture_brief.md", "fixturebook_attempt_receipts.jsonl"):
        (fbd / f).unlink()
    fbd.rmdir()
    # applier: a file with no install row; an install row with no file
    s1f = hr / "landed/supplement_PB_W2_1.json"
    wb(s1f, d1.read_bytes())
    rc, out = run(r, hr / "apply_part_ruling.py", "--part", P, "--ruling", rl)
    arm("(S1) applier: a supplement file with no install row refused", "REFUSED", rc, out, "has no install row")
    s1f.unlink()
    keep = r.rec.read_bytes()
    wb(r.rec, keep + jb({"schema": "m8_attempt_receipt.v1", "record_kind": "install", "book": "Rom",
                         "installed_path": "sp_durable/Rom/review/landed/supplement_PB_W2_1.json",
                         "output_sha256": sha(d1.read_bytes()), "fixture": "install row with no file (S1 harness)"}))
    rc, out = run(r, hr / "apply_part_ruling.py", "--part", P, "--ruling", rl)
    arm("(S1) applier: an install row for a supplement with no file refused", "REFUSED", rc, out, "with no file")
    wb(r.rec, keep)
    # install k=1 (dry run, then for real)
    rc, out = inst(d1, dry=True)
    arm("(S1) install_supplement --dry-run passes and writes nothing", "PASS",
        rc if dir_absent(s1f) and rec_sha(r) == sha(keep) else 1, out)
    rc, out = inst(d1)
    arm("(S1) install_supplement: the amendment k=1 installed", "PASS", rc, out)
    wb(hr / "landed/supplement_PB_W2_3.json", d1.read_bytes())
    rc, out = run(r, hr / "apply_part_ruling.py", "--part", P, "--ruling", rl)
    arm("(S1) applier: a gap in k (k=3 with no k=2) refused", "REFUSED", rc, out, "a gap in k")
    (hr / "landed/supplement_PB_W2_3.json").unlink()
    # the class sweep on the installed chain
    sw = r.lo / "s1_sweep_k2.json"
    tn = tamper_copy(r, "make_class_sweeps.py", "_fixture_class_n_on.py", "CLASS_N = False\n", "CLASS_N = True\n")
    rc, out = run(r, hr / "make_class_sweeps.py", "--part", P, "--lane", "PB", "--out", r.lo / "s1_default.json")
    j = jout(out)
    arm("(N3) make_class_sweeps: the installed tool changes no tag (one A line, no N swap)", "PASS",
        0 if rc == 0 and (j.get("counts") or {}).get("n_swapped") == 0 and (j.get("counts") or {}).get("a_rows_changed") == 1
        and "boundary_evidence_refs" not in {c["field"] for c in json.loads((r.lo / "s1_default.json").read_text(
            encoding="utf-8"))["corrections_in_order"]} else 1, out)
    t = tamper_copy(r, "_fixture_class_n_on.py", "_fixture_tamper_sweep_flipflop.py",
                    "            want = correct_side(t.group(1), single, s, e, seam)\n",
                    "            want = {\"near\": \"far\", \"far\": \"near\"}[t.group(2)]\n")
    rc, out = run(r, t, "--part", P, "--lane", "PB", "--out", r.lo / "s1_never.json")
    arm("(S1) make_class_sweeps: a sweep that is not idempotent refused", "REFUSED", rc, out, "not idempotent")
    t.unlink()
    st = (r.lo / "s1_stage_bad_form.jsonl")
    bad_rows = sb.replace(json.dumps(ag, ensure_ascii=False)[1:-1].encode("utf-8"),
                          (short + " (MEASURED).").encode("utf-8"), 1)
    wb(st, bad_rows)
    rc, out = run(r, hr / "make_class_sweeps.py", "--part", P, "--lane", "PB", "--out", r.lo / "s1_never.json",
                  "--rows", st, "--k", "1")
    arm("(S1) make_class_sweeps: an attribution form outside the eight refused by row id", "REFUSED", rc, out,
        "not one of the eight measured forms")
    rc, out = run(r, tn, "--part", P, "--lane", "PB", "--out", sw)
    tn.unlink()
    j = jout(out)
    arm("(S1) make_class_sweeps: the sweep emits k=2 (one N swap, one A line), proved by apply()", "PASS",
        0 if rc == 0 and j.get("k") == 2 and (j.get("counts") or {}).get("n_swapped") == 1
        and (j.get("counts") or {}).get("a_rows_changed") == 1 else 1, out)
    CHECKS.append({"s1_sweep": j})
    sj = json.loads(sw.read_text(encoding="utf-8"))
    wj(bad, dict(sj, authority={"tb_class_ids": ["A", "N"], "tb_ruling_sha256": Z64}))
    rc, out = inst(bad)
    arm("(S1) install_supplement: a sweep whose authority is not the installed TB ruling refused", "REFUSED", rc, out,
        "authority.tb_ruling_sha256")
    rc, out = inst(sw)
    arm("(S1) install_supplement: the sweep k=2 installed (a chain of two)", "PASS", rc, out)
    rc, out = run(r, hr / "make_class_sweeps.py", "--part", P, "--lane", "PB", "--out", r.lo / "s1_never.json")
    arm("(S1) make_class_sweeps: a second run on the installed chain emits no correction (idempotent)", "PASS",
        0 if rc == 0 and jout(out).get("verdict") == "NO_CORRECTION" and dir_absent(r.lo / "s1_never.json") else 1, out)
    rc, out = run(r, hr / "apply_part_ruling.py", "--part", P, "--ruling", rl)
    j = jout(out)
    arm("(S1) applier: ruling + a chain of two supplements, validator GREEN, accepted written", "PASS",
        0 if rc == 0 and j.get("verdict") == "ACCEPTED" and len(j.get("supplements_applied") or []) == 2 else 1, out)
    CHECKS.append({"s1_applier": j})
    rc, out = run(r, hr / "apply_part_ruling.py", "--part", P, "--ruling", rl)
    arm("(S1) applier: a re-run over the same chain is a no-op", "PASS", rc, out)
    # S2: the BB builder's final_rows follows the supplement chain
    fr = r.lo / "s2_final_rows.py"
    wb(fr, ("import sys\nsys.path.insert(0, r'%s')\nimport build_review_launch as B\n"
            "print(B.final_rows('W2', B.receipts()))\n" % hr).encode("utf-8"))
    rc, out = run(r, fr)
    arm("(S2) final_rows: a part with two supplements is read at the chain's end, both pinned", "PASS",
        0 if rc == 0 and "supplement_PB_W2_1.json" in out and "supplement_PB_W2_2.json" in out else 1, out)
    acc2 = hr / "accepted/W2_rows.jsonl"
    keep = acc2.read_bytes()
    wb(acc2, sb)
    rc, out = run(r, fr)
    arm("(S2) final_rows: accepted rows that are not the chain's end refused", "REFUSED", rc, out,
        "not at its final ruling's expected digest")
    wb(acc2, keep)
    s2p = hr / "landed/supplement_PB_W2_2.json"
    k2, kr = s2p.read_bytes(), r.rec.read_bytes()
    wb(s2p, jb(dict(json.loads(k2.decode("utf-8")), base_rows_sha256=Z64)))
    wb(r.rec, kr.replace(sha(k2).encode(), sha(s2p.read_bytes()).encode()))
    rc, out = run(r, fr)
    arm("(S2) final_rows: a supplement that does not start from the result before it refused", "REFUSED", rc, out,
        "does not start from the result before it")
    wb(s2p, k2)
    wb(r.rec, kr)
    CHECKS.append({"s1_mirror": str(r.root), "receipts_sha256": rec_sha(r)})
    del BUILDS[n0:]


def s1_pin_check(m):
    """S1: every file S1 adds or changes is pinned here; a drifted copy stops the run."""
    for n, d in S1_PINS.items():
        got = sha((m.hr / n).read_bytes())
        if got != d:
            raise SystemExit("HARNESS STOP: S1 file %s is at %s, not its pin" % (n, got[:12]))
        CHECKS.append({"s1_pin": n, "sha256": got})


def main():
    ap = argparse.ArgumentParser()
    for k in ("--src", "--mirror", "--tooling", "--result"):
        ap.add_argument(k, required=True)
    a = ap.parse_args()
    t0 = time.time()
    m = setup(a)
    s1_pin_check(m)           # S1
    refusal_arms_early(m)
    r1_early_arms(m)
    r2_arms_early(m)
    chain_w1_lenses(m)
    lenses_rest(m)
    tb_chain(m)
    pbb_chain(m)
    chain_w1_rulings(m)
    chain_rest(m)
    real_rows_arms(a, m)      # H1
    s1_supplement_arms(a, m)  # S1
    final_checks(m)
    res = {"harness": "_test_review_tooling_rom.py", "mirror": str(m.root), "seconds": round(time.time() - t0, 1),
           "arms": ARMS, "arms_ok": sum(x["result"] == "OK" for x in ARMS), "arms_total": len(ARMS),
           "builds": [{k: b.get(k) for k in ("lane", "scope", "model", "model_line", "brief", "brief_sha256",
                                             "message", "message_sha256", "brief_pin_check", "launch_message_check",
                                             "pins", "fixture_builder")} for b in BUILDS],
           "checks": CHECKS, "receipts_sha256": rec_sha(m),
           "receipt_rows": len(m.rec.read_bytes().decode("utf-8").splitlines()),
           "synthetic": ["M8 ledger", "grader_models.v1.json", "REVIEWER_CONTINUATION_CONTRACT.v1.md",
                         "suite members " + ", ".join(SUITE_SYNTH), "Rom/writer_lanes/BRIEF_W1.md",
                         "the lexical outputs (JSON lines, ref and witness keys)", "BB and TB questions files",
                         "every lane deliverable and ruling", "the W1 byte fix and its record",
                         "the PB W6 launch and completion rows written into the mirror's receipts by hand",
                         "R2: launch messages with one model line edited (restored after each refusal arm)",
                         "R2: owner_answers_2026-12-09c.md with its answer text removed, then removed (restored at its pin)",
                         "R2: builder copies with a prefilled TB_QUESTIONS and with two BB_QUESTIONS lines",
                         "H1: synthetic parts W1..W9 (<mirror>/_synthetic/), each GREEN under the mirror validator, "
                         "swapped in at the mirror's Rom/writer/<P>_rows.jsonl only while the applier runs",
                         "H1: the FIXUP W1 fixture returns the synthetic W1 part",
                         "H1: fixture lexical products at the installed LEXICAL_PINS paths, re-digested in a builder copy",
                         "H1: a second mirror (<mirror>/_real_rows/) for the real-rows applier arms",
                         "S1: a third mirror (<mirror>/_s1_supplements/) with a synthetic W2 part left standing at its "
                         "writer rows after PB's install, a fixture TB ruling with a hand-written install row, a "
                         "fixture BOSS amendment that damages one row's attribution line and onset tag, a fixture "
                         "book Fixturebook with an in-flight lane, and hand-placed supplement files and install rows "
                         "(each removed after its refusal arm)"]}
    wj(Path(a.result), res)
    print(json.dumps({"arms_ok": res["arms_ok"], "arms_total": res["arms_total"], "seconds": res["seconds"],
                      "fails": [x["arm"] for x in ARMS if x["result"] != "OK"]}))
    return 0 if res["arms_ok"] == res["arms_total"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
