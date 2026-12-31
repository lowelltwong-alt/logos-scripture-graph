"""Install lane T2's port into SP/Acts/tools, in ONE Python process, every gate asserted before the next step
(modelled on Romans' t2_install.py; the guard lives in-process per the parent's 2026-12-09 order after the `set -e`
finding). Steps, all-or-stop:
  1. gate:    the in-flight pin guard reads CLEAR for EVERY live book on every target (the spec, the adapter and the 14
              tool paths); any other verdict, or unparsable output, refuses.
  2. spec:    the lane's spec (OUT/mirror/.../Acts/tools/_adapt_tools_acts_spec.py) is at --spec-sha, CR-free; it is
              installed create-only at Acts/tools/_adapt_tools_acts_spec.py (temp file + os.replace + read-back).
  3. stage:   the INSTALLED adapter runs --stage into a fresh scratch dir; residual_count must be 0 and the 14 staged
              files must be byte-equal to the lane's OUT/stage files (the ones the lane tested).
  4. install: the installed adapter runs --install from that scratch stage; afterwards each of the 14 SP files must be
              byte-equal to the lane's stage file and compile.
--dry stops after step 1 and prints the plan.
usage: install_t2_acts.py --spec-sha SHA --scratch DIR [--dry]
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

SP = Path(__file__).resolve().parents[2]
TOOLS = SP / "Acts" / "tools"
AD = TOOLS / "_adapt_tools_acts.py"
LANE = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T2")
SPEC_SRC = LANE / "mirror" / "M8" / "sp_durable" / "Acts" / "tools" / "_adapt_tools_acts_spec.py"
SPEC_DST = TOOLS / "_adapt_tools_acts_spec.py"
BOOKS = ["Rev", "Rom", "Heb", "Matt", "Acts", "Mark", "Luke"]
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
ap = argparse.ArgumentParser()
ap.add_argument("--spec-sha", required=True)
ap.add_argument("--scratch", required=True)
ap.add_argument("--dry", action="store_true")
a = ap.parse_args()
names = sorted(p.name for p in (LANE / "stage").iterdir() if p.is_file() and p.suffix == ".py")
assert len(names) == 14, names
targets = ["Acts/tools/_adapt_tools_acts_spec.py", "Acts/tools/_adapt_tools_acts.py"] + ["Acts/tools/" + n for n in names]
out = {"mode": "dry" if a.dry else "install", "tools": len(names)}
# 1. gate
for t in targets:
    for b in BOOKS:
        r = subprocess.run([sys.executable, "-B", "campaign/_inflight_pin_guard.py", "--book", b, "--target", t],
                           cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
        try:
            v = json.loads(r.stdout).get("verdict")
        except ValueError:
            v = None
        if v != "CLEAR":
            raise SystemExit("REFUSED at gate: %s on %s reads %r" % (b, t, v))
out["guard"] = "CLEAR x%d" % (len(targets) * len(BOOKS))
existing = [n for n in names if (TOOLS / n).exists()]
if existing or SPEC_DST.exists():
    raise SystemExit("REFUSED: already present in Acts/tools: %s" % (existing + ([SPEC_DST.name] if SPEC_DST.exists() else [])))
spec_b = SPEC_SRC.read_bytes()
if sha(spec_b) != a.spec_sha or b"\r" in spec_b:
    raise SystemExit("REFUSED: the lane spec is at %s (CR %d), not --spec-sha" % (sha(spec_b), spec_b.count(b"\r")))
stage2 = Path(a.scratch)
if stage2.exists():
    raise SystemExit("REFUSED: --scratch %s exists; give a fresh path" % stage2)
if a.dry:
    print(json.dumps(out, ensure_ascii=False))
    raise SystemExit(0)
# 2. spec
fd, tmp = tempfile.mkstemp(dir=str(TOOLS), prefix=".inst_")
with os.fdopen(fd, "wb") as f:
    f.write(spec_b)
os.replace(tmp, SPEC_DST)
assert sha(SPEC_DST.read_bytes()) == a.spec_sha
out["spec"] = {"installed": "Acts/tools/_adapt_tools_acts_spec.py", "sha256": a.spec_sha}
# 3. stage with the installed adapter
r = subprocess.run([sys.executable, "-B", str(AD), "--stage", str(stage2)], cwd=str(SP), capture_output=True,
                   text=True, encoding="utf-8", env=env)
try:
    rep = json.loads(r.stdout)
except ValueError:
    print(json.dumps(out, ensure_ascii=False))
    raise SystemExit("STOPPED at stage (spec installed): adapter output not JSON; rc %d; %s" % (r.returncode,
                                                                                         r.stderr[-400:]))
got = sorted(p.name for p in stage2.iterdir() if p.is_file() and p.suffix == ".py")
differ = [n for n in got if (stage2 / n).read_bytes() != (LANE / "stage" / n).read_bytes()]
out["stage"] = {"rc": r.returncode, "residual_count": rep.get("residual_count"), "same_names": got == names,
                "differ": differ}
if r.returncode != 0 or rep.get("residual_count") != 0 or got != names or differ:
    print(json.dumps(out, ensure_ascii=False))
    raise SystemExit("STOPPED at stage (spec installed; no tool installed)")
# 4. install
r = subprocess.run([sys.executable, "-B", str(AD), "--install", str(stage2)], cwd=str(SP), capture_output=True,
                   text=True, encoding="utf-8", env=env)
out["install_rc"] = r.returncode
bad = []
for n in names:
    p = TOOLS / n
    if not p.is_file() or p.read_bytes() != (LANE / "stage" / n).read_bytes():
        bad.append(n)
        continue
    try:   # in memory: py_compile refused os.devnull on Windows (19:5xZ run; verify_t2_install.py did the check)
        compile(p.read_bytes().decode("utf-8"), str(p), "exec", dont_inherit=True)
    except SyntaxError as e:
        bad.append("%s (compile: %s)" % (n, str(e)[:120]))
out["installed"] = {n: sha((TOOLS / n).read_bytes())[:12] for n in names if (TOOLS / n).is_file()}
out["bad"] = bad
out["verdict"] = "INSTALLED" if r.returncode == 0 and not bad else "INSTALL_FAILED"
print(json.dumps(out, ensure_ascii=False))
raise SystemExit(0 if out["verdict"] == "INSTALLED" else 1)
