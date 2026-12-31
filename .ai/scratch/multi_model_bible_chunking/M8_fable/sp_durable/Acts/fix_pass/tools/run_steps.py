"""Run steps in order, unpiped, and stop at the first non-zero exit (coordinating session's ruling, 2026-12-22; the pattern of Revelation's ledger candidate 87).
STEPS.json is a list of steps; each step is a list of arguments (no shell, no pipes). Each step's stdout and stderr go whole to LOGDIR/step_NN.out; this prints
one line per step: its number, exit code and the last line of its output cut to 200 characters. Exit code = the first non-zero step's code, else 0.
A step may name its working folder with a first element {"cwd": PATH}.
usage: run_steps.py STEPS.json LOGDIR"""
import json, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
steps, logd = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), Path(sys.argv[2]); logd.mkdir(parents=True, exist_ok=True)
for n, st in enumerate(steps, 1):
    cwd = None
    if st and isinstance(st[0], dict): cwd, st = st[0]["cwd"], st[1:]
    p = subprocess.run(st, cwd=cwd, capture_output=True)
    out = p.stdout + (b"\n[stderr]\n" + p.stderr if p.stderr else b""); (logd / ("step_%02d.out" % n)).write_bytes(out)
    last = [x for x in out.decode("utf-8", "replace").splitlines() if x.strip() and x != "[stderr]"]
    print("step %02d rc %d | %s" % (n, p.returncode, (last[-1] if last else "")[:200]))
    if p.returncode != 0:
        print("STOPPED at step %02d of %d" % (n, len(steps))); sys.exit(p.returncode)
print("ALL %d STEPS rc 0" % len(steps))
