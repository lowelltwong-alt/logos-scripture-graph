"""pre_guard.py: require the seven-book in-flight pin guard (guard_all.py: Rev, Rom, Heb, Matt, Acts, Mark, Luke) to be
CLEAR for every target before a wrapper writes under SP. Orchestrator order of 2026-12-09: Revelation's files are
upstream for other books, so a guard for --book Rev alone is not enough."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def require_clear(*targets):
    r = subprocess.run([sys.executable, "-B", str(HERE / "guard_all.py")] + [str(t) for t in targets],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit("REFUSED by the seven-book pin guard: " + (r.stdout + r.stderr).strip()[-400:])
    return r.stdout.strip()
