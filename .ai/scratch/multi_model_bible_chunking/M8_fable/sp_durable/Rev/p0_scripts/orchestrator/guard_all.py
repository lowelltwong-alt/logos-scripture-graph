"""Run campaign/_inflight_pin_guard.py for every live book and every target; exit 0 only when EVERY run parses and
reads CLEAR. Unparseable guard output, a non-zero guard exit or any other verdict is a refusal (exit 2). A target that
does not exist yet is reported as NEW; the guard still must read CLEAR for it (it cannot be pinned), and an error from
the guard on a NEW target is a refusal, never a pass. Chain every shared write with `guard_all.py ... && write`.
usage: guard_all.py [--guard PATH] TARGET [TARGET...]   (targets relative to sp_durable; books = folders with receipts)"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
BOOKS = ["Rev", "Rom", "Heb", "Matt", "Acts", "Mark", "Luke"]
# E-102: a typed book list goes stale; add every folder that holds an attempt-receipts file (REPAIR included)
BOOKS += sorted(d.name for d in SP.iterdir() if d.is_dir() and d.name not in BOOKS
                and (list(d.glob("*attempt_receipts.jsonl")) or list(d.glob("*/*attempt_receipts.jsonl"))))
args = sys.argv[1:]
guard = SP / "campaign/_inflight_pin_guard.py"
if args[:1] == ["--guard"]:
    guard, args = Path(args[1]), args[2:]
if not args:
    raise SystemExit("REFUSED: no target")
bad, rows, jobs = [], [], []
for b in BOOKS:
    if not (SP / b).is_dir():
        rows.append((b, "NO_FOLDER")); continue
    jobs += [(b, t) for t in args]
# every run is read-only and independent, so they go eight at a time; each result is judged exactly as before
with ThreadPoolExecutor(8) as ex:
    done = list(ex.map(lambda x: subprocess.run([sys.executable, "-B", str(guard), "--book", x[0], "--target", x[1]], cwd=str(SP),
                                                capture_output=True, text=True, encoding="utf-8"), jobs))
assert len(done) == len(jobs)
for (b, t), r in zip(jobs, done):
    if True:
        try:
            v = json.loads(r.stdout)["verdict"]
        except Exception:
            v = "UNPARSEABLE rc=%d %s" % (r.returncode, (r.stdout + r.stderr).strip()[-120:])
        if v != "CLEAR" or r.returncode != 0:
            bad.append((b, t, v))
        rows.append((b, t, v, "NEW" if not (SP / t).exists() else "EXISTS"))
print(json.dumps({"all_clear": not bad, "runs": len(rows), "refusals": bad}, ensure_ascii=False))
sys.exit(0 if not bad else 2)
