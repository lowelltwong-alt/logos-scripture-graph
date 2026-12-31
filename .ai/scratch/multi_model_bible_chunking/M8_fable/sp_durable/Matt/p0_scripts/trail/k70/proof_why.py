"""Which runs differ in a v5 proof, and the first differing lines of v4 and v5 for each. usage: proof_why.py PROOF V4 V5"""
import json, subprocess, sys, difflib
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); D = json.load(open(sys.argv[1], encoding="utf-8")); V4, V5 = Path(sys.argv[2]), Path(sys.argv[3]); M = V4.parents[2]
for r in D["runs"]:
    if r["same"]: continue
    o = [subprocess.run([sys.executable, "-B", str(v), r["layer"], r["decision"]], cwd=str(M.parent), capture_output=True, text=True, encoding="utf-8") for v in (V4, V5)]
    print("==", r["decision"], r["layer"], "rc", o[0].returncode, o[1].returncode, "err", o[1].stderr[-150:])
    for l in list(difflib.unified_diff(o[0].stdout.split("\n"), o[1].stdout.split("\n"), lineterm="", n=0))[2:8]: print("   ", l[:220])
