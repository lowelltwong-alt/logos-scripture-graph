#!/usr/bin/env python3
"""Append the launch receipt of one Revelation writer part to SP/Rev/rev_writer_attempt_receipts.jsonl.

Ported 2026-12-09 by gen_receipt_scripts.py (counted replacements) from the previous book's writer-lane script; refusal rules unchanged. The row takes the shape of
the Phase 0 launch rows (m8_attempt_receipt.v1), plus the launch-message file (beside the brief, in writer_lanes/) and its sha256 (ledger E-62). The part's
runtime id goes in agent_id, never in parent_agent_id, which holds "orchestrator" (ledger E-63). The orders field names
OW-36, the owner's grant for this book. It refuses unless all of the following hold:
  - --launched-at is a measured ISO time no earlier than the message file and no later than now;
  - the brief is at --brief-sha;
  - the message file is at --message-sha, and `_launch_message_check.py --book Rev` still returns MATCH on it;
  - the pin guard is CLEAR on the receipts file;
  - the receipts file is at --expect-before (ABSENT for the first row);
  - the execution has no launch row yet;
  - its attempt ids, parts and OUT root equal build_writer_launch.py's (read by ast; added for Revelation);
  - for --execution N > 1, execution N-1 has a launch row AND a landing row (one the pin guard's lands() accepts).
It appends under an exclusive lock with an atomic replace and a post-write check.
WRITE SITES (E-67): the receipts file, and beside it <receipts file>.lock (created exclusively, removed at exit) and
<receipts file>.tmp (written, then replaced into the receipts file). It writes no other file itself.

usage: append_launch_row.py --part W1..W10 --agent-id ID --brief-sha SHA --message-sha SHA --expect-before SHA|ABSENT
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
REC = SP / "Rev" / "rev_writer_attempt_receipts.jsonl"
SCR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w"
SPANS = {"W1": "1:1-1:20", "W2": "2:1-3:22", "W3": "4:1-5:14", "W4": "6:1-8:5", "W5": "8:6-11:14", "W6": "11:15-13:18", "W7": "14:1-16:21", "W8": "17:1-19:10", "W9": "19:11-21:8", "W10": "21:9-22:21"}   # strategy_plan_Rev.json parts
PARTS = {p: ("rev_writer_%s_a1" % p, "writer_" + p,
             "Revelation writer part %s (WEB %s): tile the part exactly with candidate chunk rows under the binding "
             "strategy, splicing every Greek string from the witnesses, and self-check with the tiling check, the "
             "part validator and the suite on private copies. Writes in OUT only" % (p, s)) for p, s in SPANS.items()}
# Every part needs an explicit producer and catcher (the Phase 0 tables once defaulted a wrong pair; E-75).
PRODUCER = {p: "this lane (Revelation writer part %s, claude-opus-5-5 as bounded build work checked by Fable, OW-42)" % p for p in PARTS}
CATCHER = {p: ("the orchestrator's independent re-run of check_tiling, _validate_writer_part_rev and the suite; the "
               "two blind Fable row-review lanes (OW-19, OW-42); Fable at the campaign-end review (OW-28)") for p in PARTS}
if set(PRODUCER) != set(PARTS) or set(CATCHER) != set(PARTS):
    raise SystemExit("REFUSED: every part needs an explicit PRODUCER and CATCHER entry")
# Added for Revelation (gen_receipt_scripts.py): the recorder's attempt ids, parts and writer OUT root must equal the
# builder's, read from build_writer_launch.py beside this file by ast (never run).
import ast  # noqa: E402
_B = {}
for _n in ast.parse((HERE / "build_writer_launch.py").read_text(encoding="utf-8")).body:
    if isinstance(_n, ast.Assign) and isinstance(_n.targets[0], ast.Name) and _n.targets[0].id in ("ATTEMPT_FMT", "PARTS",
                                                                                                    "SCR"):
        _B[_n.targets[0].id] = ast.literal_eval(_n.value.args[0] if isinstance(_n.value, ast.Call) else _n.value)
if sorted(_B) != ["ATTEMPT_FMT", "PARTS", "SCR"]:
    raise SystemExit("REFUSED: build_writer_launch.py no longer defines ATTEMPT_FMT, PARTS and SCR as literals")
if (sorted(PARTS) != sorted(_B["PARTS"]) or any(PARTS[p][0] != _B["ATTEMPT_FMT"] % p for p in PARTS)
        or _B["SCR"] != SCR):
    raise SystemExit("REFUSED: this recorder's attempt ids, parts or OUT root differ from build_writer_launch.py's")
sha = lambda b: hashlib.sha256(b).hexdigest()      # noqa: E731
ap = argparse.ArgumentParser()
ap.add_argument("--part", required=True, choices=sorted(PARTS))
ap.add_argument("--agent-id", required=True)
ap.add_argument("--brief-sha", required=True)
ap.add_argument("--message-sha", required=True)
ap.add_argument("--expect-before", required=True)
ap.add_argument("--launched-at", required=True)
ap.add_argument("--execution", type=int, default=1)
ap.add_argument("--retry-reason")
a = ap.parse_args()
att, lane, role = PARTS[a.part]
if a.execution < 1 or (a.execution > 1) != bool(a.retry_reason):
    raise SystemExit("REFUSED: --execution must be >= 1, and --retry-reason is required exactly when it is > 1")
eid = "%s#e%d" % (att, a.execution)
prev = "%s#e%d" % (att, a.execution - 1) if a.execution > 1 else None
tag = "" if a.execution == 1 else "_e%d" % a.execution
brief = HERE / ("BRIEF_%s%s.md" % (a.part, tag))
msg = HERE / ("launch_message_%s%s.txt" % (a.part, tag))
_now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
_floor = datetime.fromtimestamp(msg.stat().st_mtime, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", a.launched_at) or not _floor <= a.launched_at <= _now:
    raise SystemExit("REFUSED: --launched-at %s is not a measured time in [%s, %s]" % (a.launched_at, _floor, _now))
if sha(brief.read_bytes()) != a.brief_sha:
    raise SystemExit("REFUSED: the brief is not at --brief-sha")
if sha(msg.read_bytes()) != a.message_sha:
    raise SystemExit("REFUSED: the launch message is not at --message-sha")
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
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
       "lane": lane, "role": role,
       "producer": PRODUCER[a.part], "catcher": CATCHER[a.part],
       "agent": "general-purpose subagent", "agent_id": a.agent_id, "parent_agent_id": "orchestrator",
       "model": "claude-opus-5-5", "model_actual": "PENDING - read from the completion usage block", "effort": "inherited",
       "orders": "launch message file (E-62): verify the brief sha, read it whole, execute; OW-36 grant; E-13 (NT "
                 "preamble); E-19; M8-EFFICIENCY-V1",
       "launch_message": str(msg), "launch_message_sha256": a.message_sha,
       "brief": "sp_durable/Rev/writer_lanes/" + brief.name, "brief_sha256": a.brief_sha,
       "launched_at": a.launched_at, "recorded_at": now, "outcome": "RUNNING",
       "output_dir": SCR + "\\lane_" + a.part + tag,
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
