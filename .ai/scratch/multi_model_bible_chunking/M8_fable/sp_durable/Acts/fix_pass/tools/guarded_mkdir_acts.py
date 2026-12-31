"""Create new empty folders inside SP/Acts, guard and creation in ONE Python process (as guarded_install_acts.py does for files).
For each REL (relative to SP/Acts, must stay inside it): it does not exist, its parent exists, and the in-flight pin guard answers CLEAR for EVERY live
book on it (verdict parsed as JSON; anything else refuses). All folders are checked before any is made; a refusal makes nothing. No parents are made.
usage: guarded_mkdir_acts.py REL [REL ...]  (run from anywhere; list parents before children)"""
import json, os, subprocess, sys
from pathlib import Path
SP = Path(sys.argv[0]).resolve().parents[2] if len(Path(sys.argv[0]).resolve().parents) > 2 and (Path(sys.argv[0]).resolve().parents[2] / "campaign").is_dir() else Path(os.environ.get("ACTS_SP", "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"))
ACTS = SP / "Acts"; BOOKS = ["Rev", "Rom", "Heb", "Matt", "Acts", "Mark", "Luke"]; env = dict(os.environ, PYTHONUTF8="1")
plan, made = [], set()
for rel in sys.argv[1:]:
    d = (ACTS / rel).resolve()
    if ACTS.resolve() not in d.parents: sys.exit("REFUSED: %s is outside SP/Acts" % rel)
    if d.exists(): sys.exit("REFUSED: %s exists" % rel)
    if not (d.parent.is_dir() or d.parent in made): sys.exit("REFUSED: no parent folder for %s" % rel)
    r_sp = os.path.relpath(d, SP).replace("\\", "/")
    for book in BOOKS:
        r = subprocess.run([sys.executable, "-B", "campaign/_inflight_pin_guard.py", "--book", book, "--target", r_sp], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
        try: v = json.loads(r.stdout).get("verdict")
        except ValueError: v = None
        if v != "CLEAR": sys.exit("REFUSED: guard %s on %s reads %r" % (book, r_sp, v))
    plan.append(d); made.add(d)
for d in plan: d.mkdir()
print(json.dumps({"guard": "CLEAR x%d" % (len(plan) * len(BOOKS)), "made": [os.path.relpath(d, ACTS).replace("\\", "/") for d in plan]}))
