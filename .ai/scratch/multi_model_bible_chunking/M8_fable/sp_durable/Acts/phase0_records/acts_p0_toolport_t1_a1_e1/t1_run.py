"""Lane T1 runner: run one named Python script (with -B) under OUT's environment and save its output in OUT/runs.

usage: python -B t1_run.py LABEL SCRIPT [ARGS...]
Sets PYTHONUTF8=1 and TMP/TEMP/TMPDIR = OUT/tmp; writes OUT/runs/LABEL.stdout.txt and .stderr.txt (LF only);
prints the exit code, the output's last lines and its failure lines (bounded).
"""
import os
import re
import subprocess
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent


def main():
    label, script, args = sys.argv[1], sys.argv[2], sys.argv[3:]
    env = dict(os.environ, PYTHONUTF8="1", TMP=str(OUT / "tmp"), TEMP=str(OUT / "tmp"), TMPDIR=str(OUT / "tmp"))
    cmd = [sys.executable, "-B", script] + args
    p = subprocess.run(cmd, cwd=str(OUT), env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    runs = OUT / "runs"
    runs.mkdir(exist_ok=True)
    for ext, data in (("stdout", p.stdout), ("stderr", p.stderr)):
        (runs / ("%s.%s.txt" % (label, ext))).write_bytes(data.replace("\r\n", "\n").encode("utf-8"))
    lines = p.stdout.splitlines()
    fails = [ln for ln in lines if re.search(r"FAIL|Traceback|Error", ln)]
    print("cmd: %s" % " ".join(["python", "-B", script] + args))
    print("exit %d; stdout %d lines; stderr %d lines; failure lines %d" % (p.returncode, len(lines),
                                                                         len(p.stderr.splitlines()), len(fails)))
    for ln in fails[:int(os.environ.get("T1_MAXFAIL", "40"))]:
        print("  F " + ln[:240])
    for ln in lines[-4:]:
        print("  T " + ln[:240])
    for ln in p.stderr.splitlines()[-12:]:
        print("  E " + ln[:240])


if __name__ == "__main__":
    main()
