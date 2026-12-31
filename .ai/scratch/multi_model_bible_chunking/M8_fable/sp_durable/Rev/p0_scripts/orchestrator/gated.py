"""E-100: the gate runs inside the writing process. Runs the seven-book guard on every named target, then, only if it
reads ALL CLEAR, runs one tool with its arguments in this same process and passes its exit code on.
usage: gated.py CWD TARGET[,TARGET...] TOOL [ARGS...]   (targets relative to sp_durable; TOOL relative to CWD or absolute)"""
import os, runpy, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pre_guard import require_clear
if len(sys.argv) < 4: raise SystemExit("usage: gated.py CWD TARGETS TOOL [ARGS...]")
cwd, targets, tool = sys.argv[1], sys.argv[2].split(","), sys.argv[3]
if any(t.startswith("-") for t in targets): raise SystemExit("REFUSED: flag-like target")
require_clear(*targets)
os.chdir(cwd); sys.argv = [tool] + sys.argv[4:]
sys.path[0] = str(Path(tool).resolve().parent)
runpy.run_path(tool, run_name="__main__")
