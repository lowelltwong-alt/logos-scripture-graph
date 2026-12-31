"""Fix sweep.py --web in SP/Acts/tools, in ONE Python process (the parent's 2026-12-09 order): compare the query against
norm_english(clean) on BOTH sides. Defect found by Mark in its copy, relayed by the parent; MEASURED in Acts' copy
(--web "God's" gave 0 against 11 expected; test_sweep_web_norm.py).
Steps, all-or-stop:
  1. the installed sweep.py is at --expect-before; two exact substitutions, each matching exactly once, build the new
     bytes (LF, no BOM), written to --cand (create-only, outside SP);
  2. the in-flight pin guard reads CLEAR for EVERY live book on Acts/tools/sweep.py;
  3. campaign/_replace_inplace.py --book Acts does the replace (its own guard, pre copy, lock, read-back);
  4. test_sweep_web_norm.py must exit 0 on the result.
The base spec (_adapt_tools_acts_spec.py) is NOT changed here: Acts' own in-flight lanes pin it. Until it gains the same
substitution, a re-stage of sweep.py from the adapter gives the OLD bytes (recorded in CYCLE_STATE as owed).
usage: fix_sweep_web_norm.py --expect-before SHA --cand PATH [--dry]
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

SP = Path(__file__).resolve().parents[2]
TARGET = "Acts/tools/sweep.py"
BOOKS = ["Rev", "Rom", "Heb", "Matt", "Acts", "Mark", "Luke"]
SUBS = [
    ('        hits = [r for r, d in web.items() if needle in d["clean"].lower()]\n',
     '        # both sides through norm_english (2026-12-09: comparing against the raw text under-counted any query\n'
     '        # with an apostrophe, a curly quote or a dash, often to 0)\n'
     '        hits = [r for r, d in web.items() if needle in norm_english(d["clean"]).lower()]\n'),
    ('                web[r]["clean"].lower().count(needle) for r in hits)\n',
     '                norm_english(web[r]["clean"]).lower().count(needle) for r in hits)\n'),
]
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
ap = argparse.ArgumentParser()
ap.add_argument("--expect-before", required=True)
ap.add_argument("--cand", required=True)
ap.add_argument("--dry", action="store_true")
a = ap.parse_args()
old = (SP / TARGET).read_bytes()
if sha(old) != a.expect_before:
    raise SystemExit("REFUSED: %s is at %s, not --expect-before" % (TARGET, sha(old)))
text = old.decode("utf-8")
for o, n in SUBS:
    if text.count(o) != 1:
        raise SystemExit("REFUSED: substitution anchor matches %d times: %r" % (text.count(o), o[:60]))
    text = text.replace(o, n)
new = text.encode("utf-8")
assert b"\r" not in new and not new.startswith(b"\xef\xbb\xbf")
compile(text, TARGET, "exec", dont_inherit=True)
cand = Path(a.cand)
if cand.exists():
    raise SystemExit("REFUSED: --cand %s exists" % cand)
cand.write_bytes(new)
out = {"target": TARGET, "before": a.expect_before, "candidate": sha(new)}
for b in BOOKS:
    r = subprocess.run([sys.executable, "-B", "campaign/_inflight_pin_guard.py", "--book", b, "--target", TARGET],
                       cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
    try:
        v = json.loads(r.stdout).get("verdict")
    except ValueError:
        v = None
    if v != "CLEAR":
        raise SystemExit("REFUSED at gate: %s on %s reads %r" % (b, TARGET, v))
out["guard"] = "CLEAR x%d" % len(BOOKS)
cmd = [sys.executable, "-B", "campaign/_replace_inplace.py", "--book", "Acts", "--target", TARGET, "--source",
       str(cand), "--expect-before", a.expect_before] + (["--dry"] if a.dry else [])
r = subprocess.run(cmd, cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
out["replace_rc"] = r.returncode
out["replace_out"] = r.stdout.strip()[-400:]
if r.returncode != 0:
    print(json.dumps(out, ensure_ascii=False))
    raise SystemExit("STOPPED: the replace refused; %s" % r.stderr.strip()[-300:])
if not a.dry:
    if sha((SP / TARGET).read_bytes()) != sha(new):
        raise SystemExit("STOPPED: read-back differs")
    t = subprocess.run([sys.executable, "-B", str(SP / "Acts" / "p0_scripts" / "test_sweep_web_norm.py")],
                       cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
    out["test_rc"] = t.returncode
    out["test"] = json.loads(t.stdout)
    out["verdict"] = "FIXED_AND_TESTED" if t.returncode == 0 else "REPLACED_TEST_FAILED"
print(json.dumps(out, ensure_ascii=False))
raise SystemExit(0 if a.dry or out.get("verdict") == "FIXED_AND_TESTED" else 1)
