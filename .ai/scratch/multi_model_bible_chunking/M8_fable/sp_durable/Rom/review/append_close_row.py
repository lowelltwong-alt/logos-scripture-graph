#!/usr/bin/env python3
"""Receipt rows for the Romans close lanes (D1, D2, D3, D5, MERGED_A, MERGED_B), on rom_review_attempt_receipts.jsonl.

A separate recorder: the installed review recorders are pinned by the review harness and refuse lanes outside their own set, so they
stay as they are. Only the orchestrator runs this. Create-only by attempt: a second launch or completion of one attempt is refused.

  launch    --lane L --agent-id ID --launched-at T --recorded-at T --sent-file FILE [--expect-before SHA] [--dry-run]
            the message built for the lane, the sent bytes and the brief on disk must agree, and the message check must say MATCH
  complete  --lane L --out DIR --tokens N --tool-uses N --duration-ms N --outcome-file F --recorded-at T [--expect-before SHA] [--dry-run]
            the result file and every deliverable it lists must stand in DIR at the digests the result states
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BK, SP = HERE.parent, HERE.parents[1]
RCPT = BK / "rom_review_attempt_receipts.jsonl"
STAMP = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def refuse(m):
    raise SystemExit("REFUSED: " + m)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=("launch", "complete"))
    ap.add_argument("--lane", required=True)
    ap.add_argument("--recorded-at", required=True)
    for x in ("--agent-id", "--launched-at", "--sent-file", "--out", "--outcome-file", "--expect-before", "--model-actual"):
        ap.add_argument(x)
    for x in ("--tokens", "--tool-uses", "--duration-ms"):
        ap.add_argument(x, type=int)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    table = json.loads((BK / "close" / "close_lanes.v1.json").read_text(encoding="utf-8"))["lanes"]
    lane = table.get(a.lane) or refuse("%s is not in the close table" % a.lane)
    att = lane.get("attempt") or refuse("%s is not a lane that can be launched" % a.lane)
    if not STAMP.fullmatch(a.recorded_at):
        refuse("--recorded-at wants YYYY-MM-DDTHH:MM:SSZ")
    old = RCPT.read_bytes()
    if a.expect_before and sha(old) != a.expect_before:
        refuse("the receipts file moved (expected %s, is %s)" % (a.expect_before[:12], sha(old)[:12]))
    if not old.endswith(b"\n") or b"\r" in old:
        refuse("the receipts file is not whole LF lines")
    recs = [json.loads(x) for x in old.decode("utf-8").split("\n") if x.strip()]
    launched = [r for r in recs if r["record_kind"] == "launch" and r["attempt_id"] == att]
    done = [r for r in recs if r["record_kind"] == "completion" and r["attempt_id"] == att]
    base = {"schema": "m8_attempt_receipt.v1", "book": "Rom", "attempt_id": att}
    if a.kind == "launch":
        if launched:
            refuse("%s already has a launch row" % att)
        if not (a.agent_id and a.sent_file and STAMP.fullmatch(a.launched_at or "")):
            refuse("launch wants --agent-id, --sent-file and --launched-at")
        brief, msg = HERE / ("BRIEF_%s.md" % a.lane), HERE / ("launch_message_%s.txt" % a.lane)
        bb, mb = brief.read_bytes(), msg.read_bytes()
        if Path(a.sent_file).read_bytes() != mb:
            refuse("the sent message is not the built message (E-69)")
        if sha(bb) not in mb.decode("utf-8") or ("%s#e1" % att) not in bb.decode("utf-8"):
            refuse("the message does not carry the brief's digest, or the brief does not name the execution")
        env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
        c = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Rom", "--message", str(msg)], cwd=str(SP),
                           capture_output=True, text=True, encoding="utf-8", env=env)
        if json.loads(c.stdout).get("verdict") != "MATCH":
            refuse("the launch message check does not say MATCH")
        row = {**base, "record_kind": "launch", "execution_id": att + "#e1", "execution_of": att, "execution_ordinal": 1,
               "previous_execution_id": None, "retry_of": None, "retry_reason": None, "lane": "close_" + a.lane, "role": lane["role"],
               "producer": "this lane (%s, claude-opus-5-5, recorded grader_fallback (OW-25))" % a.lane, "catcher": lane["catcher"],
               "agent": "general-purpose subagent", "agent_id": a.agent_id, "parent_agent_id": "orchestrator", "model": "claude-opus-5-5",
               "model_actual": "PENDING - read from the completion usage block", "effort": "inherited",
               "orders": "launch message file (E-62): verify the brief sha, read it whole, execute; OW-36 grant; E-13; E-19; M8-EFFICIENCY-V1",
               "launch_message": str(msg), "launch_message_sha256": sha(mb), "brief": "sp_durable/Rom/review/" + brief.name,
               "brief_sha256": sha(bb), "launched_at": a.launched_at, "recorded_at": a.recorded_at}
    else:
        if len(launched) != 1 or done:
            refuse("%s has %d launch and %d completion rows" % (att, len(launched), len(done)))
        if not (a.out and a.outcome_file) or None in (a.tokens, a.tool_uses, a.duration_ms):
            refuse("complete wants --out, --outcome-file, --tokens, --tool-uses and --duration-ms")
        out = Path(a.out)
        rb = (out / lane["deliverable"]).read_bytes()
        res = json.loads(rb.decode("utf-8"))
        gone = [k for k in lane["keys"] if k not in res]
        if gone or res.get("attempt_id") != att or res.get(lane["verdict_key"]) not in lane["verdicts"]:
            refuse("the result file breaks the lane's schema (missing %s, verdict %r)" % (gone, res.get(lane["verdict_key"])))
        outputs = [{"path": str(out / lane["deliverable"]), "sha256": sha(rb)}]
        for d in res.get("deliverables") or []:
            if d["name"] == lane["deliverable"]:   # a file cannot hold its own digest; its bytes are hashed just above
                continue
            b = (out / d["name"]).read_bytes()
            if sha(b) != d["sha256"]:
                refuse("%s is not at the digest the result states" % d["name"])
            if d["name"] != lane["deliverable"]:
                outputs.append({"path": str(out / d["name"]), "sha256": sha(b)})
        ma = a.model_actual or "UNAVAILABLE at landing - the notification's usage block names no model; never inferred"
        row = {**base, "record_kind": "completion", "amends_execution_id": att + "#e1", "lane": "close_" + a.lane,
               "agent_id": launched[0]["agent_id"], "model_ordered": "claude-opus-5-5", "model_actual": ma,
               "model_actual_tier": "REPORTED" if a.model_actual else "UNAVAILABLE", "grader_role": "grader_fallback (OW-25)",
               "grader_fallback": {"applies": True, "model_ordered": "claude-opus-5-5", "model_actual": ma, "per": "OW-25"},
               "outcome": Path(a.outcome_file).read_text(encoding="utf-8").strip(), "tool_calls_used": a.tool_uses, "tool_uses": a.tool_uses,
               "subagent_tokens": a.tokens, "tokens_notification_unit": a.tokens, "duration_ms": a.duration_ms, "outputs": outputs,
               "recorded_at": a.recorded_at}
    new = old + (json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8")
    if not a.dry_run:
        tmp = RCPT.with_name(RCPT.name + ".tmp")
        tmp.write_bytes(new)
        if sha(RCPT.read_bytes()) != sha(old):
            tmp.unlink()
            refuse("the receipts file moved while this ran")
        os.replace(tmp, RCPT)
    print(json.dumps({"dry_run": a.dry_run, "kind": a.kind, "attempt": att, "before": sha(old), "after": sha(new)}))


if __name__ == "__main__":
    main()
