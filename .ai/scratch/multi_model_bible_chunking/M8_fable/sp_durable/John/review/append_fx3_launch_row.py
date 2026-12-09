#!/usr/bin/env python3
"""Append the launch receipt of one John FIXUP-3 author lane (FX3_W2, FX3_W4..FX3_W8) to
SP/John/review/john_review_attempt_receipts.jsonl.

Sibling derived 2026-11-17 from append_fx2_launch_row.py (scratch john_w/fx3src/port_fx3_appender.py); only the licence
module (fixup/fx3/fx3_licence.py, whose PINNED rows are the FIXUP-2 applied rows), the lane and brief names, the OUT
folder and the catcher text (land_fixup3.py with the TF-8 field digests; S4) differ. Refusal rules unchanged.

Sibling derived 2026-11-17 from append_fx1_launch_row.py (scratch john_w/fx2/gen_fx2_appender.py); only the lane
tables, the licence module (fixup/fx2/fx2_licence.py) and the rows_pinned path (taken from the licence module, since
the FIXUP-2 input lives under John/fixup, not John/writer) differ. Refusal rules unchanged.

Sibling derived 2026-11-16 from append_ctl_launch_row.py (scratch john_w/gen_fx1_appender.py); only the lane tables,
the brief folder (John/fixup) and two extra fields (allowed_change_map from fixup/fx1/fx1_licence.py, the same map
the lander's S1-ROUTING diff gate reads; rows_under_repair) differ. Refusal rules unchanged.

Sibling derived 2026-11-16 from append_review_launch_row.py (scratch john_w/gen_ctl_scripts.py) so that no
installed file is edited; only the lane tables differ. That file was derived 2026-11-16 from
../writer_lanes/append_launch_row.py;
refusal rules unchanged. The row takes the shape of
the Phase 0 launch rows (m8_attempt_receipt.v1), plus the launch-message file and its sha256 (ledger E-62). The part's
runtime id goes in agent_id, never in parent_agent_id, which holds "orchestrator" (ledger E-63). The orders field names
OW-36, the owner's grant for this book. It refuses unless all of the following hold:
  - --launched-at is a measured ISO time no earlier than the message file and no later than now;
  - the brief is at --brief-sha;
  - the message file is at --message-sha, and `_launch_message_check.py --book John` still returns MATCH on it;
  - the pin guard is CLEAR on the receipts file;
  - the receipts file is at --expect-before (ABSENT for the first row);
  - the execution has no launch row yet;
  - for --execution N > 1, execution N-1 has a launch row AND a landing row (one the pin guard's lands() accepts).
It appends under an exclusive lock with an atomic replace and a post-write check.

usage: append_fx3_launch_row.py --lane FX3_W6 --agent-id ID --brief-sha SHA --message-sha SHA --expect-before SHA|ABSENT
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
REC = SP / "John" / "review" / "john_review_attempt_receipts.jsonl"
SCR = (r"C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9"
       r"\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r")
sys.path.insert(0, str(SP / "John" / "fixup" / "fx3"))
import fx3_licence as L  # noqa: E402  the licence map the lander's diff gate reads
# FIXUP-3 parts (one data rule; FX3_<P> has its own brief, OUT and attempt).
PARTS = {"FX3_" + p: ("john_fixup3_%s_a1" % p, "fixup3:%s" % p,
                      "John FIXUP-3 author, part %s: carry out the controlling rulings' orders to this part inside "
                      "the licensed (row, field) pairs only. Writes in OUT only" % p) for p in L.PARTS}
OUTDIR = {p: "john_fx3\\" + p[4:] for p in PARTS}
BRIEFNAME = {p: "FIXUP3_BRIEF_%s" % p[4:] for p in PARTS}
# Every part needs an explicit producer and catcher (the Phase 0 tables once defaulted a wrong pair; E-75).
PRODUCER = {p: ("this lane (John FIXUP-3 author, part %s, claude-opus-5-5 on grader_fallback, OW-25)" % p[4:])
            for p in PARTS}
CATCHER = {p: ("the orchestrator's landing check (fixup/fx3/land_fixup3.py: the diff gate against the pinned "
               "FIXUP-2 applied rows and fx3_licence with exact spans, the TF-8 field digests before and after "
               "on every change entry, the Greek-run order guard, no MEASURED rise, the suite and role tokens, "
               "the frozen triage baseline, ngram7, tiling, the CWO re-sweep, the part validator with --book-index on "
               "the merged rows; for W2 the S3-07 record); S4, the next distinct check; Fable at the campaign-end "
               "review (OW-28)") for p in PARTS}
if set(PRODUCER) != set(PARTS) or set(CATCHER) != set(PARTS):
    raise SystemExit("REFUSED: every part needs an explicit PRODUCER and CATCHER entry")
sha = lambda b: hashlib.sha256(b).hexdigest()      # noqa: E731
ap = argparse.ArgumentParser()
ap.add_argument("--lane", dest="part", required=True, choices=sorted(PARTS))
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
brief = SP / "John" / "fixup" / ("%s%s.md" % (BRIEFNAME[a.part], tag))
msg = Path(SCR) / "john_review_msgs" / ("launch_message_%s%s.txt" % (a.part, tag))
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
lm = json.loads(run("campaign/_launch_message_check.py", "--book", "John", "--message", str(msg)).stdout)
if lm["verdict"] != "MATCH":
    raise SystemExit("REFUSED: the launch message no longer MATCHes: %s" % lm["gaps"])
g = json.loads(run("campaign/_inflight_pin_guard.py", "--book", "John", "--target", "John/review/" + REC.name).stdout)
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
       "retry_reason": a.retry_reason, "book": "John",
       "lane": lane, "role": role,
       "producer": PRODUCER[a.part], "catcher": CATCHER[a.part],
       "agent": "general-purpose subagent", "agent_id": a.agent_id, "parent_agent_id": "orchestrator",
       "model": "claude-opus-5-5", "model_actual": "PENDING - read from the completion usage block", "effort": "inherited",
       "orders": "launch message file (E-62): verify the brief sha, read it whole, execute; OW-36 grant; E-13 (NT "
                 "preamble); E-19; M8-EFFICIENCY-V1",
       "launch_message": str(msg), "launch_message_sha256": a.message_sha,
       "brief": "sp_durable/John/fixup/" + brief.name, "brief_sha256": a.brief_sha,
       "allowed_change_map": [{"row": k[0], "field": k[1], "kind": v["kind"], "orders": v["orders"]}
                              for k, v in L.part_licence(a.part[4:]).items()],
       "rows_under_repair": sorted({k[0] for k in L.part_licence(a.part[4:])}),
       "rows_pinned": {"path": "sp_durable/" + L.PINNED.relative_to(SP).as_posix(), "sha256": L.PINNED_SHA},
       "launched_at": a.launched_at, "recorded_at": now, "outcome": "RUNNING",
       "output_dir": SCR + "\\" + OUTDIR[a.part] + tag,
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
