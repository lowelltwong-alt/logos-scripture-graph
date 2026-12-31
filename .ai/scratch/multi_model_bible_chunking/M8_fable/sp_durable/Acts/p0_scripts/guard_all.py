"""Run campaign/_inflight_pin_guard.py --book B --target T for every live book and every given target; print one
compact line each (verdict, and the pinning execution ids when PINNED). Read-only.
usage: python -B guard_all.py TARGET [TARGET ...]   (targets relative to SP)"""
import json
import os
import subprocess
import sys
from pathlib import Path

SP = Path(__file__).resolve().parents[2]
BOOKS = ["Rev", "Rom", "Heb", "Matt", "Acts", "Mark", "Luke"]
env = dict(os.environ, PYTHONUTF8="1")
for t in sys.argv[1:]:
    for b in BOOKS:
        r = subprocess.run([sys.executable, "-B", "campaign/_inflight_pin_guard.py", "--book", b, "--target", t],
                           cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
        try:
            d = json.loads(r.stdout)
        except ValueError:
            print(b, t, "UNPARSED exit", r.returncode, (r.stdout + r.stderr)[-200:])
            continue
        extra = "" if d.get("verdict") == "CLEAR" else json.dumps(d.get("in_flight"), ensure_ascii=False)[:240]
        print(b, t, d.get("verdict"), extra)
