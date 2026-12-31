#!/usr/bin/env python3
"""Append the launch receipt of one Acts Phase 0 lane to SP/Acts/acts_phase0_attempt_receipts.jsonl.

Ported 2026-12-09 from Rom/phase0_lanes/append_launch_row.py (bf72d173379f; itself from John's and 1Cor's); only the book
constants, the lane table, the scratch path and the grant lookup changed. 1Cor's was ported 2026-10-14 from Dan/phase0_lanes/append_launch_row.py; the refusal rules are Daniel's, unchanged. The row takes the
shape of Daniel's launch rows (m8_attempt_receipt.v1), plus the launch-message file and its sha256 (ledger E-62). The
lane's runtime id goes in agent_id, never in parent_agent_id, which holds "orchestrator" (ledger E-63). The orders field
names the owner's grant for this book as the installed launch check's AUTHORITY table gives it, in place of Daniel's
OW-11 exception. It refuses unless all of the
following hold:
  - the brief is at --brief-sha;
  - the message file is at --message-sha, and `_launch_message_check.py --book Acts` still returns MATCH on it;
  - the pin guard is CLEAR on the receipts file;
  - the receipts file is at --expect-before (ABSENT for the first row);
  - the execution has no launch row yet;
  - for --execution N > 1, execution N-1 has a launch row AND a landing row (one the pin guard's lands() accepts).
It appends under an exclusive lock with an atomic replace and a post-write check.

usage: append_launch_row.py --lane D|T2|T1|T3|T4|S|C1|C2|K1|K2|W0 --agent-id ID --brief-sha SHA --message-sha SHA --expect-before SHA|ABSENT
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
REC = SP / "Acts" / "acts_phase0_attempt_receipts.jsonl"
SCR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0"
LANES = {
    "D": ("acts_p0_device_inventory_a1", "device_inventory",
          "Acts device inventory: port Romans' builder to a self-asserting Acts builder measured on RP and SBLGNT, and "
          "write acts_device_inventory.json (not identity: the nine zones of web_greek_offset_map.json; citation_sweep "
          "device-arm constants; DEVICE_NO_ONSET with its reason). Builds in OUT only; installs nothing"),
    "T2": ("acts_p0_toolport_t2_a1", "toolport_t2",
           "write the base spec for the orchestrator's _adapt_tools_acts.py, classify the Romans tools as "
           "token-portable, portable with a logic change or Greek-bound, port the portable ones to residual 0 "
           "(resolving every identity and last-verse line for Acts' numbering: the interior gaps of chapters 8, 15 "
           "and 24 and the nine offset-map zones), and test them in an OUT mirror. Stages in OUT only; installs nothing"),
    "T1": ("acts_p0_toolport_t1_a1", "toolport_t1",
           "port citation_sweep.py and its test (_test_tools_acts.py, from _test_tools_rom.py) through an extra spec "
           "for the installed adapter, with the device arm bound to acts_device_inventory.json and the offset-map "
           "zones honoured; test in an OUT mirror. Stages in OUT only; installs nothing"),
    "T3": ("acts_p0_toolport_t3_a1", "toolport_t3",
           "port check_marks.py, normalize_greek_in_json.py and run_validator_suite.py through an extra spec for the "
           "installed adapter: three never-conflated mark types (RP pilcrows, ten of them mid-verse; WEB paragraph "
           "starts; SBLGNT sign sites) with SBLGNT's 19:40/19:41 renumbering and its absent 28:29; write "
           "_test_marks_tools_acts.py; test in an OUT mirror. Stages in OUT only; installs nothing"),
    "S": ("acts_strategy_a1", "book_strategy",
          "write book_strategy_Acts.md and strategy_plan_Acts.json in the controlling role (grader_fallback, OW-25): "
          "test the rival macro-structures against the bytes, byte-anchor the parents, tile the writer parts, cover the "
          "prepared scrutiny targets and the device review items, record the lens count (OW-19), and validate with "
          "_validate_strategy_acts.py. Writes in OUT only"),
    "C1": ("acts_strategy_check_c1_a1", "strategy_check_c1",
           "blind strategy check lane 1 of 2 (OW-19), by the bytes: re-measure every fact the candidate strategy states. "
           "Writes in OUT only"),
    "C2": ("acts_strategy_check_c2_a1", "strategy_check_c2",
           "blind strategy check lane 2 of 2 (OW-19), text first: a pre-registered reading of the book, then the "
           "candidate tested against it. Writes in OUT only"),
    "T4": ("acts_p0_toolkit_t4_a1", "toolkit_t4",
           "port gen_toolkit_rom.py and _toolkit_selfcheck.py onto Acts: every TOOLKIT.md figure computed and "
           "asserted from the Acts bytes and artifacts; run both in an OUT mirror and prove the selfcheck fails on "
           "three broken copies. Writes in OUT only; installs nothing"),
    "W0": ("acts_writer_tooling_w0_a1", "writer_tooling_w0",
           "port Romans' writer tooling onto Acts: the part validator with the Acts section-10 arms and its must-fail "
           "harness, the writer brief template and builder, and the writer receipt scripts; prove them in an OUT "
           "mirror. Writes in OUT only; installs nothing"),
    "K1": ("acts_toolkit_review_k1_a1", "toolkit_review_k1",
           "blind toolkit review lane 1 of 2 (OW-19), by the bytes: re-measure every figure, absence and rule "
           "TOOLKIT.md states against the witnesses and Phase 0 artifacts. Writes in OUT only"),
    "K2": ("acts_toolkit_review_k2_a1", "toolkit_review_k2",
           "blind toolkit review lane 2 of 2 (OW-19), by the code: check every tool contract TOOLKIT.md states against "
           "the tools' source, running no pinned file (E-67). Writes in OUT only"),
}
# Per-lane producer and catcher. Every lane must have an explicit entry: until 2026-10-15 these tables were empty and a
# default naming the toolkit port was written for every lane, so the D (device inventory) and S (strategy) launch rows
# recorded a wrong producer and catcher (corrected by amendment rows; E-75 candidate).
_PORT = "this lane (Acts Phase 0 toolkit port)"
_PORT_CATCH = ("the orchestrator's review and install gates; the two blind toolkit review lanes (OW-19); Fable at the "
               "campaign-end review (OW-28)")
_CHECK = ("the orchestrator's reconciliation of the two blind check lanes, byte-verifying every correction before "
          "applying it; Fable at the campaign-end review (OW-28)")
PRODUCER = {"D": "this lane (Acts device inventory)", "T2": _PORT, "T1": _PORT, "T3": _PORT,
            "S": "this lane (Acts book strategy, controlling role on grader_fallback)",
            "C1": "this lane (Acts strategy check, bytes)",
            "C2": "this lane (Acts strategy check, text first)"}
CATCHER = {"D": "the orchestrator's landing review; the strategy check lane that re-measures every device count the "
                "strategy cites (OW-19); Fable at the campaign-end review (OW-28)",
           "T2": _PORT_CATCH, "T1": _PORT_CATCH, "T3": _PORT_CATCH,
           "S": "the orchestrator's review and _validate_strategy_acts.py; the two blind strategy check lanes (OW-19); "
                "Fable at the campaign-end review (OW-28)", "C1": _CHECK, "C2": _CHECK}
_KCHECK = ("the orchestrator's reconciliation of the two blind toolkit review lanes, byte-verifying every correction "
           "before applying it; Fable at the campaign-end review (OW-28)")
PRODUCER.update({"K1": "this lane (Acts toolkit review, bytes)",
                 "K2": "this lane (Acts toolkit review, code)"})
CATCHER.update({"K1": _KCHECK, "K2": _KCHECK})
PRODUCER.update({"W0": "this lane (Acts writer tooling port)"})
CATCHER.update({"W0": "the orchestrator's landing review (harness and builder re-run on the real tree); the writer lanes' own validator runs and the review rounds; Fable at the campaign-end review (OW-28)"})
PRODUCER.update({"T4": "this lane (Acts toolkit generator and selfcheck port)"})
CATCHER.update({"T4": "the orchestrator's landing review (re-run of the generator and the selfcheck on the real artifacts); the two blind toolkit review lanes K1/K2 (OW-19); Fable at the campaign-end review (OW-28)"})
# fix-up round 1 of T3 (OW-40), added 2026-12-09 after its launch: the appender's lane list lacked it
LANES["T3F"] = ("acts_p0_toolport_t3f_a1", "toolport_t3_fixup",
                "close T3's three test gaps through spec substitutions only: loaded-set checks against pmarks_Acts.json "
                "for every mark set check_marks reads, exact-verse vectors for the adjacent RP starts, one broken copy "
                "per fault, and a suite run on rows carrying refs")
PRODUCER.update({"T3F": "this lane (fix-up round 1 of the T3 port)"})
CATCHER.update({"T3F": "the orchestrator's landing review (re-run of the test and the broken copies); the installed "
                "adapter's re-stage at install (byte-equal); the two blind toolkit review lanes K1/K2 (OW-19); Fable "
                "at the campaign-end review (OW-28)"})
# the strategy a2 reconcile (the Romans precedent was an orchestrator script; Acts delegates the drafting to a lane and
# the orchestrator reviews the diff, re-runs the validator and installs)
LANES["A2"] = ("acts_strategy_a2_a1", "strategy_reconcile_a2",
               "draft the strategy a2: a script that applies the two blind checks' exact corrections, count-asserted, "
               "and records a working answer with evidence for each judgement defect; the orchestrator installs")
PRODUCER.update({"A2": "this lane (the strategy a2 reconcile draft)"})
CATCHER.update({"A2": "the orchestrator's landing review (re-run of the script and the validator, the diff against a1 "
                "read in full); Fable at the campaign-end review (OW-28), which receives every working answer"})
LANES["T4F"] = ("acts_p0_toolkit_t4f_a1", "toolkit_t4_fixup",
                "fix-up round 1 of the toolkit port: describe the installed V1 ngram7, close the nine-tool gap, exempt "
                "the five SP-only E-65 hits; the orchestrator installs and runs the selfcheck in SP")
PRODUCER.update({"T4F": "this lane (the toolkit generator and selfcheck, fix-up round 1)"})
CATCHER.update({"T4F": "the orchestrator's landing review (the generator run in SP, the selfcheck in SP full and "
                "--artifacts-only, the broken copies); then the two blind toolkit reviews K1 and K2; Fable at the "
                "campaign-end review (OW-28)"})
LANES["T4F2"] = ("acts_p0_toolkit_t4f2_a1", "toolkit_t4_fixup_2",
                 "fix-up round 2 of 2 of the toolkit port: the TOOLKIT.md E-65 floor excuses only spans the selfcheck "
                 "asserts against its own re-derivation (the write-site census, the apostrophe count); mirror == SP")
PRODUCER.update({"T4F2": "this lane (the toolkit selfcheck, fix-up round 2 of 2)"})
CATCHER.update({"T4F2": "the orchestrator's landing review (the selfcheck in SP, full and --artifacts-only, and the "
                "broken copies); then the two blind toolkit reviews K1 and K2; Fable at the campaign-end review "
                "(OW-28)"})
LANES["K1C"] = ("acts_toolkit_review_k1c_a1", "toolkit_review_k1_continuation",
                "the continuation of blind toolkit review lane 1 (OW-19), by the bytes: K1 stopped at its own hard stop "
                "after section 3; this finishes sections 4-6 and gives the verdict over all six. Writes in OUT only")
PRODUCER.update({"K1C": "this lane (the K1 review, sections 4-6)"})
CATCHER.update({"K1C": "the orchestrator's reconciliation with K2 (the code review); the confirm lane after the "
                "orchestrator's TOOLKIT.md fixes; Fable at the campaign-end review (OW-28)"})
LANES["KC"] = ("acts_toolkit_confirm_kc_a1", "toolkit_confirm_kc",
               "the one blind confirm lane (OW-40) for the orchestrator's TOOLKIT.md fix: each of eleven corrections "
               "and the tier note against the bytes and the code, and no other change. Writes in OUT only")
PRODUCER.update({"KC": "this lane (the confirm review of the TOOLKIT.md fix)"})
CATCHER.update({"KC": "the orchestrator's landing review; Fable at the campaign-end review (OW-28)"})
LANES["LX1"] = ("acts_lexical_install_lx1_a1", "lexical_install_lx1",
                "blind check of Acts' lexical_layer.py copy by its bytes and code: one BOOKS row and the selftest-only "
                "24:7 option, and nothing else. Writes in OUT only")
LANES["LX2"] = ("acts_lexical_install_lx2_a1", "lexical_install_lx2",
                "blind check of Acts' lexical_layer.py copy by running it: strict and declared selftests, the 24:7 "
                "option attacked, tokens and provenance sampled. Writes in OUT and its build folder only")
LANES["LX3"] = ("acts_lexical_codes_lx3_a1", "lexical_codes_lx3",
                "blind check that the layer's undecoded parse codes are honestly undecoded. Writes in OUT and its build "
                "folder only")
PRODUCER.update({"LX1": "this lane (the byte check of the lexical copy)", "LX2": "this lane (the run check of the lexical copy)",
                 "LX3": "this lane (the check of undecoded codes)"})
CATCHER.update({k: "the orchestrator's install gate, which needs all three; Fable at the campaign-end review (OW-28)"
                for k in ("LX1", "LX2", "LX3")})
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
# The grant is read from the installed launch check, never typed here (OW-43 a). It is looked up after argument parsing
# so that --help (the entries test) loads before the Acts grant is installed.
from _launch_message_check import AUTHORITY  # noqa: E402
if "Acts" not in AUTHORITY:
    raise SystemExit("REFUSED: the installed launch check grants no authority for Acts")
GRANT = AUTHORITY["Acts"][0]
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
lm = json.loads(run("campaign/_launch_message_check.py", "--book", "Acts", "--message", str(msg)).stdout)
if lm["verdict"] != "MATCH":
    raise SystemExit("REFUSED: the launch message no longer MATCHes: %s" % lm["gaps"])
g = json.loads(run("campaign/_inflight_pin_guard.py", "--book", "Acts", "--target", "Acts/" + REC.name).stdout)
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
       "retry_reason": a.retry_reason, "book": "Acts",
       "lane": "phase0_" + lane, "role": role,
       "producer": PRODUCER[a.lane], "catcher": CATCHER[a.lane],
       "agent": "general-purpose subagent", "agent_id": a.agent_id, "parent_agent_id": "orchestrator",
       "model": "claude-opus-5-5", "model_actual": "PENDING - read from the completion usage block", "effort": "inherited",
       "orders": ("launch message file (E-62): verify the brief sha, read it whole, execute; %s grant; E-13 (NT "
                  "preamble); E-19; M8-EFFICIENCY-V1" % GRANT),
       "launch_message": str(msg), "launch_message_sha256": a.message_sha,
       "brief": "sp_durable/Acts/phase0_lanes/" + brief.name, "brief_sha256": a.brief_sha,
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
