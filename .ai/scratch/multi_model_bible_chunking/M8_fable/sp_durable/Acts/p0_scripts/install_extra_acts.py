"""Install an extra-spec tool lane's port (T1, T3) into SP/Acts/tools, in ONE Python process, every gate asserted
before the next step. Generalised from install_t2_acts.py (which installed the base spec); Romans' installed extra specs
are Rom/tools/_adapt_tools_rom_spec_t1.py and _t3.py, so Acts' go to Acts/tools/_adapt_tools_acts_spec_<lane>.py.
Steps, all-or-stop:
  1. gate:    the in-flight pin guard reads CLEAR for EVERY live book on every target (the installed spec path, the
              adapter and each tool path); any other verdict, or unparsable output, refuses.
  2. spec:    the lane spec (OUT/spec_<lane>.py, or --spec-src) is at --spec-sha and CR-free; its TOOLS (read by
              ast.literal_eval, never executed here) name exactly the lane's staged .py files; it is installed
              create-only at Acts/tools/_adapt_tools_acts_spec_<lane>.py (temp file + os.replace + read-back).
  3. stage:   the INSTALLED adapter runs --stage into a fresh scratch dir with --extra-spec <installed spec>;
              residual_count must be 0 and the staged files byte-equal to the lane's OUT/stage files.
  4. install: the installed adapter runs --install from that scratch stage with the same --extra-spec; afterwards each
              SP file must be byte-equal to the lane's stage file and compile (builtin compile, in memory).
--dry stops after step 1 and prints the plan.
usage: install_extra_acts.py --lane T1|T3 --spec-sha SHA --scratch DIR [--spec-src PATH] [--lane-dir DIR] [--dry]
"""
import argparse
import ast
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
SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0")
BOOKS = ["Rev", "Rom", "Heb", "Matt", "Acts", "Mark", "Luke"]
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
ap = argparse.ArgumentParser()
ap.add_argument("--lane", required=True, choices=["T1", "T3"])
ap.add_argument("--spec-sha", required=True)
ap.add_argument("--scratch", required=True)
ap.add_argument("--spec-src")
ap.add_argument("--lane-dir", help="the OUT whose stage/ the lane tested (default acts_p0/lane_<lane>); a fix-up "
                                   "lane's OUT when it re-staged")
ap.add_argument("--dry", action="store_true")
a = ap.parse_args()
lo = a.lane.lower()
LANE = Path(a.lane_dir) if a.lane_dir else SCR / ("lane_" + a.lane)
SPEC_SRC = Path(a.spec_src) if a.spec_src else LANE / ("spec_%s.py" % lo)
SPEC_DST = TOOLS / ("_adapt_tools_acts_spec_%s.py" % lo)
spec_b = SPEC_SRC.read_bytes()
if sha(spec_b) != a.spec_sha or b"\r" in spec_b or spec_b.startswith(b"\xef\xbb\xbf"):
    raise SystemExit("REFUSED: the lane spec is at %s (CR %d), not --spec-sha" % (sha(spec_b), spec_b.count(b"\r")))
tools_decl = [n for n in ast.parse(spec_b.decode("utf-8")).body if isinstance(n, ast.Assign)
              and any(isinstance(t, ast.Name) and t.id == "TOOLS" for t in n.targets)]
if len(tools_decl) != 1:
    raise SystemExit("REFUSED: the spec must assign TOOLS exactly once")
names = sorted(ast.literal_eval(tools_decl[0].value))
staged = sorted(p.name for p in (LANE / "stage").iterdir() if p.is_file() and p.suffix == ".py")
if names != staged:
    raise SystemExit("REFUSED: spec TOOLS %s differ from the lane's staged .py files %s" % (names, staged))
rel = "Acts/tools/"
targets = [rel + SPEC_DST.name, rel + AD.name] + [rel + n for n in names]
out = {"mode": "dry" if a.dry else "install", "lane": a.lane, "tools": names}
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
existing = [n for n in names if (TOOLS / n).exists()] + ([SPEC_DST.name] if SPEC_DST.exists() else [])
if existing:
    raise SystemExit("REFUSED: already present in Acts/tools: %s" % existing)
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
out["spec"] = {"installed": rel + SPEC_DST.name, "sha256": a.spec_sha}
# 3. stage with the installed adapter and the installed spec
r = subprocess.run([sys.executable, "-B", str(AD), "--stage", str(stage2), "--extra-spec", str(SPEC_DST)],
                   cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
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
r = subprocess.run([sys.executable, "-B", str(AD), "--install", str(stage2), "--extra-spec", str(SPEC_DST)],
                   cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
out["install_rc"] = r.returncode
bad = []
for n in names:
    p = TOOLS / n
    if not p.is_file() or p.read_bytes() != (LANE / "stage" / n).read_bytes():
        bad.append(n)
        continue
    try:
        compile(p.read_bytes().decode("utf-8"), str(p), "exec", dont_inherit=True)
    except SyntaxError as e:
        bad.append("%s (compile: %s)" % (n, str(e)[:120]))
out["installed"] = {n: sha((TOOLS / n).read_bytes())[:12] for n in names if (TOOLS / n).is_file()}
out["bad"] = bad
out["verdict"] = "INSTALLED" if r.returncode == 0 and not bad else "INSTALL_FAILED"
print(json.dumps(out, ensure_ascii=False))
raise SystemExit(0 if out["verdict"] == "INSTALLED" else 1)
