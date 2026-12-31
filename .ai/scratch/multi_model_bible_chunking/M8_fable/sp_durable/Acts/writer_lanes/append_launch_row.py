#!/usr/bin/env python3
"""Append the launch receipt of one Acts writer part to SP/Acts/acts_writer_attempt_receipts.jsonl.

Ported 2026-12-10 by gen_receipt_scripts.py (counted replacements) from the previous book's writer-lane script; refusal rules unchanged. The row takes the shape of
the Phase 0 launch rows (m8_attempt_receipt.v1), plus the launch-message file (beside the brief, in writer_lanes/) and its sha256 (ledger E-62). The part's
runtime id goes in agent_id, never in parent_agent_id, which holds "orchestrator" (ledger E-63). The orders field names
OW-48, the owner's grant for this book. It refuses unless all of the following hold:
  - --launched-at is a measured ISO time no earlier than the message file and no later than now;
  - the brief is at --brief-sha;
  - the message file is at --message-sha, and `_launch_message_check.py --book Acts` still returns MATCH on it;
  - the pin guard is CLEAR on the receipts file;
  - the receipts file is at --expect-before (ABSENT for the first row);
  - the execution has no launch row yet;
  - for --execution N > 1, execution N-1 has a launch row AND a landing row (one the pin guard's lands() accepts).
It appends under an exclusive lock with an atomic replace and a post-write check.

usage: append_launch_row.py --part W01..W12 --agent-id ID --brief-sha SHA --message-sha SHA --expect-before SHA|ABSENT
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
REC = SP / "Acts" / "acts_writer_attempt_receipts.jsonl"
SCR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w"
SPANS = {"W01": "1:1-2:47", "W02": "3:1-5:42", "W03": "6:1-8:3", "W04": "8:4-9:43", "W05": "10:1-12:24", "W06": "12:25-14:28", "W07": "15:1-16:40", "W08": "17:1-19:41", "W09": "20:1-21:26", "W10": "21:27-23:35", "W11": "24:1-26:32", "W12": "27:1-28:31"}   # strategy_plan_Acts.json parts, W01-W12
PARTS = {p: ("acts_writer_%s_a1" % p, "writer_" + p,
             "Acts writer part %s (WEB %s): tile the part exactly with candidate chunk rows under the binding "
             "strategy, splicing every Greek string from the witnesses, and self-check with the tiling check, the "
             "part validator and the suite on private copies. Writes in OUT only" % (p, s)) for p, s in SPANS.items()}
# Every part needs an explicit producer and catcher (the Phase 0 tables once defaulted a wrong pair; E-75).
PRODUCER = {p: "this lane (Acts writer part %s, claude-opus-5-5 on grader_fallback, OW-25)" % p for p in PARTS}
CATCHER = {p: ("the orchestrator's independent re-run of check_tiling, _validate_writer_part_acts and the suite; the "
               "two blind row-review lanes (OW-19); Fable at the campaign-end review (OW-28)") for p in PARTS}
# The repair lane before review (2026-12-21): it rewords the listed sentences of the joined rows and writes no row of its own.
PARTS["R1"] = ("acts_writer_R1_a1", "writer_R1", "Acts repair writer: reword the sentences listed in writer/repair_pack.v2.jsonl (signs, places, counts), each against its evidence; no boundary, span or confidence. Writes in OUT only")
PRODUCER["R1"] = "this lane (Acts repair writer, claude-opus-5-5 on grader_fallback, OW-25)"
CATCHER["R1"] = ("the applier's refusals and the orchestrator's re-run of every check over the joined rows; the orchestrator's reading of every new "
                 "sentence against its old one; the two blind readers (OW-19); Fable at the campaign-end review (OW-28)")
# The one fix pass (OW-40, 2026-12-22): three lanes answer the items of fix_pass/packs by FIX or LEAVE; briefs and messages in fix_pass/tools.
for _p, _w in (("FX1", "the 7:1 edge of rows 027-028, the judge's four points on rows 119-121, rows 112-113, saved items and sign notes"),
               ("FX2", "Strong's citations a script could not decide"), ("FX3", "paragraph notes that describe their verse")):
    PARTS[_p] = ("acts_fix_%s_a1" % _p, "fix_%s" % _p, "Acts fix lane %s (the one fix pass, OW-40): answer every item of fix_pass/packs/pack_%s.jsonl (%s) by FIX or LEAVE with a reason, against the three texts and the word layer; self-check with apply_fix_acts.py and the suite on private copies. Writes in OUT only" % (_p, _p, _w))
    PRODUCER[_p] = "this lane (Acts fix lane %s, claude-opus-5-5 on grader_fallback, OW-25)" % _p
    CATCHER[_p] = ("the applier's refusals; the orchestrator's re-run of every check and reading of every answer; the confirm reader over every "
                   "changed row and its neighbours; Fable at the campaign-end review (OW-28)")
# The story writers of the dispute entries (2026-12-22): five lanes write reason, still_open, would_change_it and story for the entries of
# decision_trail/story_packets/SHARE_k_facts.md; briefs and messages in decision_trail/story_packets.
for _p in ("SW1", "SW2", "SW3", "SW4", "SW5"):
    PARTS[_p] = ("acts_story_%s_a1" % _p, "story_%s" % _p, "Acts story writer %s (the dispute entries): write reason, still_open, would_change_it and story for every entry of decision_trail/story_packets/SHARE_%s_facts.md from its record fields; self-check with check_stories_acts.py. Writes in OUT only" % (_p, _p[2]))
    PRODUCER[_p] = "this lane (Acts story writer %s, claude-opus-5-5 on grader_fallback, OW-25)" % _p
    CATCHER[_p] = ("check_stories_acts.py re-run by the orchestrator; the orchestrator's reading of every entry; the blind confirm reader over every entry against "
                   "its own record fields; check_minimum_trail.py; Fable at the campaign-end review (OW-28)")
DIRS = {p: (HERE.parent / "fix_pass" / "tools" if p.startswith("FX") else HERE.parent / "decision_trail" / "story_packets" if p.startswith("SW") else HERE) for p in PARTS}
if set(PRODUCER) != set(PARTS) or set(CATCHER) != set(PARTS):
    raise SystemExit("REFUSED: every part needs an explicit PRODUCER and CATCHER entry")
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
# 2026-12-22: an execution > 1 relaunched on its brief and message replaced in place (gated replace keeps the old bytes as NAME.pre_<sha12>);
# refused unless the previous execution's recorded brief survives as that copy at its sha and the brief now differs.
ap.add_argument("--same-names", action="store_true")
a = ap.parse_args()
att, lane, role = PARTS[a.part]
if a.execution < 1 or (a.execution > 1) != bool(a.retry_reason):
    raise SystemExit("REFUSED: --execution must be >= 1, and --retry-reason is required exactly when it is > 1")
eid = "%s#e%d" % (att, a.execution)
prev = "%s#e%d" % (att, a.execution - 1) if a.execution > 1 else None
if a.same_names and a.execution < 2:
    raise SystemExit("REFUSED: --same-names is only for an execution > 1")
tag = "" if a.execution == 1 or a.same_names else "_e%d" % a.execution
brief = DIRS[a.part] / ("BRIEF_%s%s.md" % (a.part, tag))
msg = DIRS[a.part] / ("launch_message_%s%s.txt" % (a.part, tag))
# 2026-12-22: the row's brief field is the checked file itself; a named brief that is not a file pins every target in the shared guard.
BRIEF_FIELD = "sp_durable/" + brief.resolve().relative_to(SP.resolve()).as_posix()
if not brief.is_file() or (SP.parent / BRIEF_FIELD).resolve() != brief.resolve():
    raise SystemExit("REFUSED: the row's brief field %s is not the brief file checked (%s)" % (BRIEF_FIELD, brief))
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
if a.same_names:
    old = [r.get("brief_sha256") for r in rows if r.get("record_kind") == "launch" and r.get("execution_id") == prev]
    old = old[0] if old else ""
    keep = brief.with_name(brief.name + ".pre_" + old[:12])
    if not old or old == a.brief_sha or not keep.is_file() or sha(keep.read_bytes()) != old:
        raise SystemExit("REFUSED: --same-names needs %s's brief kept as %s at its recorded sha %s, and a different brief now" % (prev, keep.name, old[:12]))
now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
row = {"schema": "m8_attempt_receipt.v1", "record_kind": "launch", "attempt_id": att, "execution_id": eid,
       "execution_of": att, "execution_ordinal": a.execution, "previous_execution_id": prev, "retry_of": prev,
       "retry_reason": a.retry_reason, "book": "Acts",
       "lane": lane, "role": role,
       "producer": PRODUCER[a.part], "catcher": CATCHER[a.part],
       "agent": "general-purpose subagent", "agent_id": a.agent_id, "parent_agent_id": "orchestrator",
       "model": "claude-opus-5-5", "model_actual": "PENDING - read from the completion usage block", "effort": "inherited",
       "orders": "launch message file (E-62): verify the brief sha, read it whole, execute; OW-48 grant; E-13 (NT "
                 "preamble); E-19; M8-EFFICIENCY-V1",
       "launch_message": str(msg), "launch_message_sha256": a.message_sha,
       "brief": BRIEF_FIELD, "brief_sha256": a.brief_sha,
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
