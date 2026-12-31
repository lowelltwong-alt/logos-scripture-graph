"""Land a review lane: completion row with the deliverable's digest computed here (raw bytes; CR refused, E-73), a
lane-reported raw prefix compared, never typed into the row (E-94); then append and install via the installed tools.
usage: gen_review_landing.py LANE PART AGENT MODEL CALLS TOKENS MS OUTCOME_FILE REPORTED_PREFIX"""
import ast
import hashlib
import json
import os
import re
import subprocess
import sys
from pre_guard import require_clear
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r")
lane, part, agent, model, calls, toks, ms, outcome_file, pre = sys.argv[1:10]
src = (SP / "Rev/review/build_review_launch.py").read_text(encoding="utf-8")
def table(name):   # the builder's own name tables, read by ast and never typed (as install_review_output.py does)
    for n in ast.parse(src).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == name: return ast.literal_eval(n.value)
    raise SystemExit("REFUSED: no " + name)
D, I = table("DELIVERABLE"), table("INSTALL_TO"); keys = ["FIXUP", "FIXUP_CHANGES"] if lane == "FIXUP" else [lane]
prefixes = pre.split(",")
if len(prefixes) != len(keys): raise SystemExit("REFUSED: %d prefixes for %d deliverables" % (len(prefixes), len(keys)))
outs, inst = [], []
for k, px in zip(keys, prefixes):
    L = SCR / ("lane_%s_%s" % (lane, part)) / (D[k] % part); b = L.read_bytes()
    if b"\r" in b: raise SystemExit("REFUSED: CR bytes in %s (E-73)" % L.name)
    d = hashlib.sha256(b).hexdigest()
    if not d.startswith(px): raise SystemExit("REFUSED: %s sha256 %s does not start with the lane-reported %s" % (L.name, d[:12], px))
    outs.append({"path": str(L), "sha256": d}); inst.append(I[k].replace("%s", part))
otext = Path(outcome_file).read_text(encoding="utf-8").strip()
if lane in ("L2", "L2O"):
    if re.search(r"ORCHESTRATOR.S( PILOT)? CHECK", otext): raise SystemExit("REFUSED: the outcome text states a check result; leave it out, this helper runs the check and writes its result")
    q = subprocess.run([sys.executable, "-I", "-X", "utf8", "-B", "pilot_check.py", outs[0]["path"], part], capture_output=True, text=True, encoding="utf-8")
    note = [a[len("--check-note="):] for a in sys.argv[10:] if a.startswith("--check-note=")]
    if q.returncode and not note: raise SystemExit("REFUSED: pilot_check.py is not clean; read it, then pass --check-note=<why it still lands>\n" + q.stdout[:1500])
    j = json.loads(q.stdout.splitlines()[0])
    otext += " ORCHESTRATOR'S CHECK (pilot_check.py, run by this helper): rc %d, %d problems, %d records, parse pairs %d (expected %d)%s" % (q.returncode, j["problems"], j["counts"]["records"], j["end_review"]["parse_pairs"], j["end_review"]["expected_pairs"], "; note: " + note[0] if note else ".")
    print("check rc", q.returncode)
att = "rev_review_%s_%s_a1" % (lane.lower(), part.lower())
row = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Rev", "attempt_id": att,
       "amends_execution_id": att + "#e1", "agent_id": agent, "model_ordered": model,
       "model_actual": "UNAVAILABLE at landing - the notification's usage block names no model; never inferred",
       "outputs_digest_basis": "raw bytes; no CR present (E-73 LF)",
       "outcome": otext,
       "tool_calls_used": calls, "subagent_tokens": toks, "duration_ms": ms,
       "outputs": outs}
rf = Path("landing_%s_%s.json" % (lane, part))
rf.write_bytes((json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8"))
RR = SP / "Rev/review/rev_review_attempt_receipts.jsonl"
require_clear("Rev/review/rev_review_attempt_receipts.jsonl", *inst)
env = {**os.environ, "PYTHONUTF8": "1"}
for cmd in (["append_review_landing_row.py", "--row-file", str(rf.resolve())],
            ["install_review_output.py", "--execution", att + "#e1"]):
    before = hashlib.sha256(RR.read_bytes()).hexdigest()
    r = subprocess.run([sys.executable, "-B"] + cmd + ["--expect-before", before], cwd=SP / "Rev/review", env=env,
                       capture_output=True, text=True, encoding="utf-8")
    print(cmd[0], r.returncode, (r.stdout.strip().splitlines() or [""])[-1][:90], r.stderr.strip()[-200:])
    if r.returncode:
        raise SystemExit(1)
