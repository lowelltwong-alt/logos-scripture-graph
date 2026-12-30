"""Append one launch or landing row for a review lane (reader, fix, confirm) to Mark/mark_review_attempt_receipts.jsonl.
Append-only, pinned by --expect-before, under an exclusive lock, replaced atomically and read back. Run it only through
guarded_run.py with the receipts file as target.
  launch   refuses unless the brief and message files stand at their digests in Mark/review/, the message MATCHes with
           --lane-model equal to --model (the model the launch call was given), and the execution is new.
           After the write the in-flight pin guard must name this lane on its brief and on the rows it reads (the ruling lane
           reads its packet, not the rows file); if not, the
           row is taken back. Lanes RECORD_* and FIND_* (role record_check) are checked by p0_scripts/launch_check_lean.py and need
           --reads, the packet or index file they read, under SP. Lanes BLIND_* read only their own folder outside SP, and the contract.
  landing  refuses unless the execution was launched and has no landing yet; output digests are measured here.
usage: append_review_row.py launch --lane READER_F --attempt mark_reader_F_a1 --execution 1 --model M --agent-id ID
                            --launched-at ISO --expect-before SHA|ABSENT
       append_review_row.py landing --attempt mark_reader_F_a1 --execution 1 --agent-id ID --outcome-file F
                            --tokens N --tools N --ms N [--output FILE ...] --expect-before SHA     |  --dry on either"""
import argparse, hashlib, json, os, re, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent; SP = BK.parent; REC = BK / "mark_review_attempt_receipts.jsonl"
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def die(m): raise SystemExit("append_review_row: REFUSED: " + m)


ap = argparse.ArgumentParser(); ap.add_argument("kind", choices=["launch", "landing"])
for f in ("lane", "attempt", "model", "agent-id", "launched-at", "outcome-file", "expect-before", "reads"): ap.add_argument("--" + f)
for f in ("execution", "tokens", "tools", "ms"): ap.add_argument("--" + f, type=int)
ap.add_argument("--output", action="append", default=[]); ap.add_argument("--dry", action="store_true"); a = ap.parse_args()
need = ["attempt", "execution", "agent_id", "expect_before"] + (["lane", "model", "launched_at"] if a.kind == "launch" else ["outcome_file", "tokens", "tools", "ms"])
trail = str(a.lane).startswith(("RECORD", "FIND")); need += ["reads"] if trail else []   # role record_check: another launch check, and the file it reads must be named
if any(getattr(a, k) in (None, "") for k in need): die("missing: " + ", ".join(k for k in need if getattr(a, k) in (None, "")))
before = REC.read_bytes() if REC.exists() else None
if a.expect_before != ("ABSENT" if before is None else sha(before)): die("receipts are at %s" % ("ABSENT" if before is None else sha(before)[:12]))
before = before or b""; rows = [json.loads(x) for x in before.decode("utf-8").split("\n") if x.strip()]
eid = "%s#e%d" % (a.attempt, a.execution); now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
launched = [r for r in rows if r["record_kind"] == "launch" and r["execution_id"] == eid]; landed = [r for r in rows if r["record_kind"] == "completion" and r["amends_execution_id"] == eid]
if a.kind == "launch":
    if launched: die("%s already has a launch row" % eid)
    b, m = HERE / ("BRIEF_%s.md" % a.lane), HERE / ("launch_message_%s.txt" % a.lane); bb, mb = b.read_bytes(), m.read_bytes()
    floor = datetime.fromtimestamp(m.stat().st_mtime, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", a.launched_at) or not floor <= a.launched_at <= now: die("--launched-at is not a measured time between the build and now")
    named = re.search(r"^BRIEF: (.+?) sha256 ([0-9a-f]{64})$", mb.decode("utf-8").replace("\r", ""), re.M); at = Path(named[1]) if named and a.lane.startswith("BLIND") else b   # a BLIND lane reads its brief outside this folder; the one here is a copy, byte for byte
    if at.read_bytes() != bb: die("the brief the message names is not the one kept here")
    if ("BRIEF: %s sha256 %s" % (at, sha(bb))) not in mb.decode("utf-8") or eid not in bb.decode("utf-8"): die("the message does not name this brief at its digest, or the brief names another execution")
    r = subprocess.run([sys.executable, "-B", "Mark/p0_scripts/launch_check_lean.py" if trail else "campaign/_launch_message_check.py", "--book", "Mark", "--message", str(m), "--lane-model", a.model], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"))
    if json.loads(r.stdout)["verdict"] != "MATCH": die("the launch message does not MATCH: %s" % json.loads(r.stdout)["gaps"])
    row = {"schema": "m8_attempt_receipt.v1", "record_kind": "launch", "attempt_id": a.attempt, "execution_id": eid, "execution_ordinal": a.execution, "book": "Mark", "lane": a.lane, "agent": "general-purpose subagent", "agent_id": a.agent_id,
           "parent_agent_id": "orchestrator", "model": a.model, "model_actual": "PENDING", "orders": "launch message file (E-62); OW-48 grant; OW-49 lean process; E-13; E-19; M8-EFFICIENCY-V1", "launch_message": str(m), "launch_message_sha256": sha(mb),
           "brief": "sp_durable/Mark/review/" + b.name, "brief_sha256": sha(bb), "launched_at": a.launched_at, "recorded_at": now, "outcome": "RUNNING"}
else:
    if len(launched) != 1 or landed: die("%s has %d launch rows and %d landings" % (eid, len(launched), len(landed)))
    if launched[0]["agent_id"] != a.agent_id: die("the agent is not the one launched")
    text = Path(a.outcome_file).read_text(encoding="utf-8").strip()
    if not re.match(r"(COMPLETED|PARTIAL|FAILED|STOPPED) - ", text): die("the outcome must open with COMPLETED, PARTIAL, FAILED or STOPPED and ' - '")
    row = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Mark", "attempt_id": a.attempt, "amends_execution_id": eid, "lane": launched[0]["lane"], "agent_id": a.agent_id, "model_ordered": launched[0]["model"],
           "model_actual": "UNAVAILABLE at landing - the notification names no model; never inferred", "model_actual_tier": "UNAVAILABLE", "outcome": text, "tool_calls_used": a.tools, "subagent_tokens": a.tokens, "duration_ms": a.ms,
           "usage_tier": "REPORTED (completion notification, usage block)", "outputs": {Path(f).name: sha(Path(f).read_bytes()) for f in a.output}, "recorded_at": now}
after = before + (json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8")
if not a.dry:
    lock = REC.with_suffix(REC.suffix + ".lock"); fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    try:
        if (REC.read_bytes() if REC.exists() else b"") != before: die("receipts changed under the lock")
        t = REC.with_suffix(REC.suffix + ".tmp"); t.write_bytes(after); os.replace(t, REC)
        if sha(REC.read_bytes()) != sha(after): raise SystemExit("FAILED: receipt read-back; inspect before any further append")
        if a.kind == "launch":   # the guard must see this lane: a brief it cannot find gives no pins, and it then reads CLEAR
            reads = "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md" if a.lane.startswith("BLIND") else a.reads if trail else "Mark/review/r1/ruling%s/RULING_case.md" % ("" if a.execution == 1 else "_e%d" % a.execution) if a.lane.startswith("RULING") else "Mark/review/r1/fix_out_v2/rows_fixed.jsonl" if a.lane.startswith("CONFIRM") else "Mark/review/r1/reviewed_rows.jsonl"   # what this lane reads
            g = subprocess.run([sys.executable, "-B", "campaign/_inflight_pin_guard.py", "--book", "Mark", "--target", "Mark/review/" + b.name, "--target", reads], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"))
            j = json.loads(g.stdout[g.stdout.index("{"):]); blind = [k for k, v in j["targets"].items() if not any(b["execution_id"] == eid and not b["pinned_in"][0].startswith("UNREADABLE") for b in v["pinned_by"])]
            if blind or j["verdict"] != "PINNED":
                if before: t.write_bytes(before); os.replace(t, REC)
                else: REC.unlink()
                raise SystemExit("ROLLED BACK: the pin guard does not see %s on %s; the lane IS running and needs a launch row" % (eid, blind or j["verdict"]))
    finally:
        os.close(fd); lock.unlink()
print(json.dumps({"kind": a.kind, "execution": eid, "receipts": sha(after), "lines": after.count(b"\n"), "dry": a.dry}))
