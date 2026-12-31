import json, subprocess, sys
from pathlib import Path
S = Path(__file__).resolve().parent; SP = Path(sys.argv[2]); TD = sys.argv[1]; ok = []
rows = [json.loads(l) for l in (SP / "Rev/review/rev_review_attempt_receipts.jsonl").read_text(encoding="utf-8").splitlines()]
aid = [r["agent_id"] for r in rows if r.get("attempt_id") == "rev_review_pb_w8_a1" and r.get("agent_id")][0]
run = lambda *a: subprocess.run([sys.executable, "-B", *map(str, a)], cwd=S, capture_output=True, text=True, encoding="utf-8")
msg = SP / "Rev/review/launch_message_PB_W8.txt"
o = run("audit_sent.py", TD, "%s=%s" % (aid, msg)).stdout; ok.append(("audit passes PB W8's real launch", o.strip().endswith(" MATCH"), o.strip()[:90]))
bad = S / "tmp_bad_msg.txt"; t = msg.read_text(encoding="utf-8"); i = t.index("BRIEF:") + 60; bad.write_text(t[:i] + ("x" if t[i] != "x" else "y") + t[i+1:], encoding="utf-8", newline="\n")
o = run("audit_sent.py", TD, "%s=%s" % (aid, bad)).stdout; ok.append(("audit refuses one changed character", " DIFF " in o, o.strip()[:60]))
o = run("audit_sent.py", TD, "a0000000000000000=%s" % msg).stdout; ok.append(("audit reports a missing transcript", "NO_TRANSCRIPT" in o, ""))
g = S / "gate_PB_W8.txt"
r = run("record_launch.py", "--kind", "review", "--lane", "PB", "--part", "W8", "--agent-id", aid, "--gate-file", g, "--dry-run"); ok.append(("recorder dry run on PB W8's gate file", r.returncode == 0 and "would_run" in r.stdout, (r.stdout + r.stderr)[-120:]))
r = run("record_launch.py", "--kind", "review", "--lane", "PB", "--part", "dbb667481673", "--agent-id", aid, "--gate-file", g, "--dry-run"); ok.append(("recorder refuses a typed digest", r.returncode != 0 and "REFUSED" in r.stderr, ""))
f = S / "tmp_bad_gate.txt"; f.write_text(g.read_text(encoding="utf-8").replace("GATE: PASS", "GATE: FAIL", 1), encoding="utf-8", newline="\n")
r = run("record_launch.py", "--kind", "review", "--lane", "PB", "--part", "W8", "--agent-id", aid, "--gate-file", f, "--dry-run"); ok.append(("recorder refuses a failed gate", r.returncode != 0, (r.stderr or r.stdout)[-80:].strip()))
r = run("-c" if False else "tmp_pg.py") if (S / "tmp_pg.py").write_text("from pre_guard import require_clear\nrequire_clear()\nprint('PASSED')\n", encoding="utf-8") else None; ok.append(("guard module refuses when the guard refuses", r.returncode != 0 and "PASSED" not in r.stdout, r.stderr.strip()[-70:]))
for x in ok: print("PASS" if x[1] else "FAIL", "|", x[0], "|", x[2])
