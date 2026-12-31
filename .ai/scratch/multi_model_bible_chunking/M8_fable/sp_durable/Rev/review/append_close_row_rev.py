#!/usr/bin/env python3
"""Receipt rows for the Revelation close lanes (D1, D2, D3, D5, MERGED_A, MERGED_B), on Rev/review/rev_review_attempt_receipts.jsonl.

Ported 2026-12-22 by CK1 (rev_close_kit_build_ck1_a1#e1) from Rom/review/append_close_row.py, by reading. A separate recorder:
Revelation's installed review tooling stays as it is. Only the orchestrator runs this. Create-only by attempt: a second launch or
completion of one attempt is refused. What differs from the recorder it was ported from:
  * EACH LANE'S OWN MODEL. The model and the Agent-tool model word come from Rev/close/lane_params.v1.json `lane_models`, and the
    caller states both (--model-ordered, --agent-model): a launch whose stated model differs from the lane's is refused, and so is
    a brief whose LANE-MODEL line or a message whose model sentence names another model. OW-25's grader_fallback is not recorded:
    OW-42 superseded it for this book; the producer names OW-42 and OW-44 as Revelation's review rows do.
  * The receipts file is Revelation's review receipts file, where land_merged_lanes.py reads the merged lanes' launch rows.

  launch    --lane L --agent-id ID --model-ordered M --agent-model W --launched-at T --recorded-at T --sent-file FILE
            [--expect-before SHA] [--dry-run]
  complete  --lane L --out DIR --tokens N --tool-uses N --duration-ms N --outcome-file F --recorded-at T [--model-actual M]
            [--expect-before SHA] [--dry-run]

STOPPED RUNS (added 2026-12-22, form of rev_p0_t2_accept_ta2_a1). A run that stopped before its work is completed with --stopped: its
result must carry the verdict not_delivered_hard_stop and its outcome must begin with STOPPED_. Only then may the same attempt be
launched again, once per stop, as the next execution (#e2, ...), with --retry-reason. A run that delivered can never be relaunched.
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
RCPT = HERE / "rev_review_attempt_receipts.jsonl"
STAMP = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ")
LANE_RX = re.compile(r"[Tt]his lane runs on (claude-[a-z0-9-]*[a-z0-9])")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def refuse(m):
    raise SystemExit("REFUSED: " + m)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=("launch", "complete"))
    ap.add_argument("--lane", required=True)
    ap.add_argument("--recorded-at", required=True)
    for x in ("--agent-id", "--launched-at", "--sent-file", "--out", "--outcome-file", "--expect-before", "--model-actual",
              "--model-ordered", "--agent-model"):
        ap.add_argument(x)
    for x in ("--tokens", "--tool-uses", "--duration-ms"):
        ap.add_argument(x, type=int)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--stopped", action="store_true")
    ap.add_argument("--retry-reason")
    a = ap.parse_args()
    table = json.loads((BK / "close" / "close_lanes.v1.json").read_text(encoding="utf-8"))["lanes"]
    lane = table.get(a.lane) or refuse("%s is not in the close table" % a.lane)
    att = lane.get("attempt") or refuse("%s is not a lane that can be launched" % a.lane)
    lm = (json.loads((BK / "close" / "lane_params.v1.json").read_text(encoding="utf-8")).get("lane_models") or {}).get(a.lane)
    if not lm or not lm.get("model") or not lm.get("agent_model"):
        refuse("%s has no model in Rev/close/lane_params.v1.json lane_models" % a.lane)
    model = lm["model"]
    if not STAMP.fullmatch(a.recorded_at):
        refuse("--recorded-at wants YYYY-MM-DDTHH:MM:SSZ")
    old = RCPT.read_bytes()
    if a.expect_before and sha(old) != a.expect_before:
        refuse("the receipts file moved (expected %s, is %s)" % (a.expect_before[:12], sha(old)[:12]))
    if not old.endswith(b"\n") or b"\r" in old:
        refuse("the receipts file is not whole LF lines")
    recs = [json.loads(x) for x in old.decode("utf-8").split("\n") if x.strip()]
    launched = [r for r in recs if r.get("record_kind") == "launch" and r.get("attempt_id") == att]
    done = [r for r in recs if r.get("record_kind") == "completion" and r.get("attempt_id") == att]
    n = len(launched)
    if sorted(r["execution_id"] for r in launched) != ["%s#e%d" % (att, i + 1) for i in range(n)]:
        refuse("the launch rows of %s are not #e1 to #e%d, one each" % (att, n))
    ended = {r.get("amends_execution_id"): str(r.get("outcome")) for r in done}
    if len(ended) != len(done) or not set(ended) <= {r["execution_id"] for r in launched}:
        refuse("the completion rows of %s do not match its launch rows one to one" % att)
    base = {"schema": "m8_attempt_receipt.v1", "record_kind": None, "book": "Rev", "attempt_id": att}
    if a.kind == "launch":
        if any(not ended.get(r["execution_id"], "").startswith("STOPPED_") for r in launched):
            refuse("%s already has a launch row that is not recorded as STOPPED_" % att)
        if bool(launched) != bool(a.retry_reason) or a.stopped:
            refuse("--retry-reason goes with a relaunch, and only with one; --stopped goes with complete")
        ex, before = "%s#e%d" % (att, n + 1), (launched[-1]["execution_id"] if launched else None)
        if not (a.agent_id and a.sent_file and STAMP.fullmatch(a.launched_at or "")):
            refuse("launch wants --agent-id, --sent-file and --launched-at")
        if a.model_ordered != model or a.agent_model != lm["agent_model"]:
            refuse("%s runs on %s (Agent model %r); the launch states %s (Agent model %r)"
                   % (a.lane, model, lm["agent_model"], a.model_ordered, a.agent_model))
        brief, msg = HERE / ("BRIEF_%s.md" % a.lane), HERE / ("launch_message_%s.txt" % a.lane)
        bb, mb = brief.read_bytes(), msg.read_bytes()
        if Path(a.sent_file).read_bytes() != mb:
            refuse("the sent message is not the built message (E-69)")
        if sha(bb) not in mb.decode("utf-8") or ("`%s`" % ex) not in bb.decode("utf-8"):
            refuse("the message does not carry the brief's digest, or the brief does not name the execution")
        if re.findall(r"^LANE-MODEL: (\S+)[ \t]*$", bb.decode("utf-8"), re.M) != [model] or LANE_RX.findall(mb.decode("utf-8")) != [model]:
            refuse("the brief's LANE-MODEL line or the message's model sentence does not name %s exactly once" % model)
        env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
        c = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Rev", "--message", str(msg),
                            "--lane-model", model], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
        if json.loads(c.stdout).get("verdict") != "MATCH":
            refuse("the launch message check does not say MATCH")
        row = {**base, "record_kind": "launch", "execution_id": ex, "execution_of": att, "execution_ordinal": n + 1,
               "previous_execution_id": before, "retry_of": before, "retry_reason": a.retry_reason, "lane": "close_" + a.lane, "role": lane["role"],
               "producer": "this lane (%s, %s; OW-42, OW-44)" % (a.lane, model), "catcher": lane["catcher"],
               "agent": "general-purpose subagent", "agent_id": a.agent_id, "parent_agent_id": "orchestrator", "model": model,
               "agent_model": lm["agent_model"], "model_actual": "PENDING - read from the completion usage block", "effort": "inherited",
               "orders": "launch message file (E-62): verify the brief sha, read it whole, execute; OW-36 grant; OW-42 and OW-44 model per lane; E-13; E-19; M8-EFFICIENCY-V1",
               "launch_message": str(msg), "launch_message_sha256": sha(mb), "brief": "sp_durable/Rev/review/" + brief.name,
               "brief_sha256": sha(bb), "launched_at": a.launched_at, "recorded_at": a.recorded_at, "outcome": "RUNNING"}
    else:
        if len(launched) != len(done) + 1 or launched[-1]["execution_id"] in ended or a.retry_reason:
            refuse("%s has %d launch and %d completion rows" % (att, len(launched), len(done)))
        cur = launched[-1]
        if cur.get("model") != model:
            refuse("the launch row of %s names %s, the lane runs on %s" % (att, cur.get("model"), model))
        if not (a.out and a.outcome_file) or None in (a.tokens, a.tool_uses, a.duration_ms):
            refuse("complete wants --out, --outcome-file, --tokens, --tool-uses and --duration-ms")
        out = Path(a.out)
        rb = (out / lane["deliverable"]).read_bytes()
        res = json.loads(rb.decode("utf-8"))
        gone = [k for k in lane["keys"] if k not in res]
        text = Path(a.outcome_file).read_text(encoding="utf-8").strip()
        if text.startswith("STOPPED_") != a.stopped:
            refuse("--stopped and an outcome that begins with STOPPED_ go together")
        if res.get("execution_id") != cur["execution_id"]:
            refuse("the result names execution %r, the open run is %s" % (res.get("execution_id"), cur["execution_id"]))
        if gone or res.get("attempt_id") != att or res.get(lane["verdict_key"]) not in (["not_delivered_hard_stop"] if a.stopped else lane["verdicts"]):
            refuse("the result file breaks the lane's schema (missing %s, verdict %r)" % (gone, res.get(lane["verdict_key"])))
        outputs = [{"path": str(out / lane["deliverable"]), "sha256": sha(rb)}]
        for d in res.get("deliverables") or []:
            if d["name"] == lane["deliverable"]:   # a file cannot hold its own digest; its bytes are hashed just above
                continue
            b = (out / d["name"]).read_bytes()
            if sha(b) != d["sha256"]:
                refuse("%s is not at the digest the result states" % d["name"])
            outputs.append({"path": str(out / d["name"]), "sha256": sha(b)})
        ma = a.model_actual or "UNAVAILABLE at landing - the notification's usage block names no model; never inferred"
        row = {**base, "record_kind": "completion", "amends_execution_id": cur["execution_id"], "lane": "close_" + a.lane,
               "agent_id": cur["agent_id"], "model_ordered": model, "model_actual": ma,
               "model_actual_tier": "REPORTED" if a.model_actual else "UNAVAILABLE",
               "outcome": text, "tool_calls_used": a.tool_uses, "tool_uses": a.tool_uses,
               "subagent_tokens": a.tokens, "tokens_notification_unit": a.tokens, "duration_ms": a.duration_ms, "outputs": outputs,
               "outputs_digest_basis": "raw bytes; no CR present (E-73 LF)" if all(b"\r" not in (Path(o["path"]).read_bytes()) for o in outputs)
               else "raw bytes; a CR byte is present in at least one output", "recorded_at": a.recorded_at}
    new = old + (json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8")
    if not a.dry_run:
        tmp = RCPT.with_name(RCPT.name + ".tmp")
        tmp.write_bytes(new)
        if sha(RCPT.read_bytes()) != sha(old):
            tmp.unlink()
            refuse("the receipts file moved while this ran")
        os.replace(tmp, RCPT)
    print(json.dumps({"dry_run": a.dry_run, "kind": a.kind, "attempt": att, "model": model, "before": sha(old), "after": sha(new)}))


if __name__ == "__main__":
    main()
