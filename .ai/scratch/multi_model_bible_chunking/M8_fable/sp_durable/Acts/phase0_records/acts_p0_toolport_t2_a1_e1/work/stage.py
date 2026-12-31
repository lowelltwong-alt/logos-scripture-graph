"""Lane T2: run the mirror adapter's --stage exactly as the brief names it, save its JSON, summarise residuals.
Usage: stage.py N [--base]   (N = stage run number; --base copies the stage output to work/pass1_base)."""
import json, os, shutil, subprocess, sys
from collections import Counter

OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T2"
ADAPTER = OUT + r"\mirror\M8\sp_durable\Acts\tools\_adapt_tools_acts.py"
n = int(sys.argv[1])
cmd = [sys.executable, "-B", ADAPTER, "--stage", OUT + r"\stage"]
env = dict(os.environ, PYTHONUTF8="1")
p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", env=env)
log = {"run": n, "cmd": "python -B " + ADAPTER + " --stage " + OUT + r"\stage", "rc": p.returncode,
       "stderr_tail": p.stderr[-2000:]}
if p.returncode == 0:
    with open(OUT + r"\adapter_report.json", "w", encoding="utf-8", newline="\n") as f:
        f.write(p.stdout.replace("\r\n", "\n"))
    with open(OUT + r"\work\adapter_report.run%d.json" % n, "w", encoding="utf-8", newline="\n") as f:
        f.write(p.stdout.replace("\r\n", "\n"))
    rep = json.loads(p.stdout)
    log["residual_count"] = rep["residual_count"]
    log["per_tool"] = dict(Counter(r.split(":", 1)[0] for r in rep["residual"]))
    with open(OUT + r"\work\residual.run%d.txt" % n, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(rep["residual"]) + "\n")
    if "--base" in sys.argv:
        os.makedirs(OUT + r"\work\pass1_base", exist_ok=True)
        for t in rep["tools"]:
            shutil.copyfile(os.path.join(OUT, "stage", t), os.path.join(OUT, "work", "pass1_base", t))
        log["base_copied"] = len(rep["tools"])
with open(OUT + r"\work\stage_runs.jsonl", "a", encoding="utf-8", newline="\n") as f:
    f.write(json.dumps(log, ensure_ascii=False) + "\n")
print(json.dumps({k: v for k, v in log.items() if k != "cmd"}, ensure_ascii=False))
