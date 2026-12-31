"""Run the mirror adapter exactly as the brief names it (--stage OUT\\stage --extra-spec OUT\\spec_t1.py), with -B,
save its printed JSON (LF) as adapter_report_run<N>.json and adapter_report.json, print a compact summary."""
import json, os, subprocess, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T1")
n = sys.argv[1]
cmd = [sys.executable, "-B", str(OUT / "mirror" / "M8" / "sp_durable" / "Acts" / "tools" / "_adapt_tools_acts.py"),
       "--stage", str(OUT / "stage"), "--extra-spec", str(OUT / "spec_t1.py")]
env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8", TMP=str(OUT / "tmp"), TEMP=str(OUT / "tmp"),
           TMPDIR=str(OUT / "tmp"))
p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", env=env)
(OUT / ("adapter_run%s.stderr.txt" % n)).write_bytes(p.stderr.replace("\r\n", "\n").encode("utf-8"))
if p.returncode != 0:
    print("EXIT", p.returncode, p.stderr[-1500:])
    sys.exit(1)
out = p.stdout.replace("\r\n", "\n")
(OUT / ("adapter_report_run%s.json" % n)).write_bytes(out.encode("utf-8"))
(OUT / "adapter_report.json").write_bytes(out.encode("utf-8"))
rep = json.loads(out)
print("residual_count", rep["residual_count"], "tools", json.dumps(rep["tools"]))
lim = int(sys.argv[2]) if len(sys.argv) > 2 else 60
for r in rep["residual"][:lim]:
    print(r[:170])
