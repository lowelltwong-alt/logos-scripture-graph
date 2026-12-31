#!/usr/bin/env python3
"""Append the launch receipt of one Romans Phase 0 lane to SP/Rom/rom_phase0_attempt_receipts.jsonl.

Ported 2026-12-09 from John/phase0_lanes/append_launch_row.py (itself from 1Cor's); only the book constants, the lane descriptions and the
scratch path changed. That file was ported 2026-10-14 from Dan/phase0_lanes/append_launch_row.py; the refusal rules are Daniel's, unchanged. The row takes the
shape of Daniel's launch rows (m8_attempt_receipt.v1), plus the launch-message file and its sha256 (ledger E-62). The
lane's runtime id goes in agent_id, never in parent_agent_id, which holds "orchestrator" (ledger E-63). The orders field
names OW-36, the owner's grant for this book, in place of Daniel's OW-11 exception. It refuses unless all of the
following hold:
  - the brief is at --brief-sha;
  - the message file is at --message-sha, and `_launch_message_check.py --book Rom` still returns MATCH on it;
  - the pin guard is CLEAR on the receipts file;
  - the receipts file is at --expect-before (ABSENT for the first row);
  - the execution has no launch row yet;
  - for --execution N > 1, execution N-1 has a launch row AND a landing row (one the pin guard's lands() accepts).
It appends under an exclusive lock with an atomic replace and a post-write check.

usage: append_launch_row.py --lane D|T2|T1|T3|S|C1|C2|K1|K2 --agent-id ID --brief-sha SHA --message-sha SHA --expect-before SHA|ABSENT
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
REC = SP / "Rom" / "rom_phase0_attempt_receipts.jsonl"
SCR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_p0"
LANES = {
    "D": ("rom_p0_device_inventory_a1", "device_inventory",
          "Romans device inventory: port John's builder to a self-asserting Romans builder measured on RP and "
          "SBLGNT, and write rom_device_inventory.json (zero ref offset but not identity: 14:24-26 absent in SBLGNT, "
          "the empty WEB marker 16:25; citation_sweep device-arm constants; DEVICE_NO_ONSET with its reason). Builds in "
          "OUT only; installs nothing"),
    "T2": ("rom_p0_toolport_t2_a1", "toolport_t2",
           "write the base spec for the orchestrator's _adapt_tools_rom.py, classify fourteen John tools as "
           "token-portable, portable with a logic change or Greek-bound, port the portable ones to residual 0 "
           "(resolving every identity line for Romans' non-identity numbering), and test them in an OUT mirror. Stages "
           "in OUT only; installs nothing"),
    "T1": ("rom_p0_toolport_t1_a1", "toolport_t1",
           "port citation_sweep.py and its test (_test_tools_rom.py, from _test_tools_john.py) through an extra spec "
           "for the installed adapter, with the device arm bound to rom_device_inventory.json and the 14:24-26 and "
           "16:25 zones honoured; test in an OUT mirror. Stages in OUT only; installs nothing"),
    "T3": ("rom_p0_toolport_t3_a1", "toolport_t3",
           "port check_marks.py, normalize_greek_in_json.py and run_validator_suite.py through an extra spec for the "
           "installed adapter: three never-conflated mark types (RP pilcrows, WEB paragraph starts, SBLGNT sign sites) "
           "with 14:24-26 absent from SBLGNT; write _test_marks_tools_rom.py; test in an OUT mirror. Stages in OUT only; "
           "installs nothing"),
    "S": ("rom_strategy_a1", "book_strategy",
          "write book_strategy_Rom.md and strategy_plan_Rom.json in the controlling role (grader_fallback, OW-25): "
          "test the rival macro-structures against the bytes, byte-anchor the parents, tile the writer parts, cover the "
          "prepared scrutiny targets and the device review items, record the lens count (OW-19), and validate with "
          "_validate_strategy_rom.py. Writes in OUT only"),
    "C1": ("rom_strategy_check_c1_a1", "strategy_check_c1",
           "blind strategy check lane 1 of 2 (OW-19), by the bytes: re-measure every fact the candidate strategy states. "
           "Writes in OUT only"),
    "C2": ("rom_strategy_check_c2_a1", "strategy_check_c2",
           "blind strategy check lane 2 of 2 (OW-19), text first: a pre-registered reading of the book, then the "
           "candidate tested against it. Writes in OUT only"),
    "T4": ("rom_p0_toolkit_t4_a1", "toolkit_t4",
           "port gen_toolkit_john.py and _toolkit_selfcheck.py onto Romans: every TOOLKIT.md figure computed and "
           "asserted from the Romans bytes and artifacts; run both in an OUT mirror and prove the selfcheck fails on "
           "three broken copies. Writes in OUT only; installs nothing"),
    "RA1": ("rom_review_tooling_check_ra1_a1", "review_tooling_check_ra1",
            "blind check 1 of 2 (OW-19) of R0's review tooling, by running: re-run the harness in an own mirror, "
            "break each refusal with new fixtures, dry-render every lane. Writes in OUT only"),
    "RA2": ("rom_review_tooling_check_ra2_a1", "review_tooling_check_ra2",
            "blind check 2 of 2 (OW-19) of R0's review tooling, by the text: templates, builder and recorders "
            "against the design, the strategy and the owner's answer. Writes in OUT only"),
    "R1": ("rom_review_tooling_r1_a1", "review_tooling_r1",
           "Opus build lane: adds the class boss TB, the batched part boss PBB (A = W1-W5, B = W6-W9) with narrow pins, "
           "the word-study extract tool and six mechanical fixes to the Romans review tooling. Writes in OUT only"),
    "R1C1": ("rom_review_tooling_check_r1c1_a1", "review_tooling_check_r1c1",
             "blind check 1 of 2 (OW-19) of R1's change, by running: re-run the harness in an own mirror, break each "
             "refusal with new fixtures, dry-render TB and PBB. Writes in OUT only"),
    "R1C2": ("rom_review_tooling_check_r1c2_a1", "review_tooling_check_r1c2",
             "blind check 2 of 2 (OW-19) of R1's change, by the text: templates, builder and recorders against the "
             "design and both owner answers. Writes in OUT only"),
    "R2": ("rom_review_tooling_r2_a1", "review_tooling_r2",
           "Opus build lane: moves lens L2 to Fable in the Romans review tooling (FABLE_CHECK model line, per-lane role "
           "text, recorders, templates, harness). Writes in OUT only"),
    "R2C1": ("rom_review_tooling_check_r2c1_a1", "review_tooling_check_r2c1",
             "blind check 1 of 2 (OW-19) of R2's change, by running. Writes in OUT only"),
    "R2C2": ("rom_review_tooling_check_r2c2_a1", "review_tooling_check_r2c2",
             "blind check 2 of 2 (OW-19) of R2's change, by the text. Writes in OUT only"),
    "V1": ("rom_review_tooling_v1_a1", "review_tooling_v1",
           "Opus build lane: the part validator and ngram7 under TB's class rulings (C1 negation, plan-seam claims, S6, "
           "T, R, A), with must-fail tests and a two-pin harness update. Writes in OUT only"),
    "V1C1": ("rom_review_tooling_check_v1c1_a1", "review_tooling_check_v1c1",
             "blind check 1 of 2 (OW-19) of V1's change, by running. Writes in OUT only"),
    "V1C2": ("rom_review_tooling_check_v1c2_a1", "review_tooling_check_v1c2",
             "blind check 2 of 2 (OW-19) of V1's change, by the text. Writes in OUT only"),
    "LX1": ("rom_lexical_check_lx1_a1", "lexical_check_lx1",
            "blind check 1 of 2 (OW-19) of the Romans lexical layer and adapter, by running. Writes in OUT only"),
    "LX2": ("rom_lexical_check_lx2_a1", "lexical_check_lx2",
            "blind check 2 of 2 (OW-19) of the Romans lexical layer, adapter and lens rules, by the text. Writes in OUT only"),
    "S1": ("rom_review_tooling_s1_a1", "review_tooling_s1",
            "Opus build lane: supplements between a ruling and the validator. Writes in OUT only"),
    "S1C1": ("rom_review_tooling_check_s1c1_a1", "review_tooling_check_s1c1",
            "blind Opus check of S1 by running (OW-19). Writes in OUT only"),
    "S1C2": ("rom_review_tooling_check_s1c2_a1", "review_tooling_check_s1c2",
            "blind Opus check of S1 by the text (OW-19). Writes in OUT only"),
    "TF2": ("rom_tool_fix_confirm_tf2_a1", "tool_fix_confirm_tf2",
            "one blind Opus confirm of the S1 install's orchestrator edits and the ngram7 test fix (OW-40). Writes in OUT only"),
    "TF3": ("rom_tool_fix_confirm_tf3_a1", "tool_fix_confirm_tf3",
            "one blind Opus confirm of the class BOSS's NG2 ruling carried out and the S2 tool changes (OW-40). Writes in OUT only"),
    "TF4": ("rom_byte_fix_confirm_tf4_a1", "byte_fix_confirm_tf4",
            "one blind Opus confirm of the whole-book BOSS's byte fix on six parts (OW-40). Writes in OUT only"),
    "CK1": ("rom_close_kit_build_ck1_a1", "close_kit_build_ck1",
            "one Opus build lane: the close kit ported to Romans. Writes in OUT only"),
    "TF1": ("rom_tool_fix_confirm_tf1_a1", "tool_fix_confirm_tf1",
            "one blind Opus confirm of the orchestrator's four tool fixes (OW-40). Writes in OUT only"),
    "H1C1": ("rom_review_tooling_check_h1c1_a1", "review_tooling_check_h1c1",
             "blind Opus check of H1 by running (OW-19). Writes in OUT only"),
    "H1C2": ("rom_review_tooling_check_h1c2_a1", "review_tooling_check_h1c2",
             "blind Opus check of H1 by the text (OW-19). Writes in OUT only"),
    "H1": ("rom_review_tooling_h1_a1", "review_tooling_h1",
           "Opus build lane: the review harness's real-row applier arms moved to synthetic parts that pass V1's "
           "validator, and V1C1-D2 applied. Writes in OUT only"),
    "LXC": ("rom_lexical_confirm_lxc_a1", "lexical_confirm_lxc",
            "the one blind confirm lane (OW-40) of the merged Romans lexical proposal v2. Writes in OUT only"),
    "R0": ("rom_review_tooling_r0_a1", "review_tooling_r0",
           "port Revelation's review tooling onto Romans under the owner's answer of 2026-12-09 (two blind Opus lenses "
           "L1 and L2 per part, a Fable BOSS per part and at the close): builder, templates, receipt, ruling and "
           "install scripts and their must-fail harness; prove them in an OUT mirror. Writes in OUT only; installs "
           "nothing"),
    "W0": ("rom_writer_tooling_w0_a1", "writer_tooling_w0",
           "port John's writer tooling onto Romans: the part validator with the Romans §10 arms C1-C10 and its must-fail "
           "harness, the writer brief template and builder, and the writer receipt scripts; prove them in an OUT mirror. "
           "Writes in OUT only; installs nothing"),
    "K1": ("rom_toolkit_review_k1_a1", "toolkit_review_k1",
           "blind toolkit review lane 1 of 2 (OW-19), by the bytes: re-measure every figure, absence and rule "
           "TOOLKIT.md states against the witnesses and Phase 0 artifacts. Writes in OUT only"),
    "K2": ("rom_toolkit_review_k2_a1", "toolkit_review_k2",
           "blind toolkit review lane 2 of 2 (OW-19), by the code: check every tool contract TOOLKIT.md states against "
           "the tools' source, running no pinned file (E-67). Writes in OUT only"),
}
# Per-lane producer and catcher. Every lane must have an explicit entry: until 2026-10-15 these tables were empty and a
# default naming the toolkit port was written for every lane, so the D (device inventory) and S (strategy) launch rows
# recorded a wrong producer and catcher (corrected by amendment rows; E-75 candidate).
_PORT = "this lane (Romans Phase 0 toolkit port)"
_PORT_CATCH = ("the orchestrator's review and install gates; the two blind toolkit review lanes (OW-19); Fable at the "
               "campaign-end review (OW-28)")
_CHECK = ("the orchestrator's reconciliation of the two blind check lanes, byte-verifying every correction before "
          "applying it; Fable at the campaign-end review (OW-28)")
PRODUCER = {"D": "this lane (Romans device inventory)", "T2": _PORT, "T1": _PORT, "T3": _PORT,
            "S": "this lane (Romans book strategy, controlling role on grader_fallback)",
            "C1": "this lane (Romans strategy check, bytes)",
            "C2": "this lane (Romans strategy check, text first)"}
CATCHER = {"D": "the orchestrator's landing review; the strategy check lane that re-measures every device count the "
                "strategy cites (OW-19); Fable at the campaign-end review (OW-28)",
           "T2": _PORT_CATCH, "T1": _PORT_CATCH, "T3": _PORT_CATCH,
           "S": "the orchestrator's review and _validate_strategy_rom.py; the two blind strategy check lanes (OW-19); "
                "Fable at the campaign-end review (OW-28)", "C1": _CHECK, "C2": _CHECK}
_KCHECK = ("the orchestrator's reconciliation of the two blind toolkit review lanes, byte-verifying every correction "
           "before applying it; Fable at the campaign-end review (OW-28)")
PRODUCER.update({"K1": "this lane (Romans toolkit review, bytes)",
                 "K2": "this lane (Romans toolkit review, code)"})
CATCHER.update({"K1": _KCHECK, "K2": _KCHECK})
PRODUCER.update({"W0": "this lane (Romans writer tooling port)"})
CATCHER.update({"W0": "the orchestrator's landing review (harness and builder re-run on the real tree); the writer lanes' own validator runs and the review rounds; Fable at the campaign-end review (OW-28)"})
PRODUCER.update({"R0": "this lane (Romans review tooling port)"})
CATCHER.update({"R0": "the orchestrator's landing review (harness and builder re-run on the real tree); two blind Opus check lanes (OW-19); the Fable BOSS on any design question they split on"})
PRODUCER.update({"RA1": "this lane (blind check of R0, by running)", "RA2": "this lane (blind check of R0, by the text)"})
CATCHER.update({"RA1": "the orchestrator's landing review and the other blind check; the Fable BOSS on any question they split on", "RA2": "the orchestrator's landing review and the other blind check; the Fable BOSS on any question they split on"})
PRODUCER.update({"R1": "this lane (build of TB and PBB)", "R1C1": "this lane (blind check of R1, by running)", "R1C2": "this lane (blind check of R1, by the text)"})
CATCHER.update({"R1": "the orchestrator's landing review and two blind checks (R1C1, R1C2); the Fable class boss TB on any tooling question they split on", "R1C1": "the orchestrator's landing review and the other blind check; TB on any question they split on", "R1C2": "the orchestrator's landing review and the other blind check; TB on any question they split on"})
PRODUCER.update({"R2": "this lane (build of L2 on Fable)", "R2C1": "this lane (blind check of R2, by running)", "R2C2": "this lane (blind check of R2, by the text)"})
CATCHER.update({"R2": "the orchestrator's landing review and two blind checks (R2C1, R2C2)", "R2C1": "the orchestrator's landing review and the other blind check", "R2C2": "the orchestrator's landing review and the other blind check"})
PRODUCER.update({"V1": "this lane (build of the validator change)", "V1C1": "this lane (blind check of V1, by running)", "V1C2": "this lane (blind check of V1, by the text)"})
CATCHER.update({"V1": "the orchestrator's landing review and two blind checks (V1C1, V1C2)", "V1C1": "the orchestrator's landing review and the other blind check", "V1C2": "the orchestrator's landing review and the other blind check"})
PRODUCER.update({"LX1": "this lane (blind check of the lexical layer, by running)", "LX2": "this lane (blind check of the lexical layer, by the text)"})
CATCHER.update({"LX1": "the orchestrator's landing review and the other blind check", "LX2": "the orchestrator's landing review and the other blind check"})
PRODUCER.update({"H1": "this lane (harness under the V1 validator)", "LXC": "this lane (confirm of proposal v2)"})
CATCHER.update({"H1": "the orchestrator's landing review and two blind checks", "LXC": "the orchestrator's landing review"})
PRODUCER.update({"H1C1": "this lane (check of H1 by running)", "H1C2": "this lane (check of H1 by the text)"})
CATCHER.update({"H1C1": "the orchestrator's landing review", "H1C2": "the orchestrator's landing review"})
PRODUCER.update({"TF1": "this lane (confirm of the orchestrator's tool fixes)"})
CATCHER.update({"TF1": "the orchestrator's landing review"})
PRODUCER.update({"S1": "this lane (review tooling S1)", "S1C1": "this lane (check of S1 by running)", "S1C2": "this lane (check of S1 by the text)"})
CATCHER.update({"S1": "two blind checks S1C1 and S1C2, then the orchestrator's install", "S1C1": "the orchestrator's landing review", "S1C2": "the orchestrator's landing review"})
PRODUCER.update({"CK1": "this lane (build CK1)"})
CATCHER.update({"CK1": "the orchestrator's landing review and the two blind merged lanes"})
PRODUCER.update({"TF4": "this lane (confirm TF4)"})
CATCHER.update({"TF4": "the orchestrator's landing review"})
PRODUCER.update({"TF3": "this lane (confirm TF3)"})
CATCHER.update({"TF3": "the orchestrator's landing review"})
PRODUCER.update({"TF2": "this lane (confirm TF2)"})
CATCHER.update({"TF2": "the orchestrator's landing review"})
PRODUCER.update({"T4": "this lane (Romans toolkit generator and selfcheck port)"})
CATCHER.update({"T4": "the orchestrator's landing review (re-run of the generator and the selfcheck on the real artifacts); the two blind toolkit review lanes K1/K2 (OW-19); Fable at the campaign-end review (OW-28)"})
if set(PRODUCER) != set(LANES) or set(CATCHER) != set(LANES):
    raise SystemExit("REFUSED: every lane needs an explicit PRODUCER and CATCHER entry (missing: %s)"
                     % sorted((set(LANES) - set(PRODUCER)) | (set(LANES) - set(CATCHER))))
sha = lambda b: hashlib.sha256(b).hexdigest()      # noqa: E731
ap = argparse.ArgumentParser()
ap.add_argument("--lane", required=True, choices=sorted(LANES))
ap.add_argument("--agent-id", required=True)
ap.add_argument("--brief-sha", required=True)
ap.add_argument("--message-sha", required=True)
ap.add_argument("--expect-before", required=True)
ap.add_argument("--launched-at", required=True)
ap.add_argument("--execution", type=int, default=1)
ap.add_argument("--retry-reason")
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
lm = json.loads(run("campaign/_launch_message_check.py", "--book", "Rom", "--message", str(msg)).stdout)
if lm["verdict"] != "MATCH":
    raise SystemExit("REFUSED: the launch message no longer MATCHes: %s" % lm["gaps"])
g = json.loads(run("campaign/_inflight_pin_guard.py", "--book", "Rom", "--target", "Rom/" + REC.name).stdout)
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
       "retry_reason": a.retry_reason, "book": "Rom",
       "lane": "phase0_" + lane, "role": role,
       "producer": PRODUCER[a.lane], "catcher": CATCHER[a.lane],
       "agent": "general-purpose subagent", "agent_id": a.agent_id, "parent_agent_id": "orchestrator",
       "model": "claude-opus-5-5", "model_actual": "PENDING - read from the completion usage block", "effort": "inherited",
       "orders": "launch message file (E-62): verify the brief sha, read it whole, execute; OW-36 grant; E-13 (NT "
                 "preamble); E-19; M8-EFFICIENCY-V1",
       "launch_message": str(msg), "launch_message_sha256": a.message_sha,
       "brief": "sp_durable/Rom/phase0_lanes/" + brief.name, "brief_sha256": a.brief_sha,
       "launched_at": a.launched_at, "recorded_at": now, "outcome": "RUNNING",
       "output_dir": SCR + "\\lane_" + a.lane + tag,
       "tokens_unit_note": "at landing record BOTH units: notification (the ceiling unit, OW-28) and spend (usage "
                           "fields, E-55)"}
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
