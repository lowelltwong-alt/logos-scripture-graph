"""check_book.py BOOK.jsonl DIR: cut a 95-row book into its ten parts in close/DIR and run the suite and the writer-part validator on each, three at a time. Writes nothing in the project."""
import collections, hashlib, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); H = Path(__file__).resolve().parent; W = H / sys.argv[2]; W.mkdir(exist_ok=True); env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
P = collections.OrderedDict()
for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines(): P.setdefault(json.loads(l)["decision_id"].split("-")[0], []).append(l)
def one(k):
    a = W / ("%s_after.jsonl" % k); b = ("\n".join(P[k]) + "\n").encode("utf-8"); a.write_bytes(b); run = lambda *x: subprocess.run([sys.executable, "-B", *map(str, x)], cwd=W, env=env, capture_output=True, text=True, encoding="utf-8")
    r = run(SP / "Rev/tools/run_validator_suite.py", a); d = json.loads(r.stdout); v = run(SP / "Rev/writer_lanes/_validate_writer_part_rev.py", a, "--part", k); j = v.stdout[v.stdout.index("{"):] if "{" in v.stdout else ""
    return "%s %d rows suite rc %d %s dead %s flags %s %s | part rc %d %s sha %s" % (k, len(P[k]), r.returncode, d["hard_status"], d["dead_members"], d["triage_flags"], {q: z for q, z in d["per_check"].items() if z not in ("GREEN", "FLAGS") and "ok=" not in str(z)}, v.returncode, "GREEN" if '"verdict": "GREEN"' in j else j[-300:], hashlib.sha256(b).hexdigest()[:12])
with ThreadPoolExecutor(3) as X:
    for o in X.map(one, P): print(o, flush=True)
