#!/usr/bin/env python3
"""Append the launch receipt of one Revelation review-round lane to SP/Rev/review/rev_review_attempt_receipts.jsonl.

Built 2026-12-09 by lane rev_review_tooling_r0_a1 on the pattern of ../writer_lanes/append_launch_row.py (and John's
review recorder for the form): schema m8_attempt_receipt.v1, record_kind "launch", plus the launch-message file and its
sha256 (E-62). The lane's runtime id goes in agent_id, never in parent_agent_id, which holds "orchestrator" (E-63). It
refuses unless all of the following hold:
  - AT LOAD (E-92): this recorder's own tables (SCR, PARTS, L3_SCOPES, LANE_TOKENS, ATTEMPT_FMT, LENS_MODEL) equal
    build_review_launch.py's, read beside this file by ast and never run, so the attempt id it records is the one the
    builder put in the brief;
  - --launched-at is a measured ISO time (the prelaunch gate's), no earlier than the message file and no later than now;
  - the brief is at --brief-sha, and the message file is at --message-sha and still MATCHes
    `_launch_message_check.py --book Rev`;
  - the pin guard is CLEAR on the receipts file, and the receipts file is at --expect-before (ABSENT for the first row);
  - the execution has no launch row yet; for --execution N > 1, execution N-1 has a launch row AND a landing row;
  - FIXUP (OW-40): --execution 1 only, and no receipt row of any kind for the part's FIXUP attempt.
It appends under an exclusive lock with an atomic replace and a post-write check.
WRITE SITES (E-67): the receipts file, and beside it <receipts>.lock (created exclusively, removed at exit) and
<receipts>.tmp (written, then replaced into the receipts file). Nothing else.

usage: append_review_launch_row.py --lane LANE (--part W1..W10 | --half A|B for PB (OW-46) | [--half A|B] for L3)
                                   --agent-id ID --brief-sha SHA
                                   --message-sha SHA --expect-before SHA|ABSENT --launched-at ISO
                                   [--execution N --retry-reason TEXT]
"""
import argparse
import ast
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SP = HERE.parents[1]
sys.path.insert(0, str(SP / "campaign"))
from _inflight_pin_guard import lands  # noqa: E402  one landing rule, shared with the pin guard
REC = HERE / "rev_review_attempt_receipts.jsonl"
SCR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r"
PARTS = ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W10"]
L3_SCOPES = {"ALL": ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W10"],
             "A": ["W1", "W2", "W3", "W4", "W5"], "B": ["W6", "W7", "W8", "W9", "W10"]}
PB_HALVES = {"A": ["W1", "W2", "W3", "W4", "W5"], "B": ["W6", "W7", "W8", "W9", "W10"]}   # OW-46 rule 2 (lane R1)
LANE_TOKENS = ["L1", "L1F", "L2", "L3", "PB", "PB2", "FIXUP", "RC"]
ATTEMPT_FMT = "rev_review_%s_%s_a1"
LENS_MODEL = {"L1": "opus", "L2": "fable", "L1F": "fable", "L3": "opus", "PB": "fable", "PB2": "fable",
              "FIXUP": "opus", "RC": "fable"}
MINE = {"SCR": SCR, "PARTS": PARTS, "L3_SCOPES": L3_SCOPES, "PB_HALVES": PB_HALVES, "LANE_TOKENS": LANE_TOKENS,
        "ATTEMPT_FMT": ATTEMPT_FMT, "LENS_MODEL": LENS_MODEL}
_B = {}
for _n in ast.parse((HERE / "build_review_launch.py").read_text(encoding="utf-8")).body:
    if isinstance(_n, ast.Assign) and isinstance(_n.targets[0], ast.Name) and _n.targets[0].id in MINE:
        _B[_n.targets[0].id] = ast.literal_eval(_n.value)
_diff = sorted(k for k in MINE if _B.get(k) != MINE[k])
if _diff:
    raise SystemExit("REFUSED: this recorder's %s differ from build_review_launch.py's (E-92)" % ", ".join(_diff))
ROLE = {"L1": "Revelation review lens L1, literary form (devices and scenes first), blind, on part %s",
        "L1F": "Revelation review lens L1F, the literary-form lens on Fable, blind, on part %s (a hardest-part upgrade)",
        "L2": "Revelation review lens L2, original language (RP and its differences from SBLGNT first), blind, on part %s",
        "L3": "Revelation review lens L3, cross-book (allusion extent), conditional, on scope %s, blind to the lens disputes",
        "PB": "Revelation BOSS ruling, round 1, batched (OW-46), on half %s: per part ACCEPT, ACCEPT_WITH_CORRECTIONS "
              "or FIXUP",
        "PB2": "Revelation BOSS ruling, round 2, on part %s's FIXUP rows: ACCEPT or ACCEPT_WITH_CORRECTIONS",
        "FIXUP": "Revelation writer re-execution on part %s under the BOSS's FIXUP orders (OW-40: the part's only one)",
        "RC": "Revelation blind confirm of an orchestrator byte fix on part %s (OW-40)"}
CATCHER = {"L1": "the BOSS lane PB, which rules on every finding; Fable at the campaign-end review (OW-28)",
           "L1F": "the BOSS lane PB, which rules on every finding; Fable at the campaign-end review (OW-28)",
           "L2": "the BOSS lane PB, which rules on every finding; Fable at the campaign-end review (OW-28)",
           "L3": "Fable at the campaign-end review (OW-28); its findings move no seam (strategy section 8 rule 8)",
           "PB": "the orchestrator's applier (exact match and digest) and the writer validator; Fable at the campaign end",
           "PB2": "the orchestrator's applier (exact match and digest) and the writer validator; Fable at the campaign end",
           "FIXUP": "the BOSS lane PB2 on the FIXUP rows; the orchestrator's re-run of the part validator and suite",
           "RC": "the orchestrator's landing check; Fable at the campaign-end review (OW-28)"}
sha = lambda b: hashlib.sha256(b).hexdigest()      # noqa: E731
ap = argparse.ArgumentParser()
ap.add_argument("--lane", required=True, choices=LANE_TOKENS)
ap.add_argument("--part", choices=PARTS)
ap.add_argument("--half", choices=["A", "B"])
ap.add_argument("--agent-id", required=True)
ap.add_argument("--brief-sha", required=True)
ap.add_argument("--message-sha", required=True)
ap.add_argument("--expect-before", required=True)
ap.add_argument("--launched-at", required=True)
ap.add_argument("--execution", type=int, default=1)
ap.add_argument("--retry-reason")
a = ap.parse_args()
if a.lane == "L3":
    if a.part:
        raise SystemExit("REFUSED: L3 takes --half A|B or no scope flag, never --part")
    scope = a.half or "ALL"
elif a.lane == "PB":           # OW-46 rule 2 (lane R1): the round-1 BOSS runs per half, never per part
    if a.part or not a.half:
        raise SystemExit("REFUSED: PB takes --half A|B and never --part (OW-46)")
    scope = a.half
elif a.half or not a.part:
    raise SystemExit("REFUSED: %s takes --part and no --half" % a.lane)
else:
    scope = a.part
if a.execution < 1 or (a.execution > 1) != bool(a.retry_reason):
    raise SystemExit("REFUSED: --execution must be >= 1, and --retry-reason is required exactly when it is > 1")
if a.lane == "FIXUP" and a.execution > 1:
    raise SystemExit("REFUSED: OW-40 allows one FIXUP execution per part")
att = ATTEMPT_FMT % (a.lane.lower(), scope.lower())
eid = "%s#e%d" % (att, a.execution)
prev = "%s#e%d" % (att, a.execution - 1) if a.execution > 1 else None
tag = "" if a.execution == 1 else "_e%d" % a.execution
brief = HERE / ("BRIEF_%s_%s%s.md" % (a.lane, scope, tag))
msg = HERE / ("launch_message_%s_%s%s.txt" % (a.lane, scope, tag))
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
g = json.loads(run("campaign/_inflight_pin_guard.py", "--book", "Rev", "--target", "Rev/review/" + REC.name).stdout)
if g["verdict"] != "CLEAR":
    raise SystemExit("REFUSED by pin guard: %s" % json.dumps(g)[-300:])
try:
    before = REC.read_bytes()        # opened by its exact path; no existence check (E-19)
except FileNotFoundError:
    before = None
if (a.expect_before == "ABSENT") != (before is None) or (before is not None and sha(before) != a.expect_before):
    raise SystemExit("REFUSED: receipts are at %s, not --expect-before"
                     % (sha(before)[:12] if before is not None else "ABSENT"))
before = before or b""
if b"\r" in before:
    raise SystemExit("REFUSED: CR bytes in the receipts")
rows = [json.loads(x) for x in before.decode("utf-8").splitlines() if x.strip()]
launched = {r.get("execution_id") for r in rows if r.get("record_kind") == "launch"}
landed = {x for r in rows if lands(r) for x in (r.get("execution_id"), r.get("amends_execution_id")) if x}
if eid in launched:
    raise SystemExit("REFUSED: %s already has a launch row" % eid)
if a.lane == "FIXUP" and any(att in (r.get("attempt_id"), str(r.get("execution_id") or "").split("#")[0],
                                     str(r.get("amends_execution_id") or "").split("#")[0]) for r in rows):
    raise SystemExit("REFUSED: %s already has a receipt row; OW-40 allows one FIXUP execution per part" % att)
if prev and not (prev in launched and prev in landed):
    raise SystemExit("REFUSED: %s needs a launch row and a landing row before %s may launch" % (prev, eid))
model = LENS_MODEL[a.lane]
row = {"schema": "m8_attempt_receipt.v1", "record_kind": "launch", "attempt_id": att, "execution_id": eid,
       "execution_of": att, "execution_ordinal": a.execution, "previous_execution_id": prev, "retry_of": prev,
       "retry_reason": a.retry_reason, "book": "Rev", "lane": "review_%s_%s" % (a.lane, scope),
       "role": ROLE[a.lane] % scope + ". Writes in OUT only",
       "producer": "this lane (%s, %s; OW-42, OW-44)" % (a.lane, {"opus": "claude-opus-5-5", "fable": "Fable"}[model]),
       "catcher": CATCHER[a.lane],
       "agent": "general-purpose subagent", "agent_id": a.agent_id, "parent_agent_id": "orchestrator",
       "model": {"opus": "claude-opus-5-5", "fable": "fable"}[model],
       "model_actual": "PENDING - read from the completion usage block", "effort": "inherited",
       "orders": "launch message file (E-62): verify the brief sha, read it whole, execute; OW-36 grant; OW-42 and "
                 "OW-44 model line; E-13 (NT preamble); E-19; M8-EFFICIENCY-V1",
       "launch_message": str(msg), "launch_message_sha256": a.message_sha,
       "brief": "sp_durable/Rev/review/" + brief.name, "brief_sha256": a.brief_sha,
       "launched_at": a.launched_at, "recorded_at": _now, "outcome": "RUNNING",
       "output_dir": SCR + "\\lane_%s_%s%s" % (a.lane, scope, tag),
       "tokens_unit_note": "at landing record BOTH units: notification (the ceiling unit, OW-28) and spend (usage "
                           "fields, E-55); for a Fable lane also the Fable weekly percentage where it can be read (OW-44)"}
after = (before + (b"" if not before or before.endswith(b"\n") else b"\n")
         + (json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8"))
lock = REC.with_suffix(REC.suffix + ".lock")
fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
try:
    try:
        now_b = REC.read_bytes()
    except FileNotFoundError:
        now_b = b""
    if now_b != before:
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
print(json.dumps({"appended": eid, "model": row["model"], "receipts": [sha(before), sha(after)]}))
