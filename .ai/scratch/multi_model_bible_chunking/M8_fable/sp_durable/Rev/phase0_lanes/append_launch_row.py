#!/usr/bin/env python3
"""Append the launch receipt of one Revelation Phase 0 lane to SP/Rev/rev_phase0_attempt_receipts.jsonl.

Ported 2026-12-09 from Rom/phase0_lanes/append_launch_row.py (itself from John's and 1Cor's); only the book constants, the lane
descriptions and the scratch path changed. That file was ported 2026-10-14 from Dan/phase0_lanes/append_launch_row.py; the refusal rules are Daniel's, unchanged. The row takes the
shape of Daniel's launch rows (m8_attempt_receipt.v1), plus the launch-message file and its sha256 (ledger E-62). The
lane's runtime id goes in agent_id, never in parent_agent_id, which holds "orchestrator" (ledger E-63). The orders field
names OW-36, the owner's grant for this book, in place of Daniel's OW-11 exception. It refuses unless all of the
following hold:
  - the brief is at --brief-sha;
  - the message file is at --message-sha, and `_launch_message_check.py --book Rev` still returns MATCH on it;
  - the pin guard is CLEAR on the receipts file;
  - the receipts file is at --expect-before (ABSENT for the first row);
  - the execution has no launch row yet;
  - for --execution N > 1, execution N-1 has a launch row AND a landing row (one the pin guard's lands() accepts).
It appends under an exclusive lock with an atomic replace and a post-write check.

usage: append_launch_row.py --lane D|T2|T1|T3|S|C1|C2|T4|W0|K1|K2|DA1|DA2|DB|TA1|TA2|TB|SB|WR|T1A1|T1A2|T1B|T3A1|T3A2|T3B|WRA1|WRA2|WRB|FX|FXA1|FXA2|FXB|KB|W0A1|W0A2|W0B|NC|R0|R0A1|R0A2|R0B|LP1|LP2 --agent-id ID --brief-sha SHA --message-sha SHA --expect-before SHA|ABSENT
                            --launched-at ISO [--execution N --retry-reason TEXT]
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SP = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(SP / "campaign"))
from _inflight_pin_guard import lands  # noqa: E402  one landing rule, shared with the pin guard
REC = SP / "Rev" / "rev_phase0_attempt_receipts.jsonl"
SCR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0"
LANES = {
    "D": ("rev_p0_device_inventory_a1", "device_inventory",
          "Revelation device inventory: port Romans' builder to a self-asserting Revelation builder measured on RP and "
          "SBLGNT, and write rev_device_inventory.json (zero ref offset but not identity: SBLGNT prints 12:18 as its own "
          "verse and opens 13:1 with the remainder of WEB/RP 13:1; citation_sweep device-arm constants; DEVICE_NO_ONSET with its reason). Builds in "
          "OUT only; installs nothing"),
    "T2": ("rev_p0_toolport_t2_a1", "toolport_t2",
           "write the base spec for the orchestrator's _adapt_tools_rev.py, classify fourteen Revelation tools as "
           "token-portable, portable with a logic change or Greek-bound, port the portable ones to residual 0 "
           "(resolving every identity line for Revelation's non-identity numbering), and test them in an OUT mirror. Stages "
           "in OUT only; installs nothing"),
    "T1": ("rev_p0_toolport_t1_a1", "toolport_t1",
           "port citation_sweep.py and its test (_test_tools_rev.py, from _test_tools_rom.py) through an extra spec "
           "for the installed adapter, with the device arm bound to rev_device_inventory.json and the 12:18 and "
           "13:1 zones honoured; test in an OUT mirror. Stages in OUT only; installs nothing"),
    "T3": ("rev_p0_toolport_t3_a1", "toolport_t3",
           "port check_marks.py, normalize_greek_in_json.py and run_validator_suite.py through an extra spec for the "
           "installed adapter: three never-conflated mark types (RP pilcrows, WEB paragraph starts, SBLGNT sign sites) "
           "with SBLGNT's extra verse 12:18 and its split 13:1; write _test_marks_tools_rev.py; test in an OUT mirror. Stages in OUT only; "
           "installs nothing"),
    "S": ("rev_strategy_a1", "book_strategy",
          "write book_strategy_Rev.md and strategy_plan_Rev.json in the controlling role (Fable ARCHITECT, OW-42): "
          "test the rival macro-structures against the bytes, byte-anchor the parents, tile the writer parts, cover the "
          "prepared scrutiny targets and the device review items, record the lens count (OW-19), and validate with "
          "_validate_strategy_rev.py. Writes in OUT only"),
    "C1": ("rev_strategy_check_c1_a1", "strategy_check_c1",
           "blind Fable strategy check lane 1 of 2 (OW-19), by the bytes: re-measure every fact the candidate strategy states. "
           "Writes in OUT only"),
    "C2": ("rev_strategy_check_c2_a1", "strategy_check_c2",
           "blind Fable strategy check lane 2 of 2 (OW-19), text first: a pre-registered reading of the book, then the "
           "candidate tested against it. Writes in OUT only"),
    "T4": ("rev_p0_toolkit_t4_a1", "toolkit_t4",
           "port gen_toolkit_rom.py and _toolkit_selfcheck.py onto Revelation: every TOOLKIT.md figure computed and "
           "asserted from the Revelation bytes and artifacts; run both in an OUT mirror and prove the selfcheck fails on "
           "three broken copies. Writes in OUT only; installs nothing"),
    "W0": ("rev_writer_tooling_w0_a1", "writer_tooling_w0",
           "port Romans' writer tooling onto Revelation: the part validator with the Revelation §10 arms and its must-fail "
           "harness, the writer brief template and builder, and the writer receipt scripts; prove them in an OUT mirror. "
           "Writes in OUT only; installs nothing"),
    "K1": ("rev_toolkit_review_k1_a1", "toolkit_review_k1",
           "blind Fable toolkit review lane 1 of 2 (OW-19), by the bytes: re-measure every figure, absence and rule "
           "TOOLKIT.md states against the witnesses and Phase 0 artifacts. Writes in OUT only"),
    "K2": ("rev_toolkit_review_k2_a1", "toolkit_review_k2",
           "blind Fable toolkit review lane 2 of 2 (OW-19), by the code: check every tool contract TOOLKIT.md states against "
           "the tools' source, running no pinned file (E-67). Writes in OUT only"),
}
# Per-lane producer and catcher. Every lane must have an explicit entry: until 2026-10-15 these tables were empty and a
# default naming the toolkit port was written for every lane, so the D (device inventory) and S (strategy) launch rows
# recorded a wrong producer and catcher (corrected by amendment rows; E-75 candidate).
_PORT = "this lane (Revelation Phase 0 toolkit port)"
_PORT_CATCH = ("the orchestrator's review and install gates; the two blind toolkit review lanes (OW-19); Fable at the "
               "campaign-end review (OW-28)")
_CHECK = ("a Fable BOSS lane ruling on the two blind check lanes (OW-42), every correction byte-verified by the "
          "orchestrator before applying it; Fable at the campaign-end review (OW-28)")
PRODUCER = {"D": "this lane (Revelation device inventory)", "T2": _PORT, "T1": _PORT, "T3": _PORT,
            "S": "this lane (Revelation book strategy, controlling role: Fable ARCHITECT, OW-42)",
            "C1": "this lane (Revelation strategy check, bytes)",
            "C2": "this lane (Revelation strategy check, text first)"}
CATCHER = {"D": "the orchestrator's landing review; the strategy check lane that re-measures every device count the "
                "strategy cites (OW-19); Fable at the campaign-end review (OW-28)",
           "T2": _PORT_CATCH, "T1": _PORT_CATCH, "T3": _PORT_CATCH,
           "S": "_validate_strategy_rev.py and the orchestrator's landing re-run; the two blind Fable strategy check lanes (OW-19) and a Fable BOSS ruling (OW-42); "
                "Fable at the campaign-end review (OW-28)", "C1": _CHECK, "C2": _CHECK}
_KCHECK = ("a Fable BOSS lane ruling on the two blind toolkit review lanes (OW-42), every correction "
           "byte-verified by the orchestrator before applying it; Fable at the campaign-end review (OW-28)")
PRODUCER.update({"K1": "this lane (Revelation toolkit review, bytes)",
                 "K2": "this lane (Revelation toolkit review, code)"})
CATCHER.update({"K1": _KCHECK, "K2": _KCHECK})
PRODUCER.update({"W0": "this lane (Revelation writer tooling port)"})
CATCHER.update({"W0": "the orchestrator's landing review (harness and builder re-run on the real tree); the writer lanes' own validator runs and the review rounds; Fable at the campaign-end review (OW-28)"})
PRODUCER.update({"T4": "this lane (Revelation toolkit generator and selfcheck port)"})
CATCHER.update({"T4": "the orchestrator's landing review (re-run of the generator and the selfcheck on the real artifacts); the two blind toolkit review lanes K1/K2 (OW-19); Fable at the campaign-end review (OW-28)"})
# OW-42 (2026-12-09): Fable check lanes for landed Opus work. MODEL is per lane (default claude-opus-5-5).
LANES.update({
    "DA1": ("rev_p0_d_accept_da1_a1", "d_accept_da1",
            "blind Fable check lane 1 of 2 (OW-19, OW-42), by the bytes: re-run lane D's builder on SP\\Rev into OUT and "
            "re-measure every count, list and claim of its inventory and report. Writes in OUT only"),
    "DA2": ("rev_p0_d_accept_da2_a1", "d_accept_da2",
            "blind Fable check lane 2 of 2 (OW-19, OW-42), by the code: check lane D's builder against its contract "
            "(BRIEF_D.md) clause by clause, and its self-assertions against what they claim. Writes in OUT only"),
})
_DACHECK = ("a Fable BOSS lane ruling on the two blind D check lanes (OW-42), every correction byte-verified by the "
            "orchestrator before install; Fable at the campaign-end review (OW-28)")
PRODUCER.update({"DA1": "this lane (Fable check of lane D, bytes)", "DA2": "this lane (Fable check of lane D, code)"})
CATCHER.update({"DA1": _DACHECK, "DA2": _DACHECK})
MODEL = {"DA1": "claude-fable-5-2 (Agent model 'fable')", "DA2": "claude-fable-5-2 (Agent model 'fable')"}
# OW-42 BOSS lanes: a Fable lane rules on a pair of blind check lanes.
LANES.update({
    "DB": ("rev_p0_d_ruling_db_a1", "d_ruling_db",
           "Fable BOSS lane (OW-42): rules ACCEPT, ACCEPT_WITH_CORRECTIONS or REJECT_FIXUP on lane D from the two blind "
           "check lanes DA1 and DA2, measuring disputed points itself. Writes in OUT only"),
})
PRODUCER.update({"DB": "this lane (Fable BOSS ruling on lane D)"})
CATCHER.update({"DB": "the orchestrator applies each exact correction by a guarded edit and byte-verifies it before "
                      "install; Fable at the campaign-end review (OW-28)"})
MODEL.update({"DB": "claude-fable-5-2 (Agent model 'fable')"})
# OW-42: the two blind Fable check lanes on lane T2.
LANES.update({
    "TA1": ("rev_p0_t2_accept_ta1_a1", "t2_accept_ta1",
            "blind Fable check lane 1 of 2 (OW-19, OW-42), by running: re-stage T2's spec in its own mirror, compare the "
            "staged tools byte for byte, run their self-tests and its own adversarial rows. Writes in OUT only"),
    "TA2": ("rev_p0_t2_accept_ta2_a1", "t2_accept_ta2",
            "blind Fable check lane 2 of 2 (OW-19, OW-42), by the code: check T2's spec, classes, substitutions, KEEPs and "
            "logic changes against BRIEF_T2.md and the Romans sources. Writes in OUT only"),
})
_TACHECK = ("a Fable BOSS lane ruling on the two blind T2 check lanes (OW-42), every correction byte-verified by the "
            "orchestrator before install; Fable at the campaign-end review (OW-28)")
PRODUCER.update({"TA1": "this lane (Fable check of lane T2, running)", "TA2": "this lane (Fable check of lane T2, code)"})
CATCHER.update({"TA1": _TACHECK, "TA2": _TACHECK})
MODEL.update({"TA1": "claude-fable-5-2 (Agent model 'fable')", "TA2": "claude-fable-5-2 (Agent model 'fable')"})
# OW-42 role retrofit: S is the Fable ARCHITECT; C1, C2, K1 and K2 are blind Fable checkers.
# OW-42 (2026-12-09): W0 is an Opus build lane checked by two blind Fable lanes and a Fable BOSS.
CATCHER.update({"W0": "two blind Fable check lanes and a Fable BOSS ruling (OW-42, OW-19); the orchestrator re-runs the "
                      "harness and the builder on the real tree before install; Fable at the campaign-end review (OW-28)"})
MODEL.update({_L: "claude-fable-5-2 (Agent model 'fable')" for _L in ("S", "C1", "C2", "K1", "K2")})
# OW-42: the Fable BOSS ruling on lane T2.
LANES.update({
    "TB": ("rev_p0_t2_ruling_tb_a1", "t2_ruling_tb",
           "Fable BOSS lane (OW-42): rules ACCEPT, ACCEPT_WITH_CORRECTIONS or REJECT_FIXUP on lane T2 from the two blind "
           "check lanes TA1 and TA2, and on T2's adapter finding, measuring disputed points itself. Writes in OUT only"),
})
PRODUCER.update({"TB": "this lane (Fable BOSS ruling on lane T2)"})
CATCHER.update({"TB": "the orchestrator applies each exact correction by a guarded edit, re-stages and re-runs the "
                      "self-tests before install; Fable at the campaign-end review (OW-28)"})
MODEL.update({"TB": "claude-fable-5-2 (Agent model 'fable')"})
# OW-42: the Fable BOSS ruling on the book strategy.
LANES.update({
    "SB": ("rev_strategy_ruling_sb_a1", "strategy_ruling_sb",
           "Fable BOSS lane (OW-42): rules ACCEPT, ACCEPT_WITH_CORRECTIONS or REJECT_FIXUP on the candidate book strategy "
           "from the two blind Fable check lanes C1 and C2, measuring disputed points itself. Writes in OUT only"),
})
PRODUCER.update({"SB": "this lane (Fable BOSS ruling on the book strategy)"})
CATCHER.update({"SB": "the orchestrator applies each exact correction by a guarded edit and re-runs "
                      "_validate_strategy_rev.py before install; Fable at the campaign-end review (OW-28)"})
MODEL.update({"SB": "claude-fable-5-2 (Agent model 'fable')"})
# The Fable SB ruling's open item: the WEB-against-RP person and number sweep (Opus build).
LANES.update({
    "WR": ("rev_p0_web_rp_person_wr_a1", "web_rp_person_wr",
           "Opus build lane (OW-42): measures where the WEB departs from RP (and SBLGNT) in grammatical person or "
           "number, verse by verse, with a builder script and a self-test. Writes in OUT only"),
})
PRODUCER.update({"WR": "this lane (Opus build, the WEB-against-RP person and number sweep)"})
CATCHER.update({"WR": "two blind check lanes (one Fable, one Opus; OW-19, OW-42) and a Fable BOSS ruling; Fable at the "
                      "campaign-end review (OW-28)"})
# OW-42: the two blind Fable check lanes on lane T1, and the Fable BOSS ruling on it.
LANES.update({
    "T1A1": ("rev_p0_t1_accept_t1a1_a1", "t1_accept_t1a1",
             "blind Fable check lane 1 of 2 (OW-19, OW-42), by running: re-stage T1's extra spec, compare the staged "
             "files byte for byte, run the self-tests, the test file, the amended check_role_tokens and its own "
             "adversarial rows. Writes in OUT only"),
    "T1A2": ("rev_p0_t1_accept_t1a2_a1", "t1_accept_t1a2",
             "blind Fable check lane 2 of 2 (OW-19, OW-42), by the code: check T1's substitutions, KEEPs, logic "
             "changes, fixtures, base-spec amendment and crosswalk against BRIEF_T1.md and the Romans sources. Writes "
             "in OUT only"),
    "T1B": ("rev_p0_t1_ruling_t1b_a1", "t1_ruling_t1b",
            "Fable BOSS lane (OW-42): rules ACCEPT, ACCEPT_WITH_CORRECTIONS or REJECT_FIXUP on lane T1 from the two "
            "blind check lanes T1A1 and T1A2, measuring disputed points itself. Writes in OUT only"),
})
_T1CHECK = ("a Fable BOSS lane ruling on the two blind T1 check lanes (OW-42), every correction byte-verified by the "
            "orchestrator before install; Fable at the campaign-end review (OW-28)")
PRODUCER.update({"T1A1": "this lane (Fable check of lane T1, running)", "T1A2": "this lane (Fable check of lane T1, code)",
                 "T1B": "this lane (Fable BOSS ruling on lane T1)"})
CATCHER.update({"T1A1": _T1CHECK, "T1A2": _T1CHECK,
                "T1B": "the orchestrator applies each exact correction by a guarded edit, re-stages and re-runs the "
                       "self-tests and the test file before install; Fable at the campaign-end review (OW-28)"})
MODEL.update({"T1A1": "claude-fable-5-2 (Agent model 'fable')", "T1A2": "claude-fable-5-2 (Agent model 'fable')",
              "T1B": "claude-fable-5-2 (Agent model 'fable')"})
# OW-42: the two blind Fable check lanes on lane T3, and the Fable BOSS ruling on it.
LANES.update({
    "T3A1": ("rev_p0_t3_accept_t3a1_a1", "t3_accept_t3a1",
             "blind Fable check lane 1 of 2 (OW-19, OW-42), by running: re-stage T3's extra spec, compare the staged "
             "files byte for byte, run the self-tests, the test file, the suite and its own "
             "adversarial rows. Writes in OUT only"),
    "T3A2": ("rev_p0_t3_accept_t3a2_a1", "t3_accept_t3a2",
             "blind Fable check lane 2 of 2 (OW-19, OW-42), by the code: check T3's substitutions, KEEPs, logic "
             "changes, fixtures and suite member list against BRIEF_T3.md and the Romans sources. Writes "
             "in OUT only"),
    "T3B": ("rev_p0_t3_ruling_t3b_a1", "t3_ruling_t3b",
            "Fable BOSS lane (OW-42): rules ACCEPT, ACCEPT_WITH_CORRECTIONS or REJECT_FIXUP on lane T3 from the two "
            "blind check lanes T3A1 and T3A2, measuring disputed points itself. Writes in OUT only"),
})
_T3CHECK = ("a Fable BOSS lane ruling on the two blind T3 check lanes (OW-42), every correction byte-verified by the "
            "orchestrator before install; Fable at the campaign-end review (OW-28)")
PRODUCER.update({"T3A1": "this lane (Fable check of lane T3, running)", "T3A2": "this lane (Fable check of lane T3, code)",
                 "T3B": "this lane (Fable BOSS ruling on lane T3)"})
CATCHER.update({"T3A1": _T3CHECK, "T3A2": _T3CHECK,
                "T3B": "the orchestrator applies each exact correction by a guarded edit, re-stages and re-runs the "
                       "self-tests and the test file before install; Fable at the campaign-end review (OW-28)"})
MODEL.update({"T3A1": "claude-fable-5-2 (Agent model 'fable')", "T3A2": "claude-fable-5-2 (Agent model 'fable')",
              "T3B": "claude-fable-5-2 (Agent model 'fable')"})
# OW-42: the two blind check lanes on lane WR (WRA1 Fable, WRA2 Opus) and the Fable BOSS ruling on it.
LANES.update({
    "WRA1": ("rev_p0_web_rp_person_wra1_a1", "web_rp_person_check_wra1",
             "blind Fable check lane 1 of 2 (OW-19, OW-42), by running: re-run WR's builder and self-test, re-measure "
             "person and number with rules of its own, read every disagreement. Writes in OUT only"),
    "WRA2": ("rev_p0_web_rp_person_wra2_a1", "web_rp_person_check_wra2",
             "blind Opus check lane 2 of 2 (OW-19, OW-42), by reading: the builder against BRIEF_WR.md, the 13 "
             "candidates, the unread RP/SBLGNT differences and 11:12, and a sample of held verses. Writes in OUT only"),
    "WRB": ("rev_p0_web_rp_person_wrb_a1", "web_rp_person_ruling_wrb",
            "Fable BOSS lane (OW-42): rules ACCEPT, ACCEPT_WITH_CORRECTIONS or REJECT_FIXUP on lane WR from the two "
            "blind check lanes WRA1 and WRA2, measuring disputed points itself, and states the accepted departure "
            "list. Writes in OUT only"),
})
_WRCHECK = ("a Fable BOSS lane ruling on the two blind WR check lanes (OW-42), every correction byte-verified by the "
            "orchestrator before install; Fable at the campaign-end review (OW-28)")
PRODUCER.update({"WRA1": "this lane (Fable check of lane WR, running)", "WRA2": "this lane (Opus check of lane WR, reading)",
                 "WRB": "this lane (Fable BOSS ruling on lane WR)"})
CATCHER.update({"WRA1": _WRCHECK, "WRA2": _WRCHECK,
                "WRB": "the orchestrator applies each exact correction by a guarded edit, re-runs the builder and its "
                       "self-test before install; Fable at the campaign-end review (OW-28)"})
MODEL.update({"WRA1": "claude-fable-5-2 (Agent model 'fable')", "WRA2": "claude-opus-5-5",
              "WRB": "claude-fable-5-2 (Agent model 'fable')"})
# OW-40 fix-up round 1 of 2 (T3B I11) with TB's carry-forward I06: one Opus build lane.
LANES.update({
    "FX": ("rev_p0_seam_fixup_fx_a1", "seam_fixup_fx",
           "Opus build lane (OW-42; OW-40 fix-up round 1 of 2): T3B item I11 (check_marks named-absence arm at numbers "
           "that name no verse) in the extra spec, and TB item I06 (check_role_tokens polarity and adjacency on SBLGNT's "
           "order at 12:18) as base-spec amendments. Writes in OUT only"),
})
PRODUCER.update({"FX": "this lane (Opus build, the 12:18 seam fix-up)"})
CATCHER.update({"FX": "two blind Fable check lanes (OW-19, OW-42) and a Fable BOSS ruling; the orchestrator re-stages "
                      "and measures every digest before install; Fable at the campaign-end review (OW-28)"})
MODEL.update({"FX": "claude-opus-5-5"})
# OW-42: the two blind Fable check lanes on lane FX and the Fable BOSS ruling on it.
LANES.update({
    "FXA1": ("rev_p0_seam_fixup_fxa1_a1", "seam_fixup_check_fxa1",
             "blind Fable check lane 1 of 2 (OW-19, OW-42), by running: re-stage FX's spec, reproduce the edited "
             "check_role_tokens, run the tests, the four rows and its own adversarial seam rows. Writes in OUT only"),
    "FXA2": ("rev_p0_seam_fixup_fxa2_a1", "seam_fixup_check_fxa2",
             "blind Fable check lane 2 of 2 (OW-19, OW-42), by the code: each FX change against T3B's I11 and TB's I06 "
             "rework text, the vectors, weakened arms, untouched tools. Writes in OUT only"),
    "FXB": ("rev_p0_seam_fixup_fxb_a1", "seam_fixup_ruling_fxb",
            "Fable BOSS lane (OW-42): rules ACCEPT, ACCEPT_WITH_CORRECTIONS or REJECT_FIXUP on lane FX from FXA1 and "
            "FXA2, and rules whether I11 and I06 are closed. Writes in OUT only"),
})
_FXCHECK = ("a Fable BOSS lane ruling on the two blind FX check lanes (OW-42), every correction byte-verified by the "
            "orchestrator before install; Fable at the campaign-end review (OW-28)")
PRODUCER.update({"FXA1": "this lane (Fable check of lane FX, running)", "FXA2": "this lane (Fable check of lane FX, code)",
                 "FXB": "this lane (Fable BOSS ruling on lane FX)"})
CATCHER.update({"FXA1": _FXCHECK, "FXA2": _FXCHECK,
                "FXB": "the orchestrator applies each correction by a guarded edit, re-stages, measures the amended "
                       "check_role_tokens in a mirror, and re-runs every test before install; Fable at the campaign-end "
                       "review (OW-28)"})
MODEL.update({"FXA1": "claude-fable-5-2 (Agent model 'fable')", "FXA2": "claude-fable-5-2 (Agent model 'fable')",
              "FXB": "claude-fable-5-2 (Agent model 'fable')"})
# OW-42: Revelation's toolkit review re-cut (generated toolkit): K1 and K2 are blind Fable checkers; KB the Fable BOSS.
LANES.update({
    "KB": ("rev_toolkit_ruling_kb_a1", "toolkit_ruling_kb",
           "Fable BOSS lane (OW-42): rules ACCEPT, ACCEPT_WITH_CORRECTIONS or REJECT_FIXUP on the generated toolkit "
           "from K1 and K2, rules each E-65 floor failure, and gives corrections with expected digests. Writes in OUT "
           "only"),
})
PRODUCER.update({"KB": "this lane (Fable BOSS ruling on the Revelation toolkit)"})
CATCHER.update({"K1": "a Fable BOSS lane ruling on both blind toolkit reviews (OW-42); Fable at the campaign-end review "
                      "(OW-28)",
                "K2": "a Fable BOSS lane ruling on both blind toolkit reviews (OW-42); Fable at the campaign-end review "
                      "(OW-28)",
                "KB": "the orchestrator applies each correction by a guarded edit, regenerates the toolkit on the real "
                      "inputs, requires a GREEN selfcheck with nothing declared unread and the BOSS's digests before "
                      "install; Fable at the campaign-end review (OW-28)"})
MODEL.update({"KB": "claude-fable-5-2 (Agent model 'fable')"})
# OW-42: the two blind Fable check lanes on lane W0 and the Fable BOSS ruling on it.
LANES.update({
    "W0A1": ("rev_writer_tooling_w0a1_a1", "writer_tooling_check_w0a1",
             "blind Fable check lane 1 of 2 (OW-19, OW-42), by running: W0's harness, rows of its own against every "
             "arm, dry-runs of all ten parts, a real brief, the receipt scripts. Writes in OUT only"),
    "W0A2": ("rev_writer_tooling_w0a2_a1", "writer_tooling_check_w0a2",
             "blind Fable check lane 2 of 2 (OW-19, OW-42), by the strategy text: each §10 convention clause by "
             "clause, SB's obligations, the bindings, the port. Writes in OUT only"),
    "W0B": ("rev_writer_tooling_w0b_a1", "writer_tooling_ruling_w0b",
            "Fable BOSS lane (OW-42): rules ACCEPT, ACCEPT_WITH_CORRECTIONS or REJECT_FIXUP on lane W0 from W0A1 and "
            "W0A2. Writes in OUT only"),
})
_W0CHECK = ("a Fable BOSS lane ruling on the two blind W0 check lanes (OW-42), every correction byte-verified by the "
            "orchestrator before install; Fable at the campaign-end review (OW-28)")
PRODUCER.update({"W0A1": "this lane (Fable check of lane W0, running)",
                 "W0A2": "this lane (Fable check of lane W0, strategy text)",
                 "W0B": "this lane (Fable BOSS ruling on lane W0)"})
CATCHER.update({"W0A1": _W0CHECK, "W0A2": _W0CHECK,
                "W0B": "the orchestrator applies each correction by a guarded edit, re-runs the harness and the "
                       "builder's dry-runs on the real tree, and matches the BOSS's digests before install; Fable at "
                       "the campaign-end review (OW-28)"})
MODEL.update({"W0A1": "claude-fable-5-2 (Agent model 'fable')", "W0A2": "claude-fable-5-2 (Agent model 'fable')",
              "W0B": "claude-fable-5-2 (Agent model 'fable')"})
# OW-40 + OW-42: the one blind Fable CONFIRM lane on the ngram7 cure and the guard's folder-target fix.
LANES.update({
    "NC": ("rev_p0_fix_confirm_nc_a1", "fix_confirm_nc",
           "the one blind Fable CONFIRM lane (OW-40, OW-42) on two orchestrator fixes: the ngram7 cure ruled by W0B "
           "(W0A1-D8) and the in-flight guard's folder-target fix. Writes in OUT only"),
})
PRODUCER.update({"NC": "this lane (Fable confirm of two orchestrator fixes)"})
CATCHER.update({"NC": "the orchestrator byte-verifies any correction before install and re-runs the re-stage, the "
                      "fixtures and the selftests; Fable at the campaign-end review (OW-28)"})
MODEL.update({"NC": "claude-fable-5-2 (Agent model 'fable')"})
# OW-42: lane R0, the Opus build of the per-part review-round tooling.
LANES.update({
    "R0": ("rev_review_tooling_r0_a1", "review_tooling_r0",
           "the Opus build of Revelation's per-part review-round tooling (strategy §10/§11; John's machinery as the "
           "model of form). Writes in OUT only"),
})
PRODUCER.update({"R0": "this lane (Opus build of the review tooling)"})
CATCHER.update({"R0": "one blind Fable and one blind Opus check lane (OW-44: R0A1 by running, R0A2 by the text) and "
                      "a Fable BOSS (R0B); the "
                      "orchestrator re-runs the harness on the real tree before install"})
MODEL.update({"R0": "claude-opus-5-5 (Agent model 'opus')"})
# OW-44: lane R0's blind check pair (R0A1 Fable by running; R0A2 Opus by the text).
LANES.update({
    "R0A1": ("rev_review_tooling_check_r0a1_a1", "review_tooling_check_r0a1",
             "the blind Fable checker of lane R0, by running (OW-44 pair). Writes in OUT only"),
    "R0A2": ("rev_review_tooling_check_r0a2_a1", "review_tooling_check_r0a2",
             "the blind Opus checker of lane R0, by the text (OW-44 pair). Writes in OUT only"),
})
PRODUCER.update({"R0A1": "this lane (Fable check of R0 by running)", "R0A2": "this lane (Opus check of R0 by the text)"})
CATCHER.update({"R0A1": "a Fable BOSS (R0B) rules on both checkers; the orchestrator byte-verifies every correction",
                "R0A2": "a Fable BOSS (R0B) rules on both checkers; the orchestrator byte-verifies every correction"})
MODEL.update({"R0A1": "claude-fable-5-2 (Agent model 'fable')", "R0A2": "claude-opus-5-5 (Agent model 'opus')"})
# OW-44: the Fable BOSS ruling on lane R0.
LANES.update({
    "R0B": ("rev_review_tooling_ruling_r0b_a1", "review_tooling_ruling_r0b",
            "the Fable BOSS ruling on lane R0 from R0A1 and R0A2 (OW-42 as amended by OW-44). Writes in OUT only"),
})
PRODUCER.update({"R0B": "this lane (Fable BOSS ruling on R0)"})
CATCHER.update({"R0B": "the orchestrator applies each correction by a guarded edit and byte-verifies every expected "
                       "digest and the harness before install"})
MODEL.update({"R0B": "claude-fable-5-2 (Agent model 'fable')"})
# OW-44: the blind pair on the owner's persistence order (LP1 Fable; LP2 Opus).
LANES.update({
    "LP1": ("rev_persistence_check_lp1_a1", "persistence_check_lp1",
            "the blind Fable checker of the owner's persistence order (OW-44 pair). Writes in OUT only"),
    "LP2": ("rev_persistence_check_lp2_a1", "persistence_check_lp2",
            "the blind Opus checker of the owner's persistence order (OW-44 pair). Writes in OUT only"),
})
PRODUCER.update({"LP1": "this lane (Fable check of the persistence order)",
                 "LP2": "this lane (Opus check of the persistence order)"})
CATCHER.update({"LP1": "a Fable BOSS rules on both checkers; the owner decides what is adopted",
                "LP2": "a Fable BOSS rules on both checkers; the owner decides what is adopted"})
MODEL.update({"LP1": "claude-fable-5-2 (Agent model 'fable')", "LP2": "claude-opus-5-5 (Agent model 'opus')"})
if set(PRODUCER) != set(LANES) or set(CATCHER) != set(LANES):
    raise SystemExit("REFUSED: every lane needs an explicit PRODUCER and CATCHER entry (missing: %s)"
                     % sorted((set(LANES) - set(PRODUCER)) | (set(LANES) - set(CATCHER))))
sha = lambda b: hashlib.sha256(b).hexdigest()      # noqa: E731
# Every lane's attempt id must equal the builder's (2026-12-09, Revelation T3A1: a recorder block derived by sed from the
# T1 block kept "t1a1" in three attempt ids, and the T3A1 launch row went in under the wrong id while its brief named the
# right one; the lane-name check (E-87) could not see it). Checked at load, so a wrong table refuses before any write.
import runpy  # noqa: E402
_BL = runpy.run_path(str(HERE / "build_launch.py"), run_name="recorder_id_check")["LANES"]
_IDS = sorted(L for L in set(LANES) | set(_BL) if L not in _BL or L not in LANES or _BL[L]["attempt"] != LANES[L][0])
if _IDS:
    raise SystemExit("REFUSED: recorder and builder attempt ids differ for lanes %s" % _IDS)
ap = argparse.ArgumentParser()
ap.add_argument("--lane", required=True, choices=sorted(LANES))
ap.add_argument("--agent-id", required=True)
ap.add_argument("--brief-sha", required=True)
ap.add_argument("--message-sha", required=True)
ap.add_argument("--expect-before", required=True)
ap.add_argument("--launched-at", required=True)
ap.add_argument("--execution", type=int, default=1)
ap.add_argument("--retry-reason")
# 2026-12-09 (TA2 incident): the prompt actually sent differed from the gated message file. The row records that
# fact and the note, instead of implying the gated message was what the lane received.
ap.add_argument("--sent-differs")
a = ap.parse_args()
att, lane, role = LANES[a.lane]
if a.execution < 1 or (a.execution > 1) != bool(a.retry_reason):
    raise SystemExit("REFUSED: --execution must be >= 1, and --retry-reason is required exactly when it is > 1")
eid = "%s#e%d" % (att, a.execution)
prev = "%s#e%d" % (att, a.execution - 1) if a.execution > 1 else None
tag = "" if a.execution == 1 else "_e%d" % a.execution
brief = HERE / ("BRIEF_%s%s.md" % (a.lane, tag))
msg = Path(SCR) / ("launch_message_%s%s.txt" % (a.lane, tag))
# a launch time must be MEASURED: ISO, no earlier than the message file it launched (written before the gate), and no
# later than now. Added 2026-10-14 after lane D #e1 was recorded with a placeholder midnight (E-75 candidate).
_now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
_floor = datetime.fromtimestamp(msg.stat().st_mtime, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", a.launched_at) or not _floor <= a.launched_at <= _now:
    raise SystemExit("REFUSED: --launched-at %s is not a measured time in [%s, %s]" % (a.launched_at, _floor, _now))
if sha(brief.read_bytes()) != a.brief_sha:
    raise SystemExit("REFUSED: the brief is not at --brief-sha")
if sha(msg.read_bytes()) != a.message_sha:
    raise SystemExit("REFUSED: the launch message is not at --message-sha")
env = dict(os.environ, PYTHONUTF8="1")
run = lambda *x: subprocess.run([sys.executable, "-B", *x], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                encoding="utf-8", env=env)
lm = json.loads(run("campaign/_launch_message_check.py", "--book", "Rev", "--message", str(msg)).stdout)
if lm["verdict"] != "MATCH":
    raise SystemExit("REFUSED: the launch message no longer MATCHes: %s" % lm["gaps"])
g = json.loads(run("campaign/_inflight_pin_guard.py", "--book", "Rev", "--target", "Rev/" + REC.name).stdout)
if g["verdict"] != "CLEAR":
    raise SystemExit("REFUSED by pin guard: %s" % json.dumps(g)[-300:])
before = REC.read_bytes() if REC.exists() else None
if (a.expect_before == "ABSENT") != (before is None) or (before is not None and sha(before) != a.expect_before):
    raise SystemExit("REFUSED: receipts are at %s, not --expect-before"
                     % (sha(before)[:12] if before is not None else "ABSENT"))
before = before or b""
rows = [json.loads(x) for x in before.decode("utf-8").splitlines() if x.strip()]
launched = {r.get("execution_id") for r in rows if r.get("record_kind") == "launch"}
landed = {x for r in rows if lands(r) for x in (r.get("execution_id"), r.get("amends_execution_id")) if x}
if eid in launched:
    raise SystemExit("REFUSED: %s already has a launch row" % eid)
if prev and not (prev in launched and prev in landed):
    raise SystemExit("REFUSED: %s needs a launch row and a landing row before %s may launch" % (prev, eid))
now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
row = {"schema": "m8_attempt_receipt.v1", "record_kind": "launch", "attempt_id": att, "execution_id": eid,
       "execution_of": att, "execution_ordinal": a.execution, "previous_execution_id": prev, "retry_of": prev,
       "retry_reason": a.retry_reason, "book": "Rev",
       "lane": "phase0_" + lane, "role": role,
       "producer": PRODUCER[a.lane], "catcher": CATCHER[a.lane],
       "agent": "general-purpose subagent", "agent_id": a.agent_id, "parent_agent_id": "orchestrator",
       "model": MODEL.get(a.lane, "claude-opus-5-5"), "model_actual": "PENDING - read from the completion usage block", "effort": "inherited",
       "orders": "launch message file (E-62): verify the brief sha, read it whole, execute; OW-36 grant; E-13 (NT "
                 "preamble); E-19; M8-EFFICIENCY-V1" + ("; OW-42 Fable mesh" if a.lane in MODEL else ""),
       "launch_message": str(msg), "launch_message_sha256": a.message_sha,
       "brief": "sp_durable/Rev/phase0_lanes/" + brief.name, "brief_sha256": a.brief_sha,
       "launched_at": a.launched_at, "recorded_at": now, "outcome": "RUNNING",
       "output_dir": SCR + "\\lane_" + a.lane + tag,
       "tokens_unit_note": "at landing record BOTH units: notification (the ceiling unit, OW-28) and spend (usage "
                           "fields, E-55)"}
if a.sent_differs:
    row["sent_prompt_matches_message"] = False
    row["sent_prompt_note"] = a.sent_differs
after = (before + (b"" if not before or before.endswith(b"\n") else b"\n")
         + (json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8"))
lock = REC.with_suffix(REC.suffix + ".lock")
fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
try:
    if (REC.read_bytes() if REC.exists() else b"") != before:
        raise SystemExit("REFUSED: receipts changed under the lock")
    tmp = REC.with_suffix(REC.suffix + ".tmp")
    tmp.write_bytes(after)
    os.replace(tmp, REC)
    if sha(REC.read_bytes()) != sha(after):
        REC.write_bytes(before)
        raise SystemExit("ROLLED BACK: receipt post-write check failed")
finally:
    os.close(fd)
    lock.unlink()
print(json.dumps({"appended": eid, "receipts": [sha(before), sha(after)]}))
