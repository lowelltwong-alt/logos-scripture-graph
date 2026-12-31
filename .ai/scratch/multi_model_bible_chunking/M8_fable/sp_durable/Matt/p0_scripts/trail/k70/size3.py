"""Characters the lean viewer prints for decisions, per layer and in all (header lines included, as dump_share writes them). usage: size3.py VIEWER ID...  (run from anywhere)"""
import subprocess, sys
from pathlib import Path
V = Path(sys.argv[1]); M = V.parents[2]; tot = 0
for d in sys.argv[2:]:
    row = []
    for c in ("text", "reasons", "readers", "changes", "endreview", "entry", "story"):
        o = subprocess.run([sys.executable, "-B", str(V), c, d], cwd=str(M.parent), capture_output=True, text=True, encoding="utf-8")
        if o.returncode or not o.stdout.strip(): sys.exit("STOP %s %s %s" % (c, d, o.stderr[-200:]))
        n = len("===== M8-Matt-%s : %s =====\n" % (d, c)) + sum(len(l) + 1 for l in o.stdout.rstrip("\n").split("\n")); row.append("%s %d" % (c, n)); tot += n
    print(d, "|", ", ".join(row))
print("total", tot)
