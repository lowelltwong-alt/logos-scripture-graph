"""Stage a Phase 0 landing row for one Acts execution. The lane, attempt and agent come from the execution's own launch
row (never retyped); output digests are computed from the lane's OUT files, which must be CR-free.
usage: land_p0_acts.py EXECUTION_ID OUTCOME_FILE CALLS TOKENS MS FILE...   (FILE relative to the lane's OUT dir)
Writes acts_p0/landing_<attempt>.json and prints its sha256 and the output digests (12 chars)."""
import hashlib
import json
import sys
from pathlib import Path

ex, of, calls, toks, ms, *files = sys.argv[1:]
UNAV = "UNAVAILABLE - the completion notification carried no usage block; never inferred"
num = lambda v: UNAV if v == "UNAVAILABLE" else int(v)  # noqa: E731
S = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0")
REC = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Acts"
           r"\acts_phase0_attempt_receipts.jsonl")
rows = [json.loads(x) for x in REC.read_text(encoding="utf-8").splitlines() if x.strip()]
launch = [r for r in rows if r.get("record_kind") == "launch" and r.get("execution_id") == ex]
assert len(launch) == 1, "need exactly one launch row for %s" % ex
L = launch[0]
msg = Path(L["launch_message"]).read_text(encoding="utf-8")   # the EFFICIENCY-OUT line of the message actually sent
eo = [x.split(": ", 1)[1].strip() for x in msg.splitlines() if x.startswith("EFFICIENCY-OUT: ")]
assert len(eo) == 1, "launch message names %d EFFICIENCY-OUT lines" % len(eo)
out_dir = Path(eo[0])
assert out_dir.is_dir(), "no OUT dir %s" % out_dir
outs = {}
for f in files:
    b = (out_dir / f).read_bytes()
    assert b.count(b"\r") == 0, "CR bytes in %s" % f
    outs[f] = hashlib.sha256(b).hexdigest()
row = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Acts", "attempt_id": L["attempt_id"],
       "amends_execution_id": ex, "lane": L["lane"], "agent_id": L["agent_id"], "model_ordered": "claude-opus-5-5",
       "model_actual": "UNAVAILABLE at landing - the notification's usage block names no model; never inferred",
       "model_actual_tier": "UNAVAILABLE", "grader_role": "grader_fallback (OW-25)",
       "outcome": Path(of).read_text(encoding="utf-8").strip(), "tool_calls_used": num(calls),
       "subagent_tokens": num(toks), "duration_ms": num(ms), "out_dir": str(out_dir), "outputs": outs}
p = S / ("landing_%s.json" % ex.replace("#", "_"))
p.write_text(json.dumps(row, ensure_ascii=False), encoding="utf-8", newline="\n")
print(p.name, hashlib.sha256(p.read_bytes()).hexdigest())
print({k: v[:12] for k, v in outs.items()})
