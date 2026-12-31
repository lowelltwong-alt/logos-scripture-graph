"""run_validator: runs the pinned strategy validator exactly as the brief allows and appends the run to
validator_runs.json in OUT; prints the verdict and the problems only."""
import json
import os
import subprocess
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
cmd = ["python", "-B", SP + r"\Acts\_validate_strategy_acts.py", "--md", str(OUT / "book_strategy_Acts.md"),
       "--plan", str(OUT / "strategy_plan_Acts.json")]
env = dict(os.environ, PYTHONUTF8="1")
r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", env=env)
try:
    out = json.loads(r.stdout)
except ValueError:
    out = {"verdict": "UNPARSED", "problems": [r.stdout[-400:], r.stderr[-400:]]}
log = OUT / "validator_runs.json"
runs = json.loads(log.read_text(encoding="utf-8")) if log.exists() else []
runs.append({"command": " ".join(cmd), "exit_code": r.returncode, "verdict": out.get("verdict"),
             "problems": out.get("problems"), "parents": out.get("parents"), "parts": out.get("parts"),
             "parent_seam_straddles": len(out.get("parent_seam_straddles") or []),
             "predecessor_mentions": out.get("predecessor_mentions")})
log.write_bytes((json.dumps(runs, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
sys.stdout.reconfigure(encoding="utf-8")
print(json.dumps(runs[-1], ensure_ascii=False, indent=1))
